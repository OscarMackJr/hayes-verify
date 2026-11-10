# Phase 51 -- Critical review findings and their fix commits

Agent-prepared record (51-23, R51-83). It rules on nothing. Each row pairs one Critical finding
of a Phase 51 code review round with the commits that fixed or closed it, the rulings those
commits were made under, and the later review round that reports it closed. 51-08 Task 1 reads
this file for its precondition that every earlier Critical names its fix commit.

**How 51-08 Task 1 checks it.** From the repository root, with
`PH=.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling`:

- `./.venv/Scripts/python.exe -B $PH/51-REVIEW-FIX-CHECK.py.txt` prints one `PAIR` line per row
  below, then `CRITICALS 7`, `UNFIXED 26` and `PROBLEMS 0`, and exits 0. It reads only the blobs
  at HEAD and git's own records. For each row it checks that the Critical is a `### <id>: `
  heading of its review file; that the rows are exactly the Critical headings of every
  `51-REVIEW.md` and `51-REVIEW-R<n>.md` at HEAD; that each commit is a full hash of a commit
  reachable from HEAD whose subject names the Critical or one of the row's rulings; that each
  ruling is a heading of `51-RULINGS-EXECUTE.md`; and that the review in `Closed per` is a later
  round committed at HEAD. It also checks that the packet's list of unfixed Phase 51 review ids
  and the ledger's copy of it (`51-RED-OBSERVATIONS.md` section 51-23 Task 1) hold the same rows;
  that the listed ids are exactly its pinned 26 ids, in order, each under its pinned ruling
  (R51-84); and that each is a Warning or Info heading of its review file under a heading ruling.
- `./.venv/Scripts/python.exe -B $PH/51-REVIEW-FIX-CHECK.py.txt --self-test` runs the planted
  cases and prints `SELF-TEST 16/16`, exit 0.

Task 1 records both outputs verbatim as its pairs.

| Critical | Review file | Rulings | Fix commits | Closed per |
|---|---|---|---|---|
| CR51-C1 | 51-REVIEW.md | R51-22 | 2e14f34eec54719a18494d63ecf4fae53f325140 964c729494e37fffcc37617da6f19db8498c4ddf | 51-REVIEW-R2.md |
| CR51-C2 | 51-REVIEW.md | R51-23 | 6bda261a9c588d0bffdbbba4f834d113eb43a174 | 51-REVIEW-R2.md |
| CR51-C3 | 51-REVIEW.md | R51-23 | 6bda261a9c588d0bffdbbba4f834d113eb43a174 | 51-REVIEW-R2.md |
| CR51R2-C1 | 51-REVIEW-R2.md | R51-41 | 3def60c22790ddd88f014a086a5f13a03865a1c9 2693b17c2d1fc383af3ada04201b422ce92bf8a0 | 51-REVIEW-R3.md |
| CR51R2-C2 | 51-REVIEW-R2.md | R51-42 | 79e919910a14b8ecb4c96d936e9d7cfa8ae0a764 | 51-REVIEW-R3.md |
| CR51R5-C1 | 51-REVIEW-R5.md | R51-72 R51-76 | 1419eedb0939f40b8307a0982d1681ab78bb1b1d d245c6a8bd2bbc2ed8a569ea075f3f417db141fd | 51-REVIEW-R7.md |
| CR51R6-C1 | 51-REVIEW-R6.md | R51-76 | d245c6a8bd2bbc2ed8a569ea075f3f417db141fd | 51-REVIEW-R7.md |

## Notes on the rows

- **CR51-C1.** `51-REVIEW-R2.md` reports it built as ruled and not closed as a class; the class
  was filed again as CR51R2-C1, which has its own row. Its later residuals (CR51R3-W1, W2) are
  Warnings, fixed at 4e9803e2ef, and are not listed here.
- **CR51-C3.** `51-REVIEW-R2.md` reports it fixed for single-parent commits and open for commits
  with two parents; that part was filed again as CR51R2-C2, which has its own row.
- **CR51R2-C1.** 2693b17c2d commits the R51-41 plants as a check run through every store gate.
  The SELFKEY binding commit of the same plan, cc59134546 (R51-48), belongs to CR51-W5 and is not
  listed.
- **CR51R5-C1.** 1419eedb09 closed it in part (`51-REVIEW-R6.md`); the rest was filed again as
  CR51R6-C1. The developer's ruling R51-76 removed the record-pin mechanism at d245c6a8bd, and
  `51-REVIEW-R7.md` reports the class behind both findings gone.
- **CR51R6-C1.** `51-REVIEW-R7.md` reports it superseded and closed by the removal (R51-76).
- The newest round, `51-REVIEW-R7.md`, reports no Critical finding.
