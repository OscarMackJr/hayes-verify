---
phase: 05
slug: fixture-test-suite-static-verification
status: verified
threats_open: 0
asvs_level: not-configured
created: 2026-08-30
---

# Phase 05 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Register origin:** `register_authored_at_plan_time: true`. All 17 `05-*-PLAN.md` files carry a
parseable `<threat_model>` block. This audit ran in **verify-only** mode — it confirms each
`mitigate` row's named enforcing check exists and enforces what the row claims. It did not scan for
new threats.

**Bar applied.** Per `CLAUDE.md` § "Threat models: a mitigation must name what enforces it", a
`mitigate` row is CLOSED only when its Mitigation Plan cell names a check that **actually exists** —
a test function present in a test file, a schema constraint, or a specific runnable command with its
assertion. A row naming a gate that exists nowhere in the tree is OPEN, and so is a row whose named
test does not assert what the row claims, or whose check is vacuous (iterates an empty set, asserts
a tautology). This is the failure class Phase 1 shipped three times (T-1-07, T-1-19, T-1-22).

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| planning prose → shipped control | The failure class `CLAUDE.md` exists to stop: a mitigation asserted but never written. Three Phase 1 threats asserted gates that were never written. | Mitigation claims |
| agent-authored text → a human ruling | The 01-06 fabrication. The only boundary in this phase that no test can hold on its own; the checkpoint gate is what makes the two distinguishable from outside. | Checkpoint ruling records |
| test process → network (in-process sockets) | The channel `install_network_block` replaces. | Socket calls |
| test process → network (subprocess `git`/`gh`) | Crosses the socket block untouched; bounded only by the import gate and the provider's verb allowlist. | Child-process invocations |
| static first-level import scan → run-time capability | WR-05: `importlib.import_module` and transitive first-party imports both cross this boundary invisibly. | Import capability |
| repository bytes → credential-absence claim | Criterion 3. Any tracked or untracked file may hold key material; the pattern decides what is seen. | Key/token material |
| derived surface → the set actually read | WR-07: a path dropped by a quoting or decoding failure is outside the sweep with no diagnostic. | Path bytes from `git ls-files -z` |
| lexical reference → behavioural proof | D5-03's boundary; a name in a tuple is not a test of a stop. CR-01: co-residence in one function body is not causation. | Coverage credit |
| source comment → lint verdict | A directive in a comment silences ruff; the gate's job is to see every form that does so. | Suppression directives |
| generated map value → committed record | A volatile value entering the map breaks the golden comparison for a reason unrelated to Phase 5, and the cheapest apparent remedy is relaxing the comparison. | Structural-map bytes |
| committed map → Phase 6's GATE-01/02 | The map is read as a governance record; a wrong reason is a wrong record, not a cosmetic defect. | Governance attributions |
| Phase 5 edits → Phase 1–4 derived surfaces | D5-04/D5-16: a Phase 5 edit must never surface as a prior phase's failure. | File names, test-file bytes |
| test sink → real `evidence/aa4_runs/` root | D4-16: the suite must never write there. | Evidence artefacts |
| `pyproject.toml` config → the rules actually enforced | A `lint.ignore` suppresses repository-wide with no directive anywhere; an edit would also reverse locked decision D-01. | Project configuration |
| shadowing sibling worktree → analysed repository | T-1-28: `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter. | Module resolution |

---

## Threat Register

206 rows across 17 plans; 190 distinct IDs (see *Register Hygiene* below). All CLOSED.

### Plan 05-01 — offline harness and suite-wide import confinement

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-01 | Elevation of Privilege | subprocess channel bypassing the in-process block | mitigate | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` — asserts derivation non-empty and offender mapping equal to the sanctioned set | closed |
| T-5-02 | Repudiation | a socket block that never fires | mitigate | `::test_network_block_raises_on_each_patched_channel` — parametrized over 7 channels, each asserts `NetworkAccessBlockedError` | closed |
| T-5-03 | Tampering | rebinding `socket.socket` itself | mitigate | `::test_netblock_never_rebinds_the_socket_class` + `..._non_vacuity` — AST walk with offender control that fires | closed |
| T-5-04 | Repudiation | the offline claim overstated | mitigate | `::test_offline_claim_records_both_channels_and_their_limits` — asserts against `__doc__`, not file text | closed |
| T-5-05 | Tampering | the block becoming unconditional | mitigate | Named command run: import leaves `socket.getaddrinfo` untouched — exit 0 | closed |
| T-5-06 | Tampering | Phase 5 filename colliding with a prior phase's name marker (D5-16) | mitigate | `test_phase_two_file_surface_is_derived_from_the_tree` + `test_phase_four_file_surface_is_derived_from_the_tree` — 2 passed | closed |
| T-5-07 | Tampering | protected Wave 2D worktree destroyed by cleanup (T-1-11) | mitigate | No `git clean`/`reset`/`stash`/`checkout --` in any plan action text; lint invocations scoped to named files | closed |
| T-5-08 | Spoofing | wrong `hayes_verify` via shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight run — prints `src/hayes_verify`, exit 0 | closed |
| T-5-09 | Tampering | project configuration drift (`pyproject.toml`) | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |
| T-5-10 | Tampering | a suite run writing into the real evidence root (D4-16) | mitigate | `ls evidence` — directory absent, confirmed | closed |

### Plan 05-02 — coverage analyser

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-11 | Repudiation | hand-enumerated 75-code set compared to itself (T-2-43) | mitigate | `tests/aa4_suite_coverage_analyser.py::module_owned_reason_codes` reads `vars(module)`; `test_every_module_vocabulary_and_allowlist_is_non_empty` | closed |
| T-5-12 | Repudiation | the pre-written false green | mitigate | `tests/test_aa4_suite_analyser.py::test_the_tautology_test_covers_nothing` | closed |
| T-5-13 | Repudiation | false red from matching only `ast.Constant` | mitigate | `::test_parametrize_fed_case_with_helper_indirection_is_covered`; `_codes_in_node` handles `Constant`/`Name`/`Attribute` | closed |
| T-5-14 | Repudiation | entry-point allowlist too wide | mitigate | `::test_the_entry_point_allowlist_excludes_the_descriptive_helpers` | closed |
| T-5-15 | Tampering | a local copy of the analyser substituted | mitigate | `::test_analyser_identity_is_pinned` — asserts `__module__`, pins `MODULE_REASON_PREFIXES` | closed |
| T-5-16 | Tampering | `.pytest-temp/` polluting the derived surface (D3-31) | mitigate | `derive_test_surface()` excludes `.pytest-temp`; asserted non-empty | closed |
| T-5-17 | Tampering | prior-phase test file modified to flatter coverage (D5-04) | mitigate | Subsumed by the extended D5-04 pin (T-5-59); no prior-phase file in diff | closed |
| T-5-18 | Tampering | Phase 5 filename collision (D5-16) | mitigate | File-surface gate command — exit 0 | closed |
| T-5-19 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight — exit 0 | closed |
| T-5-20 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No prohibited git/ruff commands present | closed |
| T-5-21 | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |

### Plan 05-03 — coverage gate and governed-stop closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-22 | Repudiation | a coverage gate that lands green and proves nothing | mitigate | `tests/test_aa4_suite_coverage.py::test_all_reason_codes_are_behaviour_coupled_covered`; red-set-first discipline recorded in 05-03-SUMMARY.md | closed |
| T-5-23 | Repudiation | red set suppressed rather than closed | mitigate | Named grep for `xfail`/`skipif`/`pytest.skip` over both gate files → `0` | closed |
| T-5-24 | Repudiation | a code "covered" only by a negative assertion | mitigate | `::test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` | closed |
| T-5-25 | Repudiation | expected set narrowing to nothing | mitigate | `::test_the_expected_set_is_derived_from_the_modules_and_is_not_empty` + `::test_the_test_surface_derivation_is_not_empty` | closed |
| T-5-26 | Tampering | prior-phase test file edited to close a gap | mitigate | Prior-phase test files unmodified, confirmed by inspection | closed |
| T-5-27 | Tampering | a closing test writing under the real evidence root (D4-16) | mitigate | `tmp_path` throughout `test_aa4_suite_governed_stops.py`; `evidence/` absent | closed |
| T-5-28 | Tampering | Phase 5 filename collision (D5-16) | mitigate | File-surface gate — exit 0 | closed |
| T-5-29 | Repudiation | a pre-existing test going red and being absorbed into narrative | mitigate | Full suite run: 711 passed, 0 failed | closed |
| T-5-30 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter preflight — exit 0 | closed |
| T-5-31 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No prohibited commands present | closed |
| T-5-32 | Tampering | project configuration drift | mitigate | Config-drift pin — exit 0 | closed |

### Plan 05-04 — lint gate

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-33 | Repudiation | a lint gate that lands green and proves nothing | mitigate | Lint command exits 0 post-close; Task 1's red observation recorded in 05-04-SUMMARY.md | closed |
| T-5-34 | Repudiation | lint glob silently missing a file | mitigate | `tests/test_aa4_suite_lint.py::test_the_lint_command_reaches_every_derived_aa4_file` | closed |
| T-5-35 | Tampering | suppressions accumulating until "clean" is meaningless | mitigate | `::test_the_only_ruff_suppression_is_the_documented_one` — pins the documented set by equality | closed |
| T-5-36 | Tampering | the documented exception widening into an edit of verified Phase 3 logic | mitigate | `_is_calendar_valid_instant` unchanged apart from the `# noqa: SIM103` line and its rationale; enforced by `::test_the_only_ruff_suppression_is_the_documented_one`. **See Caveat C-1** — the literal grep count cited in the plan cell is now stale | closed |
| T-5-37 | Tampering | prior-phase test file edited and committed | mitigate | Both pin forms are named commands; working-tree form verified exit 0 | closed |
| T-5-38 | Repudiation | D5-04's extended pin drifting out of date | mitigate | `::test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads` | closed |
| T-5-39 | Tampering | `pyproject.toml` edited to pin ruff, reversing D-01 | mitigate | `git diff --quiet -- pyproject.toml` — exit 0 | closed |
| T-5-40 | Repudiation | criterion 4 claimed unconditionally when ruff-version-dependent | mitigate | 05-04-SUMMARY.md carries the determinate claim; ruff version recorded and reproducible | closed |
| T-5-41 | Tampering | `ruff check --fix` or repo-wide lint reaching Wave 2D paths (T-1-11) | mitigate | Exact four-pattern lint command run — "All checks passed!", exit 0; no prohibited forms present | closed |
| T-5-42 | Tampering | pytest configuration modified, falsifying TEST-04 | mitigate | `::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` | closed |
| T-5-43 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter preflight — exit 0 | closed |
| T-5-44 | Tampering | Phase 5 filename collision (D5-16) | mitigate | File-surface gates — exit 0 | closed |

### Plan 05-05 — credential sweep and checkpoint gate

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-45 | Information Disclosure | real credential or key material in the repository | mitigate | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` — passes | closed |
| T-5-46 | Repudiation | a vacuous sweep over 34 fixture files | mitigate | Surface derived from `git ls-files` ∪ untracked; `::test_the_scanned_surface_reaches_untracked_paths` | closed |
| T-5-47 | Repudiation | a sweep that cannot fire | mitigate | `::test_the_sweep_reports_every_token_prefix_written_to_a_temp_path`, `..._pem_key_type_...`, `::test_the_sweep_ignores_a_bare_prefix_and_an_unmatched_header` | closed |
| T-5-48 | Tampering | an exclusion becoming cover for a real key | mitigate | `::test_every_excluded_file_carries_only_the_known_synthetic_control` | closed |
| T-5-49 | Tampering | the exclusion set growing quietly | mitigate | `::test_the_exclusion_set_is_exactly_the_pinned_tuple` | closed |
| T-5-50 | Repudiation | the sweep file becoming its own offender | mitigate | `_control_as_embedded_in_source` assembles the control at run time; no literal complete PEM pair in the file's own text | closed |
| T-5-51 | Tampering | a committed governance record edited to satisfy a scanner | mitigate | `git diff --quiet` over the named purity tests and `04-08-SUMMARY.md` — clean | closed |
| T-5-52 | Repudiation / Spoofing of authority | a blocking human ruling fabricated or auto-approved (01-06 precedent) | mitigate | `tests/test_aa4_suite_checkpoint_record.py` — scoped copy carrying the four-state classifier | closed |
| T-5-53 | Repudiation | the checkpoint gate passing over an empty set | mitigate | `::test_phase_contains_at_least_one_checkpoint_plan`; `05-06-PLAN.md` present on disk | closed |
| T-5-54 | Repudiation | CR-06's regression — a skip inside the loop | mitigate | Named AST `pytest.skip`-placement command — exit 0; single `pytest.skip` as last statement, not in a loop | closed |
| T-5-55 | Tampering | the copied gate widened to match no phase's pinned identity | mitigate | `grep -c '04-09-PLAN.md\|04-run-orchestration'` → not found; file re-pointed to `05-06-PLAN.md` | closed |
| T-5-56 | Repudiation | `RULING_HEADING` drifting between gate and 05-06's checkpoint task | mitigate | Exact `RULING_HEADING`-membership command — exit 0 | closed |
| T-5-57 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter preflight — exit 0 | closed |
| T-5-58 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | Sweep is read-only (`.read_text`); no prohibited commands present | closed |
| T-5-59 | Tampering | project configuration drift | mitigate | Extended pin over ten prior-phase test paths + `pyproject.toml`/`contracts.py` — clean | closed |

### Plan 05-06 — structural map and mitigation-enforcement audit

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-60 | Repudiation | a generated map that nothing re-checks (WR-04 shape) | mitigate | `tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte` — builds twice, compares byte-for-byte | closed |
| T-5-61 | Repudiation | a committed map useless to a reviewer who runs nothing | mitigate | `::test_the_committed_map_carries_the_expected_structural_properties` | closed |
| T-5-62 | Tampering | a volatile measurement entering the map | mitigate | `::test_the_map_contains_no_volatile_measurement` — synthetic-offender non-vacuity controls | closed |
| T-5-63 | Repudiation | a `mitigate` row naming a check never written (T-1-07/19/22) | mitigate | 05-06-SUMMARY.md's mitigation-enforcement audit table with verbatim pytest node-id selection; representative subset re-run passing | closed |
| T-5-64 | Repudiation / Spoofing of authority | a blocking human ruling fabricated or auto-approved | mitigate | `tests/test_aa4_suite_checkpoint_record.py` four-state classifier with 7 non-vacuity controls. **05-06-SUMMARY.md genuinely reads `RULING NOT PERFORMED`** — no fabricated or agent-authored approval text found | closed |
| T-5-65 | Repudiation | a partial ruling recorded as full approval | mitigate | Classifier's `PARTIAL RULING` branch, exercised by `::test_every_phase_five_checkpoint_summary_is_in_a_permissible_state` | closed |
| T-5-66 | Repudiation | D5-13's coverage ruling conflated with Phase 4's open D4-15 | mitigate | `grep -c '04-09-PLAN.md'` → 0; `grep -c '04-run-orchestration'` → 0 | closed |
| T-5-67 | Tampering | `RULING_HEADING` drift | mitigate | `RULING_HEADING` matches 05-06-SUMMARY.md byte-for-byte; deferred check re-run post-write, exit 0 | closed |
| T-5-68 | Repudiation | the checkpoint gate passing over an empty set | mitigate | `::test_phase_contains_at_least_one_checkpoint_plan` — asserts `05-06-PLAN.md` discovered via glob | closed |
| T-5-69 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | Preservation attestation (255 untracked before/after); no destructive command in plan text | closed |
| T-5-70 (05-06) | Tampering | plan 05-04's `# noqa` edit never committed | mitigate | `grep -c 'noqa: SIM103' src/hayes_verify/aa4_real_evidence.py` → `1` | closed |
| T-5-71 (05-06) | Tampering | Phase 5 fixture directory colliding with a Phase 4 prefix (D5-16) | mitigate | `test_phase_two_file_surface_is_derived_from_the_tree` + `test_phase_four_...` → 2 passed | closed |
| T-5-72 (05-06) | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight — verified on every command run | closed |
| T-5-73 (05-06) | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |

### Plan 05-07 — CR-01 tautology-credit closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-70 (05-07) | Repudiation | coverage gate crediting a vocabulary-shape tautology (CR-01) | mitigate | `tests/test_aa4_suite_analyser.py::test_synthetic_tautology_plus_unrelated_drive_is_not_covered` (L356); `::test_the_launcher_tautology_credits_only_the_one_code_it_genuinely_drives` (L140) | closed |
| T-5-71 (05-07) | Repudiation | red set closed by loosening the rule | mitigate | `analyse_coverage().uncovered == ()` with `covered_by` count 1; triage rule's three fixed classes followed, table recorded | closed |
| T-5-72 (05-07) | Repudiation | gap suppressed instead of closed | mitigate | Named grep for `xfail`/`skipif`/`pytest.skip`/`KNOWN_UNCOVERED`/`ALLOWED_UNCOVERED` → `0` | closed |
| T-5-73 (05-07) | Repudiation | a tightening that changes no verdict shipped as a fix | mitigate | 05-07-SUMMARY.md records the red set verbatim (3 codes) before closing work | closed |
| T-5-74 | Spoofing | a defined-but-never-invoked nested function crediting a drive (WR-01) | mitigate | `::test_synthetic_nested_only_call_does_not_drive` (L374) — asserts `drives is False` | closed |
| T-5-75 | Repudiation | tautology credit hidden behind first-hit attribution (WR-08) | mitigate | `::test_the_tautology_test_covers_nothing` rewritten over `report.covered_by` (`grep -c 'report.covered.values()'` → 0) | closed |
| T-5-76 | Repudiation | governed-stop tests seeded from hash order (WR-02) | mitigate | `_DEFAULT_TIER_TWO_CODE = min(orch_module.UPSTREAM_TIER_TWO_REASON_CODES)`; `next(iter(...))` absent | closed |
| T-5-77 | Tampering | prior-phase test file edited to close a gap (D5-04) | mitigate | `git diff --quiet` over the 8 prior-phase test files — no prior-phase file in `git status` | closed |
| T-5-78 | Tampering | a stale committed governance map (D5-15) | mitigate | Map regenerated; SUMMARY records exact attribution changes for the three named codes | closed |
| T-5-79 | Tampering | a closing test writing under the real evidence root (D4-16) | mitigate | `tmp_path` injection required in Task 2's action; `evidence/` absent throughout | closed |
| T-5-80 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight — confirmed | closed |
| T-5-81 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No destructive command in plan text; ruff invocations name files individually | closed |
| T-5-82 | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |
| T-5-83 | Tampering | a new `# noqa` falsifying 05-08's suppression pin (CR-04 shape) | mitigate | `git diff -U0 -- tests/ \| grep '^+' \| grep -ci noqa` → `0` | closed |

### Plan 05-08 — CR-03 credential-pattern widening

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-84 | Information Disclosure | a PKCS#8 private key present and undetected (CR-03) | mitigate | `PEM_PATTERN` widened with optional key-type segment (L145); parametrized `::test_the_sweep_reports_every_pem_key_type_written_to_a_temp_path` (L465) passes | closed |
| T-5-85 | Information Disclosure | a `gho_`/`ghu_`/`ghr_` token undetected (CR-03) | mitigate | `TOKEN_PATTERN = re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")` (L143); `::test_the_sweep_reports_every_token_prefix_written_to_a_temp_path` (L448) over all 5 prefixes | closed |
| T-5-86 | Repudiation | a future narrowing passing unnoticed | mitigate | Parametrize lists include `gho_`, `ghu_`, `ghr_`, `OPENSSH `, `ENCRYPTED ` literals | closed |
| T-5-87 | Repudiation | widened patterns bought back by a longer exemption list | mitigate | `_derive_offender_set() == set(_PINNED_EXCLUDED_FILES)` re-verified (both 5 entries); pin carries no diff | closed |
| T-5-88 | Information Disclosure | a credential file excluded by name via git path quoting or newline (WR-07) | mitigate | `-z` flag present in `_run_git_ls_files` (L196); `splitlines()` parsing absent | closed |
| T-5-89 | Information Disclosure | an undecodable/missing path silently dropped (WR-07) | mitigate | `_scan_surface_collecting_skips` (L299) as single shared skip-accounting path; sweep asserts no skip under `_PROTECTED_SOURCE_DIRECTORY_PREFIXES` | closed |
| T-5-90 | Tampering | this file becoming a sixth offender (D5-12 circularity) | mitigate | `_is_offender` run against the file's own current source → `False` | closed |
| T-5-91 | Tampering | committed map drifting because `_PINNED_EXCLUDED_FILES` changed | mitigate | `tests/test_aa4_suite_structural_map.py` passes; pin unchanged, map byte-identical | closed |
| T-5-92 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight — confirmed | closed |
| T-5-93 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No destructive command in plan text; ruff invocation names the single file | closed |
| T-5-94 | Elevation of Privilege | `git ls-files` child redirected by ambient env or injected `core.*` config | mitigate | `ALLOWED_GIT_ENV_NAMES`/`GIT_CONFIG_OVERRIDES` present and unchanged (L120–156); verb literal `"ls-files"` at the call site (L196) | closed |
| T-5-95 | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |

### Plan 05-09 — WR-03/04/05/06 netblock and confinement closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-96 | Denial of Service | a nested install corrupting the originals (WR-03) | mitigate | `_is_installed()`/`_set_installed()` refuse nested install (`RuntimeError`); `::test_nested_install_is_refused` (L158) and `::test_nested_install_is_refused_across_both_module_identities` (L185) | closed |
| T-5-97 | Tampering | an inexact restore adding inherited attributes to `socket.socket.__dict__` (WR-03) | mitigate | `_snapshot_attribute`/`_restore_attribute`/`_ABSENT` sentinel; `::test_restore_network_block_puts_the_originals_back` asserts `__dict__` membership restored exactly | closed |
| T-5-98 | Repudiation | a dropped restore unnoticed behind an over-claiming test name (WR-03) | mitigate | Same test iterates `aa4_suite_netblock._PATCH_TARGETS` dynamically, not `getaddrinfo` alone | closed |
| T-5-99 | Information Disclosure | in-process channels left open under a docstring claiming otherwise (WR-04) | mitigate | `_PATCH_TARGETS` widened to 7 with matching parametrize rows; docstring names `listen`, `accept`, `_socket.socket`, `sendmsg` as open channels | closed |
| T-5-100 | Elevation of Privilege | dynamic `importlib.import_module("subprocess")` passing the gate (WR-05) | mitigate | `_import_targets` detects `importlib.import_module`/`__import__` (L461–489); `::test_dynamic_import_call_is_detected_as_a_network_capable_reach` passes | closed |
| T-5-101 | Elevation of Privilege | transitive first-party subprocess capability invisible to a first-level scan (WR-05) | mitigate | Transitive capability closed; `tests/aa4_suite_structural_map.py` present in `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` with `subprocess` recorded; confinement gate passes | closed |
| T-5-102 | Repudiation | a claim gate satisfied by a common word rather than the sentence (WR-06) | mitigate | `::test_offline_claim_records_both_channels_and_their_limits` asserts long-form claim-phrase tuples; `::test_offline_claim_predicate_fails_when_the_sentence_is_removed` is the non-vacuity control | closed |
| T-5-103 | Denial of Service | a widened patch target forced through by weakening a test | mitigate | `sendmsg` genuinely dropped after measuring `AttributeError` on Windows; suite green at 669, plain and under `-p` identical | closed |
| T-5-104 | Tampering | pytest configuration modified to make the block continuous | mitigate | `tests/test_aa4_suite_lint.py -k pytest_configuration` — passed; no `conftest.py`/`addopts` change | closed |
| T-5-105 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight — confirmed | closed |
| T-5-106 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No destructive command; probe-hygiene scratch-file rule followed; ruff invocations name both files | closed |
| T-5-107 | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |

### Plan 05-10 — WR-09/10/11/12 structural-map closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-108 | Repudiation | an exclusion carrying an invented reason in the record Phase 6 reads (WR-09) | mitigate | `tests/aa4_suite_structural_map.py:184` `_classify_credential_sweep_exclusion` raises `AssertionError` on unclassifiable entry (L206); `-k exclusion` passes | closed |
| T-5-109 | Repudiation | a volatile value under an innocuous key (WR-10) | mitigate | `_key_matches_marker` (L142), `_value_looks_volatile` (L154), `contains_volatile_measurement` (L163) — value inspection confirmed | closed |
| T-5-110 | Repudiation | a golden failure whose message defeats the docstring's purpose (WR-11) | mitigate | `itertools.zip_longest` (L47), `_diverging_map_message` (L55), `::test_a_trailing_byte_only_divergence_is_diagnosed_by_name` (L112) | closed |
| T-5-111 | Repudiation | a "self-standing artifact" check a degenerate map would pass (WR-12(2)) | mitigate | `module_code_counts` reconciliation asserts in `::test_the_committed_map_carries_the_expected_structural_properties` (L186–197) | closed |
| T-5-112 | Tampering | the map hand-edited rather than generated | mitigate | Regeneration-only workflow; map regenerated twice, byte-identical | closed |
| T-5-113 | Repudiation | map regenerated against a tree later plans change | mitigate | `depends_on: ["05-07","05-08","05-09"]` in frontmatter; wave-3 ordering honoured | closed |
| T-5-114 | Repudiation | a real map field deleted to satisfy a widened volatility marker | mitigate | Key kept and narrowed (token-exact `count` match), never deleted; regression control at L316 | closed |
| T-5-115 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter-origin preflight resolves to this repo's `src/hayes_verify`, exit 0 | closed |
| T-5-116 | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No destructive git ops; `git status --porcelain` count 255, unchanged | closed |
| T-5-117 | Tampering | project configuration drift | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |
| T-5-118 | Repudiation | the D5-13 checkpoint record altered or a ruling inferred | accept | 05-06-SUMMARY.md byte-unchanged (`git diff --quiet`), still reads `RULING NOT PERFORMED` | closed |

### Plan 05-11 — CR-02/CR-04 suppression-scan closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-119 | Repudiation | a blanket `# ruff: noqa` turning a file green (CR-02) | mitigate | `tests/test_aa4_suite_lint.py:298` `_NOQA_DIRECTIVE`, L308 `_BLANKET_SUPPRESSION_SENTINEL`, L326 `_noqa_codes_in_source` — 5-form controls | closed |
| T-5-120 | Repudiation | a case variant evading the scan (CR-02) | mitigate | `re.IGNORECASE` at L301; upper-case form control present | closed |
| T-5-121 | Elevation of Privilege | rules suppressed repository-wide via `pyproject.toml` (CR-02) | mitigate | L243 `_ruff_config_offenders`; L257 `::test_ruff_configuration_carries_no_repository_wide_suppression_key` | closed |
| T-5-122 | Repudiation | a suppression in a test file arriving quietly (CR-04) | mitigate | L123 `_derive_aa4_lint_surface`, L453 `_lint_surface_paths` feeds the suppression scan — not a `src/` glob | closed |
| T-5-123 | Repudiation | the pinned "exactly one added suppression" claim remaining false (CR-04) | mitigate | L426 `assert len(_PRE_EXISTING_RUFF_SUPPRESSIONS) == 8`; L438 `== 2` — both corrected | closed |
| T-5-124 | Repudiation | a written measurement inverting cause and effect (CR-04) | mitigate | False "not in ruff's default rule selection" text absent (grep empty); corrected comment at L387–399 | closed |
| T-5-125 | Tampering | the gate's own file carrying a blanket directive | mitigate | `_NOQA_DIRECTIVE.finditer` over its own source → `[]` | closed |
| T-5-126 | Tampering | the load-bearing broad catch narrowed to satisfy the pin | mitigate | `tests/test_aa4_suite_checkpoint_record.py:223` `except BaseException as exc:  # noqa: BLE001` — preserved with rationale | closed |
| T-5-127 | Tampering | a prior-phase test file edited to reduce the pinned set (D5-04) | mitigate | `git diff --quiet -- tests/test_aa4_run_orchestration_checkpoint_record.py` — exit 0 | closed |
| T-5-128 | Repudiation | the D5-13 checkpoint record altered, or a ruling authored or inferred | mitigate | 05-06-SUMMARY.md untouched; `RULING NOT PERFORMED` unchanged; not in `files_modified` | closed |
| T-5-129 | Spoofing | shadowing sibling worktree (T-1-28) | mitigate | Interpreter preflight — exit 0, resolves to this repo | closed |
| T-5-130 (05-11) | Tampering | protected Wave 2D worktree (T-1-11) | mitigate | No destructive git ops; ruff invocation named-file scoped | closed |
| T-5-131 (05-11) | Tampering | `pyproject.toml` edited to pin ruff or add an ignore, reversing D-01 | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0 | closed |

### Plan 05-12 — netblock module-identity and closure widening

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-130 (05-12) | Tampering | `install_network_block` under two module identities | mitigate | `tests/aa4_suite_netblock.py:140` `_STATE_KEY`, L143 `_is_installed`, L153 `_set_installed`; no `_INSTALLED` global remains; `::test_nested_install_is_refused_across_both_module_identities` (L185) | closed |
| T-5-131 (05-12) | Repudiation | `test_restore_network_block_puts_the_originals_back`'s `__dict__` arm | mitigate | `::test_the_absent_sentinel_branch_is_exercised_on_a_synthetic_owner` (L234) | closed |
| T-5-132 | Information Disclosure | netblock docstring's target count | mitigate | `::test_the_netblock_docstring_names_its_own_target_count` (L746), derived from `_PATCH_TARGETS` (L753) | closed |
| T-5-133 | Spoofing | `_OFFLINE_REQUIRED_CLAIMS[0]` asserting a claim the sibling docstring contradicts | mitigate | `_RETIRED_OVERCLAIMING_SENTENCE` (L704); `::test_offline_claim_records_both_channels_and_their_limits` (L709) asserts absence from both docstrings | closed |
| T-5-134 | Elevation of Privilege | subprocess capability reaching a file through an unrecorded sibling import | mitigate | `_sanctioned_capability_of` (L349); `::test_transitive_sibling_import_is_detected_as_a_network_capable_reach` (L652) | closed |
| T-5-135 | Elevation of Privilege | a generic closure sanctioning incidental co-residence | mitigate | `::test_sanctioned_capability_of_an_unsanctioned_sibling_is_empty` (L667) — empty frozenset for an unsanctioned name | closed |
| T-5-136 | Tampering | this plan's edits reaching a prior-phase file or the protected worktree | mitigate | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exit 0; prior-phase purity gates green | closed |
| T-5-137 | Denial of Service | a control attempting a real outbound connection to prove the block | accept | Channel controls target `127.0.0.1` through a pre-installed stub; no real outbound connection made | closed |
| T-5-138 | Repudiation | `sendmsg` remaining an open in-process channel on this platform | accept | Windows `socket.socket` has no `sendmsg`; documented platform limit in the netblock's WR-04 paragraph | closed |

### Plan 05-13 — suppression-scanner form coverage

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-140 | Tampering | flake8-compatibility blanket directive silencing a whole file | mitigate | `tests/test_aa4_suite_lint.py:300` `flake8` alternation in `_NOQA_DIRECTIVE`; `is_flake8_coded_blanket` branch; reverse-control verified `bare: {'*'} coded: {'*'}` | closed |
| T-5-141 | Spoofing | a rationale sentence reported as a rule code | mitigate | Codes group narrowed to `[A-Za-z]+[0-9]+…`; verified `{'SIM103'}` / `{'BLE001'}` for no-separator vs dash forms | closed |
| T-5-142 | Repudiation | the docstring claiming more forms than the controls exercise | mitigate | False "recognises every directive form" sentence absent (grep empty); enumeration present at L34–49 | closed |
| T-5-143 | Denial of Service | a quoted directive making the gate red for a non-suppression | mitigate | L352 `_noqa_codes_in_comment_tokens`; L586 `::test_quoted_directive_is_not_scored_by_the_comment_token_path` | closed |
| T-5-144 | Tampering | a rationale satisfied from anywhere in the file | mitigate | L461 `_carrier_line_indices`, L476 `_adjacent_comment_block`, L604 `::test_carrier_line_rationale_check_rejects_a_rationale_present_elsewhere_in_the_file` | closed |
| T-5-145 | Repudiation | a surface file silently unscanned because it failed to tokenize | mitigate | L367–369 raises `AssertionError` on tokenize failure; no `continue`/skip in that path | closed |
| T-5-146 | Elevation of Privilege | a `KeyError` inside the gate masking a third unpinned suppression | mitigate | L574 `_SUPPRESSION_RATIONALE_WORDS.get(...)`; no bare subscript remains | closed |
| T-5-147 | Spoofing | this gate's own file matching its widened self-scan | mitigate | `_NOQA_DIRECTIVE.finditer` over its own source → `[]`, re-verified independently | closed |
| T-5-148 | Tampering | a configuration-level suppression bypassing the comment scanner | accept | `::test_ruff_configuration_carries_no_repository_wide_suppression_key` (shipped 05-11) present and passing — covers this row out of plan scope | closed |
| T-5-149 | Information Disclosure | ruff version drift changing which rules fire | accept | `pyproject.toml` byte-unchanged (D-01); `ruff --version` recorded in every SUMMARY as a documentary pin | closed |

### Plan 05-14 — WR-G credential-pattern boundary closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-150 | Information Disclosure | a GPG-exported secret key whose fence carries the trailing block word | mitigate | `tests/test_aa4_suite_credential_sweep.py:146` `(?: BLOCK)?`; L463–486 crosses `_KEY_FENCE_SUFFIXES` × `_KEY_TYPE_FRAGMENTS`, passes live | closed |
| T-5-151 | Information Disclosure | a key type containing a digit | mitigate | L146 `[A-Z0-9 ]+`; L437 `"SSH2 ENCRYPTED "` in `_KEY_TYPE_FRAGMENTS` | closed |
| T-5-152 | Information Disclosure | a lower-case key block | mitigate | L147 `re.IGNORECASE`; L489–505 `::test_the_sweep_reports_a_lower_case_pem_key_block_written_to_a_temp_path` | closed |
| T-5-153 | Spoofing | case-insensitivity letting the back-reference bridge a mismatched pair | mitigate | L527–536 mixed-case arm `("Rsa ","ec ")` in `::test_a_mismatched_pem_header_and_footer_do_not_match` | closed |
| T-5-154 | Repudiation | a control set structurally incapable of finding the pattern's boundary | mitigate | Named command run live: `len(_KEY_TYPE_FRAGMENTS)==7`, `len(_KEY_FENCE_SUFFIXES)==2`, exit 0 | closed |
| T-5-155 | Information Disclosure | a path excluded by name through a lossy decode | mitigate | L162–176 `_decode_git_z_output` uses `surrogateescape`; L617–646 round-trip reverse-control | closed |
| T-5-156 | Repudiation | roughly a tenth of the surface unread with no diagnostic | mitigate | L286–296 `_PINNED_UNREADABLE_PATHS`; L377–384 equality assertion (no `0.9` anywhere) | closed |
| T-5-157 | Spoofing | the docstring claiming repository-wide coverage the assertions do not make | mitigate | L85–88 docstring states the derived-surface claim, not a repo-wide claim | closed |
| T-5-158 | Tampering | this plan's own documents becoming offenders under the widened pattern | mitigate | `::test_the_exclusion_set_is_exactly_the_pinned_tuple` + live re-derivation — no `05-1*-PLAN.md` in the offender set | closed |
| T-5-159 | Elevation of Privilege | the two `git ls-files` invocations gaining reach | accept | L179–202 `_run_git_ls_files` retains `ls-files`, `GIT_CONFIG_OVERRIDES`, `timeout`, `check=True` | closed |
| T-5-160 | Denial of Service | a newly-pinned exclusion the map's classifier cannot classify | accept | `tests/aa4_suite_structural_map.py:206` `_classify_credential_sweep_exclusion` raises `AssertionError`; driven by test at L246–254 | closed |

### Plan 05-15 — analyser connectedness tightening

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-170 | Spoofing | a decorator-named code credited without a connected assert reference | mitigate | `tests/aa4_suite_coverage_analyser.py:284–301` `_parametrize_bound_param_names`; `::test_synthetic_parametrize_disconnected_shape_assertion_is_not_covered` | closed |
| T-5-171 | Spoofing | a decorator-named code asserted only as absent, credited as positive | mitigate | L330–350 decorator credit routed through polarity; `::test_synthetic_parametrize_negative_only_reference_is_not_credited_as_positive` | closed |
| T-5-172 | Tampering | one appended token re-crediting fifteen codes | mitigate | L239–250 per-`ast.Compare` connectedness; `::test_synthetic_tautology_with_a_trailing_bound_name_is_not_covered` | closed |
| T-5-173 | Elevation of Privilege | any fixture-taking test connecting a pure shape assertion by naming its fixture | mitigate | `_own_parameter_names` absent (grep 0 in both files); `::test_synthetic_fixture_parameter_does_not_connect_a_shape_assertion` | closed |
| T-5-174 | Repudiation | the red set closed by loosening the rule until the number returns | mitigate | 05-15-SUMMARY.md L168–175 records all 3 reverse-controls re-run after close, all exit 0 | closed |
| T-5-175 | Tampering | a closing edit reaching a prior-phase test file | mitigate | `git diff --quiet` over the 4 prior-phase test files — exit 0 | closed |
| T-5-176 | Repudiation | the red set discovered and closed in one edit, never observed | mitigate | 05-15-SUMMARY.md L90 `## Observed Failing (Task 1, verbatim)` precedes triage | closed |
| T-5-177 | Information Disclosure | the analyser test module's docstring asserting the analyser is unchanged | mitigate | grep for `"is unchanged from Task 1"` in `test_aa4_suite_analyser.py` → 0 | closed |
| T-5-178 | Spoofing | describing a within-comparison name rule as dataflow analysis | mitigate | `aa4_suite_coverage_analyser.py:75` states "evaluated without regard to statement order" | closed |
| T-5-179 | Repudiation | flow-insensitivity (review shapes C and D) remaining credited | accept | Docstring L74–84 states the bound explicitly, enforced by grep | closed |
| T-5-180 | Tampering | the committed governance map going stale against the tightened verdict | mitigate | `::test_structural_map_matches_the_golden_byte_for_byte` passes live | closed |

### Plan 05-16 — connectedness-seed widening and diagnostic floors

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-190 | Denial of Service | an ordinary binding shape producing an uncovered code with no diagnostic | mitigate | `_walrus_bindings`/`_for_bindings`/`_with_bindings` (L433–470) wired into `_entry_point_bound_names`; three named tests pass | closed |
| T-5-191 | Repudiation | the seed's remaining limits undiscoverable by a maintainer | mitigate | L93–98 docstring names unrecognised forms; `::test_synthetic_comprehension_target_is_not_connected` | closed |
| T-5-192 | Tampering | the seed widening re-crediting the launcher tautology | mitigate | 05-16-SUMMARY.md L148 — 05-15's 4 negative + tautology controls all still pass (13 passed) | closed |
| T-5-193 | Spoofing | a gate assertion that cannot fail independently of its sibling | mitigate | `test_aa4_suite_coverage.py:33–78` `_diagnostic_buckets`; `::test_a_collapsed_diagnostic_bucket_is_reported_by_the_gate_predicate` (L143–165) fails if removed | closed |
| T-5-194 | Repudiation | a docstring claiming enforcement the subtractions do not provide | mitigate | Docstring L38–47 states subtractions are implied, floors independent; `_diagnostic_buckets` referenced in both assertion (L139) and control (L164) | closed |
| T-5-195 | Tampering | a suppression marker or known-uncovered allowlist entering the gate file | mitigate | grep for suppression markers in the file → 0 | closed |
| T-5-196 | Tampering | the committed map going stale against the widened seed | mitigate | `::test_structural_map_matches_the_golden_byte_for_byte` green (confirmed live) | closed |
| T-5-197 | Elevation of Privilege | a floor chosen so loosely that a real collapse passes | accept | `test_aa4_suite_coverage.py:24–30` records measured sizes (26, 0) next to floors (20, 0) | closed |
| T-5-198 | Repudiation | flow insensitivity (review shapes C and D) still credited | accept | Carried-forward bound, same evidence as T-5-179 | closed |

### Plan 05-17 — WR-G10/G11 volatility and diagnostic closure

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-200 | Repudiation | a numeric-offset timestamp committed as a map value | mitigate | `aa4_suite_structural_map.py:118–120` widened `_ISO_TIMESTAMP_VALUE_PATTERN`; offset-form controls at `test_aa4_suite_structural_map.py:299–305` pass | closed |
| T-5-201 | Repudiation | a git object id between the two committed hex patterns | mitigate | L124 single continuous `_HEX_ID_VALUE_PATTERN`; `_SHORT_HEX_SHA_VALUE_PATTERN` gone (grep 0); 16-char hex control at L309–312 | closed |
| T-5-202 | Repudiation | an epoch integer or float duration under an innocuous key | mitigate | L126–134 explicit "only string values are inspected" decision documented | closed |
| T-5-203 | Denial of Service | the widened predicate flagging legitimate map content | mitigate | L136–139 "none was needed" allowlist decision + 4 negative controls at L321–335, all pass | closed |
| T-5-204 | Tampering | closing a red gate by narrowing the pattern rather than removing content | mitigate | Task 1 acceptance criteria print the committed map's volatility verdict before closing; recorded in 05-17-SUMMARY.md | closed |
| T-5-205 | Denial of Service | `StopIteration` raised while constructing the golden-failure diagnostic | mitigate | `test_aa4_suite_structural_map.py:35–52` `_first_differing_line_index` with explicit `None` default; `::test_first_differing_line_index_returns_none_for_identical_lists` | closed |
| T-5-206 | Repudiation | a branch asserted unreachable with nothing stating why | mitigate | L80–82 explicit `assert first_diff is not None, "unreachable: …"` | closed |
| T-5-207 | Information Disclosure | the golden diagnostic itself never being exercised | mitigate | `::test_a_trailing_byte_only_divergence_is_diagnosed_by_name` + `::test_a_diverging_line_divergence_names_the_line_and_shows_both_sides` | closed |
| T-5-208 | Elevation of Privilege | `defaced`-class false positives on ordinary hex-letter words | accept | Bounded by the 4 negative controls at L321–335, verified passing | closed |
| T-5-209 | Tampering | the committed map hand-edited to pass the widened predicate | mitigate | `::test_structural_map_matches_the_golden_byte_for_byte` confirmed green live | closed |

### T-5-SC — shared supply-chain row (11 plans)

| Threat ID | Category | Component | Disposition | Verified enforcing check | Status |
|-----------|----------|-----------|-------------|--------------------------|--------|
| T-5-SC | Tampering | package-manager supply chain | accept | Present verbatim in 05-01 … 05-11. Rationale: the phase installs no package; locked decision D-01 forbids new dependencies; `git diff --quiet -- pyproject.toml` exits 0 — verified | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-05-01 | T-5-SC (05-01 … 05-11, 11 occurrences) | Phase installs no package; D-01 forbids new dependencies; `git diff --quiet -- pyproject.toml` exits 0 | Plan author at plan-authoring time (in-plan `<threat_model>`); no separate human sign-off record exists | 2026-08-30 |
| AR-05-02 | T-5-118 (05-10) | The D5-13 checkpoint record must not be altered and no ruling inferred. Accepted rather than mitigated because only a human can rule. 05-06-SUMMARY.md verified byte-unchanged and still reads `RULING NOT PERFORMED` | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-03 | T-5-137 (05-12) | No control attempts a real outbound connection; channel controls target `127.0.0.1` through a pre-installed stub | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-04 | T-5-138 (05-12) | Windows `socket.socket` exposes no `sendmsg`; the platform limit is documented in the netblock's WR-04 paragraph rather than papered over | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-05 | T-5-148 (05-13) | A configuration-level suppression bypasses the comment scanner; covered out of plan scope by `test_ruff_configuration_carries_no_repository_wide_suppression_key` shipped in 05-11 | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-06 | T-5-149 (05-13) | Ruff version drift changes which rules fire; `pyproject.toml` byte-unchanged per D-01, version recorded documentarily in every SUMMARY | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-07 | T-5-159 (05-14) | The two `git ls-files` invocations retain verb literal, `GIT_CONFIG_OVERRIDES`, `timeout`, and `check=True`; further reach accepted as bounded | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-08 | T-5-160 (05-14) | A newly-pinned exclusion the classifier cannot classify raises `AssertionError` rather than passing silently | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-09 | T-5-179 (05-15) | Flow-insensitivity (review shapes C and D) remains credited; the bound is stated explicitly in the analyser docstring and enforced by grep | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-10 | T-5-197 (05-16) | A diagnostic floor chosen loosely could let a real collapse pass; measured sizes (26, 0) are recorded next to the floors (20, 0) | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-11 | T-5-198 (05-16) | Flow insensitivity still credited after this plan; carried forward from AR-05-09 | Plan author at plan-authoring time | 2026-08-30 |
| AR-05-12 | T-5-208 (05-17) | `defaced`-class false positives on ordinary hex-letter words; bounded by four negative controls verified passing | Plan author at plan-authoring time | 2026-08-30 |

*Accepted risks do not resurface in future audit runs.*

**Note on authority.** Every `accept` disposition above was recorded by the plan author in the
plan's own `<threat_model>` at authoring time. No separate human sign-off artefact exists for any of
them, and this audit does not create one. Per `CLAUDE.md`, an agent may not record a ruling that was
not given.

---

## Caveats and Register Hygiene

**C-1 — T-5-36's cited command is stale documentation.** The row's Mitigation Plan cell cites
`grep -c 'noqa' src/hayes_verify/aa4_real_evidence.py` printing `1`. It now prints `5`: four
pre-existing `BLE001` suppressions (predating this phase, D-05 convention) were discovered by later
corrective work (CR-04) and correctly classified as pre-existing by `_PRE_EXISTING_RUFF_SUPPRESSIONS`.
The enforcing mechanism is intact and stronger than the cited command —
`test_the_only_ruff_suppression_is_the_documented_one` pins the documented set by equality. This is
recorded so a future reader re-running the command from the plan text is not misled by the count.

**C-2 — Six threat IDs are reused across plans with different content.** 206 register rows compress
to 190 distinct IDs:

| ID | Plans | Note |
|----|-------|------|
| T-5-70, T-5-71, T-5-72, T-5-73 | 05-06 and 05-07 | Different threats sharing an ID; both sets audited independently and disambiguated above |
| T-5-130, T-5-131 | 05-11 and 05-12 | Different threats sharing an ID; both sets audited independently and disambiguated above |
| T-5-SC | 05-01 … 05-11 | Same shared supply-chain `accept` row, intentionally repeated |

No row was lost to a collision — each occurrence was verified separately. Future phases should
allocate threat IDs from a phase-wide counter rather than per-plan.

**C-3 — Ten of seventeen SUMMARY files omit the `## Threat Flags` heading.** Present in 05-01,
05-02, 05-06, 05-10, 05-13, 05-14, 05-17 — all reading "None". Absent from 05-03, 05-04, 05-05,
05-07, 05-08, 05-09, 05-11, 05-12, 05-15, 05-16. Template-completeness gap, not a security gap: all
ten are read-only static-analysis changes over the existing test tree, introducing no new network
endpoint, auth path, file-write sink outside `tmp_path`, or schema change at a trust boundary — as
confirmed by direct code inspection during this audit.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-08-30 | 206 | 206 | 0 | `/gsd:secure-phase 5` — four `gsd-security-auditor` agents (05-01…05, 05-06…09, 05-10…13, 05-14…17) |

**Verification performed.** All four auditors returned `## SECURED`. Verification combined static
symbol lookup (each named test function located by exact name in the tree) with live execution:
full suite 711 passed, plain and under `-p tests.aa4_suite_netblock`; 72 passed across the four
gap-closure test files; ruff clean over the four-pattern AA4 surface; interpreter-origin preflight
resolving to this repository's `src/hayes_verify` (T-1-28 guard) on every command; `git diff --quiet
-- pyproject.toml src/hayes_verify/contracts.py` exit 0; `evidence/` absent.

**Constraints honoured.** No implementation file, test file, plan, or summary was modified by this
audit. Python was invoked only as `./.venv/Scripts/python.exe`. No `git clean`, `git reset`, `git
stash`, or `git checkout --` was run; no `ruff check --fix` and no repo-wide `ruff check src tests`.

**Notable positive finding.** The failure class this project's `CLAUDE.md` was written to stop did
not recur. `tests/test_aa4_suite_checkpoint_record.py` is a genuine four-state classifier
(RULED / NOT PERFORMED / PARTIAL / DEFECT) with seven non-vacuity controls, and the D5-13 checkpoint
record in `05-06-SUMMARY.md` honestly reads `RULING NOT PERFORMED`. No fabricated or agent-authored
approval text was found anywhere in the phase.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-08-30 by automated mitigation-existence audit (`/gsd:secure-phase 5`).
This is a mechanical verification that each `mitigate` row's named check exists and enforces its
claim — it is **not** a human checkpoint ruling, and it does not close D5-13, which remains
`RULING NOT PERFORMED`.
