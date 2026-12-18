---
phase: 91-human-journey-checkpoint-end-suite
plan: 02
subsystem: planning / human journey checkpoint (DEMO-6 Review Console)
tags: [journey-packet, socketless-rehearsal, record-checker, RCEND-01]
requires: [91-01]
provides: [91-JOURNEY-PACKET.md, 91-JOURNEY-CHECK.py.txt]
affects: [91-03]
tech-stack:
  added: []
  patterns: ["in-process handler rehearsal over the packet's own table", "fake git seam self-test, RED first"]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-PACKET.md
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt
  modified: []
requirements-completed: []
requirements-contributed: [RCEND-01]
key-decisions:
  - "Refusal set RF1-RF4: Start without approval (409), malformed run id (404), unknown control id (404), no cookie in a private window (403) -- agent pick (not a ruling)"
  - "Browser is a fact prompt asked first, not a fourth ruling question (Open Q3) -- agent pick (not a ruling)"
metrics:
  duration: "about 25 min"
  completed: 2026-12-18
---

# Phase 91 Plan 02: Journey packet and socketless rehearsal/record check Summary

The developer's walk script for the eight console screens (S00-S13) and four coded refusals (RF1-RF4),
committed together and alone with `91-JOURNEY-CHECK.py.txt`. The checker drives every step through the
in-process handler (no socket, a temporary workspace), with a negative control that fires. It also judges
the future sitting record over a fake git seam, and that side was built RED first.

## Commits

| Commit | What |
|--------|------|
| `8e0a71c081422a73438cc60cdca17743dc8f902e` (C91K) | packet + checker, name-status exactly two `A` lines |
| (this commit) | this SUMMARY, alone |

- `91-JOURNEY-PACKET.md` sha256 `0c88a8085efbef8d1fec534bf1664e62322e694b0bfd402528f9b8f0b7df7cd3`
- `91-JOURNEY-CHECK.py.txt` sha256 `fe848e6e70a16326fa693638fcb4c1119dcc10ed07955e9d38ec134475aec242`
- CSRC (`**Console source commit:**`) `4d17f8077e7ae84cd5cf7f1f4b2f8b95f4904eaa` (the 91-01 fix commit)
- R91-F01 option: `a` (selection "Fix, replacing the :1040 self-link assertion with its negation"); packet line
  `**CR90G-IN-01:** fixed under R91-F01`
- Plan sha256 checked at dispatch: `c8cb92c6...898daa9`. Step 0: `STEP0 OK` (N0 266, PROC 0, WS_ABSENT 1, NOPACKET 1).

## Evidence (under `C:/temp/v80-p91/plan`, files `91-02-*`)

- RED self-test (`91-02-selftest-red.txt`): `EXIT=1`, `SELF-TEST 1/35`, 34 `FAIL` lines, 0 Traceback/SyntaxError/NameError.
  The record rules were one stub that returned no problems and `CLOSED 0/3`. Only the interpreter-guard case passed.
- GREEN self-test (`91-02-selftest.txt`): `EXIT=0`, `SELF-TEST 35/35`. After the packet-side cases: `SELF-TEST 45/45`.
- `--check-packet`: `PACKET_EXIT=0`, `PROBLEMS 0`.
- `--rehearse` lines, verbatim:

```
IMPORT_ROOT_OK
STEP S00 OK
STEP S01 OK
STEP S02 OK
STEP S03 OK
STEP S04 OK
STEP S05 OK
STEP S06 OK
STEP S06v OK
STEP S07 OK
STEP S08 OK
STEP S09 OK
STEP S10 OK
STEP S11 OK
STEP S12 OK
STEP S13 OK
STEP RF1a OK
STEP RF1b OK
STEP RF1 OK
STEP RF2 OK
STEP RF3 OK
STEP RF4 OK
NEG_REHEARSE_FIRES
REHEARSAL_OK
```

- Task 2 verify: S-row count 14, RF-row count 4, marker 1, launch line 1, Keyboard 15, Contrast 15, non-ASCII
  lines 0, `WS_PRESENT=1`, porcelain 268.
- At C91K (`91-02-post-*`): `check-packet EXIT=0 PROBLEMS 0`, `rehearse EXIT=0 REHEARSAL_OK`,
  `self-test EXIT=0 SELF-TEST 45/45`. Credential sweep (`91-02-keysweep.*`): `EXIT=0`, `1 passed in 29.29s`.

## Refusal set (why kept or dropped)

- Kept: RF1 Start without an approval -> 409 `CONSOLE_APPROVAL_MISSING`. A second review is created
  (rows RF1a/RF1b) so the main run is untouched.
- Kept: RF2 `/runs/SVC-xyz` -> 404 `CONSOLE_ROUTE_UNKNOWN`. This is the malformed-id case and is reachable from the address bar.
- Kept: RF3 `/runs/{run}/controls/EMS-CTRL-999` -> 404 `CONSOLE_CONTROL_UNKNOWN`. Before driving it, the rehearsal
  asserts that EMS-CTRL-999 is not among the S09 control links.
- Kept: RF4 `GET /` with no cookie, from a private window -> 403 `CONSOLE_TOKEN_REFUSED`. It replaces the
  foreign-Host case, as D91-03 allows.
- Dropped: a bad target shape and an approver with a control character. Each answers 422 with a field error and
  never shows the coded-refusal page on the walked path. The foreign Host header was dropped because a browser
  cannot send it.

## Agent picks

- Workspace `C:/temp/v80-p91/workspace` (D91-01's example path) -- agent pick (not a ruling).
- The refusal set RF1-RF4 above -- agent pick (not a ruling).
- Browser as a fact prompt asked first through its own AskUserQuestion, not a fourth ruling question (research
  Open Q3) -- agent pick (not a ruling).
- The packet names CSRC, not a walked sha, because it cannot name its own commit. The walked commit goes in the
  sitting record and `--check-record` ties it to CSRC -- agent pick (not a ruling).
- The checker is a `.py.txt` in the phase directory (the Ph 86 precedent), outside `scripts/` and the lint gate --
  agent pick (not a ruling).
- Suggested placeholder target `https://github.com/example/placeholder` and commit
  `0123456789abcdef0123456789abcdef01234567` -- agent pick (not a ruling).
- The rehearsal table has three extra rows that are not steps: S06v (the Authorization reload after Approve; it
  carries the "Approved at, no approve form" check) and RF1a/RF1b (the RF1 setup). These rows are outside the
  `^STEP (S0[0-9]|S1[0-3]) OK$` and `^STEP RF[1-4] OK$` counts -- agent pick (not a ruling).
- Expect grammar: the plan's body substring and `header:<Name>: <substring>`, plus two additions, `header=<Name>:
  <exact>` and `not:<substring>`. Items are backticked, so a `;` can sit inside an item (for example
  `text/markdown; charset=utf-8`) -- agent pick (not a ruling).
- Record credential rule: a run of 40 or more base64url characters is refused unless it is a sha shape (either
  case; case is judged by the walked-commit rule) or a console run id `SVC-<64 hex>`. A developer note that quotes
  the run id is therefore not refused -- agent pick (not a ruling).
- Record rules added beyond the plan's list: the first section is Browser; a repeated question carries the
  re-ask suffix and its first ask does not; the record's `**Packet:** ... at <sha>` equals the packet's add commit;
  the packet's bytes equal its add-commit blob; re-walk commits are later than the previous walked commit --
  agent pick (not a ruling).

## Deviations from Plan

None that change a rule. The additions are listed under Agent picks. The checker was linted read-only through ruff's stdin
(`All checks passed!`, two intentional `BLE001` noqa). Ruff `--fix` was not used.

The rehearsal did not reach CR91-WR-01: no scripted step plants an approver file.

## Known Stubs

None.

## For the walk (91-03)

- Packet: `.planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-PACKET.md` at C91K `8e0a71c081`.
- Launch line, for the developer's own PowerShell window (after `cd C:\temp\standars\hayes-verify`):
  `.venv\Scripts\python.exe -m hayes_verify.demo6_console_server --workspace C:/temp/v80-p91/workspace`;
  stop with Ctrl+C (`console stopped`) before the freeze.
- Record check: `./.venv/Scripts/python.exe -B <PH>/91-JOURNEY-CHECK.py.txt --check-record <record> --packet
  <PH>/91-JOURNEY-PACKET.md [--require-closed] [--uncommitted]`.

## Self-Check: PASSED

- FOUND: 91-JOURNEY-PACKET.md, 91-JOURNEY-CHECK.py.txt (in C91K `8e0a71c081`, name-status two `A` lines).
- FOUND: commit `8e0a71c081422a73438cc60cdca17743dc8f902e`; walk workspace absent; STATE.md unchanged.
