# Phase 71 -- Plan-time rulings

**Recorded:** 2026-12-04, during `/gsd-plan-phase 71`, after research (`71-RESEARCH.md`, committed 4d87e7d52a), under
D71-06..08.
- **How the selections were made.** The developer made them through the orchestrator's own AskUserQuestion in the
  main session. No subagent stood between question and answer.
- **What was selected.** Every selection was the option marked "(Recommended)". No free-text notes were given.
- **Scope of each ruling.** Each ruling covers only what its question named.

**Asked under D71-06..08.** These items were put to the developer:
- the Phase 71 seam;
- the items research classed RULING-NEEDED;
- the items whose suggested fix research found stale, wrong or circular;
- the items an agent would otherwise have closed.

**Not asked.** The other in-seam items were not asked. They are fixed as research classifies them in
`71-RESEARCH.md` § Per-item classification, each with its named test or edit:
- CR69-WR-02;
- CR69-IN-01, CR69-IN-05, and the v67 halves of CR69-IN-03/04/07;
- WR66-01, 02, 04, 05, 06, 07, 09, 10 and 11, and IN66-01;
- IN67-02, IN67-03 and IN67-05;
- CR651-W1, CR651-I3, CR651R2-I1, CR651R2-I2 and CR651R3-I1;
- CR70-WR-01..04 and CR70-IN-01, 03, 04, 05, 06 and 07.

**Plan-time agent check (not a ruling).** Research left one open question: does any test pin the run-service reason
codes, so that a new code turns it red? The orchestrator checked and found no such test:
- `tests/aa4_suite_coverage_analyser.py` `MODULE_REASON_PREFIXES` has no `run_service_entry` entry.
- The crash matrix derives the entry globals from source (`test_the_entry_global_names_are_its_source_bindings`).

So the new code `SVC_STORE_RETAINED_OVERLAP` (exit 35) stays as research proposed. The planner must still put every
`tests/test_run_service_*.py` that calls `entry.main` in the post-commit verify set of the plan that edits
`run_service_entry.py`.

## R71-01 -- Phase 71 seam

**Question (verbatim):** "Phase 71 seam (R70-01: appended verbatim to .planning/v6.7-DISPATCH-RULE.md before the
first plan). Research drafted it and the dispatch check accepted it on a scratch copy (check_rule [], self-test 70/70).
No item edits tests/test_ems_v2_decision_reader_purity.py; the WR66-10 pin goes in test_demo1a_profile_boundaries.py.
Which seam?"

**Selected:** "Draft minus reader-purity (Recommended)".

**Option text:** "Adopt research's draft without tests/test_ems_v2_decision_reader_purity.py, which no item edits; it
still runs as an unchanged check."

**Appended to `.planning/v6.7-DISPATCH-RULE.md` (bytes as written):**

```
## Seam -- Phase 71
- existing: `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/riskmvp_fetch.py`, `schemas/run_service_request.schema.json`, `schemas/run_service_manifest.schema.json`, `tests/test_riskmvp_fetch.py`, `tests/test_v66_gate_records.py`, `tests/test_v61_closing_packet.py`, `tests/test_v66_ruled_reds.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_v67_repin.py`, `tests/test_ems_v2_output_regen.py`, `tests/test_run_service_applicability_pin.py`, `tests/test_run_service_entry_gates.py`, `tests/suite_shards.json`
- new: `tests/test_v67_gate_records.py`, `tests/test_v67_run_package.py`, `docs/v67_run_package/RUN_PACKAGE.md`, `docs/v67_run_package/WALKTHROUGH.md`
```

**Measured after the append:**
- The rule file went from 11827 B (sha256 86f30048...e7b0) to 12530 B (sha256 6cd74749...fa76). The append is LF,
  like the rest of the file.
- `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt --self-test` printed `SELF-TEST 70/70`.
- The default run printed `PLANS 4` and `PROBLEMS 0`.

## R71-02 -- WR66-08

**Question (verbatim):** "WR66-08: tests/v62_closing_packet.py render_packet always computes code figures at
packet_commit(root), the last commit touching the packet, with no override, so a re-render uses stale sources. The file
is frozen by R70-03. Fix, carry or close?"

**Selected:** "Carry (Recommended)".

**Option text:** "Leave open to a later milestone; R70-03 freeze stands. The packet is not re-rendered in v6.7."

## R71-03 -- IN66-02

**Question (verbatim):** "IN66-02: tests/v62_closing_packet.py render_packet's docstring still says it is pure over
inputs and committed blobs; it now also reads git log and can raise PacketNotCommittedError. The file is frozen by
R70-03. Fix, carry or close?"

**Selected:** "Carry (Recommended)".

**Option text:** "Leave open with WR66-08; R70-03 freeze stands."

## R71-04 -- IN66-03

**Question (verbatim):** "IN66-03: tests/v62_closing_packet.py render_packet(root=...) resolves the commit in root but
code_figure_lines reads blobs from REPO_ROOT; every caller today uses the default root. The file is frozen by R70-03.
Fix, carry or close?"

**Selected:** "Carry (Recommended)".

**Option text:** "Leave open with WR66-08; R70-03 freeze stands."

## R71-05 -- WR66-03

**Question (verbatim):** "WR66-03: each .planning/v6.6-RULED-REDS.json row's base65_eline_sha256_prefix is checked
only against 66-DIAGNOSIS.md (both written in Phase 66), never against BASE65. The review's first fix (recompute from
BASE65) is STALE: 65-WREG-BASELINE.txt has 0 E-lines. Its second fix (rename the field and docstring) edits a v6.6
ruled record, outside the seam. Fix, carry or close?"

**Selected:** "Fix: docstring only (Recommended)".

**Option text:** "Reword the tests/test_v66_ruled_reds.py docstring to say the prefix is the diagnosis's own claimed
value, not verified against BASE65. The JSON record is untouched and the file is in-seam."

## R71-06 -- CR69-IN-03, v66 copy

**Question (verbatim):** "CR69-IN-03 (v66 copy): the no-instant check in tests/test_v66_run_package.py catches only a
bare 20-character Z instant. The v67 copy in test_v67_run_package.py is fixed in-seam. The v66 file is frozen by
D70-02. Fix, carry or close the v66 copy?"

**Selected:** "Close as won't-fix (Recommended)".

**Option text:** "Close with reason: the v6.6 package is superseded by docs/v67_run_package, whose copy is fixed here,
and D70-02 freezes the v66 files."

## R71-07 -- CR69-IN-04, v66 copy

**Question (verbatim):** "CR69-IN-04 (v66 copy): the 'synthetic' branch of label_problems in
tests/test_v66_run_package.py is never disarmed. The v67 copy gets a load-bearing leg in-seam. The v66 file is frozen
by D70-02. Fix, carry or close the v66 copy?"

**Selected:** "Close as won't-fix (Recommended)".

**Option text:** "Close with reason: the v6.6 package is superseded; the v67 copy is fixed; D70-02 freezes v66."

## R71-08 -- CR69-IN-07, v66 docs half

**Question (verbatim):** "CR69-IN-07 (v66 docs half): docs/v66_run_package/RUN_PACKAGE.md command lines mix a relative
./.venv interpreter with absolute C:/temp/standars/hayes-verify paths. The test half (files actually changed vs
declared) and the v67 docs are fixed in-seam. docs/v66_run_package/** is frozen by D70-02. Fix, carry or close the v66
docs half?"

**Selected:** "Close as won't-fix (Recommended)".

**Option text:** "Close with reason: the v6.6 package is superseded by v67, whose docs are fixed here; D70-02 freezes
v66."

## R71-09 -- CR70-IN-02

**Question (verbatim):** "CR70-IN-02: CLAUDE_PRE_SWAP_COMMIT (1673c996d8) is pinned in four test files, and its
'parent of e1d67fed21' claim is asserted nowhere. Two copies are in tests/test_v61_closing_gate.py and
tests/test_v62_closing_gate.py. Consolidating them into one constant would edit those files; asserting that they are
equal needs no edit. Fix, carry or close?"

**Selected:** "Fix, assert-only (Recommended)".

**Option text:** "In tests/test_v67_run_package.py: assert git rev-parse e1d67fed21^ equals the full SHA, that both are
ancestors of HEAD, and that the other three copies equal it, read by AST without editing those files."

## R71-10 -- CR69-IN-02

**Question (verbatim):** "CR69-IN-02: src/hayes_verify/riskmvp_fetch.py has a mutable module-level _sleep seam,
documented in source as an agent pick. The review's alternative (pass sleep as a kwarg) is WRONG here: it breaks the
_REAL_SLEEP identity assertion in tests/test_riskmvp_fetch.py (~:1870). Fix, carry or close?"

**Selected:** "Close: accepted (Recommended)".

**Option text:** "Close as accepted design, citing the in-source comment and the _REAL_SLEEP identity test that guards
the binding."

## R71-11 -- IN67-01

**Question (verbatim):** "IN67-01: the X67-13 disarm-leg expected strings in tests/test_ems_v2_output_regen.py embed
tree-hash literals. The review's 'derive them from _tree_bytes' fix is CIRCULAR, since it proves nothing. Its
alternative is a structural assertion: the path-prefix set and the 'before X..' markers, plus a negative control. Fix,
carry or close?"

**Selected:** "Fix: structural assertion (Recommended)".

**Option text:** "Replace the hash literals with structural assertions plus a negative control, in the harness
(in-seam, not a regen candidate)."

## R71-12 -- CR651-W2

**Question (verbatim):** "CR651-W2: CHAINLEG (test_the_admission_chain_is_load_bearing in
tests/test_ems_v2_output_regen.py) hard-codes sizes, hash prefixes and the admitted-path set, so the next ruled
ADMISSION_CHAIN row breaks it. The same circularity as IN67-01 applies to 'derive'. Fix, carry or close?"

**Selected:** "Fix: structural, with IN67-01 (Recommended)".

**Option text:** "Assert that each chained row reproduces its admitted blob and that the chain is ordered, instead of
absolute sizes and hashes; keep a negative control. Same plan as IN67-01."

## R71-13 -- CR651R2-W2 and CR651-I1

**Question (verbatim):** "CR651R2-W2 and CR651-I1 are mutually exclusive. R2-W2 says EXACTLEG[broad_except] in
tests/test_run_service_applicability_pin.py no longer shows the broad handler matters; its record-key plant is already
refused earlier by R65.1-08, so its fix is STALE. I1 says _applicability_bound in run_service_entry.py
isinstance-checks the manifest; making it type(manifest) is dict removes the last single-clause plant R2-W2 could use.
Which way?"

**Selected:** "Fix I1, close R2-W2 (Recommended)".

**Option text:** "Exact-type the manifest with a plant (in-seam). Close R2-W2: the handler is defence in depth and its
plant is refused earlier by R65.1-08."

## R71-14 -- IN67-04

**Question (verbatim):** "IN67-04: docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json carries an embedded
approval block naming the Phase 23 ruling of 2026-09-19, copied as ruled by R67-05. The review says no fix is required,
optionally a sibling pointer record citing CP2 e02f8faa8d. The profile file is digest-pinned. Fix, carry or close?"

**Selected:** "Close: per R67-05 (Recommended)".

**Option text:** "Close with reason: R67-05 ruled the copy verbatim and the file is digest-pinned; CP2 is recorded in
.planning/."

## R71-15 -- CR651-I2

**Question (verbatim):** "CR651-I2: the record_pair leg in tests/test_run_service_applicability_pin.py loosens two
clauses together, so `type(record) is not dict` is defence in depth, not a gate (disclosed by D65.1-03). The review
says no fix is required; optionally note in the AST test that `record` is pinned for form. Fix, carry or close?"

**Selected:** "Fix: add the note (Recommended)".

**Option text:** "Add a comment beside EXACT_TYPE_SUBJECTS saying `record` is pinned for form, not as a gate
(in-seam). The comment must not duplicate any EXACTLEG clause text."

## Summary for the planner

| Item | Ruling | Disposition |
|---|---|---|
| WR66-08, IN66-02, IN66-03 | R71-02..04 | carry (R70-03 freeze stands) |
| WR66-03 | R71-05 | fix: docstring in `tests/test_v66_ruled_reds.py` only; JSON record untouched |
| CR69-IN-03, CR69-IN-04 (v66 copies) | R71-06, R71-07 | close as won't-fix (v67 copies fixed in-seam) |
| CR69-IN-07 (v66 docs half) | R71-08 | close as won't-fix (test half and v67 docs fixed in-seam) |
| CR70-IN-02 | R71-09 | fix, assert-only, in `tests/test_v67_run_package.py` |
| CR69-IN-02 | R71-10 | close as accepted design |
| IN67-01, CR651-W2 | R71-11, R71-12 | fix: structural assertions plus negative control, one plan |
| CR651-I1 / CR651R2-W2 | R71-13 | fix I1; close R2-W2 |
| IN67-04 | R71-14 | close per R67-05 |
| CR651-I2 | R71-15 | fix: comment beside `EXACT_TYPE_SUBJECTS` |

## R71-16 -- WR66-11

**Asked after the planner, not with R71-01..15.** The planner found that research had classed WR66-11 in-seam by
mistake (a D71-08 stale/wrong-fix item), so the orchestrator asked it after plan writing, before any dispatch.

**Question (verbatim):** "WR66-11 (Phase 66 review): tests/test_demo1a_profile_boundaries.py is admitted to READER_NAMERS_TESTS, so a later `from hayes_verify import ems_v2_decision_reader` added to it would pass the not-wired gate silently. The review's fix 1 (an AST check in tests/test_ems_v2_decision_reader_purity.py) edits a file the R71-01 seam leaves out; its fix 2 (remove the token from the boundaries file) turns test_no_other_test_module_names_the_decision_reader red. Research classed it in-seam by mistake; the planner found this. Fix, carry or close?"

**Selected:** "Fix in-seam self-check (Recommended)".

**Option text:** "Plan 71-07 Task 3: add a self-check in tests/test_demo1a_profile_boundaries.py that refuses any Import/ImportFrom of the reader and any importlib/__import__ call naming it, with an in-memory plant. The seam and the purity file are unchanged."

No free-text notes were given. The selection was made through the orchestrator's own AskUserQuestion in the main
session on 2026-12-04, while the developer's instruction "continue unattended using recommendations" was in force. That
instruction does not cover new rulings, so this one was asked.
