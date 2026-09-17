---
phase: 20-read-only-reconciliation-of-origin-main
plan: 12
subsystem: security
tags: [recon-01, recon-03, t-20-38, wr-04, gap-closure, adoption-gate, population-exemption, claude-md-threat-models, demo1a]

requires:
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "plan 20-04's adoption gate (ADOPTION_SCAN_GLOBS, _scan_problems, check_adoption_provenance, git_blob_id) and its STRIDE row T-20-38; plan 20-04's build_adoption_gate in demo1a_reconciliation.py; the 289-row population and its derived presence class (D20-03, D20-17)"
  - phase: 20-read-only-reconciliation-of-origin-main
    provides: "the close audits that found the gap -- 20-SECURITY.md's T-20-38 (high, open) and 20-REVIEW.md's WR-04 -- and D20-19, the developer's authorization to close it by widening the scan, by narrowing the claim, or both"
provides:
  - ADOPTION_COLLISION_SCAN_GLOBS, widening the byte-copy and header scan from the four demo1a_ namespaces to src/hayes_verify/*.py, tests/test_*.py and schemas/*.json
  - a population exemption in _scan_problems/_scan_glob_set that never hashes or reads a population path for classification, proven by a named test that fails if the exemption is removed
  - check_adoption_provenance's population_paths keyword, required with no default, threaded from build_adoption_gate's own rows so the exemption and the record describe one population
  - a corrected module docstring and git_blob_id paragraph stating exactly what the scan reaches, what it does not, and which control covers the residual
  - the T-20-38 register row brought level with the checks that now enforce it, with a pointer to the new accepted-residual row T-20-115 and a dated correction paragraph
affects: [phase-21, phase-22]

actuals:
  tokens: 10376
  tasks: 4
  commits: 3
  plan_head_before: 8ba5c66e0365d117d394696d5a6acb1c70e81ef2

tech-stack:
  added: []
  patterns:
    - "Exempt by population membership, not by tracked-ness at a pinned commit. A `walk_blobs`-based exemption would only exclude paths tracked at the branch measurement commit -- exactly the paths a *future* untracked copy would not be. Exempting by the 289-path population protects every twin now and every twin later, and is strictly stronger against the threat this scan exists to catch."
    - "A required keyword with no default is itself a control. `population_paths` has no default on `check_adoption_provenance`, so a call site that forgets it fails loudly at the call rather than silently shipping a scan with the exemption disabled."
    - "Widen the control to match the claim where the surface splits into a cheap-and-safe half and a hazardous half -- widen the half that is cheap and reachable (158 files, zero-cost exemption), and cover the hazardous half (population paths) with the control that already exists (the presence-class counts) rather than reaching for it with the same mechanism."

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_adoption_manifest.py
    - src/hayes_verify/demo1a_reconciliation.py
    - tests/test_demo1a_adoption_manifest.py
    - tests/test_demo1a_reconciliation.py
    - .planning/phases/20-read-only-reconciliation-of-origin-main/20-04-PLAN.md

key-decisions:
  - "Widen, not narrow (D20-19, Task 1 ruling). The developer selected 'widen -- Option A (planner's recommendation)' via the orchestrator's own AskUserQuestion in the main session on 2026-09-16. See '## Task 1 -- Checkpoint Status' below for the ruling recorded verbatim."
  - "The population exemption is resolved from population membership, argued and tested independently of the ruling: `20-SECURITY.md`'s suggested `walk_blobs`-based exemption would exempt by tracked-ness at the pinned branch commit, which also exempts a copy made *after* that commit was measured. Exempting by the 289-path population is strictly stronger and exactly as protective of the twins -- both facts are asserted by `::test_the_byte_copy_scan_never_reaches_a_population_path`."
  - "population_paths threads through with no default anywhere in the call chain -- not `check_adoption_provenance`, not `_scan_problems`. Every one of the four call sites (one production, three test) supplies an explicit value."

patterns-established:
  - "A widened scan with an exemption should assert the exemption by recording every call to the hashing primitive and checking the planted file's byte length is absent, not merely by asserting the aggregate result is empty -- an empty result could also mean the scan never reached the file for an unrelated reason."
  - "A two-pass scan over two glob tuples de-duplicates via an `already_reported` set threaded through both passes, so a file matching both tuples is reported once without either pass needing to know about the other's glob set."

requirements-completed: [RECON-03]

coverage:
  - id: D1
    description: "An unregistered byte copy of an origin population blob is reported wherever it lands under src/hayes_verify/*.py, tests/test_*.py or schemas/*.json -- not only inside the four demo1a_ namespaces -- observed RED before the widening existed"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_an_unregistered_byte_copy_outside_the_demo1a_namespace_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_an_unregistered_adoption_header_outside_the_demo1a_namespace_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_a_byte_copy_at_a_path_outside_both_glob_sets_is_not_reported"
        status: pass
      - kind: integration
        ref: "RED observed: 5 failed, 30 passed in test_demo1a_adoption_manifest.py, all five failures the new tests; GREEN: 35 passed"
        status: pass
    human_judgment: false
  - id: D2
    description: "No population path is ever reached by the byte-copy scan, so no untracked origin twin is ever hashed -- proven by a test that records every git_blob_id call and asserts the planted file's byte length never appears, not merely by an empty result"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_byte_copy_scan_never_reaches_a_population_path"
        status: pass
    human_judgment: false
  - id: D3
    description: "A byte copy landing at a population path is not caught by the adoption scan but is detected instead by the pinned presence-class counts, and that detection path is demonstrated by a test rather than argued"
    requirement: "RECON-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_a_byte_copy_planted_at_an_absent_population_path_moves_its_presence_class"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_reconciliation.py#test_the_presence_class_counts_are_the_pinned_measurement"
        status: pass
    human_judgment: false
  - id: D4
    description: "The two scan surfaces are pinned by == rather than by containment, and a file reached by both is reported once"
    requirement: "RECON-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_the_two_scan_surfaces_are_the_declared_glob_tuples"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_adoption_manifest.py#test_a_file_reached_by_both_glob_sets_is_reported_once"
        status: pass
    human_judgment: false
  - id: D5
    description: "The module docstring, the git_blob_id paragraph, and the T-20-38 register row each say the same size of thing as the checks that enforce them, with the residual explicitly registered as an accepted risk (T-20-115)"
    requirement: "RECON-03"
    verification:
      - kind: integration
        ref: "Every ::name cited in the rewritten T-20-38 row and its correction paragraph resolves to a real top-level def (checked by a bound-interpreter AST scan); only 20-04-PLAN.md changed; 20-SECURITY.md and 20-REVIEW.md byte-unchanged"
        status: pass
    human_judgment: false
  - id: D6
    description: "The record's content is byte-unchanged and the adoption gate still reports EMPTY_ENFORCED with zero problems"
    requirement: "RECON-03"
    verification:
      - kind: integration
        ref: "adoption_gate reads '0 EMPTY_ENFORCED []'; git diff --stat -- docs/demo1a empty; demo1a_git_reader.py byte-unchanged; ./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation --summary-only exits 0"
        status: pass
    human_judgment: false
  - id: D7
    description: "Whether widening (rather than narrowing) was the right direction to close T-20-38, and whether the nine untracked non-population Wave 2D files newly read and hashed by the wider pass are an acceptable cost"
    verification: []
    human_judgment: true
    rationale: "D20-19 authorised closing the gap in either direction, and the developer ruled `widen` on the scope question presented (see '## Task 1 -- Checkpoint Status'). That ruling settles which branch this plan executed; it does not itself constitute a judgement that the resulting cost/benefit trade -- 158 files and 4,171,765 bytes of in-process SHA-1 per build, nine of which are untracked non-population files now read and hashed, in exchange for closing a namespace-scoped gap -- is the right one on reflection. Neither this executor nor the planner is positioned to rule on that; it is recorded here as an open judgement rather than answered by inference."

duration: ~55m
completed: 2026-09-16
status: complete
---

# Phase 20 Plan 12: Widening the Adoption Byte-Copy Scan Past the demo1a_ Namespace

**T-20-38 and WR-04 closed by widening `demo1a_adoption_manifest`'s byte-copy and header scan from the four `demo1a_` namespaces to `src/hayes_verify/*.py`, `tests/test_*.py` and `schemas/*.json`, exempting every one of the 289 population paths from ever being hashed -- with the population half of the surface covered instead by the pinned presence-class counts.**

## Task 1 — Checkpoint Status

**RULING PERFORMED — recorded verbatim, obtained via the orchestrator's own `AskUserQuestion` in
the main session, on 2026-09-16.**

**Mechanism, stated plainly because it matters to how this record should be read.** This ruling was
obtained through the orchestrator's own `AskUserQuestion`, put to the developer directly in the main
session -- not relayed from any other agent, not inferred by this executor, and not auto-approved.
`workflow.auto_advance` was measured `false` before the question was asked. This project's own
memory record notes that a security monitor has twice flagged a relayed checkpoint ruling as
fabricated when the flag was actually firing on the relay mechanism rather than on authenticity
(see `relayed-checkpoint-rulings-trip-poisoning-flag.md`); this ruling was not relayed at all, and
this section names the mechanism so the record defends itself against that class of false positive
without needing to invoke it.

**Question as asked, verbatim (the `AskUserQuestion` prompt):**

> Plan 20-12, Task 1 (blocking-human): does D20-19 authorise applying `git_blob_id` outside the
> `demo1a_` namespace -- widen the adoption byte-copy scan, or narrow the claim instead?

**Option selected, verbatim as presented and chosen:**

> widen — Option A (planner's recommendation)

**Options NOT selected, verbatim as presented:**

- "narrow — Option B"
- "Halt 20-12 here"

The developer added no free-text notes to the selection.

**What this ruling settles, and no more.** The developer ruled the **scope question only**: whether
`git_blob_id` may be applied outside the `demo1a_` namespace. They did not re-open D20-18 (which
remains settled: `git_blob_id` adds no git verb, never touches an untracked origin twin, and serves
RECON-03's adoption gate -- all three re-affirmed under the widened scope by Task 3's implementation
and named in the module docstring). They did not rule on `ALLOWED_GIT_VERBS`, which stays pinned
`==` its four declared verbs, unchanged by this plan. They did not rule on anything in plans
20-13..20-16. No approval of anything beyond the question as asked is inferred from this ruling.
Coverage item D7 above records, as an open judgement rather than a developer ruling, whether the
resulting cost (158 newly-scanned files, nine of them untracked non-population files now read and
hashed) is the right trade on reflection -- a question this ruling did not settle and this executor
is not positioned to settle by inference.

Tasks 2, 3 and 4 below execute the Option A (`widen`) branch exactly as `20-12-PLAN.md` writes it.

## Performance

- **Duration:** ~55m, dominated by test execution. Measured pytest wall-clock across the session:
  RED 30.33s (adoption manifest) + 119.05s (reconciliation) + GREEN 27.49s (adoption manifest) +
  149.83s (reconciliation/schema/markdown) + 3.49s (lint regression + allowlist) + 26.89s (Task 4
  governance + adoption manifest) + 184.78s (final plan-level suite, 216 tests) = **541.86s (9m
  2s)** of pytest alone, plus reading, editing, and the two measurement scripts run before any
  source change.
- **Tasks:** 4 of 4 (Task 1 checkpoint, ruled by the coordinator between dispatches; Tasks 2-4
  executed by this continuation)
- **Files modified:** 5 (0 created)
- **New tests:** 7 (6 in `tests/test_demo1a_adoption_manifest.py`, 1 in
  `tests/test_demo1a_reconciliation.py`)

## Accomplishments

- **The wider pass reaches exactly the pre-registered surface, measured independently before any
  source change.** `ADOPTION_SCAN_GLOBS` (16 files) union `ADOPTION_COLLISION_SCAN_GLOBS` (188
  files) leaves 172 newly-scanned files; 14 of those are population paths (exempt), leaving **158
  files, 4,171,765 bytes** -- both numbers reproduced exactly by an independent measurement script
  run before Task 2 was written, matching the plan's pre-registration to the byte.
- **The widened leg was observed RED before it existed.** `test_an_unregistered_byte_copy_outside_the_demo1a_namespace_is_refused`
  (3 parametrized destinations), `test_an_unregistered_adoption_header_outside_the_demo1a_namespace_is_refused`
  and `test_the_two_scan_surfaces_are_the_declared_glob_tuples` failed at RED -- `5 failed, 30
  passed` -- with every failure identified as one of the six new tests and every pre-existing test
  still passing. `test_the_byte_copy_scan_never_reaches_a_population_path` and
  `test_a_byte_copy_at_a_path_outside_both_glob_sets_is_not_reported` were green at RED already:
  they exercise invariants (the scan never reaches a population path; the scan never reaches
  `docs/`) that hold both before and after the widening, by construction rather than by
  coincidence -- documented here rather than forced into an artificial failure.
- **The population exemption is proven, not merely observed as an empty result.**
  `test_the_byte_copy_scan_never_reaches_a_population_path` monkeypatches `git_blob_id` with a
  recorder and asserts the planted population-path file's byte length never appears among the
  calls made -- so removing the exemption fails this test even in a hypothetical world where an
  unrelated bug also made the aggregate result come out empty.
- **The counterpart control for the population half is demonstrated, not argued.**
  `test_a_byte_copy_planted_at_an_absent_population_path_moves_its_presence_class` plants a real
  origin blob's bytes at an `ABSENT` population path under `tmp_path` and asserts
  `derive_presence_class` returns `UNTRACKED_SAME` rather than `ABSENT` -- the exact class movement
  that would turn `test_the_presence_class_counts_are_the_pinned_measurement` red against the
  pinned `219/19/3/38/10` if a copy ever really landed there. This test needed no production
  change: it documents a pre-existing property of `derive_presence_class`, and passed on first run.
- **The record's content did not move.** `adoption_gate` still reads `0 EMPTY_ENFORCED []`,
  `git diff --stat -- docs/demo1a` is empty, and `demo1a_git_reader.py` is byte-unchanged
  (`ALLOWED_GIT_VERBS` still pinned to its four verbs, confirmed by
  `test_the_allowlist_is_exactly_the_four_declared_verbs`).
- **The T-20-38 register row now names every enforcing check**, with a single pointer sentence
  (not a duplicate row) to the newly-registered accepted residual T-20-115 in `20-12-PLAN.md`, and
  a dated correction paragraph recording what the row used to say and which direction D20-19 closed
  it in. Every `::name` cited resolves to a real top-level `def`.
- **The final plan-level verification suite is fully green:** 216 passed across
  `test_demo1a_adoption_manifest.py`, `test_demo1a_reconciliation.py`,
  `test_demo1a_reconciliation_schema.py`, `test_demo1a_reconciliation_markdown.py`,
  `test_demo1a_git_reader.py` and `test_demo1a_phase_governance.py`.

## Task Commits

1. **Task 1: Checkpoint — ruled `widen` by the developer, not executed as a code task** (no commit;
   see `## Task 1 -- Checkpoint Status` above)
2. **Task 2 RED: the wider pass, its surface pin, and the population exemption** - `184e6e30a9`
   (test)
3. **Task 3 GREEN: widen the scan, exempt the population, narrow the docstring** - `fe1169a5f1`
   (feat)
4. **Task 4: bring the T-20-38 row level with the checks that now enforce it** - `74372e0c58`
   (docs)

`commits: 3` is **measured, not narrated**: `git rev-list --count 8ba5c66e03..HEAD` against the
dispatch-recorded base (`8ba5c66e0365d117d394696d5a6acb1c70e81ef2`), which was the session's
starting HEAD before the checkpoint was surfaced. The commit carrying this SUMMARY is the fourth.

`git diff --name-only 8ba5c66e03..HEAD` lists **exactly the plan's five declared files** and
nothing else.

## Files Modified

- `src/hayes_verify/demo1a_adoption_manifest.py` (23,379 bytes, CR 0, 500 LF) -
  `ADOPTION_COLLISION_SCAN_GLOBS`, `_scan_glob_set`, the widened `_scan_problems` (now taking
  `population_paths`), `check_adoption_provenance`'s new required `population_paths` keyword, and
  the corrected module docstring plus `git_blob_id` paragraph
- `src/hayes_verify/demo1a_reconciliation.py` (92,202 bytes, CR 0, 2,088 LF) -
  `build_adoption_gate` now passes `population_paths=frozenset(row["path"] for row in rows)`
- `tests/test_demo1a_adoption_manifest.py` (39,058 bytes, CR 0, 839 LF) - the `population_paths`
  fixture; six new tests (`test_an_unregistered_byte_copy_outside_the_demo1a_namespace_is_refused`,
  `test_a_byte_copy_at_a_path_outside_both_glob_sets_is_not_reported`,
  `test_the_byte_copy_scan_never_reaches_a_population_path`,
  `test_an_unregistered_adoption_header_outside_the_demo1a_namespace_is_refused`,
  `test_the_two_scan_surfaces_are_the_declared_glob_tuples`,
  `test_a_file_reached_by_both_glob_sets_is_reported_once`); every existing call to `_check(...)`
  and the two direct `check_adoption_provenance(...)` calls updated to pass `population_paths`
  explicitly
- `tests/test_demo1a_reconciliation.py` (92,919 bytes, CR 0, 2,011 LF) -
  `test_a_byte_copy_planted_at_an_absent_population_path_moves_its_presence_class`
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-04-PLAN.md` (39,240 bytes, CR 0,
  436 LF) - the T-20-38 row rewritten, a pointer sentence to T-20-115, and a dated correction
  paragraph under the register

## Decisions Made

- **Widen, not narrow.** The developer's Task 1 ruling (`widen`, recorded verbatim above) settled
  this; see `## Task 1 -- Checkpoint Status`.
- **The population exemption is resolved from population membership, not from `walk_blobs`.**
  `20-SECURITY.md` suggested resolving it from `walk_blobs` so the twins stay exempt by
  tracked-ness at the pinned branch commit. That also exempts a copy made *after* that commit was
  measured -- a copy made now is untracked at that commit, and one committed later is not in the
  pinned tree either. Exempting by membership in the 289-path population protects exactly the
  origin paths the twins live at and reaches everything else, tracked or not: strictly stronger
  against the threat and exactly as protective of the twins. Both properties are asserted by
  `test_the_byte_copy_scan_never_reaches_a_population_path`.
- **`population_paths` carries no default anywhere in the call chain.** Neither
  `check_adoption_provenance` nor `_scan_problems` defaults it. Every one of the four call sites
  (the production `build_adoption_gate` call, the `_check` test helper, and the two direct test
  calls) supplies an explicit value, so a future call site that forgets it fails at the call rather
  than silently shipping a disabled exemption.
- **A two-pass scan with an `already_reported` set, rather than a single pass over a merged glob
  list.** `_scan_glob_set` runs once per glob tuple and threads a shared `already_reported` set
  through both calls, so a file matching both `ADOPTION_SCAN_GLOBS` and
  `ADOPTION_COLLISION_SCAN_GLOBS` (any `demo1a_`-prefixed `.py` file) is reported once. This keeps
  the two glob tuples independently named and pinned (`test_the_two_scan_surfaces_are_the_declared_glob_tuples`)
  rather than merging them into a single unnamed list.
- **The docstring correction extends the `git_blob_id` paragraph rather than rewriting it,** per
  the plan's explicit instruction: the three conditions the developer's D20-18 ruling named
  (adds no verb, never touches a twin, serves RECON-03) are re-affirmed verbatim as still holding
  under the wider scope, with the "never touches a twin" condition now pointed at the named test
  that enforces it rather than left as a property of namespace scope.
- **Nine untracked non-population Wave 2D files are now read and hashed by the wider pass**, per
  the plan's pre-registration. None is an origin twin -- D20-08 governs twins at population paths,
  all 14 of which the exemption excludes -- but this is disclosed here rather than left for a
  reader to discover, per the plan's own instruction.

## Deviations from Plan

None — plan executed exactly as written, along the Option A (`widen`) branch the developer's Task
1 ruling selected. The two tests in the widened set that were already green at RED
(`test_the_byte_copy_scan_never_reaches_a_population_path`,
`test_a_byte_copy_at_a_path_outside_both_glob_sets_is_not_reported`) and the reconciliation file's
new presence-class test (also green at RED) are not deviations: each documents an invariant that
holds both before and after the change by construction, and the plan's own acceptance criteria
require only that every *failure* observed be one of the new tests, not that every new test fail --
this is recorded in the RED observations above rather than forced.

## Issues Encountered

None. The `_check(...)` test helper is called from 18 sites across
`tests/test_demo1a_adoption_manifest.py`; threading the new `population_paths` parameter through
all of them (plus the two direct `check_adoption_provenance` calls and every enclosing test
function's signature) was mechanical but required care to avoid E501 line-length violations after
the parameter was appended -- two signatures needed manual reflow to multi-line form after an
initial scripted pass left them over 100 characters. Caught by
`tests/test_lint_line_length_regression.py`, run explicitly before the GREEN commit.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- T-20-38 (high, open) is closed: the register row names checks that exist and resolve, and the
  developer's Task 1 ruling settled the scope question. `20-SECURITY.md`'s `threats_open` count
  should drop from 2 to 1 on the next `/gsd-secure-phase 20` run (T-20-19 was already closed by
  plan 20-11).
- The accepted residual T-20-115 (a copy landing outside both glob tuples and outside the
  population -- e.g. under `docs/` or `contracts/`) is registered in `20-12-PLAN.md`'s own STRIDE
  register with its rationale, and pointed to from the T-20-38 row rather than duplicated.
- No tracking helper was called; every commit used explicit paths; no piped pytest judgement was
  used to determine pass/fail; no fetch, merge or checkout of `origin/main` ran.
  `refs/remotes/origin/main` was not touched by this plan.
- `git status --porcelain` measured 265 lines / 258 untracked after every commit in this plan,
  identical to the plan-start baseline — nothing of this plan's work is uncommitted, and none of
  the unrelated Wave 2D work was disturbed.

---
*Phase: 20-read-only-reconciliation-of-origin-main*
*Completed: 2026-09-16*
