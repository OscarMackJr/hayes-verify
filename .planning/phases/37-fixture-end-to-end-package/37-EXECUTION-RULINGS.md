# Phase 37 -- execution-time developer instructions

Typed by the developer as free-text messages in the main session during `/gsd-execute-phase 37`
(2026-10-09 and 2026-10-10). They were not answers to an AskUserQuestion prompt. Each is quoted
verbatim with the orchestrator's report it answered. Nothing beyond the quoted words is inferred,
and each covers only what its context named. These are not checkpoint rulings; Phase 37 has no
human checkpoint.

## E1 -- the cut-off DEMO-0 run in 37-04

**Context (orchestrator report):** the 37-04 executor was killed by the stream watchdog while a
`tests/test_demo0_*.py` run was at about 77 percent with no summary line. The orchestrator said it
would take the run off the executor and re-run it in full itself, treating the cut-off as a
mechanical kill and not a developer stop, and wrote: "say so if you would rather rule on it".

**Developer (verbatim):** "re-run it in full, continue"

**Covers:** re-running that pass in full and continuing. Result: `2 failed, 1117 passed in
5087.20s`, the two known terminal-determinism timeouts (ledger, 37-04 Task 1 section).

## E2 -- continuing after the DEMO-0 run in 37-06

**Developer (verbatim):** "continue when the DEMO-0 run finishes"

**Covers:** dispatching 37-07 once the 37-06 DEMO-0 pass had its own summary line. Result:
`2 failed, 1117 passed in 5113.29s`, the same two ids.

## E3 -- phase-close runs after the gap plan

**Developer (verbatim):** "continue with the phase-close runs when 37-09 returns"

The orchestrator replied that 37-09 had already returned and that it read the instruction as
applying to 37-10, listing what it would do and when it would stop.

**Developer (verbatim):** "yes, 37-10 — continue"

**Covers:** after 37-10 returns: the audit, the orchestrator's two reproduction probes, the three
shards and the DEMO-0 pass at the fixed commit, then the verifier and tracking, stopping on a
37-10 stop, a moved frozen artifact or package digest, or a failure outside the known set.

## E4 -- the two Warnings of the re-review

**Context (orchestrator report):** the re-review of the 37-10 fix (37-REVIEW-GAP.md) returned 0
Critical, 2 Warning, 4 Info. CR37G-W1: the not-local rule, an orchestrator design decision made
during gap planning, accepts only a drive letter and a colon, so the entry refuses every output on
a platform without drive letters, and the repository has two workflows that run the suite on
`ubuntu-latest`. CR37G-W2: the zero-index refusal at a walked location has no test that kills it.
The orchestrator said W1 was the developer's to rule on (record a Windows-only requirement, or
make the rule platform-aware in a follow-up plan) and that W2 was a cheap test-only change.

**Developer (verbatim):** "fix W2 now, carry W1 as Windows-only"

**Covers:** closing CR37G-W2 before the phase closes (done as one additive test; see the ledger
for what was and was not observed), and carrying CR37G-W1 as a recorded Windows-only requirement
of the fixture entry and launcher. It does not rule on the other carried items: the eight
Warnings and ten Info findings of 37-REVIEW.md, CR37G-I1..I4, the replace-ref behaviour of the
certified git reader, the misnamed refusal code for a not-local output, or the 3600 s re-sharding
threshold. Those stay open with the developer.

## Orchestrator decisions made without a developer instruction (for the developer to overrule)

- Gap plan 37-10 refuses any output whose resolved form is not a local drive-letter path, and
  reuses the code `OUTPUT_UNDER_PROTECTED_TREE` for it. The plan-checker said the choice between
  that and an accepted-risk row was the developer's or the orchestrator's. E4 above now records
  the developer's instruction on its Windows-only consequence.
- 37-07's new stdout test admits the one carriage return of a final CRLF on Windows; the launcher
  was not changed.
- The eight Warnings of 37-REVIEW.md were left out of the gap plan and carried as disclosed debt.
- A Phase 37 test file was repaired at phase close (`5436f413a3`): two `with` targets renamed so
  the v4.1 consumption-record sweep passes.
