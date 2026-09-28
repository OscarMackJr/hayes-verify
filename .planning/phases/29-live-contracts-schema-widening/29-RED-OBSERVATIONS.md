# Phase 29 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code or schema constraint that satisfies it exists. Sections are appended in the order the
underlying work happened; earlier sections are historical record and are not edited by later
ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## 29-01 Task 1 -- the loader tests were RED before the module existed

**Context.** `tests/test_demo1b_contracts.py` was written in full before
`src/hayes_verify/demo1b_contracts.py` existed on disk. The RED run below was observed and
recorded before the module was written.

**RED command (2026-09-28):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 error in 0.31s
```

**One quoted error line, verbatim.** Collection failed outright because the module did not yet
exist:

```
tests\test_demo1b_contracts.py:32: in <module>
    from hayes_verify import demo1b_contracts as c
E   ImportError: cannot import name 'demo1b_contracts' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py). Did you mean: 'demo1a_contracts'?
```

**GREEN, partial by design.** After `src/hayes_verify/demo1b_contracts.py` was written, the same
command reported:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py
```

```
2 failed, 6 passed in 0.21s
```

The two failures are by design (`test_the_loaded_schemas_are_the_demo1a_contracts_read_only_plus_the_demo1b_names`
and `test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`, both needing
`schemas/demo1b_live_target_contract.schema.json` to exist, which Task 2 creates):

```
E       FileNotFoundError: [Errno 2] No such file or directory: 'C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json'
```

The task's own `<verify>` selection, run after the module was written:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_contracts.py -k "prefix or outside_the_schema or without_an_id or allowlist"
```

```
6 passed, 2 deselected in 0.17s
```

## 29-01 Task 2 -- the live target negative controls were RED against a weakened schema

**Context.** `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` and
`tests/test_demo1b_live_target_contract_schema.py` (all 24 functions, 59 collected) were written
in full. `schemas/demo1b_live_target_contract.schema.json` was then written **weakened on disk**
(never committed in this state): `repository_host`, `repository_owner` and `repository_name` each
reduced to `{"type": "string"}`; `commit_sha` reduced to only its `$ref` (the tuple `allOf` const
branch dropped); and `repository`'s `"additionalProperties": false` line omitted. The root and
every other object node (`owner_approval`, `run_authorization`) kept their real constraints.

**RED command (2026-09-28), run against the weakened schema:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
22 failed, 45 passed in 1.91s
```

**One failing assertion, verbatim.** A `commit_sha` naming a branch was accepted once the
tuple-const `allOf` branch was dropped from `commit_sha`:

```
    def test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected(mutate) -> None:
        document = _valid()
        mutate(document)
        errors = c.live_target_contract_errors(document)
>       assert errors, "branch or ref accepted"
E       AssertionError: branch or ref accepted
E       assert []

tests\test_demo1b_live_target_contract_schema.py:574: AssertionError
```

The full failing set matched the plan's own pre-registration: every parametrized case of
`test_a_live_target_contract_with_any_other_tuple_value_is_rejected` for `repository_host`,
`repository_owner`, `repository_name` (all cases) and the lowercase-hex `commit_sha` case (7
cases, as pre-registered "at least 7"); the matching `test_each_tuple_const_is_load_bearing`
cases; `test_a_url_spelled_repository_is_rejected`; three of four
`test_a_trailing_newline_in_a_tuple_value_is_rejected` cases (`repository_host`,
`repository_owner`, `repository_name` -- `commit_sha`'s own `minLength`/`maxLength` in the shared
`$defs` closes that one independently of this weakening); the `branch`-key case of
`test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected`;
`test_every_object_level_rejects_an_undeclared_key` and
`test_the_undeclared_key_ban_is_load_bearing[path1]` (the `repository` level only -- the root
level, deliberately left unweakened, passed both);
`test_every_object_schema_declares_additional_properties_false` and
`test_the_additional_properties_sweep_fires_on_a_planted_open_object`. Two further tests also
went RED as a direct, expected consequence of the same weakening rather than being separately
pre-registered: `test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit`
and `test_the_pinned_value_check_fires_on_a_tampered_record_or_schema`, both because
`_pinned_value_problems` reads the same three repository consts and the `commit_sha` tuple const
the weakening removed (`"schema: missing pointer HOST_POINTER"` etc.).

**GREEN.** After the schema was rewritten to the full shape (three repository consts restored,
`commit_sha`'s tuple `allOf` branch restored, `repository`'s `"additionalProperties": false`
restored), the same command reported:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_contracts.py
```

```
67 passed in 1.51s
```

## 29-01 Task 3 -- wave 1 regression sampling

**Context.** This section was appended in two sittings. The first sitting ran
`tests/test_demo1a_phase_governance.py` (8 passed) and `tests/test_demo1a_target_contract_schema.py`
(33 passed), then found `tests/test_demo1a_profile_boundaries.py` RED with `1 failed, 22 passed` --
`test_the_module_scope_figures_are_the_measured_set` asserting `assert 36 == 35`, because
`src/hayes_verify/demo1b_contracts.py` (Task 1, `9deeb26684`) is the first non-`demo1a_`-prefixed
module under `src/hayes_verify` since that test's own pin was written, and its docstring names the
pin "a tripwire for a later non-`demo1a_` module" by design. Sampling stopped there per this
plan's own instruction not to change an existing assertion without a ruling; the finding was
recorded in `.planning/phases/29-live-contracts-schema-widening/deferred-items.md` as
**DI-29-01-01** and in `29-01-SUMMARY.md`'s "Issues Encountered" section, and reported to the
orchestrator.

**Developer ruling (verbatim selection, via the orchestrator's own AskUserQuestion, 2026-09-28):**
"Bump to 36, pin the name (Recommended)". Applied by the orchestrator alone in `c3a816a0a3`
(`tests/test_demo1a_profile_boundaries.py`, +9/-2 -- `len(outside) == 36`,
`"demo1b_contracts.py" in outside`, `len(outside - {"demo1b_contracts.py"}) == 35`, and a
docstring note citing the ruling), logged at `6ce0ef2509` in `deferred-items.md`. Full ruling
text and rationale: DI-29-01-01.

**The second sitting resumed sampling from that point.** Every run below (2026-09-28), one pytest
process at a time, backgrounded where expected to exceed 60s (H6), final summary line read from
the log, never a piped exit code:

1. `tests/test_demo1a_profile_boundaries.py` (re-run, post-ruling):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py
   ```
   ```
   23 passed in 5.80s
   ```
2. `tests/test_demo1a_certification.py` (backgrounded):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py
   ```
   ```
   17 passed in 11.46s
   ```
3. `tests/test_demo1a_phase_governance.py` (re-run):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py
   ```
   ```
   8 passed in 2.01s
   ```
4. `tests/test_demo1a_target_contract_schema.py` (re-run):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_target_contract_schema.py
   ```
   ```
   33 passed in 0.59s
   ```
5. Every `tests/test_demo0_*.py` in one invocation (the shell glob expanded to 31 files),
   backgrounded (H6):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py
   ```
   ```
   1119 passed in 5096.94s (1:24:56)
   ```

**H9 commands, both run after the ruling landed at HEAD:**

```
git diff --quiet 7971cd70aa7a641ac7b0e7441daac09de5371b7d -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*'; echo EXIT=$?
```
```
EXIT=1
```
This is the DI-29-01-01 exception alone, re-confirmed by scope: re-run with `tests/test_demo1a_*`
excluded from the pathspec prints `EXIT=0`
(`git diff --quiet ... -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`),
and `git diff --stat` against the same pathspec with `tests/test_demo1a_*` included shows exactly
one file, `tests/test_demo1a_profile_boundaries.py | 11 +++++++++--` (`1 file changed, 9
insertions(+), 2 deletions(-)`) -- matching `c3a816a0a3`'s own stated diff exactly, and nothing
else in the demo1a namespace. `schemas/demo1a_*`, `src/hayes_verify/demo1a_contracts.py`,
`tests/fixtures/demo1a/` and `docs/demo1a/` remain byte-identical (D29-01's own promise, distinct
from and unaffected by the DI-29-01-01 test-file exception).

```
git status --porcelain --untracked-files=all -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*' | wc -l
```
```
0
```

**Task 3's own `<verify>` command, measured against a discrepancy from the plan's own
pre-registration (reported verbatim, not adjusted; the plan is not edited and no assertion was
changed):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py -k "reached_by_the_scanner"
```
```
2 passed, 6 deselected in 0.09s
```
The plan's `<acceptance_criteria>` predicted `1 passed`; the `-k "reached_by_the_scanner"`
substring in fact selects two tests,
`test_every_phase_twenty_plan_is_reached_by_the_scanner` and
`test_every_shipped_demo1a_module_is_reached_by_the_scanner` (confirmed by `--collect-only`).
Both pass; the file's own full run (above, `8 passed`) already confirms the module-count-19 pin
this `<verify>` line exists to check. `tests/test_demo1a_phase_governance.py` is untouched by any
commit in this phase (confirmed by the H9 diff above), so this is a pre-existing pre-registration
imprecision in `29-01-PLAN.md`'s own `<verify>` text, not a regression caused by this phase's
work.

**Result.** Zero failures, zero errors across every run in this section. DEMO-1A stays certified
untouched except for the one disclosed, developer-ruled DI-29-01-01 exception; the module count
pin (now 36, with `demo1b_contracts.py` named) holds; the full `tests/test_demo0_*.py` set (31
files) reports `1119 passed` with zero failures or errors, measured fresh in this session (no
prior-phase baseline figure is cited or compared against here).

## 29-02 Task 1 -- the live package cross-marker and closure controls were RED against a weakened schema

**Context.** `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json` and
`tests/test_demo1b_live_assessment_package_schema.py` (all 20 functions, 33 collected) were
written in full. `schemas/demo1b_live_assessment_package.schema.json` was then written
**weakened on disk** (never committed in this state): the `<interfaces>` schema with the
`$defs.evidence_record.properties.source.pattern` key omitted, and `properties.package_kind`
written as `{}` (its `const` dropped). Every other value -- root and every other object node --
kept the full, intended shape.

**RED command (2026-09-28), run against the weakened schema:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_assessment_package_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
15 failed, 18 passed in 0.89s
```

**One failing assertion, verbatim.** A live package whose `package_kind` was mutated to
`DEMO1B_ASSESSMENT_PACKAGE` (a near-miss of the real closed const) validated cleanly once the
`const` key was dropped from the weakened schema's `package_kind` node:

```
    @pytest.mark.parametrize(
        "value",
        ["DEMO1A_ASSESSMENT_PACKAGE", "DEMO1B_ASSESSMENT_PACKAGE", "demo1b_live_assessment_package"],
    )
    def test_the_live_package_kind_is_closed(value: str) -> None:
        document = _valid()
        document["package_kind"] = value
        errors = c.live_assessment_package_errors(document)
>       assert errors, value
E       AssertionError: DEMO1B_ASSESSMENT_PACKAGE
E       assert []

tests\test_demo1b_live_assessment_package_schema.py:521: AssertionError
```

The full failing set matched the plan's own pre-registration and then some: all three cases of
`test_the_live_package_kind_is_closed` (T-29-18); both cases of
`test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused` (T-29-14); at least the
five pre-registered cases of `test_a_live_source_marker_keeps_the_fixture_marker_rules`
(`live_github_api:`, ` spaced`, `LIVE_GITHUB_API:x`, `live_github_api`, the URL -- T-29-17);
`test_the_live_and_fixture_package_schemas_differ_at_exactly_the_declared_paths` and
`test_the_declared_path_values_are_the_pinned_live_values` (T-29-16, since the weakened
`package_kind` and dropped `pattern` are themselves undeclared-relative-to-declared deviations);
and `test_a_fixture_package_and_a_live_package_do_not_cross_validate` (T-29-18). Two further tests
went RED as a direct, expected consequence of the same weakening, by erroring rather than failing
an assertion, because each one's own load-bearing leg tries to delete a key the weakening had
already removed: `test_cross_marker_refusal_is_load_bearing_in_both_directions[live]` (`KeyError:
'pattern'`) and `test_the_live_package_kind_const_is_load_bearing` (`KeyError: 'const'`) -- both
are the load-bearing legs for T-29-14/T-29-18, and their RED-by-error is the same proof by a
different failure shape: the constraint they remove was already absent, so there is nothing left
for the load-bearing leg itself to remove.

**GREEN.** After the schema was rewritten to the full shape (`pattern` restored to
`^live_github_api:[^ \t\r\n]+$`, `package_kind` restored to `{"const":
"DEMO1B_LIVE_ASSESSMENT_PACKAGE"}`), the same command plus the two 29-01 demo1b files reported:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_live_assessment_package_schema.py tests/test_demo1b_live_target_contract_schema.py \
    tests/test_demo1b_contracts.py
```

```
100 passed in 2.11s
```

`-k cross_marker` selected 6 (`6 passed, 27 deselected`); `-k cross_marker_against_demo1a`
selected 2 (`2 passed, 31 deselected`); `-k declared_paths` selected 2 (`2 passed, 31
deselected`) -- all three match the plan's own pre-registration exactly.

**One further Rule-1 fix, disclosed here because it changed this GREEN run's own shape.** The
first GREEN attempt, with `CONTRACT_SCHEMA_NAMES`'s new member appended *after* the existing
`LIVE_TARGET_CONTRACT_SCHEMA_NAME` line (the plan's own literal wording), read `1 failed, 99
passed`: 29-01's own
`tests/test_demo1b_contracts.py::test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`
asserts `c.CONTRACT_SCHEMA_NAMES == tuple(sorted(...))` -- exact order, not just set equality --
and alphabetically `demo1b_live_assessment_package...` sorts before
`demo1b_live_target_contract...`. The new member was moved to *before* the existing line instead
(still purely additive -- the pre-existing line's text is untouched, so nothing is deleted): `git
diff --numstat -- src/hayes_verify/demo1b_contracts.py` reads `14	0` (14 insertions, 0 deletions).
The re-run above (`100 passed`) is with this fix applied; see `29-02-SUMMARY.md` § Deviations for
the full account.

## 29-02 Task 2 -- wave 2 regression sampling

D29-01's proof after the second schema. One pytest process at a time (H5); the four small files
ran in the foreground (each well under 60s, matching 29-01's own prior timings), and the full
`tests/test_demo0_*.py` set was backgrounded (H6). Every command below (2026-09-28), final
summary line read from the log or the terminal's own output, never a piped exit code:

1. `tests/test_demo1a_certification.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py
   ```
   ```
   17 passed in 4.90s
   ```
2. `tests/test_demo1a_phase_governance.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py
   ```
   ```
   8 passed in 0.42s
   ```
3. `tests/test_demo1a_profile_boundaries.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py
   ```
   ```
   23 passed in 2.98s
   ```
4. `tests/test_demo1a_assessment_package_schema.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_schema.py
   ```
   ```
   67 passed in 0.90s
   ```
5. Every `tests/test_demo0_*.py` in one invocation (the shell glob expanded to 31 files),
   backgrounded (H6). **This run was first started with a trailing shell `&` inside the
   backgrounded Bash call -- exactly the mistake CLAUDE.md's own "never detach" note warns
   against -- which detached the process from the harness's own tracking (PPID 1, invisible to
   `ps -W | grep -ic "py[t]est"` because a `python -m pytest` process's own name is `python`, not
   `pytest`, in this environment's process table).** The process itself was not lost: its stdout
   redirection (`> ...w2_demo0_set.log 2>&1`) still held, so it was recovered by polling the log
   file and the process table for the `.venv/Scripts/python` entry (`ps -W | grep -i "\.venv"`)
   until the process exited, rather than starting a second, concurrent pytest process (which H5
   forbids):
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py
   ```
   ```
   1119 passed in 2835.53s (0:47:15)
   ```
   `ps -W | grep -i "\.venv"` after this run: no match (exit 1), confirming the process had
   exited and no stray `.venv/Scripts/python` process remained before Task 2 continued.

**H9 commands, both run after all five files above completed:**

```
git diff --quiet 7971cd70aa7a641ac7b0e7441daac09de5371b7d -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*'; echo EXIT=$?
```
```
EXIT=1
```
This is the same DI-29-01-01 exception 29-01's own Task 3 section already disclosed, re-confirmed
by scope: re-run with `tests/test_demo1a_*` excluded from the pathspec
(`git diff --quiet 7971cd70aa7a641ac7b0e7441daac09de5371b7d -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`)
prints `EXIT=0`, and `git diff --stat` against the same pathspec with `tests/test_demo1a_*`
included shows exactly one file, `tests/test_demo1a_profile_boundaries.py | 11 +++++++++--` (`1
file changed, 9 insertions(+), 2 deletions(-)`) -- unchanged since 29-01, nothing new in the
demo1a namespace from this plan's own two Task 1 commits.

```
git status --porcelain --untracked-files=all -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*' | wc -l
```
```
0
```

**Schema counts:**
```
ls schemas/*.schema.json | wc -l
```
```
31
```
```
ls schemas/demo1a_*.schema.json | wc -l
```
```
6
```

**Task 2's own `<verify>` command:**
```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_schema.py -k "id_names_result_or_evidence or unmutated_package_fixture"
```
```
2 passed, 65 deselected in 0.14s
```

**Result.** Zero failures, zero errors across every run in this section. DEMO-1A stays certified
untouched except for the one already-disclosed DI-29-01-01 exception (unchanged by this plan's
own commits); `schemas/*.schema.json` now totals 31 (30 plus this plan's own
`demo1b_live_assessment_package.schema.json`) and `schemas/demo1a_*.schema.json` stays 6; DEMO-0
discovery is unchanged (the full 31-file `tests/test_demo0_*.py` set: `1119 passed`, the same
count 29-01 measured, with zero failures or errors).

## 29-04 Task 1 -- the gate is reached and not performed

Pre-gate confirmation only (D29-11); read-only except this one ledger section. No pytest process
was running before any run below: `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` (H5).
Every run below (2026-09-28), one pytest process at a time, each backgrounded with its log in the
session scratchpad and waited for (H6), final summary line read from the log, never a piped exit
code. The full suite is not run here -- that is the orchestrator's own phase-gate step
(backgrounded, 1-8 h, read from its log's final line; the known failures are exactly DI-26-01,
DI-26-02 and the four DI-28-SUITE-01 tests).

1. `tests/test_demo1b_review_gate_record.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py
   ```
   ```
   19 passed in 0.29s
   ```
2. `tests/test_demo1b_contracts.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_contracts.py
   ```
   ```
   8 passed in 0.18s
   ```
3. `tests/test_demo1b_live_target_contract_schema.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_contract_schema.py
   ```
   ```
   59 passed in 2.00s
   ```
4. `tests/test_demo1b_live_assessment_package_schema.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py
   ```
   ```
   33 passed in 0.76s
   ```
   (First attempt exited with a Git-Bash `add_item` fork error before any pytest process started --
   an environment glitch, not a test failure; the immediate re-run above is the recorded result.)
5. `tests/test_demo1a_certification.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py
   ```
   ```
   17 passed in 6.82s
   ```
6. `tests/test_demo1a_phase_governance.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py
   ```
   ```
   8 passed in 0.47s
   ```
7. `tests/test_lint_line_length_regression.py`:
   ```
   ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py
   ```
   ```
   8 passed in 1.91s
   ```

**Unruled-state command (this task's own `<verify>`), verbatim output:**
```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import test_demo1b_review_gate_record as t; from hayes_verify.demo1a_profile_consumption_gate import ruling_record_problems as p; x = t.RECORD_PATH.read_text(encoding='utf-8'); row = (sorted(p(x)), sorted(t.ruled_selection(x).items()), [t._record_asked_question(x, i) for i in t.ITEM_IDS]); print(row); raise SystemExit(0 if row == (['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'], [('LIVE_PACKAGE', None), ('LIVE_TARGET', None)], [None, None]) else 1)"
```
```
(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'], [('LIVE_PACKAGE', None), ('LIVE_TARGET', None)], [None, None])
```
No `SystemExit(1)` was raised -- exit 0. Both items remain unasked and unruled over the committed
skeleton record.

**Tracking order, without any merge verb.** `K` is 29-03-SUMMARY.md's own packet commit,
`f74296ec244ca1b9dddf280b26bb1d3a2a3fa336`.
```
T=$(git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)
git rev-list --count "$K..$T"
```
`T` measured `f7e4bcfff7d090e8e99ff01002a66286db024e58`; the count printed `0`. No tracking write
(`STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`) has landed between the packet commit and HEAD.

**The reviewed contracts are unchanged since the packet.**
```
git diff --quiet "$K" HEAD -- 'schemas/demo1b_*' tests/fixtures/demo1b 'src/hayes_verify/demo1b_*' 'tests/test_demo1b_*' .planning/phases/29-live-contracts-schema-widening/29-REVIEW-PACKET.md; echo EXIT=$?
```
```
EXIT=0
```

**Both H9 commands, re-run here over the same already-disclosed exception 29-01 Task 3 and 29-02
Task 2 recorded:**
```
git diff --quiet 7971cd70aa7a641ac7b0e7441daac09de5371b7d -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*'; echo EXIT=$?
```
```
EXIT=1
```
This is exactly the DI-29-01-01 exception, re-confirmed by scope: re-run with `tests/test_demo1a_*`
excluded from the pathspec
(`git diff --quiet 7971cd70aa7a641ac7b0e7441daac09de5371b7d -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a; echo EXIT=$?`)
prints `EXIT=0`, and `git diff --stat` against the same pathspec with `tests/test_demo1a_*`
included shows exactly one file, `tests/test_demo1a_profile_boundaries.py | 11 +++++++++--` (`1
file changed, 9 insertions(+), 2 deletions(-)`) -- unchanged since 29-01 Task 3's own measurement;
nothing new in the demo1a namespace from this plan.
```
git status --porcelain --untracked-files=all -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a 'tests/test_demo1a_*' | wc -l
```
```
0
```

**Item list, in order:** LIVE_TARGET, LIVE_PACKAGE (`ITEM_IDS` in
`tests/test_demo1b_review_gate_record.py`).

**Result.** The gate is reached and not performed: both items read `NOT YET ASKED` / `NOT YET
RULED` over the committed skeleton; the reviewed demo1b contracts and the packet are byte-identical
to the packet commit K; the demo1a namespace carries no change beyond the already-disclosed
DI-29-01-01 exception; and no tracking write has landed since K. Task 2 is `checkpoint:human-verify
gate="blocking"`; an executor reaching it returns without asking, writing or inferring any ruling
(CLAUDE.md Section Human checkpoints; D29-11).

