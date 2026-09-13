# Phase 18 Close Measurements

Written by plan `18-07`, the phase's closing plan. Every value below is produced by the command
shown beside it, re-run at close (not carried forward from any earlier plan's SUMMARY). Run date
and HEAD commit are recorded once here and apply to every section unless a section states
otherwise.

**Run date:** 2026-09-13 (UTC timestamp of the first re-measurement: `2026-09-13T03:13:19Z`)
**HEAD at measurement time:** `8c0ae561f6cbda67c2fa30758c69c9aab9fe5cf3`

## A Absence re-check

Command:

```
./.venv/Scripts/python.exe -c "from pathlib import Path; import os; from hayes_verify.demo0_git_reader import path_git_state; from hayes_verify.demo0_source_classifier import classify_from_git_state; r=Path('.').resolve(); print('DIR_EXISTS', (r/'contracts'/'authority_candidates').exists()); ps=['contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json','contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json']; [print(p, classify_from_git_state(p, path_git_state(p, repository_root=r))['classification'], classify_from_git_state(p, path_git_state(p, repository_root=r))['reason']) for p in ps]"
```

Verbatim output:

```
DIR_EXISTS False
contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json UNRESOLVED SOURCE_PATH_ABSENT
contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json UNRESOLVED SOURCE_PATH_ABSENT
```

**Outcome: the first named branch.** `contracts/authority_candidates/` still does not exist, and
both roadmap-named paths still classify `UNRESOLVED` / `SOURCE_PATH_ABSENT`, exactly as measured
at plan time (2026-09-12, recorded in `18-CONTEXT.md`'s Code Context table and re-confirmed in
`18-01-PLAN.md`'s `<interfaces>` block). The committed artifact's `absent_candidate_contracts`
block (`generated/demo/demo_0_runtime_gap_matrix.json`, written by plan `18-04`) remains accurate
as of this date; no staleness branch applies.

No unrelated Wave 2D commit created the directory between planning and this close-time
re-measurement, discharging `18-RESEARCH.md`'s Open Question 2.

## B Candidate surface at close

Command:

```
./.venv/Scripts/python.exe -c "from pathlib import Path; import hayes_verify.demo0_runtime_gap_matrix as g; r=Path('.').resolve(); d=tuple(x['path'] for x in g.derive_aa4_candidate_surface(repository_root=r)); print('DRIFT', g.candidate_surface_drift(d, g.DECLARED_AA4_CANDIDATE_SURFACE)); print('MEMBERS', len(d))"
```

Verbatim output:

```
DRIFT ((), ())
MEMBERS 5
```

Full member list, with classification, reason and admitted flag (re-derived this session,
`derive_aa4_candidate_surface(repository_root=...)`):

| Path | Classification | Reason | `authority_admitted` |
|---|---|---|---|
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_and_typed_source_recovery_contract.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `false` |
| `contracts/authority_candidates/aa4/aa4_d5_d8_launcher_typed_source_scope_correction.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_ABSENT` | `false` |
| `generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json` | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `false` |
| `generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidate.json` | `UNRESOLVED` | `SOURCE_PATH_GITIGNORED` | `false` |
| `schemas/aa4_release_approver_authority.schema.json` | `CANDIDATE` | `SOURCE_UNTRACKED` | `false` |

Drift tuple `((), ())` -- zero drift in both directions, identical to plan `18-05`'s own measured
result. A non-empty drift at close would be a finding, not something to fix by editing the
declared list; none was found.

## C Reuse and gap values at close

### C1. The fourteen reuse rows

Re-derived from the committed `generated/demo/demo_0_component_reuse_matrix.json` (byte-stability
proven in the section below):

| spec_item | spec_phrase | classification | precedence_arm |
|---|---|---|---|
| 1 | target binding | GENERALIZE | HARD_BOUND_TO_FROZEN_TARGET |
| 2 | reviewer authority | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 3 | evidence acquisition contract | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 4 | GitHub read-only client | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 5 | GitHub App launcher | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 6 | typed evidence sources | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 7 | frozen local Git-object evidence | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 8 | runtime binding | GENERALIZE | HARD_BOUND_TO_FROZEN_TARGET |
| 9 | governed result contract | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |
| 10 | one-run authorization | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 11 | run-consumption semantics | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 12 | blocked-run persistence | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |
| 13 | live evaluator | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 14 | evidence/result persistence | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |

**Six-state distribution:** `REUSE_AS_IS` 3, `GENERALIZE` 2, `REFERENCE_PATTERN_ONLY` 4,
`BLOCKED_PENDING_AUTHORITY` 5, `SUPERSEDED` 0, `NOT_RELEVANT_TO_DEMO` 0 -- identical to plan
`18-01`'s own measured result and unchanged across plans `18-02`, `18-06`.

### C2. The three gap statuses

Re-derived from the committed `generated/demo/demo_0_runtime_gap_matrix.json`:

| gap_number | status | status_arm |
|---|---|---|
| 1 | PARTIALLY_RESOLVED | SOME_SATISFIED |
| 2 | RESOLVED | ALL_SATISFIED |
| 3 | PARTIALLY_RESOLVED | RULING_OPEN_CAPS_AT_PARTIAL |

### C3. Every `(criterion_id, outcome)` pair

| criterion_id | outcome |
|---|---|
| G1-C1 | NOT_SATISFIED |
| G1-C2 | NOT_SATISFIED |
| G1-C3 | SATISFIED |
| G2-C1 | SATISFIED |
| G2-C2 | SATISFIED |
| G2-C3 | SATISFIED |
| G3-C1 | SATISFIED |
| G3-C2 | NOT_SATISFIED |
| G3-C3 | OPEN_PENDING_UNPERFORMED_RULING |

### C4. `criteria_disagreements`

```
[]
```

Empty, identical to plan `18-04`'s measured result -- gap 3's derived status
(`PARTIALLY_RESOLVED`) matches D18-12's expected shape, so the auto-populated field stays empty.
(Gap 2's `RESOLVED` result disagrees with `18-CONTEXT.md`'s *general* phase-wide framing, which is
recorded in prose in `18-04-SUMMARY.md`'s key-decisions, not in this auto-populated field -- see
that SUMMARY for the full reasoning, restated at no change here.)

### C5. Both artifacts byte-stable

Command:

```
./.venv/Scripts/python.exe -c "import hashlib, pathlib, subprocess, sys; ms=['hayes_verify.demo0_component_reuse_matrix','hayes_verify.demo0_runtime_gap_matrix']; ps=['generated/demo/demo_0_component_reuse_matrix.json','generated/demo/demo_0_runtime_gap_matrix.json']; before=[hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest() for p in ps]; [subprocess.run([sys.executable,'-m',m],check=True) for m in ms]; after=[hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest() for p in ps]; print('STABLE', before==after)"
```

Verbatim output:

```
STABLE True
```

Both modules were re-run and both artifacts' bytes are unchanged before and after.

### C6. G2-C1 prose/facts reconciliation (orchestrator finding, wave 4)

The orchestrator's wave-4 finding is confirmed: gap 2's criterion `G2-C1`'s `reason` string names
"a git-object-reconstructed frozen target binding and a live environment source" (i.e.
`FrozenTargetBinding` + `LiveEnvironmentSource`), while its own `facts.combined_in` records
`["EvidenceRequest", "LiveEnvironmentSource"]`. The two disagree about which pair is combined;
`facts.typed_source_classes` lists all three (`FrozenTargetBinding`, `LiveEnvironmentSource`,
`EvidenceRequest`).

**Root cause, measured directly against `src/hayes_verify/aa4_live_runtime.py`'s
`build_ctrl039_runtime_binding` this session:**
`representation_carries_two_or_more_typed_sources` (in
`src/hayes_verify/demo0_runtime_gap_matrix.py`) computes `combined_in` by a naive substring
search -- it checks which of the module-level `NamedTuple` class names appear literally inside
`build_ctrl039_runtime_binding`'s own `ast.get_source_segment` text. `"EvidenceRequest"` and
`"LiveEnvironmentSource"` both appear literally (as parameter type annotations, and
`LiveEnvironmentSource` again in the runtime guard `type(live_environment_source) is
LiveEnvironmentSource` at that function's line ~764). `"FrozenTargetBinding"` does **not** appear
literally anywhere in that function's own source: the frozen binding arrives via `binding, ... =
reconstruct_frozen_target_binding(git_object_provider)` -- a call to a different, lowercase-named
function -- and the runtime type-check `type(value) is FrozenTargetBinding` lives in a separate
function, `describe_frozen_target_binding` (line 318), which `build_ctrl039_runtime_binding` never
calls.

**Which reading is correct against the code:** the `reason` prose is the semantically accurate
one. The record `build_ctrl039_runtime_binding` actually returns carries two distinctly-typed
sources as first-class, separately-keyed fields in its `detail` block: `detail["binding"]`
(derived from the reconstructed `FrozenTargetBinding`-typed value) and `detail["live_source"]`
(derived from the `LiveEnvironmentSource`-typed value, behind the `type(...) is
LiveEnvironmentSource` guard). `evidence_request` (typed `EvidenceRequest`) is consumed only as an
*input* to `_check_request_method`, which folds its verdict into the `checks`/`reasons` lists --
it is never carried in `detail` as its own distinctly-typed, separately-keyed field the way
`binding` and `live_source` are. So the record genuinely combines `FrozenTargetBinding` and
`LiveEnvironmentSource`, exactly as the `reason` string says; `facts.combined_in`'s
`EvidenceRequest` entry is a false positive of the naive substring heuristic (it is textually
present as a parameter annotation, but not "combined" as a typed source in the returned record in
the sense G2-C1 asks about), and the same heuristic's omission of `FrozenTargetBinding` is a false
negative (it is combined in the record, but only reachable through an indirect function call the
textual scan does not follow).

**Effect on G2-C1's outcome and gap 2's status: none.** `combined_in` has length 2 either way
(`{EvidenceRequest, LiveEnvironmentSource}` as measured, or the code-accurate
`{FrozenTargetBinding, LiveEnvironmentSource}`), so `len(combined_in) >= 2` holds under either
reading and `G2-C1` classifies `SATISFIED` regardless. Gap 2's `RESOLVED` / `ALL_SATISFIED` result
is unaffected and is **not** changed by this finding, per this plan's own binding instruction.

**Disposition:** correcting `representation_carries_two_or_more_typed_sources`'s extraction logic
(to follow the indirect `reconstruct_frozen_target_binding` call, or to derive `combined_in` from
the record's own returned keys rather than from a source-text substring scan) touches
`src/hayes_verify/demo0_runtime_gap_matrix.py` and would require regenerating
`generated/demo/demo_0_runtime_gap_matrix.json` -- neither file is in this plan's declared
`files_modified` list (frontmatter: `tests/test_demo0_component_reuse_matrix.py`,
`18-RECONCILIATION-DECISIONS.md`, `18-CLOSE-MEASUREMENTS.md` only), and Task 1 § A's own
instruction for a comparable close-time finding ("do not regenerate the artifact silently...leave
the correction to a gap-closure plan") sets the precedent this finding follows. **Recorded here
and in `18-RECONCILIATION-DECISIONS.md`'s appended section as a disclosed, measured, resolved
inconsistency, left for a future gap-closure plan to correct in code.**

## D Phase surface diff

Base commit (the commit immediately before plan `18-01`'s first commit, confirmed via
`git log --oneline -1 f35c009efa^`, and matching `STATE.md`'s `state_head`):
`bf4217d48b82b23fe4f925cca13160d9f1abd711`

Command:

```
./.venv/Scripts/python.exe -c "import subprocess as s, sys; base=sys.argv[1]; o=s.run(['git','diff','--name-only',base,'HEAD'],capture_output=True,text=True,check=True).stdout.split(); bad=[p for p in o if p.startswith(('src/hayes_verify/aa4_','schemas/aa4_','generated/aa4/','tests/test_aa4_')) or p in ('.gitignore','pyproject.toml','src/hayes_verify/demo0_component_discovery.py','src/hayes_verify/demo0_source_classifier.py','src/hayes_verify/demo0_git_reader.py','src/hayes_verify/demo0_control_support_matrix.py','src/hayes_verify/demo0_execution_path_reconciliation.py','src/hayes_verify/demo0_external_target_criteria.py')]; print('FORBIDDEN_TOUCHED', bad)" bf4217d48b82b23fe4f925cca13160d9f1abd711
```

Verbatim output:

```
FORBIDDEN_TOUCHED []
```

Full enumeration of every path changed across the phase's commit range (25 paths, `git diff
--name-only bf4217d48b82b23fe4f925cca13160d9f1abd711 HEAD`):

```
.planning/ROADMAP.md
.planning/STATE.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-01-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-02-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-03-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-04-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-05-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-06-SUMMARY.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-MUTATION-LEDGER.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md
.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md
generated/demo/demo_0_component_reuse_matrix.json
generated/demo/demo_0_runtime_gap_matrix.json
schemas/demo0_component_reuse_matrix.schema.json
schemas/demo0_runtime_gap_matrix.schema.json
src/hayes_verify/demo0_component_reuse_matrix.py
src/hayes_verify/demo0_runtime_gap_matrix.py
tests/test_demo0_component_reuse_matrix.py
tests/test_demo0_component_reuse_matrix_mutation_kills.py
tests/test_demo0_component_reuse_matrix_schema.py
tests/test_demo0_runtime_gap_matrix.py
tests/test_demo0_runtime_gap_matrix_mutation_kills.py
tests/test_demo0_runtime_gap_matrix_schema.py
tests/test_portfolio_enforced_claim_gate.py
```

No path in this list starts with `src/hayes_verify/aa4_`, `schemas/aa4_`, `generated/aa4/`, or
`tests/test_aa4_`; no path is `.gitignore`, `pyproject.toml`, or any Phase 15/16/17 `demo0_*`
module. `.planning/ROADMAP.md` and `.planning/STATE.md` are the orchestrator's own per-plan
metadata writes (per this milestone's convention, described in each `18-0N-SUMMARY.md`'s "no
separate plan-metadata commit exists yet" note), not phase-surface touches.

## E Ruling integrity

Command:

```
./.venv/Scripts/python.exe -c "import pathlib; a=pathlib.Path('.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md'); b=pathlib.Path('.planning/phases/04-run-orchestration/04-09-SUMMARY.md'); import subprocess as s; print('CLEAN', s.run(['git','diff','--quiet','--',str(a),str(b)]).returncode); print('UNPERFORMED', 'RULING NOT PERFORMED' in b.read_text(encoding='utf-8'))"
```

Verbatim output:

```
CLEAN 0
UNPERFORMED True
```

`02-06-SUMMARY.md` (the genuinely-performed Phase 2 checkpoint ruling, CLAUDE.md's own named
example of a ruling that must never be re-opened) and `04-09-SUMMARY.md` (D4-15's unperformed
ruling) are both byte-unchanged since the phase started; D4-15 still reads `RULING NOT PERFORMED`.

Additionally, `18-CHECKPOINT-D18-15.md`'s ruling section is confirmed untouched by this plan:

```
git diff --quiet -- .planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md
```

exits `0`. The developer's verbatim D18-15 ruling (recorded 2026-09-12 by plan `18-05`, as a
labelled option selection -- Q1 keep the named adversary, Q2 amend the invariant to
`authority_admitted == False`) is unchanged and is not re-opened, re-ruled, or re-verified here,
per CLAUDE.md § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" and
this plan's own binding prohibition.

## Findings

- **G2-C1's `reason` prose and `facts.combined_in` describe different pairs of combined typed
  sources** (see § C6 above for the full measurement and disposition). The criterion's `SATISFIED`
  outcome and gap 2's `RESOLVED` status are unaffected either way; the inconsistency is disclosed
  here and in `18-RECONCILIATION-DECISIONS.md`, left uncorrected in code because correcting it is
  outside this plan's declared file scope.
- No other difference from the plan-time measurement was found: the absence check, the candidate
  surface, the fourteen reuse rows, the three gap statuses, every criterion outcome, and
  `criteria_disagreements` are all identical to their values as measured and committed by plans
  `18-01` through `18-06`.

<!-- gsd:write-continue -->
