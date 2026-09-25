---
phase: 27-certification-the-closing-review-gate
plan: 05
subsystem: governance

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-01/02/03/04)
    provides: DI-25-01/02/03a/26-04 gap closures, the widened 34-member declared-paths set that
      already names this plan's three new files, and the replay driver
      (`CERTIFICATION_REPLAY_SCENARIOS`, `run_certification_replay`) this plan's replay proof cites
provides:
  - "docs/demo1a/DEMO_1A_CERTIFICATION.json: the test-pinned DEMO-1A build record (D27-14) --
    25 digested paths across six groups, all eight Phase 26 close-run dispositions transcribed
    from the ledger, a 15-entry debt register, the v3.0 D2 residual pair, 15 cited known
    limitations (D27-16), and the replay proof's command/scenarios/measurement-record pointer"
  - "docs/demo1a/DEMO_1A_CERTIFICATION.md: the Markdown view, generated from the JSON by one
    renderer (`render_certification_markdown`)"
  - "tests/test_demo1a_certification.py: twelve tests plus four named pure helpers
    (render_certification_markdown, _digest_problems, _ledger_dispositions, _git_blob) pinning
    the record's shape, digests, dispositions and citations"
affects: [27-06, 27-07, 27-09]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A certification record's digest entries carry the committed git blob id plus a
      canonical-JSON sha256 (demo1a_contracts.document_sha256) for every .json entry whose blob
      parses to an object -- never a working-tree byte read, so the check is immune to local
      core.autocrlf drift"
    - "Four of six digest groups are independently re-derivable from a single git ls-files
      pattern at test time; the other two (replay_proof, debt_register_sources) are curated,
      cross-directory literal lists a directory glob cannot reproduce"
    - "A closed six-token disposition vocabulary, applied by rule (all-failures-fixed -> FIXED,
      any-unfixed -> UNFIXED, two DIs hard-pinned to the v3.0 accepted-residual token) rather than
      accepted as whatever the record happens to say"
    - "A scratch build script imports the test module's own pure helpers (sys.path insertion)
      rather than reimplementing digest/parsing logic a second time"

key-files:
  created:
    - tests/test_demo1a_certification.py
    - docs/demo1a/DEMO_1A_CERTIFICATION.json
    - docs/demo1a/DEMO_1A_CERTIFICATION.md
  modified:
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "Every known-limitation citation was verified against its cited test (ast-parsed function
    name) or section (substring occurrence) before being written into the build script's literal
    list -- no claim was written without a resolving citation checked first."
  - "`measured_at_commit` in the record is the certifying commit's own parent (Task 1's commit,
    HEAD at build time), never the certifying commit's own SHA -- the same reason the ledger's
    `CERTIFYING COMMIT` line needed a follow-up commit: a commit cannot contain its own SHA. None
    of the 25 digested paths is touched by the certifying commit itself (only the two new output
    files are added), so `HEAD:<path>` still equals `measured_at_commit:<path>` for every entry
    after the commit lands."
  - "DI-25-05's disposition is pinned to CARRIED_OPEN_DISCLOSED, never CARRIED_OPEN_BY_RULING,
    per design decision 3 -- its deferral was an orchestrator decision under the developer's
    standing 2026-09-17 ruling, not a developer ruling on that specific item."
  - "DI-26-01/DI-26-02 are hard-pinned to V3_0_ACCEPTED_RESIDUAL rather than derived by the
    all-fixed/any-unfixed rule other close-run-failure-bearing DIs use, matching design decision
    3's explicit carve-out."

requirements-completed: [CERTIFY-01]

# Metrics
duration: ~55min
completed: 2026-09-25
---

# Phase 27 Plan 05: DEMO-1A Certification Summary

**A test-pinned JSON build record (`DEMO_1A_CERTIFICATION.json`) and its generated Markdown view,
digesting 25 committed paths across six groups, transcribing all eight Phase 26 close-run
dispositions and a 15-entry debt register, citing 15 known limitations, and carrying no aggregate
score -- committed as the certifying commit, with a pre-measurement confirmation proving nothing
digested has drifted since.**

## Performance

- **Duration:** ~55 min
- **Started:** 2026-09-25 (session start, baseline HEAD `067d866e9a`)
- **Completed:** 2026-09-25
- **Tasks:** 3 (Task 1: certification checks RED; Task 2: certification record GREEN, the
  certifying commit; Task 3: pre-measurement confirmation)
- **Files modified:** 4 (1 test file created, 2 record files created, 1 ledger appended across
  all three tasks plus one ledger-only follow-up commit)

## Accomplishments

- `tests/test_demo1a_certification.py` (12 tests, all passing): every digest group carries
  exactly its declared paths (four of six independently re-derived via `git ls-files`); every
  digest matches the committed blob at `measured_at_commit`; every one of the eight Phase 26
  close-run failures carries exactly one disposition, checked against the ledger's own
  `DISPOSITION` lines; every deferred item in both `deferred-items.md` files appears once in the
  debt register, with a disposition this module derives by rule; the v3.0 D2 residual is exactly
  the pair `19-CLOSE-MEASUREMENTS.md` names; every known-limitation citation resolves (a tracked
  path, an `ast`-found test function, or an occurring section string); no aggregate score/grade/
  rating/percent appears anywhere; and the Markdown view is generated from the JSON by one
  renderer, never hand-edited.
- `docs/demo1a/DEMO_1A_CERTIFICATION.json`: 25 digested paths (7 contracts, 1 approved profile, 6
  fixture scenarios, 4 golden packages, 3 replay-proof files, 4 debt-register sources), 8
  close-run failures (5 `FIXED_IN_PHASE_27`, 1 `UNFIXED_WITHIN_RULES` -- DI-25-03b -- and 2
  `V3_0_ACCEPTED_RESIDUAL`), 15 debt-register entries, 15 cited known limitations, and the replay
  proof pointer (command, the three golden scenario paths, and the `DEMO_1A_CERTIFYING_
  MEASUREMENT.json` name 27-06 will write).
- `docs/demo1a/DEMO_1A_CERTIFICATION.md`: generated in full from the JSON by
  `render_certification_markdown`; byte-identical to a fresh re-render, per
  `test_the_markdown_view_is_generated_from_the_record`.
- The certifying commit (`f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`) carries exactly the JSON, the
  Markdown and the ledger's Task 2 section. A follow-up ledger-only commit
  (`942f8a569a1f53e23fe4c1472e1912ced67e3f4b`) records that commit's own SHA, since a commit
  cannot contain its own SHA.
- Task 3's pre-measurement confirmation ran the plan's named 12-file targeted set: `1 failed, 367
  passed in 612.58s`, the single failure being exactly the disclosed DI-25-03b node id. A digested-
  path diff against the certifying commit (`git diff --quiet <CERTIFYING COMMIT> HEAD -- <25
  paths>`) printed `EXIT=0`: nothing digested has drifted.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED - the certification's twelve checks** - `5690959d8e` (test)
2. **Task 2: GREEN - the certification record and its view (the certifying commit)** -
   `f8d913d32d` (feat)
2a. **Task 2 follow-up: record the certifying commit's own SHA in the ledger** - `942f8a569a`
   (docs)
3. **Task 3: pre-measurement confirmation** - `256fc7f63b` (docs)

**SUMMARY commit:** committed separately, with an explicit path (this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and any `gsd-sdk`/`gsd-tools` state/roadmap/
requirements/phase helper call -- tracking is written by hand by the orchestrator).

## Files Created/Modified

- `tests/test_demo1a_certification.py` - twelve tests, four named pure helpers, module constants
  (`EXPECTED_GROUP_PATHS`, `DISPOSITIONS`, `PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS`,
  `REQUIRED_LIMITATION_IDS`, `CERTIFYING_REPLAY_COMMAND`)
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` - the DEMO-1A certification record
- `docs/demo1a/DEMO_1A_CERTIFICATION.md` - the generated Markdown view
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - four
  appended sections (Task 1 RED, Task 2 GREEN, the `CERTIFYING COMMIT` follow-up, Task 3
  pre-measurement confirmation), each with baselines, verbatim runner summary lines, and
  disclosures

## Decisions Made

- No new developer ruling was needed or sought. This plan implements planner design decisions 1-5
  from `27-05-PLAN.md` itself (blob-not-working-bytes digests, the group/path declarations, the
  closed disposition vocabulary, the fifteen cited known limitations, and what this record cannot
  hold -- the certifying run and fresh replay, both deferred to 27-06), all already authorized by
  D27-14, D27-16, D27-10 and D27-04.
- The eight close-run failures' dispositions and the fifteen debt-register dispositions are both
  transcribed and rule-derived from the ledger's own `DISPOSITION` lines and the two
  `deferred-items.md` files -- never hand-typed into the JSON independently of what those sources
  say (see key-decisions above).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - blocking] Eight `ISC004`/`E501` ruff findings in Task 1's new test file**
- **Found during:** Task 1
- **Issue:** The plan's own H5 hazard requires ruff-clean test code. A first draft of
  `PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS` used unparenthesised implicit string concatenation
  inside a tuple literal (eight `ISC004` findings), and six lines exceeded 100 columns.
- **Fix:** Wrapped each of the eight node-id strings in its own parentheses; reflowed the six
  over-length lines (a regex definition, an opening-statement dict value, two `next(...)`
  generator expressions, and two docstring lines).
- **Files modified:** `tests/test_demo1a_certification.py`
- **Commit:** `5690959d8e` (folded into Task 1's own commit, before any test run)

**2. [Rule 3 - blocking] A Git-Bash process-spawn crash aborted Task 3's first background-run
attempt before pytest started**
- **Found during:** Task 3
- **Issue:** The first launch of Task 3's 12-file targeted run produced only `bash: *** fatal
  error - add_item (...) failed, errno 1` and exited 5 -- a Bash-tool-level crash this session had
  already hit intermittently on unrelated single-line commands earlier in the plan. The scratch
  log file was never created, confirming no pytest process ever started; `ps -W` confirmed no
  `.venv` process was left running, so nothing needed to be killed or discarded.
- **Fix:** Re-ran the identical command a second time (confirmed starting normally via an
  immediate `ps -W` reading of `1`); it ran to completion with the expected result.
- **Files modified:** none (procedural only; no code or already-committed ledger section changed)
- **Commit:** N/A (no file change; documented in Task 3's own ledger section)

### Deferred / Carried Forward

- DI-25-03b (`.claude/hooks/guard.py`/`sweep.py` outside the line-length gate's `scripts/`
  surface) remains `UNFIXED_WITHIN_RULES`, unchanged from 27-02's own disposition; it is the
  certification's sole `UNFIXED_WITHIN_RULES` entry and the source of `KL-UNFIXED-DI-25-03b`, per
  D27-10's own instruction that this be derived, never hard-coded.

## Known Stubs

None. The certification record's replay-proof block correctly points at
`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, a file 27-06 -- not this plan -- writes; this
is a forward pointer named by design decision 5, not a stub.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern or schema
change at a trust boundary -- it only reads already-tracked files (via read-only `git` subprocess
calls) and writes two new documentation artifacts under `docs/demo1a/`, both already covered by
the plan's own `<threat_model>` (T-27-28 through T-27-35, all `mitigate`, each naming the specific
test that enforces it -- `tests/test_demo1a_certification.py`'s twelve tests, all green).

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification.py`
- FOUND: `docs/demo1a/DEMO_1A_CERTIFICATION.json`
- FOUND: `docs/demo1a/DEMO_1A_CERTIFICATION.md`
- FOUND commit `5690959d8e` (Task 1, RED)
- FOUND commit `f8d913d32d` (Task 2, GREEN, the certifying commit)
- FOUND commit `942f8a569a` (Task 2 follow-up, `CERTIFYING COMMIT` line)
- FOUND commit `256fc7f63b` (Task 3, pre-measurement confirmation)
