---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-10T00:00:00Z
round: 7
base: 3110d5ec08
head: d245c6a8bd
depth: deep
files_reviewed: 7
files_reviewed_list:
  - tests/v61_closing_gate.py
  - tests/test_v61_closing_gate.py
  - tests/test_v61_closing_packet.py
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-20-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-21-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-22-REHEARSAL.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
findings:
  critical: 0
  warning: 1
  info: 4
  total: 5
status: issues_found
---

# Phase 51: Code Review Report (round 7)

**Reviewed:** 2026-11-10. The diff is 3110d5ec08..d245c6a8bd (gap plan 51-22: a353d7d0ed,
6e09c36734, d245c6a8bd), limited to the seven files the dispatch names. The git-diff fallback was
not used. For these paths, the working tree and HEAD (e6863d1264) hold the same bytes as
d245c6a8bd: `git diff --stat d245c6a8bd HEAD` is empty and porcelain is clean on them.
**Depth:** deep
**Files Reviewed:** 7
**Status:** issues_found (0 Critical)

Every probe ran through `./.venv/Scripts/python.exe`, from a file in the session scratchpad named
with an `r7-` prefix, with only one repository Python process at a time. Plants were built as text
and served through rebound readers. Each rebinding was an in-memory `pytest.MonkeyPatch`, undone in
`finally`, and each probe's last line shows the real state restored. No tracked file was edited,
and nothing in the repository was written except this report. No denial occurred.

## Summary

**No Critical.** The record-pin mechanism is gone completely, so the fail-open class behind
CR51R5-C1 and CR51R6-C1 is gone too. This covers `SKELETON_BLOB_IDS`, `SKELETON_PIN_ARMED`,
`skeleton_blob_id`, the clause in `record_touched_in_history`, and the 51-20 and 51-21 pin tests,
helpers and flags:
- `record_touched_in_history` now counts every blob that is not byte-for-byte today's skeleton.
  No exemption is left.
- A tree-wide grep over `tests`, `src`, `scripts` and `$PH/*.py.txt` for every removed name finds
  only the three kept historical comment lines, each followed by an R51-76 correction. It also
  finds 51-19's own `EXPECTED_SIM_LINE` and an unrelated `_G3_C1_TEST_REF`.
- Ruff is clean on the three code files.
- The gate file plus the three heading tests gave `41 passed in 80.05s`.
- The packet is byte-equal to `render_packet()`.
- Under a re-rendered skeleton, the gate fails closed at gate level, not only at the two
  predicates.

**One Warning (CR51R7-W1).** CR51R6-W1 is closed for its nine named joiners. The class is narrowed
but not closed. The new rule checks only the text before the first `(`, ` -- ` or `, header`.
Anything after that point goes unchecked, and that point is exactly where this repository's real
multi-id headings put the second id (`## R48-08, header "Guard" and R48-09, header "Pre-check"`).
Swap that `and` for `&`, `;` or `/`, or move the second id after ` -- ` or into `( )`, and the
heading opens as the first id's own block again. The sibling's claim then binds `named`. This is
not reachable at HEAD.

**Four Info items:**
- the ` -- ` end token is not load-bearing;
- the lost-block trap of CR51R6-I2 now covers more heading forms (it fails closed);
- id spellings the regex does not recognise slip through;
- two rehearsal legs only show that nothing changed, and on their own they cannot fail.

**After the ruling.** No new assertion is red by construction after the 51-11 ruling commit, or
after the rulings file grows by the forms the orchestrator files. The trace is under Answers.

## Closure of round 6's findings

| R6 finding | Status | Evidence |
|---|---|---|
| CR51R6-C1 (a pinned MALFORMED ruled form passes the pin check) | **Superseded and closed by removal (R51-76)** | No pin is left to exempt a blob. `record_touched_in_history` (`tests/v61_closing_gate.py:2034-2049`) returns True for any non-skeleton blob, and `record_ruled_in_history` counts it while `TOUCHED_HISTORY_RULED_ARMED` (`:2019`). The removed-name grep is clean. `_record_blob_pin_problems` (51-17) is a different mechanism and was correctly kept. |
| CR51R6-W1 (non-`,`/`and` joiners open as the first id's block) | **Closed for the nine named forms; the class remains, narrowed (CR51R7-W1)** | The probe gives `prefix True`, refused, for every planted joiner. Forms whose second id comes after `(`, ` -- ` or `, header` still open, and their sibling claims bind `named` (`r7-prefix.txt`). |
| CR51R6-I1 (quote exclusion and `other != rid` in `names_second_ruling_id` not load-bearing) | **Accepted (R51-75); unchanged** | The new R51-917 and `R51-75, R51-75` cases test `prefix_names_other_ruling_id`, not `names_second_ruling_id`. The new predicate's own `other != rid` is load-bearing through the `## R51-75, R51-75` case. |
| CR51R6-I2 (a single-id heading citing another id loses its block; fails closed) | **Accepted (R51-75); widened** | See CR51R7-I2. |
| CR51R6-I3 (ambiguous I2 comment; stale pin docstring and problem text) | **Closed** | The stale `skeleton_pin_problems` docstring and the `PINNED_RULED_PROBLEM` text were removed with their code. The ambiguous "it" now carries an R51-76 correction that defines it (`tests/v61_closing_gate.py:2039-2040`). |
| CR51R6-I4 (rehearsal GROWN/LOST lines fragile against future rulings) | **Accepted (R51-75); still applies to 51-20/51-21** | The 51-22 rehearsal moved to R51-997/R51-998, out of reach. The trimmed 51-21 rehearsal still uses R51-97/R51-98, and 51-20 still uses R51-59. |

## Warnings

### CR51R7-W1: The prefix rule checks only the text before the first `(`, ` -- ` or `, header`; a second id placed after that point still opens the first id's block

**File:** `tests/test_v61_closing_packet.py:2479` (`HEADING_PREFIX_END_RE`), `:2486-2494`
(`prefix_names_other_ruling_id`), `:1935-1942` (the clause), `:2555-2564` (the plant joiners)

**Issue.** The test header calls the rule "an allowlist, not a separator list". It allowlists only
the prefix. The three end tokens form a list, and the text after them goes unchecked. That suffix is
where this repository's real multi-id headings carry the second id:
`48-RULINGS-EXECUTE.md:34` is `## R48-08, header "Guard" and R48-09, header "Pre-check" (...)`.
Only the `and` in that heading is caught, by 51-21's LIST rule.

Probe `r7-prefix.py` shows each of the forms below as `opens_own True, second False, prefix False`.
Each therefore opens as R51-75's block:
- `## R51-75, header "a" & R51-76, header "b"` (also with `;` and `/`)
- `## R51-75 -- R51-76`, and `## R51-75 -- R51-76 (pair)`
- `## R51-75 (with R51-76)`, and `## R51-75 (one call) & R51-76`

The probe then planted three of these forms as `##` pairs, each with `### <first>` and
`### <second>` sub-blocks, in the same way as the 51-22 test. In every case the sibling's claim,
cited through the first id, read `named`, and the first id's block list began with the `##` line.
That is CR51R5-W1's failure in a third spelling.

T-51-268 is a `mitigate` row for "a sibling-only id bound `named` through the first id of a multi-id
heading", and it names this test. The test plants only joiners placed before the end tokens (nine
pairs, the last being `& ..., header "pair"`). The fixture is shaped to fit the check.

The 51-22 rehearsal's `PREFIX changed [] lost []` and 51-21's LOST survey both show that no real
heading takes these forms today. The orchestrator files only `## R51-NN, header "..."` and range
headings, so the defect is not reachable now. I grade it Warning, as R6 graded the same class.

**Fix (additive, under its own flag).** Two parts. The first closes every textual form; the second
also closes the parenthesised one.
1. Read the whole heading, not a prefix. Remove quoted spans and parenthesised spans (repeated
   until nothing changes), then refuse when any other whole ruling id remains. Probe `r7-fix.py`
   measured this in memory and did not apply it:
   - the five residual unit forms give True, except `(with R51-76)`, which is exempt by design;
   - the real-tree survey over all 315 ids gives `changed [] lost []`;
   - the 51-22 test and the 51-21 W1 test both pass with the candidate in place.

   ```python
   def prefix_names_other_ruling_id(line: str, rid: str) -> bool:  # candidate body
       if not opens_own_ruling_heading(line, rid):
           return False
       rest = re.sub(r'"[^"]*"', "", line)
       previous = None
       while previous != rest:
           previous, rest = rest, re.sub(r"\([^()]*\)", "", rest)
       return any(other != rid for other in WHOLE_RULING_ID_RE.findall(rest))
   ```
2. A structural rule: a `## ` block for `rid` also ends at the first `### ` line for which
   `opens_own_ruling_heading(line, other)` holds for some `other != rid`. A sibling's sub-block then
   never sits inside `rid`'s block, whatever the `##` heading says.

Plant `, header "a" & R.., header "b"`, ` -- R..` and `(with R..)` pairs, with a leg where the flag
is False. Under the rule-(c) precedent, prefer part 2: it does not depend on how a heading is
spelled.

## Info

### CR51R7-I1: The ` -- ` alternative of `HEADING_PREFIX_END_RE` is not load-bearing

**File:** `tests/test_v61_closing_packet.py:2479`. Probe `r7-mut.py` swapped each alternative out in
memory and ran the 51-22 test against each mutant:
- with ` -- ` removed, the test PASSED;
- with `(` removed, it FAILED at 2533;
- with `, header` removed, it FAILED at 2533.

The only ` -- ` case is R51-05, and its other id sits after `(`, so the `(` alternative already
ends that prefix. The one real heading with an id between ` -- ` and `(` is R27-03, in
`27-CLOSE-RULINGS.md`. `{NN}-RULINGS-*.md` does not match that filename, so it is never read.
**Fix:** add `("## R51-75 -- after R51-72", "R51-75")`, expecting False.

### CR51R7-I2: The lost-block trap of CR51R6-I2 now covers any other id before `(` (fails closed)

**File:** `tests/test_v61_closing_packet.py:2486-2494`. Before 51-22, only a citation after `,` or
`and` lost a heading its block. Now these headings are refused too, with no `(` before the cited
id:
- `## R51-80, amends R51-76`
- `## R51-80 — follows R51-79`, with an em dash
- `## R51-80, code review round 7 dispositions after R51-79 (agent pick)`

If such a heading has no `### R51-80` sub-block, R51-80 loses every block. A claim citing it becomes
`unbound`, and `related_ruling_claim_problems` goes red. This fails closed. No packet claim cites a
future ruling, so nothing goes red at the 51-11 ruling commit. The usual ledger form
(`## R51-NN, <text> (agent pick ...)` or `, header "..."`) is unaffected.
**Fix:** none needed. Before 51-11's D51-06 append, keep every cross-reference inside `( )` or
after `, header`.

### CR51R7-I3: Ids the regex does not recognise slip past the prefix rule

**File:** `tests/test_v61_closing_packet.py:2480-2482`. These forms all open:
- `## R51-75 & r51-76`
- `## R51-75 & R51‑76`, with U+2011
- `## R51-99 & R51-1000`

`WHOLE_RULING_ID_RE` is ASCII and uppercase only, and allows 2-3 digits. Since `_ruling_blocks`
uses the same id grammar, these are not real ruling ids either. The risk is authoring only.
**Fix:** none needed. If hardened, match `[Rr][0-9]{2}[-\u2010-\u2015][0-9]+`.

### CR51R7-I4: Two 51-22 rehearsal legs only show that nothing changed, and on their own they cannot fail

**File:** `51-22-REHEARSAL.py.txt:181-183, 196-216`.
- The PREFIX line `changed [] lost []` would print the same with the clause deleted.
- The RULED leg reads the record as PERFORMED, but none of the three packet tests it runs reads
  the record.

Neither leg is wrong: each proves exactly the non-interference it claims. The proof that the clause
is live rests on the HEAD test and on the GROWN line:
- armed: `own ['### R51-997, header "rehearsal one"']` and `pair unbound`;
- disarmed: `coarse 2` and `loose named`.

All of these are in the pass condition. The pass condition itself is sound:
- six results (HEAD 1, RULED 2, GROWN 3), all `passed`;
- the five lines compared exactly;
- any non-assertion exception crashes the run with exit 1, never `OK`.

**Fix:** none needed. When citing the rehearsal as evidence, cite GROWN for liveness and PREFIX
for "no real heading changed".

## Answers to the dispatch's questions

1. **Task 1.**
   - **Wrong ruling:** a heading can still open the wrong ruling's block, through the suffix and
     parenthesised forms (CR51R7-W1). It is not reachable at HEAD.
   - **Right ruling:** a heading can fail to open for the right ruling, through any other id before
     `(` (CR51R7-I2). This fails closed.
   - **Allowlist or denylist:** an allowlist over the prefix, but the prefix's end is a token list.
   - **After the ruling:** no new assertion goes red after 51-11's record commit. The new test reads
     rulings files and `p.ID_OUTCOMES` quotes only, never `$REC`. `keep` names only R43, R45, R48
     and R50 ids, in closed phases. R51-05 is compared on its first line only. The 19/8/18 split is
     already pinned at `:2026`, `:2205` and `:2365`, so this is no new exposure. A grown rulings file
     with `## R51-NN, header "..."` headings changes none of these.
2. **Task 2.**
   - **Dangling references:** none. The removed-name grep is clean, ruff passes (F821/F401), and the
     gate file runs 38 tests and passes.
   - **Fail-open path:** none survives in the record path. `hashlib` is still used at `:1559`.
   - **Stale comments:** the two stale comments outside the removed blocks, at
     `tests/v61_closing_gate.py:2010-2011` and `:2037-2038`, and the two rehearsal docstrings each
     carry an R51-76 correction. A grep of `pin`, `51-20` and `SKELETON` over the code files finds no
     other stale text.
   - **Append-only files:** `51-RED-OBSERVATIONS.md` (168/0) and `51-RULINGS-EXECUTE.md` (20/0) were
     only appended to.
3. **Rehearsals.**
   - **51-20 (3 results):** HEAD, RULED and GROWN of the W2 test.
   - **51-21 (4 results):** HEAD, RULED, GROWN W1, and GROWN W2.
   - **51-22 (6 results):** each count equals the legs that remain.
   - **Comparisons:** every expected line is compared exactly, and no leg can print OK without
     running.
   - **Vacuity:** see CR51R7-I4 for the two legs that only show nothing changed.
   - **LIMIT:** the probe confirmed that the gate's refusal is real. Re-rendered, the record reads
     `committed_ruling_problems() == ['record: ruled, but no freeze commit F is read from the
     committed records']`, and at HEAD it reads `[]`.
4. **`tests/test_v61_closing_packet.py`.** The additions are correct.
   - **Load-bearing:** the flag leg is load-bearing, since armed and disarmed bindings differ on all
     nine pairs. The `not names_second_ruling_id` guard is load-bearing through 51-21's W1 test,
     which disarms SOLE and expects the LIST headings to open.
   - **Restoration:** `finally` undoes both rebindings and clears the caches, and the closing
     assert checks the flag.
   - **Red by construction after the ruling:** no test is.

## Verification at d245c6a8bd (= HEAD for these paths)

- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v61_closing_gate.py`,
  plus the three heading nodes of the packet file (51-20 W2, 51-21 W1, 51-22): `41 passed in
  80.05s`. It ran in the background, and the result was read from pytest's own line.
- Probe `r7-mut.py`:
  - `RENDER equal_to_d245 True 293353 293353` and `FILE equal_to_d245 True`;
  - the 101 changed packet lines are exactly the gate-blob citation swaps, `0fd8a9e43c` ->
    `ec4ed8f081`, and `ec4ed8f081` is `git rev-parse d245c6a8bd:tests/v61_closing_gate.py`.
- `ruff check` on the three code files: `All checks passed!`.
- The four reviewed code files and the new rehearsal contain no non-ASCII byte, and the packet test
  file has no line over 100 characters.
- The rehearsals were not re-run this round. The orchestrator's R51-79 runs stand.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\c0366236-74a6-4883-9ae8-0027101b03db\scratchpad\`,
each with its output in the `.txt` file of the same name:
- `r7-prefix.py`: the unit forms, and three planted suffix and parenthesised pairs;
- `r7-mut.py`: the packet render check, LIMIT at gate level, and the end-token mutants;
- `r7-fix.py`: the candidate predicate for CR51R7-W1, evaluated and not applied;
- `r7-pytest.txt`: the scoped pytest run.

Under R50-30, none of them counts for a `mitigate` row.

---

_Reviewed: 2026-11-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
