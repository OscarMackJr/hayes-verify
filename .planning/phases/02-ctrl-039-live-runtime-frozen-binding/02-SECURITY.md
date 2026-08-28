---
phase: 02-ctrl-039-live-runtime-frozen-binding
slug: ctrl-039-live-runtime-frozen-binding
status: verified
threats_total: 53
threats_closed: 53
threats_open: 0
asvs_level: 2
block_on: high
blocking_open_threats: 0
register_rows: 76
audited_head: 192ed779b4fb76518d3b595e76ed0b673ff993e2
previous_audited_head: 887f3688d09f3d2772bfc043bc9cdf6c0821015f
suite_observed: "312 passed, 0 failed, 0 skipped"
outstanding_findings: 9
unregistered_flags: 2
created: 2026-08-28
last_audited: 2026-08-28
---

# Phase 02 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Audit stance.** Every `mitigate` row was treated as OPEN until the named enforcing check was
located in the tree and observed to run. Where a row names a test, the test was located by exact
name and run. Where it names a command, the command was run at HEAD and its exit code observed.
Where it names an AST or structural property, that property was re-derived at HEAD with `ast`
rather than accepted from the plan's or the SUMMARY's record of it. Prose was not accepted as
evidence, including the implementation's own docstrings and the remediation commit's own message —
per `CLAUDE.md`, a docstring asserting a control is itself an auditable claim, and so is a commit
message asserting a fix.

**Second-audit stance (2026-08-28, HEAD `192ed779b4`).** The three threats this document left open
were addressed by a single commit. Nothing in that commit's message was accepted. Each new gate was
run, and each was then **deliberately neutralised in memory** — never by editing a file — to confirm
it fails when the defect it claims to catch is reintroduced. Both new gates fail correctly and name
the exact missing path. Restoration was verified in the same process.

**Interpreter binding (T-1-28).** Every command in both audits ran under
`./.venv/Scripts/python.exe`. Bare `python` was never invoked. Resolved origin re-confirmed at this
HEAD: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

**Protected worktree (T-1-11).** No `git clean`, `reset`, `stash`, `checkout --`, `ruff --fix`, or
repo-wide `ruff check src tests` was run. No implementation file was modified by either audit. The
only file created or modified is this one. Baseline re-measured at this HEAD: `git diff --numstat`
byte-identical to the seven-row baseline, 7 modified tracked paths, 251 untracked.

---

## Register Integrity

The six plans carry **76 STRIDE rows over 53 distinct threat IDs** — 70 `mitigate` rows, 6 `accept`
rows. Extracted programmatically from the `<threat_model>` block of each `02-0N-PLAN.md`, re-run at
HEAD `192ed779b4`: **unchanged**, because commit `192ed779b4` touched no plan file. That fact is
itself a finding — see SEC-12.

| Measure | Value |
|---|---|
| Rows across all six registers | 76 |
| Distinct threat IDs | 53 (T-2-01 … T-2-44, T-2-SC, and eight carried Phase 1 IDs) |
| `mitigate` rows / `accept` rows | 70 / 6 |
| IDs appearing in more than one plan | 11 |

Per-plan row counts: 02-01 → 9, 02-02 → 12, 02-03 → 15, 02-04 → 14, 02-05 → 13, 02-06 → 13.

### Reused IDs — divergence check

| ID | Plans | Dispositions | Finding |
|---|---|---|---|
| T-1-28 | 02-01…02-06 | all `mitigate` | Consistent. Same threat, same control. |
| T-1-11 | 02-01…02-06 | all `mitigate` | Consistent. |
| T-2-SC | 02-01…02-06 | all `mitigate` | Consistent. |
| T-2-09 | 02-03, 02-05 | both `mitigate` | Consistent; both name `test_runtime_import_closure_is_allowlisted`. |
| T-2-10 | 02-03, 02-04 | both `mitigate` | Component text differs ("source literal" vs "caller parameter"); 02-03's controls cover both routes. Benign. |
| T-2-11 | 02-03, 02-04 | both `mitigate` | Consistent. |
| T-2-13 | 02-03, 02-04 | both `mitigate` | Consistent. |
| T-2-29 | 02-03, 02-04 | both `mitigate` | Consistent. |
| T-2-30 | 02-03, 02-04 | both `mitigate` | Consistent wording; **both still assert a claim measured false** — the code was corrected, the rows were not. See SEC-12. |
| T-2-15 | 02-04, 02-05 | both `mitigate` | **Divergent.** 02-04 names a test that does not exist — see SEC-05. |
| T-2-21 | 02-01, 02-05 | `accept` / `mitigate` | **Disposition conflict** — see SEC-04. |

**Accepted-risk count correction.** Six rows carry `accept`, not five: T-2-21 (02-01), T-2-25
(02-02), T-2-33 (02-03), T-2-36 (02-04), T-2-39 (02-05), **T-1-09 (02-06)**. T-1-09 is easy to miss
because it is a carried Phase 1 ID in the last plan's register. All six are logged below.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| narrative `.planning/` markdown → committed repository data | The moment the AA4 target tuple crosses from prose into version-controlled, tamper-evident data. | Four repository-identity strings, one GitHub login. Public, non-secret. |
| working tree → git `HEAD` | Downstream reads go through `git cat-file blob HEAD:<path>`. `HEAD` is the source of record; the working tree is not. | Committed binding artifact bytes. |
| pure runtime module → `subprocess` capability | `aa4_git_object_provider.py` is the only Phase 2 module holding this capability. Everything on the other side of the injected seam is capability-free by construction. | Git verb strings, argv, child environment. |
| caller-supplied verb string → `subprocess.run` argv | The single point where a string could become an executed git subcommand. | Verb + args. |
| ambient process environment → child `git` | Added post-plan by CR-02/CR-03. `GIT_DIR`/`GIT_WORK_TREE` outrank `-C`; `GIT_CONFIG_*` injects `core.fsmonitor`, which makes a read-only verb a process launcher. | Environment variables, git config overrides. |
| process working directory → resolved `git` executable | `_run_git` passes no `cwd=` and invokes the bare name `"git"`; Windows `CreateProcess` searches the caller-controlled current directory before `PATH`. Registered by no row — SEC-07. | Which binary is executed. |
| `git` process → protected Wave 2D worktree | 7 modified tracked paths and 251 untracked paths of unrelated user work that a mutating verb would destroy irrecoverably. | Filesystem writes (denied). |
| injected seam → pure module | The only route by which external state reaches `aa4_live_runtime`. If the module could reach `subprocess`, `os`, or the filesystem directly, the seam would be decorative. | Provider snapshot dict, operator identity dict. |
| frozen binding → governed record | Values reconstructed from `HEAD` that the caller did not supply must not appear in the emitted record. Caller inputs echoed back do not cross this boundary. | Governed result envelope. |
| governance verdict → downstream consumers | A record that says `READY_STATIC` when a condition could not be verified is the failure mode the milestone exists to prevent. | Governed result envelope. |
| agent-authored text → a human ruling | The boundary Phase 1 crossed (T-1-07). An agent may recommend; it may not rule. | Checkpoint ruling text. |
| named mitigation → existing check | `CLAUDE.md`'s central rule. Phase 1 shipped three mitigations naming gates that did not exist. | Threat-model prose. |
| static-only scope → live AA4 capability | The boundary the entire milestone exists to hold. `AA4-BLUTO-ONE-RUN-002` expired unused. | None crossed. |

---

## Threat Register

Evidence column records what this audit **observed**, not what the plan, the SUMMARY, or the
remediation commit message asserted. `file:line` references are at audited HEAD `192ed779b4`.

### Plan 02-01 — committed binding artifact and shape-only schema

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-2-01 | Repudiation | committed artifact placement | mitigate | `git check-ignore -v` over both new paths re-run at HEAD → exit 1, no output. Neither path is gitignored, so `status --porcelain` is not unconditionally clean. | closed |
| T-2-04 | Repudiation | artifact on disk but absent from `HEAD` | mitigate | `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` → exit 0. `git status --porcelain -- <path>` → 0 lines. Both re-run at this HEAD; neither substitutes for the other. | closed |
| T-2-02 | Tampering | Phase 1 records invalidated by the enum widening | mitigate | `$defs/check/properties/check/enum` = the eight-element list, Phase 1's four first, four appended. `tests/test_aa4_governed_result_schema.py` collects and passes in the 312-test suite. | closed |
| T-2-03 | Tampering | schema `const`-pinning defeats round-trip testing | mitigate | `schemas/aa4_ctrl039_target_binding.schema.json` scanned at HEAD for all seven target/reviewer literals → zero matches; only `pattern` constraints present. `test_fixture_record_with_other_values_validates` exists at `tests/test_aa4_ctrl039_target_binding_schema.py:38` and passes. | closed |
| T-2-20 | Repudiation | transcription error in the target tuple | mitigate | `test_frozen_binding_matches_target_tuple` (`tests/test_aa4_live_runtime.py:234-255`) located, run individually at HEAD, passes; injects the real `GitObjectSnapshotProvider()` with no stub. Independently re-derived at HEAD: `reconstruct_frozen_target_binding(GitObjectSnapshotProvider())` → `codes == []` and `["REPO-001","OscarMackJr/bluto","7d3e12a2f7804041efd2840268f4d3d46f4266f9","CONTROLLED_NON_PRODUCTION","jo2082","schemas/aa4_ctrl039_target_binding.json","HEAD"]`. See SEC-06 on needle coverage. | closed |
| T-1-28 | Spoofing | interpreter / `sys.path` resolution | mitigate | `find_spec` origin re-run at HEAD → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, exit 0. | closed |
| T-1-11 | Tampering | protected Wave 2D worktree | mitigate | Re-measured at HEAD: `git diff --numstat` byte-identical to the seven-row baseline; 7 modified tracked paths outside `.planning/`; 251 untracked. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0 at HEAD. Byte-unchanged across the whole phase, including the remediation commit. | closed |
| T-2-21 | Information Disclosure | secret material in a new committed file | accept → superseded | See T-2-21 under 02-05 and SEC-04. Logged in Accepted Risks as superseded. | closed |

### Plan 02-02 — impure git object provider

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-2-05 | Tampering | mutating git verb reaching `subprocess.run` | mitigate | AST criterion re-derived at this HEAD: `_run_git` holds exactly 1 `Raise` (line 140) and exactly 1 `subprocess.run` (line 147), raise strictly lower. `test_verb_allowlist_refuses_mutating_verbs` (`tests/test_aa4_git_object_provider.py:58`) and `test_verb_allowlist_refuses_every_verb_not_on_the_list` (`:71`) both monkeypatch `subprocess.run` to a `pytest.fail` sentinel, so a refusal placed after the call would fail. Both pass. | closed |
| T-2-22 | Tampering | allowlist silently widened by a later edit | mitigate | `test_allowed_verbs_are_exactly_the_three_read_only_verbs` at `:81` asserts set equality with `frozenset({"cat-file","rev-parse","status"})`. Passes. | closed |
| T-2-23 | Tampering | a refuse-everything implementation passes refusal tests vacuously | mitigate | `test_allowlisted_verb_reaches_subprocess_with_expected_argv` at `:85` drives all three verbs and asserts exact argv, `capture_output is True`, `check is False`, `timeout ==` the module constant, and that every `-c` override precedes the verb. Positive-direction non-vacuity control confirmed present and passing. | closed |
| T-2-06 | Repudiation | `status --porcelain` false-negative read as "fine" | mitigate | Contract carries `committed_blob_present` and `worktree_matches_head` separately. `test_absent_path_is_reported_absent_not_clean` at `:168` asserts `present is False` while `matches_head is True` — the exact discriminating case. Passes. | closed |
| T-2-07 | Repudiation | memoized git result reports stale cleanliness | mitigate | AST re-derived: zero module-level `Dict`/`List`/`Set` assignments in the provider. `test_provider_never_memoizes_git_results` at `:148` counts `subprocess.run` invocations across two calls and requires the count to double. Passes. | closed |
| T-2-08 | Tampering | blob bytes mangled by text-mode decoding | mitigate | `_run_git` calls `subprocess.run` without `text=True` (`:147-155`); `stdout` stays `bytes`, decoded explicitly. `test_committed_blob_round_trips_from_head` at `:176` asserts `b"\r" not in blob_bytes`. Passes. | closed |
| T-2-24 | Elevation of Privilege | provider reaching another repository, or a remote | mitigate | **The named check alone is insufficient and was measured so (CR-02).** Actually enforced at HEAD by `_git_env()` rebuilding the child environment from `ALLOWED_GIT_ENV_NAMES` (`:70-135`) and by `repository_root_confirmed` (`:159-176`). All three proving gates re-run individually at this HEAD and passing, none skipped: `test_ambient_git_dir_cannot_redirect_the_binding` (`:281`), `test_injected_fsmonitor_config_cannot_execute_a_program` (`:321`), `test_confinement_failure_yields_a_governed_snapshot_never_a_binding` (`:353`). Register text stale — SEC-03. Executable-resolution residual — SEC-07. | closed |
| T-2-26 | Tampering | provider exception escaping into an ungoverned crash | mitigate | `test_unparsable_blob_is_reported_not_raised` at `:192`; conversion seam at `aa4_live_runtime.py:340-347`; `test_git_object_provider_exception_is_converted` at `tests/test_aa4_live_runtime.py:954`. All pass. Independently reproduced at HEAD: a provider raising `TypeError` yields `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE` with `provider_exception_type: TypeError` and no binding. | closed |
| T-1-28 | Spoofing | interpreter binding | mitigate | As above. | closed |
| T-1-11 | Tampering | protected worktree | mitigate | As above; re-measured at this HEAD. | closed |
| T-2-25 | Denial of Service | a `git` invocation hanging the suite | accept → superseded | Superseded by CR/WR-08: `GIT_SUBPROCESS_TIMEOUT_SECONDS = 30` exists (`:109`) and is passed to `subprocess.run` (`:154`). Confirmed by source read at this HEAD. Logged. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0. Module imports stdlib only. | closed |

### Plan 02-03 — pure runtime module

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-2-09 | Elevation of Privilege | runtime module acquiring a capability | mitigate | AST re-derived at this HEAD after the commit's docstring edit: exactly 2 import nodes, tops `{__future__, typing}`; `import_closure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")` returns `({'__future__','typing'}, [])`. `assert_pure.__module__ == "test_aa4_launcher_purity"` and `ALLOWED_IMPORTS == {'__future__','typing'}` re-derived directly. All named tests pass. | closed |
| T-2-27 | Elevation of Privilege | forbidden dynamic call reintroducing capability | mitigate | `FORBIDDEN_CALLS` re-read = 9 names. Intersection against every `ast.Call` name in `aa4_live_runtime.py` re-derived at this HEAD → empty. Same property enforced permanently by `assert_pure`. | closed |
| T-2-10 | Repudiation | tuple entering as a source literal | mitigate | `test_no_target_literal_in_runtime_module` (`purity:197`) scans raw source including comments and carries a synthetic uppercased-needle control. `test_build_function_signature_has_no_tuple_parameter` asserts the exact six keyword-only names. Both pass. | closed |
| T-2-11 | Repudiation | could-not-verify recorded as verified-and-failed or as a pass | mitigate | `PRIMARY_REASON_PRECEDENCE` places all ten could-not-verify codes ahead of all four verified-and-failed codes; `reasons` is built by iterating that tuple, so ordering is structural. `test_primary_reason_precedence_is_frozen`, `test_simultaneous_stops_resolve_by_precedence`, `test_absent_operator_identity_is_could_not_verify_not_a_pass` all pass. | closed |
| T-2-28 | Repudiation | a missing provider key read as a pass | mitigate | `committed_blob_present is not True` and `worktree_matches_head is not True` — identity tests, not truthiness, so an omitted key (`None`) fails closed. Exercised by `test_artifact_absent_from_head_blocks` and `test_artifact_drift_between_head_and_worktree_blocks`. Both pass. | closed |
| T-2-12 | Denial of Service | provider exception propagating out of a governance call | mitigate | Both seams use `try` / `except Exception as exc:  # noqa: BLE001` and convert to distinct codes. Four named conversion tests pass; the git-provider path independently reproduced at HEAD. | closed |
| T-2-13 | Elevation of Privilege | evidence request reaching a dispatcher | mitigate | Re-derived: `build_live_environment_source(lambda req: {})` yields zero callable fields and `dispatcher_supplied=True`. `test_dispatcher_is_never_invoked` injects a `pytest.fail` dispatcher across 6 methods **including the accepted `GET` path**. Passes. | closed |
| T-2-29 | Spoofing | binding and live source silently substituted | mitigate | Exact-type guards (`type(value) is ...`). `test_binding_and_live_source_are_not_interchangeable` asserts both refusal directions **and** both acceptance directions plus field disjointness. Two companion tests also pass. | closed |
| T-2-30 | Information Disclosure | governed record restating the frozen tuple or an identity | mitigate | **Was open at `887f3688d0`; now closed on the narrowed invariant.** `test_record_never_discloses_frozen_values_the_caller_did_not_supply` (`tests/test_aa4_live_runtime.py:872`) exists, was run individually at HEAD, and passes: with supplied ≠ frozen it asserts the frozen revision and the frozen reviewer are absent from `json.dumps(result)`, with a non-vacuity assertion that the caller's own supplied value **is** present, plus `state == BLOCKED` and the mismatch code. Independently re-measured: with all five frozen fields made distinctive and unsupplied, **none of the five** survives into the record. A live `READY_STATIC` record echoes exactly two caller inputs — `detail.revision_match.supplied_revision` and `detail.request_method.path` — plus the live `head_revision`; nothing frozen-only. Judgement on the narrowing and residuals: SEC-02, SEC-12, SEC-13. | closed |
| T-2-31 | Tampering | working-tree edit changing what the runtime reports | mitigate | Reconstruction reads only `committed_blob_parsed`, sourced from `git cat-file blob HEAD:<path>`; drift additionally reported as `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT`. Drift test and its paired scoping control both pass. | closed |
| T-1-28 | Spoofing | interpreter binding | mitigate | As above. | closed |
| T-1-11 | Tampering | protected worktree | mitigate | As above. | closed |
| T-2-32 | Repudiation | schema-invalid governed record | mitigate | `_build` calls `_validator().validate(result)` before returning; every behavioural test in the file obtains its record from `_build`, including the new T-2-30 gate. Confirmed by source read at this HEAD. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0. Import closure is exactly `{__future__, typing}`. | closed |
| T-2-33 | Information Disclosure | credential material handled by this module | accept | No credential channel exists: inputs are two provider dicts, a revision string, a method/path pair, a provenance dict. Verified by reading the six-parameter signature and the module's import closure. Logged. | closed |

### Plan 02-04 — behavioural fixture suite

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-2-14 | Repudiation | a vacuous governed-stop test | mitigate | `test_compliant_inputs_yield_ready_static` is the suite-level control. `test_non_get_request_rejected` and `test_operator_reviewer_collision_blocks` each carry an in-test passing control. All pass. | closed |
| T-2-15 | Repudiation | a second test naming the target values | mitigate | Enforced by `test_target_literals_confined_to_the_artifact_and_the_single_pinning_test` (`purity:341`), which now iterates the **ten-file** `PHASE_TWO_FILE_SURFACE` rather than the previous eight-plus-one ad-hoc tuple, restricts every needle line in `tests/test_aa4_live_runtime.py` to the pinning test's AST span, and carries two synthetic controls. Run individually at HEAD; passes, including over the 40 lines the remediation commit added. 02-04's row names a nonexistent test — SEC-05. | closed |
| T-2-16 | Elevation of Privilege | a test performing a live run, network call, or GitHub App use | mitigate | `GitObjectSnapshotProvider` is injected in exactly one test; every other provider is a module-local closure. No network-capable import anywhere in the phase. **The row's stated reason is stale** — SEC-03. Scope compliance independently re-confirmed at this HEAD: no live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push, merge, or binding activation occurs in any Phase 2 file. | closed |
| T-2-34 | Tampering | a test editing the committed artifact to construct drift | mitigate | Drift is constructed as a stub snapshot dict, not a file edit. Re-measured after the full 312-test run at HEAD: `git status --porcelain -- schemas/aa4_ctrl039_target_binding.json` → 0 lines; numstat byte-identical; 7 modified / 251 untracked. | closed |
| T-2-35 | Repudiation | a record asserted on without schema validation | mitigate | Same `_build` validation path as T-2-32, confirmed by source read at this HEAD. | closed |
| T-2-11 | Repudiation | could-not-verify conflation | mitigate | As 02-03. | closed |
| T-2-13 | Elevation of Privilege | dispatcher reachability | mitigate | As 02-03; the `GET` path is in the parametrization. | closed |
| T-2-29 | Spoofing | binding / live source substitution | mitigate | As 02-03; all three named tests exist and pass. | closed |
| T-2-10 | Repudiation | tuple entering from a caller parameter | mitigate | `test_build_function_signature_has_no_tuple_parameter` and `test_supplied_revision_is_compared_never_adopted`. Both pass. | closed |
| T-2-30 | Information Disclosure | record restating the tuple or an identity | mitigate | As 02-03 — closed on the narrowed invariant. This row's own text is still the pre-remediation claim; see SEC-12. | closed |
| T-1-28 | Spoofing | interpreter binding | mitigate | As above. | closed |
| T-1-11 | Tampering | protected worktree | mitigate | As above. | closed |
| T-2-36 | Repudiation | the suite silently shrinking | accept | No exact-count gate imposed; named-test criteria are the protection. Suite grew 246 → 310 → **312** and never shrank. Logged. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0. | closed |

### Plan 02-05 — structural gates

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-2-17 | Repudiation | a gate that passes without checking anything (the T-1-19 / T-1-22 mode) | mitigate | All five originally-named gates re-located at HEAD, each still carrying a synthetic control in its own body; all controls are in-memory strings, never file edits. The two gates added by `192ed779b4` also carry non-vacuity assertions of their own — a per-directory "derivation is vacuous" guard and a `>= 6` scan-set floor — both of which this audit **caused to fire** by neutralising the module state in memory. All pass. | closed |
| T-2-18 | Tampering | a divergent copy of the analyser replacing the proved one | mitigate | `assert_pure.__module__` and `import_closure.__module__` both re-derived at HEAD as `test_aa4_launcher_purity`; `ALLOWED_IMPORTS == frozenset({"__future__","typing"})`. The import at `purity:32-42` is a cross-file import, not a local copy. Passes. | closed |
| T-2-37 | Repudiation | the analyser's own non-vacuity assumed rather than checked | mitigate | `tests/test_aa4_launcher_purity.py::test_purity_assertion_rejects_known_violation` and `::test_purity_assertion_accepts_clean_control` both exist and are green in the 312-test suite. Nine violator/control fixtures present under `tests/fixtures/aa4_purity/`. | closed |
| T-2-09 | Elevation of Privilege | runtime acquiring a capability | mitigate | As 02-03. | closed |
| T-2-38 | Elevation of Privilege | the impure surface spreading beyond one file | mitigate | **Was open at `887f3688d0`; now closed.** `_PHASE_TWO_SUBPROCESS_SCAN_FILES` (4 hand-written paths) is gone. `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two` (`purity:141`) now derives its scan set from `_phase_two_python_scan_paths()` = the ten-file surface filtered to `.py` minus the single named `_SUBPROCESS_SCAN_EXCLUSION` (`purity:138` = `tests/test_aa4_git_object_provider.py`). Enumerated at HEAD, the derived set is **exactly the 6 remaining owned/shared `.py` files** — including `tests/test_aa4_ctrl039_target_binding_schema.py` and `tests/test_aa4_governed_result_schema.py`, the two previously unscanned. Coverage is now total over the surface's Python files. Floor non-vacuity confirmed by neutralisation, below. | closed |
| T-2-15 | Repudiation | a second test naming the target values | mitigate | As 02-04; 02-05's row names the gate correctly. | closed |
| T-2-21 | Information Disclosure | key material in a Phase 2 file | mitigate | `test_phase_two_files_exist_and_carry_no_key_material` (`purity:367`) sweeps `PHASE_TWO_FILES_OWNED` — still the 8 owned files, not the 10-file surface — with the **imported** `_contains_key_material`, asserts each file exists first, and carries the synthetic-pattern control. Coverage of the remaining two verified complete by re-deriving Phase 1's `PHASE_FILES_OWNED` at HEAD: both `schemas/aa4_governed_result.schema.json` and `tests/test_aa4_governed_result_schema.py` are among its 13 entries and are therefore swept by `test_no_key_material_in_repository`, green in the same 312-test run. The union covers all ten. Disposition conflict: SEC-04. | closed |
| T-2-40 | Repudiation | a miscounted or drifting file enumeration | mitigate | `assert len(PHASE_TWO_FILES_OWNED) == 8` at `purity:229` and `assert len(PHASE_TWO_FILES_TOUCHED_SHARED) == 2` at `:245` and `assert len(PHASE_TWO_FILE_SURFACE) == 10` at `:248`, all executed at import time; `test_phase_two_owned_files_are_inside_the_repository_root` applies the imported `_require_in_repo` to each owned entry. All hold. The count assertions remain self-comparisons; what makes the enumeration checkable is now T-2-43's tree derivation. | closed |
| T-2-41 | Tampering | a gate "proved" by editing a real file | mitigate | Every non-vacuity control in `test_aa4_live_runtime_purity.py` re-read at HEAD is an in-memory synthetic string or an in-memory set comparison. No test in that file writes to disk or invokes git. Worktree counts unchanged after the full suite run and after this audit's own neutralisation probes, which were likewise in-memory. | closed |
| T-1-28 | Spoofing | interpreter binding | mitigate | As above. | closed |
| T-1-11 | Tampering | protected worktree | mitigate | As above. | closed |
| T-2-39 | Repudiation | target values relocated into the launcher | accept | `tests/test_aa4_launcher_purity.py::test_no_phase_two_target_material_in_launcher` located and confirmed green in the 312-test suite; scans the launcher source raw with its own synthetic control. No Phase 2 plan writes to the launcher. Logged. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0. | closed |

### Plan 02-06 — phase gate

| Threat ID | Category | Component | Disposition | Evidence observed | Status |
|---|---|---|---|---|---|
| T-1-07 | Tampering | a checkpoint auto-approved or fabricated | mitigate | Task 2 carries `type="checkpoint:human-verify" gate="blocking"`. `02-06-SUMMARY.md` § Task 2 records the developer's verbatim response — `approved` — plus a separately-obtained verbatim corroboration, and explicitly labels the surrounding orchestration note as the agent's own. **The threat did not occur.** Not re-opened, not re-ruled, not inferred by either audit. Currency question raised as SEC-10 and since **answered by the developer** — see SEC-10. | closed |
| T-2-19 | Repudiation | a partial ruling recorded as full approval | mitigate | The recorded ruling is blanket, not partial, and was given under a framing quoted verbatim in the SUMMARY. No partial ruling was recorded as full approval. Recorded as observation, not as a re-ruling. | closed |
| T-2-42 | Repudiation | a `mitigate` row naming a check that was never written | mitigate | The step-8 audit table exists in `02-06-SUMMARY.md:170-232`. **Neither audit accepted it**; every named check was independently relocated at HEAD. Result at this HEAD: 1 of 70 `mitigate` rows names a check that does not exist under that name (SEC-05); two rows misdescribe what enforces them (SEC-03); two rows assert a property measured false (SEC-12); and two of the three checks that now actually enforce T-2-43 and T-2-30 are named by no row (SEC-12). The gate exists and functions; its recorded run is stale (SEC-09). | closed |
| T-1-28 | Spoofing | interpreter binding at the gate | mitigate | `find_spec` preflight re-run at this HEAD, origin under this repository root, exit 0. | closed |
| T-1-30 | Repudiation | the attestation's own execution-mode assumption | mitigate | `.planning/config.json` re-read: `workflow.use_worktrees` is exactly `False`. The preservation comparison is therefore valid. | closed |
| T-1-11 | Tampering | protected Wave 2D worktree | mitigate | Re-measured at this HEAD by this audit, not read from the SUMMARY: `git diff --numstat` returns exactly the seven baseline rows with byte-identical counts (`5 5`, `2 28`, `3 73`, `5 7`, `1 1`, `11 4`, `21 13`); 7 modified tracked paths outside `.planning/`; 251 untracked. | closed |
| T-1-25 | Tampering | project configuration | mitigate | `git diff --quiet -- pyproject.toml` → exit 0 at this HEAD. | closed |
| T-1-26 | Repudiation | the pre-existing `F401` misread as a Phase 2 regression | mitigate | Pre-dates both phases; `git diff --quiet` on `tests/test_repository_filesystem_registry_promotion.py` exits 0 at this HEAD. Not a regression; not "fixed". | closed |
| T-2-43 | Repudiation | a wrong Phase 2 file count recorded in the gate | mitigate | **Was open at `887f3688d0`; the threat had materialised; now closed.** `PHASE_TWO_FILES_TOUCHED_SHARED` (`purity:243`) names the two shared files, `PHASE_TWO_FILE_SURFACE` (`:247`) is their union at **10**, and `test_phase_two_file_surface_is_derived_from_the_tree` (`:270`) re-derives the surface by walking `schemas/`, `src/hayes_verify/`, `tests/` and matching four Phase 2 name markers. **Independence verified, not assumed:** widening the marker list to admit a real tree file absent from the enumeration made the gate fail naming that file, so the tree side genuinely drives the comparison — it is not a self-comparison. Neutralisation confirmed both directions. Residual coverage limit: SEC-14. | closed |
| T-2-44 | Repudiation | plan 02-01's schema edit never committed | mitigate | Re-measured: modified-tracked-outside-`.planning/` count is exactly 7 and `schemas/aa4_governed_result.schema.json` is not among them. The enum's on-disk value equals the eight-element list. | closed |
| T-1-27 | Elevation of Privilege | scope creep into live AA4 capability | mitigate | No live run, live evidence acquisition, result persistence, assessment, GitHub App use, workflow dispatch, push, merge, or binding activation occurs in any Phase 2 file. Re-confirmed at this HEAD by reading every `subprocess` call site in the phase. Network capability structurally absent from `aa4_live_runtime.py` (import closure `{__future__, typing}`); `fetch`/`push`/`clone`/`remote` outside `ALLOWED_GIT_VERBS`. `AA4-BLUTO-ONE-RUN-002` expired unused; ledger unchanged. **The row's structural claim about the provider is narrower than the truth** — SEC-03. | closed |
| T-1-09 | Elevation of Privilege | authority boundary (`AUTHORITY.md`) | accept | No call site in any Phase 2 file modifies EMS control applicability, accepts results for EMS, promotes evidence, or overrides control definitions. Phase 6 (GATE-02) reviews formally. Logged. | closed |
| T-2-SC | Tampering | package installs | mitigate | `git diff --quiet -- pyproject.toml` → exit 0; zero packages installed across the phase. | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open Threats

**None at HEAD `192ed779b4`.** All 53 threat IDs resolve to closed or to a documented accepted risk.
The three threats open at `887f3688d0` are resolved below, with the evidence this audit observed and
the residuals it is leaving on the record.

### SEC-01 — RESOLVED: T-2-38 / T-2-43, the incomplete file enumeration and the gate that could not detect it

**Was:** Medium, Elevation of Privilege + Repudiation. **Now: resolved at `192ed779b4`.**
**Files:** `tests/test_aa4_live_runtime_purity.py:134-163`, `:216-300`.

The finding was that Phase 2 modified **ten** files, not nine; that
`tests/test_aa4_governed_result_schema.py` appeared in no enumeration; that T-2-43's declared check
compared the enumeration to itself and so could not detect an omission; and that
`_PHASE_TWO_SUBPROCESS_SCAN_FILES` was a second hand-built list of four paths leaving
`tests/test_aa4_ctrl039_target_binding_schema.py` silently unscanned.

**Verified at this HEAD, by re-derivation and by neutralisation — not from the commit message:**

| Claim | How checked | Observed |
|---|---|---|
| The surface is now ten | Imported the module and printed the tuples | `PHASE_TWO_FILES_OWNED` = 8, `PHASE_TWO_FILES_TOUCHED_SHARED` = 2, `PHASE_TWO_FILE_SURFACE` = 10 |
| The subprocess scan covers every owned `.py` but the one named exclusion | Printed `_phase_two_python_scan_paths()` | Exactly 6 paths: both source modules, `test_aa4_ctrl039_target_binding_schema.py`, `test_aa4_live_runtime.py`, `test_aa4_live_runtime_purity.py`, `test_aa4_governed_result_schema.py`. The surface holds 7 `.py` files; the seventh is `_SUBPROCESS_SCAN_EXCLUSION`. Coverage total. |
| The derivation is independent of the enumeration | Widened `_PHASE_TWO_NAME_MARKERS` in memory to admit `aa4_github_app_launcher`, a real tree file absent from the enumeration | Gate **failed**: `missing from enumeration: ['src/hayes_verify/aa4_github_app_launcher.py', 'tests/test_aa4_github_app_launcher.py']`. The tree side drives the comparison. |
| Removing the newly-enumerated file fails the derivation gate | Dropped `tests/test_aa4_governed_result_schema.py` from `PHASE_TWO_FILE_SURFACE` in memory | Gate **failed**, naming the exact path |
| …and fails the subprocess gate | Same neutralisation | Gate **failed** on the floor: `subprocess scan set suspiciously small` |
| Restoring the old hole also fails | Dropped `tests/test_aa4_ctrl039_target_binding_schema.py` | Both gates **failed**, naming the exact path |
| The floor cannot be satisfied vacuously | Set the surface empty and the markers to a non-matching string | Subprocess gate failed with `scan set suspiciously small: ()`; derivation gate failed with `no phase 2 file discovered under schemas -- derivation is vacuous`, so the per-directory guard binds |

All neutralisation was performed by rebinding module attributes in a throwaway interpreter. **No file
was edited.** Restoration was asserted in the same process (`PHASE_TWO_FILE_SURFACE` back to its
10 entries) and independently confirmed by the full suite passing afterwards and by the seven-row
numstat baseline being byte-identical.

The `>= 6` floor is currently **exactly** the derived size, so it binds tightly today. It is a fixed
integer that does not grow with the surface, and is therefore the weaker of the two controls; the
derivation gate is what actually holds the line. Recorded, not raised as a finding.

Both T-2-38 and T-2-43 close. Residual on the derivation's completeness: SEC-14.

### SEC-02 — RESOLVED: T-2-30, and this audit's judgement on the narrowing

**Was:** Low, Information Disclosure. **Now: resolved at `192ed779b4`, on a narrowed claim this
audit judges legitimate.**
**Files:** `src/hayes_verify/aa4_live_runtime.py:518-530`; `tests/test_aa4_live_runtime.py:872-909`.

The finding was that the register asserts *"Check details record outcomes and comparison rules,
never the compared values"*, and that this is measurably false: `_check_revision_match` returns
`{"supplied_revision": …, "matches": …}`, so a `READY_STATIC` record — where supplied equals frozen
— contains the frozen revision. Both named gates missed it by construction.

The remediation kept the behaviour, corrected the docstring, and added a gate for a narrower
invariant. **This audit was asked to judge whether that is legitimate or an evasion. It is
legitimate, and here is the reasoning rather than the conclusion alone.**

Information disclosure requires that something reach a party that did not already hold it. On the
matching path the recipient of the record is the same caller who supplied the revision in the same
call; the value is a public commit SHA of a public repository. Nothing crosses the trust boundary.
Dropping the echo would also weaken the record as audit evidence: a comparison outcome without the
compared input is an assertion a reader cannot re-check. And under `CLAUDE.md` the alternative — a
broad claim with no check that can fail — is precisely the defect class this project exists to
prevent. Replacing a false broad claim with a true narrow one **that a gate can fail on** is the
correct move.

Re-measured at this HEAD, independently of the new gate. A record built with **all five** frozen
fields made distinctive and none of them supplied by the caller:

```
frozen repository_registry_identity   -> in record: False
frozen repository_identity            -> in record: False
frozen immutable_repository_revision  -> in record: False
frozen scope                          -> in record: False
frozen reviewer_identity              -> in record: False
caller's supplied_revision            -> in record: True
```

And a live `READY_STATIC` record, built against the real committed artifact, echoes exactly two
caller inputs — `detail.revision_match.supplied_revision` and `detail.request_method.path` — plus
`detail.binding.head_revision`, which is live repository state, not a frozen value. No frozen-only
value appears.

T-2-30 closes. Two residuals are recorded rather than waved through: the register rows still carry
the false broad claim (SEC-12), and the new gate asserts two of the five frozen fields (SEC-13).

### SEC-10 — RESOLVED: the human ruling's currency, put to the developer and answered

**Not a re-opening. Not a re-ruling. A recorded fact, now with the developer's answer.**

The finding was one of currency, not of authenticity: the developer's blocking
`checkpoint:human-verify` ruling was genuinely given on 2026-08-28 and recorded verbatim in
`02-06-SUMMARY.md` § Task 2, but it was recorded at `b41ff872ed` / `ab0038be80`, which precede the
four remediation commits `f27da92fae`, `5c04721694`, `872eb9996f`, `8d28f03ac1`. The two modules the
developer read end to end were materially changed afterwards. This audit deliberately left the
judgement to the developer rather than deciding it.

**The question was put to the developer on 2026-08-28. Asked whether the 02-06 checkpoint ruling
remains current after the four remediation commits, the developer selected "Ruling stands"
(2026-08-28).** The form of the response was a selection from presented options, not free text, and
it is recorded here as exactly that. No fresh checkpoint is required. The answer is scoped to the
currency question it was asked; nothing further is inferred from it.

The underlying 02-06 ruling itself remains genuine and closed (T-1-07). This audit did not re-open,
re-rule, or author it.

One observation, recorded because it is a fact and not because it changes the disposition: HEAD is
now `192ed779b4`, one commit later than the four the developer ruled on. Its change to
`src/hayes_verify/aa4_live_runtime.py` was verified by AST-level diff inspection to be **entirely
within the docstring of `_check_revision_match`** — no statement line changed, and the module's
import closure and forbidden-call intersection are unchanged at this HEAD. Its other two files are
tests. The currency question is not extended to it here, and no ruling on it is inferred.

---

## Warnings — no threat mapping or stale mitigation text

Eleven findings remain outstanding. None is classified high; under `block_on: high` none blocks.

### SEC-03 — OUTSTANDING: three rows ground the provider's safety in a control that was measured insufficient

**Rows:** T-2-24 (02-02), T-2-16 (02-04), T-1-27 (02-06). **Closed in fact, false as written.**
**Unchanged at this HEAD** — commit `192ed779b4` touched no plan file.

Each row attributes the provider's confinement to the verb allowlist and to `-C repository_root`.
CR-02 and CR-03 measured both claims false: ambient `GIT_DIR` outranks `-C`, and an injected
`core.fsmonitor` makes the allowlisted `status` verb execute an arbitrary program — with no refused
verb requested and `UnsupportedGitVerbError` never raised.

The capability **is** bounded at this HEAD, by three controls no register row names:
`ALLOWED_GIT_ENV_NAMES` (`:70-91`), `GIT_CONFIG_OVERRIDES` (`:95-103`), `repository_root_confirmed`
(`:159-176`). All three enforcing gates were re-run individually at this HEAD:

| Gate | Location | Observed |
|---|---|---|
| `test_ambient_git_dir_cannot_redirect_the_binding` | `tests/test_aa4_git_object_provider.py:281` | passes |
| `test_injected_fsmonitor_config_cannot_execute_a_program` | `:321` | passes |
| `test_confinement_failure_yields_a_governed_snapshot_never_a_binding` | `:353` | passes |

Non-vacuity is load-bearing here. The first two carry positive controls that reproduce the attack
against an unprotected git and call `pytest.skip` if the vector does not fire — so a green run could
mean "guarded" or "unreproducible". **The 312-test suite reports zero skipped, and the targeted
nine-gate run reports `9 passed` with zero skipped**, so both controls fired and both gates
discriminated.

Three register rows still say otherwise. Unfixed.

### SEC-04 — OUTSTANDING: T-2-21 carries conflicting dispositions across two plans

`accept` in 02-01 (`02-01-PLAN.md:435`), `mitigate` in 02-05. Re-read at this HEAD; unchanged. These
are the **same threat**, staged in time, not an ID collision: 02-01 accepts a residual risk for the
interval between its own commit and 02-05's, and 02-05's row says so explicitly.

It remains a register-integrity defect: a single ID with two dispositions cannot be resolved by any
reader or tool that does not read both cells in order. Nothing marks 02-01's row as superseded, and
02-06's step-8 audit table lists T-2-21 once with only the `mitigate` evidence, silently dropping the
conflict. **The supersession is still unmarked in the register.** Unfixed.

The other seven cross-plan IDs were re-checked for the same defect. None carries a disposition
conflict.

### SEC-05 — OUTSTANDING: 02-04's T-2-15 row names a test that does not exist

**The `CLAUDE.md` defect class, in cosmetic form. Unchanged at this HEAD.** Re-grepped:
`test_target_literals_confined_to_the_single_pinning_test` has **0 definitions** anywhere in the tree
and **6 references**. The real gate is
`test_target_literals_confined_to_the_artifact_and_the_single_pinning_test`
(`tests/test_aa4_live_runtime_purity.py:333`).

References at this HEAD: `02-04-PLAN.md:106`, `:176`, `:549` (the register row itself),
`02-04-SUMMARY.md:16`, and — the part that matters most — shipped source at
`tests/test_aa4_live_runtime.py:20` and `:240`. A docstring naming a gate a future reader cannot
locate is exactly what `CLAUDE.md` warns about. The invariant is genuinely enforced, so this is a
citation defect, not an absent control. Unfixed.

### SEC-06 — OUTSTANDING: the target-literal gate confines four of the five tuple elements

Re-derived at this HEAD: `_TARGET_LITERALS` = `('oscarmackjr', 'bluto', 'controlled_non_production',
'7d3e12a2', 'jo2082')`. The committed artifact's `repository_registry_identity` value, `REPO-001`,
is **not** a needle, so D2-04's confinement does not apply to that element. Defensible — `REPO-001`
is a generic registry identifier appearing in unrelated Phase 1 tests, and a needle for it would
fail for the wrong reason — but 02-01's T-2-20 and T-2-03 rows speak of "the five literals" and
"the six target/reviewer literals" as though coverage were total. The revision needle is an
8-character prefix, which is strictly sufficient. Unfixed, and judged non-blocking.

### SEC-07 — OUTSTANDING `unregistered_flag`: `_run_git` pins neither `cwd` nor the `git` executable

**Files:** `src/hayes_verify/aa4_git_object_provider.py:147-155`. **Unchanged at this HEAD.**

Re-verified by AST at this HEAD: `_run_git`'s single `subprocess.run` call has **no `cwd` keyword**,
and argv[0] is the bare literal `"git"`. `PATH` and `PATHEXT` are necessarily in
`ALLOWED_GIT_ENV_NAMES` (`:72-73`). On Windows, `CreateProcess` searches the process's current
directory before `PATH`, and the module deliberately uses `-C` rather than `cwd=`, leaving the
search-relevant directory entirely caller-controlled. A `git.exe` in the directory pytest happens to
be launched from would be preferred over the real git — arbitrary execution with exactly the
destructive power over the Wave 2D paths that T-2-05 and T-1-11 exist to deny, reached without any
refused verb being requested.

This is 02-REVIEW.md WR-08 part 2. The timeout half was fixed in `5c04721694`; the executable/cwd
half was not. **It maps to no row in any of the six threat registers.**

**Judgement, re-derived at this HEAD rather than inherited: this does not block at `block_on:
high`.** The reasoning, stated so it can be argued with:

- **No privilege boundary is crossed.** Exploitation requires an attacker who can write an
  executable into the directory the suite is launched from. In every configuration this project
  actually uses, that is the repository root — where the same attacker could instead edit
  `aa4_git_object_provider.py`, add a `conftest.py`, or edit any test file, and obtain the same
  execution with strictly less effort and no Windows-specific precondition. There is no
  lower-privileged actor for whom this is a step up.
- **It is not reachable from the suite itself.** Re-verified at this HEAD: there is **no `os.chdir`
  or `monkeypatch.chdir` anywhere** in `tests/` or `src/hayes_verify/`, and **no `conftest.py`
  exists** at the repository root or under `tests/`. Nothing moves the process's working directory
  into a test-populated location, so the decoy-repository directories of SEC-08 do not make this
  concretely reachable.
- **The milestone forbids the actions that would raise impact.** No live run, push, merge, or
  activation is authorized in any phase, so the blast radius is the local worktree.

**What genuinely argues the other way, and why it does not change the verdict.** This worktree
carries **251 untracked paths** of unrelated Wave 2D work. A `git.exe` dropped among them is far
less visible to review than an edit to a tracked source file, so the finding does confer a real
detection-evasion advantage over the simpler attacks above. That raises its priority; it does not
make it a privilege boundary. It is a two-line fix in the one module whose entire purpose is to be
the single auditable capability boundary, and it should be taken — as a registered threat in a
subsequent phase, not as a Phase 2 blocker.

**I would revise this to blocking** if the suite were ever run from a directory the developer does
not control — CI with a shared working directory, or an invocation whose cwd is a temp directory
that tests themselves populate. Neither is true today.

**Suggested action:** pass `cwd=str(repository_root)`, or resolve the executable once with
`shutil.which("git")` and pass the absolute path. Note the asymmetry that makes this cheap: the test
helper `_git` at `tests/test_aa4_git_object_provider.py:239` **already** passes `cwd=str(cwd)`; the
production call site does not.

### SEC-08 — OUTSTANDING `unregistered_flag`: the decoy-repository test surface runs mutating git outside the allowlist

**Files:** `tests/test_aa4_git_object_provider.py:238-278`, plus direct `subprocess.run` calls at
`:275`, `:293`, `:339`. **Unchanged at this HEAD.**

`_decoy_repo` and `_git` invoke `git init`, `config`, `add`, and `commit` directly through
`subprocess.run`, bypassing `_run_git` and `ALLOWED_GIT_VERBS` entirely. Confinement rests on
pytest's `tmp_path` plus a docstring argument, and that docstring itself records that an earlier
version of the same claim was **false as written**. No test asserts that a decoy's
`repository_root` is never `REPOSITORY_ROOT`.

Introduced by `5c04721694`, after all six registers were authored. Maps to no register row.

Verified currently harmless at this HEAD: after the full 312-test run, `git diff --numstat` is
byte-identical to the seven-row baseline, 7 modified / 251 untracked, and
`git status --porcelain -- schemas/aa4_ctrl039_target_binding.json` is empty. The trade is
deliberate and correct — the attack has to be attempted *somewhere* for the gate to be non-vacuous —
but the surface is unregistered. Unfixed.

### SEC-09 — OUTSTANDING: the phase gate's recorded evidence predates six commits

`02-06-SUMMARY.md` records the gate sweep at commit `8127d2e46f`, reporting **246 passed**. HEAD is
`192ed779b4`, **ten commits later**:

```
192ed779b4  fix(02): close T-2-43, T-2-38 and T-2-30 from the phase 2 security audit
887f3688d0  docs(02): close phase 2 in ROADMAP/STATE …
8d28f03ac1  fix(02): WR-05 blank evidence-request fields, and three re-verification findings
872eb9996f  fix(02): WR-04 enforce the binding artifact's own schema at reconstruction
5c04721694  fix(02): CR-02/CR-03 bound the git capability, not just the verb name
f27da92fae  fix(02): CR-01 treat whitespace-only committed fields as could-not-verify
f69cfe9a33  wip: phase 02 paused at 6/6 plans, closing gates unrun
ab0038be80  docs(02-06): record witnessed provenance for the end-to-end reading claim
0ae05698cc  docs(02-06): complete plan 06 -- Phase 2 closed
b41ff872ed  docs(02-06): record human ruling on Task 2 checkpoint, close Phase 2
8127d2e46f  docs(02-06): record phase gate sweep (Task 1)   ← gate evidence recorded here
```

`5c04721694` rewrote `_run_git` wholesale; `192ed779b4` rewrote two of the purity file's
enumerations. Every value in the step 0–8 gate record — the suite count (246, now 312), the AST line
numbers cited for T-2-05 ("line 48" / "line 52"; they are 140 and 147 at this HEAD), the
preservation attestation, the lint result, the mitigation-enforcement table, and the "nine files"
count that T-2-43 was written to protect — was measured against a superseded tree.

**Neither audit relied on any of it.** Every gate was independently re-run at HEAD. The finding is
that the phase gate record as committed is stale and would mislead a reader who trusted it.
Unfixed.

### SEC-11 — OUTSTANDING: no `## Threat Flags` section exists in any of the six SUMMARY files

Re-searched all of `02-01-SUMMARY.md` … `02-06-SUMMARY.md` at this HEAD: **0 occurrences** of a
`Threat Flags` heading, and no security section of any kind. The executor recorded no new attack
surface during implementation for any plan.

The register's completeness therefore rests entirely on plan-time authorship. That assumption is
directly contradicted by the record: the advisory code review subsequently found three critical
defects and eight warnings in code that had already passed verification; two of the resulting new
surfaces (SEC-07, SEC-08) still map to no register row; and the two checks that now actually enforce
T-2-43 and T-2-30 are named by no row either (SEC-12). **Absence of threat flags should not be read
as absence of new attack surface.** Unfixed.

### SEC-12 — NEW, OUTSTANDING: the remediation landed in the tree but not in the registers

**Rows:** T-2-30 (`02-03-PLAN.md:677`, `02-04-PLAN.md:557`), T-2-43 (`02-06-PLAN.md:509`).
**Severity:** Low. **Category:** register integrity — the `CLAUDE.md` defect class.

Commit `192ed779b4` touched exactly three files: `src/hayes_verify/aa4_live_runtime.py`,
`tests/test_aa4_live_runtime.py`, `tests/test_aa4_live_runtime_purity.py`. **No plan file was
modified.** Re-extraction at this HEAD confirms the registers are byte-identical in content: 76 rows,
53 IDs, 70 mitigate / 6 accept.

The consequence is precise and worth stating plainly, because the commit message asserts otherwise:

- The commit message says *"The register's broader claim was retired."* **It was retired in the
  implementation docstring, not in the register.** `02-03-PLAN.md:677` still reads *"Check details
  record outcomes and comparison rules, never the compared values"* — the sentence this audit
  measured false at the previous HEAD and which remains false at this one. `02-04-PLAN.md:557` still
  names `test_operator_reviewer_collision_blocks` and `test_revision_mismatch_blocks_with_named_reason`
  as T-2-30's enforcing checks; both still miss the case by construction, exactly as reported.
- `test_record_never_discloses_frozen_values_the_caller_did_not_supply` — the check that actually
  enforces T-2-30 — is named by **no register row**.
- `02-06-PLAN.md:509` still gives T-2-43's mitigation as set-equality against `PHASE_TWO_FILES_OWNED`
  plus `assert len(...) == 8`, and still asserts *"this plan is the sole owner of the nine-file
  count"*. The count is ten. `test_phase_two_file_surface_is_derived_from_the_tree` — the check that
  actually enforces T-2-43 — is named by **no register row**.

By contrast, T-2-38's row (`02-05-PLAN.md:411`) names its gate by a name that still exists and now
genuinely covers the surface; that row is accurate and is not part of this finding.

Under `CLAUDE.md`, a `mitigate` row must name the executable check that enforces it. Two rows name
checks that do not enforce what the rows claim, and two enforcing checks are unnamed. The threats
are closed in fact — this audit verified the code, not the prose — but a reader who audits the
registers rather than the tree would reach the wrong conclusion about both.

**Suggested action:** amend the four rows to name the two new gates and to state the narrowed T-2-30
invariant and the ten-file surface. No code change required.

### SEC-13 — NEW, OUTSTANDING: T-2-30's new gate claims a whole-binding invariant and asserts two of five fields

**Files:** `tests/test_aa4_live_runtime.py:872-909`;
`src/hayes_verify/aa4_live_runtime.py:518-530`. **Severity:** Low.

Both the new test's docstring and `_check_revision_match`'s corrected docstring state the invariant
as *"nothing from the frozen binding which the caller did not already supply reaches the record"* —
a claim over the whole binding. The gate asserts it for **two** of the frozen binding's five values:
`immutable_repository_revision` and `reviewer_identity`.

The other three — `repository_registry_identity`, `repository_identity`, `scope` — are not asserted.
This audit measured all three absent from the record at this HEAD, so the invariant holds in fact,
but no gate would fail if that changed.

One of the three is structurally excluded rather than merely omitted: `_build`'s default
`evidence_request` path is `/repos/example-org/example-repo` and `_fixture_target`'s
`repository_identity` is `example-org/example-repo`, so in this fixture the caller **does** supply
the frozen repository identity. The test as written could not detect a leak of that field even if
one were introduced.

This is the same defect class as the one it fixes — a docstring claim broader than the check behind
it — in a much milder form, and it is why it is recorded rather than waved through. Non-blocking.

**Suggested action:** extend the gate to all five frozen values, and give `_fixture_target` a
repository identity distinct from the default request path (or override the path in this test).

### SEC-14 — NEW, OUTSTANDING: the tree derivation is complete only up to a hand-authored marker list, and does not recurse

**Files:** `tests/test_aa4_live_runtime_purity.py:252-300`. **Severity:** Low.

`test_phase_two_file_surface_is_derived_from_the_tree` is a genuine independent derivation — this
audit proved that by widening the markers and watching the gate fail on a real tree file the
enumeration omits. Two bounds on its completeness are worth recording, because the gate's own
docstring presents it without qualification as *"T-2-43's real mitigation: a check that can actually
fail when the enumeration is wrong"*:

1. **The markers are themselves an enumeration.** `_PHASE_TWO_NAME_MARKERS` is the hand-authored
   tuple `("aa4_ctrl039", "aa4_live_runtime", "aa4_git_object_provider", "aa4_governed_result")`.
   Checked directly: a future Phase 2 file named `aa4_binding_activation.py` or
   `ctrl039_activator.py` matches **no** marker and would be discovered by neither the tree
   derivation nor the enumeration — the omission the gate exists to catch would recur silently. A
   file following the existing naming (`test_aa4_live_runtime_extra.py`) **is** matched, so the gate
   holds for the realistic case.
2. **The search is non-recursive.** It uses `Path.iterdir()` over `schemas/`, `src/hayes_verify/`,
   `tests/` only. Anything Phase 2 might add under `tests/fixtures/` is invisible to it. Phase 2
   owns no fixture files today, so this is currently latent.

Neither bound is exercised at this HEAD; T-2-43 closes. Recorded so that a later phase extending the
surface does not inherit the derivation as unconditionally sound.

**Suggested action:** switch to `rglob` over the three roots, and derive membership from something
that cannot be sidestepped by naming — for example the set of paths touched by the phase's own
commit range — rather than from a name prefix list.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-02-01 | T-2-21 (02-01) | Secret material in the two new committed files. Neither can carry one: the artifact holds four public repository-identity strings and one public GitHub login; the schema holds only patterns. Residual risk accepted **only for the interval until plan 02-05's sweep landed**. | Plan 02-01 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |
| — | — | **Superseded.** 02-05's `test_phase_two_files_exist_and_carry_no_key_material` sweeps the eight owned files; the two shared files are inside Phase 1's `PHASE_FILES_OWNED` (re-derived at this HEAD: 13 entries, both present) and are swept by `test_no_key_material_in_repository`. The union covers all ten. Final disposition is `mitigate`, verified. See SEC-04 — the supersession is still unmarked in the register. | — | 2026-08-28 |
| AR-02-02 | T-2-25 (02-02) | A `git` invocation hanging the suite. Accepted at plan time on the ground that a `timeout=` would introduce a flakier failure mode than the hang it guards. | Plan 02-02 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |
| — | — | **Superseded by remediation.** `GIT_SUBPROCESS_TIMEOUT_SECONDS = 30` exists at `aa4_git_object_provider.py:109`, is passed to `subprocess.run` at `:154`, and is asserted by `test_allowlisted_verb_reaches_subprocess_with_expected_argv`. `subprocess.TimeoutExpired` propagates to the seam and becomes `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`. The accepted risk is now mitigated; the register was not updated. | — | 2026-08-28 |
| AR-02-03 | T-2-33 (02-03) | Secret or credential material handled by `aa4_live_runtime`. No credential channel exists: inputs are two provider dicts, a revision string, a method/path pair, and a provenance dict. Phase 1's two-sentinel canary is deliberately not replicated because there is nothing to canary. Verified by reading the six-parameter signature and the `{__future__, typing}` import closure, re-derived at this HEAD. | Plan 02-03 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |
| AR-02-04 | T-2-36 (02-04) | The behavioural suite silently shrinking — a test deleted rather than fixed. No exact-count gate imposed, because a brittle count would be edited to match rather than investigated. Named-test criteria are the protection. Verified: every behaviourally significant named test exists by exact name (one citation defect, SEC-05); the suite grew 246 → 310 → 312 and never shrank. | Plan 02-04 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |
| AR-02-05 | T-2-39 (02-05) | Target values relocated into the launcher, tripping Phase 1's own gate. Phase 1's `test_no_phase_two_target_material_in_launcher` already scans the launcher for the same four needles and is green in the 312-test suite; no Phase 2 plan writes to the launcher. Duplicating the scan would add no coverage. | Plan 02-05 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |
| AR-02-06 | T-1-09 (02-06) | Authority boundary (`AUTHORITY.md`). Nothing in this phase modifies EMS control applicability, accepts results for EMS, promotes evidence into the authoritative set, or overrides control definitions — no such call site exists in any Phase 2 file. Phase 6 (GATE-02) reviews formally. **This acceptance is easily missed**: it is a carried Phase 1 ID in the last plan's register, and it is why the accepted-risk count is 6, not 5. | Plan 02-06 `<threat_model>`; **no named accepter recorded** | 2026-08-28 |

*Accepted risks do not resurface in future audit runs.*

**Note on accepter attribution — unchanged and outstanding.** All six acceptances are recorded in
plan `<threat_model>` blocks with a rationale but **no named accepting party**. The developer has
not been asked to accept any of these risks and is not named as accepter for any of them. Two
(AR-02-01, AR-02-02) have since been superseded by controls that were never reflected back into the
register.

---

## Verification Commands Run

All under `./.venv/Scripts/python.exe` from `C:\temp\standars\hayes-verify`. Rows marked ✱ are new
in the second audit at HEAD `192ed779b4`; the rest were re-run at this HEAD.

| # | Command | Observed |
|---|---|---|
| 0 | `find_spec("hayes_verify").origin` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, exit 0 |
| 1 | `-m pytest -q` | **312 passed**, 0 failed, 0 errors, **0 skipped**, 5.38s |
| 2 ✱ | `-m pytest -v` over the 9 gates named in this audit's evidence | `9 passed`, 0 skipped, 2.20s |
| 3 | `-m ruff check` over the seven Phase 2 surface Python files | `All checks passed!`, exit 0 |
| 4 | `git diff --quiet -- pyproject.toml` | exit 0 |
| 5 | `git check-ignore -v` over both new schema paths | exit 1, no output |
| 6 | `git cat-file -e HEAD:schemas/aa4_ctrl039_target_binding.json` | exit 0 |
| 7 | `git status --porcelain -- schemas/aa4_ctrl039_target_binding.json` | 0 lines |
| 8 | `git diff --numstat` vs the seven-row baseline | byte-identical, all seven rows |
| 9 | modified tracked outside `.planning/` / untracked | 7 / 251 |
| 10 | AST: `_run_git` raise/`subprocess.run` count and order | 1 / 1, lines 140 < 147 |
| 11 ✱ | AST: `_run_git` `cwd=` keyword present? | **False** (SEC-07) |
| 12 | AST: `aa4_live_runtime` import nodes and tops | 2 nodes, `{__future__, typing}` |
| 13 | AST: `FORBIDDEN_CALLS` ∩ call names in `aa4_live_runtime` | empty (9 forbidden names) |
| 14 | `import_closure(RUNTIME_MODULE, "hayes_verify.aa4_live_runtime")` | `({'__future__','typing'}, [])` |
| 15 | `assert_pure.__module__` / `import_closure.__module__` / `ALLOWED_IMPORTS` | `test_aa4_launcher_purity` / `test_aa4_launcher_purity` / `{__future__, typing}` |
| 16 ✱ | Print `PHASE_TWO_FILES_OWNED` / `_TOUCHED_SHARED` / `_FILE_SURFACE` | 8 / 2 / **10** |
| 17 ✱ | Print `_phase_two_python_scan_paths()` | **6 paths**, = surface `.py` minus `_SUBPROCESS_SCAN_EXCLUSION` |
| 18 ✱ | Neutralise: drop `tests/test_aa4_governed_result_schema.py` from the surface (in memory) | derivation gate **FAIL** naming the path; subprocess gate **FAIL** on the floor |
| 19 ✱ | Neutralise: drop `tests/test_aa4_ctrl039_target_binding_schema.py` (the old hole) | both gates **FAIL**, naming the path |
| 20 ✱ | Neutralise: empty surface + non-matching markers | derivation gate **FAIL** `derivation is vacuous`; subprocess gate **FAIL** `scan set suspiciously small: ()` |
| 21 ✱ | Independence: widen markers to admit `aa4_github_app_launcher` | derivation gate **FAIL** naming two real tree files absent from the enumeration |
| 22 ✱ | Restore check after all neutralisation | surface back to 10; full suite re-green; numstat baseline byte-identical |
| 23 ✱ | Live: build a record with all five frozen fields distinctive and unsupplied | all five **absent**; caller's `supplied_revision` present; `state == BLOCKED` |
| 24 ✱ | Live: `build_ctrl039_runtime_binding` against the real committed artifact | `READY_STATIC`; echoes only `supplied_revision` and `request_method.path`, plus live `head_revision`; no frozen-only value |
| 25 | Live: `reconstruct_frozen_target_binding(GitObjectSnapshotProvider())` | `codes == []`; tuple of record reconstructed from `HEAD` |
| 26 ✱ | Live: provider raising `TypeError` through the seam | `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`, `provider_exception_type: TypeError`, no binding |
| 27 | grep for `test_target_literals_confined_to_the_single_pinning_test` | **0 definitions, 6 references** (SEC-05) |
| 28 ✱ | grep for `chdir` in `tests/` and `src/hayes_verify/`; `ls conftest.py tests/conftest.py` | 0 matches; **neither conftest exists** (SEC-07 reachability) |
| 29 ✱ | Re-derive Phase 1 `PHASE_FILES_OWNED` | 13 entries; both shared Phase 2 files present (T-2-21 coverage) |
| 30 | Register extraction over all six `<threat_model>` blocks | 76 rows, 53 IDs, 70 mitigate / 6 accept — **unchanged** (SEC-12) |
| 31 ✱ | `git show --stat 192ed779b4` | 3 files, +139/−16; **no plan file touched** (SEC-12) |
| 32 ✱ | Diff-inspect `192ed779b4`'s change to `aa4_live_runtime.py` | docstring-only, entirely inside `_check_revision_match` (SEC-10) |

All neutralisation in rows 18–21 was performed by rebinding module attributes inside a throwaway
interpreter. **No file was edited at any point.**

---

## Security Audit Trail

| Audit Date | HEAD | Threats Total | Closed | Open | Suite | Run By |
|------------|------|---------------|--------|------|-------|--------|
| 2026-08-28 | `887f3688d0` | 53 | 50 | 3 | 310 passed, 0 skipped | gsd-security-auditor (Claude Opus 5) |
| 2026-08-28 | `192ed779b4` | 53 | **53** | **0** | **312 passed, 0 skipped** | gsd-security-auditor (Claude Opus 5) |

**First audit.** Open: T-2-38, T-2-43 (SEC-01); T-2-30 (SEC-02). Eleven findings, SEC-01 … SEC-11.

**Second audit (re-audit).** Commit `192ed779b4` addressed exactly the three open threats. All three
verified closed at HEAD by independent re-derivation **and** by deliberate in-memory neutralisation
proving each new gate fails when its defect is reintroduced. SEC-01 and SEC-02 resolved. SEC-10
resolved by the developer's ruling of 2026-08-28. Three new findings raised: SEC-12 (the remediation
did not reach the registers), SEC-13 (the new T-2-30 gate asserts 2 of 5 frozen fields), SEC-14
(the tree derivation is bounded by a hand-authored marker list and does not recurse). Eleven findings
outstanding: SEC-03, SEC-04, SEC-05, SEC-06, SEC-07, SEC-08, SEC-09, SEC-11, SEC-12, SEC-13, SEC-14.
Two of those are unregistered flags (SEC-07, SEC-08). **None is classified high; under `block_on:
high` the phase is not blocked.**

**Post-audit remediation, `8aa8969791` (2026-08-28, appended by the orchestrator — not a third
audit).** SEC-13 and SEC-14 were closed after the second audit returned. Recorded here so this
document does not list resolved findings as outstanding; the threat register itself is unchanged at
53/53 closed, and no threat status was re-adjudicated without an auditor.

- **SEC-13 closed** — all five frozen fields now carry distinctive unsupplied values and are
  asserted in a loop. The audit's sharper point was addressed too: `repository_identity` had been
  structurally undetectable, because `_build`'s default request path contained
  `_fixture_target`'s own repository identity, so the caller supplied it. The request path is now
  unrelated to the frozen tuple.
- **SEC-14 partially closed** — the derivation now uses `rglob`, so `tests/fixtures/` is no longer
  invisible. Recursion also reached `__pycache__` artefacts whose names carry the markers, so the
  scan is restricted to source suffixes with generated directories skipped. **The hand-authored
  marker list remains** — a Phase 2 file named outside those four conventions is still invisible to
  the derivation. That bound is real and is not closed by this change.
- Non-vacuity re-confirmed after the change: dropping `tests/test_aa4_governed_result_schema.py`
  from the enumeration still fails both the derivation gate and the subprocess gate. Suite 312,
  unchanged.

**Outstanding after this remediation: 9** — SEC-03, SEC-04, SEC-05, SEC-06, SEC-07, SEC-08, SEC-09,
SEC-11, SEC-12, plus the residual marker-list bound noted under SEC-14. SEC-12 is unchanged and
still the most consequential: the registers in the PLAN files continue to assert what the code no
longer does.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 70 mitigate, 6 accept, 0 transfer
- [x] Accepted risks documented in Accepted Risks Log — 6 entries, 2 noted as superseded
- [x] Every `mitigate` row's named check independently located at HEAD, or its absence reported
- [x] Non-vacuity confirmed where a gate could pass by skipping (0 skipped in 312)
- [x] Every gate closing a previously-open threat neutralised in memory and observed to fail
- [x] Implementation files unmodified by this audit — only this file was written
- [x] `threats_open: 0` confirmed — **0 open**
- [x] `status: verified` set in frontmatter
- [ ] Outstanding findings resolved — **11 outstanding**, none blocking under `block_on: high`
- [ ] Accepted risks carry a named accepting party — **none of the six does**

**Approval:** granted for Phase 2 under `block_on: high`. All 53 threats close. Eleven non-blocking
findings remain on the record and are not closed by this approval; SEC-07 and SEC-12 are the two
worth carrying into the next phase's planning — SEC-07 because it is a real if unreachable
arbitrary-execution surface in the one module that exists to be the capability boundary, and SEC-12
because a register that still asserts what the code no longer does is the exact failure `CLAUDE.md`
was written to prevent.
