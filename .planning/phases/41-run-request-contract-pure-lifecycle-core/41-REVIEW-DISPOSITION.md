---
phase: 41-run-request-contract-pure-lifecycle-core
review: 41-REVIEW.md (commit 89652af98b)
date: 2026-10-18
critical_open: 0
warnings_open: 4
---

# Phase 41 — code review disposition

Written by the orchestrator during the unattended `/gsd-execute-phase 41` run. None of the open items
below has been ruled on by the developer; nothing here records a ruling.

| ID | Severity | Disposition | Evidence |
|----|----------|-------------|----------|
| CR41-01 | Critical | **Fixed** (additive test) | `25140402d3` adds `test_each_scope_member_mismatch_is_out_of_scope[commit_sha, profile_digest, target_repository]`. The reviewer's in-memory commit-only mutant went from `69 passed` to `2 failed, 70 passed` (the `profile_digest` and `target_repository` cases). Unmutated: `34 passed` for the file. No src change. |
| WR41-01 | Warning | **Open, no fail-open end to end** | Stage 1 `_ems_authority_path_ok` requires `authority_path == AUTHORITY_PATH`, so `evaluate_request` refuses a wrong path before stage 2. The hazard exists only for a caller invoking `check_profile_and_control_set` directly. Whether to make stage functions private or self-contained is a design choice for the developer or Phase 42. |
| WR41-02 | Warning | **Open, needs a ruling** | Repository URL case and `.git` suffix variants yield different identities and run ids. Canonicalising changes the D41-01 identity contract; this is a contract decision, relevant to Phase 44 idempotency. |
| WR41-03 | Warning | **Open** | `HAND_STRICTER_THAN_SCHEMA` declares only Feb 30; six other window values also disagree with the hand check stricter (leap second, `24:00`, second 61, year 0000, month 00, day 91). No fail-open; widening the declared set changes a pinned test constant, so it is left for the developer. |
| WR41-04 | Warning | **Open, needs a ruling** | An inverted or zero-length window reads `EXPIRED`, not `MALFORMED`. The test pins this behaviour; no ruling covers it. |
| IN41-01..07 | Info | **Open, informational** | See 41-REVIEW.md. IN41-04 (a log whose first entry is RECEIVED derives `None`) and IN41-07 (`run_id_for` mints ids for stage-2-refused requests) are contracts Phases 42 and 44 must honour. |
