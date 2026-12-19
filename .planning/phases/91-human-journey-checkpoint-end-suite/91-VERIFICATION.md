---
phase: 91-human-journey-checkpoint-end-suite
verified: 2026-12-19T04:15:29Z
status: passed
score: 9/9 must-haves verified
overrides_applied: 0
---

# Phase 91: Human Journey Checkpoint & End Suite Verification Report

**Phase Goal:** The developer walks the full browser journey at a blocking `checkpoint:human-verify`; then one
governed six-shard suite runs at a frozen commit against the v7.2 end-suite baseline (Q7, Q8).
**Requirements:** RCEND-01, RCEND-02
**Verified:** 2026-12-19T04:15:29Z
**Status:** passed
**Re-verification:** No. This is the first verification; no earlier 91-VERIFICATION.md existed.

Method: every value below was recomputed or read in this verifier's own process from
`/c/temp/standars/hayes-verify` with `./.venv/Scripts/python.exe`. No pytest process, shard or suite was started.
The porcelain count was 266 before the checks and 266 after the rehearsal; this report is the only file written.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC 1 / RCEND-01: the checkpoint record holds the developer's verbatim ruling on Journey, Accessibility and Usability. No part is agent-authored or auto-approved, and a partial ruling closes only what it names. | VERIFIED | `91-CHECKPOINT-RULINGS.md` (commits 2379a4de2d and 00a3aabfbf, each touching that one file). JCHECK `--check-record PH/91-CHECKPOINT-RULINGS.md --packet PH/91-JOURNEY-PACKET.md --require-closed` printed `CLOSED 3/3`, `LATEST_WALKED d3507359ea…`, `PROBLEMS 0`, exit 0. I matched the session transcript `cc627069-….jsonl` against the record. Each selection is a main-session (`isSidechain false`) AskUserQuestion tool_result, and each is quoted exactly: Browser "Typed below" x2, Journey "We faied at S01" then "Fail-fix", Accessibility "Fail-fix", Usability "Pass", then after 91-08 Journey "Pass" and Accessibility "Pass". The browser line "Microsoft Edge Version 159.0.4402.55 (Official build) (64-bit)" is a `queued_command` the developer typed (20:50:17Z), as the record's preamble discloses. Journey and Accessibility were re-asked only after the Fail-fix gap plan 91-08 (D91-09). Usability's first Pass stands. |
| 2 | SC 2: the pre-registration was committed alone before the suite ran. | VERIFIED | `git show --name-only 641da05b57` lists only `91-PREREG.json`. That commit is FROZEN1 (ct 1797631329), and the run record's `PASSSTART pass-1 1797631525` comes later. `git diff --quiet 641da05b57 HEAD -- 91-PREREG.json` exits 0, so the file has not changed since the freeze. |
| 3 | SC 2 / RCEND-02: classification shows no unregistered red against the v7.2 baseline (`FINDINGS 0`, FROZEN_R 3186ef00ca). | VERIFIED | I re-ran the classification myself (`--classify --prereg PH/91-PREREG.json --pass-dir C:/temp/v80-p91/run/effective --baseline …/86-WREG-END.txt --run-rulings PH/91-RUN-RULINGS.md`). It exited 0 and ended `COUNTS PRE 9 … RULED 3 nodes 10408` / `FINDINGS 0`. The output is 68 lines and matches `91-CLASS-END.txt` line for line; the files differ only in CRLF endings. The baseline's sha256 is 2de8b7ee…af3f, which equals `BASELINE_SHA256` in CHECK91 and the prereg baseline entry. Its header names FROZEN_R 3186ef00ca5850b5860209b93cc062669b599447 as pass 2, and 86-CLASS-END.txt ends `FINDINGS 0`. There are 12 FAILED nodes in the effective outputs: 9 PRE and 3 RULED, by developer rulings R91-E01..E03. |
| 4 | One governed six-shard suite ran at a frozen commit, with the D79/D86 mechanics. | VERIFIED | The effective outputs' sha256 values (six of six) match the run record's table and `EFFECTIVE` lines. Collect: whole 10408, and the shards 1194/1272/2290/2401/1247/2004 equal the FROZEN1 `tests/suite_shards.json` (unsharded 10408). Every shard ran under 3600 s (max 2443.32), so there was no pass 2. Store legs: shard 1 is the store-leg shard at FROZEN1, and its output holds exactly 3 of the three PASSED `test_demo5_real_render` lines. There are 0 ERROR lines. Shard 6 took 1954.26 s (D91-12). |
| 5 | D91-16: the walked code is the frozen code. | VERIFIED | `git diff --quiet d3507359ea 641da05b57 -- 'src/hayes_verify/demo6_console*.py'` exits 0. Wider still: `git diff --name-only d3507359ea 641da05b57` lists only `.planning/` paths and `tests/suite_shards.json` (the R91-P02 count fix), so nothing under `src/` changed between walk and freeze. `git diff --name-only 641da05b57 HEAD -- src scripts tests` is empty. d3507359ea and 48f6291308 are both in `git log 641da05b57`. |
| 6 | D91-02/05: the packet describes pages that exist (socketless rehearsal). | VERIFIED | JCHECK `--rehearse PH/91-JOURNEY-PACKET.md` (TemporaryDirectory, no socket) printed every step OK through `STEP RF4 OK`, then `NEG_REHEARSE_FIRES` and `REHEARSAL_OK`, exit 0. JCHECK `--self-test` printed `SELF-TEST 51/51`, exit 0. |
| 7 | CHECK91 is the committed gate, and its post-freeze change is the one ruled under R91-E04. | VERIFIED | CHECK91 `--self-test` printed `SELF-TEST 163/163`, exit 0. Its sha256 is f5e73f45…ff50, matching the run record's C91C. `git diff --quiet c8816794d7 HEAD -- 91-PREREG-CHECK.py.txt` exits 0. c8816794d7 touches that one file. `git diff e1689213c8 c8816794d7` is +36/-1: one rule-body line at :842 (`finds.append(...)` becomes `red_case(...)`), a three-line header comment and six self-test cases. No other rule body changed. |
| 8 | The node record 91-WREG-END.txt is consistent with the counted outputs. | VERIFIED | Its status tally is 12 FAILED, 10395 PASSED and 1 SKIPPED, which sums to 10408. The FAILED set equals the 12 `FAILED` lines grepped from the effective outputs. All 12 nodes are baseline nodes: 11 were FAILED in 86-WREG-END, and the crash-matrix node was PASSED there, which is why it was the unregistered red R91-E03. No new node failed. |
| 9 | Every ruling the phase relies on is the developer's own, quoted exactly and relayed by the orchestrator's own AskUserQuestion. | VERIFIED | I matched the transcripts to the records. In `cc627069`: R91-F01 "Fix, replacing the :1040 self-link assertion with its negation" and R91-C01 "Extend checker, RED first". In `15365fad`: R91-P01 "Same route as R86-P2-Q2A", R91-C04 "Re-point the five fixture lines", R91-P02 "Correct the manifest counts first", R91-E01/E02/E03 "Accept" x3, and R91-E04 "Extend CHECK91, RED first". All are main-session tool_results, and each matches its record's Selection line. Each ruling record was committed alone (one path per commit: 42547d1ee5, a962f4f0d5, f1ff08337c, 4ad6696bdd, bb774c505d, 605bc5027c, a24340c2ad). |

**Score:** 9/9 truths verified

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `91-CHECKPOINT-RULINGS.md` | VERIFIED | `CLOSED 3/3`, `PROBLEMS 0`; matches the transcript |
| `91-JOURNEY-PACKET.md` + `91-JOURNEY-CHECK.py.txt` | VERIFIED | `REHEARSAL_OK`, `SELF-TEST 51/51` |
| `91-PREREG.json` | VERIFIED | committed alone as FROZEN1 and unchanged since |
| `91-PREREG-CHECK.py.txt` (CHECK91) | VERIFIED | 163/163; sha256 equals C91C |
| `91-RUN-RULINGS.md` | VERIFIED | 3 Accepts, the developer's own |
| `91-RUN-RECORD.md` | VERIFIED | its hashes, counts and seconds match the scratch outputs |
| `91-CLASS-END.txt` | VERIFIED | my recompute matches it line for line |
| `91-WREG-END.txt` | VERIFIED | 10408 nodes, 12 FAILED, all accounted for |
| `src/hayes_verify/demo6_console_server.py` `post_origin_allowed` (91-08) | VERIFIED | A single `Origin: null` counts as absent, so the `Sec-Fetch-Site: same-origin` rule decides. A foreign Origin still decides alone. |
| 91-01 fix tests (CR90-IN-05/06/09, CR90G-IN-01/02/03, CR90G2-IN-01) | VERIFIED | named tests exist in `tests/test_demo6_console_*.py`; none is in the FAILED set |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| walked commit d3507359ea | FROZEN1 641da05b57 | empty console src diff (D91-16) | WIRED (exit 0) |
| 91-RUN-RULINGS.md | CLASS83 RULED lines | `--run-rulings` in classify | WIRED (R91-E01/E02/E03 appear as `## R91-E0n`) |
| 86-WREG-END.txt | CHECK91 baseline | `BASELINE_SHA256` pin | WIRED (2de8b7ee…) |
| CHECKPOINT-RULINGS walked sha | JCHECK `LATEST_WALKED` | `--check-record` | WIRED |

### Behavioral Spot-Checks / Probe Execution

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| D91-16 | `git diff --quiet d3507359ea 641da05b57 -- 'src/hayes_verify/demo6_console*.py'` | exit 0 | PASS |
| Classification | CHECK91 `--classify …` (argv as in the method note) | `FINDINGS 0`, exit 0, equal to 91-CLASS-END.txt (CRLF only) | PASS |
| CHECK91 self-test | `91-PREREG-CHECK.py.txt --self-test` | `SELF-TEST 163/163`, exit 0 | PASS |
| JCHECK self-test | `91-JOURNEY-CHECK.py.txt --self-test` | `SELF-TEST 51/51`, exit 0 | PASS |
| JCHECK record gate (91-07 argv) | `--check-record PH/91-CHECKPOINT-RULINGS.md --packet PH/91-JOURNEY-PACKET.md --require-closed` | `CLOSED 3/3`, `PROBLEMS 0`, exit 0 | PASS |
| Rehearsal | `91-JOURNEY-CHECK.py.txt --rehearse PH/91-JOURNEY-PACKET.md` | `REHEARSAL_OK`, exit 0 | PASS |
| Effective outputs | `sha256sum C:/temp/v80-p91/run/effective/*` | 6/6 equal the run record | PASS |

### Requirements Coverage

| Requirement | Description | Status | Evidence |
|-------------|-------------|--------|----------|
| RCEND-01 | The developer performs the browser-journey, accessibility and usability checkpoint; it is never auto-approved | SATISFIED | Truths 1, 6 and 9 |
| RCEND-02 | One governed six-shard suite at a frozen commit against the v7.2 baseline, with no unregistered red | SATISFIED | Truths 2, 3, 4, 5, 7 and 8 |

No orphaned requirements: REQUIREMENTS.md maps only RCEND-01/02 to Phase 91. Both boxes stay unticked, for the
by-hand close.

### Anti-Patterns Found

None blocking. There are no `TBD`, `FIXME` or `XXX` markers in `src/hayes_verify/demo6_console*.py` or
`tests/test_demo6_console*.py`.

### Disclosures (facts, not hidden failures)

1. **CHECK91 edited after FROZEN1.** The developer ruled R91-E04 "Extend CHECK91, RED first". Gap plan 91-09
   produced C91C c8816794d7 with `SELF-TEST 163/163`. FROZEN1 carries e1689213c8's CHECK91 bytes, under which
   class-1-2 read `FINDINGS 2`. The final `FINDINGS 0` is CHECK91 at c8816794d7 classifying the same effective
   outputs.
2. **Review findings carried to the v8.0 close:** CR91-WR-01/02 and CR91-IN-01..05 (91-REVIEW.md), CR91C-WR-01..03
   and CR91C-IN-01..05 (91-REVIEW-CHECK91.md), and CR91R-WR-01/02 and CR91R-IN-01..05 (91-REVIEW-CHECK91-R2.md).
   All three reviews report Critical 0.
3. **There was no pass 2.** Every shard ran under 3600 s, and no late fix re-ran a shard.
4. **R91-E03 accepts a real regression.** `tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals`
   passed in v7.2 and fails now, because `demo6_console.py` imports `run_service_entry` (88-02, 8a233fc8b7) and the
   pin `TRACKED_SRC_ENTRY_REACH` is empty. The agent leaned towards Fix; the developer selected "Accept". The red
   stays in the tree as RULED, not fixed. This is worth naming at the v8.0 close.
5. **Usability was ruled on the first walk only.** R91-W05 "Pass" was given at 48f6291308, after only S00-S01 had
   been walked (the question body said so). Under D91-09 that Pass stands and was not re-asked after the full
   re-walk at d3507359ea. This is the developer's ruling and is recorded as given.
6. **91-08 was not code-reviewed.** 91-08 changed `post_origin_allowed` in `demo6_console_server.py` (15f80457d7)
   after the single 91-01 review round (91-REVIEW.md, 18:31Z). D91-13 required a review only for the fix plan, so
   no rule was broken. Still, the one security-relevant src change made after the review has had no review. It is
   advisory for the v8.0 close.
7. **R91-P02 corrected the manifest.** `tests/suite_shards.json` changed in 7a31b7d113 between the walk and the
   freeze (shard 6 1984 -> 2004, unsharded 10388 -> 10408). That fixes a counting error carried from Phase 87; no
   src file changed.
8. **91-VALIDATION.md is modified, not committed.** It is one of the 266 porcelain entries, and I did not touch it.

### Human Verification Required

None outstanding. The phase's human checkpoint (RCEND-01) has been performed and recorded by the developer (truth 1).

### Gaps Summary

No gaps. Both roadmap success criteria and both requirements hold on recomputed values. The classification, the
self-tests, the record gate, the rehearsal and D91-16 all reproduce in this verifier's own process. Every ruling
traces to a main-session AskUserQuestion tool_result that matches its record exactly.

---

_Verified: 2026-12-19T04:15:29Z_
_Verifier: Claude (gsd-verifier)_
