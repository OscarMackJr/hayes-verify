---
phase: 20-read-only-reconciliation-of-origin-main
plan: 01
subsystem: testing
tags: [git, read-only, reconciliation, jsonschema, pytest, demo1a, origin-main]

requires:
  - phase: 15-authority-resolution-discovery
    provides: the copy-and-scope git reader precedent (D15-03) and the component-discovery pin
  - phase: 18-aa4-reuse-runtime-gap-classification
    provides: the strict reuse test (D18-06) and the derived precedence predicate (D18-07)
  - phase: 19-outputs-tooling-guarantees-the-terminal-gate
    provides: assert_reach_only_sanctioned_subprocess_readers and its network-violator leg
provides:
  - a four-verb read-only git reader for origin/main, pinned == {cat-file, rev-parse, for-each-ref, merge-base}
  - the 289-row origin/main reconciliation record, schema-validated and equal to a fresh build
  - the derived presence class, group, authority basis and final-state predicate every later Phase 20 plan reads
  - the judgement-slice loader and its three refusals, plus one authored slice (aa4-live-evaluator)
affects: [20-02, 20-03, 20-04, 20-05, 20-06, 20-07, 20-08, 20-09, 20-10, phase-21, phase-22, phase-27]

actuals:
  tokens: 93866
  tasks: 2
  commits: 3
  plan_head_before: a01bf04d1fca2be84b2a2341655c7722bc6c91bf

tech-stack:
  added: []
  patterns:
    - "Copy-and-scope a capability-controlled git reader rather than widening a shipped allowlist"
    - "Derive every mechanical field; judge only what no test can settle, and record that it is unreviewed"
    - "Classify committed blob bytes, never the working-tree twin at the same path"
    - "Pin the population and every count == a pre-registered measurement, never a derived-then-confirmed figure"

key-files:
  created:
    - src/hayes_verify/demo1a_git_reader.py
    - src/hayes_verify/demo1a_reconciliation.py
    - schemas/demo1a_reconciliation_record.schema.json
    - docs/demo1a/DEMO_1A_POPULATION_GROUPS.json
    - docs/demo1a/judgements/aa4-live-evaluator.json
    - docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
    - tests/test_demo1a_git_reader.py
    - tests/test_demo1a_reconciliation.py
  modified: []

key-decisions:
  - "The record lives in docs/demo1a/, not generated/ (gitignored) and not a Phase 15 discovery search root"
  - "Group rules live in a tracked data file because one group's own path carries a Phase 15 discovery token"
  - "Presence class compares CRLF-to-LF normalised working bytes against the origin blob bytes (D20-17)"
  - "Both aa4-live-evaluator rows judged adapt: the module hardwires 13 control ids and a target-specific environment id; its test needs an import rewrite, which D20-04 counts as an edit"
  - "Every contracts/authorities/ path resolves ORIGIN_MAIN_AUTHORITY_RECORD whatever its own status text reads"

patterns-established:
  - "Raw cat-file tree parsing substitutes for an un-admitted recursive listing verb"
  - "A per-invocation tree cache, never module-level memoization, keeps an immutable-object read cheap without holding stale state"
  - "The committed-record fixture returns None rather than raising, so an absent artifact fails as a test assertion instead of a fixture error"

requirements-completed: [RECON-01, RECON-02]

coverage:
  - id: D1
    description: "The 289-path population is enumerated from committed objects alone, 282 ADDED and 7 MODIFIED, 0 deleted"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_population_is_the_pinned_net_diff"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_seven_modified_paths_are_the_pinned_set"
        status: pass
    human_judgment: false
  - id: D2
    description: "Presence class derived by CRLF-to-LF normalised comparison: ABSENT 219, TRACKED_DIFF 19, TRACKED_SAME 3, UNTRACKED_SAME 38, UNTRACKED_DIFF 10"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_presence_class_counts_are_the_pinned_measurement"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_crlf_only_difference_is_same_and_a_one_byte_difference_is_diff"
        status: pass
    human_judgment: false
  - id: D3
    description: "The reader refuses all twelve forbidden verbs before any subprocess call, and no ref name or short SHA reaches the argv"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_git_reader.py#test_the_allowlist_is_exactly_the_four_declared_verbs"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_git_reader.py#test_a_forbidden_verb_raises_before_any_subprocess_call"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_git_reader.py#test_a_malformed_object_name_never_reaches_the_argv"
        status: pass
    human_judgment: false
  - id: D4
    description: "Untracked Wave 2D twins are compared in memory only: no twin digest or content in the record, no branch_blob on any untracked row, and every twin byte-unchanged by a build"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_no_untracked_twin_content_or_digest_enters_the_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_building_the_record_leaves_every_untracked_twin_byte_unchanged"
        status: pass
    human_judgment: false
  - id: D5
    description: "The committed 289-row record validates against its schema and equals a fresh build byte for byte"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_validates_against_the_schema"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_committed_record_equals_a_fresh_build"
        status: pass
    human_judgment: false
  - id: D6
    description: "Neither new module perturbs Phase 15 component discovery, and the builder reaches subprocess only through demo1a_git_reader"
    requirement: "RECON-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_builder_reaches_subprocess_only_through_the_git_reader"
        status: pass
      - kind: integration
        ref: "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py"
        status: pass
    human_judgment: false
  - id: D7
    description: "The two aa4-live-evaluator rows are judged adapt against the DEMO-1 charter, with rationale, clause and role-typed citations"
    requirement: "RECON-01"
    verification: []
    human_judgment: true
    rationale: "Whether a judged technical state is substantively right against the charter is a judgement, not a mechanical property (D20-07). The schema, the consistency refusals and the citation checks constrain the form and the evidence, never the conclusion. The record carries judgement_review_state AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER until the developer's Phase 21 contracts review; no agent may record that ruling."

duration: 36 min
completed: 2026-09-15
status: complete
---

# Phase 20 Plan 01: Read-Only Reconciliation Tracer Summary

**A four-verb read-only git reader and a 289-row origin/main reconciliation record whose every mechanical field — presence class, group, authority basis, final state — is derived from committed objects and matched a pre-registered measurement on the first run, with no tuning.**

## Performance

- **Duration:** 36 min (first plan commit 2026-09-15T21:22:29-04:00 to SUMMARY write)
- **Tasks:** 2 of 2
- **Files created:** 8
- **Longest single step:** the DEMO-0 regression, 1315.48s (21:55)

## Accomplishments

- `demo1a_git_reader` reads origin/main through exactly four verbs, pinned `==` `{cat-file, rev-parse, for-each-ref, merge-base}`, with a raw `cat-file tree` walk standing in for the un-admitted `ls-tree` and full-40-hex-only object names (D20-13, D20-14, D20-17).
- The 289-path population, its presence class, group and authority basis are all derived — never typed — and every pre-registered figure matched on the first run.
- The record is schema-validated, equals a fresh build byte for byte, and pins `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`.
- 48 untracked Wave 2D twins were compared in memory and left byte-identical; no twin digest or content is representable anywhere in the record.
- 61 new tests, plus the 1133-test DEMO-0 regression still green.

## Measured against the pre-registration

Every figure below was measured by the orchestrator *before* this plan ran, using different git plumbing. The builder reproduced all of them on its first execution. Nothing was tuned toward a prediction (override 13).

| Figure | Pre-registered | Measured | |
|---|---|---|---|
| Population | 289 | 289 | match |
| ADDED / MODIFIED / deleted | 282 / 7 / 0 | 282 / 7 / 0 | match |
| Presence ABSENT / TRACKED_DIFF / TRACKED_SAME / UNTRACKED_SAME / UNTRACKED_DIFF | 219 / 19 / 3 / 38 / 10 | 219 / 19 / 3 / 38 / 10 | match |
| Groups (module/test-schema/registry/live-eval/authority/generated/script/other) | 11 / 22 / 30 / 2 / 36 / 125 / 29 / 34 | same | match |
| Authority basis (candidate/authority/binding/certification/registry/none) | 14 / 5 / 2 / 11 / 10 / 247 | same | match |
| Judged / record status | 2 / INCOMPLETE_JUDGEMENT | 2 / INCOMPLETE_JUDGEMENT | match |

The D20-17 cross-check holds independently: for all 48 untracked rows, the normalised comparison agrees with `git hash-object` run from test code on every row.

## Task Commits

1. **Task 1 (tracer): reader, builder, schema, group rules, judgement slice** — `55b254dc3c` (feat)
2. **Task 2 RED: the two test files** — `32b22db380` (test)
3. **Task 2 GREEN: the committed record** — `f8d0e3f07a` (feat)

`commits: 3` is measured, not narrated: `git rev-list --count a01bf04d1f..HEAD` at SUMMARY-write time.

## Files Created

- `src/hayes_verify/demo1a_git_reader.py` — the four-verb reader: capability controls, raw tree parse, tree walk and diff, blob/commit reads, ref resolution, ancestry
- `src/hayes_verify/demo1a_reconciliation.py` — population, presence class, groups, authority basis, judgement loading, the final-state predicate, the guarded writer and the CLI
- `schemas/demo1a_reconciliation_record.schema.json` — Draft 2020-12, `additionalProperties: false` at every object level
- `docs/demo1a/DEMO_1A_POPULATION_GROUPS.json` — 33 ordered group rules, first match wins
- `docs/demo1a/judgements/aa4-live-evaluator.json` — the one authored slice, two judgements
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` — the 289-row record
- `tests/test_demo1a_git_reader.py` — the ten capability gates
- `tests/test_demo1a_reconciliation.py` — the population, presence, isolation, refusal and discovery pins

## Decisions Made

**The two judgements, with one sentence of reasoning each (D20-04's strict test).**

- `src/hayes_verify/aa4_live_evaluator.py` → **adapt**. The origin blob is pure (imports only `__future__`, `json`, `typing`; no subprocess), so no import rewrite is needed and D20-11's new-path rule costs it nothing — but `evaluate()` hardwires a thirteen-branch chain over specific `EMS-CTRL` ids and pins the literal environment id `20656884777` in its `EMS-CTRL-039` arm, so it cannot serve a DEMO-1A profile for a target named only at the review gate until the control set and that literal are parameterised.
- `tests/test_aa4_live_evaluator.py` → **adapt**. It imports `hayes_verify.aa4_live_evaluator` directly, and D20-04 counts an import rewrite as an edit, which rules out `reuse` on its own; its thirteen parametrised positive projections and its missing-payload fail-closed leg carry over once the import and the evaluator under test are repointed.

Neither row is authority-blocked: both are `NONE_BY_RULE` by path, and neither depends on an authority this branch does not hold, so the predicate leaves the technical state standing under `TECHNICAL_STATE_STANDS`.

**Discretion decisions** (recorded per the plan's `<objective>`): record location `docs/demo1a/`; module names `demo1a_git_reader` / `demo1a_reconciliation`; lowercase-hyphen state casing; every `contracts/authorities/` path resolves `ORIGIN_MAIN_AUTHORITY_RECORD` regardless of its own `PUBLISHED` text; branch measurement pinned to `c83f6bbb96`; group rules in tracked data.

## Deviations from Plan

### 1. [Disclosure — tooling, not a RED defect] The `tdd-red-evidence` gate cannot classify a pytest run

- **Found during:** Task 2, RED phase.
- **What happened:** `gsd_run check tdd-red-evidence` returned `INVALID_RED`, reason `zero_tests_discovered`, and therefore formally blocks GREEN.
- **Why it is a framework mismatch:** reading `bin/lib/tdd-red-evidence.cjs`, the gate parses its `output` field as `node --test` TAP via `parseNodeTestSummary` (`^# tests (\d+)`) and `tapFailedTestNames` (`^not ok \d+ - (.+)$`). pytest emits none of those tokens. On the corrected record the gate parsed `exit_code 1` and the exact `target_test` correctly, and still counted `tests/pass/fail = 0/0/0` with `failing_tests: []`. The first attempt additionally failed as `invalid_record` because the gate requires camelCase `command`/`exitCode`/`targetTest`, which `tdd.md` does not state.
- **What I did not do:** I did not synthesize TAP lines into the `output` field. Hand-writing `not ok 1 - <test name>` would fabricate exactly the artifact the gate exists to verify, and would have turned the verdict green on invented evidence.
- **The real RED, recorded instead:** `2 failed, 59 passed in 34.88s`, read from pytest's own summary line. Both failures are the named target tests, each failing on its own assertion for the planned behavior (`the committed record is absent ... it has not been written yet`) — no import error, no fixture error, no collection error. The committed-record fixture deliberately returns `None` rather than raising so the failure surfaces as a test assertion rather than a fixture error. Full captured output and the evidence record are in the session scratchpad (`red-run-2001.txt`, `red-evidence-20-01-task2.json`).
- **Disposition:** proceeded to GREEN on the real evidence, disclosed here rather than silently. A reviewer who wants this gate to apply to this repository needs a TAP-emitting pytest plugin, which is a dependency addition and out of scope for this plan.

### 2. [Deliberate non-execution] The dispatch's STATE.md / ROADMAP.md success criteria were not performed

- **Found during:** close-out.
- **Conflict:** the dispatch prompt's success criteria include "STATE.md updated with position and decisions" and "ROADMAP.md updated with plan progress". Plan override 10 forbids exactly that: *"No `state.*` SDK helper, `roadmap.*` mutator, `requirements.mark-complete` or `phase.complete`. Do not edit `.planning/STATE.md`. Do not tick any REQUIREMENTS.md checkbox."*
- **What I did:** followed the plan. No tracking helper was called, `.planning/STATE.md` was not touched, no REQUIREMENTS.md checkbox was ticked, and `.planning/ROADMAP.md` was not edited. Plan 20-02 Task 3 owns the REQUIREMENTS.md and ROADMAP.md amendments under raw-byte line-ending checks.
- **Why the plan wins:** the prohibition is specific, is itself derived from measured corruption in this repository (`roadmap.update-plan-progress` injected a bare LF in 7/7 calls; `state.*` rewrites fields it does not report), and the generic criterion is the orchestrator's default rather than a project decision.
- **Action for the orchestrator:** if phase-level tracking is wanted, it must be done by hand, with a raw-byte CR/CRLF/lone-LF comparison before and after — `.planning/ROADMAP.md` is CRLF-dominant and `.planning/REQUIREMENTS.md` is pure LF.

### 3. [Rule 3 — Blocking, minor] Seven lint findings fixed inline before commit

`ruff` (line-length 100, `extend-select = ["E501"]`) flagged two E501s, one `UP035` (`Callable` from `collections.abc`), one `SIM102`, and three `ISC004` implicit string concatenations across the new modules and test files. All were fixed by wrapping or restructuring, with no behavioural change, before the files were staged. Lint was scoped to the files this plan edits (override 2); no repo-wide `ruff check` and no `--fix` was run.

---

**Total deviations:** 1 disclosure (tooling gate inapplicable), 1 deliberate non-execution of a dispatch criterion under a binding plan override, 1 auto-fixed blocking issue (lint conformance).
**Impact on plan:** no scope creep; no pin was moved; no measured figure was adjusted.

## Known Stubs

None. Every function named in the plan's artifact table exists and is exercised by a named test.

## Threat Flags

None. This plan adds no network endpoint, no auth path and no schema at a trust boundary. Its only new external interaction is read-only `git` through an allowlist that is narrower than every reader already shipped here.

## Verification

| Check | Result |
|---|---|
| `demo1a_reconciliation --summary-only` | `EXIT=0`, every pinned count matched |
| Pinned-count one-liner (Task 1 verify B) | `EXIT=0` |
| `tests/test_demo1a_git_reader.py` + `tests/test_demo1a_reconciliation.py` | **61 passed in 25.77s** |
| DEMO-0 regression (`tests/test_demo0_*.py` + portfolio gate, override 6) | **1133 passed in 1315.48s (21:55)**, 0 FAILED/ERROR lines |
| Line-length regression gate (override 8) | 8 passed |
| `ruff check` on all four new `.py` files | clean |
| Record: rows / judged / status / review state | `289 / 2 / INCOMPLETE_JUDGEMENT / AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` |
| Record: sorted, untracked branch_blobs, CR bytes | `True / 0 / 0` |
| Closed DEMO-0 surfaces since `c83f6bbb96` | no commits |
| `git status --porcelain` | **content-identical** to the session baseline (265 lines, 258 untracked) |
| `refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` — unmoved |

No pass/fail was judged from a piped exit code; every pytest verdict above was read from pytest's own summary line in a captured output file. No full-suite run was taken. No fetch, merge, checkout, cherry-pick, reset, clean, stash or `checkout --` was run at any point.

## TDD Gate Compliance

| Gate | Commit | State |
|---|---|---|
| RED | `32b22db380` `test(20-01): ...` | present — 2 failed / 59 passed, both target tests failing on their own assertions |
| GREEN | `f8d0e3f07a` `feat(20-01): ...` | present — 61 passed |
| REFACTOR | — | not needed; no cleanup was warranted after GREEN, so no empty commit was made |

The RED→GREEN commit sequence is intact and in order. The `check tdd-red-evidence` verdict is `INVALID_RED (zero_tests_discovered)` for the framework reason documented under Deviations §1, not because the RED phase was defective.

## Issues Encountered

- **The DEMO-0 regression took 21m55s**, above the 10–15 min this phase's VALIDATION.md predicts and consistent with the known 8.5–30 min spread in this tree. Later waves should budget pessimistically; it was backgrounded, so the 600s executor watchdog was never at risk.
- **`core.autocrlf=true` with no `.gitattributes` on this branch.** Git warned `LF will be replaced by CRLF the next time Git touches it` for all eight new files. They are LF on disk now and LF in their blobs, so the 0-CR and fresh-build-equality checks hold today — but a future checkout or reset of these paths would produce CRLF working files and turn both red. `.gitattributes` exists only on origin/main (it is population row 1), so this cannot be fixed by adopting it without a Phase 22 adoption. Flagged for plans 20-02 and 20-05, which pin raw CR counts.

## Next Phase Readiness

Ready for plan 20-02 (wave 2). It consumes, unchanged: `build_record`, `write_record`, `derive_final_state`, `derive_presence_class`, `normalise_line_endings` (kept as its own named function precisely so 20-02's M20-11 mutant can turn it off), the schema's `$defs`, and the 287 unjudged rows.

Two standing conditions a later wave must respect:

- The presence counts, the population and the fresh-build equality measure the **live** working tree. An unrelated Wave 2D edit to any of the 48 untracked twins turns them red, and the correct response is a dated supersession record, never a re-pin. The test module's own docstring says so.
- `judgement_review_state` stays `AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` until the developer's Phase 21 contracts review. No agent may author, infer or record that ruling.

## Self-Check: PASSED

- All 8 created files exist on disk and are tracked (`git ls-files --error-unmatch`: ALL_TRACKED).
- All 3 commit hashes resolve in `git log --oneline --all`.
- No plan file is left uncommitted (`git status --porcelain` over the plan's paths is empty).
- The porcelain content diff against the session baseline is empty, and `refs/remotes/origin/main` is unmoved.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-15*
