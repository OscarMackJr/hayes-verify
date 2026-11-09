---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 18
subsystem: closing-gate
tags: [gap-closure, governance-tests, review-packet, ruling-claims, selfkey, self-check]
requires: ["51-17"]
provides:
  - "CLAIM_SWEEP_ARMED, STRICT_SELECTION_ARMED, claim_row_selected, strict_claim_binding, swept_claim_bindings, swept_ruling_claim_problems, _clear_claim_caches (CR51R2-W1, CR51R2-I7)"
  - "_PlantedStoreText, SELFKEY_PLANT_COMMIT, test_each_selfkey_sub_check_has_a_plant_of_its_own (CR51R2-W3)"
  - "51-18-B2-SELFCHECK.py.txt, 51-18-B3-SELFCHECK.py.txt (CR51R2-I6)"
  - "RULING_CLAIM_DISCLOSURE reworded (R51-43)"
affects: ["51-08"]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-18-B2-SELFCHECK.py.txt
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-18-B3-SELFCHECK.py.txt
  modified:
    - tests/v61_closing_packet.py
    - tests/test_v61_closing_packet.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
decisions: []
metrics:
  completed: 2026-11-09
  tasks: 3
  files: 6
---

# Phase 51 Plan 18: ruling claims selected by the sweep, strict selection, caches cleared, SELFKEY sub-check plants, B2/B3 self-checks Summary

CR51R2-W1 and CR51R2-W3 are fixed under R51-43 ("Fix all three (Recommended)"). CR51R2-I6 and
CR51R2-I7 are fixed under R51-44 ("Fix I4, I6, I7; accept rest (Recommended)"). The one removed
text is the rewording R51-43 names: the three string lines of RULING_CLAIM_DISCLOSURE, and with
them the packet's one disclosure line. No existing assertion or test name changed.

P0 `a570d29e06` (R51-56, after the first start at `00adfe14b7` stopped before any edit on the
3.37 s timing figure). N0 `268`.

## Commits

- `3af2f435ea` test(51-18): ruling claims selected by the sweep, a selection is a quoted
  selection line, caches cleared; disclosure reworded (R51-43, R51-44, CR51R2-W1, CR51R2-I7).
  M ledger, M packet, M `tests/test_v61_closing_packet.py`, M `tests/v61_closing_packet.py`.
- `8971e318de` test(51-18): a must-fail plant for each SELFKEY sub-check (R51-43, CR51R2-W3).
  M ledger, M `tests/test_v61_closing_packet.py`.
- `c4ba88f759` docs(51-18): self-checks beside the B2 and B3 proofs exit nonzero on any other
  output (R51-44, CR51R2-I6). A both self-checks, M ledger.

## Numstat from P0 `a570d29e06`

| added | removed | path |
|------:|--------:|------|
| 77 | 0 | `$PH/51-18-B2-SELFCHECK.py.txt` |
| 78 | 0 | `$PH/51-18-B3-SELFCHECK.py.txt` |
| 165 | 0 | `$PH/51-RED-OBSERVATIONS.md` |
| 1 | 1 | `$PH/51-REVIEW-PACKET.md` |
| 199 | 0 | `tests/test_v61_closing_packet.py` |
| 5 | 3 | `tests/v61_closing_packet.py` |

The three removed lines of `tests/v61_closing_packet.py` equal the plan's section "The one forced change"
block exactly.

## Ruling lines read

Both header-scoped `grep -cxF` checks printed `1` (R2 warns: "Fix all three (Recommended)"; R2
info: "Fix I4, I6, I7; accept rest (Recommended)").

## Claim counts

45 swept claim rows, the same 45 as `claim_bindings()`; strict split 19 selection / 10 named / 16
unbound, the 16 equal to UNBOUND_RULING_CLAIMS in order; the 11 RULING_CLAIM_RE ids are a subset.
`used_form_lines()` 58. Planted row X-9 (`accepted by the developer`): missed by
`ruling_claim_problems()` (`[]`), refused by `swept_ruling_claim_problems()` (`X-9: a ruling
claim bound to no selection line, not pinned`), `[]` with CLAIM_SWEEP_ARMED False; the stale cache
missed the planted line until `_clear_claim_caches()`.

## The new disclosure sentence

Some outcome lines carry a ruling claim that their quoted source does not tie to a selection line or to a named ruling block. The packet tests pin each such id by name, check any row whose qualifier or outcome line reads as a ruling claim, and count a selection only where a quoted line opens with the selection mark.

Packet numstat from P0 1 added, 1 removed; sha256
`88ece0a58d7b0fcc89d47e5503f6751286dc774ea470b17326da632a4dfcbef6`; 3723 lines; `render_packet()`
byte check `True` after each commit.

## RED and GREEN

- Task 1 RED (stubs), two node ids: `2 failed in 14.88s` (plant assertion at X-9; `'selection'
  == 'unbound'`). GREEN, four verify node ids: `4 passed in 49.95s`.
- Task 2 RED (scratch `p51-18-w3red.py`): `commit subject removed -> AssertionError` at test line
  1826, `store clean removed -> AssertionError` at 1843, `freeze facts removed -> AssertionError`
  at 1850, `UNPATCHED -> passed`. GREEN, two verify node ids: `2 passed in 65.64s (0:01:05)`.

## Self-checks

- B2 plain: `ok` x2, `SELF-CHECK OK`, exit 0. `--control`: one `FAIL` (the planted first line),
  `CONTROL exit 1`, exit 0.
- B3 plain: `ok` x3, `SELF-CHECK OK`, exit 0. `--control`: one `FAIL`, `CONTROL exit 1`, exit 0.

## Closing checks

Items check `PROBLEMS 0` in default, `--packet-table` and `--packet` modes; byte check `True`;
shard-3 margin 367; quiet diff `EXIT=0`; line-length test `8 passed in 7.39s` (after Task 2) and
`8 passed in 2.77s` (after Task 3). S7 holds (CLAUDE.md `0555b210...`, HEAD blob `615e609a...`,
SC4 exit 0). Porcelain 268 after each commit; 269 with this uncommitted SUMMARY.

## Packet file time T (for 51-08)

- after `3af2f435ea`: `32 passed in 391.16s (0:06:31)`
- after `8971e318de`: `33 passed in 1661.64s (0:27:41)`
- after `c4ba88f759`: `33 passed in 440.65s (0:07:20)` (the last background run; T = 440.65 s)

## Deviations (reported, not ruled on)

1. First start (P0 `00adfe14b7`): two read-only scratch measurement scripts imported the test
   module outside pytest (`tests` on sys.path, `-B`).
2. First start: `selfkey_outcome_problems()` was timed four times (9.39, 8.83, 6.70, 6.89 s)
   against the pre-registered 3.37 s; the executor stopped before any edit (R51-56 accepted the
   figure as a timing exception and resumed the same executor).
3. Task 1 RED/GREEN evidence for the disclosure: the packet was re-rendered with `write_packet()`
   through a scratch driver `p51-18-write.py` (sha256 and render-equality printed in the same run).
4. Task 1: the I7 cache clear is also made after the CLAIM_SWEEP_ARMED rebinding (in addition to
   after the ID_OUTCOMES rebinding and in `finally`); `test_a_selection_is_a_quoted_selection_line`
   rebinds no cached reader's input and clears no cache. The test also asserts `len(regex_ids) ==
   11` and `"added unseen" not in` the constant and the section separately.
5. Task 1: the B2 self-check draft was written into `$PH` during the Task 1 GREEN run, then moved
   to the scratchpad before the Task 1 commit so porcelain read N0, and copied back in Task 3.
6. Task 1/2 ledger text: numstat tab characters were rendered as "N added, M removed" (the append
   script rejects tabs); scratch append script `p51-18-append.py` (encode first, temp, replace).
7. Task 2 RED: `pytest.register_assert_rewrite` has no effect outside a pytest session, so each
   `AssertionError` first line is empty; the RED was re-run with the failing test line printed
   beneath (1826, 1843, 1850). Both runs gave the same three AssertionErrors and `UNPATCHED ->
   passed`.
8. Task 2: the whole-file run after `8971e318de` took 1661.64 s (vs 391.16 s before and 440.65 s
   after); cause not investigated.
9. Task 3: the self-checks print an extra `FAIL` line for a nonzero proof exit or a wrong line
   count (none printed in these runs); `check=False` was added to `subprocess.run` for ruff
   PLW1510; ruff was run over scratchpad copies because `.py.txt` is not linted by name.
10. Task 3: the first foreground B3 `--control` run was moved to the background by the harness at
    180 s and killed when the stream watchdog stopped the executor (the stall); the orchestrator
    resumed the same executor; the control was re-run in the background with the result above.
11. Task 3: the quiet diff used P0 `a570d29e06`; closing checks ran in one background chain.
12. Task 3: a whole-file run and a second line-length run were made after the Task 3 commit, as
    the resume message asked.
13. A stray `./.venv/Scripts/python.exe -B -` with empty stdin was run once from the scratchpad
    command line during Task 1 (no effect).

## Residual for review round 3

The `named` binding still accepts any R44-R51 ruling id whose block holds a selection line, related
to the claim or not (CR51R2-W1's second bullet, which R51-43's option does not name).

## Self-Check: PASSED

Files and commits verified present (`3af2f435ea`, `8971e318de`, `c4ba88f759`).
