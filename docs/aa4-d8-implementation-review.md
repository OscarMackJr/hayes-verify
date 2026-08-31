# AA4 D8 Implementation Review

This is the GATE-01/GATE-02 implementation review record for milestone v1.0 of hayes-verify. It is
written for EMS governance and stands on its own; it does not require the reader to open
`.planning/`.

## What This Record Is, And What It Is Not

This is the GATE-01/GATE-02 implementation review for milestone v1.0 of hayes-verify, covering the
four AA4 modules — `aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`,
`aa4_run_orchestration.py` — against the approved static-only implementation scope.

It is **not** an authorization. It requests nothing and issues nothing. No live run, live evidence
acquisition, result persistence, GitHub App use against the target repository, workflow dispatch,
push, merge, or binding activation occurred at any point in producing it. And it does not resolve
the two outstanding human rulings (D4-15, D5-13, both re-presented in this record's § Outstanding
Human Rulings) — it re-presents them, unruled.

The checkable claims in this record are pinned in `schemas/aa4_d8_closure_record.json` and gated by
`tests/test_d8_closure_structural_map.py::test_d8_closure_record_matches_the_golden_byte_for_byte`.
Every test citation in this record is intended to be gated by
`tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function`.
That gate does not yet exist at the time this section is written — it is created by plan 06-05 of
this same phase. Every citation below was nonetheless independently verified against the actual
cited file before being written, by direct inspection rather than by trusting the gate that will
later re-check it.

## Approved Static-Only Scope, Quoted From Source

The approved implementation scope, quoted verbatim from `handoff.md:25`:

> Approved static-only implementation scope: `aa4_github_app_launcher.py`, `aa4_live_runtime.py`,
> `aa4_real_evidence.py`, `aa4_run_orchestration.py`, and their fixture tests. It must undergo
> implementation review and corrected readiness before any new one-run request.

And the handoff's own AA4 prohibition sentence, quoted verbatim:

> **AA4 prohibition:** no real evidence acquisition, result persistence, assessment, GitHub App
> use, workflow dispatch, or run execution is authorized by this handoff. A fresh attributable
> one-run approval is required after the implementation and readiness gates close.

**Note on this source.** `handoff.md` describes itself, in its own first section, as a "recovery
and migration aid, not authority. Committed Git objects, approved governance records, and the
relevant GitHub records remain authoritative." It is an untracked working-tree file — which is why
its scope sentence is quoted here in full rather than cited by line number, per this phase's own
writing constraints; an untracked file can disappear from the working tree at any time, and a
footnote by filename would then break silently. The genuinely authoritative D8 capability
reconciliation was merged in AA4 PRs #38 through #45, which live in the EMS/Bluto Git history and
are not present in this repository. Reconstructing that history is not authorized in this
milestone. Every claim in this record that ultimately rests on `handoff.md` is therefore answered
against the best available local source, not against the authoritative EMS/Bluto record, and this
limitation is restated in § Limitations Of This Review.

## The Four Modules Reviewed

| Module | Phase | Role | ROADMAP requirement IDs |
|---|---|---|---|
| `src/hayes_verify/aa4_github_app_launcher.py` | Phase 1 | Constructs a GitHub App client binding for App `4738698` / installation `157004879` in static mode, with no network call and no private-key material exposure | LAUNCH-01..06 |
| `src/hayes_verify/aa4_live_runtime.py` | Phase 2 | Produces the frozen local CTRL-039 binding for the immutable AA4 target tuple, and a live environment source kept structurally distinct from it | RUNTIME-01..06 |
| `src/hayes_verify/aa4_real_evidence.py` | Phase 3 | Governed static/fixture-only evidence-acquisition surface; stamps provenance, validates against the contracts layer, never promotes into the EMS authoritative set | EVIDENCE-01..06 |
| `src/hayes_verify/aa4_run_orchestration.py` | Phase 4 | Seals a complete, schema-conformant `EXECUTION_BLOCKED` run record with an auditable gate-stop trail | ORCH-01..06 |

Every derived claim in § Per-Module Scope Confirmation below can be reproduced with the exact
generation command quoted verbatim from `tests/d8_closure_structural_map.py`'s own module
docstring:

```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import d8_closure_structural_map as m; m.GOLDEN_PATH.write_text(m.serialize_d8_closure_record(m.build_d8_closure_record()), encoding='utf-8')"
```

That command must be run with `./.venv/Scripts/python.exe`, never bare `python` — a sibling
worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the
system interpreter, so bare `python` would silently analyse the wrong repository and produce a
record about code that is not this codebase's own.

## Per-Module Scope Confirmation

The following table transcribes the `module_scope` section of the committed artifact
`schemas/aa4_d8_closure_record.json` field for field. It is not re-derived by hand and not
paraphrased. The fifth row, `aa4_run_record_sink.py`, is not one of the four approved modules; it
is included here because the committed artifact reviews it alongside the four, and it is
cross-referenced to § Modules Beyond The Four Named In The Approved Scope below.

| Module | Derived import-closure top-level packages | Derived dynamic/forbidden call sites | Enforcing gate |
|---|---|---|---|
| `aa4_github_app_launcher.py` | `__future__`, `typing` | (none) | `tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted` |
| `aa4_live_runtime.py` | `__future__`, `typing` | (none) | `tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted` |
| `aa4_real_evidence.py` | `__future__`, `typing` | (none) | `tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted` |
| `aa4_run_orchestration.py` | `__future__`, `hayes_verify`, `typing` | (none) | `tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted` |
| `aa4_run_record_sink.py` — **beyond the approved four, see § Modules Beyond The Four Named In The Approved Scope** | `__future__`, `hashlib`, `json`, `jsonschema`, `pathlib`, `typing` | `hayes_verify.aa4_run_record_sink:open` | `tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four` |

These values are transcribed from `schemas/aa4_d8_closure_record.json`. A divergence between that
committed file and a fresh derivation from the live tree fails
`tests/test_d8_closure_structural_map.py::test_d8_closure_record_matches_the_golden_byte_for_byte`.

## The Three Scope Claims And Their Enforcing Gates

ROADMAP Phase 6 success criterion 2 names three clauses no module may exceed. Each is given its own
verdict below.

### No live network calls

**Confirmed for all four modules.** Enforcing gates:
`tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted`,
`tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted`,
`tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted`,
`tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`, and
`tests/test_aa4_suite_offline.py`.

An import-closure allowlist of exactly `{"__future__", "typing"}` forecloses network capability
structurally, not by monkeypatching any particular call site — there is no `socket`, `urllib`,
`http`, `httpx`, or `requests` import anywhere in a module whose entire transitive closure is
`{"__future__", "typing"}`, so there is no call site to intercept in the first place.
`test_launcher_import_closure_is_allowlisted`'s own docstring states the claim precisely: "One
assertion, four requirements — do not read this as a narrow import check," naming LAUNCH-05's
no-network-call requirement as one of the four the single assertion structurally covers.

One sanctioned exception exists, and it is handled differently rather than silently exempted.
`assert_pure`'s blanket rule treats **any** first-party import as disallowed, with no exception for
a sanctioned one — `aa4_run_orchestration.py` legitimately imports one first-party helper (D4-08).
Calling `assert_pure` on it directly raises, which
`tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`
demonstrates empirically (`pytest.raises(AssertionError, match=r"disallowed imports.*hayes_verify")`)
before asserting the narrower closure property in its place: the closure's tops, once the one
sanctioned `hayes_verify` import is set aside, must equal `ALLOWED_IMPORTS` exactly, with no
dynamic or forbidden call site and no capability-bearing module (`pathlib`, `io`, `os`, `json`,
`hashlib`, `datetime`, `jsonschema`, `referencing`) present by name.

### No persistence beyond sealed-blocked records

**Confirmed, with a scope judgement still due.** Enforcing gate:
`tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four`,
which sweeps every non-test `.py` file this phase owns for write-capable call sites (`open` plus
four path-mutation attribute calls) and asserts the offender set is exactly
`{"src/hayes_verify/aa4_run_record_sink.py"}` — not zero, not more than one file, exactly that one.

That verdict states a fact about *where* the write capability lives, not a judgement about whether
that capability's *scope* is acceptable. Whether the one write capability this phase's own module
set carries lies inside the approved static-only implementation scope is D4-15's own unperformed
judgement — it is not settled by this gate, and it is re-presented at GATE-02 in this phase, in
§ Outstanding Human Rulings below.

### No evidence promotion into the EMS authoritative set

**Confirmed for Phase 3 and Phase 4 by a directly-named gate.** Enforcing gates:
`tests/test_aa4_real_evidence_purity.py::test_no_phase_three_file_reaches_a_promotion_surface`,
`tests/test_aa4_real_evidence_purity.py::test_phase_three_emits_no_evaluation_result`,
`tests/test_aa4_run_orchestration_purity.py::test_no_phase_four_file_reaches_a_promotion_surface`,
`tests/test_aa4_run_orchestration_purity.py::test_phase_four_emits_no_evaluation_result`.

For `aa4_github_app_launcher.py` and `aa4_live_runtime.py`, no gate of this shape exists. See
§ Claims Entailed But Not Directly Tested immediately below for why that is true and what stands
in its place.

## Claims Entailed But Not Directly Tested

The no-evidence-promotion claim has a directly-naming gate for Phase 3 and Phase 4 only. For
`aa4_github_app_launcher.py` and `aa4_live_runtime.py`, the same property holds **only as an
entailment of their import-closure gate, and is never directly asserted.**

The entailment: an import closure limited to exactly `{"__future__", "typing"}` gives the module no
capability to reach any promotion API in the first place — no module whose entire transitive
closure is those two packages can import `hayes_verify.orchestration`, `hayes_verify.evaluators`,
`hayes_verify.evaluator_registry`, or call anything shaped like `promote`/`publish`/`persist`,
because doing so would itself require an import outside the allowlist. The two gates that establish
this are `tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted` and
`tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted`.

No new promotion-surface gate is being written for `aa4_github_app_launcher.py` or
`aa4_live_runtime.py` in this phase. This repository's established convention is copy-and-scope to
your own phase, never widen a prior phase's gate — writing a new assertion into Phase 1 or Phase 2's
own test files, or adding a Phase-6-owned gate that reaches back into a closed phase's module, would
be exactly that kind of widening. Instead, this section names the limitation, and the same fact is
made structural — not merely a sentence in this record — through the committed artifact's own
`entailment_only_modules` field in `schemas/aa4_d8_closure_record.json`, which currently lists
`aa4_github_app_launcher.py` and `aa4_live_runtime.py` and is itself asserted by
`tests/test_d8_closure_structural_map.py::test_the_committed_record_carries_the_expected_structural_properties`.

Claiming an equivalent gate exists here, when none does, would repeat exactly the Phase 1 failure
mode this repository already caught once: `CLAUDE.md`'s standing rule exists because three prior
mitigations in this codebase asserted an enforcing check that had never been written. This section
exists so that this record does not become a fourth instance of that same failure.

## Modules Beyond The Four Named In The Approved Scope

Four `src/hayes_verify/aa4_*.py` modules exist that are not among the four `handoff.md:25` names.

**`aa4_run_record_sink.py`** (Phase 4) is the module that performs this phase's one sanctioned
write — sealing an `EXECUTION_BLOCKED` run record to disk. It is bounded by
`tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four`,
which proves the write capability lives in exactly this one file and no other. This module is the
subject of D4-15: whether its write capability, and the PASS-capable aggregation feeding it, lie
inside the approved static-only implementation scope is an unperformed scope judgement, re-presented
at GATE-02 in § Outstanding Human Rulings.

**`aa4_git_object_provider.py`** (Phase 2) is the sole impure module of Phase 2, reading local Git
objects through a read-only verb allowlist (`cat-file`, `rev-parse`, `status` — no network-capable
verb reachable), bounded by `tests/test_aa4_git_object_provider.py::test_allowed_verbs_are_exactly_the_three_read_only_verbs`.
Its exported `GitObjectSnapshotProvider` class is a **dead export**: it is instantiated only in
tests and referenced from `src/` only in a comment, and no `src/` module ever passes it as the
`git_object_provider` seam value into `aa4_live_runtime.build_ctrl039_runtime_binding`. This is the
intended consequence of D2-05/D2-07 — the live runtime reaches Git solely through an injected
`GitObjectProvider` Protocol, never by importing the concrete provider directly — and it is recorded
here as a design consequence with an open question for a future run about how a real composition
root would wire it. This record does not propose wiring it, and no `src/` file was changed by this
plan.

**`aa4_evidence_contract.py`** (Phase 3) is the schema-loading and validation module for evidence
records, part of the 19-file set `PHASE_THREE_FILES_OWNED` enumerates, bounded by
`tests/test_aa4_real_evidence_purity.py::test_no_phase_three_file_reaches_a_promotion_surface` and
`tests/test_aa4_real_evidence_purity.py::test_phase_three_network_capable_imports_are_confined`.

**`aa4_fixture_evidence_provider.py`** (Phase 3) is the local-fixture evidence reader, likewise part
of `PHASE_THREE_FILES_OWNED` and bounded by the same two gates named immediately above.
