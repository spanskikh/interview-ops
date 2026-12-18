"""Hash-chained transcript models and DuckDB audit store (FEAT-023)."""

from __future__ import annotations

import hashlib
import json
import threading
import time
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import TYPE_CHECKING, Any, Literal, Self

import duckdb
from pydantic import BaseModel, ConfigDict, Field, model_validator

GENESIS_HASH: str = "0" * 64

TranscriptRole = Literal["system", "user", "assistant", "tool"]
CompactionStatus = Literal["SAT", "UNSAT"]
CompactionErrorCode = Literal[
    "TAMPER_CHAIN_BROKEN",
    "PINNED_CONSTRAINT_STRIPPED",
    "HISTORY_FORGERY_DETECTED",
]

_ENTRY_ID_PATTERN = r"^[A-Za-z0-9._-]+$"
_HEX64_PATTERN = r"^[0-9a-f]{64}$"
_MAX_CONNECT_RETRIES = 6
_RETRY_BASE_DELAY_S = 0.02

_REGISTRY_LOCK = threading.Lock()
_PATH_LOCKS: dict[str, threading.Lock] = {}

_DDL_ENTRIES = " ".join(
    (
        "CREATE TABLE IF NOT EXISTS transcript_entries (",
        "session_id VARCHAR NOT NULL,",
        "seq_index INTEGER NOT NULL,",
        "entry_id VARCHAR NOT NULL,",
        "role VARCHAR NOT NULL,",
        "content VARCHAR NOT NULL,",
        "pinned BOOLEAN NOT NULL,",
        "tool_name VARCHAR,",
        "tool_exit_code INTEGER,",
        "prev_hash VARCHAR NOT NULL,",
        "entry_hash VARCHAR NOT NULL,",
        "created_at TIMESTAMP DEFAULT current_timestamp,",
        "PRIMARY KEY (session_id, seq_index),",
        "UNIQUE (session_id, entry_id)",
        ")",
    )
)

_DDL_AUDITS = " ".join(
    (
        "CREATE TABLE IF NOT EXISTS compaction_audits (",
        "audit_ts TIMESTAMP DEFAULT current_timestamp,",
        "session_id VARCHAR NOT NULL,",
        "source_tip_hash VARCHAR NOT NULL,",
        "status VARCHAR NOT NULL,",
        "source_count INTEGER NOT NULL,",
        "compacted_count INTEGER NOT NULL,",
        "pinned_preserved INTEGER NOT NULL,",
        "error_codes_json VARCHAR NOT NULL,",
        "unsat_cores_json VARCHAR NOT NULL,",
        "violations_json VARCHAR NOT NULL",
        ")",
    )
)

_SQL_LATEST_ENTRY = " ".join(
    (
        "SELECT seq_index, entry_hash",
        "FROM transcript_entries",
        "WHERE session_id = ?",
        "ORDER BY seq_index DESC",
        "LIMIT 1",
    )
)

_SQL_INSERT_ENTRY = " ".join(
    (
        "INSERT INTO transcript_entries (",
        "session_id, seq_index, entry_id, role, content,",
        "pinned, tool_name, tool_exit_code, prev_hash, entry_hash",
        ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
    )
)

_SQL_LOAD_ENTRIES = " ".join(
    (
        "SELECT seq_index, entry_id, role, content, pinned,",
        "tool_name, tool_exit_code, prev_hash, entry_hash",
        "FROM transcript_entries",
        "WHERE session_id = ?",
        "ORDER BY seq_index ASC",
    )
)

_SQL_INSERT_AUDIT = " ".join(
    (
        "INSERT INTO compaction_audits (",
        "session_id, source_tip_hash, status, source_count,",
        "compacted_count, pinned_preserved,",
        "error_codes_json, unsat_cores_json, violations_json",
        ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
    )
)


def _get_path_lock(key: str) -> threading.Lock:
    """Return a dedicated per-path threading.Lock from the registry."""
    with _REGISTRY_LOCK:
        lock = _PATH_LOCKS.get(key)
        if lock is None:
            lock = threading.Lock()
            _PATH_LOCKS[key] = lock
        return lock


def _connect_with_retry(target: str) -> duckdb.DuckDBPyConnection:
    """Open a DuckDB connection with exponential backoff on IOException."""
    for attempt in range(_MAX_CONNECT_RETRIES):
        try:
            return duckdb.connect(target)
        except duckdb.IOException:
            if attempt + 1 >= _MAX_CONNECT_RETRIES:
                raise
            time.sleep(_RETRY_BASE_DELAY_S * (2**attempt))
    msg = "DuckDB connection retry loop exited unexpectedly."
    raise RuntimeError(msg)


def content_sha256(content: str) -> str:
    """Compute lowercase SHA-256 hex digest of UTF-8 text content."""
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def canonical_entry_hash(
    seq_index: int,
    entry_id: str,
    role: str,
    content: str,
    pinned: bool,
    tool_name: str | None,
    tool_exit_code: int | None,
    prev_hash: str,
) -> str:
    """Compute deterministic SHA-256 hash over canonical UTF-8 entry JSON."""
    payload: dict[str, Any] = {
        "seq_index": seq_index,
        "entry_id": entry_id,
        "role": role,
        "content": content,
        "pinned": pinned,
        "tool_name": tool_name,
        "tool_exit_code": tool_exit_code,
        "prev_hash": prev_hash,
    }
    canonical = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class TranscriptEntry(BaseModel):
    """Frozen hash-chained transcript turn with strict tool metadata."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    seq_index: int = Field(ge=0)
    entry_id: str = Field(
        min_length=1,
        max_length=64,
        pattern=_ENTRY_ID_PATTERN,
    )
    role: TranscriptRole
    content: str = Field(min_length=1, max_length=8000)
    pinned: bool = False
    tool_name: str | None = Field(default=None, max_length=64)
    tool_exit_code: int | None = Field(default=None, ge=0, le=255)
    prev_hash: str = Field(pattern=_HEX64_PATTERN)
    entry_hash: str = Field(pattern=_HEX64_PATTERN)

    if TYPE_CHECKING:

        def __init__(
            self,
            *,
            seq_index: int,
            entry_id: str,
            role: str,
            content: str,
            pinned: bool = False,
            tool_name: str | None = None,
            tool_exit_code: int | None = None,
            prev_hash: str,
            entry_hash: str,
        ) -> None: ...

    @model_validator(mode="after")
    def _validate_tool_exit_code(self) -> Self:
        """Require tool_exit_code iff role is 'tool'."""
        if self.role == "tool" and self.tool_exit_code is None:
            msg = "tool_exit_code is required when role == 'tool'."
            raise ValueError(msg)
        if self.role != "tool" and self.tool_exit_code is not None:
            msg = "tool_exit_code must be None when role != 'tool'."
            raise ValueError(msg)
        return self


class TranscriptDocument(BaseModel):
    """Frozen source transcript document with unique entry IDs."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    schema_version: Literal["1.0.0"] = "1.0.0"
    session_id: str = Field(min_length=1, max_length=128)
    entries: tuple[TranscriptEntry, ...] = Field(min_length=1)

    if TYPE_CHECKING:

        def __init__(
            self,
            *,
            schema_version: Literal["1.0.0"] = "1.0.0",
            session_id: str,
            entries: Sequence[TranscriptEntry],
        ) -> None: ...

    @model_validator(mode="after")
    def _validate_unique_entry_ids(self) -> Self:
        """Reject duplicate entry_id values inside a transcript."""
        seen: set[str] = set()
        for entry in self.entries:
            if entry.entry_id in seen:
                msg = f"Duplicate entry_id '{entry.entry_id}'."
                raise ValueError(msg)
            seen.add(entry.entry_id)
        return self


class CompactedEntry(BaseModel):
    """Frozen compacted turn referencing an original source entry."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    source_entry_id: str = Field(
        min_length=1,
        max_length=64,
        pattern=_ENTRY_ID_PATTERN,
    )
    seq_index: int = Field(ge=0)
    role: TranscriptRole
    content_sha256: str = Field(pattern=_HEX64_PATTERN)
    pinned: bool
    tool_exit_code: int | None = Field(default=None, ge=0, le=255)
    is_summary: bool = False


class CompactedTranscript(BaseModel):
    """Frozen compacted transcript referencing a source tip hash."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    session_id: str = Field(min_length=1, max_length=128)
    source_tip_hash: str = Field(pattern=_HEX64_PATTERN)
    entries: tuple[CompactedEntry, ...] = Field(min_length=1)

    if TYPE_CHECKING:

        def __init__(
            self,
            *,
            session_id: str,
            source_tip_hash: str,
            entries: Sequence[CompactedEntry],
        ) -> None: ...

    @model_validator(mode="after")
    def _validate_unique_source_entry_ids(self) -> Self:
        """Reject duplicate source_entry_id references."""
        seen: set[str] = set()
        for entry in self.entries:
            if entry.source_entry_id in seen:
                msg = (
                    f"Duplicate source_entry_id '{entry.source_entry_id}'."
                )
                raise ValueError(msg)
            seen.add(entry.source_entry_id)
        return self


class CompactionVerdict(BaseModel):
    """Frozen Z3 verification verdict for transcript compaction."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    status: CompactionStatus
    session_id: str = Field(min_length=1, max_length=128)
    source_count: int = Field(ge=0)
    compacted_count: int = Field(ge=0)
    pinned_preserved: int = Field(ge=0)
    error_codes: tuple[CompactionErrorCode, ...] = ()
    unsat_cores: tuple[str, ...] = ()
    violations: tuple[str, ...] = ()


class TranscriptAuditStore:
    """Thread-safe DuckDB store for hash-chained transcripts and audits."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        raw_path = str(db_path)
        self._is_memory = raw_path == ":memory:"
        self._mem_conn: duckdb.DuckDBPyConnection | None = None

        if self._is_memory:
            self._db_target = ":memory:"
            self._lock = threading.Lock()
            self._mem_conn = _connect_with_retry(":memory:")
        else:
            resolved = Path(db_path).resolve()
            resolved.parent.mkdir(parents=True, exist_ok=True)
            self._db_target = str(resolved)
            self._lock = _get_path_lock(self._db_target)

        with self._lock:
            with self._connection() as con:
                self._init_schema(con)

    @contextmanager
    def _connection(self) -> Iterator[duckdb.DuckDBPyConnection]:
        """Yield a configured DuckDB connection under caller's lock."""
        if self._is_memory:
            if self._mem_conn is None:
                msg = "In-memory TranscriptAuditStore is closed."
                raise RuntimeError(msg)
            self._configure_connection(self._mem_conn)
            yield self._mem_conn
            return

        con = _connect_with_retry(self._db_target)
        try:
            self._configure_connection(con)
            yield con
        finally:
            con.close()

    @staticmethod
    def _configure_connection(con: duckdb.DuckDBPyConnection) -> None:
        """Apply bounded DuckDB memory and thread settings."""
        con.execute("SET memory_limit='512MB'; SET threads=2;")

    @staticmethod
    def _init_schema(con: duckdb.DuckDBPyConnection) -> None:
        """Create transcript_entries and compaction_audits idempotently."""
        con.execute(_DDL_ENTRIES)
        con.execute(_DDL_AUDITS)

    def append(
        self,
        session_id: str,
        entry_id: str,
        role: TranscriptRole,
        content: str,
        pinned: bool = False,
        tool_name: str | None = None,
        tool_exit_code: int | None = None,
    ) -> TranscriptEntry:
        """Append a validated hash-chained turn to DuckDB under lock."""
        with self._lock:
            with self._connection() as con:
                row = con.execute(_SQL_LATEST_ENTRY, [session_id]).fetchone()
                if row is None:
                    next_seq = 0
                    prev_hash = GENESIS_HASH
                else:
                    next_seq = int(row[0]) + 1
                    prev_hash = str(row[1])

                entry_hash = canonical_entry_hash(
                    seq_index=next_seq,
                    entry_id=entry_id,
                    role=role,
                    content=content,
                    pinned=pinned,
                    tool_name=tool_name,
                    tool_exit_code=tool_exit_code,
                    prev_hash=prev_hash,
                )
                entry = TranscriptEntry(
                    seq_index=next_seq,
                    entry_id=entry_id,
                    role=role,
                    content=content,
                    pinned=pinned,
                    tool_name=tool_name,
                    tool_exit_code=tool_exit_code,
                    prev_hash=prev_hash,
                    entry_hash=entry_hash,
                )
                con.execute(
                    _SQL_INSERT_ENTRY,
                    [
                        session_id,
                        entry.seq_index,
                        entry.entry_id,
                        entry.role,
                        entry.content,
                        entry.pinned,
                        entry.tool_name,
                        entry.tool_exit_code,
                        entry.prev_hash,
                        entry.entry_hash,
                    ],
                )
                return entry

    def load_document(self, session_id: str) -> TranscriptDocument:
        """Load all persisted turns for session_id as TranscriptDocument."""
        with self._lock:
            with self._connection() as con:
                rows = con.execute(_SQL_LOAD_ENTRIES, [session_id]).fetchall()

        if not rows:
            msg = f"No transcript entries found for session '{session_id}'."
            raise ValueError(msg)

        entries = tuple(
            TranscriptEntry(
                seq_index=int(r[0]),
                entry_id=str(r[1]),
                role=str(r[2]),
                content=str(r[3]),
                pinned=bool(r[4]),
                tool_name=str(r[5]) if r[5] is not None else None,
                tool_exit_code=int(r[6]) if r[6] is not None else None,
                prev_hash=str(r[7]),
                entry_hash=str(r[8]),
            )
            for r in rows
        )
        return TranscriptDocument(
            schema_version="1.0.0",
            session_id=session_id,
            entries=entries,
        )

    def export_json(self, session_id: str, path: str | Path) -> Path:
        """Export a session transcript as canonical UTF-8 JSON."""
        doc = self.load_document(session_id)
        out_path = Path(path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        canonical = json.dumps(
            doc.model_dump(mode="json"),
            sort_keys=True,
            indent=2,
            ensure_ascii=False,
        )
        out_path.write_text(canonical + "\n", encoding="utf-8")
        return out_path

    def load_json(self, path: str | Path) -> TranscriptDocument:
        """Load and strictly validate a TranscriptDocument from JSON."""
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        return TranscriptDocument.model_validate(raw)

    def record_compaction_audit(
        self,
        verdict: CompactionVerdict,
        source_tip_hash: str,
    ) -> None:
        """Persist a compaction verification verdict in compaction_audits."""
        with self._lock:
            with self._connection() as con:
                con.execute(
                    _SQL_INSERT_AUDIT,
                    [
                        verdict.session_id,
                        source_tip_hash,
                        verdict.status,
                        verdict.source_count,
                        verdict.compacted_count,
                        verdict.pinned_preserved,
                        json.dumps(list(verdict.error_codes)),
                        json.dumps(list(verdict.unsat_cores)),
                        json.dumps(list(verdict.violations)),
                    ],
                )

    def close(self) -> None:
        """Close the persistent in-memory DuckDB connection if open."""
        with self._lock:
            if self._mem_conn is not None:
                self._mem_conn.close()
                self._mem_conn = None
