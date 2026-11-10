---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
reviewed: 2026-11-10T00:00:00Z
round: 8
base: 7ad1ff2a72
head: c1e4c2e2cc
depth: deep
files_reviewed: 5
files_reviewed_list:
  - tests/v61_closing_packet.py
  - tests/test_v61_closing_packet.py
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX.md
  - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md
findings:
  critical: 0
  warning: 4
  info: 4
  total: 8
status: issues_found
---

# Phase 51: Code Review Report (round 8)

**Reviewed:** 2026-11-10. The diff is 7ad1ff2a72..c1e4c2e2cc (gap plan 51-23: ea4fef40ef,
c1e4c2e2cc), limited to the five files the dispatch names. The git-diff fallback was not used.
For these paths HEAD (db8213ef4f) holds the same bytes as c1e4c2e2cc (`git diff --stat
c1e4c2e2cc HEAD -- <the five paths>` is empty).
**Depth:** deep
**Files Reviewed:** 5
**Status:** issues_found (0 Critical)

Every probe ran through `./.venv/Scripts/python.exe`, from a file in the session scratchpad named
with an `r8-` prefix. Plants were built as text in memory and passed to the check's functions;
no tracked file was edited and nothing in the repository was written except this report.

This report deliberately uses no `### <id>: ` heading for any earlier round's id. The check reads
every `### CR51...-C<n>: ` heading of every committed review file (see CR51R8-I3), so the R7 and
I-R2-1 statuses are in a table.

## Summary

**No Critical.** The packet list, the test and the check do what the plan says for the 26 ids of
rounds 1-7:
- The 26 ids, their order and each id's ruling are bound three times: the module tuple, the
  test's `UNFIXED_IDS`/`UNFIXED_RULING_OF`, and the check's pinned tuple and map. Every
  attribution was re-derived here from the rulings file text (R51-25, R51-44, R51-60, R51-67,
  R51-72, R51-75, R51-76, R51-80, R51-82), and all 26 are right.
- `ruling_kind` classifies all nine cited rulings correctly. Each slice holds exactly one
  heading and exactly one kind line (probe `r8-probe2.py`, table below).
- The seven Critical-to-commit pairs are correct. Each commit is reachable from HEAD, and its
  `git show --stat` touches the code the Critical names.
- The packet on disk and at HEAD are byte-equal to `render_packet()` (3756 lines).
- Both planted legs in the new test are restored in every path, and neither uses the
  `with ... as monkeypatch:` form.
- Nothing new goes red by construction after 51-08's ledger appends, after the rulings file
  grows, or after the 51-11 ruling commit.

**Four Warnings.** Each is a gap in what the check or the list claims, and none is live as a
wrong result at HEAD:
- **CR51R8-W1:** the check cannot see an unfixed Warning or Info of round 8 or later. It prints
  `PROBLEMS 0` once this report is committed, while R51-81's precondition is unmet for any
  CR51R8- Warning or Info left unfixed. T-51-296 accepts the limit. This report makes it live.
- **CR51R8-W2:** the fix-commit subject rule accepts commits that fixed nothing. Two examples
  pass: the review commit that raised the Critical, and the docs commit that recorded the
  ruling. T-51-287's "unrelated commit" is not enforced.
- **CR51R8-W3:** CR51R3-I3 is counted as fixed, but `51-REVIEW-R4.md` reports half of it "not
  addressed". No later id or accepting ruling covers that half, and it is not in the list.
- **CR51R8-W4:** the two self-test cases added for R51-84 W2 (absent list, duplicate row) each
  produce a second problem. Deleting the guard they are named for leaves `SELF-TEST 16/16`.

**Four Info items:**
- the check accepts a wrong kind or status label;
- the id-to-ruling binding is a transcribed literal, never read from the ruling text;
- a later review that re-heads an earlier Critical turns the check red with a misleading message;
- the review-heading tests are substring tests.

## Closure of round 7's findings and of I-R2-1

| Finding | Status | Evidence |
|---|---|---|
| CR51R7-W1 | **Accepted (R51-80); unchanged, listed** | 51-23 does not touch the heading rule. The packet lists it as `accepted under R51-80, a developer selection.` |
| CR51R7-I1 | **Accepted (R51-80); unchanged, listed** | as above |
| CR51R7-I2 | **Accepted (R51-80); unchanged, listed** | as above. Its phrase `_R7` names the range `I1..I4`, not `I2` (see CR51R8-I2). |
| CR51R7-I3 | **Accepted (R51-80); unchanged, listed** | as above |
| CR51R7-I4 | **Accepted (R51-80); unchanged, listed** | as above |
| CR51R5-I3 | **Accepted (R51-82); unchanged, listed** | The two problem texts are unchanged (`tests/v61_closing_gate.py` is not in the diff). Listed under R51-82, a developer selection. |
| I-R2-1 (R51-85) | **Confirmed, still open (wording only)** | `51-23-PLAN.md:1440` (T-51-292) says the test "undoes its one rebinding". The test has two. The first is a local `pytest.MonkeyPatch()` (`tests/test_v61_closing_packet.py:2718-2724`), undone in `finally` and asserted by `assert p.UNFIXED_REVIEW_IDS is rows` (`:2725`). The second is the `monkeypatch` fixture (`:2754-2759`), undone explicitly and asserted by `assert p.unfixed_review_lines() == listed`; if `pytest.raises` fails first, the fixture's teardown undoes it. Both restore on every path. Only the plan text is wrong, and plans are not edited after execution, so it stays a recorded wording item. |

None of the accepted ids was made worse by 51-23.

## Warnings

### CR51R8-W1: The check cannot see an unfixed Warning or Info of round 8 or later, so it passes once this report is committed

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:1-4, 164-201`; `tests/v61_closing_packet.py` (`UNFIXED_INTRO`)

**Issue:** The docstring says the check proves that "every unfixed Warning or Info id is listed in
the packet". It does not. `unfixed_problems` compares the listed ids with the pinned 26 and never
reads the `### CR51...-[WI]<n>: ` headings of the review files. Criticals fail closed:
`fix_problems` derives them from every committed review. Warnings and Infos fail open.

Probe `r8-probe1.py` P3 adds a `51-REVIEW-R8.md` holding `### CR51R8-W1: ` and `### CR51R8-I1: `.
Both `unfixed_problems` and `fix_problems` return `[]`. After this report is committed, 51-08
Task 1 runs the check, gets `PROBLEMS 0`, and its R51-81 precondition is unmet for every CR51R8-
Warning or Info left unfixed. The packet sentence "Each Phase 51 review id that no fix closed is
listed below" is then untrue too.

T-51-296 accepts this, with disposition `accept`, as a risk the orchestrator tracks. This report
holds four Warnings and four Infos, so the accepted risk is now live. The check will not flag it.

**Fix:** For the orchestrator, before 51-08: each CR51R8- Warning and Info needs a disposition
(fixed, or listed by a ruled packet-only gap plan, per the plan's "Known limits"). To make the check
fail closed in that gap plan, collect every `### (CR51(?:R[0-9]+)?-[WI][0-9]+): ` heading of
every committed review file. Then refuse any id that is in neither the pinned `UNFIXED_IDS` nor a
new pinned `CLOSED_IDS`:

```python
WI_RE = re.compile(r"^### (CR51(?:R[0-9]+)?-[WI][0-9]+): ", re.MULTILINE)
headed = {i for text in reviews.values() for i in WI_RE.findall(text)}
for ident in sorted(headed - set(expected) - CLOSED_IDS):
    problems.append(f"{ident}: a Warning or Info heading neither listed nor pinned closed")
```

### CR51R8-W2: The fix-commit subject rule accepts the review commit that raised the Critical, and a docs commit that only records the ruling

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:143-157`

**Issue:** A commit passes when it is a reachable commit whose subject names the Critical id or
one of the row's rulings. Nothing requires that it comes after the review, or that it touches
anything outside `.planning/`. In memory, each of these returns `[]` against the HEAD records
(`r8-probe1.py` P1/P1b, `r8-probe2.py` A):
- `CR51R6-C1` paired with 8dc6a8b57b, `docs(51): R51-76 remove the record-pin mechanism
  (developer)`, the ruling-record commit;
- `CR51R2-C1` paired with 7f3114cc83, `docs(51): R51-41..44 -- review round 2 dispositions`;
- `CR51-C1` paired with f541477995, `docs(51): code review round 1 -- ... (CR51-C1..C3, ...)`.
  That is the review commit that *raised* the Critical. The word regex reads `CR51-C1` out of
  `CR51-C1..C3`.

T-51-287 names this check as the mitigation for "a Critical paired with a wrong, unknown,
unreachable or unrelated commit". It enforces only unknown and unreachable. The seven committed
pairs are correct (each `git show --stat` was checked here), so no wrong result exists at HEAD.

**Fix:** Require that each fix commit is a descendant of the commit that first added the
Critical's heading. It must also change at least one path outside `.planning/`, or the row must
name the removal ruling explicitly:

```python
first = _git("log", "--reverse", "--format=%H", "-S", f"### {ident}: ", "HEAD", "--",
             f"{PH}/{review}")[1].split()[0]
if commit not in _git("rev-list", f"{first}..HEAD")[1].split(): ...
touched = _git("show", "--name-only", "--format=", commit)[1].split()
if not any(not t.startswith(".planning/") for t in touched): ...
```


### CR51R8-W3: CR51R3-I3 is counted as fixed, but half of it was never addressed, accepted or re-filed

**File:** `tests/v61_closing_packet.py` (`UNFIXED_REVIEW_IDS`); `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:50-58`

**Issue:** CR51R3-I3 (`51-REVIEW-R3.md:301`) has two halves:
1. a `Hold for me` selection counts as a selection;
2. "a selection line of another ruling inside the quoted span" also returns `selection`.

`51-REVIEW-R4.md:67` reports it "**Partly closed, as ruled**". The second half "is not addressed;
R51-60 did not ask for it". Every other partial closure in rounds 2-7 was re-filed under a new id
that is now listed or fixed:
- CR51R3-W3 became CR51R4-I5;
- CR51R3-W7 became CR51R4-I2;
- CR51R4-W2 became CR51R5-W1, then CR51R6-W1, then CR51R7-W1;
- CR51-C1 became CR51R2-C1;
- CR51-C3 became CR51R2-C2.

The quoted-span half of CR51R3-I3 was not re-filed. CR51R4-I1 covers only the exactness of the
Hold match. No ruling accepts that half. So an id that a fix closed only in part is missing from
"Each Phase 51 review id that no fix closed", and every check passes. R4 reports it not live.

**Fix:** This needs a ruling, not an agent pick. The developer either rules CR51R3-I3 closed as
ruled (R51-60's option named only the Hold and line-anchoring parts), or has it listed. If it is
listed, its row and the three pinned copies change in the same packet-only gap plan as
CR51R8-W1.

### CR51R8-W4: The self-test cases for the absent list and the duplicate row do not test the checks they are named for

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:179-180, 197-200, 317-319, 321-325`

**Issue:** The self-test scores a case only on `bool(problems) == must_fail`. Two of the 16 cases
fail for two reasons each (the check's own `--self-test` output):
- `unfixed list absent`: `['the packet holds no unfixed list', 'the listed ids are not the 2
  pinned ids in order']`;
- `unfixed duplicate row`: `['an unfixed id is listed twice', 'the listed ids are not the 2
  pinned ids in order']`.

Delete the empty-list guard (`:179-180`) or the duplicate guard (`:197-198`) and each case still
fails, so the self-test still prints `SELF-TEST 16/16`. These are the two cases R51-84 added for
plan-check W2 ("the check's empty-list guard and duplicate-row handling have no self-test case"),
and R51-85 recorded W2 as fixed. They show only that the order check fires. Today the order check
covers both conditions, so nothing fails open. But if the pinned-order rule is relaxed (as
CR51R8-W1's fix might do), both guards become the only guard and are untested. "Each fails only
for its named reason" does not hold for these two.

**Fix:** Score each case on the problem it names, not on non-emptiness:

```python
cases = [(name, problems, expected_fragment), ...]
ok = (expected_fragment is None and not problems) or (
    expected_fragment is not None and any(expected_fragment in x for x in problems))
```

Then give the absent and duplicate cases `expected` dicts that make the order check pass. For
example, run the duplicate case with `expected` unchanged and a de-duplicating comparison, or
assert the fragment `listed twice` / `holds no unfixed list`.

## Info

### CR51R8-I1: The check accepts a wrong kind or status label

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:65-69, 189`
**Issue:** `UNFIXED_ROW_RE` matches either status and either kind, and neither is captured. Probe
P2 relabels R51-67's five rows "a developer selection" and CR51-I1 "accepted under R51-25", in both
the packet and the ledger. The check returns `(26, [])`. Only the pytest test catches this
(`kinds == UNFIXED_KINDS`, the per-row packet line, the status assertions), and 51-08 Task 1 runs
the check, not that test. The full suite runs the test, so this is covered, but by a different
gate than the one 51-REVIEW-FIX.md names.
**Fix:** Capture the status and kind groups and compare them with a pinned
`UNFIXED_KIND_OF = {ruling: kind}` and the CR51-I1 deferral.

### CR51R8-I2: The id-to-ruling binding is transcribed, never read from the ruling text

**File:** `tests/v61_closing_packet.py` (`unfixed_row_problems`, `UNFIXED_REVIEW_IDS`)
**Issue:** `unfixed_row_problems` checks that the row's phrase occurs once in the ruling slice.
Nothing ties the phrase to the row's id:
- 17 of the 26 ids do not occur in their ruling's slice in full form (for example `CR51R2-I2`
  under `_R2 = "CR51R2-I1, I2, I3 and I5 ..."`);
- `CR51R7-I2` and `CR51R7-I3` are not even named in short form (the phrase says `I1..I4`).

So the three pinned copies (module, test map, check map) are all transcriptions of R51-83's list.
A transcription error in R51-83 would pass all three. This review re-derived all 26 from the ruling
texts by hand and found none.
**Fix:** Optional. Expand each phrase's id list (`CR51R2-I1, I2, I3 and I5`, `I1..I4`) and assert
that the row's id is in it.

### CR51R8-I3: A later review that re-heads an earlier Critical turns the check red with a misleading message

**File:** `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:121-123, 134-135`
**Issue:** `criticals` maps each Critical id to the *last* review file (in `ls-tree` order) that
holds its `### <id>: ` heading. Probe P4: a `51-REVIEW-R8.md` holding `### CR51R6-C1: status`
gives `CR51R6-C1: not a Critical heading of 51-REVIEW-R6.md`. This fails closed. The text blames
the right file, and any later round's status section written with `### ` headings breaks 51-08
Task 1.
**Fix:** Map each id to the review of the lowest round that heads it. Or refuse a Critical id
headed in two files with its own message.

### CR51R8-I4: The review-heading tests are substring tests

**File:** `tests/v61_closing_packet.py` (`unfixed_row_problems`, via `_first_commit_holding`);
`.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-FIX-CHECK.py.txt:191`
**Issue:** `"### CR51-I1: " in text` also matches `#### CR51-I1: `, or the same text inside a
quoted line. The module's check also accepts a heading that existed in *any* past commit of the
review file, not one present at HEAD. No such text exists today.
**Fix:** Match line-anchored (`re.search(rf"^### {re.escape(ident)}: ", text, re.M)`) on the HEAD
blob.

## Answers to the dispatch's questions

1. **Can the list or the check pass with an id missing, duplicated, under a wrong ruling, or with
   a wrong label?**
   - **Missing:** for rounds 1-7, no; the pinned tuple binds order and membership in the test and
     the check. For round 8 and later, yes (CR51R8-W1). One partly fixed id is outside the list
     (CR51R8-W3).
   - **Duplicated:** no.
   - **Wrong ruling:** no; the map binds in the test (with the planted swap leg) and in the check.
   - **Wrong developer/agent-pick label:** the test refuses it (`kinds == UNFIXED_KINDS` plus the
     per-row packet line). The check does not (CR51R8-I1).

   The pinned map and tuple bind: `tuple(UNFIXED_RULING_OF) == UNFIXED_IDS` in both files, and
   `{row[0]: row[2]} == UNFIXED_RULING_OF`. 14 of the 16 self-test cases fail only for their
   named reason. Two do not (CR51R8-W4).
2. **Are the 7 pairs correct?** Yes:
   - 2e14f34eec and 964c729494 (51-12, the store gates and the reach check) for CR51-C1;
   - 6bda261a9c (51-13, the gate module and tests) for CR51-C2 and C3;
   - 3def60c227 and 2693b17c2d (51-16) for CR51R2-C1;
   - 79e919910a (51-17, first-parent and blob pin) for CR51R2-C2;
   - 1419eedb09 and d245c6a8bd for CR51R5-C1;
   - d245c6a8bd (the R51-76 removal) for CR51R6-C1.

   All are reachable from HEAD (`git rev-list HEAD`). The check cannot pass vacuously on the
   Critical side, because rows must equal the derived headings. It does not accept an unreachable
   commit (self-test, and `_reachable()` reads `rev-list HEAD`). It does accept an unrelated
   reachable commit (CR51R8-W2).
3. **Red by construction?** No:
   - **51-08 ledger appends:** the check reads only the single `## 51-23 Task 1 -- ` section, up to
     the next `#`/`##` heading, and 51-08's HTST-04 and newest-round lines go in their own `## `
     sections. The new module code does not read the ledger.
   - **Rulings growth:** every ruling slice is read at the oldest commit holding its start
     marker, so later appends cannot change it. The check's `ruling_ids` only grows.
   - **51-11 ruled record:** no new code reads the checkpoint record.
   - **R8 itself:** this report holds no `### CR51...-C<n>: ` heading, so `CRITICALS 7` stands,
     and its W/I ids are invisible to the check (CR51R8-W1).
   - **Text that would go red:** the 51-REVIEW-FIX.md line "The newest round, `51-REVIEW-R7.md`,
     reports no Critical finding" becomes stale once this report is committed. No check reads it.
4. **`ruling_kind` over the nine rulings.** Each slice holds exactly one heading line:
   - R51-25, R51-44, R51-60 and R51-76 start at their own `### ` heading inside a multi-heading
     `## ` block, so no sibling's selection enters;
   - R51-67, R51-72, R51-75, R51-80 and R51-82 start at a single `## ` heading.

   | Ruling | Slice lines | Selection lines | Pick lines | Kind |
   |---|---|---|---|---|
   | R51-25 | 10 | 1 | 0 | developer |
   | R51-44 | 22 | 1 | 0 | developer |
   | R51-60 | 20 | 1 | 0 | developer |
   | R51-67 | 34 | 0 | 1 | agent pick |
   | R51-72 | 40 | 0 | 1 | agent pick |
   | R51-75 | 45 | 0 | 1 | agent pick |
   | R51-76 | 24 | 1 | 0 | developer |
   | R51-80 | 33 | 1 | 0 | developer |
   | R51-82 | 21 | 1 | 0 | developer |

   No cited ruling holds both a selection and a pick. If one did, `ruling_kind` raises and the
   render stops (fails closed); the planted both-marks leg proves that. Each phrase occurs exactly
   once in its slice.
5. **The planted legs:**
   - The swap leg uses a local `pytest.MonkeyPatch()` undone in `finally` and is asserted
     restored.
   - The bad-row leg uses the `monkeypatch` fixture parameter. It is undone explicitly, and on any
     failure the fixture's teardown undoes it.
   - Neither rebinds the name `monkeypatch` and neither uses `with ... as monkeypatch:`.
     `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`
     passes over the tree (below).

## Verification at c1e4c2e2cc (= HEAD db8213ef4f for these paths)

- `51-REVIEW-FIX-CHECK.py.txt` prints the seven PAIR lines, `CRITICALS 7`, `UNFIXED 26` and
  `PROBLEMS 0`, exit 0. `--self-test` prints `SELF-TEST 16/16`, exit 0.
- `render_packet()` equals the packet on disk and at HEAD: `disk==render True head==render True
  lines 3756`.
- Scoped pytest (`-p tests.aa4_suite_netblock`) ran the consumption-record sweep, the new test,
  `test_the_committed_packet_is_the_render_of_the_committed_inputs` and
  `tests/test_lint_line_length_regression.py`: `11 passed in 72.27s`.

## Probes (session scratchpad, not committed)

All are under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\c0366236-74a6-4883-9ae8-0027101b03db\scratchpad\`:
- `r8-probe1.py`: the check's functions on HEAD records with in-memory plants (P1-P6);
- `r8-probe2.py` (output `r8-probe2-out.txt`): the review commit as a fix commit, each ruling
  slice's kind lines, each row's phrase count, and the render binding;
- `r8-scoped-run.txt`: the scoped pytest run.

Under R50-30, none of them counts for a `mitigate` row.

---

_Reviewed: 2026-11-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
