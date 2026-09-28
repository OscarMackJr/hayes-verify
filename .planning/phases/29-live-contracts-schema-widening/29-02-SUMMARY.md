---
phase: 29-live-contracts-schema-widening
plan: 02
subsystem: contracts
tags: [jsonschema, draft-2020-12, referencing, pytest, schema-widening, live-contracts]

requires:
  - phase: 29-live-contracts-schema-widening
    provides: "29-01's demo1b_contracts.py loader/validator module,
      schemas/demo1b_live_target_contract.schema.json (LCONTRACT-02) and
      tests/fixtures/demo1b/contracts/live_target_contract.valid.json, which this plan's live
      package schema and fixture embed"
provides:
  - "schemas/demo1b_live_assessment_package.schema.json (LCONTRACT-01): a field-for-field mirror
    of schemas/demo1a_assessment_package.schema.json, differing only at the seven D29-02 declared
    pointers"
  - "tests/fixtures/demo1b/contracts/live_assessment_package.valid.json, the one valid live
    package fixture every negative control mutates"
  - "tests/test_demo1b_live_assessment_package_schema.py (20 test functions, 33 collected, 100
    passed together with 29-01's two demo1b files)"
  - "src/hayes_verify/demo1b_contracts.py's live_assessment_package_errors, additive"
affects: [29-03, 29-04]

tech-stack:
  added: []
  patterns:
    - "A type-tagged RFC 6901 leaf-pointer walk (_leaf_pointers) plus a declared-pointer-set diff
      (_declared_diff_problems), asserting a symmetric difference equals exactly a literal,
      hand-declared tuple -- the same 'hand-declared literal, independently re-derived, asserted
      equal' discipline test_demo1a_certification.py's EXPECTED_GROUP_PATHS already uses,
      applied here to a schema-vs-schema structural diff instead of a file-list diff"
    - "Bidirectional cross-marker refusal proven by running the OTHER side's own unmodified
      validator against a document carrying its counterpart's marker (D29-06): no code gate is
      added anywhere -- both fixture: and live_github_api: are refused by pattern alone, each in
      the schema that does not admit it"
    - "CONTRACT_SCHEMA_NAMES' new member is inserted before, not after, an existing member when
      the module's own sorted-on-disk-name equality test requires that ordering -- see Deviations"

key-files:
  created:
    - schemas/demo1b_live_assessment_package.schema.json
    - tests/fixtures/demo1b/contracts/live_assessment_package.valid.json
    - tests/test_demo1b_live_assessment_package_schema.py
  modified:
    - src/hayes_verify/demo1b_contracts.py
    - .planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md

key-decisions:
  - "CONTRACT_SCHEMA_NAMES' new member (LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME) was inserted before
    LIVE_TARGET_CONTRACT_SCHEMA_NAME, not after as the plan's own action text literally said --
    the 'after' ordering fails 29-01's own
    test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk (exact-order equality
    against the sorted on-disk file list), and inserting before instead of after achieves both
    the correct sorted order and the plan's own '0 deleted lines' acceptance criterion, since the
    pre-existing line's text is left untouched either way"
  - "The demo1b package schema's own /description text does not literally quote a 'live kind is
    a contract change for a later phase's own review' sentence from
    schemas/demo1a_assessment_package.schema.json, because that sentence does not appear in that
    file (only in schemas/demo1a_target_contract.schema.json's own description, quoted verbatim
    in schemas/demo1b_live_target_contract.schema.json by 29-01). The written description instead
    states the field-for-field mirror relationship (D29-02), names Phase 29 as the later review
    for this package schema too (D29-03), and names all seven declared pointers -- satisfying
    both the interfaces' own pointer-table row text and test 5's literal assertions (the demo1a
    file name and 'Phase 29' both present)"

requirements-completed: [LCONTRACT-01]

duration: ~1h (dominated by Task 2's tests/test_demo0_*.py set, 2835.53s / 47m15s)
completed: 2026-09-28
---

# Phase 29 Plan 02: Live Assessment Package (LCONTRACT-01) Summary

**The live assessment-package schema -- a field-for-field mirror of the demo1a package schema
differing at exactly the seven D29-02 pointers, admitting only the `live_github_api:` marker
under `fixture:`'s own length/whitespace/control-character rules, embedding only 29-01's live
target contract, and refusing a cross-marked record in both directions by schema alone (D29-06,
no code gate) -- 20 test functions, 33 collected, 100 passed together with 29-01's two demo1b
files, plus a full wave-2 DEMO-1A/DEMO-0 regression sweep (1119 passed) confirming nothing in the
demo1a namespace moved beyond the already-disclosed DI-29-01-01 exception.**

## Performance

- **Duration:** ~1h; dominated by Task 2's `tests/test_demo0_*.py` set (`1119 passed in
  2835.53s`, 0:47:15)
- **Tasks:** 2 of 2 complete
- **Files modified:** 3 created (Task 1), 2 modified (`src/hayes_verify/demo1b_contracts.py`
  additively in Task 1, `.planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md`
  in both tasks)

## Accomplishments

- `schemas/demo1b_live_assessment_package.schema.json` (LCONTRACT-01): differs from
  `schemas/demo1a_assessment_package.schema.json` at exactly the seven D29-02 pointers (`$id`,
  `title`, `description`, `package_kind`'s `const`, the embedded target contract's `$ref`, and
  the evidence-source `pattern`/`description` pair), proven by a type-tagged RFC 6901 leaf-pointer
  diff with its own positive control (a 7-case undeclared-change/reverted-change/non-object
  sweep)
- `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json`: sha256
  `3c8e99a0cd1b73bba8e62b5b1e3256bd686e85daf2c19e1c61ba4ce15ce90d6d`, git blob
  `03ede87b3651973fc520f3a4ba6bb4522b8389e9`, 10352 bytes, 298 lines -- all four figures matched
  the plan's own pre-registration exactly, measured independently in this session; `bytes` and
  `target_contract_sha256` (`5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2`)
  also matched
- `tests/test_demo1b_live_assessment_package_schema.py`: 20 test functions, 33 collected, 100
  passed together with 29-01's `tests/test_demo1b_live_target_contract_schema.py` (59) and
  `tests/test_demo1b_contracts.py` (8+2=... see below); `-k cross_marker` selects 6,
  `-k cross_marker_against_demo1a` selects 2, `-k declared_paths` selects 2 -- all three match
  the plan's pre-registration
- `src/hayes_verify/demo1b_contracts.py`: `live_assessment_package_errors` appended, purely
  additive (`git show --numstat` on the Task 1 commit reads `14	0`)
- Wave 2 regression sampling (Task 2): DEMO-1A certification (17 passed), phase governance (8
  passed), profile boundaries (23 passed, post-DI-29-01-01), the demo1a package-schema file (67
  passed), and the full 31-file `tests/test_demo0_*.py` set (1119 passed) are all green; both H9
  byte-identity commands read exactly the pre-existing, already-disclosed DI-29-01-01 exception
  and nothing else; `schemas/*.schema.json` now totals 31, `schemas/demo1a_*.schema.json` stays 6

## Task Commits

1. **Task 1: The live package schema, its fixture and its negative controls** - `ac49e56f15`
   (feat)
2. **Task 2: Wave 2 regression sampling** - `e4712debfc` (docs)

**Plan metadata:** this commit (docs: create 29-02-SUMMARY.md)

## Files Created/Modified

- `schemas/demo1b_live_assessment_package.schema.json` - LCONTRACT-01, the live assessment
  package schema
- `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json` - the one valid live
  package document every negative control mutates
- `tests/test_demo1b_live_assessment_package_schema.py` - 20 test functions, 33 collected
- `src/hayes_verify/demo1b_contracts.py` - additive: `LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME`,
  `live_assessment_package_errors`, `CONTRACT_SCHEMA_NAMES`'s new member
- `.planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md` - Task 1's RED
  (weakened schema, `15 failed, 18 passed`) and GREEN (`100 passed`) evidence, plus Task 2's wave
  2 regression sampling section

## Decisions Made

See `key-decisions` in the frontmatter: the `CONTRACT_SCHEMA_NAMES` insertion-order fix, and the
package schema's `/description` text (which does not literally quote a sentence that does not
exist in its demo1a counterpart, instead stating the same relationship in its own words while
still satisfying every test assertion).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `CONTRACT_SCHEMA_NAMES`'s new member inserted before, not after, the existing
member**
- **Found during:** Task 1, first GREEN attempt
- **Issue:** The plan's own action text said "add one line `LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME,`
  inside `CONTRACT_SCHEMA_NAMES` after the target member." Doing so literally produced
  `1 failed, 99 passed`: 29-01's own
  `tests/test_demo1b_contracts.py::test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`
  asserts `c.CONTRACT_SCHEMA_NAMES == tuple(sorted(path.name for path in
  c.SCHEMA_DIR.glob("demo1b_*.schema.json")))` -- exact tuple-order equality against the
  alphabetically sorted on-disk file list, not just set equality. Alphabetically,
  `demo1b_live_assessment_package...` sorts before `demo1b_live_target_contract...`, so appending
  after produces the wrong order.
- **Fix:** Inserted the new line before the existing `LIVE_TARGET_CONTRACT_SCHEMA_NAME,` line
  instead. Because the pre-existing line's own text is left completely untouched (only its
  position shifts down by one line, which a line-based diff does not count as a change), this
  also keeps the diff purely additive: `git show --numstat --format= HEAD --
  src/hayes_verify/demo1b_contracts.py` reads `14	0` (14 insertions, 0 deletions), satisfying the
  plan's own "0 deleted lines" acceptance criterion that the literal "after" wording would have
  violated regardless (a straight append-after with no reordering would have kept 0 deletions but
  failed the sorted-order test; a naive reorder that edited the existing line in place would have
  passed the sorted-order test but shown a deletion).
- **Files modified:** `src/hayes_verify/demo1b_contracts.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py
  tests/test_demo1b_contracts.py` reads `100 passed`; `git show --numstat --format= HEAD --
  src/hayes_verify/demo1b_contracts.py` reads `14	0`
- **Committed in:** `ac49e56f15` (Task 1 commit)

**2. [Rule 3 - Blocking] A detached background pytest process recovered instead of restarted**
- **Found during:** Task 2, the `tests/test_demo0_*.py` regression run
- **Issue:** The first attempt to background the DEMO-0 set combined `run_in_background: true`
  with a trailing shell `&` inside the same command -- exactly the mistake this plan's own
  project hazards warn 29-01's executor already made ("Never detach with `nohup`/`&`"). This
  detached the actual pytest process from the harness's own tracking (it reparented to PID 1),
  and it was invisible to the mandated `ps -W | grep -ic "py[t]est"` check because a
  `python -m pytest` process's own name in this environment's process table is `python`, not
  `pytest` -- so the standing check silently reported `0` while a real pytest run was in
  progress.
- **Fix:** The process itself was not lost: its own stdout/stderr redirection to the designated
  scratchpad log file was still in effect. Rather than starting a second, concurrent pytest
  process (forbidden by H5's "one pytest process at a time"), the existing process was located
  via `ps -W | grep -i "\.venv"` (matching the venv interpreter path instead of the process name)
  and its log file was polled via a small background wait loop until the process exited.
- **Files modified:** none (recovery only; the eventual regression result,
  `1119 passed in 2835.53s`, is the same class of result 29-01 measured for the same file set)
- **Verification:** `ps -W | grep -i "\.venv"` after completion returned no match (exit 1);
  the log file's own final line read `1119 passed in 2835.53s (0:47:15)`
- **Committed in:** `e4712debfc` (Task 2 commit; the recovery itself produced no code change, only
  the disclosed ledger entry)

---

**Total deviations:** 2 auto-fixed (1 Rule-1 bug fix, 1 Rule-3 blocking-issue recovery)
**Impact on plan:** Both were necessary for correctness (a genuinely passing test suite) and for
staying inside H5's one-process-at-a-time discipline. No scope creep; no file outside the plan's
own declared `files_modified` list was touched.

## Issues Encountered

Both issues above are also documented under Deviations since each required an auto-fix rather
than merely being observed. No unresolved issues remain. No checkpoint or human-action gate was
reached in this plan (both tasks are `type="auto"`).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `schemas/demo1b_live_assessment_package.schema.json`,
  `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json` and
  `src/hayes_verify/demo1b_contracts.py::live_assessment_package_errors` are ready for 29-03/29-04
  (the review packet and the blocking contract-review gate, D29-11) to reference by name.
- DEMO-1A stays certified untouched beyond the one already-disclosed, developer-ruled
  DI-29-01-01 exception (unaffected by this plan's own two commits); DEMO-0 discovery is
  unchanged; `schemas/*.schema.json` now totals 31, `schemas/demo1a_*.schema.json` stays 6.
- **Carried forward from 29-01, unaffected by this plan:** every further non-`demo1a_`-prefixed
  module added under `src/hayes_verify` will trip
  `test_the_module_scope_figures_are_the_measured_set`'s outside-glob count again -- this plan
  added no new `src/hayes_verify` module (only functions inside the existing
  `demo1b_contracts.py`), so the pin (36) is untouched here.
- No blocking checkpoint was reached in this plan; D29-11's own contract-review gate is a later
  plan's own task.

## Self-Check: PASSED

- FOUND: schemas/demo1b_live_assessment_package.schema.json
- FOUND: tests/fixtures/demo1b/contracts/live_assessment_package.valid.json
- FOUND: tests/test_demo1b_live_assessment_package_schema.py
- FOUND: src/hayes_verify/demo1b_contracts.py (live_assessment_package_errors present)
- FOUND: .planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md (both
  29-02 Task 1 and Task 2 sections present)
- FOUND: commit ac49e56f15
- FOUND: commit e4712debfc

## Threat Flags

None -- every new surface (the live package schema, its fixture, its errors function, and the
module's `CONTRACT_SCHEMA_NAMES` ordering) is already named in this plan's own `<threat_model>`
(T-29-14 through T-29-25) and mitigated by the named tests created in Task 1.

---
*Phase: 29-live-contracts-schema-widening*
*Completed: 2026-09-28*
