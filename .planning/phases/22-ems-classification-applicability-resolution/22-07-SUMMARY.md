---
phase: 22-ems-classification-applicability-resolution
plan: 07
subsystem: applicability-resolution
tags: [gap-closure, wr-03, wr-04, wr-05, d22-07, d22-08, load-bearing, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-06's module (sixteen codes, the split precedence walk, the recognised authority and rule shapes), _load_bearing_pair, the D22-08 synthetic fixture and the throwaway-repository helpers; 22-REVIEW.md's WR-03, WR-04 and WR-05"
provides:
  - "A target_classification precondition at the top of both entry points: None or a dict of str field names to one of EXPECTED_CLASSIFICATION_STATES, else ApplicabilityPreconditionError before any git read"
  - "A type-safe pure walk: _target_fact_known reads any non-str fact as unknown, so applicability_refusal never raises TypeError"
  - "_DOCUMENT_PARSE_FAILURES = (ValueError, RecursionError) and _parse_document: a deeply nested blob refuses EMS_SOURCE_DOCUMENT_UNREADABLE, cited"
  - "Read failures at a resolved pin raise ApplicabilityPreconditionError chained to the GitReadError (_source_read_failed, _read_source_bytes); EMS_SOURCE_REFUSED_AS_AUTHORITY now means only a classifier refusal"
  - "_REGULAR_FILE_MODES = {100644, 100755} and _regular_file_entry: a symlink or gitlink at the authority path is classified as absent and never read"
  - "Twelve new tests (23 items): seventeen reproductions through real throwaway repositories and six load-bearing legs"
affects: [22-08, 22-09, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 10700
  tasks: 2
  commits: 2
  plan_head_before: e7009398abecdd33efb83306780c9613194ac97f

tech-stack:
  added: []
  patterns:
    - "A caller argument or an unreadable repository raises; only EMS content that was actually read returns a refusal code"
    - "Every new check is a separate module attribute read at call time, so a leg can neutralise it in memory"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-07-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "The five design decisions of 22-07-PLAN.md were implemented as written. None was re-decided."
  - "A private _classify_ems_source_with_failure carries the adapter's swallowed git exception to _read_admitted_authority, so the raise can chain to it. The public classify_ems_source_at_pin keeps its dict contract (deviation 1)."
  - "The refused record was not widened. Once read failures raise, a refused record at this fixed, non-draft path means exactly one thing: no regular-file blob at the path at the pin."

patterns-established:
  - "A git read failing after _require_resolvable_pin is the repository failing to be read, never EMS content refusing"

requirements-completed: [APPLIC-01, APPLIC-02]

duration: 55min
completed: 2026-09-18
---

# Phase 22 Plan 07: WR-03, WR-04 and WR-05 Gap Closure Summary

**What changed.** Four kinds of bad input used to crash the resolver or pass as a content refusal:
a malformed target, a pathologically nested registry blob, a partly unreadable repository, and a
non-regular tree entry at the authority path. Each is now handled by a named check.

- A `target_classification` that is not `None` or a mapping from `str` names to one of the three
  states raises `ApplicabilityPreconditionError` from both entry points.
- The pure walk reads an unhashable fact as unknown.
- A blob nested past the parser's recursion limit refuses `EMS_SOURCE_DOCUMENT_UNREADABLE` with
  its one citation.
- A missing tree or blob below a resolved pin raises `ApplicabilityPreconditionError`, chained to
  the `GitReadError`.
- Only a `100644` or `100755` entry at the authority path is ever read.

## Performance

- **Duration:** about 55 min, including a 22.9-min DEMO-0 regression and an 11.8-min glob
- **Started:** 2026-09-19T02:04:51Z (UTC; 2026-09-18 local, the date the RED records carry)
- **Completed:** 2026-09-19T02:59Z (UTC)
- **Tasks:** 2
- **Files modified:** 3 (plus this SUMMARY)

## Task Commits

1. **Task 1: the tracer -- WR-03/04/05 reproduced RED, then closed.** `9159fc6576`
   (`feat(22-07)`). Files: `src/hayes_verify/demo1a_applicability_resolution.py`,
   `tests/test_demo1a_applicability_resolution.py`.
2. **Task 2: six load-bearing legs and both RED records.** `457a7c322a` (`test(22-07)`). Files:
   `tests/test_demo1a_applicability_resolution.py`,
   `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`.

This SUMMARY is committed separately as `docs(22-07)`.

## RED evidence (override 26; measured against the pre-registration)

**Task 1.** Seventeen new items were run against the committed module at `e7009398ab`, before any
module edit, with `-k` over the six new test names.

`16 failed, 1 passed, 162 deselected in 12.13s` (`EXIT=1`)

The plan pre-registered `16 failed, 1 passed`, and the measurement matches. The one pass is the
`100755` admission control. The committed module's wrong outcomes, quoted in full in
`22-RED-OBSERVATIONS.md` § 22-07 Task 1:

- **WR-03, `list_value` and `mapping_value`** (the orchestrator's reproduction, and the pure walk):
  `TypeError: unhashable type: 'list'` and `TypeError: unhashable type: 'dict'`, raised at
  `if actual_state not in _KNOWN_CLASSIFICATION_STATES:`.
- **WR-03, five other malformed targets:** `integer_value`, `null_value`,
  `out_of_vocabulary_state`, `whole_target_a_list` and `whole_target_a_string` each returned
  `('TARGET_CLASSIFICATION_UNKNOWN', 'APPLICABILITY_UNRESOLVED', 1)` instead of raising.
- **WR-03, `non_string_key`:** returned `('RESOLVED_NOT_APPLICABLE', 'NOT_APPLICABLE', 1)`.
- **WR-03, depths 5000 and 100000:** `RecursionError: maximum recursion depth exceeded while
  decoding a JSON array from a unicode string`.
- **WR-04, `blob_object_missing`** (the orchestrator's reproduction): a raw
  `GitReadError: cat-file blob deadbeefdeadbeefdeadbeefdeadbeefdeadbeef failed`.
- **WR-04, `subtree_object_missing`:** returned
  `('EMS_SOURCE_REFUSED_AS_AUTHORITY', 'APPLICABILITY_UNRESOLVED', 0)`. That is the same record an
  absent path gets.
- **WR-05, `symlink_120000`** (the orchestrator's reproduction):
  `At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_SOURCE_REFUSED_AS_AUTHORITY'`.
- **WR-05, `gitlink_160000`:** a raw
  `GitReadError: cat-file blob c0ffee00c0ffee00c0ffee00c0ffee00c0ffee00 failed`.

**Task 2.** Twelve scratch-plugin runs against `9159fc6576`, one stub and one neutralise per leg.
Each run read `1 failed, 184 deselected` with its own `EXIT=1`. They are tabulated in
`22-RED-OBSERVATIONS.md` § 22-07 Task 2. Each stub failed on the neutralised half. Each
neutralisation failed on the real half.

## Verification (every summary line verbatim from the redirected runner output)

| Run | Summary line |
|-----|--------------|
| Task 1 verify: the applicability file, after the module change (predicted 179) | `179 passed in 133.19s (0:02:13)` |
| DEMO-0 regression (`tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`), after the Task 1 commit | `1133 passed in 1372.83s (0:22:52)` |
| Task 2 verify: the applicability file + `tests/test_demo1a_phase22_governance.py` (predicted 191) | `191 passed in 136.30s (0:02:16)` |
| Plan-end glob, `tests/test_demo1a_*.py`, 22 files (predicted at least 858) | `858 passed in 707.64s (0:11:47)` |
| Line-length gate, after each task | `1 failed, 7 passed` both times; `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py`, `left: []` (override 25's carried baseline) |

Both runs of the second automated verify, `sorted(_REGULAR_FILE_MODES)` and the rest, printed:

`(['100644', '100755'], True, False, True, False, ['cat-file', 'for-each-ref', 'merge-base', 'rev-parse'])`

followed by `EXIT=0`. `ALLOWED_GIT_VERBS` is still the four.

Other checks, all measured:

- **22-01 Task 1's `ast` literal check,** re-run verbatim: `[]`, `EXIT=0`.
- **Closed surfaces:** `git diff --quiet -- src/hayes_verify/demo1a_git_reader.py
  src/hayes_verify/demo0_source_classifier.py pyproject.toml schemas/` gave `EXIT=0`.
- **Ruff:** clean on both edited `.py` files.
- **RED file:** numstat `145	0`, so zero deleted lines. It holds sixteen `## 22-` sections, with
  `CR 0` by a raw-bytes count.
- **Planning files:** `git diff --quiet` over STATE, ROADMAP, REQUIREMENTS, 22-CONTEXT and
  22-REVIEW gave `EXIT=0`.
- **Porcelain:** 265 at start, after the Task 1 commit and after the Task 2 commit. The count of
  `??` paths stayed at 258.
- **`../ems`:** `git -C ../ems status --porcelain`, redirected, gave `EXIT=0` and a count of 116
  after each task.

The existing gates named in Task 1's acceptance criteria passed inside the 179 and 191 runs. They
cover real data (D22-07): the first control is unresolved, all eighty controls are unresolved, and
the sweep does one tree walk and one blob read. They cover D22-08: both
`test_a_synthetic_rule_reaches_*` tests, and
`test_the_phase_closes_with_both_resolving_branches_still_reachable`. They also cover
`test_the_module_reaches_git_only_through_the_four_verb_reader` and
`test_the_resolver_delegates_classification_rather_than_re_deriving_it`.

## The deliberate tightening of the target contract (design decision 1)

The docstring already defined `target_classification` as a mapping to one of the three states.
That is now enforced. Before this plan:

- the integer, `null` and out-of-vocabulary values failed closed as `TARGET_CLASSIFICATION_UNKNOWN`;
- a non-string key was ignored, and the control resolved;
- a whole target that was a list or a string was read as "nothing known";
- a list or mapping value raised a bare `TypeError` and aborted the sweep.

All eight shapes now raise `ApplicabilityPreconditionError`, and the message names the offending
key or value. `UNKNOWN` remains a well-formed value, and `None` still means nothing is known.
`resolve_control_applicability`'s "Raises" paragraph lists all four raise cases in order.
`resolve_every_control` says it raises exactly as the single entry point does.

## Why the refused record was not widened (design decision 4)

22-REVIEW.md's WR-04 fix offered two options:

- carry the classifier `reason` into the refused record; or
- raise on read failures.

This plan takes the second. After it, a read failure never reaches `_source_refused_record`, so
`EMS_SOURCE_REFUSED_AS_AUTHORITY` at this fixed, non-draft path has one meaning: no regular-file
blob at the path at the pin. The raise-versus-refuse distinction that WR-04 names is kept by the
exception, so the record shape consumers branch on is unchanged.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] The plan left no path for the tree-walk exception to reach the raise's `__cause__`**
- **Found during:** Task 1, section A.
- **Issue:** The `subtree_object_missing` reproduction asserts that
  `isinstance(excinfo.value.__cause__, reader.GitReadError)`. Design decision 4 raises on the
  classifier's `SOURCE_READ_FAILED`, which `classify_ems_source_at_pin` produces. But the adapter
  catches the `GitReadError` and returns only the classifier dict, so nothing could be chained.
- **Fix:** The adapter's body moved unchanged into a private
  `_classify_ems_source_with_failure(path, *, ems_commit, ems_repository_root) -> tuple[dict,
  Exception | None]`. `classify_ems_source_at_pin` returns that function's dict, so its
  documented contract and return shape are unchanged. `_read_admitted_authority` calls the private
  function and raises `from` the returned exception. The walk still runs once, so the T-22-31
  one-walk, one-read spy still passes. No test referenced the adapter directly, and
  `classify_source` is still called unmodified.
- **Files modified:** `src/hayes_verify/demo1a_applicability_resolution.py`
- **Commit:** `9159fc6576`

**2. [Rule 3 - Blocking] `_throwaway_repository_with_registry_entry` also takes `content`**
- **Found during:** Task 1, section B.
- **Issue:** The helper is specified by mode, object type and object id. But the symlink and
  `100755` cases need a real blob written into the same throwaway repository, and that
  repository does not exist until the helper creates it.
- **Fix:** The helper takes keyword-only `object_id` or `content`, with exactly one supplied.
  `content` is hashed with `hash-object -w` through `_throwaway_git`. The missing-subtree helper
  takes the synthetic `tree_id`. Neither existing helper's signature changed.
- **Commit:** `9159fc6576`

**3. Test-local helpers beyond the plan's artifact table.** These were added to keep the items
readable, and each is used:

- `_outcome_summary`, `_precondition_error_from`, `_both_entry_points`,
  `_read_failure_repository`, `_non_regular_entry_repository` and `_counting_blob_reads` in
  Task 1;
- `_single_code` in Task 2;
- the constants `_SYNTHETIC_MISSING_BLOB`, `_SYNTHETIC_MISSING_TREE`,
  `_SYNTHETIC_GITLINK_COMMIT` and `_MALFORMED_TARGETS`.

`_precondition_error_from` fails with the returned record's code in the message, so the RED quote
shows the committed module's wrong *answer*, as override 26 asks.

**4. Ordering of Task 1's DEMO-0 regression.** Section C lists the DEMO-0 regression before the
commit. Following the dispatch's hard rule 3, Task 1 was committed first, at `9159fc6576`, and
then the regression ran in the background. It read `1133 passed`. While it ran, Task 2's legs
were written into the test file only. No `src/` or `tests/test_demo0_*` file was touched, and no
second test process ran.

**5. Stub plugin for the blob-wrap leg.** It raises `ApplicabilityPreconditionError` chained
`from` a `GitReadError`, which is what the real module raises for that input. The plan's "returns,
or raises, exactly what the real module does" allows this, and it is recorded here because it is
the one stub that chains.

No green test turned red, and no existing helper's signature changed. The plan expected no
deliberate changes to previously green tests, and there were none.

## Not closed by this plan (stated so nobody reads it as closed)

- **IN-02** (duplicate JSON keys, `NaN`) is adjacent to the parse change and was deliberately not
  taken. Its fix, an `object_pairs_hook` and a `parse_constant`, is a separate change with its own
  RED.
- **IN-02, IN-03, IN-04, IN-05 and IN-06** stay open as information.
- **WR-02 and WR-06** belong to 22-08. **IN-01** belongs to 22-09.
- **CR-01..CR-05, WR-01 and WR-07** were 22-05's and 22-06's.

## Threat model coverage

T-22-68 through T-22-75 each name a test or command that this plan created or re-ran, and each one
ran green here. T-22-68 is covered by the malformed-target and pure-walk items and their two legs.
T-22-69 is covered by the nesting items and the parse-catch leg. T-22-70 is covered by the
read-failure items, the read-failure leg and the blob-wrap leg. T-22-71 is covered by the
non-regular-entry items, the `100755` control and the mode leg. T-22-72 is covered by the
`ALLOWED_GIT_VERBS` print and the closed-surface `git diff --quiet`. T-22-73 is covered by the
`ast` literal check. T-22-74 is covered by the D22-07 and D22-08 gates. T-22-75 is covered by
`_throwaway_git`, porcelain 265, `../ems` 116, and the RED file's zero deleted lines. There is no
new threat surface: no endpoint, no write, no new git verb and no schema.

## Known Stubs

None.

## Next Phase Readiness

22-08 (WR-02, WR-06) and 22-09 (IN-01) remain. `RESOLUTION_CODES` is still sixteen, and the record
shape is unchanged. The four raise cases are now documented on both entry points, which Phase 23's
consumer branches on.

## Self-Check: PASSED

- The files exist: `src/hayes_verify/demo1a_applicability_resolution.py`,
  `tests/test_demo1a_applicability_resolution.py`, `22-RED-OBSERVATIONS.md` and this SUMMARY.
- The commits exist in `git log`: `9159fc6576` and `457a7c322a`.
- Commits measured from the ledger: `git rev-list --count e7009398ab..HEAD` gave `2` before this
  SUMMARY's own commit.
