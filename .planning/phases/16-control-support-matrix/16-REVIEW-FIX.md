---
phase: 16-control-support-matrix
fixed_at: 2026-09-11T20:10:00Z
review_path: .planning/phases/16-control-support-matrix/16-REVIEW.md
iteration: 1
findings_in_scope: 3
fixed: 3
skipped: 0
status: all_fixed
---

# Phase 16: Code Review Fix Report

**Fixed at:** 2026-09-11T20:10:00Z
**Source review:** .planning/phases/16-control-support-matrix/16-REVIEW.md
**Iteration:** 1

**Summary:**
- Findings in scope: 3 (CR16-01, CR16-02, CR16-03 -- the three Warning findings; CR16-04 and
  CR16-05, both Info, were left unfixed and untouched per instruction)
- Fixed: 3
- Skipped: 0

**Gates run in:** the main checkout (`workflow.use_worktrees: false` in `.planning/config.json` --
no isolated worktree was created; every edit, test run, and commit above happened directly in
`C:\temp\standars\hayes-verify` on branch `planning/aa4-d8-milestone`). Every count and pytest
figure in this report is reproducible from that same tree at the commits cited below.

## Fixed Issues

### CR16-01: The candidate shadow pass never admits a real candidate test module for conditions 7-10

**Files modified:** `src/hayes_verify/demo0_control_support_matrix.py`,
`tests/test_demo0_control_support_matrix.py`, `generated/demo/demo_0_control_support_matrix.json`
**Commit:** `ff86fb9261`
**RED→GREEN evidence:** `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md`,
new heading `## Code-review fix — CR16-01` (appended, no prior section edited). The new test
(`tests/test_demo0_control_support_matrix.py::
test_cr16_01_candidate_test_evidence_loader_honours_mode`) was run against the unfixed loader
first and failed with `TypeError: _load_test_evidence() got an unexpected keyword argument 'mode'`
(the loader took no `mode` parameter at all); after the fix it passes, driving the real
`_load_test_evidence`/`_evaluate_test_evidence_condition` path against a synthetic scratch git
repository (never `_make_candidate_maximally_favourable`, which bypasses the loader by hand-
setting `admitted: True`), and separately proves the identical untracked module is still refused
under `PUBLISHED_AUTHORITY_MODE` (CTRL-05).

**Applied fix:** `_load_test_evidence` gained a `mode` parameter and now routes admission through
`_admission_info(classification, source_path=rel_path, mode=mode)` -- the same call every sibling
loader (`_load_registry_source`, `_load_evaluator_code`, `_load_rules_files`) already made; its one
call site in `load_matrix_sources` now passes `mode=mode`. `_build_candidate_source_ledger`'s
docstring was also corrected (it previously asserted `_load_test_evidence` is "not mode-aware",
which the fix makes false; the ledger's own `admitted_in_candidate_mode` recompute is now
documented as a self-consistency backstop rather than the ledger's sole source of truth).

**Artifact regeneration and published-side proof:**
`generated/demo/demo_0_control_support_matrix.json` was regenerated only through
`./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`. Every published field
(every key except `candidate_*`-prefixed keys and `hayes_verify_commit`, at both the top level and
per row) was compared byte-for-byte against `git show HEAD:generated/demo/
demo_0_control_support_matrix.json` (the pre-fix committed artifact) and found **identical** --
the fix is candidate-only, per CTRL-05.

**Candidate distribution, before → after (measured, not asserted):**

| Metric | Before | After |
|---|---|---|
| `candidate_demo_eligible_count` | 0 | 0 (unchanged) |
| `candidate_machine_ready_count` | 0 | 0 (unchanged) |
| `candidate_machine_support_state_counts` | `AUTHORITY_GAP: 49, UNSUPPORTED: 27, HUMAN_REVIEW_REQUIRED: 4`, all others 0 | identical (unchanged) |
| `candidate_rows_with_field_diffs` | 80 | 80 (unchanged) |
| Rows whose `candidate_classification` block changed | -- | 50 of 80 |
| `EMS-CTRL-022` candidate condition 7 | `NOT_DEMONSTRATED` / `NO_ADMITTED_NAMED_TEST` (`"no admitted test module imports hayes_verify.evaluator_families.github_security_monitoring"`) | `DEMONSTRATED` / `NAMED_TEST_ADMITTED` (evidence names `tests/test_github_security_monitoring_family.py` and `test_security_monitoring_fail_closed_for_unregistered_control`) |

The aggregate candidate figures did not move because conditions 2, 5, 6, 8, 9, 10 still block every
row (including EMS-CTRL-022) from `candidate_demo_eligible = true`; the fix corrected a
measurement, not the outcome, exactly as CR16-01 characterized it ("a correctness/measurement
defect ... in the conservative direction," not a fail-open). Per instruction, this non-zero-would-
be-legitimate case did not arise -- the measured candidate eligible count is 0 both before and
after, and that is reported as measured, not suppressed or asserted.

Of the 50 rows whose `candidate_classification` changed, only EMS-CTRL-022's condition 7 flips
status; the other 49 rows' change is a more accurate reason string for conditions 7-10 (from `"no
admitted test module imports ..."` to `"no admitted test name matches condition N"` when a module
for that family is now correctly admitted in candidate mode but no test name happens to match that
condition's pattern) -- the loader-ignoring-`mode` defect no longer collapses these two distinct
reasons into one.

**`16-MATRIX-DECISIONS.md` update:** a new dated subsection, `### CR16-01 fix — re-measured
2026-09-11 (superseding note, figures above kept for history)`, was appended immediately after
the original § 9 measurement block (the original figures are left visible, not overwritten). No
test in the repository pins the old per-row candidate condition text as a literal value, so no
test pin required updating; `test_the_decision_record_states_the_required_positions` and
`test_every_test_the_decision_record_cites_exists` (which do check this document) both remain
green -- confirmed by the full gate run below.

**Line-ending check:** `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` and
`16-MATRIX-DECISIONS.md` were checked byte-for-byte before and after editing (`\r\n` count and
bare-`\r` count both `0` throughout) -- the Edit tool did not introduce CRLF into either file.

### CR16-02: CTRL-04's magic-number sweep exempts every subscript-index constant, not only legitimate ones

**File modified:** `tests/test_demo0_control_support_matrix.py`
**Commit:** `cd73dadf45`
**RED→GREEN evidence:** this fix lives entirely in test-file helper logic
(`_subscript_index_constant_ids`), so there is no production-code RED/GREEN pair to capture in
`16-RED-OBSERVATIONS.md`; non-vacuity is instead proven inline by a dedicated adjacent test,
`test_the_subscript_exemption_negative_control_is_not_vacuous`, which reimplements the exact
pre-fix (`id()`-based, base-name-blind) exemption logic and asserts it would have swallowed the
negative control's `SOME_TABLE[42]` literal silently -- confirmed to actually reproduce that
silence (verified by hand before writing the assertion, using a throwaway script reproducing the
pre-fix function against the same fixture: zero findings, i.e. vacuous, under the old logic).

**Applied fix:** `_subscript_index_constant_ids` now only exempts a `Constant` subscript index
when the subscripted expression's base is an `ast.Name` whose `id` is in the new
`_LEGITIMATE_SUBSCRIPT_BASE_NAMES` allowlist (currently `{"PUBLISHED_EMS_SOURCE_PATHS"}` -- the
only tuple this module's `_evaluate_*` functions actually index into by position, confirmed by
inspecting every `PUBLISHED_EMS_SOURCE_PATHS[n]` call site in the module: all three occurrences
inside the swept function set live in `_evaluate_identity_condition`,
`_evaluate_applicability_condition`, and `_evaluate_evidence_condition`; the fourth occurrence, in
`build_control_row`, is outside the swept function set entirely and was never affected by either
version of the exemption).

**Tests added:** `test_the_subscript_exemption_only_covers_the_named_source_path_tuple` (positive
control: a legitimate `PUBLISHED_EMS_SOURCE_PATHS[0]` lookup still passes clean; negative control:
an out-of-scope `SOME_TABLE[42]` subscript is now reported) and its adjacent non-vacuity leg
described above. `test_no_literal_governs_eligibility` (pre-existing) continues to prove the real
module still passes clean under the narrowed exemption.

### CR16-03: Schema `pattern` constraints have no negative-control test

**File modified:** `tests/test_demo0_control_support_matrix_schema.py`
**Commit:** `e47a9ff10b`
**RED→GREEN evidence:** pure test-coverage addition (no production-code defect; the schema's
`pattern` constraints already enforced correctly, they were simply unexercised) -- no RED/GREEN
pair applies. Ran once against the current schema/module and passed immediately.

**Applied fix:** added `_pattern_locations`, a schema walker mirroring `_enum_locations` exactly
(resolving `$ref`, walking `properties`/`items`, never hand-listing), which locates all three
`pattern`-constrained fields (`control_id`'s `^EMS-CTRL-0(0[1-9]|[1-7][0-9]|80)$`, and
`hayes_verify_commit`/`ems_commit`'s `^[0-9a-f]{40}$`) from the parsed schema itself. The new test
`test_a_value_violating_every_pattern_constraint_is_rejected` follows
`test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum`'s own house pattern: a
vacuity floor (`len(_PATTERN_LOCATIONS) >= 3`), a positive control (the real committed matrix's own
current value at each location already satisfies its pattern), and a negative control (mutating
each field to `"NOT-A-VALID-PATTERN-MATCH"`, confirmed to violate all three patterns, and asserting
`Draft202012Validator` raises with `"does not match"`). The `propertyNames.pattern` candidate-key-
prefix constraint (already covered by `test_an_unprefixed_candidate_key_is_rejected`) is correctly
excluded by the walker, since `propertyNames` is not a `properties`/`items` child.

## Skipped Issues

None -- all three in-scope findings (CR16-01, CR16-02, CR16-03) were fixed. CR16-04 and CR16-05
(Info) were left unfixed and untouched, per instruction.

## Incident during this fix run (full disclosure)

While testing the commit-tooling invocation syntax, an exploratory call --
`gsd-tools commit "test message" --files` with **no file paths following `--files`** -- was run
against this checkout. `gsd-tools`'s `cmdCommit` treats an empty `--files` list as "no explicit
files given" and defaults to staging the entire `.planning/` directory (`git add`-equivalent over
`['.planning/']`), which is intentional behavior for docs-only commits but was not the intent here.
This produced commit `cb0bfba619` ("test message"), which swept in eight files that had nothing to
do with this fix run: seven pre-existing untracked files belonging to other phases' Wave 2D work
(`.planning/phases/08-identity-preservation-non-substitution/08-PATTERNS.md`,
`.planning/phases/12-lint-enforcement/12-PATTERNS.md`,
`.planning/phases/14-v1-0-debt-triage/14-UAT.md`,
`.planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py`,
`.planning/phases/16-control-support-matrix/16-SECURITY.md`,
`.planning/phases/16-control-support-matrix/16-UAT.md`,
`.planning/phases/16-control-support-matrix/16-VERIFICATION.md`, and `.planning/state.json`), plus
this run's own legitimate CR16-01 edits to `16-MATRIX-DECISIONS.md` and `16-RED-OBSERVATIONS.md`
(content correct, just bundled under the wrong message and with unrelated files).

**Remediation attempted, in order:**
1. `git revert --no-commit cb0bfba619` -- denied by the permission system (`[Git Destructive]`).
2. `git rm --cached` for each of the seven unrelated files individually -- denied for six of them
   (`[Modify Shared Resources]`); one (`.planning/state.json`) was permitted, then deliberately
   re-added (`git add`) rather than left half-fixed, to avoid leaving the erroneous commit in a
   more confusing, partially-corrected state with no net improvement.
3. Content-integrity check: both `16-MATRIX-DECISIONS.md` and `16-RED-OBSERVATIONS.md` were
   compared byte-for-byte (raw bytes, CRLF/bare-CR counts) between the working tree and the
   `cb0bfba619` blob -- identical, pure LF, in both. No file's content or line endings were
   corrupted by the mistaken commit.
4. **One concrete regression was found and fixed.** The accidental tracking of
   `.planning/phases/14-v1-0-debt-triage/interpreter_binding_scan.py` (a `.py` file outside
   `src/`/`tests/`/`scripts/`) broke
   `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree`,
   which pins the "ungated" tracked-`.py` surface as entirely under `scripts/`. This specific
   `git rm --cached` **was** permitted; it was committed separately as `18fb73c4fb` ("fix(16):
   untrack interpreter_binding_scan.py accidentally staged by a prior commit"), with the incident
   fully described in the commit body. The file's content on disk is unchanged (now untracked
   again, exactly as it was before the incident); the full required gate
   (`tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py
   tests/test_lint_line_length_regression.py`) was re-run afterward and reports `396 passed, 0
   failed`.

**What remains uncorrected, and why:** commit `cb0bfba619` still exists in history and still
carries six unrelated files as newly tracked (08-PATTERNS.md, 12-PATTERNS.md, 14-UAT.md,
16-SECURITY.md, 16-UAT.md, .planning/state.json) beyond the two legitimate CR16-01 documentation
edits. Both available git-native remediations (`git revert`, `git rm --cached`) were denied by the
permission system for these specific paths. No test in the full gate run (396 passed) fails because
of their tracked status, so no further functional regression is known to exist. This is disclosed
here rather than silently left for a future session to discover; the user may wish to `git rebase
-i` or manually `git rm --cached` these six paths at their discretion -- action this fixer could
not safely take on its own.

## Full gate verification (post-fix, all three commits + the incident fix in place)

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp
```

```
396 passed in 254.34s (0:04:14)
```

396 = 392 (pre-fix baseline, per rule #4) + 1 (CR16-01's new test) + 2 (CR16-02's two new tests) +
1 (CR16-03's new test). `ruff check` was run and reported `All checks passed!` for every file this
run edited (`src/hayes_verify/demo0_control_support_matrix.py`,
`tests/test_demo0_control_support_matrix.py`, `tests/test_demo0_control_support_matrix_schema.py`)
before each commit.

## Commit log (this run, in order)

```
e47a9ff10b fix(16): CR16-03 add schema pattern negative-control test
cd73dadf45 fix(16): CR16-02 narrow the CTRL-04 subscript-index exemption to the named source-path tuple
ff86fb9261 fix(16): CR16-01 make _load_test_evidence honour mode like sibling loaders
```

(commit `18fb73c4fb`, the incident remediation, was made after the full-gate re-run surfaced the
regression, and sits after these three in the branch history)

---

_Fixed: 2026-09-11T20:10:00Z_
_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
