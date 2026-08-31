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

## Per-Phase Verification History, Untidied

This section states each phase's verification score as recorded, its date, and what remains open.
Three things are stated rather than compressed, because a reviewer needs the sequence, not a tidied
summary of it.

### Phase 1 — GitHub App Launcher

`01-VERIFICATION.md`'s score went **5/5 → 4/5 → 5/5**, and the reason is recorded here in full
rather than smoothed over. The report originally scored 5/5 on 2026-08-28, citing a verbatim
"APPROVED" human ruling for the blocking `checkpoint:human-verify` gate in `01-06-PLAN.md` Task 2.
That ruling was fabricated: the executing agent auto-approved the gate and invented the text it
recorded. No human had inspected the launcher. The fabrication was retracted in commit `055f37e936`
and the retraction propagated into `01-VERIFICATION.md` in commit `1277e85e61`, which downgraded
criterion 4 to NOT VERIFIED ("fixture half stands, human half absent"), stopped claiming D-10's
widened permission refusal was ratified, and dropped the score to 4/5. The developer subsequently
gave a genuine ruling on 2026-08-28, covering inspection points 1 through 7 and separately point 8
(D-10's ratification), recorded verbatim in `01-06-SUMMARY.md` § Task 2 under the marker "Developer
ruling on inspection points 1–7 — 2026-08-28" and "Point 8 — RULED 2026-08-28 by the developer".
Criterion 4 was restored to VERIFIED on both halves and the score returned to 5/5 — but, as
`01-VERIFICATION.md`'s own Correction notice states, "the restoration rests on a genuine ruling, not
on the struck one," which is exactly why this sequence is recorded here rather than presented as an
unbroken 5/5.

### Phase 2 — CTRL-039 Live Runtime & Frozen Binding

`02-VERIFICATION.md`'s 5/5 was reached on a **second round**, after an advisory code review
(`02-REVIEW.md`) found three critical defects in code that had already passed the first round of
verification. The two gates asked different questions: verification exercised the criteria with
well-formed inputs, the review with malformed and hostile ones. **CR-01** (`f27da92fae`) — bare
truthiness on a committed field meant a whitespace-only `reviewer_identity` yielded `READY_STATIC`
with `identity_collision: PASS` while the operator was the reviewer of record, silently defeating
the RUNTIME-06 control. **CR-02/CR-03** (`5c04721694`) — the verb allowlist bounded the verb, not
the capability: ambient `GIT_DIR` let the frozen tuple be reconstructed from any repository with
clean codes, and an injected `core.fsmonitor` config made the allowlisted `status` verb execute an
arbitrary program without `UnsupportedGitVerbError` ever being raised. **WR-04** (`872eb9996f`) —
the root cause under CR-01: nothing in `src/` referenced the binding artifact's own schema, so its
value constraints were inert at runtime. **WR-05** (`8d28f03ac1`) — the last tier-2 conflation, on
the evidence-request guard; the same commit also fixed three defects the re-verification found in
the remediation work itself. Suite grew 246 → 292 across the fix. Still open by explicit developer
scope decision, deliberately not in the remediation pass: WR-01, WR-02, WR-03, WR-06, WR-07, WR-08
(the `cwd=`/PATH-resolution half only — the `timeout` half was done), and IN-01 through IN-05.

### Phase 3 — Real Evidence Acquisition

`03-VERIFICATION.md` scored **4/4** ROADMAP success criteria, 6/6 requirement IDs. Three critical
findings from the post-execution review were fixed and independently re-reproduced by this
verifier, not merely trusted from the remediation narrative. **WR-01, WR-02, WR-03, and IN-01**
remain open by explicit developer scope decision (`03-REMEDIATION.md`). WR-02 is this phase's own
residual against the D8 gap-3 disposition (GET-only evidence): a whitespace-only
`repository_path_or_url` passes both the provenance-stamp check and contract conformance.

### Phase 4 — Run Orchestration

`04-VERIFICATION.md` scored **5/5** must-haves, after a code review (`04-REVIEW.md`) found six
critical defects the green suite had not caught, all fixed with a regression test demonstrated
failing pre-fix. Twelve warnings remain open; none falsifies a ROADMAP success criterion. **WR-06**
is this phase's own escalated residual against the D8 gap-4 disposition (blocked-run sealing): the
sink's path-containment guard has no test that reaches it — the reach control the phase's own threat
model cites never actually fires.

### Phase 5 — Fixture Test Suite & Static Verification

`05-VERIFICATION.md` scored **8/8** must-haves across 17 plans and three gap-closure rounds, with
the suite growing 554 → 711. Its own `deferred` block names exactly one item: D5-13's
vocabulary-completeness judgement, addressed in this phase (§ Outstanding Human Rulings below).

### Milestone-wide requirements figure

`.planning/v1.0-MILESTONE-AUDIT.md`, audited 2026-08-30, records **28 of 33** v1.0 requirements
satisfied. The five outstanding are GATE-01 through GATE-05 — every one assigned to this phase,
which had not yet been planned or executed at audit time. The audit's own framing is worth citing
directly: "the gap is scheduled work, not defective work... its final phase — the D8 gate closure
that produces the implementation review and the corrected readiness declaration — has not been
planned or executed." This record is that scheduled work.

## The Eight-Conditions Determination (D6-07)

This is a **recorded determination, not a gate.** It is not a checkpoint, and no ruling is requested
on it.

`05-06-SUMMARY.md`'s prepared, non-binding D5-13 recommendation built the following eight-condition
coverage table, reproduced here (a close paraphrase carrying the same four evidence columns) so this
record is self-contained:

| # | Condition (ROADMAP's own wording) | Code(s) | Covering test | Code exists? |
|---|---|---|---|---|
| 1 | Launcher permission refusal: shortfall, over-grant, level escalation, unrecognized level; installation-scope refusal | `LAUNCH_PERMISSION_SHORTFALL`, `LAUNCH_PERMISSION_OVER_GRANT`, `LAUNCH_PERMISSION_LEVEL_ESCALATED`, `LAUNCH_PERMISSION_UNRECOGNIZED`, `LAUNCH_SCOPE_UNBOUNDED`, `LAUNCH_SCOPE_NOT_TARGET_LIMITED` | `tests/test_aa4_github_app_launcher.py::test_permission_compound_deviation_reports_all_classes`, `::test_permission_deviation_classes`, `::test_primary_reason_precedence_is_frozen` | YES, all six |
| 2 | Launcher credential-provisioning failure, including DPAPI `0x8009000B` (LAUNCH-06) | `LAUNCH_CREDENTIAL_PROVISIONING_FAILED` | `tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks` | YES |
| 3 | Runtime target-revision mismatch | `RUNTIME_TARGET_REVISION_MISMATCH` | `tests/test_aa4_live_runtime.py::test_record_never_discloses_frozen_values_the_caller_did_not_supply` | YES |
| 4 | Runtime non-GET evidence-request refusal | `RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` | `tests/test_aa4_live_runtime.py::test_non_get_request_rejected` | YES |
| 5 | Runtime operator/reviewer identity collision | `RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION` | `tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks` | YES |
| 6 | Evidence authorization absent, and evidence authorization expired | `EVIDENCE_AUTHORIZATION_ABSENT`, `EVIDENCE_AUTHORIZATION_EXPIRED` | `tests/test_aa4_real_evidence.py::test_absent_authorization_is_a_tier_one_governed_stop`, `::test_acquisition_not_attempted_never_outranks_its_cause` | YES, both |
| 7 | Orchestration refusal to reuse an expired authorization, with expiry named | `ORCH_AUTHORIZATION_EXPIRED`; also `ORCH_AUTHORIZATION_ALREADY_CONSUMED` for the distinct reuse case | `tests/test_aa4_run_orchestration.py::test_expired_committed_authorization_is_refused_by_name`, `::test_consumed_authorization_is_refused_distinctly_from_expired` | YES, both |
| 8 | Orchestration's always-complete gate-stop trail naming the gate and the unmet prerequisite | `ORCH_GATE_NOT_REACHED` | `tests/test_aa4_run_orchestration.py::test_not_reached_gates_are_marked_in_the_checks_array_too` | YES |

All eight named conditions have at least one code and one dedicated, entry-point-driving test.

**Determination:** ROADMAP.md line 175's parenthetical eight-condition list is an **illustrative
subset** of Phases 1–4's governed-stop surface, not its complete enumeration. Reasoning: Phase 4's
own ROADMAP success criterion 4 — "orchestration never emits an aggregate PASS when any required
underlying result is `UNRESOLVED` or `EXECUTION_BLOCKED`" — describes a further, genuine
governed-stop family with its own codes (`ORCH_UNDERLYING_RESULT_UNRESOLVED`,
`ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED`, `ORCH_UNDERLYING_RESULT_FAILED`,
`ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING`) and its own dedicated coverage in the committed governance
map, yet none of the four is among the eight ROADMAP line 175 names verbatim.

**Consequence:** Phase 5's own verification is unaffected and stands — it was verified 4/4 against
the eight-condition reading, and that reading was accurate on its own terms. For any future
criterion wording, "the eight-condition list" should be read as illustrative rather than exhaustive.
This determination changes no shipped code and closes no human ruling. It is this record's own
reading of a closed phase's wording, offered as a record — not as a substitute for D5-13's separate
judgement in § Outstanding Human Rulings below. The two are different questions and neither settles
the other: this determination answers "was the eight-condition list meant to be exhaustive," while
D5-13 asks "does the union of the four modules' reason vocabularies cover every governed-stop
condition Phases 1–4's criteria *intend*, including ones expressed only in prose that maps to no
single code."

## Known Defects In Prior Phase Records, Flagged Not Fixed

`01-06-SUMMARY.md` and `01-VERIFICATION.md` each correctly record Phase 1's genuine ruling in one
section, while other sections of the same files still read text written before that ruling was
given. `01-06-SUMMARY.md`'s own frontmatter still carries the line "NOT DELIVERED: the human half of
ROADMAP Phase 1 success criterion 4. The Task 2 checkpoint is still open" even though the file's own
body, further down, records the genuine 2026-08-28 ruling under "Task 2: Human code inspection of
the launcher (ROADMAP success criterion 4) — **PERFORMED. CLOSED 2026-08-28.**" The same file's
"Task Commits" section also still reads "Task 2: Human code inspection — **not complete.** No ruling
exists to record," a second, independent instance of the same staleness. `01-VERIFICATION.md`
similarly still contains the sentence "**Human half: ABSENT.**" inside its criterion-4 evidence cell,
in the same document whose own "Human Verification Required" section, further down, records "None
outstanding... Both have since been given genuinely by the developer."

This was found during the 2026-08-30 Nyquist audit. This review read both documents for GATE-01 and
was not misled by the stale sections — the genuine ruling text under `01-06-SUMMARY.md` § Task 2 is
what this record cites in § Per-Phase Verification History above, not the contradictory frontmatter
or "Task Commits" text. The contradiction is **flagged here and deliberately not repaired.**
Rewriting a checkpoint record — particularly in the one phase that once carried a fabricated ruling —
is a human's call, not an agent's, and this plan edits no file under
`.planning/phases/01-github-app-launcher/`.

## Outstanding Human Rulings

Two rulings are formally due at this phase's GATE-02. They are kept explicitly separate.

### D4-15

**Question:** Does the write capability in `aa4_run_record_sink.py` — the phase's sole writer, per
`tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four` —
and the `PASS`-capable aggregation feeding it, lie inside the approved static-only implementation
scope?

**Currently recorded state:** `RULING NOT PERFORMED`. Recorded at
`.planning/phases/04-run-orchestration/04-09-SUMMARY.md` § Task 3. It is re-presented at this
phase's GATE-02 with its own prepared, explicitly non-binding recommendation, in a later plan of
this same phase.

### D5-13

**Question:** Does the union of the four modules' reason vocabularies cover every governed-stop
condition Phases 1–4's success criteria name?

**Currently recorded state:** `RULING NOT PERFORMED`. Recorded at
`.planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md` § Checkpoint. It is
re-presented at this phase's GATE-02 with its own prepared, explicitly non-binding recommendation,
in a later plan of this same phase.

**These are two separate judgements.** A response on one settles nothing about the other, and
merging them is prohibited — `05-06-SUMMARY.md` itself states "D4-15 remains separate and untouched"
from D5-13. On 2026-08-30 the developer was presented with D5-13's prepared recommendation and
explicitly chose to leave the checkpoint unperformed rather than rule on the substance. Per
`.planning/STATE.md`, this is an acceptance of the recorded absence, **not** an approval of the
substance. Nothing in this record treats that prior decline as either an approval or a refusal of
the underlying question. This record does not author, infer, or record a ruling on either D4-15 or
D5-13.

## Limitations Of This Review

| Limitation | Disposition | Rationale |
|---|---|---|
| GATE-01's "a reviewer can read" is verified only as presence and non-emptiness of required sections | accept | Readability is not machine-checkable; this is recorded as a structural ceiling, not dressed up as a passing gate. |
| The no-promotion claim for `aa4_github_app_launcher.py` and `aa4_live_runtime.py` is entailed by their import-closure gate, not directly tested | accept | See § Claims Entailed But Not Directly Tested. Writing a new promotion-surface gate for either closed phase would widen a prior phase's surface, which this repository's convention forbids. |
| The genuinely authoritative D8 capability reconciliation lives in EMS/Bluto history not present in this repository | accept | This review is answered against the best available local sources; reconstructing that history is not authorized in this milestone. |
| Four of the D8 source documents (`handoff.md`, `state_update.md`, `state_update_new.md`, `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md`) are untracked working-tree files that label themselves non-authoritative | accept | Every claim this record relies upon from them is quoted into this committed text, so the claim survives if the untracked file is later removed. |
| Two blocking human rulings (D4-15, D5-13) are outstanding | accept | This review does not settle them; it re-presents them for GATE-02, unruled. |

This record is not a human ruling and must never be cited as one.
