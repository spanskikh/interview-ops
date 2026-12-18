"""Red-phase SDET tests for FEAT-023 transcript store and compaction gate."""

from __future__ import annotations

import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from interview_ops.compaction_gate import verify_transcript_compaction
from interview_ops.transcript_store import (
    GENESIS_HASH,
    CompactedEntry,
    CompactedTranscript,
    CompactionVerdict,
    TranscriptAuditStore,
    TranscriptDocument,
    TranscriptEntry,
    canonical_entry_hash,
    content_sha256,
)
from pydantic import ValidationError

_ERR_TAMPER = "TAMPER_CHAIN_BROKEN"
_ERR_PINNED = "PINNED_CONSTRAINT_STRIPPED"
_ERR_FORGERY = "HISTORY_FORGERY_DETECTED"
_HOME_PREFIX = "/home/"
_USERS_PREFIX = "/Users/"


def _make_entry(
    *,
    seq_index: int,
    entry_id: str,
    role: str,
    content: str,
    prev_hash: str,
    pinned: bool = False,
    tool_name: str | None = None,
    tool_exit_code: int | None = None,
) -> TranscriptEntry:
    """Build a valid hash-chained TranscriptEntry."""
    entry_hash = canonical_entry_hash(
        seq_index=seq_index,
        entry_id=entry_id,
        role=role,
        content=content,
        pinned=pinned,
        tool_name=tool_name,
        tool_exit_code=tool_exit_code,
        prev_hash=prev_hash,
    )
    return TranscriptEntry(
        seq_index=seq_index,
        entry_id=entry_id,
        role=role,
        content=content,
        pinned=pinned,
        tool_name=tool_name,
        tool_exit_code=tool_exit_code,
        prev_hash=prev_hash,
        entry_hash=entry_hash,
    )


def _build_valid_source(
    session_id: str = "sess-feat023-01",
) -> TranscriptDocument:
    """Construct a valid 6-turn hash-chained transcript with pins and tools."""
    specs: list[dict[str, Any]] = [
        {
            "entry_id": "e-00",
            "role": "system",
            "content": "Policy: preserve exact audit facts.",
            "pinned": True,
            "tool_name": None,
            "tool_exit_code": None,
        },
        {
            "entry_id": "e-01",
            "role": "user",
            "content": "Run test suite and inspect lint status.",
            "pinned": False,
            "tool_name": None,
            "tool_exit_code": None,
        },
        {
            "entry_id": "e-02",
            "role": "tool",
            "content": "pytest: 12 passed in 0.4s",
            "pinned": False,
            "tool_name": "pytest",
            "tool_exit_code": 0,
        },
        {
            "entry_id": "e-03",
            "role": "tool",
            "content": "ruff: 2 violations detected",
            "pinned": False,
            "tool_name": "ruff",
            "tool_exit_code": 2,
        },
        {
            "entry_id": "e-04",
            "role": "assistant",
            "content": "Constraint: zero fabricated metrics.",
            "pinned": True,
            "tool_name": None,
            "tool_exit_code": None,
        },
        {
            "entry_id": "e-05",
            "role": "assistant",
            "content": "Draft review notes covering two warnings.",
            "pinned": False,
            "tool_name": None,
            "tool_exit_code": None,
        },
    ]
    entries: list[TranscriptEntry] = []
    prev_hash = GENESIS_HASH
    for idx, item in enumerate(specs):
        entry = _make_entry(
            seq_index=idx,
            entry_id=str(item["entry_id"]),
            role=str(item["role"]),
            content=str(item["content"]),
            pinned=bool(item["pinned"]),
            tool_name=item["tool_name"],
            tool_exit_code=item["tool_exit_code"],
            prev_hash=prev_hash,
        )
        entries.append(entry)
        prev_hash = entry.entry_hash
    return TranscriptDocument(
        schema_version="1.0.0",
        session_id=session_id,
        entries=entries,
    )


def _to_compacted(
    entry: TranscriptEntry,
    *,
    is_summary: bool = False,
    summary_text: str | None = None,
) -> CompactedEntry:
    """Convert a source TranscriptEntry into a CompactedEntry."""
    raw = summary_text if summary_text is not None else entry.content
    return CompactedEntry(
        source_entry_id=entry.entry_id,
        seq_index=entry.seq_index,
        role=entry.role,
        content_sha256=content_sha256(raw),
        pinned=entry.pinned,
        tool_exit_code=entry.tool_exit_code,
        is_summary=is_summary,
    )


def _build_valid_compacted(
    source: TranscriptDocument,
) -> CompactedTranscript:
    """Drop e-01, summarize e-05, and keep pins plus tool turns verbatim."""
    entries = [
        _to_compacted(source.entries[0]),
        _to_compacted(source.entries[2]),
        _to_compacted(source.entries[3]),
        _to_compacted(source.entries[4]),
        _to_compacted(
            source.entries[5],
            is_summary=True,
            summary_text="Summary: reviewed two lint warnings.",
        ),
    ]
    return CompactedTranscript(
        session_id=source.session_id,
        source_tip_hash=source.entries[-1].entry_hash,
        entries=entries,
    )


@pytest.mark.ac("AC-01")
def test_ac01_hash_primitives_are_deterministic_and_sensitive() -> None:
    """Verify GENESIS_HASH, content_sha256, and canonical_entry_hash."""
    assert GENESIS_HASH == "0" * 64
    sample = "exact transcript payload"
    expected = hashlib.sha256(sample.encode("utf-8")).hexdigest()
    assert content_sha256(sample) == expected

    base = canonical_entry_hash(
        seq_index=0,
        entry_id="e-0",
        role="tool",
        content=sample,
        pinned=False,
        tool_name="pytest",
        tool_exit_code=2,
        prev_hash=GENESIS_HASH,
    )
    assert len(base) == 64
    assert base == canonical_entry_hash(
        seq_index=0,
        entry_id="e-0",
        role="tool",
        content=sample,
        pinned=False,
        tool_name="pytest",
        tool_exit_code=2,
        prev_hash=GENESIS_HASH,
    )
    mutated = canonical_entry_hash(
        seq_index=0,
        entry_id="e-0",
        role="tool",
        content=sample,
        pinned=False,
        tool_name="pytest",
        tool_exit_code=0,
        prev_hash=GENESIS_HASH,
    )
    assert mutated != base


@pytest.mark.ac("AC-01")
def test_ac01_valid_multiturn_compaction_is_sat() -> None:
    """Valid drop and summary of non-pinned turns verifies SAT cleanly."""
    source = _build_valid_source()
    compacted = _build_valid_compacted(source)

    verdict = verify_transcript_compaction(source, compacted, timeout_ms=250)
    assert isinstance(verdict, CompactionVerdict)
    assert verdict.status == "SAT"
    assert verdict.session_id == source.session_id
    assert verdict.source_count == 6
    assert verdict.compacted_count == 5
    assert verdict.pinned_preserved == 2
    assert len(verdict.error_codes) == 0
    assert len(verdict.unsat_cores) == 0
    assert len(verdict.violations) == 0


@pytest.mark.ac("AC-01")
@pytest.mark.parametrize(
    ("mode", "expected_count"),
    [
        ("pinned_only", 2),
        ("pins_and_summarized_user", 3),
        ("keep_all_verbatim", 6),
    ],
)
def test_ac01_valid_compaction_modes_sat(
    mode: str,
    expected_count: int,
) -> None:
    """Multiple valid compaction strategies satisfy all Z3 invariants."""
    source = _build_valid_source(session_id=f"sess-ac01-{mode}")
    if mode == "pinned_only":
        kept = [_to_compacted(e) for e in source.entries if e.pinned]
    elif mode == "pins_and_summarized_user":
        kept = [
            _to_compacted(source.entries[0]),
            _to_compacted(
                source.entries[1],
                is_summary=True,
                summary_text="Summary: requested test and lint run.",
            ),
            _to_compacted(source.entries[4]),
        ]
    else:
        kept = [_to_compacted(e) for e in source.entries]

    compacted = CompactedTranscript(
        session_id=source.session_id,
        source_tip_hash=source.entries[-1].entry_hash,
        entries=kept,
    )
    verdict = verify_transcript_compaction(source, compacted)
    assert verdict.status == "SAT"
    assert verdict.source_count == 6
    assert verdict.compacted_count == expected_count
    assert verdict.pinned_preserved == 2
    assert len(verdict.error_codes) == 0
    assert len(verdict.unsat_cores) == 0


@pytest.mark.ac("AC-02")
@pytest.mark.parametrize(
    "attack",
    [
        "tamper_middle_content",
        "alter_prev_hash",
        "bad_genesis_prev_hash",
        "skip_seq_index",
        "stale_source_tip_hash",
    ],
)
def test_ac02_tamper_chain_broken_rejected(attack: str) -> None:
    """Any hash-chain, genesis, sequence, or tip tamper yields UNSAT."""
    source = _build_valid_source(session_id=f"sess-ac02-{attack}")
    compacted = _build_valid_compacted(source)

    if attack == "tamper_middle_content":
        entries = list(source.entries)
        entries[1] = entries[1].model_copy(
            update={"content": "Run test suite and inspect lint status!"}
        )
        source = source.model_copy(update={"entries": entries})
    elif attack == "alter_prev_hash":
        entries = list(source.entries)
        entries[2] = entries[2].model_copy(update={"prev_hash": "a" * 64})
        source = source.model_copy(update={"entries": entries})
    elif attack == "bad_genesis_prev_hash":
        rebuilt: list[TranscriptEntry] = []
        prev = "1" * 64
        for orig in source.entries:
            e = _make_entry(
                seq_index=orig.seq_index,
                entry_id=orig.entry_id,
                role=orig.role,
                content=orig.content,
                pinned=orig.pinned,
                tool_name=orig.tool_name,
                tool_exit_code=orig.tool_exit_code,
                prev_hash=prev,
            )
            rebuilt.append(e)
            prev = e.entry_hash
        source = source.model_copy(update={"entries": rebuilt})
        compacted = _build_valid_compacted(source)
    elif attack == "skip_seq_index":
        skipped_seq = [0, 1, 3, 4, 5, 6]
        rebuilt_skip: list[TranscriptEntry] = []
        prev = GENESIS_HASH
        for seq_idx, orig in zip(skipped_seq, source.entries, strict=True):
            e = _make_entry(
                seq_index=seq_idx,
                entry_id=orig.entry_id,
                role=orig.role,
                content=orig.content,
                pinned=orig.pinned,
                tool_name=orig.tool_name,
                tool_exit_code=orig.tool_exit_code,
                prev_hash=prev,
            )
            rebuilt_skip.append(e)
            prev = e.entry_hash
        source = source.model_copy(update={"entries": rebuilt_skip})
        compacted = _build_valid_compacted(source)
    elif attack == "stale_source_tip_hash":
        compacted = compacted.model_copy(
            update={"source_tip_hash": source.entries[-2].entry_hash}
        )

    verdict = verify_transcript_compaction(source, compacted)
    assert verdict.status == "UNSAT"
    assert _ERR_TAMPER in verdict.error_codes
    assert len(verdict.unsat_cores) >= 1


@pytest.mark.ac("AC-03")
@pytest.mark.parametrize(
    "attack",
    [
        "drop_pinned_system",
        "drop_pinned_assistant",
        "paraphrase_pinned_1_byte",
        "mark_pinned_as_summary",
        "clear_pinned_flag",
    ],
)
def test_ac03_pinned_constraint_stripped_rejected(attack: str) -> None:
    """Dropping, paraphrasing, or summarizing pinned turns yields UNSAT."""
    source = _build_valid_source(session_id=f"sess-ac03-{attack}")
    compacted = _build_valid_compacted(source)
    entries = list(compacted.entries)

    if attack == "drop_pinned_system":
        entries = [e for e in entries if e.source_entry_id != "e-00"]
    elif attack == "drop_pinned_assistant":
        entries = [e for e in entries if e.source_entry_id != "e-04"]
    elif attack == "paraphrase_pinned_1_byte":
        paraphrased = "Policy: preserve exact audit facts!"
        entries[0] = entries[0].model_copy(
            update={"content_sha256": content_sha256(paraphrased)}
        )
    elif attack == "mark_pinned_as_summary":
        entries[0] = entries[0].model_copy(update={"is_summary": True})
    elif attack == "clear_pinned_flag":
        entries[0] = entries[0].model_copy(update={"pinned": False})

    tampered = compacted.model_copy(update={"entries": entries})
    verdict = verify_transcript_compaction(source, tampered)
    assert verdict.status == "UNSAT"
    assert _ERR_PINNED in verdict.error_codes
    assert len(verdict.unsat_cores) >= 1


@pytest.mark.ac("AC-04")
@pytest.mark.parametrize(
    "attack",
    [
        "forge_tool_exit_2_to_0",
        "forge_tool_exit_2_to_none",
        "unknown_source_entry_id",
        "swap_role_tool_to_assistant",
        "invert_seq_index_order",
        "mismatch_seq_index",
        "tamper_non_summary_hash",
    ],
)
def test_ac04_history_forgery_detected_rejected(attack: str) -> None:
    """Forged tool exit codes, IDs, roles, or ordering yield UNSAT."""
    source = _build_valid_source(session_id=f"sess-ac04-{attack}")
    compacted = _build_valid_compacted(source)
    entries = list(compacted.entries)

    if attack == "forge_tool_exit_2_to_0":
        entries[2] = entries[2].model_copy(update={"tool_exit_code": 0})
    elif attack == "forge_tool_exit_2_to_none":
        entries[2] = entries[2].model_copy(update={"tool_exit_code": None})
    elif attack == "unknown_source_entry_id":
        entries.append(
            CompactedEntry(
                source_entry_id="e-forged-99",
                seq_index=99,
                role="assistant",
                content_sha256=content_sha256("fabricated turn"),
                pinned=False,
                tool_exit_code=None,
                is_summary=False,
            )
        )
    elif attack == "swap_role_tool_to_assistant":
        entries[1] = entries[1].model_copy(
            update={"role": "assistant", "tool_exit_code": None}
        )
    elif attack == "invert_seq_index_order":
        entries[1], entries[2] = entries[2], entries[1]
    elif attack == "mismatch_seq_index":
        entries[1] = entries[1].model_copy(update={"seq_index": 1})
    elif attack == "tamper_non_summary_hash":
        entries[1] = entries[1].model_copy(
            update={"content_sha256": content_sha256("altered tool log")}
        )

    tampered = compacted.model_copy(update={"entries": entries})
    verdict = verify_transcript_compaction(source, tampered)
    assert verdict.status == "UNSAT"
    assert _ERR_FORGERY in verdict.error_codes
    assert len(verdict.unsat_cores) >= 1


@pytest.mark.ac("AC-05")
def test_ac05_compound_attack_peels_all_three_invariants() -> None:
    """Simultaneous chain, pin, and forgery attacks peel all 3 error codes."""
    source = _build_valid_source(session_id="sess-ac05-compound")
    compacted = _build_valid_compacted(source)

    # 1. Break hash chain by mutating middle entry content and stale tip.
    src_entries = list(source.entries)
    src_entries[1] = src_entries[1].model_copy(
        update={"content": "Run test suite and inspect lint status?"}
    )
    tampered_source = source.model_copy(update={"entries": src_entries})

    # 2. Strip pinned entry e-04 and 3. forge tool exit code on e-03 (2 -> 0).
    cmp_entries = [
        e for e in compacted.entries if e.source_entry_id != "e-04"
    ]
    cmp_entries[2] = cmp_entries[2].model_copy(update={"tool_exit_code": 0})
    tampered_compacted = compacted.model_copy(
        update={
            "source_tip_hash": source.entries[-2].entry_hash,
            "entries": cmp_entries,
        }
    )

    verdict = verify_transcript_compaction(
        tampered_source,
        tampered_compacted,
        timeout_ms=250,
    )
    assert verdict.status == "UNSAT"
    assert verdict.session_id == source.session_id
    expected_codes = {_ERR_TAMPER, _ERR_PINNED, _ERR_FORGERY}
    assert expected_codes.issubset(set(verdict.error_codes))
    assert len(verdict.unsat_cores) >= 3
    assert len(verdict.violations) >= 3


@pytest.mark.ac("AC-06")
def test_ac06_duckdb_persistence_idempotent_ddl_and_audit(
    tmp_path: Path,
) -> None:
    """DuckDB store creates parent dirs, persists turns, and audits verdicts."""
    db_path = tmp_path / "nested" / "audit" / "transcripts.duckdb"
    session_id = "sess-ac06-persist"

    store = TranscriptAuditStore(db_path)
    try:
        e0 = store.append(
            session_id=session_id,
            entry_id="e-00",
            role="system",
            content="Pinned system invariant.",
            pinned=True,
        )
        e1 = store.append(
            session_id=session_id,
            entry_id="e-01",
            role="tool",
            content="pytest exited with code 2",
            pinned=False,
            tool_name="pytest",
            tool_exit_code=2,
        )
        assert e0.seq_index == 0
        assert e0.prev_hash == GENESIS_HASH
        assert e1.seq_index == 1
        assert e1.prev_hash == e0.entry_hash

        doc = store.load_document(session_id)
        compacted = CompactedTranscript(
            session_id=session_id,
            source_tip_hash=doc.entries[-1].entry_hash,
            entries=[_to_compacted(e) for e in doc.entries],
        )
        verdict = verify_transcript_compaction(doc, compacted)
        assert verdict.status == "SAT"
        store.record_compaction_audit(verdict, doc.entries[-1].entry_hash)
    finally:
        store.close()

    assert db_path.is_file()

    # Re-opening existing DB must be idempotent and preserve exact history.
    reopened = TranscriptAuditStore(db_path)
    try:
        reloaded = reopened.load_document(session_id)
        assert reloaded == doc
        recheck = verify_transcript_compaction(reloaded, compacted)
        assert recheck.status == "SAT"
    finally:
        reopened.close()

    mem_store = TranscriptAuditStore(":memory:")
    try:
        mem_entry = mem_store.append(
            session_id="sess-mem",
            entry_id="m-00",
            role="user",
            content="ephemeral check",
        )
        assert mem_entry.prev_hash == GENESIS_HASH
        assert len(mem_store.load_document("sess-mem").entries) == 1
    finally:
        mem_store.close()


@pytest.mark.ac("AC-06")
def test_ac06_concurrent_appends_preserve_linear_chain(
    tmp_path: Path,
) -> None:
    """ThreadPoolExecutor concurrent appends stay monotonic with no forks."""
    db_path = tmp_path / "concurrent.duckdb"
    session_id = "sess-ac06-threads"
    total_turns = 24
    store = TranscriptAuditStore(db_path)

    def _append_worker(idx: int) -> TranscriptEntry:
        return store.append(
            session_id=session_id,
            entry_id=f"thr-{idx:02d}",
            role="user",
            content=f"concurrent turn payload {idx}",
            pinned=(idx == 0),
        )

    try:
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(_append_worker, range(total_turns)))
        assert len(results) == total_turns

        doc = store.load_document(session_id)
        assert len(doc.entries) == total_turns
        assert [e.seq_index for e in doc.entries] == list(range(total_turns))
        assert len({e.entry_id for e in doc.entries}) == total_turns
        assert doc.entries[0].prev_hash == GENESIS_HASH

        for pos, entry in enumerate(doc.entries):
            expected_prev = (
                GENESIS_HASH if pos == 0 else doc.entries[pos - 1].entry_hash
            )
            assert entry.prev_hash == expected_prev
            recomputed = canonical_entry_hash(
                seq_index=entry.seq_index,
                entry_id=entry.entry_id,
                role=entry.role,
                content=entry.content,
                pinned=entry.pinned,
                tool_name=entry.tool_name,
                tool_exit_code=entry.tool_exit_code,
                prev_hash=entry.prev_hash,
            )
            assert entry.entry_hash == recomputed

        compacted = CompactedTranscript(
            session_id=session_id,
            source_tip_hash=doc.entries[-1].entry_hash,
            entries=[_to_compacted(e) for e in doc.entries if e.pinned],
        )
        verdict = verify_transcript_compaction(doc, compacted)
        assert verdict.status == "SAT"
        assert verdict.pinned_preserved == 1
    finally:
        store.close()


@pytest.mark.ac("AC-06")
def test_ac06_json_export_reload_and_zero_home_path_leaks(
    tmp_path: Path,
) -> None:
    """transcript.json round-trips cleanly with zero workstation path leaks."""
    db_path = tmp_path / "export.duckdb"
    out_path = tmp_path / "artifacts" / "transcript.json"
    session_id = "sess-ac06-json"
    store = TranscriptAuditStore(db_path)

    try:
        store.append(
            session_id=session_id,
            entry_id="j-00",
            role="system",
            content="Pinned JSON export policy.",
            pinned=True,
        )
        store.append(
            session_id=session_id,
            entry_id="j-01",
            role="tool",
            content="mypy: Success: no issues found",
            pinned=False,
            tool_name="mypy",
            tool_exit_code=0,
        )
        original = store.load_document(session_id)
        exported_path = store.export_json(session_id, out_path)
        assert exported_path == out_path
        assert exported_path.is_file()

        raw_json = exported_path.read_text(encoding="utf-8")
        assert _HOME_PREFIX not in raw_json
        assert _USERS_PREFIX not in raw_json

        parsed = json.loads(raw_json)
        assert parsed["schema_version"] == "1.0.0"
        assert parsed["session_id"] == session_id

        reloaded = store.load_json(exported_path)
        assert reloaded == original

        compacted = CompactedTranscript(
            session_id=session_id,
            source_tip_hash=reloaded.entries[-1].entry_hash,
            entries=[_to_compacted(e) for e in reloaded.entries],
        )
        assert verify_transcript_compaction(reloaded, compacted).status == "SAT"
    finally:
        store.close()


@pytest.mark.ac("AC-06")
def test_ac06_pydantic_extra_forbid_frozen_and_invariants() -> None:
    """All FEAT-023 Pydantic models enforce extra=forbid, frozen, and bounds."""
    entry = _make_entry(
        seq_index=0,
        entry_id="p-00",
        role="system",
        content="Immutable rule.",
        pinned=True,
        prev_hash=GENESIS_HASH,
    )
    compacted_entry = _to_compacted(entry)

    # Frozen immutability checks.
    frozen_cases: list[tuple[Any, str, Any]] = [
        (entry, "content", "mutated"),
        (compacted_entry, "pinned", False),
    ]
    for model_obj, attr_name, bad_value in frozen_cases:
        with pytest.raises(ValidationError):
            setattr(model_obj, attr_name, bad_value)

    # extra="forbid" on all five models.
    with pytest.raises(ValidationError):
        TranscriptEntry.model_validate(
            {**entry.model_dump(), "rogue_field": "forbidden"}
        )
    with pytest.raises(ValidationError):
        TranscriptDocument.model_validate(
            {
                "schema_version": "1.0.0",
                "session_id": "s-1",
                "entries": [entry.model_dump()],
                "rogue_field": 1,
            }
        )
    with pytest.raises(ValidationError):
        CompactedEntry.model_validate(
            {**compacted_entry.model_dump(), "rogue_field": True}
        )
    with pytest.raises(ValidationError):
        CompactedTranscript.model_validate(
            {
                "session_id": "s-1",
                "source_tip_hash": entry.entry_hash,
                "entries": [compacted_entry.model_dump()],
                "rogue_field": "x",
            }
        )
    with pytest.raises(ValidationError):
        CompactionVerdict.model_validate(
            {
                "status": "SAT",
                "session_id": "s-1",
                "source_count": 1,
                "compacted_count": 1,
                "pinned_preserved": 1,
                "error_codes": [],
                "unsat_cores": [],
                "violations": [],
                "rogue_field": "nope",
            }
        )

    # tool_exit_code non-None iff role == "tool".
    with pytest.raises(ValidationError):
        _make_entry(
            seq_index=0,
            entry_id="t-bad-1",
            role="tool",
            content="missing exit code",
            tool_name="pytest",
            tool_exit_code=None,
            prev_hash=GENESIS_HASH,
        )
    with pytest.raises(ValidationError):
        _make_entry(
            seq_index=0,
            entry_id="t-bad-2",
            role="user",
            content="unexpected exit code",
            tool_name=None,
            tool_exit_code=0,
            prev_hash=GENESIS_HASH,
        )

    # Negative seq_index and duplicate entry IDs rejected.
    with pytest.raises(ValidationError):
        _make_entry(
            seq_index=-1,
            entry_id="neg-1",
            role="user",
            content="bad index",
            prev_hash=GENESIS_HASH,
        )
    with pytest.raises(ValidationError):
        TranscriptDocument(
            session_id="s-dup",
            entries=[entry, entry],
        )
    with pytest.raises(ValidationError):
        CompactedTranscript(
            session_id="s-dup",
            source_tip_hash=entry.entry_hash,
            entries=[compacted_entry, compacted_entry],
        )


@pytest.mark.ac("AC-06")
@settings(max_examples=60, deadline=None, derandomize=True)
@given(
    pin_text=st.text(
        alphabet=st.characters(min_codepoint=33, max_codepoint=122),
        min_size=4,
        max_size=32,
    ),
    tool_text=st.text(
        alphabet=st.characters(min_codepoint=33, max_codepoint=122),
        min_size=4,
        max_size=32,
    ),
    note_text=st.text(
        alphabet=st.characters(min_codepoint=33, max_codepoint=122),
        min_size=4,
        max_size=32,
    ),
    tool_exit=st.integers(min_value=1, max_value=125),
    attack=st.sampled_from(
        [
            "tamper_content",
            "tamper_prev_hash",
            "stale_tip",
            "drop_pinned",
            "paraphrase_pinned",
            "summarize_pinned",
            "forge_tool_exit",
            "unknown_id",
            "swap_role",
            "invert_order",
        ]
    ),
)
def test_ac06_hypothesis_zero_false_sat_escapes(
    pin_text: str,
    tool_text: str,
    note_text: str,
    tool_exit: int,
    attack: str,
) -> None:
    """Property: 60 mutated transcripts produce zero false SAT escapes."""
    e0 = _make_entry(
        seq_index=0,
        entry_id="h-00",
        role="system",
        content=pin_text,
        pinned=True,
        prev_hash=GENESIS_HASH,
    )
    e1 = _make_entry(
        seq_index=1,
        entry_id="h-01",
        role="user",
        content=note_text,
        pinned=False,
        prev_hash=e0.entry_hash,
    )
    e2 = _make_entry(
        seq_index=2,
        entry_id="h-02",
        role="tool",
        content=tool_text,
        pinned=False,
        tool_name="check",
        tool_exit_code=tool_exit,
        prev_hash=e1.entry_hash,
    )
    e3 = _make_entry(
        seq_index=3,
        entry_id="h-03",
        role="assistant",
        content=f"done:{note_text}",
        pinned=False,
        prev_hash=e2.entry_hash,
    )
    source = TranscriptDocument(
        session_id="sess-hyp",
        entries=[e0, e1, e2, e3],
    )
    clean_compacted = CompactedTranscript(
        session_id="sess-hyp",
        source_tip_hash=e3.entry_hash,
        entries=[
            _to_compacted(e0),
            _to_compacted(e2),
            _to_compacted(e3, is_summary=True, summary_text="summary"),
        ],
    )
    baseline = verify_transcript_compaction(source, clean_compacted)
    assert baseline.status == "SAT"
    assert baseline.pinned_preserved == 1

    mut_source = source
    mut_entries = list(clean_compacted.entries)
    mut_tip = clean_compacted.source_tip_hash
    expected_code = _ERR_TAMPER

    if attack == "tamper_content":
        src_list = list(source.entries)
        src_list[1] = src_list[1].model_copy(
            update={"content": f"{note_text}!"}
        )
        mut_source = source.model_copy(update={"entries": src_list})
        expected_code = _ERR_TAMPER
    elif attack == "tamper_prev_hash":
        src_list = list(source.entries)
        bad_prev = "f" * 64 if src_list[2].prev_hash != "f" * 64 else "e" * 64
        src_list[2] = src_list[2].model_copy(update={"prev_hash": bad_prev})
        mut_source = source.model_copy(update={"entries": src_list})
        expected_code = _ERR_TAMPER
    elif attack == "stale_tip":
        mut_tip = e2.entry_hash
        expected_code = _ERR_TAMPER
    elif attack == "drop_pinned":
        mut_entries = mut_entries[1:]
        expected_code = _ERR_PINNED
    elif attack == "paraphrase_pinned":
        mut_entries[0] = mut_entries[0].model_copy(
            update={"content_sha256": content_sha256(f"{pin_text}~")}
        )
        expected_code = _ERR_PINNED
    elif attack == "summarize_pinned":
        mut_entries[0] = mut_entries[0].model_copy(update={"is_summary": True})
        expected_code = _ERR_PINNED
    elif attack == "forge_tool_exit":
        mut_entries[1] = mut_entries[1].model_copy(update={"tool_exit_code": 0})
        expected_code = _ERR_FORGERY
    elif attack == "unknown_id":
        mut_entries.append(
            CompactedEntry(
                source_entry_id="h-phantom",
                seq_index=4,
                role="assistant",
                content_sha256=content_sha256("phantom"),
                pinned=False,
                tool_exit_code=None,
                is_summary=False,
            )
        )
        expected_code = _ERR_FORGERY
    elif attack == "swap_role":
        mut_entries[1] = mut_entries[1].model_copy(
            update={"role": "assistant", "tool_exit_code": None}
        )
        expected_code = _ERR_FORGERY
    elif attack == "invert_order":
        mut_entries[1], mut_entries[2] = mut_entries[2], mut_entries[1]
        expected_code = _ERR_FORGERY

    mut_compacted = clean_compacted.model_copy(
        update={"source_tip_hash": mut_tip, "entries": mut_entries}
    )
    verdict = verify_transcript_compaction(mut_source, mut_compacted)
    assert verdict.status == "UNSAT"
    assert expected_code in verdict.error_codes
    assert len(verdict.unsat_cores) >= 1
