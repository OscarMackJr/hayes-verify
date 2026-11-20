---
phase: 58-re-verification-of-phases-52-53-55-to-r2-files
reviewed: 2026-11-20T00:00:00Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - .planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/58-R2-CHECK.py.txt
findings:
  critical: 1
  warning: 3
  info: 5
  total: 9
status: issues_found
---

# Phase 58: Code Review Report

**Reviewed:** 2026-11-20
**Depth:** standard
**Files Reviewed:** 1 (`58-R2-CHECK.py.txt` at C1 `a1115c6913`; the file is unchanged since C1)
**Status:** issues_found

## Summary

The review covered the committed record check `58-R2-CHECK.py.txt` against its specification in `58-01-PLAN.md`
(legs R0-R8, GUARDS, the self-test m1-m25 with seven guard legs) and the executor's `58-01-SUMMARY.md`. I read it
looking for fail-open defects: places where a leg passes even though its rule is broken, and places where the
self-test accepts a mutant that never really drives the leg.

All reproductions below were run. They used `./.venv/Scripts/python.exe -B` with in-memory edits only, either by
importing the check through `SourceFileLoader` or by running a scratch copy of the source with one clause removed
(written only under `.../scratchpad/review58/`). Nothing in the repository was written except this file. At HEAD,
`--self-test` prints `SELF-TEST 29/29`.

Headline:

- **CR58-01.** The section scoping in R5 can be escaped. T-58-52 names this scoping as its mitigation, and m22 claims to
  prove it. Moving the pinned cite lines into the disclosures section satisfies a token that has been deleted there,
  and `check()` reports 0 problems.
- **WR58-01.** R5 counts tokens. It does not check that the original's lines were carried, so a section made only of
  repeated tokens passes. The self-test's own fixture is such a section.
- **WR58-02.** Four clauses of R6, the D58-02 status rule, can each be removed and the self-test still prints 29/29.
  Each of them is the only thing that catches a `status: passed` that should be refused.
- **WR58-03.** Seven more sub-legs can be removed with 29/29 still printed. One of them is the basetemp scan, which
  T-58-06 cites as enforced through m6.

**Effect on the records already accepted:** none of these defects was exploited by the three committed -R2 files.
Measured at HEAD:

- No `- cite ` line sits inside any disclosures section.
- Every line of each original (at BASE) that holds a disclosure token appears in that section as a whole line
  `> ` + line. That is 47 lines for 52, 30 for 53 and 37 for 55, with 0 missing.

The PASS result of plans 58-03 to 58-06 therefore stands on the content. It does not, however, rest on the check
alone: the check could not have refused the defects above.

## Critical Issues

### CR58-01: Section scoping in R5 can be escaped: a token can be satisfied by cite lines moved into the disclosures section

**File:** `58-R2-CHECK.py.txt:771-787` (rule_r5), `:472-482` (`_section`), `:519` (`cites` collected from the whole
text), `:761-767` (R4 pin lines matched anywhere), `:820` (R6 pin lines matched anywhere), `:348-351` (10-hex matcher)

**Issue:** The plan states the R5 invariant like this: "Only D counts: cite lines, red rows, needles, frontmatter and
every other section never satisfy a token". T-58-52 names that invariant as its mitigation ("a disclosure token
satisfied by a mandatory line outside the disclosures section (a cite line, ...)").

Nothing in the check, however, fixes where a cite line may sit:

- R4 and R6 accept every pinned cite line as a whole line anywhere in the file (`set(text.split("\n"))`).
- `c["cites"]` gathers `- cite ` lines from the whole text.
- R5 counts every token occurrence inside D, cite lines included.

The 10-hex matcher counts a token as the prefix of a 40-hex commit field. A cite line's quote text also counts toward
word tokens; examples are `W52-01`, `7475a20f81`, `Disclose and continue` and `Covered; close Phase 55`. So the mandatory
lines that the scoping was meant to exclude satisfy R5 once they are moved inside D. This is exactly the m22 scenario,
done by moving lines rather than leaving them in place, and m22 does not catch it.

**Reproduction (run).** Start from the fixture world, `fixture_world(load("HEAD", run_checks=False))` with measurements
pinned, then:

1. Remove the two pinned 53-1 cite lines at commit `37d86385cf1ca21787e60cb517e8eb3b2c2f9ab3` from
   `## Human items of the original`.
2. Delete the line `> 37d86385cf ; 37d86385cf` from D, which leaves 0 bare occurrences of the token there.
3. Append those two cite lines to the end of D.

`check(w)` returns `[]`. With only step 2 applied, it returns m22's
`R5 53 37d86385cf 0/2 in the disclosures section`. Script:
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/review58/repro.py`
(case A).

The committed -R2 files are not affected: 0 cite lines in D, measured.

**Fix:** Exclude cite lines from D before counting, and refuse a cite line inside D:

```python
d = _section(c["text"], DISC_HEADING)
d_lines = d.split("\n")
if any(x.startswith("- cite ") or x.lstrip().startswith("- cite") for x in d_lines):
    out.append("R5 %d a cite line sits inside the disclosures section" % n)
d = "\n".join(x for x in d_lines if x.startswith("> "))   # count only carried lines (see WR58-01)
```

Then add a mutant that does the move-then-delete above. Its armed leg should assert the new problem; disarming R5
should make it pass; restoring should catch it again.

## Warnings

### WR58-01: R5 counts tokens rather than checking that lines were carried; a section of repeated tokens passes

**File:** `58-R2-CHECK.py.txt:782-786`, fixture `:1071`

**Issue:** The plan justifies R5's minimum count with the carry rule: every line of the original at BASE that holds a
token is copied byte for byte into D as `> ` + line. It then concludes that "a shortfall means an original occurrence
was not carried". The converse is not enforced. R5 only compares counts, so a D section that holds no disclosure
content at all passes, provided each token is typed often enough.

**Reproduction (run).** No change is needed: the self-test's own c0 fixture is such a world. `_fixture_r2` builds D
as lines like `> W52-01 ; W52-01 ; ...` (`:1071`), and `check()` returns `[]` for it (`c0 baseline ok`). An -R2 written
in that form would be accepted with every disclosure's content dropped.

The committed -R2 files comply with the carry rule: 47, 30 and 37 token-bearing original lines, all present as whole
`> ` + line lines in D. That was measured by `repro.py` case E. It is not something the check guarantees.

**Fix:** Make the carry rule the leg, and keep the count as a cross-check:

```python
orig = (t["orig_base"][n] or b"").decode("utf-8", "replace").split("\n")
need = [x for x in orig if any(_tok_re(tok).search(x) for tok in TOKENS[n])]
dset = set(d.split("\n"))
for x in need:
    if "> " + x not in dset:
        out.append("R5 %d original line not carried: %s" % (n, x[:80]))
```

Change the fixture so that it carries the real original lines. Add a mutant that drops one carried line while keeping
the token counts, for example by appending a bare-token line.

### WR58-02: The self-test does not drive R6's D58-02 status clauses; four can be removed with SELF-TEST 29/29

**File:** `58-R2-CHECK.py.txt:826-837` (rule_r6 `expected`, the passed/human_needed checks, and the
`human_verification` check)

**Issue:** R6 is the executable form of D58-02: `status: passed` holds if and only if every condition holds. Its
mutants, m4, m12 and m15, exercise only the source-provenance, green-transcript and item-set clauses. I made a scratch
copy of the source with exactly one clause removed and ran `--self-test` on each copy:

| Clause removed | Self-test |
|---|---|
| V1 `c["k"] == c["n"]` | `SELF-TEST 29/29`, exit 0 |
| V2 `c["findings"] == 0` | `SELF-TEST 29/29`, exit 0 |
| V3 `human_verification` key refused when passed | `SELF-TEST 29/29`, exit 0 |
| V4 `human_needed` refused when every condition holds | `SELF-TEST 29/29`, exit 0 |

Each clause is the only thing that catches its violation. In fixture-world reproductions with the real check (run,
`repro.py` cases B, C and D), each of the following produces exactly one problem, and that problem comes from R6:

- **Case B:** the 53 -R2 has score `4/5` with one row set to FAILED and still reads passed. Result:
  `R6 ... reads passed but open [], score 4/5`. R2 is satisfied, because k equals the VERIFIED count.
- **Case C:** the 55 -R2 has `findings: 1` with one `- FINDING` line and still reads passed.
- **Case D:** the 55 -R2 has a `human_verification:` key and reads passed.

If any of these clauses regressed, the result would be a `status: passed` that D58-02 forbids, and the self-test would
stay green. T-58-02 says "every leg [is] load-bearing", but for the central status rule that holds only for three of its
clauses.

Variant runner:
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/review58/variants.py`.

**Fix:** Add one mutant for each clause, using the minimal mutations of cases B, C and D. Add a fourth that sets
`status: human_needed` while every condition holds. Each should run the usual armed, disarmed and restored legs. The
pinned total moves from 29 to 33; that is a reviewed edit.

### WR58-03: More sub-legs are unproven, including the basetemp scan that T-58-06 names as enforced through m6

**File:** `58-R2-CHECK.py.txt:858` (basetemp scan), `:891-903` (R7 52 -R2 needles), `:715-717` (R3 end-is-HEAD),
`:913` (R8 55-directory name-status), `:571` (R4 q uniqueness), `:889` (R7 exit/final consistency), `:609` (R1
size/sha pin)

**Issue:** For each sub-leg below, a copy of the source with only that sub-leg removed still prints
`SELF-TEST 29/29` (run, `variants.py`):

| Variant | Sub-leg removed |
|---|---|
| V8 | R7 basetemp scan |
| V5 | R7 needle loop (the 52 -R2 must hold run_commit, final and pytest_exit) |
| V7 | R3 end-is-HEAD-or-phase-only-ancestor |
| V6 | R8 55-directory name-status (`dir55_ns`) |
| V9 | R4 q-uniqueness |
| V11 | R7 non-zero exit with an all-passed final |
| V10 | R2 `previous_verification_sha256` pin |
| V12 | R1 size/sha pin (largely redundant with `b1 != b0` and the quiet diff) |

Two of these matter under CLAUDE.md § Threat models:

- **T-58-06's Mitigation Plan cites "the basetemp scan; mutant m6".** m6 changes line 1 only, and the line-1 equality
  catches it, so the scan itself has no test that fails when it is removed. Line 1 is pinned by equality, and lines 2-6
  must fully match their regexes, so the scan can matter only in body lines. There it is undefended.
- **The plan names R7 as one of the two callers of `has_token`.** The R7 caller has no leg: only m19 drives `has_token`,
  and it does so through R2.

**Fix:** Add mutants for the following:

- a body line `PASSED tests/test_v61_closing_gate.py::x ` + `"--base" + "temp"` (R7, basetemp scan);
- the 52 -R2 with the transcript's final text removed (R7 needles, with a `has_token` guard leg through R7);
- `t["end_to_head"] = ["src/x.py"]` with `end_sha != head_sha` (R3);
- `dir55_ns` with an extra `M` line (R8);
- a duplicated q quote in a loaded blob (R4);
- `# pytest_exit: 1` with an all-passed final (R7).

Alternatively, amend the T-58-06 row so that it cites only the line-1 equality.

## Info

### IN58-01: A cite line is recognised only as an exact `- cite ` at column 0; other forms escape R4 and R6

**File:** `58-R2-CHECK.py.txt:435`, `:519`, `:803-809`

**Issue:** R6 refuses non-ruling sources only for lines that start exactly `- cite `. An indented `  - cite ...`, a
`* cite ...` or a `- Cite ...` line renders as the same citation, but R4 never verifies it and R6 never checks its
source. Pin lines and headings are also counted inside fenced code blocks and HTML comments. Closure still depends on
the exact pin lines, so this cannot close an item. It can, however, put an unverified "citation" into a record that the
check reports as clean.

**Fix:** Treat any line matching `^\s*[-*]\s+cite\b` (case-insensitive) as a cite, and report it as unparsable unless
it is the canonical form.

### IN58-02: The `pytest_exit: <n>` needle in R7 is vacuous when the exit is 0

**File:** `58-R2-CHECK.py.txt:899-900`

**Issue:** When the exit is 0, the needle `pytest_exit: 0` is always satisfied by the mandatory pinned r-cite line
`... :: "# pytest_exit: 0"`. It adds nothing.

**Fix:** Require the needle on a non-cite line, or drop it and say in the plan that the pin carries it.

### IN58-03: R3 identifies a companion by basename only, and matches a FINDING by substring

**File:** `58-R2-CHECK.py.txt:742`, `:744`

**Issue:** `53-XF-CHECK.py.txt` and `55-GATE-CHECK.py.txt` are both ruled-red checks and companions, with different
arguments. An Other-checks line such as `| 53-XF-CHECK.py.txt --end HEAD | PROBLEMS 0 |` satisfies the companion even
though the arguments it states are wrong. The FINDING match uses plain `in`, while every other match uses whole-token
matching.

**Fix:** Require the companion's argument string (`row[1]`) on the same line, and use `_whole` for the FINDING match.

### IN58-04: `--from-worktree` pairs worktree bytes with the commit at end

**File:** `58-R2-CHECK.py.txt:302-313`

**Issue:** If the transcript is committed and then modified in the worktree, R4 accepts an r-cite quote from the
modified worktree bytes as if it were at `transcript_commit`. In this mode, R8 and R1 also judge only BASE..end and
never the worktree.

**Fix:** In worktree mode, set `transcript_commit` to `None` unless the worktree bytes equal `git show end:TRANSCRIPT`.

### IN58-05: Some mutants are not single-fault

**File:** `58-R2-CHECK.py.txt:1198-1199` (m10) and others

**Issue:** Nine mutants also trip rules other than their own (run, `collateral.py`): m3, m7, m8, m10, m12, m13, m17, m24
and m25. For example, m10's blanket `PROBLEMS 7` to `PROBLEMS 6` also rewrites the pinned red-53 q cite, which trips
R4. Disarming is per code, so each intended leg is still driven, but the mutants are less precise than the SUMMARY's
"caught for its intended reason" suggests.

**Fix:** Scope m10's replacement to the red-section table line.

---

_Reviewed: 2026-11-20_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
