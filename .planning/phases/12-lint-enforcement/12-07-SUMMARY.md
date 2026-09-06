---
phase: 12-lint-enforcement
plan: 07
subsystem: linting
tags: [ruff, e501, streams, hand-reflow, q12-a, d12-09, full-suite-boundary]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    plan: 06
    provides: "Phase 9 portfolio group (8 files, 43 violations) discharged to its ruled residual of 6; repository running total 67; D12-09 run 2 of 5 (1283 passed, 221.92s)"
provides:
  - "30 of the Phases 7-8 streams group's 36 E501 violations corrected by hand"
  - "The six Q12-A enforced-by marker lines in this group (stream_adapter_ruby.py:84,:118,:169; stream_adapter_aa4.py:57; stream_adapter_cpp3.py:80; stream_portfolio_reader.py:134, all post-reflow line numbers) left exactly as-is per the recorded accept-nine ruling"
  - "Repository-wide running total dropped from 67 to exactly 37"
  - "D12-09 full-suite run 3 of 5: 1283 passed, 0 failed, 0 errors, 406.62s wall clock"
affects: [12-08, 12-10]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Splitting a plain (non-marker) test-name citation comment across two `#` lines at the `::` boundary when the bare citation token itself exceeds 100 columns and no test resolves it as a contiguous string (verified absent by grep before splitting) -- distinct from the Q12-A `enforced-by:` markers, which must never be split this way"
    - "Hoisting a bare over-length dict-value string literal (a JSON artifact path used as a fixture value, not a pinned module constant) to a module-level constant when it is the sole occurrence in the file"
    - "Introducing a local boolean variable to break an over-length compound `assert <condition>, <message>` into three lines when the parenthesized-message form alone still exceeds 100 columns"
    - "Ternary dict-value split across `if`/`else` on their own lines inside a dict literal, mirroring the existing `def`-signature and generator-expression bracket-split patterns from Wave 6"

key-files:
  modified:
    - src/hayes_verify/stream_adapter_ruby.py
    - src/hayes_verify/stream_adapter_aa4.py
    - src/hayes_verify/stream_adapter_cpp3.py
    - src/hayes_verify/stream_portfolio_reader.py
    - src/hayes_verify/stream_identity_authority.py
    - tests/test_stream_portfolio_reader.py
    - tests/test_stream_git_object_provider.py
    - tests/test_stream_adapter_cpp3.py
    - tests/test_stream_portfolio_envelope_schema.py
    - tests/test_stream_phase_governance.py
    - tests/test_stream_mutation_proof.py
    - tests/test_stream_adapters_purity.py
    - tests/test_stream_adapter_aa4.py

key-decisions:
  - "Q12-A ruling acted on: accept-nine, verbatim from 12-LINT-MEASUREMENT.md section Q12-A ('accept-nine', developer ruling recorded 2026-09-05, genuinely performed before this execution session per CLAUDE.md's checkpoint-reopening prohibition -- not re-opened, re-presented, or re-ruled here). This group's six lines (stream_adapter_ruby.py's three, stream_adapter_aa4.py's one, stream_adapter_cpp3.py's one, stream_portfolio_reader.py's one) were left exactly as they were: unreflowed, unsuppressed, unrenamed, no comment added beside them. Their post-reflow line numbers shifted (+1 each in stream_adapter_ruby.py and stream_portfolio_reader.py, unchanged in stream_adapter_aa4.py and stream_adapter_cpp3.py) purely as a byproduct of correctable lines above them being reflowed -- confirmed by content (the marker text itself, read via `--select E501` output), not by trusting the plan's stated line numbers."
  - "This group corrects 30 of 36 (not 33 or some other split), leaving 6 residual (all six Q12-A markers), per the accept-nine branch of the plan's own precomputed arithmetic. Running total: 67 -> 37, confirmed by direct re-measurement, not accepted on the plan's word."
  - "Plan's <read_first> claim that stream_identity_authority.py's one violation is at line 83 does not hold against the live tree -- confirmed absent: line 83 is inside the CITATIONS tuple and is well under 100 columns. The real, measured violation (both in 12-LINT-MEASUREMENT.md's own Before section and in this session's fresh `--select E501` run) is at line 207, inside a generator-expression argument to `next()` in the reason-code-to-stream matching logic, unrelated to the module docstring's CONTROL-02 canonical statement. Reflowed at its real location (a generator-expression bracket-split); the module docstring itself was never touched. Investigated and recorded per this phase's practice of investigating and explaining a plan-time inaccuracy rather than rounding past it -- the same class of discrepancy plan 12-06 documented for a different file."

requirements-completed: []

# Metrics
duration: ~75min
completed: 2026-09-06
---

# Phase 12 Plan 07: Streams Group Reflow (Q12-A branch, D12-09 run 3 of 5) Summary

**30 of the Phases 7-8 streams group's 36 E501 violations reflowed by hand across all 13 files, honouring the developer's genuinely-performed accept-nine ruling on this group's six Q12-A marker lines; repository-wide running total confirmed at exactly 37; D12-09's run 3 of 5 full-suite verification is green at 1283 passed, 0 failed, 0 errors in 406.62s.**

## Performance

- **Duration:** ~75 min
- **Tasks:** 2 completed
- **Files modified:** 13 (5 in Task 1: the pure stream src modules; 8 in Task 2: the stream test
  files)

## Q12-A Ruling Acted On

Quoted verbatim from `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` section
Q12-A:

> accept-nine

Recorded there as genuinely performed by the developer on 2026-09-05, before this execution
session began, per `12-CONTEXT.md` § "Q12-A — RULING PERFORMED, 2026-09-05". This plan did not
re-open, re-present, or re-rule that checkpoint — CLAUDE.md § "Never re-open a
genuinely-performed checkpoint" governs, and the ruling was read, not re-obtained.

**Consequence for this group's six lines** — all six were left exactly as they were, with no
edit of any kind, no `# noqa`, and no explanatory comment added beside them. Post-reflow line
numbers (confirmed by reading each reported line's own marker text against the plan's named
list, not by trusting line-number arithmetic):

- `src/hayes_verify/stream_adapter_ruby.py:84` (plan's stated `:83`, shifted +1 by the docstring
  rewrap landing above it in Task 1)
- `src/hayes_verify/stream_adapter_ruby.py:118` (plan's stated `:117`, shifted +1 for the same
  reason)
- `src/hayes_verify/stream_adapter_ruby.py:169` (plan's stated `:168`, shifted +1 for the same
  reason)
- `src/hayes_verify/stream_adapter_aa4.py:57` (unchanged from the plan's stated line — no
  correctable line in this file sits above it)
- `src/hayes_verify/stream_adapter_cpp3.py:80` (unchanged from the plan's stated line — same
  reason)
- `src/hayes_verify/stream_portfolio_reader.py:134` (plan's stated `:133`, shifted +1 by the
  citation-comment split landing above it in Task 1)

## Accomplishments

- **Task 1** — Reflowed 12 of 18 violations across `stream_adapter_ruby.py` (5 of 8: a
  docstring word-boundary rewrap splitting a test-citation onto its own line, two `_record(...)`
  call expansions to one-argument-per-line, one further `_record(...)` call expansion inside an
  already-broken call, one ternary-in-dict-value split for `"resolution_state"`),
  `stream_adapter_aa4.py` (3 of 4: the same two `_record(...)` call-expansion patterns),
  `stream_adapter_cpp3.py` (2 of 3: the same `_record(...)` call-expansion pattern applied to
  both branches of the resolution-state `if`/`elif`), `stream_portfolio_reader.py` (1 of 2: a
  plain, non-marker citation comment split at its `::` boundary — confirmed by grep that no test
  resolves that specific contiguous string, unlike the Q12-A marker two lines below it, which was
  left untouched), and `stream_identity_authority.py` (1 of 1, at its real measured location
  `:207`, not the plan's stated `:83` — see Deviations). The six Q12-A marker lines across these
  five files were left untouched throughout, confirmed by re-running `--select E501` and reading
  each reported line's own text against the recorded marker table. 156 of 156 targeted tests
  passed (`test_stream_adapters_purity.py`, `test_stream_adapter_aa4.py`,
  `test_stream_adapter_cpp3.py`, `test_stream_portfolio_reader.py`,
  `test_stream_identity_authority.py`, `test_stream_phase_governance.py`,
  `test_portfolio_enforced_claim_gate.py`).
- **Task 2** — Reflowed all 18 of 18 violations (none is a Q12-A marker) across
  `test_stream_portfolio_reader.py` (3: a prose comment rewrap moving an arrow-notation
  cross-reference onto its own line, a `next(...)` generator-expression bracket-split, a
  `tuple(...)` generator-expression bracket-split), `test_stream_git_object_provider.py` (3: an
  `assert`-message parenthesization, a list-comprehension bracket-split, a further function-call
  argument expansion to one-argument-per-line — none touching the `_git` house helper),
  `test_stream_adapter_cpp3.py` (3: a docstring word-boundary rewrap, and two further
  docstring-prose rewraps that shifted the file's own line `:706` — the awk-false-positive line
  T-12-14 names — down to `:708` with its text byte-identical, confirmed by grep before and
  after), `test_stream_portfolio_envelope_schema.py` (2: a ternary dict-value split for
  `"commit"`, and a bare over-length JSON-artifact-path string hoisted to a new module-level
  constant `_CPP3_ARTIFACT_PATH`, confirmed as the file's only occurrence of that literal before
  hoisting), `test_stream_phase_governance.py` (2: two `assert`-message parenthesizations,
  mirroring an existing pattern three lines above them in the same function — not touching the
  Phase 7 network-capable-import pin), `test_stream_mutation_proof.py` (2: one
  `assert`-message parenthesization, one compound-condition extraction into a named
  `is_valid_sha256` local plus a parenthesized `assert`-message — not touching the `_scratch_git`
  house helper), `test_stream_adapters_purity.py` (2: a `frozenset(...)` bracket-split, a
  docstring word-boundary rewrap), and `test_stream_adapter_aa4.py` (1: an `assert`-message
  bracket-split at the `==` operator). 215 of 215 targeted tests passed.
- **Streams group closure gate (Q12-A branch).** `./.venv/Scripts/python.exe -m ruff check
  --select E501 --no-cache` over all 13 streams-group files reports exactly **6 errors**: the
  six Q12-A marker lines, verified by reading each reported line's text against the recorded
  marker table, not by trusting the count alone.
- **Running total gate.** `git ls-files -- 'src/*.py' 'tests/*.py' | xargs
  ./.venv/Scripts/python.exe -m ruff check --no-cache` ends in `Found 37 errors.` — exactly the
  accept-nine branch's predicted value (67 minus this group's 30).
- **Full suite, D12-09 run 3 of 5.** `./.venv/Scripts/python.exe -m pytest -q` launched in the
  background (measured range 8.5–30 minutes; this run took **406.62s / 6:46**): **1283 passed, 0
  failed, 0 errors, 0 skipped.** No other pytest process was running before launch (`tasklist`
  checked clean). Passed count matches plans `12-05` and `12-06`'s own measured 1283 exactly — no
  drift since the AA4-group boundary run, consistent with this plan touching no test collection
  surface.

## Task Commits

Each task was committed atomically, staged by explicit path only:

1. **Task 1: Reflow the five stream src modules** - `c4b3beaeae` (fix)
2. **Task 2: Reflow the eight stream test files; D12-09 run 3 of 5** - `9d295c41e7` (fix)

The full-suite run itself produced no code change and is recorded here, not in a separate
commit.

## Files Modified

- `src/hayes_verify/stream_adapter_ruby.py` — 5 of 8 E501 violations reflowed; the three Q12-A
  marker lines (post-reflow `:84`, `:118`, `:169`) untouched; `PINNED_COMMIT`, `ARTIFACT_PATHS`,
  `CITATIONS`, `CITED_FIELD_PATHS`, `PRIMARY_REASON_PRECEDENCE` and the transitive import closure
  (`{__future__, typing}`) untouched
- `src/hayes_verify/stream_adapter_aa4.py` — 3 of 4 E501 violations reflowed; the one Q12-A
  marker line (`:57`) untouched; equivalent pinned constants untouched
- `src/hayes_verify/stream_adapter_cpp3.py` — 2 of 3 E501 violations reflowed; the one Q12-A
  marker line (`:80`) untouched; equivalent pinned constants untouched
- `src/hayes_verify/stream_portfolio_reader.py` — 1 of 2 E501 violations reflowed; the one Q12-A
  marker line (post-reflow `:134`) untouched; `_REASON_PREFIX_BY_STREAM`,
  `_ARTIFACT_PATHS_BY_STREAM`, and `_ADAPTERS` untouched
- `src/hayes_verify/stream_identity_authority.py` — 1 of 1 E501 violation reflowed at its real
  location (`:207`, a `next(...)` generator-expression bracket-split); CONTROL-02's canonical
  module-docstring statement untouched, unrewrapped, unreworded
- `tests/test_stream_portfolio_reader.py` — 3 of 3 E501 violations reflowed
- `tests/test_stream_git_object_provider.py` — 3 of 3 E501 violations reflowed; `_git` house
  helper's argument list, `env` construction, `GIT_CONFIG_OVERRIDES` and timeout untouched
- `tests/test_stream_adapter_cpp3.py` — 3 of 3 E501 violations reflowed; the file's own `:706`
  (now `:708`) byte-identical, confirmed by grep before and after this plan's edits
- `tests/test_stream_portfolio_envelope_schema.py` — 2 of 2 E501 violations reflowed; new
  module-level constant `_CPP3_ARTIFACT_PATH` added, the fixture's sole use of that literal
- `tests/test_stream_phase_governance.py` — 2 of 2 E501 violations reflowed; the Phase 7
  network-capable-import pin (`test_the_provider_is_the_only_phase_seven_module_importing_a_
  network_capable_module`) untouched
- `tests/test_stream_mutation_proof.py` — 2 of 2 E501 violations reflowed; `_scratch_git` house
  helper's argument list, `env` construction, `GIT_CONFIG_OVERRIDES` and timeout untouched
- `tests/test_stream_adapters_purity.py` — 2 of 2 E501 violations reflowed
- `tests/test_stream_adapter_aa4.py` — 1 of 1 E501 violation reflowed

## Decisions Made

See `key-decisions` in the frontmatter above for the full text of both decisions: the Q12-A
`accept-nine` disposition applied verbatim to this group's six lines, and the plan-time
inaccuracy in `<read_first>`'s claim that `stream_identity_authority.py`'s one violation is at
line 83 (it is at line 207, both before and after this plan, confirmed against the live tree and
against `12-LINT-MEASUREMENT.md`'s own Before section, which independently recorded `:207`).

## Deviations from Plan

**1. [Investigated, not a code defect] `<read_first>`'s claim that
`stream_identity_authority.py`'s one E501 violation is at line 83 does not hold against the live
tree.** Found while running Task 1's coordinate-gathering command. Line 83 sits inside the
`CITATIONS` tuple declaration and is well under 100 columns; `12-LINT-MEASUREMENT.md`'s own
Before section (captured before any plan in this phase touched the file) already records the
real violation at `:207`, inside a generator-expression argument to `next()` used for
reason-code-to-stream matching — unrelated to the module docstring's CONTROL-02 canonical
statement the read_first's caution was written to protect. Not a code defect: nothing was wrong
with the module, only the plan's own read_first citation. Fixed by reflowing the real line at
its real location (a standard generator-expression bracket-split, value and control flow
unchanged) rather than searching for a non-existent violation at the stated line. Documented per
this phase's practice of investigating and explaining a discrepancy rather than rounding past
it — the same class of plan-time inaccuracy plan `12-06` documented for
`test_portfolio_certification_gate.py`'s missing boundary-fixture marker.

No other deviations. No `# noqa` of any form was added (D12-08 respected); no formatter or
`--fix` was invoked at any point (D12-10 respected); every ruff invocation named explicit
tracked paths; the full-suite run was launched exactly once, matching D12-09's run 3-of-5
budget; no import was added to any of the five pure src modules (confirmed by `git diff -U0`
showing no added `import` line); no pinned manifest constant, reason-prefix table, or
CONTROL-01/02/03 annotation's wording changed.

## Issues Encountered

None beyond the investigated discrepancy above. The suite is green: 1283 passed, 0 failed, 0
errors, 0 skipped.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Repository-wide E501 running total is **37**, confirmed by direct re-measurement — the correct
  starting point for plan `12-08`'s `d8_*` closure-group reflow batch (25 violations across 6
  files, per `12-LINT-MEASUREMENT.md`'s D12-07 group table; none of the `d8_*` group's lines is a
  Q12-A marker — all nine markers are now accounted for across plans `12-06` and `12-07`).
- The Phases 7-8 streams group (13 files, 36 violations across this plan alone — the group has
  only one plan) is now discharged to its ruled residual of 6: the six Q12-A marker lines named
  above, confirmed by `--select E501` reporting exactly 6 and by reading each line's text.
- D12-09's full-suite budget: **3 of 5 runs consumed** (this plan's the third). Run 4 belongs to
  plan `12-08`; run 5 to plan `12-10`.
- Worktree preserved: Wave 2D baseline unchanged at 24 untracked `.py` paths under `src/`/`tests/`
  (reconfirmed after both task commits and after the full-suite run); no `git clean`/`reset`/
  `stash`/`checkout --` was run at any point; no repo-wide `ruff check src tests` was run (only
  the `git ls-files`-piped form named in `12-LINT-MEASUREMENT.md`).

---
*Phase: 12-lint-enforcement*
*Completed: 2026-09-06*

## Self-Check: PASSED

- FOUND: `src/hayes_verify/stream_adapter_ruby.py` (E501: exactly 3 remaining, all Q12-A markers, confirmed by ruff)
- FOUND: `src/hayes_verify/stream_adapter_aa4.py` (E501: exactly 1 remaining, the Q12-A marker, confirmed by ruff)
- FOUND: `src/hayes_verify/stream_adapter_cpp3.py` (E501: exactly 1 remaining, the Q12-A marker, confirmed by ruff)
- FOUND: `src/hayes_verify/stream_portfolio_reader.py` (E501: exactly 1 remaining, the Q12-A marker, confirmed by ruff)
- FOUND: `src/hayes_verify/stream_identity_authority.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_portfolio_reader.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_git_object_provider.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_adapter_cpp3.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_portfolio_envelope_schema.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_phase_governance.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_mutation_proof.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_adapters_purity.py` (E501-clean, confirmed by ruff)
- FOUND: `tests/test_stream_adapter_aa4.py` (E501-clean, confirmed by ruff)
- FOUND commit `c4b3beaeae` (Task 1)
- FOUND commit `9d295c41e7` (Task 2)
- CONFIRMED: streams group `--select E501` reports exactly 6 errors (all Q12-A markers)
- CONFIRMED: repository-wide running total `Found 37 errors.`
- CONFIRMED: full suite `1283 passed, 0 failed, 0 errors` in `406.62s`
- CONFIRMED: Wave 2D baseline unchanged (24 untracked `.py` paths)
- CONFIRMED: `grep -rn 'noqa: E501'` across all 13 files returns nothing
