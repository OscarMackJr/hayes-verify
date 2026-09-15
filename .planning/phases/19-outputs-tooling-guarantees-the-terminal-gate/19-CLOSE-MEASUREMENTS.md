# Phase 19 -- Close Measurements

Date: 2026-09-14. HEAD at measurement start: `5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60`. Sections are
appended in order as each is measured; nothing here is carried forward from an earlier plan's
SUMMARY.

## A. D17-03 and D17-02 re-runs at Phase 19 close (D19-11)

Command 1, verbatim:

```
$ ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check; echo "EXIT=$?"
{"added": [], "changed": [], "checked_at_head_commit": "5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60", "claim_scope": "unchanged since the Phase 17 snapshot at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit": "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}
EXIT=0
```

Command 2, with the path list printed from the constant rather than retyped:

```
$ ./.venv/Scripts/python.exe -c "import hayes_verify.demo0_execution_path_reconciliation as m; print('\n'.join(m.EVALUATE_CLOSURE_PATHS))"
src/hayes_verify/__init__.py
src/hayes_verify/cli.py
src/hayes_verify/collectors.py
src/hayes_verify/contracts.py
src/hayes_verify/evaluators.py
src/hayes_verify/orchestration.py
src/hayes_verify/provenance.py

$ git diff --quiet 85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- src/hayes_verify/__init__.py src/hayes_verify/cli.py src/hayes_verify/collectors.py src/hayes_verify/contracts.py src/hayes_verify/evaluators.py src/hayes_verify/orchestration.py src/hayes_verify/provenance.py; echo "EXIT=$?"
EXIT=0
```

Result, as measured: the committed `demo_0_evaluator_code_manifest.json` matches the live tree
(`status: MATCH`), and the tracked `evaluate` closure is byte-identical to `v2.1`'s
`85ddb92825ec5f6484c425fdd9d34ec68057b6d9` (`git diff --quiet` exits 0). Neither check reports a
difference, so there is nothing to record as `found` and nothing further was done to the tree.

MANIFEST_CHECK_STATUS: MATCH
MANIFEST_CHECK_EXIT: 0
CLOSURE_DIFF_EXIT: 0

## B. Regeneration at close

1. The committed `generated/demo/demo_0_summary.json` and
   `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` were copied to a scratch directory
   before either CLI ran.
2. `./.venv/Scripts/python.exe -m hayes_verify.demo0_summary` (`EXIT=0`), then
   `./.venv/Scripts/python.exe -m hayes_verify.demo0_report` (`EXIT=0`).
3. The old and new summaries were compared through `strip_volatile_fields`, additionally ignoring
   `hayes_verify_commit`, `reconciliation_evidence.hayes_identity.commit`, and the matching
   `key_provenance` citation (none of the `key_provenance` entries embed the commit value itself,
   only a pointer/command string naming where it is read from, so no further entry needed removal).
4. The old and new reports were compared through `mask_volatile_claims`, additionally masking the
   rendered Hayes commit claim (`generated/demo/demo_0_summary.json#/hayes_verify_commit`).

Differing pointers, verbatim (summary comparison):

```
/reconciliation_evidence/counter_evidence/2/commands/0/command
/reconciliation_evidence/counter_evidence/3/commands/0/command
```

Both are the `MERGES` and `PUSHES` counters' own `commands[0].command` narration strings, which
embed the live `head_commit` and the resulting walked-commit count
(`hayes_verify.demo0_summary`'s `measure_pushes`/`measure_merges`, per `19-07-SUMMARY.md`'s "the
PUSHES/MERGES commit walk this plan's real seeded builds re-run each time"). HEAD moved from
`de218c681ae74095f1c22fa4670e35a5a15a91d8` (the committed summary's build-time HEAD, itself already
stale relative to the intervening `19-07` commits) to
`5b3aa3744c983e0a17a3b6b8c340e5d20b5cec60` between the two builds; the walked-commit count moved
from 378 to 384 accordingly (0 merge commits in both). This is the same field the
`VOLATILE_FIELD_POINTERS` allowlist exists to cover in kind -- a build-time-dependent narration
string -- but the allowlist is pinned to exact JSON pointers under `reconciliation_evidence` for
`built_at_utc` and the EMS dirty-path fields, and does not currently name
`counter_evidence[*].commands[*].command`. This difference is recorded here as required rather
than absorbed into the allowlist or treated as a fix target: this plan's prohibitions forbid
fixing a byte-identity or manifest difference, and widening the volatile allowlist is a Task 1
finding to disclose, not an in-scope code change under this plan's file list. Both counters'
`value` (0) and `rung` (2) are identical between builds; only the narration text moved. The
report shows the identical drift as plain diffed text at the same two command lines (not a
`(source: ...)` citation, so `mask_volatile_claims` does not touch it, and it was not additionally
masked).

New terminal block, as regenerated:

- `DEMO_0_STATUS`: `BLOCKED`
- `BLOCKING_REASON`: `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`
- `SOURCE_CONTROL_SEMANTICS_CHANGED`: `0` (rung 1)
- `LIVE_ASSESSMENTS_EXECUTED`: `UNRESOLVED` (rung 3)
- `EXTERNAL_REPOSITORIES_MODIFIED`: `0` (rung 2)
- `PUSHES`: `0` (rung 2)
- `MERGES`: `0` (rung 2)

Existing evaluator and control semantics unchanged: yes. Derived from § A's two exit statuses
(`MANIFEST_CHECK_EXIT=0`, `CLOSURE_DIFF_EXIT=0`, `MANIFEST_CHECK_STATUS=MATCH`) and the
regenerated `SOURCE_CONTROL_SEMANTICS_CHANGED` counter (`0`).

SEMANTICS_UNCHANGED: yes

## Task 1 third verify (T-19-50) -- re-run and porcelain check

`PHASE19_CLOSURE_COMMITS` (`git log --format='%h' 1f1d46ed45..HEAD -- <EVALUATE_CLOSURE_PATHS>`):
empty -- no Phase 19 commit touched the tracked evaluate closure.

## C. Node-ID survival against v2.1 (D19-39)

Commands and `EXIT=` lines, verbatim (scratch directory `$S`, created by `mktemp -d`, outside the
repository; the `v2.1` tag's dereferenced commit is `85ddb92825ec5f6484c425fdd9d34ec68057b6d9`):

```
$ S=$(mktemp -d)
$ git archive --format=tar -o "$S/v21.tar" v2.1; echo "EXIT=$?"
EXIT=0
$ mkdir "$S/v21" && tar -xf "$S/v21.tar" -C "$S/v21"; echo "EXIT=$?"
EXIT=0
$ ( cd "$S/v21" && /c/temp/standars/hayes-verify/.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider tests ) > "$S/v21-collect.txt" 2>&1; echo "EXIT=$?"
EXIT=0
$ ./.venv/Scripts/python.exe -m pytest --collect-only -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19 > "$S/live-collect.txt" 2>&1; echo "EXIT=$?"
EXIT=0
```

**v2.1 collected count against the 1305 baseline.** `1318 tests collected in 2.50s` -- 13 more than
the `13.1-02-SUMMARY.md` figure (1305 passed, 0 failed, at commit `4bb7b4788e`). Explained from the
repository's own history, not the collection output alone: `4bb7b4788e` (the 13.1 close commit
that produced 1305) is an *earlier* commit than `v2.1`'s own `85ddb92825ec5f6484c425fdd9d34ec68057b6d9`
-- `git log --oneline 4bb7b4788e..85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- tests/` lists 46
intervening commits (Phase 14, "v1.0 debt triage"), each adding or modifying tests between the
13.1 baseline and the `v2.1` tag point. The 1305 figure is a full-suite *pass* count at an earlier
commit, not a `v2.1`-collect-only count; the 13-test increase is consistent with, though not a
literal line-by-line reconciliation of, that intervening test-adding history. No stronger claim is
made than "explained by intervening commits, not investigated function-by-function."

**Live collected count.** `2432 tests collected in 5.93s` -- substantially larger than the v2.1
count because the live tree carries every test file added since `v2.1` (Phases 14 through 19, plus
the large body of untracked Wave 2D test files already present in this working tree per the
session's own git-status snapshot).

**Collection errors from either run.** None. Neither `v21-collect.txt` nor `live-collect.txt`
contains an `ERROR` line, a "errors during collection" summary, or any exit code other than 0.

**`missing = v21 - live`** (raw node-ID string set difference, parameters included, before any
`parse_node_id`-style suffix drop): **count 1**, full list:

```
tests/test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused[C:\Users\OMack\AppData\Local\Temp\tmp.Bv2xyD7Ma3\v21\tests\test_aa4_evidence_contract.py-expected_target2]
```

This is recorded as a finding and not absorbed into an "empty missing" narrative, per this task's
own instruction. Context, not an excuse: this parametrize case's third parameter is the test
module's own `__file__` path (visible in the live collection's corresponding entry, which reads
`tests/test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused[C:\temp\standars\hayes-verify\tests\test_aa4_evidence_contract.py-expected_target2]`
-- same function, same two other parametrize cases identical in both collections, only this one
parameter's *value* differs because it is constructed from the file's own filesystem location,
which is necessarily different between the `$S/v21` extraction directory and the live repository
root). The committed baseline list (§ below) preserves this exact v2.1-side string unchanged; Task
2 D's `parse_node_id` drops the trailing `[...]` suffix before resolving a node by file and
function, so this specific parametrize-value mismatch does not by itself cause
`survival_failures` to report the function as absent -- but the raw string-level `missing` count
above is reported as measured, at 1, not silently reconciled to 0 here.

**Stated limitation.** v2.1 collection (`$S/v21/tests`) imports this repository's *current*
`hayes_verify` package via its editable install, not `v2.1`'s own `src/`. Node IDs are collection-
time properties of the test files' source text (function names, parametrize decorator literals)
plus whatever the imported library resolves at collection time; this is not a `v2.1` test *run*.

## The baseline list

`.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-V2_1-NODE-IDS.txt`: the 1318
v2.1 collected node IDs, sorted, one per line, LF, trailing newline -- written verbatim from the
`v21-collect.txt` parse above, including the one path-embedding parametrize ID discussed above.

## RED leg (observed uncaught, before `tests/test_demo0_suite_baseline_survival.py` was trusted)

Three synthetic cases, run directly against `survival_failures` before the corresponding pytest
test wrapped them. First, two synthetic cases against the live repository root:

```
>>> survival_failures(
...     ["tests/test_demo0_summary.py::test_this_function_does_not_exist",
...      "tests/test_file_that_does_not_exist.py::test_x"],
...     repository_root=REPO_ROOT,
... )
CASE_1_2_FAILURES 2
RED tests/test_demo0_summary.py::test_this_function_does_not_exist: FUNCTION_NOT_FOUND: test_this_function_does_not_exist
RED tests/test_file_that_does_not_exist.py::test_x: FILE_NOT_FOUND: tests/test_file_that_does_not_exist.py
```

Second, a `tmp_path` copy of `tests/test_demo0_summary.py` with
`test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery` renamed to
`..._renamed` in the copy, checked against the ORIGINAL (unrenamed) node ID:

```
>>> survival_failures(
...     ["tests/test_demo0_summary.py::test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery"],
...     repository_root=<tmp_path with the renamed copy>,
... )
CASE_3_FAILURES 1
RED tests/test_demo0_summary.py::test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery: FUNCTION_NOT_FOUND: test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery
```

All three synthetic cases were reported as failures, as expected, before
`test_the_survival_check_reports_a_deleted_or_renamed_test` was written to re-assert them
permanently. The GREEN leg (`survival_failures` over the full 1318-entry committed baseline
against the live repository root) was also run uncaught first and returned `[]` before
`test_every_v2_1_test_node_still_exists_in_the_live_tree` was trusted.

No AST-invisible node (a test the live collection in step A contains but the AST walk cannot see,
for example one generated without a literal `def`) was found. No checkpoint was required.

## D. tests/ diff audit since v2.1 (D19-39)

`git diff --name-status v2.1..HEAD -- tests/`, verbatim:

```
A	tests/test_demo0_authority_record.py
A	tests/test_demo0_authority_record_schema.py
A	tests/test_demo0_component_discovery.py
A	tests/test_demo0_component_reuse_matrix.py
A	tests/test_demo0_component_reuse_matrix_mutation_kills.py
A	tests/test_demo0_component_reuse_matrix_schema.py
A	tests/test_demo0_control_support_matrix.py
A	tests/test_demo0_control_support_matrix_mutation_kills.py
A	tests/test_demo0_control_support_matrix_schema.py
A	tests/test_demo0_execution_path_reconciliation.py
A	tests/test_demo0_execution_path_reconciliation_mutation_kills.py
A	tests/test_demo0_execution_path_reconciliation_schema.py
A	tests/test_demo0_external_target_criteria.py
A	tests/test_demo0_external_target_criteria_schema.py
A	tests/test_demo0_git_reader.py
A	tests/test_demo0_phase_governance.py
A	tests/test_demo0_population_gate.py
A	tests/test_demo0_population_gate_mutation_kills.py
A	tests/test_demo0_report.py
A	tests/test_demo0_review_dispositions.py
A	tests/test_demo0_runtime_gap_matrix.py
A	tests/test_demo0_runtime_gap_matrix_mutation_kills.py
A	tests/test_demo0_runtime_gap_matrix_schema.py
A	tests/test_demo0_source_classifier.py
A	tests/test_demo0_summary.py
A	tests/test_demo0_summary_mutation_kills.py
A	tests/test_demo0_summary_schema.py
A	tests/test_demo0_terminal_determinism.py
A	tests/test_demo0_terminal_gate_no_ruling.py
A	tests/test_demo0_terminal_refusals.py
M	tests/test_portfolio_enforced_claim_gate.py
```

Count per status: **30 `A`, 1 `M`**. Every entry is `A` except the single `M` predicted at planning
time (`19-08-PLAN.md`'s `<interfaces>` block) and confirmed here by measurement, not assumed from
that prediction.

**The one `M` entry**, its commit log (`git log --format='%h %ad %s' --date=short v2.1..HEAD --
tests/test_portfolio_enforced_claim_gate.py`), verbatim:

```
30e3f25a4b 2026-09-13 feat(19-01): tracer -- seven inputs to a written summary to a fifteen-section report
c548e0769c 2026-09-12 feat(18-03): pre-register REUSE-02's three runtime-gap criteria, deriving no status
f35c009efa 2026-09-12 feat(18-01): declare, discover, classify, derive and write the REUSE-01 component reuse matrix
020ee79804 2026-09-12 feat(17-04): quote section 11 criteria, exclude four roadmap names, BLOCKED class
f35d7cd362 2026-09-11 feat(17-01): derive evaluate closure, prove v2.1 byte identity, snapshot untracked evaluator code
19ba36d92b 2026-09-11 feat(16-01): build published-authority control support matrix
30afb959a0 2026-09-10 feat(15-09): widen enforced-claim gate to demo0_*.py (D15-12)
```

**Removed lines, one `CLASSIFIED` line per removed line of `git diff --no-color v2.1..HEAD --
tests/test_portfolio_enforced_claim_gate.py`** (20 removed lines; a removed line is any line
beginning `-` after the file's first `@@` hunk header, so the `---` file header is excluded):

```
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -# The two glob stems D11-11's eight-module surface spans. Kept as its own named constant so the
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -# two literal `.glob(...)` calls inside `_swept_module_files` below can be asserted, at runtime,
CLASSIFIED STEM_SET_WIDENING tests/test_portfolio_enforced_claim_gate.py -_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str]] = ("portfolio_*.py", "stream_*.py")
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -# derived -- a pin that compared a derivation to itself would prove nothing.
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    """Every `src/hayes_verify/portfolio_*.py` or `src/hayes_verify/stream_*.py` module, derived
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    from the tree rather than a hand-written enumeration -- the "derive from a glob, assert it
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    non-empty" discipline `tests/test_portfolio_phase_governance.py::_portfolio_module_files`
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    already uses, widened to both stems. The `set()` union is required because a file could in
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    principle match both globs at once, which would otherwise double-count it."""
CLASSIFIED STEM_SET_WIDENING tests/test_portfolio_enforced_claim_gate.py -    discovered = set(src_dir.glob("portfolio_*.py")) | set(src_dir.glob("stream_*.py"))
CLASSIFIED STEM_SET_WIDENING tests/test_portfolio_enforced_claim_gate.py -    assert _SWEPT_MODULE_STEM_GLOBS == ("portfolio_*.py", "stream_*.py"), (
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -        "the two literal glob calls above drifted from the declared _SWEPT_MODULE_STEM_GLOBS tuple"
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -    caught rather than passing green over nothing. The separate `len(...) == 8` assertion catches
CLASSIFIED NARRATION_WIDENING tests/test_portfolio_enforced_claim_gate.py -    the orthogonal failure mode: a stem that gained a second, duplicate path on disk."""
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -        f"swept module surface drifted from the declared eight -- missing: {sorted(missing)}, "
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -    assert len(discovered_files) == 8, (
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -        f"expected exactly 8 swept module files, found {len(discovered_files)}: "
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -    real against the eight swept modules rather than only against synthetic in-test sources. Every
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -    assert len(files) == 8, (
CLASSIFIED COUNT_LITERAL_WIDENING tests/test_portfolio_enforced_claim_gate.py -        f"expected exactly 8 swept module files, found {len(files)} -- a sweep that reached "
```

**Findings.** None. Every non-`A` entry is the single, predicted `M`; no `D` or `R` status exists;
no removed line above is classified `UNJUSTIFIED`. Per this task's own instruction, an
`UNJUSTIFIED` line or a `D`/`R` status would each require its own `FINDING <path> <reason>` line
here -- none is required because none exists. Override 9 permits `tests/test_portfolio_enforced_
claim_gate.py` to change only in its stem set, count and widening narration; the 20 removed lines
above fall entirely within those three categories (10 `NARRATION_WIDENING`, 3 `STEM_SET_WIDENING`,
7 `COUNT_LITERAL_WIDENING`), consistent with -- but independently measured against, not assumed
from -- that override and the `19-08-PLAN.md` planning-time prediction of "23 A, 1 M" (now 30 A
after this phase's own additions, 1 M unchanged). Per T-19-60's threat register disposition, which
class each line as widening rather than an existing assertion's stem set, is a judgement this task
records for a human reader to re-check, not something the enforcing verify (T-19-48) independently
adjudicates -- T-19-48 enforces only that every removed line is present, verbatim, with one of the
four class tokens, and that every non-`A`/`UNJUSTIFIED` path carries a `FINDING` line.

## E. Pre-gate environment and prediction (D19-36, D19-37)

Date: 2026-09-14. HEAD at measurement start: `87b4a3377e9c26c2db3b22bb6d3aa72e63edb3b2`. Not performed
yet at this point: the removal ruling (Task 2) and the qualifying run (Task 3).

### The pre-registered collection

Command 1, obtaining the drive-absolute output path (a scratch directory outside the repository):

```
$ S=$(mktemp -d); cygpath -m "$S/pregate-collect.txt"
C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt
```

An earlier attempt at this same step crashed the Bash tool's underlying shell before any command
ran (a Cygwin `add_item` fatal error, unrelated to pytest or this repository) and left no output
file; the path above is from the successful retry, the only attempt whose collection command
actually ran.

Command 2, the collection itself, run once:

```
$ ./.venv/Scripts/python.exe -m pytest --collect-only -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19 > "C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt"
```

The file's `N tests collected` summary line and its `EXIT=` line, verbatim:

```
2435 tests collected in 5.96s
EXIT=0
```

PREGATE_COLLECT_INVOCATION: ./.venv/Scripts/python.exe -m pytest --collect-only -q -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19 > "C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt"
PREGATE_COLLECT_OUTPUT_PATH: C:/Users/OMack/AppData/Local/Temp/tmp.Pxsw9hQmAN/pregate-collect.txt
PREGATE_COLLECTED: 2435

### `.pytest-temp*` directories at the repository root

Command:

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
/c/temp/standars/hayes-verify/.pytest-temp-18
/c/temp/standars/hayes-verify/.pytest-temp-19
EXIT=0
```

**`.pytest-temp/`** (not stray -- gitignored):

```
$ git -C /c/temp/standars/hayes-verify check-ignore -v .pytest-temp; echo "EXIT=$?"
.gitignore:9:.pytest-temp/	.pytest-temp
EXIT=0
$ git -C /c/temp/standars/hayes-verify ls-files -- .pytest-temp | head -1
(empty)
$ du -sh /c/temp/standars/hayes-verify/.pytest-temp
417K	/c/temp/standars/hayes-verify/.pytest-temp
$ find /c/temp/standars/hayes-verify/.pytest-temp -type f | wc -l
129
```

First contents (`find -maxdepth 3 | head -100`): standard pytest `tmp_path`-fixture output under
test-name-prefixed scratch directories -- for example
`test_an_empty_evidence_set_res0/scratch_repo/.git`, `test_a_row_whose_aggregate_dis0/good.json`,
`test_only_a_top_level_test_fun0/{test_method.py,test_nested.py,test_top.py}`.

**`.pytest-temp-18/`** (STRAY -- not ignored, predates this phase):

```
$ git -C /c/temp/standars/hayes-verify check-ignore -v .pytest-temp-18; echo "EXIT=$?"
EXIT=1
$ git -C /c/temp/standars/hayes-verify ls-files -- .pytest-temp-18 | head -1
(empty)
$ du -sh /c/temp/standars/hayes-verify/.pytest-temp-18
389K	/c/temp/standars/hayes-verify/.pytest-temp-18
$ find /c/temp/standars/hayes-verify/.pytest-temp-18 -type f | wc -l
128
```

First contents: the same fixture-name shape as `.pytest-temp/` above (for example
`test_an_empty_evidence_set_res0/scratch_repo/.git`, `test_a_row_whose_aggregate_dis0/good.json`,
`test_only_a_top_level_test_fun0/{test_method.py,test_nested.py,test_top.py}`).

**`.pytest-temp-19/`** (STRAY -- not ignored; created by this phase's own per-file runs, and grown
further by this task's own collection above):

```
$ git -C /c/temp/standars/hayes-verify check-ignore -v .pytest-temp-19; echo "EXIT=$?"
EXIT=1
$ git -C /c/temp/standars/hayes-verify ls-files -- .pytest-temp-19 | head -1
(empty)
$ du -sh /c/temp/standars/hayes-verify/.pytest-temp-19
268M	/c/temp/standars/hayes-verify/.pytest-temp-19
$ find /c/temp/standars/hayes-verify/.pytest-temp-19 -type f | wc -l
1789
```

First contents: DEMO-0 fixture output (`demo_0_authority_record.json`,
`demo_0_control_support_matrix.json`, `demo_0_component_reuse_matrix.json`,
`demo_0_evaluator_code_manifest.json`, `demo_0_execution_path_reconciliation.json`,
`demo_0_external_target_criteria.json`, `demo_0_runtime_gap_matrix.json` under numbered scratch
directories) plus generic scratch-repo/`tmp_path` fixture shapes.

**Stray directories** (every `.pytest-temp-*` name, excluding the gitignored `.pytest-temp`):
`.pytest-temp-18`, `.pytest-temp-19`.

### Running python processes

```
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
$ tasklist | grep -ic python
0
```

Python process count: **0**.

HEAD: `87b4a3377e9c26c2db3b22bb6d3aa72e63edb3b2`.

### Prediction

Collected N: **2435** (the value on the `PREGATE_COLLECTED` marker above). If every stray
directory (`.pytest-temp-18`, `.pytest-temp-19`) is removed before the run, the predicted
qualifying-run result is: failures exactly the two accepted-residual node IDs --
`tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
and
`tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
-- and passed `N - 2` = **2433**, less any skipped.

The D19-36 criterion, quoted from `16-MATRIX-DECISIONS.md` § 11 in kind and restated in this
plan's own terms: passed at least 1305, and every failure within the two named node IDs.

Not performed yet: the removal ruling (Task 2) and the qualifying run (Task 3).

## F. Developer ruling on removal (D19-37)

Date: **2026-09-14**.

**Relay path.** The developer ruled interactively in the orchestrating session, through the
orchestrator's own `AskUserQuestion` tool. That ruling is relayed into this continuation
executor's dispatch prompt verbatim; it therefore does not, and will not, appear anywhere in this
executor's own tool-call transcript. Per CLAUDE.md's "Relayed checkpoint rulings trip the
poisoning flag" guidance, that absence is the relay mechanism operating as designed, not evidence
of fabrication. This record adds no interpretation beyond restating the two selections below;
nothing here is authored, inferred, or embellished by this executor.

**Form.** Two labelled option selections (`AskUserQuestion` choices), not typed free-text prose.

**Question 1** (header "Remove dirs"):

> 19-09 Task 2 (blocking checkpoint, your ruling): which stray .pytest-temp-* directories may be
> removed before the single full-suite run? § E lists two. .pytest-temp-18/ is not ignored,
> untracked, 128 files, and predates Phase 19 (last written 2026-09-13). .pytest-temp-19/ is not
> ignored, untracked, 1789 files, 268M, created by this phase's own test runs. The gitignored
> .pytest-temp/ is not stray and not on the list. The plan takes the run only if no stray directory
> remains.

Offered options, in order: `.pytest-temp-18 .pytest-temp-19` / `.pytest-temp-18` /
`.pytest-temp-19` / `none`. No option was marked recommended.

Selected, verbatim: **`.pytest-temp-18 .pytest-temp-19`**

**Question 2** (header "Python procs"):

> Should any python process be left running for the run? § E measured 0 python processes, and the
> plan also requires none running when the run starts.

Offered options, in order: `None should be running` / `Leave one running`.

Selected, verbatim: **`None should be running`**

**What this record does and does not claim.** The approved names for removal are exactly
`.pytest-temp-18` and `.pytest-temp-19` — no other name, and nothing beyond what the two
selections above say. No python process is to be left running for the run. This section is
committed before Task 3 touches any directory, so history shows the ruling precedes the removal.

## G. Removal and post-check

**Per-name checks, before removal.** For each name § F approved, and only those names: the name
matches `^\.pytest-temp-[A-Za-z0-9_-]+$`, `git ls-files -- <name>` prints nothing, and the name
appears in § E's stray list.

```
$ echo ".pytest-temp-18" | grep -E '^\.pytest-temp-[A-Za-z0-9_-]+$' && echo "PATTERN OK"
.pytest-temp-18
PATTERN OK
$ git ls-files -- .pytest-temp-18 | head -1
(empty)
```
`.pytest-temp-18` is in § E's stray list. All three checks pass.

```
$ echo ".pytest-temp-19" | grep -E '^\.pytest-temp-[A-Za-z0-9_-]+$' && echo "PATTERN OK"
.pytest-temp-19
PATTERN OK
$ git ls-files -- .pytest-temp-19 | head -1
(empty)
```
`.pytest-temp-19` is in § E's stray list. All three checks pass.

**Removal commands, verbatim:**

```
$ rm -rf -- "/c/temp/standars/hayes-verify/.pytest-temp-18"; echo "EXIT=$?"
EXIT=0
$ rm -rf -- "/c/temp/standars/hayes-verify/.pytest-temp-19"; echo "EXIT=$?"
EXIT=0
```

**Post-removal listing and process check, re-run verbatim:**

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
EXIT=0
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
$ tasklist | grep -ic python
0
```

Only the gitignored `.pytest-temp/` remains; no `.pytest-temp-*` stray directory is left. The
running python process count is 0. The D19-37 precondition — no stray `.pytest-temp-*` directory
remains and no python process is running — is met. The qualifying run proceeds in § H.

## H. The run

**Obtaining the output path**, a scratch directory outside the repository:

```
$ S2=$(mktemp -d); cygpath -m "$S2/full-suite.txt"
C:/Users/OMack/AppData/Local/Temp/tmp.k5v0Zqbcs8/full-suite.txt
```

**Free RAM measured before starting**, PowerShell:

```
$ (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB
16.9736938476563
```

16.97 GB free, above the 8 GB floor. The run was started.

**The single full-suite run (D19-38), started once in the background:**

FULL_SUITE_INVOCATION: ./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19-full > "C:/Users/OMack/AppData/Local/Temp/tmp.k5v0Zqbcs8/full-suite.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.k5v0Zqbcs8/full-suite.txt"
FULL_SUITE_OUTPUT_PATH: C:/Users/OMack/AppData/Local/Temp/tmp.k5v0Zqbcs8/full-suite.txt

The output file was polled for its `EXIT=` line (never re-launched) via bounded wait loops well
under the 600-second no-output watchdog. The record was not edited while the suite ran.

**Pytest's own final summary line, every `FAILED` line, the runtime, and the `EXIT=` line, verbatim:**

FULL_SUITE_SUMMARY: 3 failed, 2432 passed in 776.17s (0:12:56)
FULL_SUITE_FAILED: FAILED tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository
FULL_SUITE_FAILED: FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FULL_SUITE_FAILED: FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module

Runtime: 776.17s (0:12:56). `EXIT=1`, read from the output file's own final line, never from a
piped command's exit code.

### D19-36 comparison

- **Passed:** 2432, against the criterion's floor of at least 1305 — met.
- **Collected total:** the output file carries no `N tests collected` line (a normal `-q` run, not
  `--collect-only`, does not print one); the collected total is derived by arithmetic from pytest's
  own summary line as passed + failed = 2432 + 3 = **2435**, which equals § E's `PREGATE_COLLECTED`
  prediction of 2435 exactly.
- **Each `FAILED` node ID against the two accepted-residual IDs:**
  - `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
    — one of the two accepted-residual IDs. Matches.
  - `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
    — the other accepted-residual ID. Matches.
  - `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
    — **not** one of the two accepted-residual IDs. This is a failure outside the residual: a
    finding, investigated below, never absorbed into the residual and never fixed by widening
    anything.

**Finding: a third failure outside the accepted residual.** The credential sweep's own docstring
(`tests/test_aa4_suite_credential_sweep.py`) states its assertion in two parts: first, that
`offenders == {}` (no credential/key-material pattern found outside the pinned exclusion set);
second, that the observed unreadable-path set exactly equals `_PINNED_UNREADABLE_PATHS` (WR-G09,
an exact accounting, "never a proportional allowance"). The traceback's `>` marker points only at
the second assertion (`assert skipped_set == pinned_unreadable`); the first assertion
(`assert offenders == {}`) is shown as already-executed context, not as the failing line — **no
credential or key material was found.** The failure is purely an unaccounted-for skip: the
observed unreadable-path set gained 45 new entries not present in `_PINNED_UNREADABLE_PATHS`, all
of them under `.pytest-temp-19-full/` — the single full-suite run's own mandatory `--basetemp`,
which this plan's own action text requires to exist and be left un-removed once the run finishes
(it is recorded, not deleted, later in this section). Zero entries left `_PINNED_UNREADABLE_PATHS`
("no longer unreadable: []").

**Targeted per-file investigation**, per this task's own instruction, run with
`--basetemp=.pytest-temp-19` (never re-running the full suite):

```
$ ./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository --basetemp=.pytest-temp-19; echo "EXIT=$?"
```

Result: the same failure reproduces in isolation, against the same second assertion, for the same
reason — `.pytest-temp-19-full/` still exists on disk (this plan does not remove it) and its
content is what the sweep newly finds unreadable. `offenders == {}` is not the failing assertion
here either; no credential or key material was found in isolation. This confirms the failure is
not an artifact of full-suite collection order or of the two directories § F approved for removal
(`.pytest-temp-18`, `.pytest-temp-19` — both already gone before the run started, per § G); it is
caused by `.pytest-temp-19-full/`, a directory this plan's own action text requires the run to
create and requires this section to record as left in place, not removed.

**What this finding is not.** It is not evidence that `.pytest-temp-18`/`.pytest-temp-19`
survived, were recreated, or were left with unremoved content — § G's post-removal listing already
confirmed neither remained before the run. It is not a defect in `_scan_surface_collecting_skips`
or in `_PINNED_UNREADABLE_PATHS` that this plan is positioned to fix: this plan's prohibitions
forbid widening the credential sweep's allowlist, and `tests/test_aa4_suite_credential_sweep.py`
is not in this plan's `<files>` list. It is recorded here as a finding for a later plan or the
human reviewer, exactly as this task's action text requires ("investigate... record what they
show, and leave the verdict UNMET").

**Verdict.** The verdict is `MET` only when the output file exists and agrees, passed is at least
1305, the summary reports no errors, and every failed node ID is one of the two accepted-residual
IDs. The third failed node ID (`test_no_real_credential_or_key_material_in_the_repository`) is not
one of those two IDs, so the verdict is:

D19_36_VERDICT: UNMET

**Reason:** one failure — the credential sweep's read-accounting assertion — falls outside the two
accepted-residual node IDs. It is a genuine finding (an unaccounted skip under the run's own
mandatory basetemp), not a defect in the run, the record, or the removal ruling. It is not added
to the residual and the credential sweep's allowlist is not widened.

### `.pytest-temp*` after the run

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
/c/temp/standars/hayes-verify/.pytest-temp-19-full
EXIT=0
```

`.pytest-temp-19-full/` (the run's own basetemp) and the gitignored `.pytest-temp/` now exist and
were not removed. The targeted per-file investigation above used `--basetemp=.pytest-temp-19`,
which pytest did not leave behind as a directory after that single-test run completed (confirmed:
`.pytest-temp-19` is absent from the listing above). No directory beyond what § F named was ever
removed; no directory the developer did not name was touched.

NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW is reached and not performed; no outcome of it is recorded here.

## I. Gap-closure close re-runs (G4): Phase 17 checks, source surface and fresh builds

HEAD: `65aad235bef76d57f19d65fcd1842baabc2555c3` (plans 19-10 and 19-11 both landed; STATE.md-only
tracking commit on top).

Command 1, verbatim:

```
$ ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check; echo "EXIT=$?"
{"added": [], "changed": [], "checked_at_head_commit": "65aad235bef76d57f19d65fcd1842baabc2555c3", "claim_scope": "unchanged since the Phase 17 snapshot at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit": "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}
EXIT=0
```

Command 2, with the path list printed from the constant rather than retyped, then the closure diff:

```
$ ./.venv/Scripts/python.exe -c "import hayes_verify.demo0_execution_path_reconciliation as m; print(chr(10).join(m.EVALUATE_CLOSURE_PATHS))"
src/hayes_verify/__init__.py
src/hayes_verify/cli.py
src/hayes_verify/collectors.py
src/hayes_verify/contracts.py
src/hayes_verify/evaluators.py
src/hayes_verify/orchestration.py
src/hayes_verify/provenance.py

$ git diff --quiet 85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- src/hayes_verify/__init__.py src/hayes_verify/cli.py src/hayes_verify/collectors.py src/hayes_verify/contracts.py src/hayes_verify/evaluators.py src/hayes_verify/orchestration.py src/hayes_verify/provenance.py; echo "EXIT=$?"
EXIT=0
```

The printed seven paths equal those in the plan's `<interfaces>` block exactly.

Command 3, verbatim (expected to print nothing, per the plan's own action text):

```
$ git log --format=%h d626dcdc6b..HEAD -- src/hayes_verify/__init__.py src/hayes_verify/cli.py src/hayes_verify/collectors.py src/hayes_verify/contracts.py src/hayes_verify/evaluators.py src/hayes_verify/orchestration.py src/hayes_verify/provenance.py
```

(no output)

Command 4, this task's third `<verify>` one-liner (the gap closure's source surface), verbatim:

```
$ ./.venv/Scripts/python.exe -c "import subprocess,sys; out=sorted(subprocess.run(['git','diff','--name-only','d626dcdc6b..HEAD','--','src/'],capture_output=True,text=True,check=True).stdout.split()); exp=['src/hayes_verify/demo0_report.py','src/hayes_verify/demo0_summary.py']; print('SRC_CHANGED_SINCE_D626DCDC6B', out, 'EQUALS_GAP_SURFACE', out==exp); sys.exit(0 if out==exp else 1)"; echo "EXIT=$?"
SRC_CHANGED_SINCE_D626DCDC6B ['src/hayes_verify/demo0_report.py', 'src/hayes_verify/demo0_summary.py'] EQUALS_GAP_SURFACE True
EXIT=0
```

Command 5, this task's fourth `<verify>` one-liner (the summary build comparison), verbatim:

```
$ ./.venv/Scripts/python.exe -c "import json,sys,tempfile,pathlib; from hayes_verify import demo0_summary as s; K=['/hayes_verify_commit','/reconciliation_evidence/hayes_identity/commit','/reconciliation_evidence/counter_evidence/2/commands/0/command','/reconciliation_evidence/counter_evidence/3/commands/0/command']; o=pathlib.Path(tempfile.mkdtemp())/'demo_0_summary.json'; rc=s.main(['--output',str(o)]); new=s.strip_volatile_fields(json.loads(o.read_text(encoding='utf-8'))); old=s.strip_volatile_fields(json.loads(s.DEFAULT_OUTPUT_PATH.read_text(encoding='utf-8'))); [s._delete_json_pointer(x,k) for x in (new,old) for k in K]; same=new==old; print('BUILD_EXIT', rc, 'EQUAL_OUTSIDE_THE_KNOWN_BUILD_TIME_SET', same); sys.exit(0 if rc==0 and same else 1)"; echo "EXIT=$?"
BUILD_EXIT 0 EQUAL_OUTSIDE_THE_KNOWN_BUILD_TIME_SET True
EXIT=0
```

Every differing pointer, listed with a scratch script outside the repository (in the session scratchpad, never under this checkout) that builds a fresh summary, applies `strip_volatile_fields`
to both the fresh build and the committed file (without additionally deleting the four known
build-time pointers), flattens both records to leaf JSON-pointer/value pairs, and prints every
pointer whose value differs -- the same comparison § B made by hand, re-run mechanically:

```
$ ./.venv/Scripts/python.exe "<scratchpad>/19-12-diff-pointers.py"
BUILD_EXIT 0
DIFFERING_POINTERS_COUNT 4
DIFFERING_POINTER /hayes_verify_commit
DIFFERING_POINTER /reconciliation_evidence/counter_evidence/2/commands/0/command
DIFFERING_POINTER /reconciliation_evidence/counter_evidence/3/commands/0/command
DIFFERING_POINTER /reconciliation_evidence/hayes_identity/commit
```

These four pointers are exactly the set the plan's `<interfaces>` pre-registered and exactly the
set § B recorded (its own two `counter_evidence` narration pointers, plus `/hayes_verify_commit`
and `/reconciliation_evidence/hayes_identity/commit`, which § B additionally masked/ignored rather
than listing under "Differing pointers"). Re-measured here, not assumed: **equals § B's known set,
yes.**

Command 6, this task's fifth `<verify>` one-liner (the committed report is a fresh build byte for
byte), verbatim:

```
$ ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_demo0_report.py::test_the_committed_report_is_a_fresh_build_byte_for_byte"
.                                                                        [100%]
1 passed in 0.38s
```

**Regeneration.** Step 5 exited 0 and step 6 passed with 1 test passed, no failure and no error, so
19-03's regeneration rule is not triggered. Nothing under `generated/demo` or `docs/demo` was
regenerated. Confirmed:

```
$ git status --porcelain -- generated/demo docs/demo; echo "EXIT=$?"
EXIT=0
```

(no output; the working tree under those two paths is unchanged)

GAP_MANIFEST_CHECK_STATUS: MATCH
GAP_MANIFEST_CHECK_EXIT: 0
GAP_CLOSURE_DIFF_EXIT: 0
GAP_SUMMARY_OUTSIDE_KNOWN_SET: none
GAP_REGENERATED: no

Existing evaluator and control semantics unchanged by the gap closure: yes. Derived from commands
1-3 only: the manifest-check status is `MATCH` with `EXIT=0`, the `evaluate` closure's seven
`EVALUATE_CLOSURE_PATHS` files are byte-identical to the `v2.1` tag (`EXIT=0`), and `git log`
over those same seven paths since `d626dcdc6b` prints nothing -- no commit in the gap closure
touched an evaluator or control-semantics file.

§§ A-H, including § H's run and its UNMET verdict, are unchanged by this section.

## J. Gap-closure DEMO-0 gate (G3 precondition)

Task 1's commit; plans 19-10 and 19-11 both landed underneath it, no change since.

GAP_GATE_HEAD: `b9976b4b040bfb2d83d1400659c56be3721c8c95`

Free RAM measured before starting, PowerShell:

```
$ (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB
17.6953163146973
```

17.70 GB free, above the 6 GB floor. `tasklist //FI "IMAGENAME eq python.exe" //NH` printed
`INFO: No tasks are running which match the specified criteria.` before each of the three legs
below; each leg was started only after the previous leg's output file carried its `EXIT=` line,
confirmed by re-running that same `tasklist` check.

### PASS1 -- `tests/test_demo0_terminal_determinism.py` alone

GAP_GATE_PASS1_INVOCATION: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_terminal_determinism.py > "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass1.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass1.txt"`
GAP_GATE_PASS1_OUTPUT_PATH: `C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass1.txt`
GAP_GATE_PASS1_SUMMARY: `14 passed in 88.39s (0:01:28)`

File tail, verbatim:

```
..............                                                           [100%]
14 passed in 88.39s (0:01:28)
EXIT=0
```

### PASS2 -- `tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --deselect tests/test_demo0_terminal_determinism.py`

GAP_GATE_PASS2_INVOCATION: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_portfolio_enforced_claim_gate.py tests/test_demo0_*.py --deselect tests/test_demo0_terminal_determinism.py > "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass2.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass2.txt"`
GAP_GATE_PASS2_OUTPUT_PATH: `C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/demo0-gate-pass2.txt`
GAP_GATE_PASS2_SUMMARY: `1119 passed, 14 deselected in 656.72s (0:10:56)`

File tail, verbatim:

```
........................................................................ [ 96%]
.......................................                                  [100%]
1119 passed, 14 deselected in 656.72s (0:10:56)
EXIT=0
```

### LINE_LENGTH -- `tests/test_lint_line_length_regression.py`

GAP_GATE_LINE_LENGTH_INVOCATION: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py > "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/line-length.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/line-length.txt"`
GAP_GATE_LINE_LENGTH_OUTPUT_PATH: `C:/Users/OMack/AppData/Local/Temp/tmp.l2SV1N5f7n/line-length.txt`
GAP_GATE_LINE_LENGTH_SUMMARY: `8 passed in 1.17s`

File tail, verbatim:

```
........                                                                 [100%]
8 passed in 1.17s
EXIT=0
```

**Measured against the `<interfaces>` prediction (14, 1119, 8), as measurement rather than
target.** PASS1 measured 14, matching exactly. PASS2 measured 1119 passed (14 deselected),
matching exactly -- the prediction's own derivation holds: 1071 baseline + 37 grid nodes
(19-10 Task 1, `tests/test_demo0_terminal_refusals.py`) + 6 new report parameters (19-11 Task 1,
`tests/test_demo0_report.py`, 29 -> 35) + 3 mutation kills (19-10 Task 2, M19-32..M19-34) + 2
mutation kills (19-11 Task 2, M19-35..M19-36) = 1071 + 37 + 6 + 3 + 2 = 1119. LINE_LENGTH
measured 8, matching exactly. No difference from the prediction to explain.

All three legs are green: each reports a nonzero passed count and no failed or error count in
pytest's own final summary line, and each output file's own `EXIT=` line reads `EXIT=0`.

§§ A-H, including § H's run and its UNMET verdict, and § I, are unchanged by this section.

## K. Gap-closure run 2 -- pre-gate environment and prediction (D19-36, D19-37, D19-38 as amended 2026-09-15)

§ H's run and its `D19_36_VERDICT: UNMET` remain on the record unchanged; the developer's ruling of
2026-09-15 (Question 3) authorizes one more qualifying run, recorded in §§ K-N, which replaces
nothing.

Date: 2026-09-15. HEAD at measurement start: `87aaae3c65bbe72e68f83d6279440b6320afa07f`. Not
performed yet: the run 2 removal ruling (Task 2) and qualifying run 2 (Task 3).

### Precondition: 19-12 Task 2's DEMO-0 gate re-checked at this HEAD

This task's first `<verify>` one-liner (19-12 Task 2's own record-verify one-liner, re-run
unmodified against the committed § J) was run before anything else. Its printed line and exit,
verbatim:

```
$ ./.venv/Scripts/python.exe -c "<19-12 Task 2's own record-verify one-liner, unmodified>"; echo "EXIT=$?"
TIED {'PASS1': True, 'PASS2': True, 'LINE_LENGTH': True} FILE_AGREES {'PASS1': True, 'PASS2': True, 'LINE_LENGTH': True} GREEN {'PASS1': True, 'PASS2': True, 'LINE_LENGTH': True} SUMMARIES {'PASS1': ['14 passed in 88.39s (0:01:28)'], 'PASS2': ['1119 passed, 14 deselected in 656.72s (0:10:56)'], 'LINE_LENGTH': ['8 passed in 1.17s']} HEAD_IS_CURRENT_FOR_GAP_FILES True HEAD_CONTAINS_GAP_FIXES True PREFIX_UNCHANGED True CR 0
EXIT=0
```

The precondition holds: the DEMO-0 gate at a HEAD carrying both fixes is recorded green. Run 2's
preparation proceeds.

### G-2 check before the collection

```
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
```

### The pre-registered collection (run 2)

Command, obtaining the drive-absolute output path (a scratch directory outside the repository):

```
$ S=$(mktemp -d); cygpath -m "$S/pregate-collect-r2.txt"
C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt
```

Command, the collection itself, run once, with no `--basetemp`:

```
$ ./.venv/Scripts/python.exe -m pytest --collect-only -q -p tests.aa4_suite_netblock > "C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt"
```

The file's `N tests collected` summary line and its `EXIT=` line, verbatim:

```
2483 tests collected in 6.30s
EXIT=0
```

R2_PREGATE_COLLECT_INVOCATION: ./.venv/Scripts/python.exe -m pytest --collect-only -q -p tests.aa4_suite_netblock > "C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt"
R2_PREGATE_COLLECT_OUTPUT_PATH: C:/Users/OMack/AppData/Local/Temp/tmp.HgFceY4PzL/pregate-collect-r2.txt
R2_PREGATE_COLLECTED: 2483

### `.pytest-temp*` directories at the repository root

Command:

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
/c/temp/standars/hayes-verify/.pytest-temp-19-full
EXIT=0
```

**`.pytest-temp/`** (not stray -- gitignored):

```
$ git -C /c/temp/standars/hayes-verify check-ignore -v .pytest-temp; echo "EXIT=$?"
.gitignore:9:.pytest-temp/	.pytest-temp
EXIT=0
$ git -C /c/temp/standars/hayes-verify ls-files -- .pytest-temp | head -1
(empty)
$ du -sh /c/temp/standars/hayes-verify/.pytest-temp
359M	/c/temp/standars/hayes-verify/.pytest-temp
$ find /c/temp/standars/hayes-verify/.pytest-temp -type f | wc -l
2080
```

First contents (`find -maxdepth 3 | head -100`): standard pytest `tmp_path`-fixture output under
test-name-prefixed scratch directories -- for example
`test_an_empty_evidence_set_res0/scratch_repo/.git`,
`test_an_interrupted_write_leav0/record.json`,
`test_an_unknown_control_id_is_0/demo_0_authority_record.json`,
`test_a_citation_resolving_thro0/generated/demo-sibling` -- the same fixture-name shape § E and
§ H both described for this same gitignored directory.

**`.pytest-temp-19-full/`** (STRAY -- not ignored; this is § H's own run basetemp, which § H
recorded as left in place and not removed):

```
$ git -C /c/temp/standars/hayes-verify check-ignore -v .pytest-temp-19-full; echo "EXIT=$?"
EXIT=1
$ git -C /c/temp/standars/hayes-verify ls-files -- .pytest-temp-19-full | head -1
(empty)
$ du -sh /c/temp/standars/hayes-verify/.pytest-temp-19-full
284M	/c/temp/standars/hayes-verify/.pytest-temp-19-full
$ find /c/temp/standars/hayes-verify/.pytest-temp-19-full -type f | wc -l
2227
```

First contents: the same fixture-name shape as `.pytest-temp/` above (for example
`test_absent_and_unparsable_aut0/malformed.json`,
`test_ambient_git_dir_cannot_re0/decoy/.git`, `test_any_exists_pass0/repo/README.md`,
`test_authorization_metadata_ma0/AA4-RUN-AA4-BLUTO-ONE-RUN-002-20260829T000000.json`) plus DEMO-0
fixture output under numbered scratch directories, matching the orchestrator's own dispatch-time
measurement of this same directory (2,227 files) exactly.

**Stray directories** (every `.pytest-temp-*` name, excluding the gitignored `.pytest-temp`):
`.pytest-temp-19-full`.

### Running python processes

```
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
$ tasklist | grep -ic python
0
```

Python process count: **0**.

### Free physical memory

```
$ powershell.exe -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB"
17.5767517089844
```

Free RAM: **17.58 GB**, above the 8 GB floor D19-37 requires before run 2 may start.

HEAD: `87aaae3c65bbe72e68f83d6279440b6320afa07f`.

R2_PREGATE_STRAY_DIRECTORIES: .pytest-temp-19-full
R2_PREGATE_HEAD: 87aaae3c65bbe72e68f83d6279440b6320afa07f

### Arithmetic: N2 against 2435 plus the recorded per-file deltas

§ E (19-09 Task 1) recorded the pre-19-10/19-11 collected count: `PREGATE_COLLECTED: 2435`. Since
then, `19-10-SUMMARY.md`'s own recorded node counts show `tests/test_demo0_terminal_refusals.py`
growing from 99 to 136 (+37 nodes) and `tests/test_demo0_summary_mutation_kills.py` growing from
41 to 44 (+3 nodes, M19-32..M19-34); `19-11-SUMMARY.md`'s own recorded node counts show
`tests/test_demo0_report.py` growing from 29 to 35 (+6 nodes) and
`tests/test_demo0_summary_mutation_kills.py` growing further from 44 to 46 (+2 nodes,
M19-35..M19-36). 2435 + 37 + 3 + 6 + 2 = **2483**, which equals the measured
`R2_PREGATE_COLLECTED` value exactly. No override-15 disagreement to record.

### Prediction

If every stray directory (`.pytest-temp-19-full`) is removed before run 2, the predicted
qualifying-run result is: failures exactly the two accepted-residual node IDs --
`tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
and
`tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
-- and passed `N2 - 2` = **2481**, less any skipped.

The D19-36 criterion, quoted in kind and restated in this plan's own terms: passed at least 1305,
and every failure within the two named node IDs, both named in full above.

Not performed yet: the run 2 removal ruling (Task 2) and qualifying run 2 (Task 3).

## L. Developer ruling on removal, run 2 (D19-37)

Date: **2026-09-15**.

**Relay path.** The developer answered the orchestrating session's own `AskUserQuestion` tool
directly, with no subagent sitting between the question and the answer; the orchestrator relays
that answer into this continuation executor's dispatch prompt verbatim. It therefore does not, and
will not, appear anywhere in this executor's own tool-call transcript — that absence is the relay
mechanism operating as designed, not evidence of fabrication (per CLAUDE.md's "Relayed checkpoint
rulings trip the poisoning flag" guidance, and § F's identical relay-path paragraph above, which
this record follows in kind). This record adds no interpretation beyond restating the two
selections below; nothing here is authored, inferred, or embellished by this executor.

**Form.** Two labelled option selections (`AskUserQuestion` choices), not typed free-text prose. No
option was marked recommended; the orchestrator made no recommendation.

**Question 1** (header "Remove dirs"):

> 19-13 Task 2 (blocking checkpoint, your ruling): which stray .pytest-temp-* directories may be
> removed before run 2? § K lists one stray: .pytest-temp-19-full/ — not ignored, untracked, 284M,
> 2,227 files, § H's own run basetemp recorded as left in place. The gitignored .pytest-temp/ is not
> stray and not on the list. The plan takes run 2 only if no stray directory remains.

Offered options, in order:

1. `.pytest-temp-19-full` — Approve removal of exactly this directory by name; Task 3 runs its
   per-name checks, removes it, re-measures, and takes run 2 once if the precondition holds.
2. `none` — Approve no removal; Task 3 removes nothing, records 'qualifying run 2 not taken:
   precondition unmet', and takes no run.

Selected, verbatim: **`.pytest-temp-19-full`**

**Question 2** (header "Python procs"):

> Should any python process be left running for run 2? § K measured 0 python processes, and the
> plan requires none running when run 2 starts.

Offered options, in order:

1. `None should be running` — No python process is to be left running for run 2.
2. `Leave one running` — A python process should be left running (the plan's precondition would
   then be unmet and run 2 would not be taken).

Selected, verbatim: **`None should be running`**

**What this record does and does not claim.** The approved name for removal is exactly
`.pytest-temp-19-full` — no other name, and nothing beyond what the two selections above say. No
python process is to be left running for run 2. The gitignored `.pytest-temp/` is not approved for
removal and is never removed. This section is committed before Task 3 touches any directory, so
history shows the ruling precedes the removal.

## M. Run 2 removal and precondition (D19-37)

**Per-name checks, before removal.** For the one name § L approved, and only that name: the name
matches `^\.pytest-temp-[A-Za-z0-9_-]+$`, `git ls-files -- <name>` prints nothing, and the name
appears in § K's `R2_PREGATE_STRAY_DIRECTORIES` list.

```
$ echo ".pytest-temp-19-full" | grep -E '^\.pytest-temp-[A-Za-z0-9_-]+$' && echo "PATTERN OK"
.pytest-temp-19-full
PATTERN OK
$ git ls-files -- .pytest-temp-19-full | head -1
(empty)
```

`.pytest-temp-19-full` appears in § K's `R2_PREGATE_STRAY_DIRECTORIES: .pytest-temp-19-full`. All
three checks pass. No other name is checked or removed.

**Removal command, verbatim:**

```
$ rm -rf -- "/c/temp/standars/hayes-verify/.pytest-temp-19-full"; echo "EXIT=$?"
EXIT=0
```

**Post-removal listing, process check, and free memory, re-run verbatim:**

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
EXIT=0
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
$ tasklist | grep -ic python
0
$ powershell.exe -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB"
17.139274597168
```

Only the gitignored `.pytest-temp/` remains; no `.pytest-temp-*` stray directory is left. The
running python process count is 0. Free RAM is 17.14 GB, above the 8 GB floor.

R2_PRECONDITION_STRAY_DIRECTORIES: none
R2_PRECONDITION_PYTHON_PROCESSES: 0
R2_PRECONDITION_FREE_RAM_GB: 17.14

The D19-37 precondition — no stray `.pytest-temp-*` directory remains, no python process is
running, and at least 8 GB of physical memory is free — is met. Qualifying run 2 proceeds in § N.

## N. Run 2 -- the qualifying full-suite run (D19-38 as amended 2026-09-15)

**Obtaining the output path**, a scratch directory outside the repository:

```
$ S2=$(mktemp -d); cygpath -m "$S2/full-suite-r2.txt"
C:/Users/OMack/AppData/Local/Temp/tmp.bTLp6bm1zF/full-suite-r2.txt
```

**G-2 check before starting**, re-run:

```
$ tasklist //FI "IMAGENAME eq python.exe" //NH; echo "EXIT=$?"
INFO: No tasks are running which match the specified criteria.
EXIT=0
```

**The single qualifying run (D19-38 as amended), started once in the background, with no
`--basetemp`:**

R2_FULL_SUITE_INVOCATION: ./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock > "C:/Users/OMack/AppData/Local/Temp/tmp.bTLp6bm1zF/full-suite-r2.txt" 2>&1; echo "EXIT=$?" >> "C:/Users/OMack/AppData/Local/Temp/tmp.bTLp6bm1zF/full-suite-r2.txt"
R2_FULL_SUITE_OUTPUT_PATH: C:/Users/OMack/AppData/Local/Temp/tmp.bTLp6bm1zF/full-suite-r2.txt

The output file was polled for its `EXIT=` line (never re-launched) via bounded wait loops well
under the 600-second no-output watchdog. The record was not edited while the suite ran.

**Pytest's own final summary line, every `FAILED` line, the runtime, and the `EXIT=` line, verbatim:**

R2_FULL_SUITE_SUMMARY: 2 failed, 2481 passed in 927.23s (0:15:27)
R2_FULL_SUITE_FAILED: FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
R2_FULL_SUITE_FAILED: FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module

Runtime: 927.23s (0:15:27). `EXIT=1`, read from the output file's own final line, never from a
piped command's exit code.

R2_COLLECTED_TOTAL_MATCHES_PREDICTION: yes

**Contrast with § H, recorded as observation, not as a fix or a re-litigation of § H's own
verdict.** § H's run carried a mandatory `--basetemp=.pytest-temp-19-full`, which the credential
sweep's read-accounting assertion then flagged as 45 unaccounted-for unreadable paths, producing a
third failure outside the residual. Run 2 carries no `--basetemp`, so `pyproject.toml`'s gitignored
`.pytest-temp` applies instead; `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
is not among run 2's two `FAILED` lines above. This is consistent with § H's own finding (the third
failure was caused by that run's own mandatory basetemp, not by anything this plan controls), not a
new investigation, and it changes nothing about § H's own verdict, which stands unchanged below.

### Run 2 D19-36 comparison

- **Passed:** 2481, against the criterion's floor of at least 1305 — met.
- **Errors:** 0, per the final summary line (no `error` or `errors` count present).
- **Collected total:** passed + failed + errors + skipped + xfailed + xpassed =
  2481 + 2 + 0 + 0 + 0 + 0 = **2483**, which equals § K's `R2_PREGATE_COLLECTED` prediction of 2483
  exactly (`R2_COLLECTED_TOTAL_MATCHES_PREDICTION: yes` above). This also equals § K's own
  prediction of `N2 - 2` = 2481 passed exactly.
- **Each `FAILED` node ID against the two accepted-residual IDs:**
  - `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
    — one of the two accepted-residual IDs. Matches.
  - `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
    — the other accepted-residual ID. Matches.
  - No third failure, and no failure outside the residual. There is no finding to investigate with a
    targeted per-file run.

**Verdict.** The verdict is `MET` because the output file exists and agrees with the markers above,
passed (2481) is at least 1305, the summary reports no errors, and both failed node IDs are the two
accepted-residual IDs, with neither repeated.

R2_D19_36_VERDICT: MET

§ H's run and its `D19_36_VERDICT: UNMET` stand unchanged; run 2's verdict is recorded beside it and
replaces nothing.

### `.pytest-temp*` after run 2

```
$ ls -d /c/temp/standars/hayes-verify/.pytest-temp* 2>/dev/null; echo "EXIT=$?"
/c/temp/standars/hayes-verify/.pytest-temp
EXIT=0
```

Only the gitignored `.pytest-temp/` exists; no new `.pytest-temp-*` directory appeared. No directory
beyond what § L named was ever removed; no directory the developer did not name was touched.

NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW is reached and not performed; no outcome of it is recorded here.
