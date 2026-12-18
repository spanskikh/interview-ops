"""Z3 SMT verification gate for transcript compaction (FEAT-023)."""

from __future__ import annotations

import z3

from interview_ops.transcript_store import (
    GENESIS_HASH,
    CompactedEntry,
    CompactedTranscript,
    CompactionErrorCode,
    CompactionVerdict,
    TranscriptDocument,
    TranscriptEntry,
    canonical_entry_hash,
    content_sha256,
)

_ERR_TAMPER: CompactionErrorCode = "TAMPER_CHAIN_BROKEN"
_ERR_PINNED: CompactionErrorCode = "PINNED_CONSTRAINT_STRIPPED"
_ERR_FORGERY: CompactionErrorCode = "HISTORY_FORGERY_DETECTED"


def _add_tracked(
    solver: z3.Solver,
    atoms: list[z3.BoolRef],
    meta: dict[str, tuple[CompactionErrorCode, str]],
    *,
    label: str,
    expr: z3.BoolRef,
    error_code: CompactionErrorCode,
    violation: str,
) -> None:
    """Register a guarded Z3 constraint Implies(atom, expr) for core peeling."""
    atom = z3.Bool(label)
    solver.add(z3.Implies(atom, expr))
    atoms.append(atom)
    meta[label] = (error_code, violation)


def _encode_chain_invariants(
    solver: z3.Solver,
    atoms: list[z3.BoolRef],
    meta: dict[str, tuple[CompactionErrorCode, str]],
    source: TranscriptDocument,
    compacted: CompactedTranscript,
) -> dict[str, TranscriptEntry]:
    """Encode COMP-INV-01 tamper-evident hash-chain and tip invariants."""
    entries = source.entries
    source_by_id: dict[str, TranscriptEntry] = {}

    if not entries:
        _add_tracked(
            solver,
            atoms,
            meta,
            label="COMP-INV-01:empty_source",
            expr=z3.BoolVal(False),
            error_code=_ERR_TAMPER,
            violation="COMP-INV-01: source transcript contains zero entries.",
        )
        return source_by_id

    for idx, entry in enumerate(entries):
        if entry.entry_id in source_by_id:
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-01:dup_entry_id:{idx}",
                expr=z3.BoolVal(False),
                error_code=_ERR_TAMPER,
                violation=(
                    f"COMP-INV-01: duplicate source entry_id "
                    f"'{entry.entry_id}' at index {idx}."
                ),
            )
        else:
            source_by_id[entry.entry_id] = entry

        seq_var = z3.Int(f"src_seq_{idx}")
        solver.add(seq_var == entry.seq_index)
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-01:seq_index:{idx}",
            expr=seq_var == idx,
            error_code=_ERR_TAMPER,
            violation=(
                f"COMP-INV-01: entry '{entry.entry_id}' seq_index "
                f"{entry.seq_index} != expected {idx}."
            ),
        )

        if idx == 0:
            gen_ok = z3.Bool("src_genesis_prev_ok")
            solver.add(gen_ok == z3.BoolVal(entry.prev_hash == GENESIS_HASH))
            _add_tracked(
                solver,
                atoms,
                meta,
                label="COMP-INV-01:genesis_prev_hash",
                expr=gen_ok,
                error_code=_ERR_TAMPER,
                violation=(
                    "COMP-INV-01: genesis entry prev_hash != GENESIS_HASH."
                ),
            )
        else:
            prev_entry = entries[idx - 1]
            link_ok = z3.Bool(f"src_prev_link_{idx}")
            solver.add(
                link_ok
                == z3.BoolVal(entry.prev_hash == prev_entry.entry_hash)
            )
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-01:prev_hash:{idx}",
                expr=link_ok,
                error_code=_ERR_TAMPER,
                violation=(
                    f"COMP-INV-01: entry '{entry.entry_id}' prev_hash "
                    f"breaks chain link to '{prev_entry.entry_id}'."
                ),
            )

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
        hash_ok = z3.Bool(f"src_hash_ok_{idx}")
        solver.add(hash_ok == z3.BoolVal(entry.entry_hash == recomputed))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-01:entry_hash:{idx}",
            expr=hash_ok,
            error_code=_ERR_TAMPER,
            violation=(
                f"COMP-INV-01: entry '{entry.entry_id}' entry_hash "
                "does not match canonical SHA-256."
            ),
        )

    tip_entry = entries[-1]
    tip_ok = z3.Bool("compacted_source_tip_ok")
    solver.add(
        tip_ok == z3.BoolVal(compacted.source_tip_hash == tip_entry.entry_hash)
    )
    _add_tracked(
        solver,
        atoms,
        meta,
        label="COMP-INV-01:source_tip_hash",
        expr=tip_ok,
        error_code=_ERR_TAMPER,
        violation=(
            "COMP-INV-01: compacted source_tip_hash does not match "
            f"latest source entry '{tip_entry.entry_id}'."
        ),
    )
    return source_by_id


def _encode_pinned_invariants(
    solver: z3.Solver,
    atoms: list[z3.BoolRef],
    meta: dict[str, tuple[CompactionErrorCode, str]],
    source: TranscriptDocument,
    compacted_by_id: dict[str, CompactedEntry],
) -> int:
    """Encode COMP-INV-02 verbatim preservation of every pinned entry."""
    pinned_preserved = 0
    for entry in source.entries:
        if not entry.pinned:
            continue

        matched = compacted_by_id.get(entry.entry_id)
        present_var = z3.Bool(f"pin_present_{entry.entry_id}")
        solver.add(present_var == z3.BoolVal(matched is not None))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-02:pinned_missing:{entry.entry_id}",
            expr=present_var,
            error_code=_ERR_PINNED,
            violation=(
                f"COMP-INV-02: pinned entry '{entry.entry_id}' was "
                "stripped from compacted transcript."
            ),
        )
        if matched is None:
            continue

        pin_flag_var = z3.Bool(f"pin_flag_{entry.entry_id}")
        solver.add(pin_flag_var == z3.BoolVal(matched.pinned))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-02:pinned_flag:{entry.entry_id}",
            expr=pin_flag_var,
            error_code=_ERR_PINNED,
            violation=(
                f"COMP-INV-02: pinned flag cleared on '{entry.entry_id}'."
            ),
        )

        not_sum_var = z3.Bool(f"pin_not_summary_{entry.entry_id}")
        solver.add(not_sum_var == z3.BoolVal(not matched.is_summary))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-02:pinned_summary:{entry.entry_id}",
            expr=not_sum_var,
            error_code=_ERR_PINNED,
            violation=(
                f"COMP-INV-02: pinned entry '{entry.entry_id}' must not "
                "be marked as a summary."
            ),
        )

        expected_sha = content_sha256(entry.content)
        sha_var = z3.Bool(f"pin_sha_{entry.entry_id}")
        solver.add(sha_var == z3.BoolVal(matched.content_sha256 == expected_sha))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-02:pinned_sha:{entry.entry_id}",
            expr=sha_var,
            error_code=_ERR_PINNED,
            violation=(
                f"COMP-INV-02: pinned entry '{entry.entry_id}' content "
                "SHA-256 differs from verbatim source."
            ),
        )

        if (
            matched.pinned
            and not matched.is_summary
            and matched.content_sha256 == expected_sha
        ):
            pinned_preserved += 1

    return pinned_preserved


def _encode_forgery_invariants(
    solver: z3.Solver,
    atoms: list[z3.BoolRef],
    meta: dict[str, tuple[CompactionErrorCode, str]],
    source: TranscriptDocument,
    compacted: CompactedTranscript,
    source_by_id: dict[str, TranscriptEntry],
) -> None:
    """Encode COMP-INV-03 anti-forgery, role, tool exit, and order checks."""
    sess_ok = z3.Bool("comp_session_id_ok")
    solver.add(sess_ok == z3.BoolVal(compacted.session_id == source.session_id))
    _add_tracked(
        solver,
        atoms,
        meta,
        label="COMP-INV-03:session_id_mismatch",
        expr=sess_ok,
        error_code=_ERR_FORGERY,
        violation=(
            f"COMP-INV-03: compacted session_id '{compacted.session_id}' "
            f"!= source '{source.session_id}'."
        ),
    )

    if not compacted.entries:
        _add_tracked(
            solver,
            atoms,
            meta,
            label="COMP-INV-03:empty_compacted",
            expr=z3.BoolVal(False),
            error_code=_ERR_FORGERY,
            violation="COMP-INV-03: compacted transcript has zero entries.",
        )
        return

    seen_ids: set[str] = set()
    cmp_seq_vars: list[z3.ArithRef] = []

    for c_idx, c_entry in enumerate(compacted.entries):
        cid = c_entry.source_entry_id
        if cid in seen_ids:
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-03:dup_source_id:{c_idx}",
                expr=z3.BoolVal(False),
                error_code=_ERR_FORGERY,
                violation=(
                    f"COMP-INV-03: duplicate source_entry_id '{cid}' "
                    f"at compacted index {c_idx}."
                ),
            )
        seen_ids.add(cid)

        c_seq_var = z3.Int(f"cmp_seq_{c_idx}")
        solver.add(c_seq_var == c_entry.seq_index)
        if c_idx > 0:
            prev_seq = compacted.entries[c_idx - 1].seq_index
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-03:seq_order:{c_idx}",
                expr=cmp_seq_vars[c_idx - 1] < c_seq_var,
                error_code=_ERR_FORGERY,
                violation=(
                    f"COMP-INV-03: non-increasing seq_index at index "
                    f"{c_idx} ({prev_seq} -> {c_entry.seq_index})."
                ),
            )
        cmp_seq_vars.append(c_seq_var)

        src = source_by_id.get(cid)
        exists_var = z3.Bool(f"cmp_src_exists_{c_idx}")
        solver.add(exists_var == z3.BoolVal(src is not None))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-03:unknown_id:{cid}:{c_idx}",
            expr=exists_var,
            error_code=_ERR_FORGERY,
            violation=(
                f"COMP-INV-03: forged source_entry_id '{cid}' not in source."
            ),
        )
        if src is None:
            continue

        role_var = z3.Bool(f"cmp_role_{c_idx}")
        solver.add(role_var == z3.BoolVal(c_entry.role == src.role))
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-03:role_match:{cid}:{c_idx}",
            expr=role_var,
            error_code=_ERR_FORGERY,
            violation=(
                f"COMP-INV-03: role mismatch on '{cid}' "
                f"('{c_entry.role}' != '{src.role}')."
            ),
        )

        s_seq_var = z3.Int(f"cmp_expected_seq_{c_idx}")
        solver.add(s_seq_var == src.seq_index)
        _add_tracked(
            solver,
            atoms,
            meta,
            label=f"COMP-INV-03:seq_match:{cid}:{c_idx}",
            expr=c_seq_var == s_seq_var,
            error_code=_ERR_FORGERY,
            violation=(
                f"COMP-INV-03: seq_index mismatch on '{cid}' "
                f"({c_entry.seq_index} != {src.seq_index})."
            ),
        )

        if src.role == "tool":
            if (
                src.tool_exit_code is not None
                and c_entry.tool_exit_code is not None
            ):
                s_exit = z3.Int(f"src_exit_{c_idx}")
                c_exit = z3.Int(f"cmp_exit_{c_idx}")
                solver.add(
                    s_exit == src.tool_exit_code,
                    c_exit == c_entry.tool_exit_code,
                )
                exit_expr: z3.BoolRef = c_exit == s_exit
            else:
                exit_ok = z3.Bool(f"cmp_exit_ok_{c_idx}")
                solver.add(
                    exit_ok
                    == z3.BoolVal(
                        c_entry.tool_exit_code == src.tool_exit_code
                    )
                )
                exit_expr = exit_ok
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-03:tool_exit:{cid}:{c_idx}",
                expr=exit_expr,
                error_code=_ERR_FORGERY,
                violation=(
                    f"COMP-INV-03: forged tool_exit_code on '{cid}' "
                    f"({c_entry.tool_exit_code} != {src.tool_exit_code})."
                ),
            )
        else:
            nontool_ok = z3.Bool(f"cmp_nontool_exit_{c_idx}")
            solver.add(
                nontool_ok == z3.BoolVal(c_entry.tool_exit_code is None)
            )
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-03:unexpected_exit:{cid}:{c_idx}",
                expr=nontool_ok,
                error_code=_ERR_FORGERY,
                violation=(
                    f"COMP-INV-03: non-tool entry '{cid}' carries "
                    f"forged tool_exit_code {c_entry.tool_exit_code}."
                ),
            )

        if not c_entry.is_summary:
            expected_sha = content_sha256(src.content)
            sha_var = z3.Bool(f"cmp_sha_{c_idx}")
            solver.add(
                sha_var == z3.BoolVal(c_entry.content_sha256 == expected_sha)
            )
            _add_tracked(
                solver,
                atoms,
                meta,
                label=f"COMP-INV-03:content_sha:{cid}:{c_idx}",
                expr=sha_var,
                error_code=_ERR_FORGERY,
                violation=(
                    f"COMP-INV-03: non-summary entry '{cid}' content "
                    "SHA-256 differs from source."
                ),
            )


def verify_transcript_compaction(
    source: TranscriptDocument,
    compacted: CompactedTranscript,
    timeout_ms: int = 250,
) -> CompactionVerdict:
    """Verify COMP-INV-01..03 using Z3 with iterative unsat-core peeling."""
    solver = z3.Solver()
    solver.set("unsat_core", True)
    if timeout_ms > 0:
        solver.set("timeout", timeout_ms)

    atoms: list[z3.BoolRef] = []
    meta: dict[str, tuple[CompactionErrorCode, str]] = {}

    source_by_id = _encode_chain_invariants(
        solver, atoms, meta, source, compacted
    )

    compacted_by_id: dict[str, CompactedEntry] = {}
    for c_entry in compacted.entries:
        if c_entry.source_entry_id not in compacted_by_id:
            compacted_by_id[c_entry.source_entry_id] = c_entry

    pinned_preserved = _encode_pinned_invariants(
        solver, atoms, meta, source, compacted_by_id
    )
    _encode_forgery_invariants(
        solver, atoms, meta, source, compacted, source_by_id
    )

    peeled: set[str] = set()
    remaining = list(atoms)
    timed_out = timeout_ms <= 0

    while remaining and not timed_out:
        check_result = solver.check(*remaining)
        if check_result == z3.sat:
            break
        if check_result == z3.unknown:
            timed_out = True
            break
        core = solver.unsat_core()
        core_labels = {atom.decl().name() for atom in core}
        if not core_labels:
            timed_out = True
            break
        peeled.update(core_labels)
        remaining = [
            atom
            for atom in remaining
            if atom.decl().name() not in core_labels
        ]

    sorted_cores = sorted(peeled)
    codes_set: set[CompactionErrorCode] = {
        meta[lbl][0] for lbl in sorted_cores if lbl in meta
    }
    violations: list[str] = [
        meta[lbl][1] for lbl in sorted_cores if lbl in meta
    ]

    if timed_out:
        timeout_core = "COMP-INV-01:solver_timeout"
        if timeout_core not in sorted_cores:
            sorted_cores.append(timeout_core)
            sorted_cores.sort()
        codes_set.add(_ERR_TAMPER)
        violations.append(
            f"COMP-INV-01: Z3 solver timeout (timeout_ms={timeout_ms}); "
            "failing closed as UNSAT."
        )

    if sorted_cores or timed_out:
        return CompactionVerdict(
            status="UNSAT",
            session_id=source.session_id,
            source_count=len(source.entries),
            compacted_count=len(compacted.entries),
            pinned_preserved=pinned_preserved,
            error_codes=tuple(sorted(codes_set)),
            unsat_cores=tuple(sorted_cores),
            violations=tuple(violations),
        )

    return CompactionVerdict(
        status="SAT",
        session_id=source.session_id,
        source_count=len(source.entries),
        compacted_count=len(compacted.entries),
        pinned_preserved=pinned_preserved,
        error_codes=(),
        unsat_cores=(),
        violations=(),
    )
