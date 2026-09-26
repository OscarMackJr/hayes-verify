---
phase: 27-certification-the-closing-review-gate
plan: 14
subsystem: governance
tags: [certification, re-certification, supersession, di-25-03b, r27-01, demo1a]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate (27-01..27-13)
    provides: the original certification (27-05), the gate-record measurement checks (27-10, 27-11),
      the fixed replay driver (27-12), and the view/register/ledger/DEMO-0 checks (27-13) this plan
      re-certifies over
provides:
  - "docs/demo1a/DEMO_1A_CERTIFICATION.json rewritten in place: measured_at_commit advances to
    d82dc71cb8 (Task 1's RED commit); every group digest rebuilt by derivation, exactly one moved
    (the fixed replay driver); a new `supersedes` block naming the superseded package at f8d913d32d
    by record; DI-25-03b's close-run-failure entry gains a `resolution` block naming the developer's
    resolution outside every Phase 27 file set, beside its unchanged UNFIXED_WITHIN_RULES
    disposition; KL-UNFIXED-DI-25-03b extended with the same facts and a new citation"
  - "docs/demo1a/DEMO_1A_CERTIFICATION.md regenerated from the rewritten record by the same
    renderer, now rendering two new sections (Supersedes; Resolutions recorded outside Phase 27)"
  - "tests/test_demo1a_certification.py: SUPERSEDED_CERTIFYING_COMMIT/BLOB,
    SUPERSEDED_MEASUREMENT_COMMIT/BLOB, GATE_RULING_COMMIT, DEVELOPER_RESOLVED_FAILURE_IDS,
    DEVELOPER_RESOLUTION_COMMITS, and two new tests pinning the supersession and the resolution"
  - "tests/test_demo1a_certification_gate_record.py: _gate_projection_problems and three new tests
    pinning that the gate-time item set, every UNFIXED question, and each resolution's citation of
    the developer's own ruled text all stay unchanged since the ruling commit"
affects: [27-15, 27-16, 27-17]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Re-certification in place, superseding by record: the new certification names the
      superseded package's certifying commit, record blob, measurement commit and blob, plus the
      CERT ruling and the reason ruling, and explicitly does not assert the CERT acceptance
      extends to it -- a separate question left for a later checkpoint"
    - "A developer's out-of-band resolution recorded beside an unchanged disposition: DI-25-03b
      stays UNFIXED_WITHIN_RULES exactly as the ledger's single DISPOSITION line records it; a new
      `resolution` key documents that the developer fixed it outside every Phase 27 file set,
      citing the developer's own ruled text rather than asserting anything new"
    - "A gate-projection design check (_gate_projection_problems), not a defect fix: proves the
      item set and every UNFIXED question the developer ruled from are unchanged by the
      re-certification, so the already-ruled gate record needs no edit and is not re-opened"
    - "A build-time safety assertion inside the scratch build script itself: before writing, the
      script diffs the old and new records and stops on any difference outside the allowed set
      (measured_at_commit, a moved group digest, supersedes, the one resolution key, the one
      known-limitation entry) -- R27-01's 'no relaxation' enforced mechanically, not by review alone"

key-files:
  created: []
  modified:
    - tests/test_demo1a_certification.py
    - tests/test_demo1a_certification_gate_record.py
    - docs/demo1a/DEMO_1A_CERTIFICATION.json
    - docs/demo1a/DEMO_1A_CERTIFICATION.md
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "The plan's own proposed test name
    `test_every_resolution_sits_on_an_unfixed_failure_and_names_developer_commits_outside_every_
    phase_27_file_set` does not fit under a 100-column `def` line (123 columns) and is not in the
    pinned D12-20 irreducible-signature exemption list in `tests/test_lint_line_length_regression.py`
    (a file this plan may not touch). Shortened to
    `test_every_resolution_names_developer_commits_outside_the_phase_27_file_set`, preserving every
    assertion and the docstring unchanged. No `must_haves` artifact check pins the literal name
    (only `_gate_projection_problems` is pinned by name); this is a disclosed naming deviation, not
    a behavioural one."
  - "The 'Phase 27 file set' union (design decision 3) is computed across all seventeen 27-NN-PLAN.md
    files (27-01..27-17), not only 27-01..27-09: the developer's three resolution commits' five
    touched paths (.claude/hooks/guard.py, .claude/hooks/sweep.py, scripts/claude_hooks/guard.py,
    scripts/claude_hooks/sweep.py, scripts/preflight.ps1) were confirmed absent from that wider
    union, a strictly stronger check than the plan's own 17-path measurement for 27-01..27-09 alone."
  - "The re-certifying commit's parent (Task 1's RED commit, d82dc71cb8) is measured_at_commit, the
    same convention 27-05 used and for the same reason: a commit cannot contain its own SHA, so the
    RE-CERTIFYING COMMIT line is recorded in a ledger-only follow-up commit after it."

requirements-completed: [CERTIFY-01]

# Metrics
duration: ~75min
completed: 2026-09-26
---

# Phase 27 Plan 14: DEMO-1A Re-certification Summary

**Re-certified `docs/demo1a/DEMO_1A_CERTIFICATION.json` in place at commit `11fbac04aa`: it now
digests the fixed replay driver, supersedes the package accepted at `f8d913d32d` by record without
borrowing that acceptance, and records DI-25-03b's developer resolution beside its unchanged
UNFIXED_WITHIN_RULES disposition -- with the developer's already-ruled gate record left byte-for-byte
untouched.**

## Performance

- **Duration:** ~75 min
- **Started:** 2026-09-26 (session start, baseline HEAD `7fab6e3cae`)
- **Completed:** 2026-09-26
- **Tasks:** 3 (Task 1: RED the supersession/resolution pins; Task 2: GREEN, the re-certifying
  commit; Task 3: pre-measurement confirmation)
- **Files modified:** 4 source/test files across the plan, plus the ledger

## Accomplishments

- `tests/test_demo1a_certification.py` gained two new tests
  (`test_the_certification_supersedes_the_accepted_package_by_record`,
  `test_every_resolution_names_developer_commits_outside_the_phase_27_file_set`), six new module
  constants, three new pure helpers (`_git_rev_list`, `_commit_touched_paths`,
  `_phase_twenty_seven_file_set`), and two new renderer sections gated on key presence.
- `tests/test_demo1a_certification_gate_record.py` gained `_gate_projection_problems` and three new
  tests proving the gate-time item set, every UNFIXED question, and each resolution's citation of
  the developer's own ruled text all survive the re-certification unchanged.
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` was rewritten in place by a scratch build script
  (`p2714_build.py`, written with the Write tool, run outside the repository's own test surface):
  `measured_at_commit` advanced to `d82dc71cb8` (Task 1's own RED commit); every group digest was
  rebuilt by derivation; exactly one digest moved
  (`tests/test_demo1a_certification_replay.py`, `80cf1d1a9eac...` -> `4f88a9c416a2...`, matching the
  orchestrator's pre-registration byte for byte); a `supersedes` block was added naming
  `f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc` as the superseded certifying commit, its record blob
  `c04c2bee21e...`, its measurement commit `92176e20b25...` and blob `6fdc060bf556...`, the CERT
  ruling at `e92a5c7ad6...`, and R27-01 as the reason -- without asserting the CERT acceptance
  extends to the new record; DI-25-03b's close-run-failure entry gained a `resolution` block naming
  the developer as `resolved_by`, `within_phase_27_rules: false`, the three commits
  `8e99dd42f6`/`95e2d99b2f`/`074858bff6`, and a `ruling` pointer into the gate record's own
  `UNFIXED-DI-25-03b` ruled text; `KL-UNFIXED-DI-25-03b` was extended with the same facts and one new
  citation. Before writing, the build script asserted that no other field of the committed record
  had moved, and found none.
- `docs/demo1a/DEMO_1A_CERTIFICATION.md` was regenerated from the rewritten record by the same
  `render_certification_markdown`, now rendering the two new sections.
- The re-certifying commit is `11fbac04aa88ff26ef69806fbf4600dddcc2a601`.
- Post-GREEN: certification file `17 passed`; gate-record file `1 failed, 45 passed` -- the one
  failure is the pre-registered G5 window
  (`test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification`, R27-03 (1)'s
  admitted window, closed by 27-16); governance file `0 failed`.
- Task 3's pre-measurement confirmation (the plan's own 13-file targeted set) read `1 failed, 428
  passed in 663.15s`, the one failure being exactly that same pre-registered window test and no
  other. The digested-path diff against the re-certifying commit, over all 25 of the certification's
  own paths, printed `EXIT=0`: nothing digested has drifted since.
- `test_every_digest_matches_the_committed_blob_at_head` (the certification file's own digest check)
  passed cleanly in the post-GREEN run: the re-certified record's digests agree with HEAD.
- The gate record (`27-CHECKPOINT-DEMO1B-GATE.md`) and the packet (`27-REVIEW-PACKET.md`) are
  byte-unchanged since the ruling commit (`git diff --quiet HEAD -- <both>` -> `EXIT=0`); the
  certifying measurement (`DEMO_1A_CERTIFYING_MEASUREMENT.json`) was never touched by this plan; the
  ledger still carries exactly nine `DISPOSITION` lines.

## Task Commits

Each task was committed atomically:

1. **Task 1: RED - the re-certification's pins** - `d82dc71cb8` (test)
2. **Task 2: GREEN - the re-certification (the re-certifying commit)** - `11fbac04aa` (feat)
2a. **Task 2 follow-up: record `RE-CERTIFYING COMMIT = 11fbac04aa`** - `d0763927a7` (docs)
3. **Task 3: pre-measurement confirmation** - `384df9269a` (docs)

**SUMMARY commit:** committed separately, with an explicit path -- this plan's objective withholds
STATE.md/ROADMAP.md/REQUIREMENTS.md updates and every `gsd-sdk`/`gsd-tools`
state/roadmap/requirements/phase helper call.

## Files Created/Modified

- `tests/test_demo1a_certification.py` - two new tests, six new constants, three new pure helpers,
  two new renderer sections
- `tests/test_demo1a_certification_gate_record.py` - one new pure helper
  (`_gate_projection_problems`), three new tests
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` - re-certified in place (see Accomplishments)
- `docs/demo1a/DEMO_1A_CERTIFICATION.md` - regenerated from the rewritten record
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - four
  appended sections (Task 1 RED, a disclosed correction to Task 1's own prose, Task 2 GREEN plus its
  `RE-CERTIFYING COMMIT` follow-up, Task 3 pre-measurement confirmation)

## Decisions Made

- No new developer ruling was needed or sought. This plan implements planner design decisions 1-5
  from `27-14-PLAN.md` itself, all already authorized by R27-01 and the orchestrator's R27-03 (2)
  scope note. DI-25-03b's `resolution` block records facts the developer already stated verbatim at
  the gate (`27-CHECKPOINT-DEMO1B-GATE.md` § UNFIXED-DI-25-03b, ruling commit `e92a5c7ad6`); this
  plan cites that text, and re-rules nothing.
- See key-decisions above for the test-name shortening and the wider Phase-27-file-set union.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - blocking] The plan's proposed test name exceeds the 100-column line-length gate**
- **Found during:** Task 1
- **Issue:** `def test_every_resolution_sits_on_an_unfixed_failure_and_names_developer_commits_
  outside_every_phase_27_file_set() -> None:` is 123 columns. The line-length regression gate
  (`tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_
  line`) is a currently-passing, previously-fixed close-run failure (DI-25-03a); a new over-length
  line here would have regressed it, and this plan may not touch
  `tests/test_lint_line_length_regression.py` to add a new exemption.
- **Fix:** Shortened the test's name to
  `test_every_resolution_names_developer_commits_outside_the_phase_27_file_set` (90 columns on the
  `def` line), keeping every assertion, docstring and behaviour identical.
- **Files modified:** `tests/test_demo1a_certification.py`
- **Commit:** `d82dc71cb8` (folded into Task 1's own commit, before any test run)

### A disclosed correction (not a defect in committed code)

Task 1's own ledger prose spec speculated that
`docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` had "moved since f8d913d32d" alongside the
replay driver. A direct re-check (`_git_blob` at both revisions) found its blob unchanged
(`02f4fd3326bb41f5dbc27e124a85cfec7c9c4a34` at both); only
`tests/test_demo1a_certification_replay.py` moved. The correction is recorded in Task 2's own
ledger section rather than silently fixed, per H1; nothing in Task 1's commit depended on the
inaccurate prose (no test asserted it).

### Deferred / Carried Forward

- DI-25-03b remains `UNFIXED_WITHIN_RULES`, unchanged from every prior plan's own disposition, now
  carrying a `resolution` block that records -- without re-ruling -- that the developer fixed it
  outside every Phase 27 file set.
- `tests/test_demo1a_certification_gate_record.py::test_the_measurement_names_the_certifying_commit_
  and_an_unchanged_certification` still fails (R27-03 (1)'s admitted window): the certifying
  measurement still names `f8d913d32d` as `certifying_commit`. 27-16 closes this by writing a fresh
  measurement at the re-certifying commit.

## Known Stubs

None.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern or schema change
at a trust boundary -- every check added reads already-committed records via read-only `git`
subprocess calls (`rev-parse`, `show`, `rev-list`, `diff-tree`, `diff --quiet`; T-1-11), and the one
write surface (the certification JSON/Markdown pair) is exactly what `27-05-PLAN.md`'s own threat
model (T-27-28..T-27-35) already covers, now extended by this plan's own T-27-89..T-27-94, each
naming the test or command that enforces it.

## Self-Check: PASSED

- FOUND: `tests/test_demo1a_certification.py` (SUPERSEDED_CERTIFYING_COMMIT present)
- FOUND: `tests/test_demo1a_certification_gate_record.py` (`def _gate_projection_problems` present)
- FOUND: `docs/demo1a/DEMO_1A_CERTIFICATION.json` (`"supersedes"` present)
- FOUND: `docs/demo1a/DEMO_1A_CERTIFICATION.md` (`Supersedes` present)
- FOUND commit `d82dc71cb8` (Task 1, RED)
- FOUND commit `11fbac04aa` (Task 2, GREEN, the re-certifying commit)
- FOUND commit `d0763927a7` (Task 2 follow-up, `RE-CERTIFYING COMMIT` line)
- FOUND commit `384df9269a` (Task 3, pre-measurement confirmation)
