# Phase 56 record

Written by an agent (plan 56-03 Task 2) under `.planning/v6.3-DISPATCH-RULE.md`. It rules on nothing.
Plan 56-04 appends section LREC-02 later.

## LREC-01 -- ROADMAP lines (Q11)

Ruling (`.planning/v6.3-MILESTONE-START-RULINGS.md` § Q11, copied byte for byte):

**Question as asked:** C9 ROADMAP text: ROADMAP.md:2448 reads '7 plans (54-01..54-07), 7 strictly sequential waves' (actually 8 plans, 8 waves: 54-08 is wave 8, gap_closure) and :301 cites '(Q1-Q21)' though the start rulings run to Q23. ROADMAP.md is CRLF with 2 bare CRs; 52-RECORDS-CHECK compares its whole-file bytes at HEAD (already ruled R52-03); 54-NYQUIST-CHECK pins :2445 (not touched). How should C9 be closed?

"Line-neutral byte edit (Recommended)" -- "Correct both lines in place by a raw-byte, CRLF-preserving edit (no line added or removed), located by content; disclosed in the phase record."

### The two lines

Line numbers are 1-based at PLAN_BASE `861d42f646f6030b9aba80dc11839b64f9b54a1e`, from the `LINES 302 2476`
output of `56-ROADMAP-LINES.py.txt --apply`. Each line is quoted without its trailing CR.

Line 302, before:

> `.planning/v6.2-MILESTONE-START-RULINGS.md` (Q1-Q21).

Line 302, after:

> `.planning/v6.2-MILESTONE-START-RULINGS.md` (Q1-Q23).

Reason: the v6.2 start rulings run to Q23 (`.planning/v6.2-MILESTONE-START-RULINGS.md` has headings `## Q21 --
Requirements approval`, `## Q22 -- Roadmap approval` and `## Q23 -- KREC-01`).

Line 2476, before:

> **Plans**: 7 plans (54-01..54-07), 7 strictly sequential waves; 54-06 is the blocking residual checkpoint, orchestrator-run and not autonomous; rulings D54-01..05 in 54-CONTEXT.md, planning picks R54-01..10 in 54-RULINGS-PLAN.md

Line 2476, after:

> **Plans**: 8 plans (54-01..54-08), 8 strictly sequential waves; 54-06 is the blocking residual checkpoint, orchestrator-run and not autonomous; rulings D54-01..05 in 54-CONTEXT.md, planning picks R54-01..10 in 54-RULINGS-PLAN.md

Reason: `54-08-PLAN.md` frontmatter has `wave: 8` and `gap_closure: true`, so Phase 54 has 8 plans in 8 strictly
sequential waves. The rest of the line is kept as it stood.

### Measured counts (apply output, verbatim)

```
BEFORE bytes=235291 lf=2735 crlf=2735 bare_cr=2 bare_cr_at=[4751, 4923] bare_lf=0 lines=2735
AFTER bytes=235291 lf=2735 crlf=2735 bare_cr=2 bare_cr_at=[4751, 4923] bare_lf=0 lines=2735
```

The byte length, LF count, CRLF count, the 2 bare CRs and their offsets, and the bare-LF count (0) are unchanged;
exactly the two lines above differ. The Phase 54 SC3 line citing `49-VALIDATION.md` (byte-identical to its bytes at
`793082f5cc`) and the v6.3 C9 description line (containing `Q1-Q21 citation), C8`) are unchanged; both are checked
by `56-ROADMAP-LINES.py.txt --check`.

The edit, the script `56-ROADMAP-LINES.py.txt` and this record are committed together in the one commit whose
subject starts `docs(56-03):`, which `56-ROADMAP-LINES.py.txt --check` locates and verifies (transform of the
parent's bytes equals the commit's bytes; all counts equal).

### 52-RECORDS-CHECK before and after

`52-RECORDS-CHECK.py.txt --base 3c698a02d19c17778fa5a493c7e0d95c22a69932` compares the whole of ROADMAP.md's bytes
(at HEAD) with its bytes at the base. It is HEAD-red under R52-03 and is not re-ruled here.

Before (at PLAN_BASE, exit 1):

```
L48 2191
PROBLEM K4: ROADMAP line count 2736 at HEAD, 2596 at base
PROBLEM K4: ROADMAP.md bytes at HEAD differ from base
PROBLEMS 2
```

After (run after `--apply` and before the commit, exit 1):

```
L48 2191
PROBLEM K4: ROADMAP line count 2736 at HEAD, 2596 at base
PROBLEM K4: ROADMAP.md bytes at HEAD differ from base
PROBLEMS 2
```

The PROBLEM lines are the same before and after. The check reads ROADMAP.md through `git show HEAD:`, so this
"after" run was taken before the edit was committed and still saw PLAN_BASE's blob; the run after the commit is
reported to the orchestrator in the 56-03 report, not in this record.
