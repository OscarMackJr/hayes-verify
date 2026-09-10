---
phase: 15-authority-resolution-discovery
plan: 06
subsystem: infra
tags: [component-discovery, declare-discover-pin, signature-resolution, authority-resolution]

# Dependency graph
requires: ["15-05"]
provides:
  - "src/hayes_verify/demo0_component_discovery.py -- 17-component declared table, seven per-signature-kind resolvers, discover_component/discover_all_components, and the three-way component_discovery_drift comparison, proving all 17 spec Section 4 components resolve to one of six statuses"
  - ".planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md -- the written signature-resolution record (Section 1), the 17-vs-14 reconciliation (Section 2, D15-14), the UNRESOLVED-fourth-state and six-status record (Section 3), and the measured 17-row inventory (Section 4) ROADMAP SC4 grades"
affects: [15-07, 15-08, 15-09, "16 (Control Support Matrix, consumes the component inventory and the untracked-components disclosure)", "18 (REUSE-01, needs the four collapsed AA4 modules kept separate)"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Declare-discover-pin, extended to a three-way outcome: DECLARED_COMPONENTS is hand-typed from spec Section 4 plus this plan's own Section 1 signature resolutions, never generated from a first discover_all_components run -- proven by test_the_declared_table_is_not_derived_from_a_discovery_pass inspecting the module source for any discovery call above the declaration"
    - "Self-exclusion of the discovery module's own file from every filesystem walk under src/hayes_verify/ -- without it, this module's own source (which necessarily contains the literal signature tokens it declares, e.g. the string 'live_evaluat' inside component 9's own Signature) matched itself during discovery, misreporting a genuinely absent component as moved. Measured live during Task 2, fixed before the module was committed"
    - "folded-into-sibling implemented as a recursive discover_component call against the declared folded_into sibling's own declaration, checking that sibling's discovered file content for the declared token -- not a separate ledger of known foldings"
    - "discover_component wraps its resolver dispatch in a try/except (OSError, JSONDecodeError), converting an uncaught raise into the same unresolved outcome its resolvers' own internal try/except blocks already produce -- required for the monkeypatch-raises non-vacuity test, since a resolver that raises rather than returning a handled error tuple would otherwise propagate past the never-collapse-into-absent boundary"

key-files:
  created:
    - src/hayes_verify/demo0_component_discovery.py
    - tests/test_demo0_component_discovery.py
    - .planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md
  modified: []

key-decisions:
  - "Component 9 (AA4 live evaluator) resolved absent by four independent searches, none narrowed to research's single prior filename guess: a broad *evaluat* filename sweep of the whole src/hayes_verify/ tree, a live_evaluat content grep across every .py file there, an evaluator (bare noun) content grep scoped specifically to all eight aa4_*.py modules, and a full 809-line read of aa4_live_runtime.py. All four match nothing; the module's own declared signature reproduces the first three at runtime so the absence is reproducible, not merely asserted from a point-in-time read."
  - "Component 11's declared_paths corrected from the plan's own 'a sorted list ... among them' two-example wording to the full measured set of three: contracts/schemas/wave2d_evaluation_result.schema.json and contracts/schemas/wave2d_evidence_record.schema.json (both tracked, clean, committed as part of this repository's own Wave 2D work in contracts/schemas/) in addition to schemas/aa4_governed_result.schema.json. Disclosed in DECLARED_COMPONENTS' own notes field and in the inventory."
  - "Three found paths (components 4 evaluator_registry.py, 5 evaluator_families/, 15 the candidate.json instance) are untracked on this branch's HEAD, though evaluator_registry.py and evaluator_families/ were committed historically on unrelated Wave 2D feature branches. Per repository override 3's instruction not to silently include or exclude, this is disclosed in 15-COMPONENT-INVENTORY.md Section 4 with a named disposition: the discovery module's own found/moved/absent vocabulary stays git-unaware (that is demo0_source_classifier.py's job, shipped in plans 15-02/15-03), so all three keep found status, but any Phase 16 row citing them should expect AUTH-02's CANDIDATE classification, not PUBLISHED."
  - "Section 2's two reconciliation tables were reformatted from bare '| N |' row labels to '| Item N |' after Task 3's own grep-based row-count acceptance check (scoped to Section 4's 17 rows) collided with Section 2's identically-shaped tables, inflating the count from 17 to 48. Fixed as its own small commit ahead of Task 3's, so Task 3's 'sections 1-3 byte-unchanged from Task 1' check compares against the corrected baseline rather than requiring Task 3 itself to touch Section 2."

requirements-completed: [AUTH-04]

# Metrics
duration: ~2h40min
completed: 2026-09-10
---

# Phase 15 Plan 06: Component Discovery by Signature — Declare, Discover, Pin Summary

**All 17 spec § 4 components resolve to one of six declared statuses (15 found, 1
folded-into-sibling, 1 genuinely absent — AA4 live evaluator, confirmed by four independent
searches including a full 809-line read of `aa4_live_runtime.py`) via a declare-discover-pin
module that is structurally proven never to have been generated from its own discovery pass.**

## Performance

- **Duration:** ~2h40min
- **Completed:** 2026-09-10
- **Tasks:** 3 / 3
- **Files created:** 3 (`src/hayes_verify/demo0_component_discovery.py`,
  `tests/test_demo0_component_discovery.py`,
  `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md`)
- **Files modified:** 0 pre-existing files outside this plan's own new files (one small correction
  to `demo0_component_discovery.py` between its own Task 2 and Task 3 commits, disclosed below)

## Accomplishments

- **Component 9 (AA4 live evaluator) resolved `absent`, discharging D15-16.** Four independent
  searches, all matching nothing: a broad `*evaluat*`/`*live_evaluat*` filename sweep of the whole
  `src/hayes_verify/` tree (broader than research's own), a `live_evaluat` content grep across
  every `.py` file there, an `evaluator` (bare noun, not the verb "evaluate") content grep scoped
  specifically to all eight `aa4_*.py` modules, and a full 809-line read of `aa4_live_runtime.py` —
  which names its own public surface exhaustively in its own module docstring and contains no
  evaluator logic. Exact commands and verbatim output recorded in
  `15-COMPONENT-INVENTORY.md` § 1.
- **Component 12 (evaluation status vocabulary) resolved `found`, discharging A3.** The declared
  registry-key signature (top-level `result_states` **and** `evaluation_states`) run across
  `contracts/`, `schemas/` and `generated/` matches exactly one file:
  `contracts/registry/evaluation_status_vocabulary.json`. Research's own narrow grep, scoped only
  to `src/hayes_verify/*.py` content, could never have found a `contracts/`-resident file — a
  search-scope gap, not an absence, and named as such.
- **Component 2 (orchestration) and component 16 (readiness certifications) confirmed**, discharging
  A1 and A2: `orchestration.py` resolves via "defines `run_evaluation`, imported by `cli.py`";
  the readiness-certifications referent is recorded as a plan-time judgement over four candidates
  (not a measurement), with the three rejected referents named.
- **All 17 declared components resolve with zero `unresolved` and zero `signature_ambiguous`
  results against the real tree** — `status_counts == {'found': 15, 'folded-into-sibling': 1,
  'absent': 1}`, summing to 17.
- **The declared table is structurally proven independent of the discovery pass.**
  `test_the_declared_table_is_not_derived_from_a_discovery_pass` inspects the module's own source
  and asserts no call to `discover_component`, `discover_all_components`, or any `_resolve_*`
  function appears above `DECLARED_COMPONENTS`' own assignment.
- **The pin fails in both drift directions, on ambiguity, and on search failure**, each by its own
  test: `test_the_component_discovery_pin_is_not_vacuous` (four legs — narrowed, widened, moved,
  matched-pair), `test_a_signature_matching_two_paths_is_ambiguous_not_a_vacuous_first_match`
  (a deliberately loose synthetic `filename` glob against the real `schemas/` tree),
  `test_a_failed_search_is_unresolved_and_never_absent` (a monkeypatched resolver raising
  `OSError`), `test_a_zero_match_search_records_what_it_searched_for` (component 9's own real
  absence), `test_every_search_space_is_non_empty_before_a_zero_match_is_reported` (all seven
  resolver kinds driven against the real tree).
- **`tests/test_demo0_component_discovery.py`: 7 passed, 0 failed.** `-k vacuous` collects and
  passes exactly 2 (`test_the_component_discovery_pin_is_not_vacuous` and the ambiguity test,
  renamed to include "vacuous" for exactly this selector — see Deviations).
- **Combined demo0 suite (`test_demo0_git_reader.py` + `test_demo0_source_classifier.py` +
  `test_demo0_population_gate.py` + `test_demo0_population_gate_mutation_kills.py` +
  `test_demo0_component_discovery.py`): 53 passed, 0 failed.**
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/demo0_component_discovery.py
  tests/test_demo0_component_discovery.py` — `All checks passed!`.
- `grep -cE "^\| 1?[0-9] \|" 15-COMPONENT-INVENTORY.md` — `17`, exactly Section 4's 17 rows (after
  the Section 2 table-column fix — see Deviations).
- `grep -c "EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap" 15-COMPONENT-INVENTORY.md`
  — `0`. The non-normative September roadmap is never cited.

## Task Commits

1. **Task 1: Discharge the four open signature resolutions, write §§ 1-3** — `e348dcd1b8` (docs) —
   `15-COMPONENT-INVENTORY.md` created with the signature-resolution record, the 17-vs-14
   reconciliation, and the `UNRESOLVED`/six-status record.
2. **Task 2: Write the declare-discover-pin module** — `d2469a023b` (feat) —
   `src/hayes_verify/demo0_component_discovery.py` created; all 17 components resolve with zero
   ambiguous/unresolved.
3. **Fix commit (found during Task 3, see Deviations)** — `21a1c2050d` (fix) — Section 2's two
   reconciliation tables renamed from bare `| N |` to `| Item N |` row labels.
4. **Task 3: Pin both ways, write § 4** — `14ed22fea5` (test) —
   `tests/test_demo0_component_discovery.py` created (7 tests); `15-COMPONENT-INVENTORY.md` § 4
   appended with the measured 17-row inventory and the untracked-components disclosure;
   `demo0_component_discovery.py` given a try/except around its resolver dispatch.

## Files Created/Modified

- `src/hayes_verify/demo0_component_discovery.py` — `COMPONENT_STATUSES` (six named `Final[str]`
  constants), `SIGNATURE_KINDS`, `Signature` and `ComponentDeclaration` frozen dataclasses,
  `DECLARED_COMPONENTS` (17 hand-typed entries), seven `_resolve_*` functions (one per signature
  kind, each with its own vacuous-derivation guard and scoped to
  `src/hayes_verify/`/`schemas/`/`contracts/`/`generated/`), `discover_component`,
  `component_discovery_drift`, `discover_all_components`.
- `tests/test_demo0_component_discovery.py` — the seven tests named above.
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` — four sections:
  signature resolution record, 17-vs-14 reconciliation, `UNRESOLVED`/six-status record, and the
  measured inventory with its untracked-components disclosure.

## Decisions Made

See `key-decisions` in the frontmatter for the four load-bearing ones. In brief: component 9's
absence rests on four independent searches, not one; component 11's declared set was corrected
from the plan's own non-exhaustive two-example wording to the measured three; three `found`
components (4, 5, 15) are disclosed as untracked on this branch despite resolving cleanly by
signature; and Section 2's tables were renamed to `Item N` to stop colliding with Task 3's own
row-count selector.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 — bug, found live during Task 2] The discovery module's own source text self-matched
its own search tokens**
- **Found during:** Task 2, first live run of `discover_all_components`.
- **Issue:** `_python_files` walked every `.py` file under `src/hayes_verify/`, including
  `demo0_component_discovery.py` itself. That file's own source necessarily contains the literal
  signature tokens it declares (e.g. the string `"live_evaluat"` inside component 9's own
  `Signature`, and the string `"applicability_state"` inside component 3's), so a content-token
  search swept the discovery module's own file and matched itself — component 3 and component 9
  both resolved `moved` to `src/hayes_verify/demo0_component_discovery.py` on the first live run.
- **Fix:** `_python_files` now excludes this module's own resolved path (`_SELF_PATH`) from every
  walk, with a docstring naming the measured failure mode.
- **Files modified:** `src/hayes_verify/demo0_component_discovery.py`.
- **Verification:** re-run after the fix: component 3 → `folded-into-sibling`, component 9 →
  `absent`, matching § 1's independently-derived expectation.
- **Committed in:** `d2469a023b` (Task 2, before the module's first commit — the fix landed before
  the task's own commit, not as a follow-up).

**2. [Rule 3 — blocking issue, found while implementing Task 3's own literal instruction] A
monkeypatched resolver that raises bypasses the unresolved-not-absent guarantee**
- **Found during:** Task 3, implementing `test_a_failed_search_is_unresolved_and_never_absent` per
  its own literal instruction ("monkeypatch one resolver to raise `OSError`").
- **Issue:** `discover_component` called its resolver directly with no enclosing `try`/`except`.
  Every resolver's own internal loops already catch `OSError`/`JSONDecodeError` and return a
  handled `search_error` string, but a resolver that raises instead of returning one — exactly what
  the monkeypatch test needs to construct — would propagate the exception straight through
  `discover_component`, never reaching the `UNRESOLVED` branch at all.
- **Fix:** Wrapped the resolver dispatch in `discover_component` in its own
  `try: ... except (OSError, json.JSONDecodeError)`, converting an uncaught raise into the same
  `search_error` string its resolvers' own internal handling already produces.
- **Files modified:** `src/hayes_verify/demo0_component_discovery.py`.
- **Verification:** `test_a_failed_search_is_unresolved_and_never_absent` passes; the fix has no
  effect on any real resolver's behavior (all seven already handle their own failures internally).
- **Committed in:** `14ed22fea5` (Task 3).

### Necessary structural deviations, disclosed

**3. [Rule 1 — bug found via Task 3's own acceptance criterion] Section 2's tables collided with
Task 3's row-count grep selector**
- **Found during:** Task 3, running the plan's own acceptance check
  `grep -cE "^\| 1?[0-9] \|" 15-COMPONENT-INVENTORY.md` (expected `17`) — it returned `48`.
- **Issue:** Task 1's § 2 wrote two reconciliation tables (the 17-item spec list and the 14-item
  AUTH-04 list) using the identical `| N | phrase |` row shape Task 3's § 4 table also uses. The
  grep, scoped only by regex shape and not by section, matched all three tables (17 + 14 + 17 = 48).
- **Fix:** § 2's two tables' row label changed from bare `| N |` to `| Item N |` — content and
  meaning unchanged, only the label. Committed as its own small commit (`21a1c2050d`) placed
  *between* Task 2's and Task 3's commits, so that Task 3's own "sections 1-3 byte-unchanged from
  Task 1" acceptance check (`git diff -U0` showing no deletion above the `## 4.` heading) compares
  against the corrected baseline rather than requiring Task 3's own commit to touch § 2.
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md`.
- **Verification:** `grep -cE "^\| 1?[0-9] \|" 15-COMPONENT-INVENTORY.md` now returns `17`;
  `git diff -U0` on Task 3's own commit shows deletions only for the old closing placeholder text,
  which sat exactly where `## 4.`'s real content now begins — nothing above that point changed.
- **Committed in:** `21a1c2050d`, disclosed as its own commit rather than folded silently into
  either task's commit.

**4. [Rule 9 / measurement-beats-the-plan — component 11's declared set corrected] Three matches,
not the plan's own two-example list**
- **Found during:** Task 1, measuring component 11's declared signature independently before Task 2
  typed the declared table.
- **Issue:** The plan's own `<context>` table (line 118) named component 11's declared path as "a
  sorted list; `schemas/aa4_governed_result.schema.json` and `schemas/aa4_sealed_run_record.schema.json`
  among them" — but `aa4_sealed_run_record.schema.json`'s own `$id` contains neither "result" nor
  "evidence" (it contains "record"), so it does not actually match the declared signature. The
  signature genuinely matches three files, two of which the plan's own example list never named:
  `contracts/schemas/wave2d_evaluation_result.schema.json` and
  `contracts/schemas/wave2d_evidence_record.schema.json` — both tracked and clean, committed as
  part of this repository's own Wave 2D work under `contracts/schemas/`, which the signature's
  declared scope (`schemas/` or `contracts/schemas/`) legitimately includes.
- **Fix:** `DECLARED_COMPONENTS`' component-11 entry declares all three measured paths, with a
  `notes` field recording the correction explicitly.
- **Files modified:** `src/hayes_verify/demo0_component_discovery.py`,
  `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md`.
- **Verification:** component 11 resolves `found` with all three paths in both `declared_paths` and
  `discovered_paths` — no `moved` or `signature_ambiguous` result.
- **Committed in:** `d2469a023b` (Task 2) and `14ed22fea5` (Task 3, inventory row).

**5. [Disclosure, no fix needed — repository override 3] Three `found` components are untracked**
- **Found during:** Task 3, while writing § 4's measured inventory and cross-checking each
  discovered path's git status as a sanity pass.
- **Finding:** `src/hayes_verify/evaluator_registry.py` (component 4),
  `src/hayes_verify/evaluator_families/` (component 5), and the `.candidate.json` instance
  (component 15) are all untracked on `planning/aa4-d8-milestone`'s HEAD. The first two were
  historically committed, but only on unrelated Wave 2D feature branches
  (`git log --all -- src/hayes_verify/evaluator_registry.py` shows
  `4c1f29a26e "publish Wave 2D evaluator registry v1.8..."`), never on this branch.
- **Disposition:** per repository override 3's explicit instruction, this is disclosed rather than
  silently included or excluded. The discovery module's own vocabulary
  (`found`/`moved`/`absent`/etc.) is deliberately git-unaware — publication classification is
  `demo0_source_classifier.py`'s job (plans `15-01`–`15-03`) — so all three keep `found` status.
  `15-COMPONENT-INVENTORY.md` § 4 names the finding, the evidence, and the consequence: any Phase 16
  row citing components 4, 5, or 15 should expect AUTH-02's `CANDIDATE` classification, not
  `PUBLISHED`.
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md`
  (disclosure paragraph only; no code changed as a result of this finding).
- **Committed in:** `14ed22fea5` (Task 3).

**6. [Disclosure, test renamed] `-k vacuous` selector widened from one match to two**
- **Found during:** Task 3, running the plan's own acceptance check
  `pytest -k vacuous` (expected "collects and passes at least 2 tests") — the plan's own literal
  test names put "vacuous" in only one function name
  (`test_the_component_discovery_pin_is_not_vacuous`).
- **Fix:** `test_a_one_cardinality_signature_matching_two_paths_is_ambiguous_not_first_match`
  (the plan's own suggested name) renamed to
  `test_a_signature_matching_two_paths_is_ambiguous_not_a_vacuous_first_match` — the test's own
  docstring already calls itself "the `signature_ambiguous` arm's own non-vacuity leg", so the
  rename states in the function name what the docstring already said. Behavior unchanged.
- **Files modified:** `tests/test_demo0_component_discovery.py`.
- **Verification:** `pytest -k vacuous` now collects and passes exactly 2.
- **Committed in:** `14ed22fea5` (Task 3).

---

**Total deviations:** 6 — two auto-fixed bugs found via live runs (self-matching search tokens; a
raising resolver bypassing the unresolved guarantee), one grep-collision bug found via the plan's
own acceptance criterion and fixed in its own disclosed commit, one measurement correction to
component 11's declared set, one disclosure with no code change (three untracked `found`
components), and one test rename to satisfy a `-k` selector count. None narrows the discovery
module's guarantees; several strengthen them (the self-exclusion fix, the raise-handling fix, and
the component 11 correction all make the module's `found` results more accurate than a naive first
pass would have produced).

## Issues Encountered

None beyond the six items above, all resolved within this plan's own tasks.

## Measured baseline (repository override 3)

- `git status --porcelain | grep -c "^ M"` — **7** before this plan started, **7** after the final
  Task 3 commit. Transiently 9 mid-Task-3 while `demo0_component_discovery.py`'s try/except fix and
  `15-COMPONENT-INVENTORY.md`'s § 4 addition were uncommitted working-tree edits; both landed in
  the Task 3 commit and the count returned to 7.
- `git status --porcelain | grep -c "^??"` — **255** before this plan started, **255** after (one
  new untracked file, `tests/test_demo0_component_discovery.py`, existed only between its creation
  and its Task 3 commit).
- `git -C ../ems status --porcelain | wc -l` — **116**, unchanged throughout. `../ems` was never
  written to; every component-9 and component-12 search ran only against this repository's own
  `src/hayes_verify/`, `schemas/`, `contracts/`, and `generated/` trees.
- `git diff --diff-filter=D --name-only HEAD~3 HEAD` — empty; no unexpected deletions across all
  four commits (Task 1, Task 2, the fix commit, Task 3).
- `git diff --quiet -- pyproject.toml` — exits `0`; no install task, no dependency change.

## Self-Check

- `src/hayes_verify/demo0_component_discovery.py` — FOUND, `len(DECLARED_COMPONENTS) == 17`,
  contains `COMPONENT_STATUSES`, `DECLARED_COMPONENTS`
- `tests/test_demo0_component_discovery.py` — FOUND, contains `_discovery_drift`-equivalent
  `component_discovery_drift`, 7 tests
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` — FOUND, contains
  `17` (17-row § 4 table), all four sections present
- Commit `e348dcd1b8` — present in `git log --oneline --all`
- Commit `d2469a023b` — present in `git log --oneline --all`
- Commit `21a1c2050d` — present in `git log --oneline --all`
- Commit `14ed22fea5` — present in `git log --oneline --all`

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

The DEMO-0 component inventory (AUTH-04) is complete: all 17 spec § 4 components resolve to one of
six statuses by measurement, with the 17-vs-14 reconciliation, the `UNRESOLVED` fourth state, and
the six-status vocabulary all written down. Plans `15-07` through `15-09` and Phase 16 (Control
Support Matrix) can cite `src/hayes_verify/demo0_component_discovery.py`'s
`discover_all_components` output and `15-COMPONENT-INVENTORY.md` § 4 as AUTH-04's enforcing
mechanism without re-deriving it — including the untracked-components disclosure for components 4,
5, and 15, which Phase 16's AUTH-02 source classification should apply. No blockers identified for
the remainder of Phase 15.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 06*
*Completed: 2026-09-10*
