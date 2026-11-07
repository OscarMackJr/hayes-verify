---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 05
subsystem: closing review packet machinery (FIG grammar, packet sweeps, pure suite-figure judge, F-stable EMS keying)
tags: [HGATE-01, HGATE-02, OD51-02, D51-04, D51-05, D51-06, D51-07, T-51-34..T-51-40]
requires: [51-04]
provides:
  - tests/v61_closing_packet.py (Phase 46 primitives by import; quote_block, block_problems, opening_claude_text copy-adapted; FIG grammar; packet_problems with nine armed sweeps; suite_state, render_suite_section, suite_figure_problems; ems_check, ems_section_state, render_ems_section, ems_figure_problems; blob-cited whole-file quotes)
  - tests/test_v61_closing_packet.py (7 tests)
  - tests/suite_shards.json (the new path in shard-3) and tests/suite_estimates.json (its row)
affects: [51-06, 51-07, 51-10]
tech-stack:
  added: []
  patterns: [Phase 46 primitives re-exported by identity, with identity asserted; ruling_text_problems split into separately armed sweeps proved equal to the imported whole; planted-defect RED by a scratch script applying pytest.MonkeyPatch() in memory]
key-files:
  created:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions:
  - "Agent choice, not a ruling: the mismatch record is quoted whole and cited by its blob id, because 51-10 commits it in the same commit as the packet"
  - "Agent choice, not a ruling: ruling_text_problems runs as four separately armed sweeps with identical problem texts"
  - "Agent choice, not a ruling: a derived block is a problem in the v6.1 packet until a derived kind is defined"
metrics:
  duration: about 45 min
  completed: 2026-11-07
  tasks: 2
  files: 5
---

# Phase 51 Plan 05: packet FIG grammar, sweeps and the pure suite-figure judge Summary

Written by an agent; it rules on nothing. The v6.1 packet machinery exists and is tested over
synthetic texts:

- the Phase 46 primitives are used by import;
- every figure has a FIG grammar;
- every packet sweep has an in-memory disarm leg;
- a pure judge checks the packet's governed-suite section against the committed measurement or
  mismatch record in all three states;
- the EMS section is keyed on the same state, so committing EMS record 1 (F) changes nothing the
  packet renders.

No packet, measurement record or mismatch record was written. The checkpoint has not been
performed.

- P0 `197d0fddfc`, N0 `268` (pre-registered, reproduced). S1 venv path reproduced.
- Pre-registered figures, all reproduced. The floor probe printed shard-6 margin 29 (57 minus
  the gate file's 28) and shard-1 margin 38. With the 40-test cap, D5 gives shard-3 (3074.73 s,
  margin 400).
- The `measurement_record` keys match the registered list (read from `scripts/suite_shard_tools.py`
  :550-601, and seen in `SUITE-MEASURE-PHASE-45.json`).

## Commits

| Task | Commit | Message | Files |
|------|--------|---------|-------|
| 1 | `eeb8e88b7e` | `test(51-05): v6.1 packet FIG grammar and sweeps, Phase 46 primitives by import (HGATE-01)` | 2 A, 3 M |
| 2 | `e644a93284` | `test(51-05): pure suite-figure judge and F-stable EMS keying (OD51-02, D51-04, D51-07)` | 3 M |

numstat from `197d0fddfc` to `e644a93284`:

- ledger: 124 added, 0 removed;
- `suite_estimates.json`: 5 added, 0 removed;
- `suite_shards.json`: 2 added, 1 removed. The removed line is the comma line, within the
  acceptance bound of 1.
- `test_v61_closing_packet.py`: 474 added;
- `v61_closing_packet.py`: 658 added.

Within Task 2, the two Python files show 1 and 2 removed lines against Task 1. These are lines in
code Task 1 had just created: an import line, and `block_problems` gaining the blob-quote branch.
No line of any file that existed before this plan was changed, apart from that comma line.

## Import probe (ledger `## 51-05 Task 1 -- import probe`)

Imported, with identity asserted by `test_the_packet_primitives_are_imported_not_copied`:

- `slice_quote`
- `find_quote_blocks`
- `scannable_text`
- `assessment_problems`
- `ruling_text_problems`
- `unmeasured_number_problems`, always given `known` (its default reads the Phase 46 K)
- `blob_at`
- `earliest_commit_holding`

Copy-adapted, each with a comment naming the Phase 46 function:

- `quote_block`: it slices at `evaluation_commit`, the Phase 46 K `06438fc021`. The probe raised
  `QuoteMarkerError` on a Phase 51 marker.
- `block_problems`: same reason. It also runs the Phase 46 agent-quote tables.
- `opening_claude_text`: it reads `g46.OPENING_COMMIT` `ba327723bc` (9439 characters). The v6.1
  opening is `1e84ed5e89` (9477 bytes).

## Shard placement

- The path is appended at the end of shard-3's `files`, which is its sorted position.
- The estimate row `4 passed in 1.29s` sits in sorted position after
  `tests/test_v61_closing_gate.py`.
- The floor probe gives shard-3 margin 400 before the row, 396 after Task 1 and 393 after Task 2.
- The acceptance one-liner prints `['shard-3']`.

## Judge states (OD51-02)

- **PENDING**, with neither record: one line, `Not yet measured: ... (D51-04).`
- **MEASURED**, from `SUITE-MEASURE-PHASE-51.json`: 48 FIG lines on the Phase 45 shape. They are
  the run commit, collected total, failed-id count, the 13 ids, five figures for each of six
  shards, `ceiling_seconds` and `shards_at_or_over_ceiling`. Each line has the source
  `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@<blob>`. Each command is the
  `measure-record` command, rebuilt from the record's fields with `--phase 51`. Values are
  written as JSON writes them, so 3600.5 stays `3600.5`.
- **MISMATCH**, from `51-SUITE-MISMATCH.md`: the D51-06 statement, then the record quoted whole.
- **Refused**: both records present; a record whose phase is not `51`; a ceiling list that is not
  the shards at or over `ceiling_seconds`; a missing or duplicated heading.

## Planted RED (ledger `## 51-05 Task 2`)

Six plants were applied in memory, and each tripped its own assertion:

- ceiling list ignored;
- ceiling consistency skipped;
- judge always `[]`;
- mismatch ignored;
- EMS section keyed on record 1;
- DIFFERS lines dropped.

All three tests passed at baseline and again after restore.

## Test runs (final summary lines, read from the output files)

- Task 1, first run of the new file: `2 failed, 2 passed in 1.21s`. Both were wrong expectations
  in the new test, not defects; see deviation 6.
- Then `4 passed in 1.29s`.
- Task 1 verify (new file and partition): `15 passed in 2.73s`.
- After commit 1, lint regression and partition: `19 passed in 4.31s`.
- Task 2, the new file: `7 passed in 1.94s`, then `7 passed in 1.86s` after the lint rewrite.
- After commit 2, lint regression, partition and `tests/test_demo1b_consumption_record.py`:
  `44 passed in 46.68s`.
- ruff on both Python files: `All checks passed!` (Task 2 first reported two FLY002 findings,
  rewritten by hand).
- `grep -c '^def test_'` gives 7 (cap 40).

## S7 and baseline (after each commit)

- `sha256sum CLAUDE.md` prints `0555b210...3d7ee2`.
- Both developer paths show ` M`.
- The `HEAD:CLAUDE.md` sha256 is `615e609a...a9cb1`.
- `SC4=0`.
- Porcelain is 268 after each commit.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gives `EXIT=0`.
- The conftest/`__init__` count is `0`.
- `git diff --quiet 197d0fddfc HEAD -- tests/v6_closing_packet.py tests/v6_closing_gate.py src
  scripts` gives `EXIT=0`.
- `git diff --quiet 197d0fddfc HEAD -- scripts/suite_shard_tools.py
  tests/test_suite_shard_six_tools.py` gives `EXIT=0`.

## Deviations from Plan (each is reported, not ruled on)

1. **The mismatch quote is cited by blob id, not "at its commit" (Task 2). This is the main
   deviation.** 51-10 commits `51-SUITE-MISMATCH.md` in the same records commit as the packet, so
   the packet cannot name the commit that holds it. The quote is therefore cited by the blob id of
   the file's bytes, as the plan's MEASURED source already is (`...json@<blob>`). To support this,
   `BLOB_QUOTES`, `whole_file_quote`, `blob_quote_lines` and a blob branch in `block_problems` were
   added. The blob branch checks the block against the file's blob at HEAD.
2. **`ruling_text_problems` is split into four armed sweeps.** The four are no-ruling (approval
   words, ruling claim, `(Recommended)`), authorizing terms, PREFERENCE_RE and
   AGENT_CONCLUSION_PATTERN. The plan lists `ruling_text_problems` beside the other three, but run
   as one sweep it would also fire on their plants, and no single disarm could give `[]`. Each
   part keeps the imported whole's exact problem text. A test asserts that the parts equal
   `ruling_text_problems`, problem for problem. The flag names are `FIG_ARMED`, `BLOCKS_ARMED`,
   `NUMBERS_ARMED`, `NO_RULING_ARMED`, `ASSESSMENT_ARMED`, `PREFERENCE_ARMED`,
   `CONCLUSION_ARMED`, `AUTHORIZING_ARMED` and `BARE_WORD_ARMED`. The plan also has a fig sweep
   and the blocks sweep, which gives nine in all.
3. **"Every FIG value as known" is implemented as blanking well-formed FIG lines** before the
   Phase 46 number sweep, keeping line numbers. The Phase 46 `known` parameter is a References
   set of paths, not values. Prose that repeats a FIG value is still a problem, as the plan's
   truth requires ("a number outside a FIG line"). A line in the Phase 46 FIG form is a
   `fig_problems` problem, because the Phase 46 sweep would skip it.
4. **Copy-adapted `block_problems` reports any derived block as a problem**, since no v6.1
   derived kind exists yet. It does not carry Phase 46's agent-quote sweep (WR46-07). 51-06 plans
   gate-derived blocks and will need to define a derived kind.
5. **Extra surface beyond the plan text:**
   - `references()` uses the private `v6_closing_packet._references_at`, by import;
   - extra public names: `number_problems`, `Fig`, `SWEEP_FLAGS`, `COPY_ADAPTED`, `measure_command`,
     `ems_figure_problems`, `render_ems_section`, `SuiteStateError`, `EMS_*` constants,
     `MEASURE_TOOL`;
   - `ems_section_state(state)` takes only the suite state and returns `PENDING` or `COMPARED`.
     `render_ems_section` and `ems_figure_problems` do the rendering and judging;
   - the MEASURED render also carries `suite_ceiling_seconds`, and refuses a record whose ceiling
     list is inconsistent;
   - EMS differences are written as FIG lines `ems_differs_<field> = '<one>'->'<two>'` (the check's
     `DIFFERS` line with the spaces taken out), and the verdict as `RECORDS_EQUAL` or
     `RECORDS_DIFFER`;
   - COMPARED requires both EMS records taken, so a record not taken is a judge problem once a
     suite record exists;
   - the MISMATCH statement says the developer "is asked" rather than "was asked". At render time
     the record is committed before the developer is asked (51-09/51-10).
6. **First-run failures were in the new test's own expectations.** `line 4` should have been
   `line 3`, because the scannable text drops block bodies. The preference plant `We suggest it.`
   is also an AGENT_CONCLUSION hit. Both expectations were corrected before the first commit.
   Neither came from the module, and no existing file was involved.
7. **The planted RED ran through one scratch script** that calls the test functions directly
   under `pytest.MonkeyPatch()`, not through pytest node ids.

## Known Stubs

- `QUOTES` is the empty dict. 51-06 fills it.
- The derived-block problem is a placeholder until a v6.1 derived kind is defined (deviation 4).

Neither stops this plan's goal.

## Self-Check: PASSED

- `tests/v61_closing_packet.py` and `tests/test_v61_closing_packet.py` are FOUND.
- Commits `eeb8e88b7e` and `e644a93284` are FOUND in `git log`.
