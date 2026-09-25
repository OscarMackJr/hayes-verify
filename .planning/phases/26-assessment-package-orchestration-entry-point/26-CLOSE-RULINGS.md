# Phase 26 close rulings

**Date:** 2026-09-24
**Given by:** the developer, interactively, through the orchestrator's own AskUserQuestion, after
26-VERIFICATION.md returned `human_needed` (10/11 must-haves, 0 failed; committed e801df0688).

Each question and each selected answer below is reproduced verbatim. The questions were written by
the orchestrator. The selections are the developer's. No agent chose, inferred or completed any
of them.

## R26-01: DI-26-07, the platform evidence instant

**Question:** "DI-26-07: platform evidence records now carry the contracted commit's committer
instant. That was my decision as orchestrator, not a ruling. It keeps D3 at three pointers and
needs no schema change. The alternatives are a per-fixture authored instant, or the run clock read
once, which would need a D3 ruling. Either alternative changes the goldens. What is your ruling?"

**Selected:** "Accept commit instant (Recommended)"

**Effect:** DI-26-07 stops being an orchestrator decision awaiting disclosure and becomes a
developer-accepted choice. No code changes.

## R26-02: PACKAGE-02's run-root clause

**Question:** "PACKAGE-02 says fixture-run packages 'are written under the gitignored
evidence/demo1a_runs/ root'. Today `--run-root` is required and accepts any path; the folder is
only gitignored and off the credential sweep. That is IN-05, which I carried open. How should the
requirement be read?"

**Selected:** "Gap-close IN-05 (Recommended)"

**Effect:** one more gap-closure plan. It defaults the run root to `evidence/demo1a_runs/<run_id>/`
and refuses a path outside it, with a RED-first test. PACKAGE-02 stays ticked, but SC2 is re-verified
after that plan.

## R26-03: DI-26-04, confirmation of an earlier ruling

**Question:** "DI-26-04: STATE and my handoff say you ruled that DI-26-04 'closes open', and that
re-pinning the RECON baseline was rejected. The phase directory holds no verbatim record of that
ruling, only agent statements. I won't author one. Please confirm or correct it; I'll record your
answer verbatim."

**Selected:** "Confirmed as stated"

**Option text as shown to the developer:** "DI-26-04 closes open; the remedy is a dated supersession
record by the baseline's next owner; re-pinning stays rejected."

## R26-04: items carried open at close

**Question:** "Items still open at close: review findings WR-10, IN-01, IN-03 and IN-05 (IN-05
depends on your PACKAGE-02 answer), plus the verifier's new findings: T-26-110 cites no test name,
and --registry and --ems-repository-root are caller-controlled with no threat row. How should these
be handled?"

**Selected:** "Carry as disclosed (Recommended)"

**Effect:** each item is recorded in `deferred-items.md` as open, with its rationale. IN-05 is
excluded from this, because R26-02 gap-closes it.
