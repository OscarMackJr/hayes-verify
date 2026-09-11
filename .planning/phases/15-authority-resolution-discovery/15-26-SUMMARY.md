---
phase: 15-authority-resolution-discovery
plan: 26
subsystem: testing
tags: [gap-closure, disposition-record, citation-resolution, records-plan, governance]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "plans 15-18..15-25's own closures of GC-WR-01..GC-WR-09/GC-IN-01/GC-IN-03..IN-06,
      and the two developer rulings (15-RESEARCH.md correction, six-line historical pin) plan
      15-25 recorded in STATE.md section Decisions"
provides:
  - "tests/test_demo0_review_dispositions.py's _closed_row_problems (extracted, then strengthened
    to require every citation in a closed row to resolve, not merely one) and the three-form
    _citations resolver (full tests/<file>.py::<name>, bare ::<name>, bare test_<name>)"
  - "15-REVIEW-DISPOSITIONS.md's dated amendment, naming the ten round-one rows the gap-closure
    re-review found closed only for the measured shape, paired with their superseding GC finding"
  - "15-REVIEW-GAPCLOSURE-DISPOSITIONS.md -- a standalone record dispositioning all 15
    15-REVIEW-GAPCLOSURE.md findings"
affects: [15-27]

tech-stack:
  added: []
  patterns:
    - "Every-citation-must-resolve, not any-one-resolves -- the same class of strengthening the
      round-one review itself exists to close, applied reflexively to the gate that checks the
      disposition records themselves"
    - "A second, sibling disposition record over a second review document, sharing the first
      record's own five-column shape and disposition vocabulary rather than inventing a new one"
    - "An append-only amendment naming its own supersession map by ID pairing, never editing the
      superseded row -- the same accept-and-pin-shape discipline as Phase 12's Q12-A ruling,
      applied to a disposition table instead of a lint exemption list"

key-files:
  created:
    - .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md
  modified:
    - tests/test_demo0_review_dispositions.py
    - .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Task 1's test-file changes were committed together with Task 2's two documents, in a single
    combined commit, per this plan's own action text ('commit Task 1 only together with Task 2's
    documents') -- disclosed as the plan's own instruction, not a deviation from the executor's
    default per-task commit protocol"
  - "The plan's own Task 1 -k selector has operator-precedence ambiguity ('and' binds tighter than
    'or'); measured directly and disclosed: it selects 6 of the file's 10 tests, none of which are
    the two GC-document tests (their own names both contain the substring the trailing clause
    excludes) -- those two were verified by name instead"
  - "The Step D non-vacuity probes were captured once, after Task 2's own documents already
    existed, rather than strictly before -- disclosed; the probes' own logic (a fabricated
    committed-side git answer) is unaffected by that ordering and remains valid evidence"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
---

# Phase 15 Plan 26: GC-IN-02, the round-one amendment, and the gap-closure disposition record Summary

**`_closed_row_problems` now requires every citation in a closed disposition row to resolve, not merely one (GC-IN-02); `15-REVIEW-DISPOSITIONS.md` carries a dated, append-only amendment naming the ten rows the gap-closure re-review found closed only for the measured shape; and a new standalone `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` dispositions all 15 `15-REVIEW-GAPCLOSURE.md` findings, 14 closed and 1 corrected.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed (committed together, per this plan's own instruction -- see Decisions)
- **Files modified:** 4 (1 test, 2 planning records modified, 1 planning record created)

## Accomplishments

- **GC-IN-02 closed.** `_closed_row_problems(text)` was extracted from
  `test_every_closed_disposition_names_a_test_that_exists` (Step A, behaviour-preserving), then
  strengthened so a closed row's *every* citation must resolve, not merely one. `_citations` now
  resolves three forms: a full `tests/<file>.py::<name>` span; a bare `::<name>` continuation,
  resolved against the nearest preceding file mention in the same cell; and a bare `test_<name>`
  token, resolved the same way -- exactly the two shapes the review named (`WR-04`'s six bare
  `test_<name>` continuations, `WR-09`'s three bare `::<name>` continuations).
- **The real 28-row table measured clean.** Walking the strengthened parser over
  `15-REVIEW-DISPOSITIONS.md`'s own 28-row table found **54 citations across the closed rows, all
  54 resolving** -- zero unresolved, so no STOP-AND-RETURN condition fired and no existing "closed"
  row needed reopening.
- **A new committed test proves the old rule's own blind spot.**
  `test_the_citation_checker_rejects_a_row_with_one_invented_citation` builds a synthetic row
  citing one real test and one invented one; under the old any-one-resolves rule it reported zero
  problems (captured verbatim as the RED), and under the new rule it names the invented citation.
- **The amendment.** `15-REVIEW-DISPOSITIONS.md` gained a dated section, appended after its final
  line with nothing above it edited, naming each of the ten rows (`CR-03`, `CR-05`, `CR-06`,
  `WR-01`, `WR-04`, `WR-09`, `WR-10`, `WR-12`, `IN-05`, `IN-07`) the gap-closure re-review found
  closed only for the measured shape, paired with its superseding `GC-` finding and a closing
  check citing the plan that actually closed it. A dedicated `GC-WR-08 disposition detail` section
  states, in words, that six historical `SUMMARY` lines were pinned by exact hash (not edited) and
  that `15-RESEARCH.md`'s ten validation commands were corrected in place, each per the developer's
  ruling of 2026-09-10 recorded in `STATE.md` section Decisions -- cited, never re-worded or
  re-ruled.
- **`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` written.** A standalone record dispositioning all 15
  `15-REVIEW-GAPCLOSURE.md` findings (9 WARNING, 6 INFO): 14 `closed` with named, resolving tests;
  1 `corrected` (`GC-IN-04`, prose-only -- the mutation-kills module's stale mutant/target counts
  and killer-identity claim). Rows whose closing plan disclosed a deviation bearing on the closure
  say so in their own cell (`GC-WR-05`'s unit-test-only sixth disagreement shape from plan `15-19`;
  `GC-WR-02`/`GC-WR-06`/`GC-WR-07`'s byte-exact-checksum neutralised-control proof from plan
  `15-21`; `GC-WR-03`'s scratch-copy-harness RED capture from plan `15-23`).
- **New gates for both documents.**
  `test_every_gap_closure_review_finding_is_dispositioned_exactly_once` (the `GC-` heading set
  equals the new record's row-ID set, 15 in all, no ID repeated),
  `test_every_closed_gap_closure_disposition_names_only_tests_that_exist` (the same
  `_closed_row_problems` rule, applied to the new document),
  `test_the_gap_closure_review_is_byte_unchanged_since_its_commit` (`15-REVIEW-GAPCLOSURE.md`
  unchanged since `9b378754d6`), `test_the_round_one_disposition_record_only_grows` (the round-one
  record's committed bytes are an exact prefix of its working bytes), and
  `test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows` (the amendment names
  exactly the ten rows, each correctly paired, every citation resolving).
- Both review documents (`15-REVIEW.md`, `15-REVIEW-GAPCLOSURE.md`) confirmed byte-unchanged
  throughout, by their own dedicated tests and by direct `git diff --quiet` against their commits.
  The round-one record's append-only proof
  (`git diff -U0 3be830fedf ... | grep -c '^-[^-]'`) printed `0` both before and after the commit.
- Post-commit phase gate: `212 passed` (`tests/test_demo0_*.py` -- including this file and the
  governance file -- plus the line-length and enforced-claim gates), matching the pre-commit run
  exactly.

## Task Commits

1. **Tasks 1 and 2 (combined): GC-IN-02, the amendment, and the GC disposition record** -
   `2c853d1c8f` (feat) -- `_closed_row_problems` extraction and strengthening, the six new tests,
   the amendment, the new `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`, and the `## Plan 15-26`
   `15-GAP-RED-OBSERVATIONS.md` append, all in one commit per this plan's own instruction (see
   Decisions)

No separate plan-metadata commit precedes this SUMMARY; the SUMMARY commit is the plan's closing
commit.

## Files Created/Modified

- `tests/test_demo0_review_dispositions.py` -- module docstring widened from three to four
  hazards; new constants (`_DISPOSITIONS_COMMIT`, the `_GC_*` path/commit/regex constants,
  `_AMENDMENT_HEADING`, `_EXPECTED_AMENDMENT_PAIRINGS`, the three-form citation regexes);
  `_gc_disposition_rows` added; `_citations` rewritten to the three-form resolver;
  `_closed_row_problems` extracted and strengthened; `test_every_closed_disposition_names_a_test_
  that_exists` now calls it; six new tests added
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- amendment
  appended after the final line (a `---` rule, the amendment heading, a dated opening paragraph,
  the ten-row supersession table, a `GC-WR-08 disposition detail` section, and the closing
  no-superseded-row sentence); no existing byte edited
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` --
  new: header, "the fact a reader must not have to discover" section, the 15-row table, a D15-19
  re-verification section, a full-suite-budget section, and the re-review-path rule
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-26` (both tasks' RED captures, the selector-precedence disclosure, the Step D
  non-vacuity probes); the pre-existing 259049-byte prefix confirmed byte-identical up to the
  append point, both before and after the commit

## Decisions Made

- **Combined commit for Tasks 1 and 2**, per this plan's own action text: "Leave the new-document
  and amendment tests red until Task 2, and commit Task 1 only together with Task 2's documents."
  Both tasks' file changes landed in one commit, `2c853d1c8f`.
- **Selector-precedence disclosure** (see Deviations below): the plan's own Task 1 `-k` expression
  does not select the two GC-document tests; measured and disclosed rather than silently ignored.
- **Step D probe ordering disclosure** (see Deviations below): captured once, after Task 2's
  documents already existed.

## Deviations from Plan

### Auto-fixed issues

None. No bug, missing critical functionality, or blocking issue was found in this plan's own
scope beyond the measurement corrections below.

### Measurement/process disclosures (Rule 10)

**1. The plan's own Task 1 `-k` selector does not select the two GC-document tests.** The literal
expression --
`citation or byte_unchanged or only_grows or missing_and_an_undeclared or dispositioned_exactly_once and not gap_closure`
-- parses (pytest's `-k`, like Python, binds `and` tighter than `or`) as `citation OR
byte_unchanged OR only_grows OR missing_and_an_undeclared OR (dispositioned_exactly_once AND NOT
gap_closure)`, not as `not gap_closure` applied to the whole expression. Measured directly:
`6 passed, 4 deselected` against the six tests that existed at Step B's own moment, none of which
are `test_every_gap_closure_review_finding_is_dispositioned_exactly_once` or
`test_every_closed_gap_closure_disposition_names_only_tests_that_exist` (both names contain the
substring `gap_closure`, which the trailing clause excludes from the fifth OR-arm only, not from
the whole expression). Both were instead verified directly, by qualified name, both before Task 2
(RED, document absent) and after (green). No selector was weakened; the actual scope is disclosed
here and in `15-GAP-RED-OBSERVATIONS.md`, per the binding overrides' own instruction to verify
every `-k` selector actually selects what it claims.

**2. The Step D non-vacuity probes were captured once, after Task 2's documents already existed,
not strictly before.** The plan's own Step D instruction places the probes inside Task 1, before
either document is written. This execution captured them once, after both tasks' file changes
were already in the working tree (before either was committed) -- a process-ordering deviation,
not a substance one: each probe fabricates only the *committed*-side git answer via a monkeypatched
`subprocess.run`, and checks it against whatever the real working file's bytes are at the moment
it runs, so its proof of non-vacuity (the test *can* fail) holds regardless of which task's state
the working file was in. The untouched-file byte counts recorded in
`15-GAP-RED-OBSERVATIONS.md` reflect the post-Task-2 file size (`15-REVIEW-DISPOSITIONS.md` at
35259 bytes, after the amendment), not the pre-amendment 25753 bytes -- disclosed explicitly at
the point of measurement rather than mis-stated as the earlier figure.

Neither deviation changes GC-IN-02's scope, weakens any assertion, or touches a D15 decision. No
checkpoint was needed; this plan has none.

## Threat Flags

None. This plan touches no `src/` file, adds no network endpoint, auth path, or file-access
pattern outside its own threat model's scope (disposition-record correctness), and introduces no
new schema or trust boundary.

## Known Stubs

None. No hardcoded empty value, placeholder text, or unwired data source was introduced.

## Disposition counts

- **Round-one amendment:** 10 of 28 rows superseded (CR-03, CR-05, CR-06, WR-01, WR-04, WR-09,
  WR-10, WR-12, IN-05, IN-07), each paired with its superseding `GC-` finding; the other 18
  round-one rows are unaffected and remain as originally written.
- **Gap-closure record:** 15 findings dispositioned -- 14 `closed`, 1 `corrected` (`GC-IN-04`), 0
  `accept`.
- **Total citations resolved across both records (this plan's own measurement):** 54 in the
  round-one table (all pre-existing, re-verified under the strengthened every-citation rule) + the
  gap-closure record's own citation set (one or more per closed row, all resolving, confirmed by
  `test_every_closed_gap_closure_disposition_names_only_tests_that_exist`) + the amendment's own
  closing-check citations (confirmed by `test_the_amendment_supersedes_exactly_the_ten_partially_
  closed_rows`).

## Append-only proof

`git diff -U0 3be830fedf -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md | grep -c '^-[^-]'`
-> `0`, measured before the commit and again after.

## Interpreter invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest (never the bare interpreter name), and lint ran through the venv-pinned ruff executable, as
the repository's environment-invariant rule requires. The scratchpad probe scripts used the same
venv-pinned interpreter.

## Gate results (post-code-change, pre-commit)

- Dispositions file alone: 10 passed
- Governance gate: 11 passed
- Combined dispositions + governance: 21 passed, no deselection, no xfail remaining
- Line-length regression gate: 8 passed
- Portfolio enforced-claim gate: 14 passed
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim): 212 passed
- Ruff on the edited test file: clean
- Long-line sweep (lines over 100 characters) on the edited `.py` file: none found

## Gate results (post-commit)

Re-run after the plan's own commit, one process each:

- Dispositions file alone: 10 passed
- Governance gate: 11 passed
- Line-length regression gate: 8 passed
- Portfolio enforced-claim gate: 14 passed
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim): 212 passed --
  matches the pre-commit run exactly
- Both review-immutability commands: `git diff --quiet 9b378754d6 -- .../15-REVIEW-GAPCLOSURE.md`
  and `git diff --quiet 3df5b59574 -- .../15-REVIEW.md`, both exit `0`
- Round-one append-only proof: `0`

## Worktree counts

`git status --porcelain | grep -c '^ M'` -> `7`; `git status --porcelain | grep -c '^??'` -> `255`
(both measured immediately after the commit). Matches the dispatch-time baseline exactly. Only
this plan's four named files were staged and committed, in one commit, by explicit path -- no
`git add -A`/`git add .`/`git commit -a`, `git clean`, `git reset`, `git stash`, or
`git checkout --` was used.

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged throughout** -- this plan performed no git write against `../ems`; its own reads
  were read-only `git --no-optional-locks` calls against this repository's own history.

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Issues Encountered

None beyond the two measurement/process disclosures above, both resolved before the commit. No
lint failures, no line-length overflows, no package installs, no authentication gates, no
`checkpoint:human-verify`/`checkpoint:decision` in this plan (it has none, per its own "Decision
status" note), and no STOP-AND-RETURN condition fired (Step C's real-table measurement found every
one of 54 citations resolving; no citation in the amendment or the new GC record failed to
resolve; neither review document needed an edit).

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- GC-IN-02 is closed with a named enforcing test, per this repository's `CLAUDE.md` rule.
- The round-one record is corrected forward without losing a byte of history, and all 15
  gap-closure findings are dispositioned with a resolvable check or a stated correction.
- Both review documents (`15-REVIEW.md`, `15-REVIEW-GAPCLOSURE.md`) are provably unchanged.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- **Flag for re-review #2:** none from this plan's own surface. Plan `15-24`'s own SUMMARY named
  an open flag (whether any fixture in the authority-record test files accidentally depends on
  dict-key iteration order via `_semantic_contradictions`'s own `list` return) that remains
  outstanding and is carried forward here for visibility, not resolved by this plan.
- Remaining round-2 gap-closure work (`15-27`) is unaffected by this plan's surface; `15-27`'s own
  full-suite budget request to the developer is untouched by anything here.

## Self-Check

- `tests/test_demo0_review_dispositions.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` --
  FOUND, created
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND,
  modified
- Commit `2c853d1c8f` -- FOUND in `git log --oneline`

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
