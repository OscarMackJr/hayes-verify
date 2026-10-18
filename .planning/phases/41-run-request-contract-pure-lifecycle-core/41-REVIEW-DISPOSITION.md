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

## Developer rulings, 2026-10-18 (41-RULINGS-WR.md, c78276808f)

| ID | Ruling (verbatim selection) | Applied |
|----|-----------------------------|---------|
| WR41-01 | "Fix: stage 2 checks path (Recommended)" | `c295c2396f`: `_ems_pin_matches` also compares `authority_path`; new `test_stage_two_alone_refuses_a_wrong_authority_path` fails alone under the pre-fix predicate (1 failed, 38 passed). Closed. |
| WR41-02 | "Defer to Phase 44 (Recommended)" | No change. Byte-exact identity (D41-01) stands; canonicalisation of repository URL case and `.git` is a Phase 44 (idempotency) input. Deferred, not closed. |
| WR41-03 | "Declare all seven (Recommended)" | `8fbc6ab2df`: `OUT_OF_RANGE_INSTANTS` (six values) join both window fields' degenerate values and `HAND_STRICTER_THAN_SCHEMA`; under a shape-only `is_utc_instant` 6 tests fail. Test-only. Closed. |
| WR41-04 | "Accept EXPIRED (Recommended)" | No change; the pinning test is now backed by this ruling. Closed (accepted). |

IN41-01..07 were not asked and are not ruled.
