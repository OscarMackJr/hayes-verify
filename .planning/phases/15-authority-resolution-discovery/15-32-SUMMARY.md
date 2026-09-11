---
phase: 15-authority-resolution-discovery
plan: 32
subsystem: testing
tags: [gap-closure, round-3, GC2-IN-04, disposition-record, append-only, correction-section]
status: complete
dependency-graph:
  requires: ["15-31"]
  provides:
    - "15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md -- the standalone disposition record over all 11
      15-REVIEW-GAPCLOSURE-2.md findings (8 closed, 2 corrected, 1 accept)"
    - "_citations reports an orphan bare test_ token or bare ::name (no preceding file mention)
      as an unresolvable citation instead of silently dropping it (GC2-IN-04)"
    - "_closed_row_problems gains a third GC2-(WR|IN)-NN fallback vocabulary"
    - "15-REVIEW-DISPOSITIONS.md and 15-REVIEW-GAPCLOSURE-DISPOSITIONS.md each gain an appended,
      dated round-3 correction section (C3-01..C3-06 and C3-07..C3-14) -- append-only, enforced
      by two new only-grows tests anchored at each record's own last commit"
  affects:
    - "tests/test_demo0_review_dispositions.py"
tech-stack:
  added: []
  patterns:
    - "A third row-vocabulary fallback in _closed_row_problems (round-one, then GC, then GC2),
      mirroring the same shape each earlier round added for its own record"
    - "Correction rows keyed C3-NN, never a CR/WR/IN/GC/GC2 finding ID, so an appended correction
      can never dilute or collide with a real finding's own coverage count -- the row-shape
      hazard this plan's own standing rules named"
    - "Two anchor commits per protected record (the original close-out commit for the
      CRLF-normalised legacy test, and a stricter, later, raw-byte anchor at the record's own
      most recent commit) so a round-3 correction section is provably appended after everything
      written before it, including an earlier round's own amendment or footer"
key-files:
  created:
    - ".planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md"
  modified:
    - "tests/test_demo0_review_dispositions.py"
    - ".planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md"
    - ".planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md"
    - ".planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md"
decisions:
  - "No D15 decision touched, and no checkpoint exists on this plan. Every developer ruling this
    plan cites (D15-19 option C, AUTH-01 unticked until Phase 19, the six-line pin, the ten
    15-RESEARCH.md commands, the round-3 planner choices for GC2-IN-03 and GC2-WR-01, the
    developer delegation for plans 15-30..15-32) is quoted verbatim from STATE.md section
    Decisions, never re-worded or re-ruled."
  - "GC2-IN-03 dispositioned accept, per the developer's own 2026-09-10 ruling ('Accept in
    writing (Recommended)'), cited never re-ruled: the population gate's caller-chosen-root
    residual is not reachable at HEAD, and closing it needs a record-contract change beyond this
    round's ruled scope."
  - "Task 1 Step D's non-vacuity probe for test_the_round_two_rereview_is_byte_unchanged_since_its_commit
    used the 15-26 precedent (faking the committed-side subprocess call's own return value)
    rather than the plan's own literal 'monkeypatch the path constant to a temp copy'
    instruction, because that test's own shape has no separate Path-based working-file read to
    redirect -- both its working and committed sides run through the same
    _GC2_REVIEW_REL_PATH string, inside two different subprocess calls. Monkeypatching that one
    shared string breaks the committed-side git lookup too, producing a CalledProcessError, not
    an AssertionError. Disclosed under Deviations below (measurement over the plan's guess,
    override rule 10)."
  - "Two Task 2 authoring mistakes were found and fixed before the final commit, both by
    self-check re-runs of the tests this plan itself wrote: (1) the appended correction section
    was first inserted before 15-REVIEW-GAPCLOSURE-DISPOSITIONS.md's own pre-existing footer,
    breaking the only-grows prefix check against 44c7a936be; moved to after the footer. (2) the
    GC2-IN-04 row's own prose literally contained the token sequence '::name', which
    _BARE_COLON_NAME_RE matched as an orphan-adjacent bare citation against the row's own real
    preceding file mention, failing to resolve; reworded to avoid the literal double-colon-plus-
    word shape. Neither mistake reached a commit uncorrected."

requirements-completed: []

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-11
actuals:
  tokens: 21000
  tasks: 2
  commits: 2
  plan_head_before: "544f5ed49357b3d7228a53605b2069c55ef51a84"
---

# Phase 15 Plan 32: GC2 disposition record + round-3 corrections to both earlier records Summary

**Closed GC2-IN-04 (a bare test name or bare double-colon name preceding a closed row's first file mention is now reported as an unresolvable citation, never silently dropped); wrote the standalone `15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`, dispositioning all 11 `15-REVIEW-GAPCLOSURE-2.md` findings (8 closed, 2 corrected, 1 accept); and appended dated, test-enforced round-3 correction sections to both earlier disposition records (`15-REVIEW-DISPOSITIONS.md`'s C3-01..C3-06, `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s C3-07..C3-14) without rewriting a byte written before them. All three review documents (`15-REVIEW.md`, `15-REVIEW-GAPCLOSURE.md`, `15-REVIEW-GAPCLOSURE-2.md`) remain byte-unchanged since their own commits.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-11
- **Tasks:** 2/2 completed
- **Files modified:** 4 (1 new disposition record, 2 corrected disposition records, 1 test file);
  1 RED-observations record appended
- **Commits:** 2 (`7821028cef`, `77260cfb2d`)

## Accomplishments

- **GC2-IN-04 closed.** `_citations` now returns `(None, name)` for a bare `test_` token or a
  bare `::<name>` continuation with no preceding file mention in its own cell, instead of
  silently dropping it. `_defines_test` returns `False` for a `None` path without raising.
  `_closed_row_problems` reports the orphan by its own token, and gains a third
  `GC2-(WR|IN)-NN` row vocabulary as its fallback, tried after the round-one and gap-closure
  shapes. The three real tables (round-one 28-row, GC 15-row, amendment 10-row) were re-walked
  with the fixed logic: **118 citations, 0 unresolved.** No row turned red.
- **`15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md` written.** Header, "the fact a reader must not have
  to discover" section, the 11-row table (4 WARNING, 7 INFO; 8 `closed`, 2 `corrected`, 1
  `accept`), a D15-19 re-verification section, a full-suite-budget section claiming no result of
  its own, a rulings-in-force section citing every 2026-09-10 STATE.md decision this round rests
  on (never re-worded), the orchestrator-directed "Round-3 observations outside GC2 scope"
  section (the `15-30` parent-directory-stat-denial residual and T-15-425, both explicitly
  attributed to the developer delegation rather than a ruling on either finding), and the
  re-review path (GC2-IN-06). **20 citations across the 11-row table, 0 unresolved.**
- **Round-3 correction section appended to `15-REVIEW-DISPOSITIONS.md`** (`C3-01`..`C3-06`),
  after its own last commit `2c853d1c8f`, correcting the amendment's GC-WR-05 plan mis-citation,
  the GC-WR-05 row's vacuous tests, the GC-WR-06/GC-WR-07 checksum misattribution, and the
  GC-WR-02/GC-WR-03/GC-WR-08 neighbour-shape overclaims. **11 citations, 0 unresolved.**
- **Round-3 correction section appended to `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`**
  (`C3-07`..`C3-14`), after its own last commit `44c7a936be` and its own pre-existing footer,
  correcting GC-WR-01's "validated ... commit" overclaim (GC2-IN-03), the
  GC-WR-02/GC-WR-03/GC-WR-05/GC-WR-08 overclaims, the checksum misattribution, GC-IN-04's
  "both docstrings now derive" overclaim, and stating the GC2-IN-06 re-review scanning
  constraint. **13 citations, 0 unresolved.**
- **Six new/widened gates**, all committed with Task 1: the orphan-citation checker; GC2
  coverage-exactly-once; GC2 citation resolution; the GC2 review's own byte-unchanged check; two
  stricter, later-anchored only-grows checks protecting each earlier record past its own most
  recent commit (raw bytes, no CRLF normalisation, since every touched file is LF-only); and the
  round-3 correction-sections gate (heading position, exact `C3-NN` ID sets, citation
  resolution).
- **Total across all four disposition tables this record's own gate coverage protects
  (round-one 28-row, GC 15-row, amendment 10-row, GC2 11-row):** **138 citations, 0 unresolved.**

## Task Commits

1. **Task 1: GC2-IN-04 orphan-citation rule + round-3 gates (RED, xfail x3)** - `7821028cef`
   (test) -- the fix, the six new tests (three genuinely red today, three `xfail(strict=True)`
   pending Task 2), and Task 1's RED evidence and Step D non-vacuity probes appended to
   `15-GAP-RED-OBSERVATIONS.md`
2. **Task 2: GC2 disposition record + round-3 corrections to both earlier records** -
   `77260cfb2d` (docs) -- the new `15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`, both appended
   correction sections, the three `xfail` marks removed, and the now-unused `pytest` import
   removed

## Files Created/Modified

- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`
  (created) -- the standalone round-3 disposition record over all 11 `15-REVIEW-GAPCLOSURE-2.md`
  findings.
- `tests/test_demo0_review_dispositions.py` -- `_citations`, `_defines_test` and
  `_closed_row_problems` widened for the orphan-citation rule and the GC2 fallback vocabulary;
  seven new tests; the module docstring's hazard list widened from four to eight hazards.
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- appended
  `## Correction: gap-closure round 3 (15-REVIEW-GAPCLOSURE-2.md)` after its own last byte
  (`2c853d1c8f`); no byte above that heading changed.
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` --
  the same heading appended after its own last byte (`44c7a936be`, including its pre-existing
  footer); no byte above that heading changed.
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-32` (Task 1's RED captures and the three Step D non-vacuity probes, all fenced).
  The pre-existing 352132-byte prefix stayed byte-identical up to the append point.

## Decisions Made

- **No D15 decision touched; no checkpoint on this plan.** Every developer ruling cited is quoted
  verbatim from `STATE.md` section Decisions -- see the frontmatter `decisions` field above for
  the full list.
- **GC2-IN-03 dispositioned `accept`**, per the developer's own 2026-09-10 ruling. See frontmatter.
- **Task 1 Step D's Probe 1 used the 15-26 precedent** (faking the committed-side subprocess
  call) rather than the plan's own literal path-constant-monkeypatch instruction, disclosed under
  Deviations below.
- **Two authoring mistakes caught and fixed before the final commit** -- see Deviations below.

## Deviations from Plan

### Measurement/process disclosures (Rule 10)

**1. [Override rule 10] Task 1 Step D's Probe 1 design differs from the plan's literal
instruction, following the established 15-26 precedent instead.**
- **Found during:** Task 1 Step D, while writing the non-vacuity probe script.
- **Issue:** The plan's action text says "monkeypatch the path constants to three temporary
  copies" for all three Step D probes. `test_the_round_two_rereview_is_byte_unchanged_since_its_commit`
  has no separate `Path`-based working-file read to redirect -- both its working side
  (`git hash-object`) and its committed side (`git rev-parse <commit>:<path>`) run through the
  *same* `_GC2_REVIEW_REL_PATH` string, inside two different subprocess calls. Monkeypatching
  that one shared string constant to a temp-copy path breaks the committed-side lookup too (git
  has no such path at that historical commit), producing a `CalledProcessError`, not the intended
  `AssertionError`. `15-26`'s own analogous test
  (`test_the_gap_closure_review_is_byte_unchanged_since_its_commit`) has the identical shape and
  was probed there by faking the committed-side subprocess call's own return value in-process,
  never touching a tracked file.
- **Fix:** Followed the 15-26 precedent: `subprocess.run` was wrapped so that exactly the one
  matching `rev-parse 6c03d2b095:<path>` call returned a fabricated forty-zero hash; every other
  call, including the real `hash-object` call, ran for real. Result:
  `AssertionError` observed, comparing the real hash-object output against the fabricated
  committed hash. Probes 2 and 3 (`test_the_gap_closure_disposition_record_only_grows`,
  `test_the_round_one_disposition_record_only_grows_past_its_amendment`) used the plan's own
  literal instruction unchanged, since both tests read their working file through a `Path`
  constant distinct from the string used for the committed-side lookup.
- **Files modified:** None (scratchpad script only, never committed).
- **Commit:** N/A (Task 1 Step D is disclosed in `15-GAP-RED-OBSERVATIONS.md`, not committed as
  code).

**2. [Rule 1 - bug] Task 2's first draft inserted the correction section before
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s own pre-existing footer, breaking its own only-grows
gate.**
- **Found during:** Task 2 Step D's own gate run, immediately after removing the `xfail` marks.
- **Issue:** The first Edit's `old_string` match happened to include the file's own trailing
  `---` / `*Phase: ...*` / `*Written: 2026-09-10*` footer, and the `new_string` re-typed that
  footer at the *end* of the new content instead of leaving it exactly where it was. This meant
  the working file's bytes at the footer's original offset no longer matched the committed blob's
  bytes at that same offset, failing
  `test_the_gap_closure_disposition_record_only_grows` with `AssertionError: committed bytes are
  not a raw prefix of the working file`.
- **Fix:** Re-edited the file so the original footer stays exactly where the commit
  `44c7a936be` put it, and the new correction section is appended strictly after it. Re-verified
  the raw-byte prefix check directly (`working.startswith(committed)` -> `True`) before re-running
  the test suite.
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`.
- **Commit:** `77260cfb2d` (fixed before this commit; never landed broken).

**3. [Rule 1 - bug] The GC2-IN-04 row's own prose literally contained the token sequence
`::name`, tripping the very orphan-citation rule it was describing.**
- **Found during:** Task 2 Step D's own gate run.
- **Issue:** The GC2-IN-04 row's "Enforcing check or reason" cell described the fix as
  "`_citations` now returning `(None, name)` for a bare `test_` token or `::name` with no
  preceding file mention" -- the literal substring `::name` matched `_BARE_COLON_NAME_RE`, was
  resolved against the row's own real preceding file mention
  (`tests/test_demo0_review_dispositions.py`), and failed to resolve (no function literally named
  `name` exists in that file), failing
  `test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist`.
- **Fix:** Reworded the cell to describe the same fix in prose that avoids the literal
  double-colon-plus-word shape ("an orphan pairing of `None` and the bare token" / "a bare
  double-colon continuation").
- **Files modified:** `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`.
- **Commit:** `77260cfb2d` (fixed before this commit; never landed broken).

None of these three deviations changes this plan's own scope, weakens any assertion, alters D15-19
or any D15 decision, or touches any STOP-AND-RETURN condition. No checkpoint was needed; this
plan has none. No architectural change was needed.

## Threat Flags

None. This plan's surface is exactly the files its own `<threat_model>` names
(`tests/test_demo0_review_dispositions.py` and the three disposition/record `.md` files). No
`src/` file was touched, no new network endpoint, auth path, schema, or trust boundary was
introduced. The two residuals recorded in "Round-3 observations outside GC2 scope" (the
parent-directory-stat-denial fail-loud path, and T-15-425's `getattr`-reached activation call)
are measured facts carried forward from `15-30`'s own `<threat_model>`, not new surface this plan
introduces -- see `15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`'s own section of that name.

## Known Stubs

None. Every new test is fully implemented against the real, unmodified parsing logic and the real
disposition documents; no hardcoded empty value, placeholder text, or unwired data source was
introduced.

## Disposition Counts (this plan's own deliverable)

- **GC2 findings dispositioned:** 11 of 11 (4 WARNING, 7 INFO) -- 8 `closed`, 2 `corrected`
  (GC2-IN-06, GC2-IN-07), 1 `accept` (GC2-IN-03). Matches the plan's own expected totals exactly.
- **Round-one record correction rows:** 6 (`C3-01`..`C3-06`).
- **Gap-closure record correction rows:** 8 (`C3-07`..`C3-14`).
- **Citations resolved:**
  - round-one 28-row table: 54
  - GC 15-row table: 34
  - amendment 10-row table: 30
  - GC2 11-row table: 20
  - round-one correction rows (`C3-01`..`C3-06`): 11
  - GC correction rows (`C3-07`..`C3-14`): 13
  - **total across the four disposition tables: 138, 0 unresolved**
  - **total including both correction sections: 162, 0 unresolved**

## Append-Only Proofs

- `git diff -U0 2c853d1c8f -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md | grep -c '^-[^-]'`
  -> `0` (measured both immediately after Task 2's commit and again post-SUMMARY-commit).
- `git diff -U0 44c7a936be -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md | grep -c '^-[^-]'`
  -> `0` (same, both times).
- `test_the_round_one_disposition_record_only_grows` (the pre-existing `3be830fedf` anchor,
  CRLF-normalised) -- still passes.
- `test_the_round_one_disposition_record_only_grows_past_its_amendment` (new, the stricter
  `2c853d1c8f` raw-byte anchor) -- passes, non-vacuity proven by Step D Probe 3.
- `test_the_gap_closure_disposition_record_only_grows` (new, the `44c7a936be` raw-byte anchor) --
  passes, non-vacuity proven by Step D Probe 2.

## Three Review Documents' Immutability

- `git diff --quiet 6c03d2b095 -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2.md`
  -> exit `0`.
- `git diff --quiet 9b378754d6 -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE.md`
  -> exit `0`.
- `git diff --quiet 3df5b59574 -- .planning/phases/15-authority-resolution-discovery/15-REVIEW.md`
  -> exit `0`.
- `test_the_round_two_rereview_is_byte_unchanged_since_its_commit` -- passes, non-vacuity proven
  by Step D Probe 1 (faked committed-side subprocess return; see Deviations).
- `test_the_gap_closure_review_is_byte_unchanged_since_its_commit` and
  `test_the_original_review_is_byte_unchanged_since_its_commit` (both pre-existing) -- still pass.

## xfail Proof

Task 1's post-commit run:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp`
-> `14 passed, 3 xfailed`. Task 2's post-commit run (marks removed):
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `29 passed`. `grep -n "pytest.mark.xfail" tests/test_demo0_review_dispositions.py` -> no match.

## Gate Results (post-code-change and post-SUMMARY-commit, both runs identical)

- `tests/test_demo0_review_dispositions.py` alone: `29 passed`.
- `tests/test_demo0_review_dispositions.py` + `tests/test_demo0_phase_governance.py`: `29 passed`
  (governance gate's own 12 tests included in that combined count as `12 passed` on its own too).
- Line-length regression gate: `8 passed`.
- Portfolio enforced-claim gate: `14 passed`.
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim, the plan's own
  `<verification>` command): `230 passed in 79.71s`.
- Ruff on `tests/test_demo0_review_dispositions.py`: `All checks passed!` (one `E501`
  over-100-character line found and fixed inline before the Task 1 commit).
- No line over 100 characters in the edited `.py` file (measured with `len()`, not eyeballed).

## Interpreter Invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest, and lint ran through the venv-pinned ruff executable, as the repository's
environment-invariant rule (T-1-28) requires. The Step D scratchpad probe script used the same
venv-pinned interpreter.

## CR-Byte and Worktree Counts

- CR bytes in every touched file (`tests/test_demo0_review_dispositions.py`,
  `15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md`, `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`,
  `15-REVIEW-DISPOSITIONS.md`, `15-GAP-RED-OBSERVATIONS.md`): `0`, measured after every edit and
  again after both commits.
- Worktree baseline: 7 modified tracked / 255 untracked at plan start and at plan end (both task
  commits already landed by the time this SUMMARY is written; no other tracked or untracked path
  touched).
- `../ems/.git/index`: `94516` bytes, sha256 prefix `49f71b301fef23b9` -- unchanged from plan
  start to plan end.
- Wave 2D fingerprint (the seven named paths, `git diff | git hash-object --stdin`):
  `e3f9c8934335cc865d929552b411ff96fc5b343e` -- equal at plan start and at plan end, and equal to
  every prior gap-closure plan in this phase.
- No python process running before either commit (`tasklist 2>/dev/null | grep -ic python` ->
  `0` each time); one pytest process at a time throughout.

## Next Phase Readiness

- GC2-IN-04 is closed, with a behavioural test and a widened `_closed_row_problems` that will
  catch a future orphan citation in any of the four disposition tables this record's own gates
  protect.
- All 11 round-2 re-review findings are dispositioned, matching the plan's own expected totals
  (8 closed, 2 corrected, 1 accept) exactly.
- Both earlier disposition records are corrected forward, provably without losing a byte, and all
  three review documents are provably intact.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction. Round 3 ran no full-suite test; the developer's own
  ruling requires a separate authorisation for one, and none was given or claimed.
- This is the last plan in gap-closure round 3 (plans `15-28`..`15-32`). Goal verification is the
  next step; this plan makes no claim about it.

## Self-Check

- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md` --
  FOUND, created
- `tests/test_demo0_review_dispositions.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- FOUND,
  modified
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` --
  FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND,
  modified
- Commit `7821028cef` -- FOUND in `git log --oneline`
- Commit `77260cfb2d` -- FOUND in `git log --oneline`

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-11*
