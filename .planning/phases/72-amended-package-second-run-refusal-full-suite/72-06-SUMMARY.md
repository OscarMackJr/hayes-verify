---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 06
subsystem: tests (closing packet, gate records, re-pin)
tags: [CR71-IN-02, CR71-IN-03, CR71-IN-08, R72-05, R72-06, R72-06a, R72-08, R72-09, RREG-01]
requires: [72-05]
provides:
  - "_SCOPE_REDIRECTS and _pre_swap_scope_clone() in tests/test_v61_closing_packet.py"
  - "_order_problems_without_o3() derived from gate_order_problems' own source in tests/test_v66_gate_records.py"
  - "record_problems(record, packet, n) with P6 scoped to the record preamble in tests/test_v67_repin.py"
affects: [tests/test_v61_closing_packet.py, tests/test_v66_gate_records.py, tests/test_v67_repin.py]
tech-stack:
  added: []
  patterns: ["R44-113 exec'd source copy with one exact replacement (as _applicability_bound_loosened)"]
key-files:
  created: []
  modified:
    - tests/test_v61_closing_packet.py
    - tests/test_v66_gate_records.py
    - tests/test_v67_repin.py
decisions:
  - "R72-05 / R72-09 / R72-06 / R72-06a applied as ruled; R72-08 closed with no edit"
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 3
---

# Phase 72 Plan 06: CR71-IN-02 / IN-08 / IN-03 test-only Info debt Summary

The v61 clone test and the v66 O3 leg now observe the code they name (an independently written key
set over the clone actually built; an O3-disarmed copy derived from `gate_order_problems`' own
source). The v66 docstring bullet is re-wrapped. `record_problems` lost its dead `digest`
parameter, and P6 is scoped to the record preamble per R72-06a.

## Commits

| Id | Hash | Name-status |
|----|------|-------------|
| C72-IN02 | 17f9c33542 | `M tests/test_v61_closing_packet.py`, `M tests/test_v66_gate_records.py` |
| C72-IN03 | ae8ed188fa | `M tests/test_v67_repin.py` |

PLAN_BASE 1a0644efc3; `git diff --stat 1a0644efc3 HEAD` before this SUMMARY lists only the three test files.

## Rulings applied

- R72-05 (CR71-IN-02), "Fix (Recommended)":
  - v61: `_SCOPE_REDIRECTS: Final[dict[str, object]]` holds the two redirects. `_pre_swap_scope_clone()`
    builds the `types.FunctionType` over `{**_REAL_SCOPE_SECTION.__globals__, **_SCOPE_REDIRECTS}`, and
    `_pre_swap_scope_section` calls it. The clone test keeps the `co_names` assertion and the two
    `p.` identity assertions. It computes `changed` from the built clone's `__globals__` against the
    real ones and asserts `changed == {"blob_at", "sc4_exit"}`, a literal written independently of the
    constant, plus the two identity checks. The autouse fixture is unchanged.
  - v66: the hand copy `_order_without_o3` is deleted. `_order_problems_without_o3()` reads this
    file's bytes and finds `gate_order_problems` with `ast.parse`. It takes `ast.get_source_segment`,
    asserts `problems.append(O3_PROBLEM)` occurs exactly once and replaces it with `pass`. It then
    compiles the result as `<72-06 O3-disarmed copy>` and `exec`s it into `dict(vars(THIS))`
    (`# noqa: S102 -- R44-113 copy`). `import ast` was added. The existing `THIS` is reused and no
    new `sys.modules` binding was added.
- R72-09 (CR71-IN-08), "Fix (Recommended)": the module docstring bullet was re-wrapped so `form: a`
  is no longer at column 0 and every continuation line has the two-space indent. This is a
  docstring-only change in C72-IN02, the same commit as the v66 IN-02 edit. A scratch check showed
  the docstring's word sequence equals PLAN_BASE's (`words equal: True`, max line 95 columns).
- R72-06 (CR71-IN-03), "Fix (Recommended)": the new signature is
  `record_problems(record: str, packet: str, n: int) -> list[str]`. Every caller drops the fourth
  argument, and the `argument` shim and its comment are deleted. `_cases()` keeps its digest
  element for the P7 variants in `_variants`.
- R72-06a (recorded at 001a37e344), option selected verbatim: "Scope P6 to the record preamble (Recommended)" --
  "The Source paragraph must lie in the lines before the first '## ' heading and be the only one
  there. A Source paragraph moved into or after the CP section fails P6. Every existing test stays green."
  P6 now also fires when the one Source line is not in `preamble = lines[:first_heading]`, and its
  message names the preamble. The new `_variants` entry `source_after_section` removes the preamble
  Source line and appends it after the section, with expected count 1 for CP1 and CP2. The
  load-bearing test prints `RED p6_scope AssertionError` from `pytest.raises(AssertionError)` around
  a zero-problems assertion on that variant. The other two R72-06a options were not selected and
  are not implemented.
- R72-08 (CR71-IN-07), "Close as accepted (Recommended)": closed with no edit. The lines it named
  were not touched.

Agent picks (each an agent pick (not a ruling)): the constant and helper names (`_SCOPE_REDIRECTS`,
`_pre_swap_scope_clone`, `_assert_clone_redirects`, `_order_problems_without_o3`, `first_heading`);
the v61 clone helper split `_pre_swap_scope_clone()`; the O3 replacement text `pass`.

## Verification (summary lines verbatim)

- Task 1, `SCRATCH/72-06-t1.txt` (v61 + v66, `-s`): `52 passed in 348.42s (0:05:48)`. The RED grep
  printed 2: `RED scope_redirects AssertionError` and `RED O3 AssertionError`. The existing
  `RED missing_record AssertionError` line also printed.
- Line-length regression (after Task 1 edits): `8 passed in 2.89s`. `ruff check` on each edited
  file reported `All checks passed!`.
- Task 2, `SCRATCH/72-06-t2.txt` (repin, `-s`): `14 passed in 1.22s`. The RED grep printed 1
  (`RED p6_scope AssertionError`).
- Task 2 scratch disarm measurement (not committed; an exec'd copy of `record_problems` with the
  preamble clause removed), for the `source_after_section` variant:
  `CP1 armed 1 disarmed 0 restored 1 real-record 0`, `CP2 armed 1 disarmed 0 restored 1 real-record 0`.
- `git diff --quiet 1a0644efc3 -- .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs`
  exited 0, so no 67 record was edited.
- Task 3 run 1 (v61, v62, v6 closing packets, v66, repin): `1 failed, 139 passed in 706.90s (0:11:46)`.
  The only FAILED line is
  `FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`,
  which is the R71-E1 expected red.
- Task 3 run 2 (demo1b consumption sweep, credential sweep, line-length): `62 passed in 48.63s`.
- Extra run 3, not named by the plan and run as a precaution because v66 now uses `vars`/`exec`
  (v67 consumption sweep): `20 passed in 8.76s`.
- Dispatch check: `PLANS 25` / `PROBLEMS 0`; self-test `COVERAGE OK` / `SELF-TEST 70/70`.
- Porcelain: 266 (= PORC0) before this SUMMARY.

Collected counts before and after are unchanged: v61 42, v66 10, repin 14. No node was added or
removed.

Plan-named outcome changes: none. No existing node changed outcome. The R71-E1 node was red before
this plan and is still red.

## Acceptance greps

`_order_without_o3` in v66: 0. `^form: a` in v66: 0. `^import ast|^from ast` in v61: 0, the same
as PLAN_BASE. `digest: str | None = None` in repin: 0. `as the old vacuous comparison` in repin: 0.

## Deviations from Plan

- [agent pick] The v61 assertions sit in a small helper, `_assert_clone_redirects()`, so the
  armed, disarmed and restored legs call one body. The plan described the assertions inline. The
  checks themselves are as specified.
- [agent pick] In `test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim`, the
  now-unused loop variable `digest` was renamed `_digest`. `test_the_checkpoint_record_check_is_load_bearing`
  gained a `capsys` parameter, used to print the RED line. Node ids are unchanged.
- `record_problems`' preamble is computed in two statements (`first_heading`, then `preamble`) to
  stay within 100 columns. This is equivalent to the plan's one-liner.
- The extra run 3 is described above.

Otherwise the plan was executed as written.

## Threat register

T-72-38 is enforced by the `scope_redirects` leg, T-72-39 by `_order_problems_without_o3` and the
O3 leg, T-72-40 by `source_after_section` and `RED p6_scope`, T-72-41 by the R72-06a verbatim
quote above, and T-72-42 by the git diff exit 0 above.

## Self-Check: PASSED

Commits 17f9c33542 and ae8ed188fa exist. The three modified files exist.
