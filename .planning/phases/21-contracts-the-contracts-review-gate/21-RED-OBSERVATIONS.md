# Phase 21 -- RED Observations

This file collects RED-first evidence for checks in this phase that assert a behavior before the
code or schema constraint that satisfies it is believed. Sections are appended in the order the
underlying work happened; earlier sections are historical record and are not edited by later
ones.

Every command below spells `./.venv/Scripts/python.exe`. A bare `python` here analyses a sibling
worktree that shadows `hayes_verify` on the system interpreter (T-1-28, measured), so a bare-`python`
observation would be evidence about the wrong repository.

## 21-01 Task 1 -- the branch-name negative control was RED before `commit_sha` was constrained

**Context.** `tests/test_demo1a_target_contract_schema.py` (its first four tests) and
`src/hayes_verify/demo1a_contracts.py` were written together with
`schemas/demo1a_contract_defs.schema.json`'s `$defs.commit_sha` shipped, on disk, temporarily
reduced to `{"type": "string"}` -- no `pattern`, no `minLength`, no `maxLength`. Neither file was
committed in this state; the RED run below was observed and recorded, then `commit_sha` was given
its real constraints (`pattern: "^[0-9a-f]{40}$"`, `minLength: 40`, `maxLength: 40`) before Task
1's commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_target_contract_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
3 failed, 3 passed in 0.19s
```

**One failing assertion, verbatim.** The branch-rejection control accepted `"main"` as a
`commit_sha` because the only constraint left on the weakened definition was `"type": "string"`:

```
    @pytest.mark.parametrize("branch_name", ["main", "feature/demo1a", "refs/heads/main"])
    def test_a_target_contract_naming_a_branch_is_rejected(branch_name: str) -> None:
        document = _valid()
        document["repository"]["commit_sha"] = branch_name
        errors = c.target_contract_errors(document)
>       assert errors, f"branch name accepted: {branch_name!r}"
E       AssertionError: branch name accepted: 'main'
E       assert []

tests\test_demo1a_target_contract_schema.py:75: AssertionError
```

All three parametrized cases (`main`, `feature/demo1a`, `refs/heads/main`) failed identically; the
positive control, the load-bearing leg (already validating against the deliberately weakened
schema, so it passed trivially at this point) and the canonical-JSON test were unaffected, giving
`3 failed, 3 passed`. `commit_sha` was then restored to its real constraints and the same command
reported `6 passed in 0.13s`.

## 21-01 Task 2 -- the undeclared-key controls were RED before `additionalProperties: false` was restored

**Context.** With Task 1 committed, Task 2 appended the remaining CONTRACT-01 edge tests, the
every-object-level undeclared-key controls (T-21-03) and their load-bearing leg, the `$ref`
resolution proof, and the shared-`$defs` uniqueness sweep to
`tests/test_demo1a_target_contract_schema.py`. `schemas/demo1a_target_contract.schema.json`'s
`repository` object then had its `"additionalProperties": false` line removed by hand (a working
edit, never committed), the full test module was run, and the removal was then reverted by hand --
confirmed by `git diff --quiet -- schemas/demo1a_target_contract.schema.json; echo "EXIT=$?"`
printing `EXIT=0` before any commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_target_contract_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
3 failed, 21 passed in 0.22s
```

**One failing assertion, verbatim.** A `branch` field placed beside a valid `commit_sha` was
accepted once `repository.additionalProperties` was removed:

```
    def test_a_branch_field_beside_the_sha_is_rejected() -> None:
        document = _valid()
        document["repository"]["branch"] = "main"
        errors = c.target_contract_errors(document)
>       assert errors, "undeclared branch field accepted beside a valid SHA"
E       AssertionError: undeclared branch field accepted beside a valid SHA
E       assert []

tests\test_demo1a_target_contract_schema.py:240: AssertionError
```

The other two failures under the same weakened schema were
`test_every_object_level_rejects_an_undeclared_key` (accepted an injected key at the `repository`
node) and `test_every_object_schema_declares_additional_properties_false` (found the `repository`
schema node carrying no `additionalProperties` key at all). All twenty-one other tests, including
every CONTRACT-01 SHA-shape control from both tasks, were unaffected by the weakened
`repository` object and passed. After the hand-revert, the same command reported
`24 passed in 0.16s`.

## 21-02 Task 1 -- both new test files were RED before the profile schema, `demo1a_contracts.py`
additions, the fixture and the gate module existed

**Context.** Before `schemas/demo1a_supported_control_profile.schema.json`,
`src/hayes_verify/demo1a_profile_consumption_gate.py`, the
`supported_control_profile_errors`/`profile_semantic_problems` additions to
`src/hayes_verify/demo1a_contracts.py`, and the fixture existed, Task 1 wrote a scratch probe
carrying `tests/test_demo1a_supported_control_profile_schema.py`'s first two tests
(`test_the_fixture_approved_profile_validates_with_zero_errors`,
`test_a_profile_without_an_approval_block_is_schema_invalid`) and
`tests/test_demo1a_profile_consumption_gate.py`'s
`test_a_profile_without_an_approval_block_is_refused`, and ran them. Neither scratch file was
committed at this point -- both are owned by Tasks 2 and 3, which write and commit the full
modules on top of the same tests observed here.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_profile_consumption_gate.py
```

**RED summary lines, verbatim (read from pytest's own output, never from a piped exit code).**
Run separately because the gate test file's collection error interrupts a combined run before the
schema test file's own failures are reached:

```
1 error in 0.34s
```
(collecting `tests/test_demo1a_profile_consumption_gate.py`:
`ImportError: cannot import name 'demo1a_profile_consumption_gate' from 'hayes_verify'`)

```
2 failed in 0.20s
```

**One failing assertion, verbatim** (`test_the_fixture_approved_profile_validates_with_zero_errors`,
before `demo1a_contracts.supported_control_profile_errors` existed):

```
    def test_the_fixture_approved_profile_validates_with_zero_errors() -> None:
>       assert c.supported_control_profile_errors(_valid()) == []
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo1a_contracts' has no attribute 'supported_control_profile_errors'

tests\test_demo1a_supported_control_profile_schema.py:37: AttributeError
```

The second schema-test failure (`test_a_profile_without_an_approval_block_is_schema_invalid`) was
a `FileNotFoundError` on the not-yet-written fixture path. After the schema, `demo1a_contracts.py`
additions, the fixture and the gate module were written, both scratch files were re-run and
reported `3 passed in 0.17s`; the scratch files were then deleted (never committed by Task 1 --
override 14's porcelain-count identity holds across Task 1's commit), and the same tests are
re-authored in full by Tasks 2 and 3 below.

## 21-02 Task 2 -- the root `additionalProperties` removal on
`schemas/demo1a_supported_control_profile.schema.json` was RED before being restored

**Context.** With Task 1 committed, Task 2 appended the remaining CONTRACT-02 negative controls
(the free-text-approver, ruling-record-citation-shape, approval-kind-exclusivity, date,
required-field, `when_authority_absent`, `ems_pin`, evidence-source-class, duplicate/unsorted,
every-object-level and outcome-enum tests) to
`tests/test_demo1a_supported_control_profile_schema.py`. The root `"additionalProperties": false`
line of `schemas/demo1a_supported_control_profile.schema.json` then had its value removed by hand
(a working edit, never committed), the full test module was run, and the removal was then
reverted by hand -- confirmed by
`git diff --quiet -- schemas/demo1a_supported_control_profile.schema.json; echo "EXIT=$?"`
printing `EXIT=0` before any commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_supported_control_profile_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
2 failed, 35 passed in 0.30s
```

**One failing assertion, verbatim.** An undeclared root-level key was accepted once the root
`additionalProperties` constraint was removed:

```
    def test_every_object_level_rejects_an_undeclared_key() -> None:
        base = _valid()
        paths = _dict_node_paths(base)
        # root, ems_pin, approval, and six controls.
        assert len(paths) == 9, paths

        for path in paths:
            mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
            errors = c.supported_control_profile_errors(mutated)
>           assert errors, f"undeclared key accepted at {path or ('<root>',)}"
E           AssertionError: undeclared key accepted at ('<root>',)
E           assert []

tests\test_demo1a_supported_control_profile_schema.py:382: AssertionError
```

The other failure under the same weakened schema was
`test_every_object_schema_declares_additional_properties_false` (found the root schema node
carrying no `additionalProperties` key at all). All thirty-five other tests, including every
`$defs.approval` exclusivity and ruling-record-citation-shape control, were unaffected by the
weakened root object and passed. After the hand-revert, the same command reported
`37 passed in 0.28s`.

## 21-02 Task 3 -- the committed-ruling-record tests were RED before `blob_at_commit` and
`ruling_record_problems` existed

**Context.** With Task 1 and Task 2 committed, Task 3 wrote the full
`tests/test_demo1a_profile_consumption_gate.py` (the `_init_throwaway`/`_commit_files_in_throwaway`
throwaway-history helpers, and every refusal-precedence and ruling-record test) against the gate
module as Task 1 left it -- `profile_consumption_refusal` implementing only the first five
`REFUSAL_CODES`, with no `blob_at_commit`, `ruling_record_problems`,
`ProfileConsumptionRefusedError` or `require_consumable_profile` yet defined. The RED run below
was observed and recorded before those four names were added to
`src/hayes_verify/demo1a_profile_consumption_gate.py`.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_profile_consumption_gate.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
7 failed, 10 passed in 4.41s
```

**One failing assertion, verbatim.** A ruling-record citation pointing at a path absent from the
cited commit was consumable (returned `None`) because `profile_consumption_refusal` had no
committed-ruling-record check yet:

```
    def test_an_approval_citing_a_path_absent_at_its_commit_is_refused(tmp_path: Path) -> None:
        repo = _init_throwaway(tmp_path, "throwaway")
        commit = _commit_files_in_throwaway(
            repo,
            {"README.md": "nothing ruling-shaped here\n"},
            tmp_path=tmp_path,
            message="unrelated commit",
        )
        document = _developer_ruling_profile(commit=commit, path=_RULING_RECORD_PATH)
        refusal = g.profile_consumption_refusal(document, repository_root=repo)
>       assert refusal == "PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT"
E       AssertionError: assert None == 'PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT'

tests\test_demo1a_profile_consumption_gate.py:240: AssertionError
```

The other six failures under the unextended gate module were the commit-absent, unruled,
no-ruling-section and partially-ruled record refusal tests (each also asserting `None ==
"PROFILE_APPROVAL_RECORD_..."` for the same missing-check reason),
`test_ruling_record_problems_reports_each_problem_kind` and
`test_require_consumable_profile_raises_with_the_refusal_code` (both `AttributeError`: the module
had neither `ruling_record_problems` nor `ProfileConsumptionRefusedError` yet). The ten tests
needing no ruling-record logic at all -- the approval-block refusals, the fixture-marker-never-
accepted-even-with-a-fully-ruled-repository proof, the whole-document schema/semantic checks, the
refusal-code-tuple equality and the subprocess-reach proof -- were unaffected and passed. After
`blob_at_commit`, `ruling_record_problems`, `ProfileConsumptionRefusedError` and
`require_consumable_profile` were added, the same command reported `17 passed in 5.27s`.

## 21-03 Task 1 -- the tampered-embedded-target-contract digest control was RED before
`package_semantic_problems` recomputed anything

**Context.** `tests/test_demo1a_assessment_package_schema.py`'s first three tests were written
together with `schemas/demo1a_assessment_package.schema.json`, `schemas/demo1a_contract_defs.schema.json`'s
21-03 additions, the `demo1a_contracts.py` additions and the fixture. Before recording the RED run,
`package_semantic_problems`'s real body (already written) was temporarily replaced, in the working
tree only, with a single `return []` statement placed before the real body -- never committed in
this state. The RED run below was observed and recorded, then the stub line was removed by hand,
restoring the real digest-recomputation body, before Task 1's commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_assessment_package_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 failed, 2 passed in 0.24s
```

**One failing assertion, verbatim.** With the semantic-problem body stubbed to always return
`[]`, a tampered embedded target contract (a changed `repository.repository_name`, leaving the
declared `target_contract_sha256` stale) reported no digest problem:

```
    def test_a_tampered_embedded_target_contract_fails_its_digest_check() -> None:
        document = _valid()
        document["target_binding"]["target_contract"]["repository"]["repository_name"] = (
            "demo1a-fixture-repository-tampered"
        )

        assert c.assessment_package_errors(document) == []

        problems = c.package_semantic_problems(document)
>       assert len(problems) == 1, problems
E       AssertionError: []
E       assert 0 == 1
E        +  where 0 = len([])

tests\test_demo1a_assessment_package_schema.py:74: AssertionError
```

The positive control and the load-bearing leg (already trivially passing against the stub, since
it asserts only the *absence* of a specific problem string) were unaffected, giving `1 failed, 2
passed`. After the stub line was removed, the same command reported `3 passed in 0.22s`.

## 21-03 Task 2 -- the fixture-marker and undeclared-key controls were RED before the `source`
pattern and `additionalProperties: false` were restored

**Context.** With Task 1 committed, Task 2 appended the remaining CONTRACT-03 negative controls
(the tampered-embedded-profile digest control, the reordered-copy digest-identity proof, the
twelve required-section controls, the run-identity-versus-target-identity controls, the
embedded-copy schema-validity controls, the fixture-source-marker and provenance controls, the
citation/binding-disagreement controls, the result-list-hygiene controls, the
condition-coupling controls, the every-object-level undeclared-key control and its load-bearing
leg, the `$id`-naming sweep, and the sixteen-code declared-tuple and produced-by-a-named-test
controls) to `tests/test_demo1a_assessment_package_schema.py`.
`schemas/demo1a_assessment_package.schema.json` then had, by hand, in the working tree only (never
committed in this state): the root `"additionalProperties": false` line removed, the
`$defs.run_manifest` `"additionalProperties": false` line removed, and the `evidence_record`
`source` property's `"pattern": "^fixture:[^ \\t\\r\\n]+$"` line removed. The full test module was
run, and all three removals were then reverted by hand -- confirmed by
`git diff --quiet -- schemas/demo1a_assessment_package.schema.json; echo "EXIT=$?"` printing
`EXIT=0` before any commit.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_assessment_package_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
6 failed, 46 passed in 0.72s
```

**One failing assertion, verbatim.** An `evidence_records[0].source` naming an ordinary
repository-relative path (no `fixture:` marker at all) was accepted once the `source` property's
`pattern` was removed:

```
    @pytest.mark.parametrize(
        "source_value",
        ["repository/README.md", "https://example.invalid/x", "fixture:", "fixture: spaced"],
        ids=["unmarked_path", "live_url", "empty_after_marker", "space_after_marker"],
    )
    def test_an_evidence_record_without_the_fixture_source_marker_is_rejected(
        source_value: str,
    ) -> None:
        document = _valid()
        document["evidence_records"][0]["source"] = source_value
        errors = c.assessment_package_errors(document)
>       assert errors, source_value
E       AssertionError: repository/README.md
E       assert []

tests\test_demo1a_assessment_package_schema.py:246: AssertionError
```

The other five failures under the same weakened schema were the remaining three
fixture-source-marker parametrize cases (`live_url`, `empty_after_marker`, `space_after_marker`,
all failing for the identical reason -- the `pattern` constraint gone),
`test_every_object_level_rejects_an_undeclared_key` (accepted an injected key at the root, once
`additionalProperties: false` was gone from the root) and
`test_every_object_schema_declares_additional_properties_false` (found the root schema node
carrying no `additionalProperties` key at all). All forty-six other tests, including every
digest, identity, provenance, result-list-hygiene, condition-coupling and declared-tuple control,
were unaffected by the three weakened constraints and passed. After the hand-revert, the same
command reported `52 passed in 1.01s`.

## 21-04 Task 1 -- RESULT-02, D21-02, RESULT-04/D21-03

`tests/test_demo1a_result_rules.py` was created with its first nine named tests (and their
parametrize expansions) -- the evidence-citation controls (RESULT-02), the applicability-citation
control (D21-02), and the authority-gap-reason controls (RESULT-04/D21-03) -- and run against
21-03's committed `schemas/demo1a_assessment_package.schema.json`, which has no
`$defs.control_result.allOf` at all yet. Nine of the twelve rejection/load-bearing tests fail for
the real reason: the three plain rejection assertions (`assert errors`) find an empty list because
no conditional exists to reject the mutation; the three load-bearing tests
(`test_the_evidence_citation_rule_is_load_bearing`, `test_the_applicability_citation_rule_is_load_bearing`,
`test_the_authority_gap_reason_rule_is_load_bearing`) raise `KeyError: 'allOf'` trying to pop a
branch index from a key that does not exist yet -- an equally legitimate RED signal: the mechanism
the load-bearing leg is proving doesn't exist yet either. The tenth test
(`test_the_authority_gap_reasons_distinguish_missing_from_disagreeing_sources`) passes already,
since the shared `authority_gap_reason` enum was committed by 21-03.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_result_rules.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
12 failed, 1 passed in 0.39s
```

**One failing assertion, verbatim.** The fixture's PASS result (`EMS-CTRL-901`) with
`evidence_citations` emptied was accepted, because no `allOf` conditional exists yet to reject it:

```
    def test_an_evaluated_pass_citing_zero_evidence_records_is_rejected() -> None:
        document = _valid()
        index, result = _result(document, "EMS-CTRL-901")
        assert result["outcome"] == "PASS"
        result["evidence_citations"] = []

        errors = c.assessment_package_errors(document)
>       assert errors
E       assert []

tests\test_demo1a_result_rules.py:80: AssertionError
```

The twelfth failure, `test_the_authority_gap_reason_rule_is_load_bearing`, is the `KeyError`
variant of the same underlying RED signal:

```
        weakened = _weakened_package(
            lambda package: package["$defs"]["control_result"]["allOf"].pop(2)
        )
E       KeyError: 'allOf'

tests\test_demo1a_result_rules.py:178: KeyError
```

After adding the four `allOf` if/then branches to `$defs.control_result` (each `if` carrying
`"required": ["outcome"]`, no `else` anywhere), the same command reported
`13 passed in <1s`, and the combined verify
(`tests/test_demo1a_result_rules.py tests/test_demo1a_assessment_package_schema.py`) reported
`65 passed in 1.22s`.

## 21-04 Task 2 -- RESULT-01, RESULT-03/D21-04, RESULT-05, structural pins

The remaining named tests (RESULT-01's closed-enum controls, RESULT-03/D21-04's run-status/
per-state-count coupling controls, RESULT-05's score-property-ban and count-boundary controls, and
the two structural pins) were appended to `tests/test_demo1a_result_rules.py` and run against
Task 1's committed schema and module, which have the four `control_result` conditionals but no
root `allOf`, no `CONTROL_OUTCOMES`/`RESOLVED_OUTCOMES`/`RUN_STATUSES`/`is_success_shaped` on
`demo1a_contracts`, and no `no_resolved_control_counts`/`no_unresolved_control_counts` package
`$defs`. Seventeen of the twenty-four new tests (counting parametrize expansions) fail for the
real reason: every test that reads a module attribute Task 2 has not yet added
(`c.CONTROL_OUTCOMES`) raises `AttributeError`, either directly or through the shared
`_package_with_outcomes` helper; `test_the_run_status_rule_is_load_bearing` and
`test_per_state_counts_carry_exactly_the_six_outcome_keys` fail because the root `allOf` and its
supporting `$defs` do not exist yet. The other seven new tests (RESULT-01's outside-the-enum,
missing-outcome and load-bearing controls; RESULT-05's score-ban and count controls) pass already,
since 21-03's closed enum and `additionalProperties:false` already enforce them; this is the same
"RESULT-01's/RESULT-05's RED is the load-bearing leg alone" split the plan's `<objective>`
describes.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_result_rules.py tests/test_demo1a_assessment_package_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
17 failed, 85 passed in 1.07s
```

**One failing assertion, verbatim.** `test_the_outcome_enum_is_exactly_the_six_demo0_tokens`
fails because `demo1a_contracts` has not yet been given the new public `CONTROL_OUTCOMES`
constant:

```
    def test_the_outcome_enum_is_exactly_the_six_demo0_tokens() -> None:
        defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
>       assert defs_schema["$defs"]["control_outcome"]["enum"] == list(c.CONTROL_OUTCOMES)
                                                                       ^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo1a_contracts' has no attribute 'CONTROL_OUTCOMES'

tests\test_demo1a_result_rules.py:202: AttributeError
```

After adding `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`, `RUN_STATUSES`,
`SUCCESS_SHAPED_WORDS` and `is_success_shaped` to `demo1a_contracts.py`, and the root `allOf`
(three run-status conditionals) plus `$defs.no_resolved_control_counts`/
`no_unresolved_control_counts` to the package schema, the same command reported
`102 passed in 1.07s`.

## 21-05 Task 1 -- the golden-directory membership and negative-control tests were RED before the
golden fixture existed

**Context.** `tests/test_demo1a_golden_package_sweep_coverage.py` (its first four tests: the
pinned-file-set check, the credential-sweep-surface membership check, the schema-validity check,
and the planted-marker negative control) was written before
`tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` existed on disk. The golden
directory was moved out of the working tree to the session scratchpad (never deleted, never a
`git` operation -- a new, uncommitted file has no tracked state to preserve), the RED run below was
observed and recorded, and the directory was then moved back before the fixture was written for
real and the module was run again GREEN.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_golden_package_sweep_coverage.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
4 failed in 1.00s
```

**One failing assertion, verbatim.** The pinned golden-file-set check found no golden directory at
all:

```
    def test_the_golden_package_root_holds_exactly_the_pinned_fixture_files() -> None:
        golden_dir = REPO_ROOT / GOLDEN_PACKAGE_ROOT
>       assert golden_dir.is_dir(), f"golden package root does not exist: {golden_dir}"
E       AssertionError: golden package root does not exist: C:\temp\standars\hayes-verify\tests\fixtures\demo1a\golden
E       assert False
E        +  where False = is_dir()
E        +    where is_dir = WindowsPath('C:/temp/standars/hayes-verify/tests/fixtures/demo1a/golden').is_dir

tests\test_demo1a_golden_package_sweep_coverage.py:94: AssertionError
```

The other three failures under the missing fixture were the credential-sweep-surface membership
check (the golden path is absent from `sweep._scanned_surface()` when nothing is on disk to be
found by `git ls-files --others --exclude-standard`), and two `FileNotFoundError`s reading the
not-yet-written fixture bytes (the schema-validity test and the planted-marker negative control,
which copies the golden fixture's own bytes into a throwaway repository). After the golden
directory was restored and the fixture written, the same command reported `4 passed in <1s`, and
the combined verify (this module plus `tests/test_aa4_suite_credential_sweep.py` and
`tests/test_aa4_launcher_purity.py`) reported `50 passed in 24.45s`.

## 21-05 Task 2 -- the Phase 21 governance sweep's pinned-exclusion equality was RED with
`_EXCLUDED_DOCUMENTS` temporarily emptied

**Context.** With Task 1 committed, Task 2 appended
`test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface` to
`tests/test_demo1a_golden_package_sweep_coverage.py` (it passed immediately -- the ignored-run-root
boundary needs no new production code, only the sweep module and `.gitignore` semantics both
already committed) and wrote `tests/test_demo1a_phase21_governance.py` in full.
`_EXCLUDED_DOCUMENTS` was then set, by hand, in the working tree only (never committed in this
state), from `frozenset({"21-RESEARCH.md"})` to `frozenset()` -- an edit to a brand-new,
not-yet-committed file, so no `git diff --quiet` restoration proof applies (override 2's proof is
for already-tracked files); the constant was simply set back to its real value by hand afterward.
The full governance module was run with the exclusion emptied, and the pinned research line was
observed as an offender before the exclusion was restored.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_golden_package_sweep_coverage.py tests/test_demo1a_phase21_governance.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
2 failed, 9 passed in 1.08s
```

**Two failing assertions.** With `21-RESEARCH.md` no longer excluded,
`test_no_phase_twenty_one_document_invokes_a_bare_python` reported the document's one
pre-registered false-positive line (line 220, the same prose sentence
`21-01-PLAN.md`'s `<objective>` pre-registers as a measured false positive -- paraphrased rather
than quoted verbatim here, since a verbatim quote of that line's own text would itself trip this
same sweep once this record is committed, this file being a `21-*.md` document too) as an unbound
interpreter invocation, and `test_the_excluded_research_document_offends_only_on_its_pinned_lines`
failed on its own guard clause. The second failure is quoted verbatim, since it reproduces nothing
offender-shaped:

```
    def test_the_excluded_research_document_offends_only_on_its_pinned_lines() -> None:
        """The one excluded document, re-scanned rather than trusted. ..."""
        assert len(_EXCLUDED_DOCUMENTS) == 1
E       assert 0 == 1
E        +  where 0 = len(frozenset())

tests\test_demo1a_phase21_governance.py:154: AssertionError
```

That is the same RED signal from the opposite direction: the test that trusts the pin refuses to
run at all once the pin no longer names exactly one document. The other nine tests (both new
coverage-module tests, the plan reach and withheld-plan checks, the injected-line and
bound-interpreter non-vacuity legs) were unaffected by the emptied exclusion set and passed. After
`_EXCLUDED_DOCUMENTS` was restored to `frozenset({"21-RESEARCH.md"})`, the same command reported
`11 passed in <2s`, and the combined verify (this module, the Phase 21 governance module, and
`tests/test_demo1a_phase_governance.py`) reported `19 passed in 1.70s`.

## 21-06 Task 1 -- the tracer's Phase 22 directory finding was RED against a stub walk

**Context.** `tests/test_demo1a_checkpoint_ancestry.py`'s first two tests were written together
with `src/hayes_verify/demo1a_checkpoint_ancestry.py`, whose `pre_ruling_phase_artifact_commits`
was temporarily reduced to `return ()` unconditionally, right after its two precondition checks,
before the real depth-first walk was written. The first test builds a throwaway history
B -> X -> R -> Y (X adds a Phase 22 directory path before the ruling commit R; Y adds a Phase 23
directory path after it) and expects the walk to report exactly one finding, commit X; the second
test expects the empty tuple for the same shape without X. The stub could only ever satisfy the
second test.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_checkpoint_ancestry.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 failed, 1 passed in 2.99s
```

**One failing assertion, verbatim:**

```
    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
    )
>       assert findings == (
            {
                "commit": x_commit,
                "paths": (".planning/phases/22-applicability/22-CONTEXT.md",),
            },
        )
E       AssertionError: assert () == ({'commit': '...NTEXT.md',)},)
```

After the stub was replaced with the real walk (removing only the temporary `return ()` line, a
diff proven to restore the module to a byte-identical state with
`git diff --quiet -- src/hayes_verify/demo1a_checkpoint_ancestry.py; echo "EXIT=$?"` printing
`EXIT=0` once committed), the same command reported `2 passed in 3.24s`.

## 21-06 Task 2 -- the new-module control was RED against a classifier ignoring the artifact patterns

**Context.** With Task 1 committed, Task 2 appended the ten remaining tests to
`tests/test_demo1a_checkpoint_ancestry.py`. `is_phase_twenty_two_to_twenty_seven_path` was then
edited by hand, in the working tree only, so its second branch (DEMO-1A namespace path outside the
pinned union) returned `False` unconditionally instead of consulting
`is_demo1a_artifact_path`/`pinned_paths` -- leaving only the Phase 22-27 directory pattern branch
live. This is override 2's proof shape: the edit is undone by hand afterward, confirmed by
`git diff --quiet -- src/hayes_verify/demo1a_checkpoint_ancestry.py; echo "EXIT=$?"` printing
`EXIT=0`.

**RED command (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_checkpoint_ancestry.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
3 failed, 17 passed in 11.12s
```

**One failing assertion, verbatim (the new-module control named in the plan's own action step):**

```
    findings = a.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=ruling_commit,
    )
>       assert findings == (
            {"commit": x_commit, "paths": ("src/hayes_verify/demo1a_applicability.py",)},
        )
E       AssertionError: assert () == ({'commit': '...ility.py',)},)
```

The other two failures in the same run were the parametrized path-classification test's two cases
that depend on the same disabled branch (`src/hayes_verify/demo1a_applicability.py` and
`docs/demo1a/new.json`, both expected `True`) -- the same disabled logic, observed failing from a
second angle. After the classifier was restored by hand, the full module reported
`20 passed in 13.13s`.

## 21-10 Task 1 -- CR-01: the trailing-newline pattern-acceptance bug, generalised to all sixteen
nodes

**Context.** `tests/test_demo1a_target_contract_schema.py` gained the CR-01 section: the
pattern-bearing-node sweep, the pinned sample map, the protection predicate, the empirical
newline-rejection sweep, the guard-admission control and the two target-contract field controls.
This RED is a genuine RED against the four committed contract schemas, not a load-bearing leg: the
new tests were appended, the working-tree schema files were hand-reverted to their committed
content (`git show HEAD:schemas/...`), the command below was run, and only then were the shared
`no_control_characters` guard, its six shared-`$defs` wirings, the WR-03 length bounds and the
three inline-node wirings added to the four schema files.

The measured population confirms the plan's own pre-registration exactly: sixteen nodes across the
four schemas declare both `type: string` and a `pattern`; nine were unprotected on the committed
schemas, all nine named by the sweep's own failure message:

```
demo1a_contract_defs.schema.json#/$defs/target_id
demo1a_contract_defs.schema.json#/$defs/semantic_version
demo1a_contract_defs.schema.json#/$defs/evidence_source_class
demo1a_contract_defs.schema.json#/$defs/condition_code
demo1a_contract_defs.schema.json#/$defs/binding_id
demo1a_contract_defs.schema.json#/$defs/repository_relative_path
demo1a_target_contract.schema.json#/properties/repository/properties/repository_name
demo1a_supported_control_profile.schema.json#/properties/profile_id
demo1a_assessment_package.schema.json#/$defs/evidence_record/properties/source
```

**RED command (2026-09-17), run against the committed (unmodified) schemas:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_target_contract_schema.py
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
5 failed, 28 passed in 0.73s
```

**One failing assertion, verbatim.** `test_every_pattern_bearing_string_definition_is_protected`
names the nine unprotected pointers above (truncated by pytest's own diff formatter; the full nine
were printed separately with `-v` and are quoted whole above):

```
    def test_every_pattern_bearing_string_definition_is_protected() -> None:
        nodes = _pattern_bearing_string_nodes()
        assert len(nodes) >= 16, len(nodes)
        unprotected = [
            f"{schema_name}{pointer}" for schema_name, pointer, node in nodes if not _is_protected(node)
        ]
>       assert unprotected == [], unprotected
E       AssertionError: ['demo1a_contract_defs.schema.json#/$defs/target_id', 'demo1a_contract_defs.schema.json#/$defs/semantic_version', 'dem..._contract_defs.schema.json#/$defs/binding_id', 'demo1a_contract_defs.schema.json#/$defs/repository_relative_path', ...]
E       assert ['demo1a_cont...ve_path', ...] == []
E         
E         Left contains 9 more items, first extra item: 'demo1a_contract_defs.schema.json#/$defs/target_id'
E         Use -v to get more diff

tests\test_demo1a_target_contract_schema.py:529: AssertionError
```

The other four failures were `test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value`
(the same nine, empirically: each pinned sample accepted a trailing newline appended),
`test_the_control_character_guard_admits_clean_strings_and_every_non_string_instance` (the guard
`$defs` entry did not exist yet on the committed schema, so the test's own existence assertion
failed cleanly rather than raising an unresolved-`$ref` error), and the two parametrized cases of
`test_a_trailing_newline_in_a_pattern_only_target_field_is_rejected` (`target_id` and
`repository.repository_name`, both accepted with zero errors).

After adding the guard and its nine wirings (zero deleted lines across all four schema files,
confirmed by `git diff --numstat -- schemas/`), the same command reported `33 passed in 0.56s`, and
the two re-measurement tests named in Task 1's own acceptance criteria, run individually, reported
`2 passed` where they had reported `2 failed` before.

## 21-10 Task 2 -- CR-01: the profile-side and package-side trailing-newline controls

**Context.** Task 1 committed the shared guard, so these controls cannot be run against an
unprotected committed schema without un-committing a fix -- forbidden by override 2, and theatre in
any case. Their RED is therefore the load-bearing leg alone, exactly the shape `21-04-PLAN.md`'s
own `<objective>` established for RESULT-01 and RESULT-05: the same named control, run against a
deep copy of `load_contract_schemas()` with that one guard deleted, observed accepting the invalid
document. There is no failing pytest count to quote here -- the load-bearing-leg tests are designed
to pass, and their passing is the evidence: each one removes the guard from the exact definition
its sibling rejection test relies on, and asserts the document that sibling test rejects is
accepted once the guard is gone.

**Profile-side leg (2026-09-17), run alone, before the rejection tests were exercised together with
it:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    "tests/test_demo1a_supported_control_profile_schema.py::test_the_profile_trailing_newline_guard_is_load_bearing"
```

```
6 passed in 0.35s
```

All six parametrized cases (`profile_id`, `profile_version`, `evidence_source_classes[0]`,
`controls[0].collector_id`, `controls[0].control_version`, `controls[3].human_review_triggers[0]`)
passed: with the guard popped from the definition each field reaches, the same trailing-newline
document that the sibling `test_a_trailing_newline_in_a_pattern_only_profile_field_is_rejected`
rejects validates with `[]`.

**Package-side leg (2026-09-17):**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    "tests/test_demo1a_assessment_package_schema.py::test_the_package_trailing_newline_guard_is_load_bearing"
```

```
7 passed in 0.40s
```

All seven parametrized cases (`target_binding.target_id`, `evidence_records[0].source`,
`evidence_records[0].evidence_source_class`, `unresolved_conditions[0].condition_code`,
`control_results[5].applicability_rule_citations[0].path`,
`control_results[0].provenance.collector_id`, `control_results[0].control_version`) passed on the
same basis.

The full combined verify, run after both modules' complete sections were in place:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_supported_control_profile_schema.py tests/test_demo1a_assessment_package_schema.py \
    tests/test_demo1a_target_contract_schema.py
```

reported `150 passed in <2s`, and `tests/test_demo1a_phase21_governance.py`, which sweeps this
plan's own `21-10-PLAN.md` and this file's own new sections, reported all of its own checks green.

## 21-11 Task 1 -- CR-02: a dangling ruling-record commit was consumable

**Context.** `21-REVIEW.md` CR-02 found that `profile_consumption_refusal` accepts a cited ruling
record commit that exists in the local object database but is attached to no ref -- a commit
built with `hash-object -w`, `git mktree` and `git commit-tree`, exactly the shape a fully "ruled"
looking, but never pushed, never merged, never branch-updated commit takes. The finding was
reproduced against the committed (unfixed) module before any edit to it.

**RED command (2026-09-17), run against the committed module, before
`PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` or `ruling_commit_is_recorded` existed:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    "tests/test_demo1a_profile_consumption_gate.py::test_a_dangling_committed_ruling_record_is_refused" \
    "tests/test_demo1a_profile_consumption_gate.py::test_the_same_dangling_commit_is_consumable_once_it_is_reachable"
```

**RED summary line, verbatim (read from pytest's own output, never from a piped exit code):**

```
1 failed, 1 passed in 1.93s
```

**The single most important failing assertion of this whole plan, verbatim.** The gate returned
`None` -- consumable -- for a commit no ref points at, while the same test had already confirmed
`blob_at_commit` still resolved the record's blob at that commit: the object was present, the
history was not.

```
    document = _developer_ruling_profile(commit=dangling_commit, path=_RULING_RECORD_PATH)
    refusal = g.profile_consumption_refusal(document, repository_root=repo)
>       assert refusal == "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE"
E       AssertionError: assert None == 'PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE'
```

**GREEN**, after `ruling_commit_is_recorded`, `ProfileConsumptionPreconditionError`, the required
`reachable_from` parameter and `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` (inserted at
`REFUSAL_CODES` index 5) were added, and every existing call site in the test module was threaded
with `reachable_from`:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_profile_consumption_gate.py
```

```
19 passed in 7.19s
```

**Task 1 verify one-liner** (refusal-code tuple length and index, both entry points' `reachable_from`
required and keyword-only with no default, the git-verb allowlist unwidened):

```
8 5 KEYWORD_ONLY True True ['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']
```

`EXIT=0`.

**Helper byte-identity re-measurement** (override -- the two throwaway helpers two other modules
import by basename): `_init_throwaway` `1526bdfc65f8148ae5e9eab7f91713f48267bcc0e6f230fec5def1207bd1936f`,
`_commit_files_in_throwaway` `0452f4f576958914fdb5e78e88c03ec679bf85b013366873bff80cff1ec0580f` --
both identical to the planner's pre-registered digests; neither helper changed.
`tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_golden_package_sweep_coverage.py`
reported `29 passed in 36.95s`.

**DEMO-0 regression** (override 6, `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`):

```
1133 passed in 1568.04s (0:26:08)
```

**Lint / line-length regression**, unchanged from the disclosed pre-existing baseline:

```
1 failed, 7 passed
```

naming only `demo1a_reconciliation.py`'s carve-out drift (ruled "Carry as disclosed debt"
2026-09-17) -- not this plan's to fix, re-log or chase, and not touched.

## 21-11 Task 2 -- the controls proving the reachability check cannot be skipped, omitted or
merely described

**Context.** Task 1 committed the fix, so these controls cannot be run against an unfixed
committed module without a git undo, which override 2 forbids (the identical shape
`21-10-PLAN.md`'s own Task 2 RED section already used, citing `21-04-PLAN.md`'s precedent for
RESULT-01/RESULT-05). Their RED is therefore the non-vacuity leg instead: each control is first
run against a deliberately weakened synthetic subject and observed reporting, rather than a
failing pytest run against this module.

**The AST wiring control's non-vacuity leg** (`test_the_ancestry_wiring_check_fires_on_a_module_without_it`)
and **the capability-control-gate check's non-vacuity leg**
(`test_the_control_gate_check_fires_on_a_planted_missing_gate`), run together (2026-09-17):

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    "tests/test_demo1a_profile_consumption_gate.py::test_the_ancestry_wiring_check_fires_on_a_module_without_it" \
    "tests/test_demo1a_profile_consumption_gate.py::test_the_control_gate_check_fires_on_a_planted_missing_gate"
```

```
2 passed in 0.21s
```

Both passed on their first run: `test_the_ancestry_wiring_check_fires_on_a_module_without_it`
applied the same three AST assertions `test_the_gate_calls_an_ancestry_check` makes against the
real module to a synthetic source with the `is_ancestor` import and both call sites removed, and
observed every assertion correctly report `False` -- proving the real check is capable of failing,
not merely capable of passing. `test_the_control_gate_check_fires_on_a_planted_missing_gate`
applied the same computation `test_every_declared_capability_control_names_a_gate_that_exists`
makes to a tuple carrying one planted `(control, gate)` pair whose gate is not a real test defined
in this file, and observed it reported in `failures` rather than passing vacuously.

**Full module + `test_demo1a_checkpoint_record.py` combined verify:**

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1a_profile_consumption_gate.py tests/test_demo1a_checkpoint_record.py
```

```
44 passed in 7.89s
```

27 tests collected in `tests/test_demo1a_profile_consumption_gate.py` alone (19 from Task 1, 8 new
in this task): `test_the_trusted_head_parameter_has_no_default`,
`test_the_gate_calls_an_ancestry_check`, `test_the_ancestry_wiring_check_fires_on_a_module_without_it`,
`test_every_declared_capability_control_names_a_gate_that_exists`,
`test_the_control_gate_check_fires_on_a_planted_missing_gate`,
`test_an_unresolvable_trusted_head_raises_the_precondition_error`,
`test_a_malformed_trusted_head_raises_the_reader_own_guard`,
`test_the_early_refusals_make_no_git_call`.

**Governance sweep** (`tests/test_demo1a_phase21_governance.py`, which sweeps this plan's own
`21-11-PLAN.md` and both of this file's new sections above):

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase21_governance.py
```

```
6 passed in 0.18s
```

**Plan-end sweep** over all twenty `tests/test_demo1a_*.py` files (override 6):

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py
```

```
667 passed in 651.61s (0:10:51)
```

This differs from both pre-registered baselines (`620 passed` measured at HEAD before Phase 21's
gap-closure plans; `1 failed, 619 passed` from `21-09`'s own sweep) and from `21-10`'s own observed
`657 passed`, because this plan grows `tests/test_demo1a_profile_consumption_gate.py` from 19
tests (measured after Task 1's own commit) to 27 (measured after Task 2's own commit) -- Task 2
alone appended 8 new test declarations. Zero failures were observed; per override 13 the observed
figure is recorded as measured rather than reconciled to either named baseline, and no attempt is
made to force the arithmetic to close exactly against `21-10`'s own figure.

**DEMO-0 regression** (override 6, run again after Task 2's test-file change):

```
1133 passed in 1577.04s (0:26:17)
```

**Two disclosed pre-existing failures, carried forward unchanged, neither this plan's to fix:**
`tests/test_lint_line_length_regression.py` reports `1 failed, 7 passed` (the
`demo1a_reconciliation.py` carve-out drift, ruled "Carry as disclosed debt" 2026-09-17); the
`tests/test_demo1a_adoption_manifest.py` order-dependent isolation failure
(`.planning/WINDOWS.md` entry id 3) is not independently re-measured here since every
`tests/test_demo1a_*.py` sweep this plan runs is a single pytest process, never concurrent with
another.
