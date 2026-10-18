---
phase: 41-run-request-contract-pure-lifecycle-core
date: 2026-10-18
source: the orchestrator's own AskUserQuestion, one question per call, in the /gsd-execute-phase 41 session
covers: WR41-01, WR41-02, WR41-03, WR41-04 (41-REVIEW.md, 89652af98b) and nothing else
---

# Phase 41 — developer rulings on the open code-review warnings

The developer asked in session: "let's rule on the open warnings and run the full test suite". Each
ruling below covers only what its own question named.

## WR41-01, header "WR41-01" (verbatim)

**Question:** WR41-01: check_profile_and_control_set (stage 2) is public, and called on its own it
ignores authority_path. A full run via evaluate_request still refuses a wrong path at stage 1. How
should this be ruled?

**Selection (verbatim):** "Fix: stage 2 checks path (Recommended)"

## WR41-02, header "WR41-02" (verbatim)

**Question:** WR41-02: the request identity is byte-exact, so `https://github.com/oscarmackjr-twg/RiskMVP`,
`.../riskmvp` and `.../RiskMVP.git` get three different digests and run ids. Note that the real target
is mixed-case (RiskMVP), so a lowercase-only rule would refuse it. How should this be ruled?

**Selection (verbatim):** "Defer to Phase 44 (Recommended)"

## WR41-03, header "WR41-03" (verbatim)

**Question:** WR41-03: in tests/test_run_service_authorization.py, HAND_STRICTER_THAN_SCHEMA declares
only Feb 30 as a window value where the hand check is stricter than the schema. The reviewer found six
more: a leap second, 24:00, second 61, year 0000, month 00 and day 91. None of them fails open. How
should this be ruled?

**Selection (verbatim):** "Declare all seven (Recommended)"

## WR41-04, header "WR41-04" (verbatim)

**Question:** WR41-04: an authorization whose window is inverted (end before start) or zero-length is
refused SVC_AUTHORIZATION_EXPIRED, not SVC_AUTHORIZATION_MALFORMED. It is refused either way, and a
current test pins EXPIRED. How should this be ruled?

**Selection (verbatim):** "Accept EXPIRED (Recommended)"

## Not covered by these rulings

- The governed six-shard full suite: the developer's instruction "run the full test suite" is the
  decision to run it (41-HUMAN-UAT.md item 2); its result is recorded separately when measured.
- IN41-01..07 (Info): not asked, not ruled.
