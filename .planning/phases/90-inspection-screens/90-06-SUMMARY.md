---
phase: 90-inspection-screens
plan: 06
subsystem: demo6-console
tags: [RCVIEW-01, D90-06, D90-09, R90-P2, RCBND-03, RCBND-04]
requires:
  - "90-05: core collects 39, boundary 20; shard-6 1930 / unsharded 10334; the guarded reads and the records map"
provides:
  - "src/hayes_verify/demo6_console.py: control_detail, review_run_id and the private helper _cited_entries"
  - "tests/test_demo6_console_boundary.py: FORBIDDEN_REACH_EXEMPT, the exempt keyword of forbidden_reach_problems, test_the_only_consumption_reach_is_the_read_only_ledger_call"
  - "tests/test_demo6_console_core.py: 3 tests for Control Detail and the ledger lookup; shard-6 1934, unsharded 10338"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "a citation that fails to resolve is one coded entry; the rest of the detail still resolves"
    - "a forbidden-reach exemption is an exact (needle, whole identifier) pair, never a substring"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-06-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Developer ruling R90-P2 'Narrow the needle (Recommended)' applied as worded: one exempt read-only call"
  - "Disclosures 2-5 of 90-06-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 25 min
completed: 2026-12-17
---

# Phase 90 Plan 06: Control Detail and the review's ledger entry Summary

The console core now has its last two reads. `control_detail` returns the `build_results` row of one manifest control
and, for each cited record, its citation, its origin and the value it resolves to. A citation that fails to resolve
gets its own coded entry, and the other entries still resolve. `review_run_id` finds a review's run from the store's
ledger entry for its authorization id. It goes through the store reader, so the link survives a restart. The
RCBND-03 sweep exempts exactly that one read-only call, as developer ruling R90-P2 states. A named test pins it.

BASE = `fd109a91d08838a2abeb99e7f4e18fcef14ef70f`. Plan commit cc2e57f13d, plan sha256
`8b9777d4ed89c7a4dcf87ee3ecad906e69f08447daba5f7a13e993bd19b2ebef` (confirmed before Task 1).
`grep -c "def report_download" src/hayes_verify/demo6_console.py` printed `1`. `consumption` was 0 in every
`src/hayes_verify/demo6_console*.py` before Task 1.

## Commits

| Commit | Kind | Content |
|---|---|---|
| 73d1103f9c | test (Task 1, RED) | inert `control_detail` and `review_run_id`, each marked `# 90-06 skeleton`; `FORBIDDEN_REACH_EXEMPT` and the `exempt` keyword (inert); 3 RED core tests and 1 RED boundary test; shard row 1930 -> 1934, unsharded 10334 -> 10338 |
| b91e08c931 | feat (Task 2) | the two reads, the one `store.read_consumption(` call, the private helper `_cited_entries`; skeleton comments removed; module docstring names D90-06, D90-09, R90-P2 and Disclosures 3-5 |
| (this commit) | docs | 90-06-SUMMARY.md |

`git show --name-status --format=`: 73d1103f9c lists exactly `M` of the four Task 1 files. b91e08c931 lists exactly
`M src/hayes_verify/demo6_console.py`.

## Decisions honoured (verbatim from 90-CONTEXT.md)

- **D90-06: A review finds its run from the store ledger.**
  - The review pages read the store's consumed record for the review's `authorization_id`, through the store reader,
    never by a raw path. The record holds the `run_id`, so the review links to Run Status.
  - There is no new console record, and no review-to-run state held in memory. This survives a restart.
  - With no ledger entry, the review shows "not started".
- **D90-09: Control Detail resolves each citation.**
  - The page shows the `build_results` row:
    - outcome and display;
    - condition codes;
    - mismatch detail;
    - applicability source;
    - accounting state and reason;
    - origin.
  - Then, for each cited record:
    - its citation;
    - its origin from `cited_record_origins`;
    - the value it resolves to through `resolve_store_citation`.
  - A citation that fails to resolve gets its own coded row, and the rest of the page still renders.
  - **Display:** each resolved value is JSON with sorted keys, indented, in an escaped `<pre>`. It is capped at a fixed
    byte size, the planner names the figure, and a visible "truncated at N bytes" note is shown. The full value is in
    the results JSON export.

This plan delivers the core half of each. The pages, the display cap and the "not started" view are 90-08 and 90-09.

## Developer ruling R90-P2 (a ruling, not a pick)

Question as asked: "R90-P2: D90-06 has a review find its run through `store.read_consumption`, but the RCBND-03
forbidden-reach sweep refuses any `consumption` identifier in the console. Which route?"

Selection (verbatim): "Narrow the needle (Recommended)". Option text: exempt exactly the `read_consumption` call, with
a named call-site test that pins it as the one read-only use. This follows D90-06 as written.

As applied: `FORBIDDEN_REACH_NEEDLES` is unchanged (`retained`, `consumption`, `publish_v67`,
`install_network_block`). `forbidden_reach_problems` skips a hit only when `(needle, whole flagged text)` is in
`FORBIDDEN_REACH_EXEMPT = frozenset({("consumption", "read_consumption")})`.
`test_the_only_consumption_reach_is_the_read_only_ledger_call` pins the following:
- the only `consumption` identifier across the four console modules is `read_consumption`, in `demo6_console`;
- it is one `ast.Attribute` on the name `store`, and that attribute is the `func` of one `ast.Call`;
- the call has no positional argument, no `**`, and exactly the keywords `authorization_id`, `repository_root` and
  `store_root`.

Plants of `consumption=`, `read_consumption_all` and `publish_v67_consumption_record` are still flagged, and bare
`store.read_consumption` is not. The in-memory leg runs with `exempt=frozenset()` and flags the real core source.
It prints RED line `reach_exemption`. No `consumption` keyword is passed anywhere.

## Agent picks (Q8), not rulings

Disclosures 2-5 of 90-06-PLAN.md, as implemented:

2. **Exemption form.** The constant and the `exempt` keyword are as above: exact pair equality, never a substring test.
3. **Citations.** The control is found in the package by `control_id`, never by its manifest position. Entry `m` has
   the citation `citations.store_citation(run_id, "package.json", "controls", k, "cited_records", m)`. It is resolved by
   `citations.resolve_store_citation(citation, run_records)` over 90-05's records map. A run with no package has no
   entries.
4. **Origins.** `labels.cited_record_origins(package=..., manifest=..., fixture_manifest=...)[control_id][m]`. A
   `LabelRefused` refuses the whole detail with its code and an empty detail.
5. **Ledger lookup.** `review_run_id` calls `read_review` first, then reads the ledger entry for
   `review["authorization_id"]`. The local names are `ledger_entry` and `entry_record`.

Also from the plan's truths (agent pick, Q8): a ledger entry whose `run_id` is not a well-formed run id answers
`CONSOLE_RUN_UNKNOWN`. A store refusal of the ledger answers its `STORE_*` code with an empty detail.

Executor-level picks (Q8), not rulings:
- The per-entry loop sits in a private helper `_cited_entries(found, manifest, control_id, row)`. `control_detail`
  keeps the guard, the control-id check, `_build_results` and the C7 arm. The helper has no `try` of its own and is
  reached only from inside `control_detail`'s C7 `try`.
- Each entry is a dict with the keys `citation`, `origin`, `code` and `value`. The detail value is
  `{"row": row, "citations": tuple(entries)}`.
- `review_run_id` also treats a ledger document that is not a JSON object as a malformed run id
  (`CONSOLE_RUN_UNKNOWN`). The store reader already refuses a non-canonical record, so this arm cannot be reached
  today.
- Test helpers `_control_ids`, `_fail_first_resolve` and `_recording_reader` were added to the core test file. The
  unknown-review case uses the well-formed id `"REV-" + "0" * 32`.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD fd109a91d0, plan sha256 8b97..ebef, `def report_download` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch, after 73d1103f9c and after b91e08c931 |
| process check | 0 | 0 before every run |
| core / boundary collected before | 39 / 20 | 39 / 20 (before any edit) |
| core / boundary collected after | 42 / 21 | 42 / 21 |
| shard-6 / unsharded | 1930 / 10334 -> 1934 / 10338 | `shard-6 1930 10334` before; `1934` / `10338` after |
| Task 1 RED core | exit 1, `3 failed, 39 passed` | exit 1, `3 failed, 39 passed in 7.43s` |
| Task 1 RED boundary | exit 1, `1 failed, 20 passed` | exit 1, `1 failed, 20 passed in 5.61s` |
| non-assertion / forbidden grep | 0 / 0 | 0 / 0 |
| skeleton count Task 1 / Task 2 | 2 / 0 | 2 / 0 |
| Task 2 green (core + boundary) | `63 passed`; RED line `reach_exemption` 1 | exit 0, `63 passed in 14.41s`; 1 |
| clean run: controls, cited entries, largest resolved value | 21, 24, at most 125 bytes | 21, 24, 125 bytes (`90-06-probe.txt`, after Task 2) |
| `consumption` lines: core, records, pages, server | 1, 0, 0, 0 | 1, 0, 0, 0 |
| `retained` or `publish_v67` in the core | 0 | 0 |
| `store.read_consumption(` in the core | 1 | 1 |
| `FORBIDDEN_REACH_NEEDLES` | unchanged | unchanged (the four needles) |
| closure pins | unchanged (no import added) | unchanged; the verify set's closure tests pass |
| core import lines | 19 | 19 |

`noqa` in `demo6_console.py` went from 12 to 14. These are the two new C7 arms, each with the module's precedent
comment. No figure was pre-registered for this count. The starting values given at dispatch (RESULT_CODES 29, STAGES
6, EXPLANATIONS 37, closure and tops pins) are untouched: this plan edits none of those files.

## Evidence lines

- RED (`C:/temp/v80-p90/90-06-red-core.txt`, `90-06-red-boundary.txt`):
  - `FAILED tests/test_demo6_console_core.py::test_control_detail_resolves_each_cited_record - AssertionError: EMS-CTRL-009`
  - `FAILED tests/test_demo6_console_core.py::test_a_citation_that_fails_to_resolve_gets_its_own_code - AssertionError: EMS-CTRL-009`
  - `FAILED tests/test_demo6_console_core.py::test_review_run_id_reads_the_ledger_entry - AssertionError: assert 'CONSOLE_STAGE_ERROR' == 'CONSOLE_OK'`
  - `FAILED tests/test_demo6_console_boundary.py::test_the_only_consumption_reach_is_the_read_only_ledger_call - AssertionError: assert [] == ['read_consumption']`
- post1 (`tests/test_suite_shard_partition.py` on the RED commit): exit 0, `11 passed in 1.72s`.
- green (core, boundary): exit 0, `63 passed in 14.41s`.
- verify set (the 14 nodes of Task 2): exit 0, `320 passed in 84.04s`, with no `FAILED` or `ERROR` line. No figure
  was pre-registered for this total. 90-05's set was 328, but it also held `tests/test_demo5_report_hygiene.py`,
  which this plan's set does not name.
- walk: `DANGLING 0`.
- ruff check on every edited `.py` file: `All checks passed!`. The edited files hold no non-ASCII character and no
  tab. `demo6_console.py` has no line over 100 columns.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit. Its result goes to the orchestrator.

## Threat rows (90-06-PLAN.md T-90-42..49)

Each `mitigate` row names a test that exists in the tree at b91e08c931 and passed in the green run and the verify set:
- T-90-42, T-90-43: `test_the_only_consumption_reach_is_the_read_only_ledger_call`. The verify set also includes
  `test_console_core_never_names_the_forbidden_reach`.
- T-90-44: `test_review_run_id_reads_the_ledger_entry`.
- T-90-45: `test_control_detail_resolves_each_cited_record`.
- T-90-46: `test_a_citation_that_fails_to_resolve_gets_its_own_code`.
- T-90-47 is `accept` (D90-06 as written).
- The figures table covers T-90-48 (non-assertion 0, forbidden grep 0) and T-90-49 (porcelain 266, exact
  name-status, shard 1934 / 10338).

## Deviations from Plan

None that change behaviour or a figure. No STOP was reached. The private helper `_cited_entries` and the
non-object ledger arm are executor-level picks, listed above.

## Known Stubs

None. Both Task 1 skeleton markers are removed (count 0).

## Self-Check: PASSED

- Files exist: the four modified paths and this SUMMARY.
- Commits exist: 73d1103f9c, b91e08c931.
