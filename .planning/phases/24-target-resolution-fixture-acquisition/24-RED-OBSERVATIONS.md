# Phase 24 RED observations

This file is Phase 24's record of every negative control observed failing before its production
code existed or while its check was neutralised: for each task that adds one, the command, the
test runner's own summary line, and one failing assertion verbatim.

The file is append-only (standing constraint 7 of every Phase 24 plan). A later task adds a dated
`## 24-NN Task M -- <test names>` section at the end and never edits an earlier one; each commit's
`git diff --numstat HEAD~1 -- <this file>` deleted-lines column reads `0`.

## 24-01 Task 1 -- the supplementary declared-path walk

Date: 2026-09-20. Executor: gsd-executor for plan 24-01, HEAD `d73c3c0a85` before the task.

`test_the_supplementary_walk_surfaces_a_declared_escaping_shape` (parametrized over all six
`_ESCAPING_LATER_PHASE_SHAPES`), `test_the_supplementary_walk_is_load_bearing` and
`test_the_union_preserves_the_composed_findings` were added to
`tests/test_demo1a_profile_ancestry.py` before `declared_path_artifact_commits` existed in
`src/hayes_verify/demo1a_profile_ancestry.py` and before
`pre_profile_ruling_phase_artifact_commits` unioned its findings, then run against the tree as
written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py -k "supplementary_walk or union_preserves"

The runner's own summary line:

    8 failed, 16 deselected in 22.94s

The failing assertion, verbatim, for one of the six parametrized legs
(`test_the_supplementary_walk_surfaces_a_declared_escaping_shape[src/hayes_verify/collectors/repository.py]`):

    >       assert _walk(repo, commits) == ({"commit": commits["before"], "paths": (shape,)},)
    E       AssertionError: assert () == ({'commit': '...itory.py',)},)
    E
    E         Right contains one more item: {'commit': '1fce5aca1f7ec3b6416dce04b9b29a5b8604611b', 'paths': ('src/hayes_verify/collectors/repository.py',)}

All six parametrized legs failed the same way (empty tuple vs. the expected single finding), and
`test_the_supplementary_walk_is_load_bearing` / `test_the_union_preserves_the_composed_findings`
failed identically on their first assertion -- rebinding the (still-empty, real)
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` constant changed nothing, because
`pre_profile_ruling_phase_artifact_commits` did not yet call any supplementary walk. This
reproduces the module docstring's own stated limit ("declaring a path is necessary and not
sufficient") as a measurement rather than a claim, before it was closed.

After `declared_path_artifact_commits` was added and unioned in, the full file
(`tests/test_demo1a_profile_ancestry.py`, no `-k` filter) read:

    24 passed in 194.75s (0:03:14)

## 24-01 Task 2 -- populating the declared path set

Date: 2026-09-20. Executor: gsd-executor for plan 24-01, HEAD `578bed93d5` before the task.

`test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface` (replacing
`test_the_phase_24_to_27_declared_path_set_ships_empty`),
`test_the_phase_24_declared_paths_carry_no_escaping_shape`, and the widened
`test_the_path_set_cardinality_pins_survive_optimisation` /
`test_the_cardinality_pin_fires_on_a_planted_short_set` were written before
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` was populated, then run against the tree as
written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_ancestry.py -k "names_the_phase_24_surface or \
        carry_no_escaping_shape or cardinality_pins_survive or cardinality_pin_fires"

The runner's own summary line:

    4 failed, 21 deselected in 0.27s

The failing assertion, verbatim, from `test_the_cardinality_pin_fires_on_a_planted_short_set` (the
clearest signal, since it exercises the real `_require_cardinality` call against the still-empty
constant rather than a planted short set):

    >           assert ancestry._require_cardinality(name, paths, expected) is None
    E           hayes_verify.demo1a_profile_ancestry.PathSetCardinalityError: PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS holds 0 paths, expected 13

The other three failed identically in shape: `assert 0 == 13`, `where 0 = len(frozenset())`. After
the set was populated with the thirteen paths, the same command (same `-k` filter, four tests
selected) read:

    4 passed, 21 deselected in 0.41s

## 24-01 Task 3 -- TARGET-02's byte-unchanged named check, the load-bearing leg

Date: 2026-09-20. Executor: gsd-executor for plan 24-01, HEAD `a485bfc019` before the task.

`tests/test_demo1a_target_allowlist_pins.py` was written with `_git_diff_quiet` deliberately
returning the literal `0` unconditionally (never invoking git at all), so that
`test_the_byte_unchanged_pin_fires_on_a_planted_revision` -- the load-bearing leg -- would observe
a real failure before the real helper existed.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_allowlist_pins.py -k "fires_on_a_planted_revision"

The runner's own summary line:

    1 failed, 2 deselected in 0.41s

The failing assertion, verbatim:

    >       assert _git_diff_quiet(parent, (target,)) != 0
    E       AssertionError: assert 0 != 0
    E        +  where 0 = _git_diff_quiet('38beee339f871e3a4d01f4ff5bece93e495cbb93', ('src/hayes_verify/demo0_git_reader.py',))

After `_git_diff_quiet` was replaced with the real, hardened `subprocess.run` implementation, the
full file read:

    3 passed in 0.54s

## 24-02 Task 1 -- widening the consumer predicate arm by arm (VER-23-01)

Date: 2026-09-20. Executor: gsd-executor for plan 24-02, HEAD `fa87115ddd` before the task.

`test_the_consumer_predicate_arms_are_the_measured_set`,
`test_the_candidate_arm_fires_on_a_planted_candidate_reader` and
`test_the_conditions_module_declares_the_rule_vocabulary_without_consuming_a_profile` were added to
`tests/test_demo1a_profile_boundaries.py`, referencing `_profile_consumption_arms`, before that
function existed (the module still carried only the unwidened `_consumes_a_profile`), then run
against the tree as written. `test_the_unruled_rule_ids_are_derived_from_the_membership_rules` was
added in the same edit but needed no widening to pass, since `_RULED_RULE_ID` /
`_UNRULED_RULE_IDS` are derived facts independent of the predicate; it is recorded here as the one
test of the four that passed before the widening, not as a false RED.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py -k "arms_are_the_measured_set or \
        candidate_arm_fires or unruled_rule_ids_are_derived or \
        conditions_module_declares_the_rule_vocabulary"

The runner's own summary line:

    3 failed, 1 passed, 15 deselected in 0.27s

The failing assertion, verbatim, from `test_the_consumer_predicate_arms_are_the_measured_set` (the
other two failed identically, each at their own first reference to the missing name):

    >           name: _profile_consumption_arms(source)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^
    E       NameError: name '_profile_consumption_arms' is not defined

After `_profile_consumption_arms` was added, `_consumes_a_profile` redefined atop it, the
`_CANDIDATE_PROFILE_TOKEN` / `_RULED_RULE_ID` / `_UNRULED_RULE_IDS` constants added, the
`_CONSUMER_ALLOWLIST` widened to five names, `_approved_path_consumption_offences` generalised to
take `token`, and the sixth planted module (`planted_candidate_reader.py`) added, the full file
(`tests/test_demo1a_profile_boundaries.py`, no `-k` filter) read:

    19 passed in 1.34s

## 24-02 Task 2 -- widening the consumer sweep's module scope, declaring the routing scope (SEC-23-01)

Date: 2026-09-20. Executor: gsd-executor for plan 24-02, HEAD `bc9ef17b9a` before the task.

`_all_source_module_names`, `_outside_glob_module_names`, `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` and
four new tests (`test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate`,
`test_the_widened_module_scope_fires_on_a_planted_non_demo1a_consumer`,
`test_the_outside_glob_routing_exemptions_are_the_measured_set`,
`test_the_module_scope_figures_are_the_measured_set`) were authored together in one edit rather
than test-then-production, because every one is additive (no existing predicate is widened this
task, unlike Task 1's `_consumes_a_profile`). To recover a genuine RED-equivalent signal rather
than merely asserting the tests are non-vacuous, `_all_source_module_names` was neutralised in
place to `return ()` after the full suite passed, and the affected tests were re-run:

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_profile_boundaries.py -k "widened_module_scope_fires or \
        module_scope_figures"

The runner's own summary line (against the neutralised function):

    2 failed, 21 deselected in 0.73s

The failing assertion, verbatim, from `test_the_module_scope_figures_are_the_measured_set`:

    >       assert globbed <= all_source
    E       AssertionError: assert {'demo1a_adop...stry.py', ...} <= set()

The neutralisation was then reverted (`_all_source_module_names` restored to its real body) before
a second, independent load-bearing check: `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`'s `"evaluators.py"`
entry was commented out and `test_the_outside_glob_routing_exemptions_are_the_measured_set` was
re-run alone:

    1 failed, 22 deselected in 3.36s

    >       assert set(_fallback_bypasses(_MODULE_DIR, outside)) == _OUTSIDE_GLOB_ROUTING_EXEMPTIONS
    E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
    E         Extra items in the left set:
    E         'evaluators.py'

Both neutralisations were reverted (file restored to the version written before either check,
confirmed by `git diff --stat` reporting only additions against the Task 1 commit). The full file
then read:

    23 passed in 2.47s

## 24-02 Task 3 -- the Phase 24 document sweep, and the offenders it finds

Date: 2026-09-20. Executor: gsd-executor for plan 24-02, HEAD `62c2e89495` before the task.

**Self-scanning discipline for this section.** This ledger file is itself matched by the `24-*.md`
glob the sweep below scans, and the sweep's own exclusion set must stay empty
(`test_the_phase_twenty_four_sweep_carries_no_exclusion`). Reproducing an offending line's exact
runner-plus-flag text in this section would make this section a twelfth offender. What follows
therefore names offending lines by file and line number, and describes their shape in prose,
without reassembling the flagged runner word next to a flag or path argument anywhere below.

`tests/test_demo1a_phase24_governance.py` was written in full (modelled on
`tests/test_demo1a_phase23_governance.py`, importing `_line_has_offending_interpreter` /
`_line_has_offending_runner` from `test_demo0_phase_governance` rather than reimplementing them).
Its interpreter-sweep test was first run against the tree with the two documents below in their
pre-repair state (restored by hand for this observation after an initial pass had already fixed
them, so this RED evidence is the test's own, not merely a hand re-derivation of the same count).

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_phase24_governance.py -k unbound_interpreter

The runner's own summary line (pre-repair):

    1 failed, 7 deselected in 0.22s

The failing assertion named eleven offenders by file and line number: `24-RESEARCH.md` lines 713,
715, 716, 717, 719, 720, 721, 725, 801 and 886 (ten table-cell and prose occurrences of the bare
test-runner console script as a command's first word, each followed by a flag or a path-shaped
argument), plus `24-VALIDATION.md` line 129 (one occurrence of the bare interpreter word followed
by the module flag).

**Deviation from the plan's own measurement, found by this RED run, not assumed.** The plan's
action text states the offenders are ten lines, all in `24-RESEARCH.md`, at the ten line numbers
above. This RED run found an **eleventh**, in `24-VALIDATION.md` at line 129 -- not a real
invocation but a false-positive trip of the interpreter detector on prose reporting a **zero**
count of exactly the shape it flags (the shared detector cannot distinguish a negated count from a
real command: the interpreter word followed by whitespace then the module flag matches the
invocation shape regardless of the sentence's meaning). This is recorded as a Rule 1 (bug)
deviation in the plan's own measurement, not adjusted to fit: the task's acceptance criteria
require the full sweep across every `24-*.md` to read `0`, which is unreachable while an eleventh
offender exists undetected. Fix: the prose's two words were split into two separate inline-code
spans instead of one, preserving the claim's meaning exactly while no longer placing the module
flag syntactically adjacent to the interpreter word.

All ten `24-RESEARCH.md` lines were repaired by prefixing the bound interpreter spelling onto each
bare runner occurrence, applied through a byte-level Python script (never the Edit tool, preserving
the file's LF-only endings) so the substitution changed nothing else on each line.
`24-VALIDATION.md`'s line 129 was repaired the same way, byte-level, one line changed. After both
repairs, the sweep command above (`-k unbound_interpreter`) read:

    1 passed in 0.13s

The full test file then read:

    8 passed in 0.14s

and `tests/test_demo1a_profile_boundaries.py tests/test_demo1a_phase24_governance.py` together
read:

    31 passed in 1.90s

## 24-03 Task 1 -- the fixture-repository recipe and its test-time builder

Date: 2026-09-20. Executor: gsd-executor for plan 24-03, HEAD `f4f2e41cb3` before the task.

`test_the_fixture_target_registry_document_is_well_formed` and
`test_the_recipe_rebuilds_a_throwaway_repository_with_a_resolvable_identity_ref` were written
against the recipe loader and test-time builder in `tests/test_demo1a_target_resolution.py`, then
run with the committed recipe document
(`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`) temporarily moved
aside, so the RED evidence below is the test's own rather than a hand-derivation of the same
failure.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py

The runner's own summary line (recipe file absent):

    2 failed in 6.91s

The failing assertion, verbatim, from `test_the_fixture_target_registry_document_is_well_formed`
(the other test failed identically, at the same `_load_recipe` call):

    >       return json.loads(FIXTURE_TARGET_REGISTRY_PATH.read_bytes().decode("utf-8"))
    E       FileNotFoundError: [Errno 2] No such file or directory:
    'C:\\temp\\standars\\hayes-verify\\tests\\fixtures\\demo1a\\target_repositories\\fixture_target_repositories.json'

After the recipe document was restored to its committed position, the same command read:

    2 passed in 1.35s

## 24-03 Task 2 -- the target resolver module and its five-code chain

Date: 2026-09-20. Executor: gsd-executor for plan 24-03, HEAD `4448044371` before the task.

`test_the_declared_refusal_codes_are_derived_from_the_enforced_chain` was added to
`tests/test_demo1a_target_resolution.py` together with the module import
`from hayes_verify import demo1a_target_resolution as t`, before
`src/hayes_verify/demo1a_target_resolution.py` existed.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py

The runner's own summary line (module absent):

    1 error in 0.38s

The failing collection error, verbatim:

    >   from hayes_verify import demo1a_target_resolution as t
    E   ImportError: cannot import name 'demo1a_target_resolution' from 'hayes_verify'

After `src/hayes_verify/demo1a_target_resolution.py` was written with the five-code
`_TARGET_CHECKS` chain, the same command read:

    3 passed in 1.14s

## 24-03 Task 3 -- the positive path, `_registration_for`, and a genuine RED-equivalent signal

Date: 2026-09-20. Executor: gsd-executor for plan 24-03, HEAD `10686d2bd2` before the task.

`_registration_for` and its four named tests
(`test_a_registered_repository_at_the_contracted_sha_is_not_refused`,
`test_the_root_commit_fingerprint_is_the_parentless_commit`,
`test_the_resolver_reaches_only_the_two_declared_verbs`,
`test_the_resolution_writes_nothing_to_the_fixture_repository`) are additive against an already
fully-implemented `demo1a_target_resolution.py` (Task 2 wrote every predicate this positive path
exercises), so all four passed the moment they were written -- the same "additive, no existing
predicate is narrowed" situation `24-02 Task 2`'s ledger entry records. To recover a genuine
RED-equivalent signal rather than merely asserting the tests are non-vacuous,
`root_commit_of` was neutralised in place (`return commit` before the real first-parent walk) and
the two tests most directly exercising it were re-run.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py -k "not_refused or parentless_commit"

The runner's own summary line (against the neutralised function):

    1 failed, 1 passed, 5 deselected in 2.00s

`test_a_registered_repository_at_the_contracted_sha_is_not_refused` passed even neutralised,
because `_registration_for` and `_repository_identity_matches` both call the same (neutralised)
`root_commit_of`, so the comparison stayed internally consistent -- recorded here rather than
hidden, since it shows that test alone does not pin `root_commit_of`'s own correctness.
`test_the_root_commit_fingerprint_is_the_parentless_commit` is what caught it, failing exactly as
expected:

    >       assert root == shas[0]
    E       AssertionError: assert '46a936c41fda...d08c9ba606906' == 'daa440cd8396...b277bccc92e51'

The neutralisation was then reverted (`git diff --stat` against the file confirmed the working
tree matched Task 2's committed state exactly, byte for byte). The full file then read:

    7 passed in 6.68s

## 24-04 Task 1 -- the committed platform fixtures and the seam's positive path

Date: 2026-09-20. Executor: gsd-executor for plan 24-04, HEAD `5208e86cd7` before the task.

`test_the_committed_platform_fixtures_are_the_two_platform_controls` and
`test_the_seam_returns_one_record_per_committed_fixture` were added to
`tests/test_demo1a_platform_evidence_provider.py` while
`src/hayes_verify/demo1a_platform_evidence_provider.py` was moved aside (renamed to
`demo1a_platform_evidence_provider.py.bak`), then run against the tree as written.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_platform_evidence_provider.py

The runner's own summary line (against the tree with the module absent):

    1 error in 0.22s

The failing collection error, verbatim:

    ImportError while importing test module 'C:\temp\standars\hayes-verify\tests\test_demo1a_platform_evidence_provider.py'.
    tests\test_demo1a_platform_evidence_provider.py:31: in <module>
        from hayes_verify import demo1a_platform_evidence_provider as provider
    E   ImportError: cannot import name 'demo1a_platform_evidence_provider' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)

The module was restored to its written content (no functional change from what Task 1 committed)
and the same command re-run:

    2 passed in 0.70s

## 24-04 Task 2 -- the capability controls

Date: 2026-09-20. Executor: gsd-executor for plan 24-04, HEAD `5496f91e3e` before the task.

`test_every_declared_capability_control_names_a_gate_that_exists` and five sibling tests were
added to `tests/test_demo1a_platform_evidence_provider.py` while `CAPABILITY_CONTROL_GATES` was
trimmed out of `src/hayes_verify/demo1a_platform_evidence_provider.py` (the rest of the module
already carried the correct implementation from Task 1, so the other five new tests in this batch
passed the moment they were written -- the same "additive, no existing predicate is narrowed"
situation `24-01 Task 2`'s and `24-03 Task 2`'s ledger entries record). The named test above is
what caught the missing declaration, failing exactly as expected.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_platform_evidence_provider.py

The runner's own summary line (against the tree with `CAPABILITY_CONTROL_GATES` trimmed):

    1 failed, 7 passed in 1.76s

The failing assertion, verbatim:

    >       assert len(provider.CAPABILITY_CONTROL_GATES) == 3
    E       AttributeError: module 'hayes_verify.demo1a_platform_evidence_provider' has no attribute 'CAPABILITY_CONTROL_GATES'

`CAPABILITY_CONTROL_GATES` was restored (no functional change from what this task commits) and the
same command re-run:

    8 passed in 1.71s

## 24-04 Task 3 -- both no-network proofs

Date: 2026-09-20. Executor: gsd-executor for plan 24-04, HEAD `0256e599c4` before the task.

**The block-installed non-vacuity leg, run as the plan's own acceptance criterion requires.**
`test_the_network_block_is_installed_in_this_run` was run once without `-p tests.aa4_suite_netblock`
to prove the block-installed check is not vacuous.

Command:

    ./.venv/Scripts/python.exe -m pytest -q \
        tests/test_demo1a_platform_evidence_provider.py -k network_block_is_installed

The runner's own summary line (plugin not loaded):

    1 failed, 12 deselected in 0.28s

The failing assertion, verbatim:

    >       assert aa4_suite_netblock._is_installed() is True
    E       assert False is True

**The purity-analyser identity leg, additive against an already fully-implemented module** (the
same "additive, no existing predicate is narrowed" situation `24-01 Task 2`'s, `24-03 Task 2`'s and
`24-04 Task 2`'s ledger entries record: five of the six Task 3 tests passed the moment they were
written, because `import_closure` was already the genuine cross-module import). To recover a
genuine RED-equivalent signal for `test_the_purity_analyser_is_the_launcher_gates_analyser`,
`import_closure` was neutralised in place immediately after its import (rebound to a throwaway
lambda) and the same test re-run in isolation.

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_platform_evidence_provider.py -k purity_analyser_is_the_launcher_gates_analyser

The runner's own summary line (against the neutralised import):

    1 failed, 12 deselected in 0.28s

The failing assertion, verbatim:

    >       assert import_closure is test_aa4_launcher_purity.import_closure
    E       assert import_closure is <function import_closure at 0x00000250D49E80E0>

The neutralisation was then reverted (the file was restored to its pre-neutralisation content,
byte for byte). The full file then read, with the plugin loaded:

    13 passed in 0.65s

A defect was found and fixed while writing this task, recorded rather than silently corrected:
`test_the_network_block_is_installed_in_this_run` initially caught the precise
`aa4_suite_netblock.NetworkAccessBlockedError` and failed even under `-p` -- the block installed
under the plugin identity (`tests.aa4_suite_netblock`) raises that identity's own class object,
which is not the same object as the `aa4_suite_netblock.NetworkAccessBlockedError` this file's bare
import binds, even though the two are defined identically (`tests/aa4_suite_netblock.py`'s own
CR-G03 docstring paragraph). The test now catches `OSError`, following
`tests/test_aa4_suite_offline.py`'s own precedent for exercising an already-installed block under
a different identity than the one that installed it.

## 24-05 Task 1 -- one named test per refusal code, and the reachability sweep

Date: 2026-09-20. Executor: gsd-executor for plan 24-05, HEAD `91c7267d21` before the task.

Every predicate `demo1a_target_resolution.py` exercises already existed (plan 24-03's own scope),
so the six new tests this task adds are additive against an already fully-implemented module --
the same "additive, no existing predicate is narrowed" situation several earlier Phase 24 ledger
entries record. To recover a genuine RED-equivalent signal rather than merely asserting the tests
are non-vacuous, two predicates were neutralised in place, one at a time, and reverted
byte-for-byte (`git status --porcelain -- src/hayes_verify/demo1a_target_resolution.py` empty)
immediately after each measurement.

**Round 1: `_identity_ref_still_points_at_the_contracted_sha` neutralised to `return True`.**

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py

The runner's own summary line (against the neutralised predicate, full file including plan
24-05 Task 2's tests, written in the same edit as Task 1's):

    5 failed, 16 passed in 22.45s

The failing assertion, verbatim, from `test_a_moved_identity_ref_is_refused` (this task's own
test; `test_each_declared_code_is_individually_reachable` failed identically at its `ref_moved`
driver):

    >       _assert_refusal_and_raise(contract, registry, t.TARGET_REF_MOVED)
    E       AssertionError: assert None == 'TARGET_REF_MOVED'

**Round 2: `_commit_sha_is_full_length` neutralised to `return True`.**

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py -k "short_commit_sha or individually_reachable or \
        sha_too_short_refusal_is_load_bearing"

The runner's own summary line:

    3 failed, 18 deselected in 3.09s

The failing assertion, verbatim, from `test_a_short_commit_sha_is_refused_before_any_git_call`
(the chain proceeds past the malformed SHA to check 4, which refuses it loudly through
`MalformedObjectNameError` rather than a code -- proving check 1 is what prevents the malformed
value reaching that far in the first place):

    >       _assert_refusal_and_raise(short_contract, registry, t.TARGET_SHA_TOO_SHORT)
    E       hayes_verify.demo1a_git_reader.MalformedObjectNameError: object name '1282c4e' does
    not match '^[0-9a-f]{40}$'

Both neutralisations were reverted (each confirmed byte-for-byte with
`git status --porcelain -- src/hayes_verify/demo1a_target_resolution.py` reporting nothing). The
full file then read:

    21 passed in 24.03s

(21, not 13 -- this run included plan 24-05 Task 2's tests, written in the same editing session
before the two commits were split apart. Task 1's own file, as committed, reads 13 passed alone;
see the Task 2 ledger entry below for its own isolated count.)

## 24-05 Task 2 -- a load-bearing leg for every code, and for the chain itself

Date: 2026-09-20. Executor: gsd-executor for plan 24-05, HEAD (Task 1's commit) before this task.

The same two neutralisation rounds recorded under Task 1 above are this task's own RED evidence
for the legs they reach, since both rounds were run against the combined Task 1 + Task 2 file
before the two tasks' tests were split into separate commits.

Round 1 (`_identity_ref_still_points_at_the_contracted_sha` neutralised) additionally failed
`test_the_object_missing_refusal_is_load_bearing`, `test_the_ref_moved_refusal_is_load_bearing`
and `test_the_declared_chain_is_load_bearing` -- all three named in the round's own summary line
above (`5 failed, 16 passed`). The failing assertion, verbatim, from
`test_the_ref_moved_refusal_is_load_bearing` (its own "before" real-answer assertion, not its
`monkeypatch` leg):

    >       assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_REF_MOVED
    E       AssertionError: assert None == 'TARGET_REF_MOVED'

Round 2 (`_commit_sha_is_full_length` neutralised) additionally failed
`test_the_sha_too_short_refusal_is_load_bearing`'s own "before" real-answer assertion, named in
the round's own summary line above (`3 failed, 18 deselected`):

    >       assert t.target_resolution_refusal(contract, registry=registry) == t.TARGET_SHA_TOO_SHORT
    E       hayes_verify.demo1a_git_reader.MalformedObjectNameError: object name '56c2341' does
    not match '^[0-9a-f]{40}$'

After both neutralisations were reverted (confirmed byte-for-byte, see Task 1's entry), Task 2's
own file, as committed (Task 1's tests plus Task 2's), read:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_resolution.py

    21 passed in 24.98s

## 24-05 Task 3 -- TARGET-02's second half: no fifth allowlist, sanctioned-reader closure

Date: 2026-09-20. Executor: gsd-executor for plan 24-05, HEAD `114bc7c037` before the task.

Two of this task's four new tests are the load-bearing legs for the other two, so RED evidence was
gathered by neutralising this task's own new helper and constant in `tests/test_demo1a_target_
allowlist_pins.py`, one at a time, reverted immediately after each measurement.

**Round 1: `_no_fifth_allowlist_problems` neutralised to `return []` unconditionally.**

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_allowlist_pins.py -k "declares_no_verb_allowlist or \
        no_allowlist_scan_fires"

The runner's own summary line:

    1 failed, 1 passed, 6 deselected in 0.25s

`test_the_target_resolver_declares_no_verb_allowlist_of_its_own` passed even neutralised (the same
"additive, no existing predicate is narrowed" situation several earlier Phase 24 ledger entries
record: the real resolver source is genuinely clean, so an always-empty problem list agrees with
it by construction). `test_the_no_allowlist_scan_fires_on_a_planted_allowlist` is what caught it,
failing exactly as expected:

    >       assert any("ALLOWED_GIT_VERBS" in problem for problem in problems), problems
    E       AssertionError: []

**Round 2: `SANCTIONED_SUBPROCESS_READERS` neutralised to also carry the unsanctioned reader.**

Command:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_allowlist_pins.py -k sanctioned_reader_check_fires

The runner's own summary line:

    1 failed, 7 deselected in 0.30s

The failing assertion, verbatim:

    >       with pytest.raises(AssertionError, match=re.escape(unsanctioned_reader)):
    E       Failed: DID NOT RAISE <class 'AssertionError'>

Both neutralisations were reverted (each confirmed against the diff of this task's own commit,
since neither touches any pinned or byte-checked path). The full file then read:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_target_allowlist_pins.py tests/test_demo1a_target_resolution.py

    29 passed in 27.66s

`src/hayes_verify/demo1a_target_resolution.py` stayed byte-unchanged throughout
(`git diff --quiet HEAD -- src/hayes_verify/demo1a_target_resolution.py` exit `0`), and
`tests/test_demo1a_phase24_governance.py` (the phase's own document sweep, which this plan's
SUMMARY must also pass) read `8 passed` both before and after this task.


## 24-06 Task 1 -- the repository evidence provider and its commit-bound read path

Date: 2026-09-20. Executor: the second gsd-executor dispatched for plan 24-06, HEAD `951b5fe028`
before the task.

**Provenance first, because this plan was restarted.** A previous executor of this plan was
stopped part-way through and left two untracked, uncommitted files on disk plus an append to this
ledger. That append described RED evidence this executor did not observe, so it was removed by
hand before any work began -- 5761 bytes, 106 lines, removed by truncating the working copy back
to its HEAD bytes after confirming the working copy was exactly the HEAD bytes plus that suffix
(CR count 0 before and after; the retained text is byte-identical to the HEAD blob). Removing a
line this executor did not write is the one exception to this ledger's append-only rule, and it is
recorded here rather than left silent. Every figure below was measured in this run.

The two draft source files were read in full and kept only where this executor agrees with them
against `24-06-PLAN.md`; the deviations are recorded in `24-06-SUMMARY.md`.

**RED.** `tests/test_demo1a_repository_evidence_provider.py` was run against a tree with no
`src/hayes_verify/demo1a_repository_evidence_provider.py` -- the module was moved out of the
repository to a scratch path outside it, the run made, and the module moved back.

Command:

    ./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock \
        tests/test_demo1a_repository_evidence_provider.py

The runner's own summary line:

    1 error in 0.32s

The failing import, verbatim (a collection error, not a test failure -- the module did not exist):

    tests\test_demo1a_repository_evidence_provider.py:27: in <module>
        from hayes_verify import demo1a_repository_evidence_provider as provider
    E   ImportError: cannot import name 'demo1a_repository_evidence_provider' from 'hayes_verify'

**GREEN.** With the module restored, the same command read:

    2 passed in 1.78s

**Task 1's other acceptance checks, each run in this session.** The network/process import grep,
the D24-02 grep and the five-token banned-discovery grep each printed nothing;
`grep -c "ALLOWED_GIT_VERBS *:"` printed `0`;
`test_demo1a_profile_boundaries._assigns_an_outcome` and `_consumes_a_profile` over the new
module's source printed `False False`;
`git diff --quiet b2abf6084aed39d72a2242fc6c3b806681e5daf5 -- src/hayes_verify/demo1a_git_reader.py
schemas/demo1a_assessment_package.schema.json` exited `0`; and `ruff check` over the two new files
reported `All checks passed!`.

`tests/test_demo1a_profile_boundaries.py` and `tests/test_demo1a_phase_governance.py` together read
`31 passed in 3.01s` -- the second of those including the shipped-module count pin, widened from 13
to 14 in this same commit because the new module makes it 14 (the same in-place fix plans 24-03 and
24-04 each made for their own module).

## 24-06 Task 2 -- the contracted-SHA proof, the digest recomputation proof, and the seam controls

Date: 2026-09-20. Executor: the second gsd-executor dispatched for plan 24-06, HEAD `c4d50952ef`
(Task 1's own commit) before the task.

**Why this task's RED is stated as mutation evidence, and not as "written before the code".** Only
one piece of production code in this task is genuinely new -- `CAPABILITY_CONTROL_GATES`. The other
five controls assert properties of the read path Task 1 already committed, so a test written first
would have gone green on arrival and the RED would have been theatre. Each control was therefore
proved load-bearing by mutating the committed implementation, one mutation at a time, running the
plan's own single-file command, and restoring the module byte-identically before the next round
(the harness asserts the restore, and asserted it for all six rounds). No two runner processes
existed at any point.

Command, identical in every round:

    ./.venv/Scripts/python.exe -m pytest -q --tb=long -p tests.aa4_suite_netblock \
        tests/test_demo1a_repository_evidence_provider.py

**Round 1 -- `CAPABILITY_CONTROL_GATES` removed.** Summary line `1 failed, 11 passed in 9.92s`;
`test_every_declared_capability_control_names_a_gate_that_exists` failed:

    E       AttributeError: module 'hayes_verify.demo1a_repository_evidence_provider' has no
    attribute 'CAPABILITY_CONTROL_GATES'

**Round 2 -- the read switched to the working tree when a file is present there** (the exact
ACQUIRE-01 defect this plan exists to forbid, written as the plausible version of it: prefer the
working-tree bytes, fall back to the blob). Summary line `1 failed, 11 passed in 10.84s`;
`test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` failed on the digest:

    E       AssertionError: assert 'a4c2d81f663d...bb79cae81f936' == '8b39e6ff908d...57c64188ddd51'

That is the whole claim of this task, killed by exactly the test that names it: with the committed
read path the two acquisitions agree, and with a working-tree read they do not.

**Round 3 -- the record-id start bound at construction time** instead of resolved from the module
global at call time (the W2 defect shape). Summary line `1 failed, 11 passed in 10.06s`;
`test_the_record_id_start_is_resolved_from_the_module_global_at_call_time` failed:

    E       AssertionError: assert 'EV-0001' == 'EV-0500'

**Round 4 -- the `acquisition_paths` precondition removed and the reader-failure classification
narrowed** to an exception class the reader never raises. Summary line
`2 failed, 10 passed in 10.40s`; both intended tests failed and no others:

    E           hayes_verify.demo1a_git_reader.MalformedObjectNameError: object name 'ebb6b4e'
    does not match '^[0-9a-f]{40}$'
    E           Failed: DID NOT RAISE <class
    'hayes_verify.demo1a_repository_evidence_provider.RepositoryEvidencePreconditionError'>

**Round 5 -- the digest replaced by a constant** of the right shape (sixty-four zeros, which the
frozen `$defs/evidence_record` still accepts, so schema validity alone would not have caught it).
Summary line `2 failed, 10 passed in 11.41s`;
`test_the_record_digest_is_recomputed_from_the_blob_bytes` and the contracted-SHA test both failed:

    E       AssertionError: assert '000000000000...0000000000000' == '8b39e6ff908d...57c64188ddd51'

**Round 6 -- `__call__` given a second, defaulted parameter** (the "probe R1" seam shape). Summary
line `1 failed, 11 passed in 9.35s`;
`test_every_repository_seam_call_signature_is_zero_argument` failed:

    E       AssertionError: assert ['RepositoryEvidenceSource'] == []

**One control in this task has no mutation round, and is named here rather than left implied.**
`test_the_acquisition_writes_nothing_to_the_fixture_repository` asserts a property of the reader's
own call pattern, which no mutation of this module can falsify without also failing several other
tests; it carries two in-test vacuity guards instead (the digest map is asserted non-empty, and
asserted to include a `.git` entry), so it cannot pass by digesting nothing.

**GREEN.** With the module pristine, the full file read:

    12 passed in 10.70s

`./.venv/Scripts/python.exe -c "import inspect; from hayes_verify import
demo1a_repository_evidence_provider as p; print(list(inspect.signature(
p.RepositoryEvidenceSource.__call__).parameters), len(p.CAPABILITY_CONTROL_GATES))"` printed
`['self'] 4`. The single verb check, selected alone, read `1 passed, 11 deselected in 2.34s`.
`ruff check` over both files reported `All checks passed!`.
`tests/test_lint_line_length_regression.py` read `1 failed, 7 passed in 6.86s` -- exactly this
plan's stated baseline, the one failure being the pre-existing carve-out drift in
`src/hayes_verify/demo1a_reconciliation.py`, outside this plan's surface.

## 24-06 Task 3 -- the no-network controls, applied to this module's own closure

Date: 2026-09-20. Executor: the second gsd-executor dispatched for plan 24-06, HEAD `e6a2ee952c`
(Task 2's own commit) before the task.

Task 3 adds **no production code** -- it adds controls over the module Tasks 1 and 2 committed --
so its RED evidence is of two kinds: a run in which a control's precondition genuinely does not
hold, and a mutation that a control must catch.

**RED 1 -- the network block absent, which the plan asks be recorded so the block-dependent test
is not vacuous.** Run without the suite netblock plugin loaded:

    ./.venv/Scripts/python.exe -m pytest -q --tb=short \
        tests/test_demo1a_repository_evidence_provider.py -k network_block_is_installed

The runner's own summary line:

    1 failed, 18 deselected in 0.48s

The failing assertion, verbatim -- a failure, never a skip:

    tests\test_demo1a_repository_evidence_provider.py:599: in
    test_the_network_block_is_installed_in_this_run
        assert aa4_suite_netblock._is_installed() is True
    E   assert False is True

**RED 2 -- a network-capable import planted in the provider module**, assembled from fragments so
no file in the tree carries the literal import line outside the mutated window. This round exists
because this module's import-closure control withholds `subprocess` from the intersection it
asserts (see below), and a withheld member is exactly the kind of carve-out that can quietly blind
a control. It does not:

    ./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock \
        tests/test_demo1a_repository_evidence_provider.py -k "import_closure or subprocess_only"

    2 failed, 1 passed, 16 deselected in 0.47s

    E   AssertionError: {'socket'}
    E     Extra items in the left set:
    E     'socket'

    E   AssertionError: hayes_verify.demo1a_repository_evidence_provider: network imports present:
    ['socket']

The module was restored byte-identically afterwards, asserted by the harness.

**The carve-out, measured rather than assumed, and the reason this plan's test differs from the
platform seam's.** The declared network-capable set is imported from
`tests/test_demo1a_platform_evidence_provider.py` (one such list in this phase, not two), and that
set includes `subprocess` -- correctly, because the platform seam reaches no subprocess at all.
This module does reach it, through `hayes_verify.demo1a_git_reader` alone. Measured in this run:

    tops: ['__future__', 'dataclasses', 'hashlib', 'hayes_verify', 'os', 'pathlib', 're',
           'subprocess', 'typing']
    intersection with the platform seam's set as declared: ['subprocess']
    intersection with that set minus subprocess: []

So an unmodified copy of the platform seam's assertion would have failed against this module. The
control here therefore (1) asserts the closure is a subset of this module's own declared allowlist,
which is the measured set above -- making that constant load-bearing rather than decorative; (2)
asserts an empty intersection with the network-capable set **less `subprocess`**; and (3) asserts
`subprocess` really is in the closure, so the carve-out cannot outlive the reason for it. The
withheld channel is bounded separately, and more strongly, by
`test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader`, whose own leg
`test_the_sanctioned_reader_proof_fires_when_the_reader_is_not_sanctioned` runs the identical call
with an empty sanctioned set and requires it to raise naming the reader.

**GREEN.** The full file, with the plugin loaded:

    ./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock \
        tests/test_demo1a_repository_evidence_provider.py

    19 passed in 10.93s

Together with the platform seam's own file, `32 passed in 11.90s`. The analyser-identity check
printed `True`; `grep -c "from test_demo1a_platform_evidence_provider import"` printed `1`;
`grep -c "assert_reach_only_sanctioned_subprocess_readers"` printed `3`; `ruff check` over both of
this plan's files reported `All checks passed!`.

## 24-07 Task 1 -- the pure orchestrator, its four seams, and the seven-code chain

Date: 2026-09-20. Executor: the gsd-executor dispatched for plan 24-07, HEAD `58ecf44989`
(plan 24-06's own SUMMARY commit) before the task.

**RED.** `tests/test_demo1a_evidence_acquisition.py` was written first, carrying only
`test_the_declared_acquisition_codes_are_derived_from_the_enforced_chain`, before
`src/hayes_verify/demo1a_evidence_acquisition.py` existed. The run:

    ./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock \
        tests/test_demo1a_evidence_acquisition.py

    ERROR collecting tests/test_demo1a_evidence_acquisition.py
    E   ImportError: cannot import name 'demo1a_evidence_acquisition' from 'hayes_verify'
    1 error in 0.23s

That is a genuine collection-time RED against an absent module, not a synthesized one.

**GREEN.** With the module written, the same command read `1 passed`, and with
`tests/test_demo1a_profile_boundaries.py` alongside it, `24 passed in 3.57s`.

**The acceptance criteria, each measured in this run rather than assumed.**

- The declared codes and the acquired classes, printed from the module:

      ('EVIDENCE_TARGET_NOT_RESOLVED', 'EVIDENCE_PROFILE_UNUSABLE',
       'EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE', 'EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE',
       'EVIDENCE_RECORD_NOT_FIXTURE_MARKED', 'EVIDENCE_RECORD_MALFORMED',
       'EVIDENCE_RECORD_ID_NOT_UNIQUE')
      ('EMS_REPOSITORY_EVIDENCE', 'EMS_PLATFORM_EVIDENCE')

- The module's whole import set, taken from its own AST: `['__future__', 'typing']`. Nothing
  else -- no `json`, no `hashlib`, no `pathlib`, no `re`, and no first-party import of any kind.
- `test_demo1a_profile_boundaries._assigns_an_outcome` and `._consumes_a_profile` over this
  module's source both printed `False`.
- `grep -c "acquire_repository_evidence"` over the module printed `2`; the five-token banned
  discovery grep (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, the gathering-verb
  token D24-01 rules out, `live_evaluat`) matched nothing, exit status `1`.
- `ast.Assert` count in the module: `0` (IN-06).
- The four seam signatures, from `inspect.signature`:
  `[['self'], ['self'], ['self'], ['self']]`.
- `tests/test_demo0_component_discovery.py`, the file that classifies on the banned tokens, read
  `13 passed in 1.67s` with the new module present. The full DEMO-0 set is run once, backgrounded
  and alone, at this plan's overall verification step.
- `ruff check` over this plan's two files: `All checks passed!` (one E501 was found and fixed
  before this line was written -- `_control_partition`'s signature at 101 characters, wrapped).

**The shipped-module count pin, fixed in place rather than deferred.**
`tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`
pins the count of `src/hayes_verify/demo1a_*.py` modules at equality; this module makes it the
fifteenth. Count widened 14 to 15, `demo1a_evidence_acquisition.py` added to `expected_modules`,
the docstring's provenance note extended -- the same in-place fix plans 24-03, 24-04 and 24-06 each
made for their own module. That file plus `tests/test_demo1a_phase24_governance.py` read
`16 passed in 0.75s`.

**One departure from the plan's spelling, recorded here rather than left to a reader to notice.**
The plan spells the exception-containing wrapper `_call_seam(seam) -> tuple[object, str | None]`,
one argument, while also requiring it to return "the relevant unavailable code" -- and four seams
share it, each with its own code. A one-argument wrapper cannot know which. It is implemented as
`_call_seam(seam, unavailable_code)`, with the reason stated in its own docstring; the caller names
the code, and every code it names is a member of `ACQUISITION_REFUSAL_CODES`.

## 24-07 Task 2 -- the composed happy path, and D24-06's acquisition-scope test

Date: 2026-09-20. Executor: the gsd-executor dispatched for plan 24-07, HEAD `b0e80e6488`
(Task 1's own commit) before the task.

Task 2 adds **no production code**: it adds five tests over the orchestrator Task 1 committed. Its
RED evidence is therefore mutation rounds, in the shape plan 24-06 established for the same
situation -- one mutation at a time, the module restored byte-identically afterwards and the
restore asserted, never two mutations live at once. The harness printed `pristine bytes: 25486`
before the first round and `final restore byte-identical: True` after the last.

**Round 1 -- acquisition widened to a third evidence class, past D24-06.**
`"EMS_SERVICE_EVIDENCE"` appended to `ACQUIRED_EVIDENCE_SOURCE_CLASSES`. Summary line
`3 failed, 3 passed in 10.28s`, and D24-06's own test among them:

    AssertionError: assert {'EMS-CTRL-05...EMS-CTRL-075'} == frozenset({'E...MS-CTRL-075'})

**Round 2 -- an out-of-scope control recorded as acquisition-attempted.**
`"acquisition_attempted": False` flipped to `True` in `_control_partition`'s unacquired branch.
Summary line `1 failed, 5 passed in 11.46s`;
`test_the_four_other_class_controls_have_no_acquisition_attempted` failed, alone, on `assert False`.

**Round 3 -- the seam wrapper stops containing a provider exception.** The `try`/`except Exception`
removed from `_call_seam`. Summary line `1 failed, 5 passed in 8.18s`;
`test_the_acquisition_never_raises_when_a_seam_raises` failed with the provider's own exception
propagating out of the pure module:

    RuntimeError: the seam could not answer

**Round 4 -- the repository seam called a second time.** Summary line
`2 failed, 4 passed in 13.59s`. `test_the_seams_are_each_called_exactly_once` failed on the count
map, and -- recorded because it was not predicted -- so did the never-raises test: the second call
is made unconditionally, so when the repository seam is the raiser its exception escapes outside
the wrapper. A seam called twice is not merely non-deterministic; it reintroduces the very
propagation Round 3 removes.

**Round 5 -- a refused acquisition still hands its records downstream.**
`returned_records = () if refused else merged_records` replaced by the unconditional merge. Summary
line `1 failed, 5 passed in 11.14s`:

    AssertionError: assert ({'acquisitio...IDENCE', ...}) == ()

**Round 6 -- the repository seam's records silently dropped from the merge.** Summary line
`1 failed, 5 passed in 10.47s`;
`test_the_composed_acquisition_returns_every_fixture_marked_record` failed on the count it derives
from the two seams themselves rather than from a literal:

    AssertionError: assert 2 == 6

**GREEN.** With the module pristine, the harness's own closing run read `6 passed in 10.96s`, and
the file run directly under the netblock plugin read the same. D24-06's two tests selected alone
read `2 passed, 4 deselected in 3.69s`.

**The acceptance criteria, measured in this run.**

- The D24-06 scope test derives the out-of-scope set from the approved profile -- every control
  whose single `evidence_source_classes` member falls outside `ACQUIRED_EVIDENCE_SOURCE_CLASSES` --
  and then asserts that derived set equals the four literal ids, rather than asserting the literals
  alone. Round 1 is the proof the derivation is load-bearing: widening the constant moves the
  derived set and the test goes red.
- `grep -c` over the test file printed `1` for each of `EMS-CTRL-030`, `EMS-CTRL-052`,
  `EMS-CTRL-062` and `EMS-CTRL-075`.
- `ruff check` over the test file: `All checks passed!`.
- `tests/test_lint_line_length_regression.py` read `1 failed, 7 passed in 2.14s` -- exactly this
  plan's stated baseline. The failure was read in full, not taken on trust: the single-token
  carve-out identity set reports `arrived: [('src/hayes_verify/demo1a_reconciliation.py', ...)]`,
  the pre-existing carve-out drift outside this plan's surface. No file this plan touches appears.
- `git status --porcelain` piped to a line count read `265` after the commit.

**What the happy-path test does not claim.** It asserts `acquired_classes` equals
`ACQUIRED_EVIDENCE_SOURCE_CLASSES` -- and that field is derived by the module from the classes
actually present among the returned records, so the assertion is a measurement rather than a
restatement of the declaration. It makes no per-control association claim; Phase 24 acquires per
evidence-source class, which is the module docstring's own stated limit.

## 24-07 Task 3 -- the purity proof and the non-import proof

Date: 2026-09-20. Executor: the gsd-executor dispatched for plan 24-07, HEAD `f262598a6c`
(Task 2's own commit) before the task.

Task 3 adds **no production code** either: it adds six controls over the module and the prose Tasks
1 and 2 committed. Its RED evidence is therefore one mutation per control, in the same shape as
Task 2's -- one at a time, the mutated file restored byte-identically and the restore asserted.
Two rounds mutate the orchestrator's own bytes; one mutates this plan's test file, because the
narrow-claim docstring one gate checks lives there rather than in the module.

**Round 1 -- a capability-bearing import planted in the pure module.** `import json` added.
Summary line `1 failed, 13 passed in 12.46s`;
`test_evidence_acquisition_import_closure_is_allowlisted` failed, inside the launcher gate's own
analyser rather than a local copy:

    tests/test_aa4_launcher_purity.py:151: AssertionError:
    hayes_verify.demo1a_evidence_acquisition: disallowed imports: ['json']

**Round 2 -- the orchestrator importing one of its own providers.**
`from hayes_verify.demo1a_platform_evidence_provider import PlatformEvidenceSource` added. Summary
line `2 failed, 12 passed in 12.27s`; both the closure gate and the non-import gate fired, and the
closure gate's message shows the transitive reach the provider drags in:

    disallowed imports: ['hashlib', 'hayes_verify', 'json', 'pathlib']
    AssertionError: assert {'hayes_verif...nce_provider'} == set()

**Round 3 -- a seam retyped to accept a path, the probe-R1 shape.** Recorded in two parts, because
the first attempt was wrong and an all-green result from a mutation that did not mutate is evidence
about the harness, not about the control.

  - *First attempt, and why its green result proves nothing.* A second
    `def __call__(self, repository_root)` was inserted ahead of `RepositoryEvidenceProvider`'s
    class docstring. The original definition further down still won in the class `__dict__`, so the
    signature never changed. Summary line `14 passed in 11.88s` -- an unmutated module passing, not
    a control failing to fire.
  - *Corrected.* The seam's real `__call__` signature was widened in place. Summary line
    `1 failed, 13 passed in 13.30s`:

        AssertionError: ('RepositoryEvidenceProvider', ('self', 'repository_root'))

**Round 4 -- the module docstring's stated per-class limit deleted**, replaced by a sentence
claiming acquisition for every profiled control. Summary line `1 failed, 13 passed in 11.37s`;
`test_the_module_docstring_names_both_enforcing_checks` failed with its own message:

    the module docstring no longer carries its stated per-class limit; Phase 24 acquires per
    evidence-source class and nothing here may claim per-control coverage

**Round 5 -- the module docstring naming a gate that does not exist.** Also recorded in two parts:
the first attempt's needle occurred zero times and was skipped rather than silently counted as
evidence. Corrected by renaming the second named check inside the docstring to a name this file
does not define. Summary line `1 failed, 13 passed in 13.09s`:

    the module docstring no longer names
    test_evidence_acquisition_does_not_import_its_providers

That is the Phase 1 failure class CLAUDE.md's threat-model section records -- a docstring asserting
a gate nobody wrote -- turned red here.

**Round 6 -- the import-closure gate's narrower true claim removed from its own docstring**, in
this plan's test file. Summary line `1 failed, 13 passed in 12.55s`:

    assert 'never its capability in general' in "T-24-89. `assert_pure` is the launcher gate's
    own analyser, ..."

**GREEN.** With every file pristine, the harness's closing run read `14 passed in 12.65s` and the
corrected harness's read `14 passed in 14.03s`; both reported every file restored byte-identically,
and `git diff --quiet` over the orchestrator exited `0` afterwards.

**The acceptance criteria, measured in this run.**

- The analyser-identity probe printed `True`: `assert_pure` imported into this test module is the
  same object as `test_aa4_launcher_purity.assert_pure`. `import_closure` is asserted the same way
  inside the test.
- The four seam signatures printed `[['self'], ['self'], ['self'], ['self']]`.
- The measured closure is exactly `{'__future__', 'typing'}` and the dynamic-call-site list is
  empty -- asserted in the gate itself, not only through `assert_pure`'s subset check.
- `grep -c "_fires_on_a_planted"` over the test file printed `2`.
- `ruff check` over the test file: `All checks passed!`.
- `tests/test_aa4_real_evidence_purity.py`, the precedent file this task follows: `12 passed`.
- `tests/test_demo1a_evidence_acquisition.py` alone: `14 passed in 13.08s`, no failure and no skip.

**One control the plan did not name, added rather than left implied.** The plan requires the
import-closure gate's docstring to state the narrower true claim and name the other half, but names
no check over that requirement -- which is precisely the shape CLAUDE.md forbids. Following the
precedent the plan itself cites,
`tests/test_aa4_real_evidence_purity.py::test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`,
this task adds `test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half`
with the same three arms: the claim is stated, the other half is named and resolvable to a real
top-level `def`, and the claim is still factually true (`read_text` absent from `FORBIDDEN_CALLS`,
which still has nine members). Round 6 is its firing leg.

## 24-08 Task 1 -- the seven acquisition-code drivers and the reachability sweep

Date: 2026-09-21. Executor: gsd-executor for plan 24-08, HEAD `6fcee920e1` before the task.

Eight tests were added to `tests/test_demo1a_evidence_acquisition.py` -- one driver per declared
acquisition refusal code, plus
`test_each_declared_acquisition_code_is_individually_reachable` -- and the file was run before
anything was fixed:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_evidence_acquisition.py --tb=short

**Observed RED, the runner's own summary line: `7 failed, 15 passed in 27.06s`.**

The seven failures were every new test that composes more than one acquisition. One failing
assertion verbatim, from
`test_each_declared_acquisition_code_is_individually_reachable`:

    E   FileExistsError: [WinError 183] Cannot create a file when that file already exists:
    'C:\temp\standars\hayes-verify\.pytest-temp\test_each_declared_acquisition0\demo1a-fixture-repository'

**The cause, read from source rather than inferred.** `_real_seams` (plan 24-07) calls
`_registration_for` -> `_build_fixture_repository` -> `_init_throwaway`
(`tests/test_demo1a_profile_consumption_gate.py:87`), which does a bare `repo.mkdir()` with no
`exist_ok`. A second `_real_seams` call against the same `tmp_path` therefore raises. Every plan
24-07 test called it exactly once; every driver here composes at least one acquisition and the
reachability sweep composes seven.

**Fixed in the tests, never in the module.** `_seams_with` now builds under its own numbered child
directory of `tmp_path` (`seam-build-N`, from a per-process `itertools.count`) and calls
`_real_seams` there. `_real_seams` itself is untouched: relaxing it to `exist_ok=True` would let
two compositions silently share one throwaway repository, which is a worse defect than the one it
would hide. `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` exits `0`.

**GREEN after the fix:** `22 passed in 64.03s (0:01:04)`, no failure and no skip. The reachability
sweep selected alone: `1 passed, 21 deselected in 13.60s`.

**What this RED does and does not establish, stated honestly.** The failure above is a harness
failure, not a refusal-chain failure: the chain these eight tests drive already shipped in plan
24-07, so writing a driving test for an existing control cannot produce a RED that shows the
control is load-bearing. The genuine per-code RED evidence for these seven codes is Task 2's seven
legs, each of which neutralises one predicate and observes the refusal disappear. That is recorded
in Task 2's own section below, and no claim is made here that it was observed in this one.

Other figures measured for this task:

- `grep -cE "def test_(an_unresolved_target|an_unusable_profile|...)"` over the test file: `7`.
- `ruff check` over the test file: `All checks passed!`.
- `git status --porcelain` piped to a line count: `266` before the commit (the one modified test
  file above the phase baseline of `265`), `265` after it.

## 24-08 Task 2 -- a load-bearing leg for every acquisition code, and for the chain

Date: 2026-09-21. Executor: gsd-executor for plan 24-08, HEAD `9b4fa7a350` before the task.

Ten tests were added: seven `test_the_<code>_check_is_load_bearing` legs, the chain leg, the
reason-list agreement test and the check-entry test.

**The RED these legs record is not a red test run, and saying otherwise would be false.** The
chain they neutralise shipped in plan 24-07, so a leg written against it passes on its first run;
the file read `32 passed in 97.18s (0:01:37)` immediately, no failure and no skip. What each leg
*observes* is the RED: the refusal present against the shipped chain, and gone once that one
predicate is rebound to a neutral form through the module's globals. That observation was measured
independently of the test runner, by a scratchpad script driving the test module's own drivers and
the same `_neutralised` predicate, so the table below is evidence a reader can reproduce rather
than a restatement of a green test run.

Measured, one line per declared code -- `before` is the shipped chain, `after` is the same driver
with that one predicate neutralised, `records after` is how many evidence records the acquisition
then handed downstream:

    EVIDENCE_TARGET_NOT_RESOLVED             | _target_resolved               | before REFUSED/EVIDENCE_TARGET_NOT_RESOLVED             | after ACQUIRED/None | records after 6
    EVIDENCE_PROFILE_UNUSABLE                | _profile_usable                | before REFUSED/EVIDENCE_PROFILE_UNUSABLE                | after ACQUIRED/None | records after 6
    EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE | _repository_provider_answered  | before REFUSED/EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE | after ACQUIRED/None | records after 2
    EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE   | _platform_provider_answered    | before REFUSED/EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE   | after ACQUIRED/None | records after 4
    EVIDENCE_RECORD_NOT_FIXTURE_MARKED       | _every_record_is_fixture_marked| before REFUSED/EVIDENCE_RECORD_NOT_FIXTURE_MARKED       | after ACQUIRED/None | records after 5
    EVIDENCE_RECORD_MALFORMED                | _every_record_is_well_formed   | before REFUSED/EVIDENCE_RECORD_MALFORMED                | after ACQUIRED/None | records after 5
    EVIDENCE_RECORD_ID_NOT_UNIQUE            | _every_record_id_is_unique     | before REFUSED/EVIDENCE_RECORD_ID_NOT_UNIQUE            | after ACQUIRED/None | records after 6
    rows measured: 7

Every one of the seven is therefore load-bearing: removing it changes a governed refusal into a
completed acquisition. Two rows carry their own consequence in the last column and are worth
naming. With `_every_record_is_fixture_marked` neutralised the acquisition hands **five** records
downstream, one of which carries `source` of `live:platform/response` -- the record that could
later be read as a live observation, which CLAUDE.md Scope authorises in no phase of this
milestone. With `_repository_provider_answered` neutralised the acquisition succeeds while
returning only **two** records instead of six: a seam that never answered becomes a silently
smaller acquisition rather than a refusal.

The script restored each predicate in a `finally` and asserted the restore by object identity
after every row; `git diff --quiet HEAD -- src/hayes_verify/demo1a_evidence_acquisition.py` exits
`0` afterwards. The script itself lives in the session scratchpad and is not committed.

Other figures measured for this task:

- `grep -c "_is_load_bearing"` over the test file: `16` (the plan's floor is 8).
- `ruff check` over the test file: `All checks passed!`.
- `tests/test_lint_line_length_regression.py`: `1 failed, 7 passed in 2.11s` -- the phase's stated
  carried-debt baseline, unchanged in count. See the note recorded as deferred item 5: the
  failure's *arrived* list holds three entries, two of them lines 405 and 418 of the 24-07
  committed blob of this same test file, not lines this plan wrote. Measured both ways: the
  over-length line set in the committed blob and in the working copy is the same two lines.
- `git status --porcelain` piped to a line count: `265` after the commit.

## 24-08 Task 3 -- ACQUIRE-04's named coverage tests and their legs

Date: 2026-09-21. Executor: gsd-executor for plan 24-08, HEAD `399ee30697` before the task.

Five tests were added to `tests/test_demo1a_phase24_governance.py`. The file then read
`13 passed in 1.16s`, no failure and no skip.

**Two of the plan's own stated facts about this tree are false, and were measured to be false
before either was written into a test.** This is the RED this task genuinely produced: the leg the
plan specifies, written literally, fails against the repository it is about.

1. The plan's acceptance criterion reads "`git check-ignore -q generated` exits `0`". Measured:

        git check-ignore -q generated              -> exit 1
        git check-ignore -q --no-index generated   -> exit 0

   `check-ignore` consults the index unless told not to, and reports a **tracked** path as not
   ignored. `generated/` holds 26 tracked files, so the default invocation answers a different
   question from the one the leg is asking. The leg asks about the ignore *rules*, because those
   are what `git ls-files --others --exclude-standard` applies to an untracked fixture, so the
   helper passes `--no-index` and its docstring records this measurement.

   The other two criteria in the same line hold as written:
   `git check-ignore -q tests/fixtures/demo1a/platform` and
   `git check-ignore -q tests/fixtures/demo1a/target_repositories` each exit `1`.

2. The plan's action text requires asserting "no member of `_scanned_surface()` begins
   `generated/` or `evidence/`". Measured, through the sweep's own imported functions:

        surface size 1926
        under ignored prefixes 26
        of those tracked 26
        of those untracked-only 0

   Every one of the 26 is a tracked file. Ignoring a directory does not remove already-committed
   content from a surface whose first half is `git ls-files`. The assertion as specified would
   have gone red on its first run; it is replaced by the statement that is true and is the one the
   claim actually needs -- every scanned entry under an ignored prefix is there by virtue of being
   tracked, and the untracked half returns nothing under either prefix.

**Two planted legs, both fired.** A non-credential file written under `tmp_path` -- inside
`pyproject.toml`'s fixed, `.gitignore:9`-excluded `.pytest-temp` basetemp, inside this repository
-- is reported ignored and is absent from `_scanned_surface()` on the same run that finds all
three declared fixture files present. A synthetic token, joined from fragments at call time and
written under `tmp_path`, is reported by `_is_offender`; a bare prefix with no payload is not.

Other figures measured for this task:

- The helper-identity probe (`_is_offender`, `_scanned_surface`): `True True`.
- `grep -c "from test_aa4_suite_credential_sweep import"`: `1`.
- `tests/test_aa4_suite_credential_sweep.py` alone: `29 passed in 1.21s` -- the repository-wide
  sweep is green with this phase's fixtures and both this plan's edited files in its surface.
- `tests/test_aa4_suite_offline.py` beside it: the pair read `57 passed in 46.88s`. Run because
  this task adds `import subprocess` to a test file; measured, no `demo1a` path is on that sweep's
  derived surface, so no sanctioned-import entry needed widening and none was.
- `tests/test_demo1a_phase_governance.py` with this file: `21 passed`.
- `tests/test_demo1a_profile_boundaries.py`: `23 passed`.
- `ruff check` over the edited file: `All checks passed!`.

## 24-08 Task 3 addendum -- T-24-113's missing enforcing check

Date: 2026-09-21. Executor: gsd-executor for plan 24-08, HEAD `52b0b872b5` before the addendum.

**Found by auditing every `mitigate` row of this plan's register against the tree, not by sampling
it.** Row T-24-113 (argument injection or ambient-environment redirection through this plan's own
`git check-ignore` invocations) is dispositioned `mitigate` and its Mitigation Plan cell describes
a *shape* -- "a fixed verb literal with an allowlist-rebuilt environment" -- while naming no test,
no schema constraint and no runnable command. Under CLAUDE.md § Threat models that is a
description of an intention, and this plan is the one whose whole subject is that rule. Twelve of
the register's thirteen `mitigate` rows name a real check; this was the thirteenth.

`test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection` was added, with
one arm per mechanism the row names:

1. `_git_check_ignore` is driven with three flag-shaped paths and must raise `ValueError` from
   `_PROBE_PATH_RE` before any of them reaches argv.
2. `GIT_DIR` and `GIT_WORK_TREE` are planted in `os.environ` and restored in a `finally`; the
   helper's environment must carry neither, and nothing outside `ALLOWED_GIT_ENV_NAMES` plus the
   three names it forces itself. Planted rather than read from the ambient environment, which
   happens to carry neither and would make the arm vacuous.
3. The verb literal is read through `inspect.getsource(_git_check_ignore)`, never this file's whole
   text -- the assertion carries the literal itself, so a whole-file scan would let the arm satisfy
   itself. The helper's parameter list is asserted to be exactly `("path",)`, so a caller-supplied
   verb fails here.

Measured: `tests/test_demo1a_phase24_governance.py` with `tests/test_demo1a_phase_governance.py`
reads `22 passed in 12.08s`; the new test selected alone reads `1 passed, 13 deselected in 0.09s`.
`ruff check` over the edited file: `All checks passed!`.

**This test is not in the full-glob figure recorded above.** That run collected the tree as it
stood at `52b0b872b5` and reported `12 failed, 1100 passed, 151 errors in 1364.69s (0:22:44)` --
1077 from plan 24-07 plus this plan's first twenty-three tests. This is the twenty-fourth, and its
own runs are the two figures in the paragraph above.
