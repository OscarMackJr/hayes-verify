# Phase 37: Fixture End-to-End Package - Research

**Researched:** 2026-10-08
**Domain:** In-repo fixture composition (Phase 35 acquisition + Phase 36 collectors/evaluators), closed JSON schemas, byte-identical replay, governance-pin avoidance
**Confidence:** HIGH on every finding marked verified-in-source; MEDIUM where marked inference

## Summary

Every question was answered from source in this session; no external library is involved and no dependency is added. The phase is a composition and governance problem, not a library problem. Four findings change the plan CONTEXT assumed:

1. **CR36-W1..W4 are already closed.** Plan 36-19 fixed all four (commits `1b279feabe`, `05b4132c1d`, `2911ef2171`, `c1bd7f87d1`, summary `36-19-SUMMARY.md`). `git diff --quiet HEAD -- docs/demo3 src` exits 0. D37-07's "opening plan fixes all four" has a stale premise. The honest opening task is a read-only confirmation, not a fix (see Q3).
2. **The existing clean fixture does not read 10 PASS / 6 HR / 5 UNSUPPORTED under the ruled criteria record.** That split holds only under the tests-only synthetic criteria. Under `docs/demo3/CRITERIA_RULING_RECORD.json` (ruled `TAG_PATTERN` `refs/tags/*`, ruled `PATTERN` `checkov`) the existing Phase 36 clean content gives 9 PASS, 5 HR, **2 FAIL (013, 042)**, 5 UNSUPPORTED. fixture_evaluable is still 16 with 0 per-control differences against `EXPECTED_COUNTS_POST_CRITERIA.json` (measured by me, see Q4). The new on-disk clean fixture must carry content that satisfies the ruled values for 013 and 042; with that, I measured 10 PASS / 6 HR / 0 FAIL / 5 UNSUPPORTED.
3. **A launcher outside the `demo3_*` glob is an additive route for real applicability** (Q1). It does cost a developer pre-registration selection, because every new `src/hayes_verify` module that is not `demo1a_*` forces an edit to an existing assertion in `tests/test_demo1a_profile_boundaries.py` (the pinned outside-glob count, now 50). That is the established R35-P1 / R36-P2 pattern and is a D37-17 stop to be asked, not decided.
4. **`seal_package` cannot seal the new schema** (Q2): it validates against the demo1a package schema first and would refuse with `PACKAGE_SCHEMA_INVALID`. Recommend a thin sealing function in the new layer, reusing the certified writer's two byte-level helpers by import.

**Primary recommendation:** one `demo3_*` entry module (pure of subprocess, takes applicability as an argument, validates, serializes, seals), one launcher module outside the glob (resolves real applicability, stamps `EMS_AUTHORITY`, is the `-m` command), the matrix and comparison record built by code under `tests/` (so no new src module spells an outcome token), the fixture directory placed outside `tests/fixtures/` (the fixture census pin counts every `.json` file there), and a developer selection obtained at planning time for the module pre-registration.

## User Constraints (from CONTEXT.md)

### Locked Decisions
D37-01..D37-17 and the "Fixed before this discussion" list in `37-CONTEXT.md` are locked and are not restated or reopened here. Summary of the constraints this research respected: two runs, one package (D37-01); src entry with applicability injected (D37-02); separate schemas each refusing the other (D37-03); clean plus one mismatch fixture (D37-04); results plus evidence references only (D37-05); entry enforces slot naming (D37-06); CR36-W1..W4 first (D37-07); full input bindings and fixture statement (D37-08); literal bytes, no volatile fields (D37-09); fresh-process replay (D37-10); goldens under `docs/demo3/` rebuilt by test (D37-11); `-m` command with confined output (D37-12); matrix derived from sealed outputs by code (D37-13); halt on any difference (D37-14); closed JSON record plus rendered `.md` (D37-15); closed limitation list (D37-16); unattended with standing stops (D37-17).

### Claude's Discretion
Module, schema, record and golden file names; test names; fixture directory layout; constant spellings; sealing by import or copy; the reason-code rule where a result has more than one candidate code (one function, tested); shard placement.

### Deferred Ideas (OUT OF SCOPE)
Phase 38 request, draft amendment and GATE-02; any live transport; any new criterion or threshold; CTRL-033 rebuild-and-compare; the 3600 s re-sharding decision; carried Info findings PG-IN-*, PG2-IN-*, PG3-IN-*, CR36-I1..I4 and residual T-36-182.

## Project Constraints (from CLAUDE.md)

- Every `mitigate` row in a plan `<threat_model>` names an executable check (test function, schema constraint, or command), or is `accept` with rationale. A gate the plan describes must be created by a task in the same plan.
- A `checkpoint:human-verify` is never satisfied by agent text and never auto-approved. This phase has none; GATE-02 is Phase 38.
- Python is `./.venv/Scripts/python.exe`, never bare `python` or `pytest` (T-1-28). Substitute it when a workflow hands over a bare command.
- Never run `git clean`, `reset`, `stash`, `checkout --`; never `ruff check --fix` or repo-wide ruff; lint only the files a task edits (T-1-11).
- No live run, live acquisition, result persistence of a live run, GitHub App use, dispatch, push, merge or activation. Every success criterion is checkable by fixture test, code inspection or written record.
- Memory-recorded traps that apply here: never pass `--basetemp`; check for a second pytest process before running (`ps -W | grep -i venv | grep -ic "pytho[n]"`); read pass/fail from pytest's own summary line, never a piped exit code; background anything over a minute; `gsd-sdk commit` must be given explicit `--files`; `.gitignore` and `.gitattributes` are pinned.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EVAL-04 | A fixture end-to-end entry runs all 21 controls through acquisition, collectors and evaluators into a package valid under a new sibling package schema, replays byte-identically, and its derived support matrix is compared with the pre-registered counts, a difference being reported. | Q1 (entry + launcher route), Q2 (sealing), Q4 (callable surface and wiring), Q5 (schemas and records), Q6 (replay), Q7 (slot check), Q8-Q9 (pins and shards), Validation Architecture |
</phase_requirements>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Resolve real EMS applicability (local git read of the pinned authority document) | Launcher module outside `demo3_*` (subprocess-tainted) | tests (existing helper pattern) | `demo1a_applicability_resolution` reaches `subprocess` through `demo1a_git_reader`; the D35-15 sweep forbids that inside any `demo3_*` closure |
| Compose acquisition, collectors, evaluators; assemble and validate the document | `demo3_*` entry module (pure of network/subprocess) | none | Applicability is already an argument of `evaluate_every_control`; one code path serves both runs (D37-02) |
| Seam run and seam records | `tests/` only | none | EVAL-03: src may not import, spell or stamp the seam |
| Canonical serialize and confined atomic write | New sealing function in the entry module over the certified writer's byte-level helpers | certified writer (imported, unedited) | `seal_package` is bound to the demo1a schema |
| Support matrix, comparison record, `.md` view, schemas, goldens | `tests/` builders writing `docs/demo3/` | none | Matches the Phase 34-36 builder-by-code pattern and keeps outcome tokens out of new src modules (SEC-23-01 routing sweep) |
| Fixture content and recorded supplied artifacts | Committed data directory outside `tests/fixtures/` | existing `tests/fixtures/demo2/` four artifacts | The fixture census pin counts every `.json` under `tests/fixtures/` |

## Standard Stack

No new library. Everything below is already in the tree and byte-pinned by `pyproject.toml`.

| Component | Where | Purpose | Status |
|-----------|-------|---------|--------|
| `jsonschema` `Draft202012Validator` | already used by `demo1a_contracts`, all demo3 builders | validate package, seam artifact, comparison record | [VERIFIED: src/hayes_verify/demo1a_contracts.py:37] |
| `aa4_run_record_sink.serialize_record` | `src/hayes_verify/aa4_run_record_sink.py:101` | canonical bytes: `json.dumps(indent=2, sort_keys=True)` + `"\n"`, UTF-8 | [VERIFIED: source] |
| `demo2_evidence_acquisition.acquire_six_class_evidence` | `src/hayes_verify/demo2_evidence_acquisition.py:997` | Phase 35 acquisition | [VERIFIED: source] |
| `demo2_supplied_artifact_seam.SuppliedArtifactSeam` | `src/hayes_verify/demo2_supplied_artifact_seam.py:328` | the four supplied classes, built from bytes | [VERIFIED: source] |
| `demo3_control_collectors` / `demo3_control_evaluators` | src | the 21 bundles and 21 wrappers | [VERIFIED: source] |
| `tests/demo3_schema_checks.py`, `tests/demo3_*_builder.py` | tests | closed-schema, cap, name-shape, canonical-text helpers | [VERIFIED: source] |

### Package Legitimacy Audit

No external package is installed by this phase. `slopcheck` was not run because there is nothing to check. **Packages removed: none. Packages flagged: none.** Any plan that proposes a dependency is out of scope (REQUIREMENTS out-of-scope table; `pyproject.toml` is byte-pinned).

## Q1. D37-12 research flag: real EMS applicability without breaking the sweeps

**Answer: an additive route exists. It is a launcher outside the `demo3_*` glob that resolves and stamps real applicability, and a `demo3_*` entry that takes the records as an argument. It costs one developer pre-registration selection (not a loosening of any sweep).**

### What each sweep actually catches (verified in source)

- **Closure analyser.** `tests/test_aa4_launcher_purity.py:104-141` `import_closure(source, module_name)` walks every `ast.Import`/`ImportFrom` in the file and every first-party target (`hayes_verify.*`) that `importlib.util.find_spec` resolves, collecting the top-level name of every import and every call whose function name is in `FORBIDDEN_CALLS`. It follows only first-party source and never follows stdlib. Function-local and aliased imports are caught (planted controls at `test_demo2_layer_confinement.py:109-113`).
- **D35-15 network sweep.** `tests/test_demo2_layer_confinement.py:79-81` selects `SRC.glob("demo2_*.py") + SRC.glob("demo3_*.py")`. `:31-37` forbids tops `{urllib, http, socket, subprocess, ssl}` plus `_NETWORK_CAPABLE_MODULES` (`test_aa4_suite_offline.py:311-325`: adds `requests, httpx, ftplib, telnetlib, smtplib, asyncio, importlib`), and the dynamic calls `__import__, import_module, eval, exec`. `open` is not in the set.
- **EVAL-03 seam sweep.** `tests/test_demo3_seam_isolation.py:77-78` selects `SRC.glob("demo3_*.py")` only; `:40-47` forbids tops `demo3_applicability_seam, demo3_synthetic_criteria, demo3_fixture_content, demo3_degraded_matrix, tests`. `:200-203` name sweep covers `SRC.rglob("*.py")`: the four seam-module names in any position, the word `tests` in import positions, and (demo3-named files only) the word `tests` as a whole-string constant. `:265-268` forbids the string `TEST_ONLY_SEAM` as a constant anywhere in src except the evaluators' own constant.
- **Therefore a module named `demo3_*` is covered by all three automatically (no extension of the EVAL-03 sweep is needed for D37-02); a module not named `demo2_*`/`demo3_*` is outside both closure sweeps but still inside the rglob name sweep and the marker sweep.**

### Measured closures (ran `import_closure` via a scratch script, venv interpreter)

| Module | Forbidden top reached | Notes |
|--------|----------------------|-------|
| `demo1a_applicability_resolution` | **`subprocess`** (via `demo1a_git_reader`, `src/hayes_verify/demo1a_git_reader.py:95`; resolution imports it at `demo1a_applicability_resolution.py:74`) | so no `demo3_*` module may import it, directly or transitively |
| `demo1a_assessment_package_writer` | none | tops: `errno, hashlib, json, jsonschema, os, pathlib, referencing, tempfile, typing, collections, hayes_verify`; dynamic call sites: `open` only |
| `demo1a_contracts`, `aa4_run_record_sink` | none | tops include `jsonschema, referencing` |
| `demo3_control_evaluators` | none | tops `{__future__, hashlib, hayes_verify, json, typing}` |
| `demo3_control_collectors` | none | |
| `demo2_evidence_acquisition` | none | tops `{__future__, typing}` |
| `demo1a_run_entrypoint` | `subprocess` and more | not importable from `demo3_*` either |

### The route

1. **`src/hayes_verify/demo3_fixture_run.py`** (name is discretion): imports only `demo2_evidence_acquisition`, `demo2_supplied_artifact_seam`, `demo3_control_collectors`, `demo3_control_evaluators`, stdlib (`hashlib, json, os, pathlib`), `jsonschema`, `aa4_run_record_sink`, and the certified writer's helpers (Q2). Its run function takes `applicability_records` as an argument. It must not import `demo1a_applicability_resolution`, `demo1a_git_reader`, `demo1a_run_entrypoint`, `demo1a_profile_*`, or any `subprocess`-reaching module. It must write the marker by attribute (`evaluators.TEST_ONLY_SEAM`, `evaluators.EMS_AUTHORITY`), never as a string constant.
2. **`src/hayes_verify/<name without demo2_/demo3_/demo1a_ prefix>.py`** (the launcher, the `-m` target): parses `--fixture-dir`, `--out-dir`, `--ems-repository-root`; calls `demo1a_applicability_resolution.resolve_control_applicability(control_id, ems_commit=CONFIRMED_EMS_PIN, ems_repository_root=..., target_classification=None)` for the 21 design-record control ids (this is the resolver the pre-registrations name: `applicability_basis.resolver` in both `EXPECTED_COUNTS*.json`; the Phase 36 tests do exactly this at `tests/demo3_design_gate.py:287-297`); stamps each record `applicability_source = evaluators.EMS_AUTHORITY` (the tests' `ems_authority_records` at `tests/demo3_applicability_seam.py:34-42` is the pattern, adds one key and changes nothing else); passes the dict to the entry. It never accepts any record from the command line, so real authority is the only applicability it can supply. The precedent for an `--ems-repository-root` option is `demo1a_run_entrypoint.py:945-951` (default: sibling `ems` directory).
3. **Seam run:** driven only from `tests/`, which imports the entry and passes `seam.seam_applicability_records(control_ids)`. No src module can reach it (EVAL-03 sweeps).
4. **Entry decides the document kind from the stamps** (all `EMS_AUTHORITY` -> package; all `TEST_ONLY_SEAM` -> seam artifact; mixed or absent -> a named refusal). One code path, two schemas.

### What the new modules trigger

| Check | What it enforces | Consequence for a new src module |
|-------|------------------|----------------------------------|
| `tests/test_demo1a_profile_boundaries.py:1058-1103` `test_the_module_scope_figures_are_the_measured_set` | `assert len(outside) == 50`, `new_since_phase_23` set equality, `len(outside - new_since_phase_23) == 35` | **Every added non-`demo1a_` module forces an edit to this assertion and the name set.** Prior phases did it under a recorded developer selection (R35-P1 "Bump 45->47", R36-P2 "3 modules: 47->50"). This is a D37-17 stop: ask once, at planning time, naming the exact module count (recommend 2: entry + launcher), and land each bump in the same commit as its module. The existing sweep is not loosened. |
| `:1047-1054` `test_the_outside_glob_routing_exemptions_are_the_measured_set` | outside-glob modules that spell an outcome token (a string constant equal to a `CONTROL_OUTCOMES` member, or the names `CONTROL_OUTCOMES`/`RESOLVED_OUTCOMES`/`UNRESOLVED_OUTCOMES`) must be the pinned 10 | **Do not let a new src module spell `PASS`, `FAIL`, `HUMAN_REVIEW_REQUIRED`, `UNSUPPORTED`, etc., or name the collections.** Otherwise it joins the exempt set and forces a second assertion edit. Keep the matrix, tallies and reason mapping in `tests/` builders (Q5), and have the entry pass `control_result` through untouched. |
| `:1023-1028` `test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate` | no src module may consume the approved profile around the gate; `_approved_path_consumption_offences` flags the approved-profile path token as a call argument or reader | Do not name or read `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE`. Derive the acquisition profile from the design-record rows, as `tests/demo3_fixture_content.py:_profile()` does (inference: that is sufficient; the equality with the approved profile's class list is already pinned by `test_demo3_module_surface.py:159-167`). |
| `tests/test_demo3_module_surface.py` | hard-coded `MODULE_NAMES` of the three Phase 36 modules | Unaffected by new modules; a new module is also not covered by it, so give the entry its own surface test. |
| `tests/test_demo3_layer_hygiene.py:104-111` | hard-codes `len(files) == 34` for the Phase 36 file list | Unaffected, and it does not cover new files. **Add a new sibling sweep test for the Phase 37 files (discovery tokens, bare word, Hayes-EMS values); never edit the 34.** |
| `tests/test_demo3_synthetic_criteria_sweep.py:50-56` | no `SYNTHETIC_ONLY_` byte anywhere under `src/` | The fixture directory must not live under `src/`; ruled values only. |
| `tests/test_demo3_layer_hygiene.py:136-140` | no synthetic value in any file under `docs/demo3/` | Goldens and comparison record must contain no `SYNTHETIC_ONLY_` bytes. This is satisfied only if the clean fixture uses ruled values (see Q4). |
| Phase 15 discovery tokens | `applicability` + `_state`, `run_` + `evaluation`, `Evaluator` + `Registry`, `collect_repository_` + `evidence`, `live_` + `evaluat` (spelled in `test_demo2_layer_confinement.py:55-61`) | Do not spell them in any new src module, test, schema or doc, including docstrings. After adding the first src module, run all `tests/test_demo0_*.py` in the background (the standalone run took 3247 s at 36-18). |
| `tests/test_aa4_suite_offline.py:327-600` network-capable confinement | derived surface is `aa4_*`/`test_aa4_*` files and `tests/fixtures/aa4_*` only | New demo3 files and the launcher are not in that surface; a `tests/test_demo3_*` file may import `subprocess` (as `test_demo1a_run_entrypoint.py:22` does) with no sanction edit. |
| `tests/test_demo3_w1_reach.py:113-118` + `tests/demo3_w1_builder.py:86-101` | no Hayes EMS value pattern (`HAYES_HYPOTHETICAL_`, `RECOGNISED_NOT_APPLICABLE_RULE_KIND`, `"not_applicable_rule": <non-null>`, `"not_applicable_authority": <non-null>`, `KNOWN_TRUE`, `KNOWN_FALSE`) in `demo2_*.py`, `demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2/**`, `tests/fixtures/demo3/**` | Applies to the goldens and all new `docs/demo3/` files. The wrapper keeps only `applicability_rule_citations` (`ems_commit`, `path`, `blob`), none of these patterns (verified on a wrapper dump). Reuse `hayes_ems_value_problems` in the new sweep. |

### If the planner doubts this route

The launcher is not a way around the sweep's intent: the swept layer stays fixture-only and network-free; the launcher performs the same local, read-only `git` object read that the test layer already performs for the pre-registrations. CLAUDE.md § Scope is not engaged (no network, no credential, no target repository). **Residual inference:** the real read needs a local checkout of the EMS repository. `tests/test_demo3_w1_reach.py:5-6` states those tests never skip when it is absent and fail instead, so the repository's own tests already require it. I did not touch `../ems` (the guard denies it), so its presence on this machine is [ASSUMED] from that.

## Q2. Sealing

- **`seal_package` cannot seal the new document.** `src/hayes_verify/demo1a_assessment_package_writer.py:375-412`: its first action is `demo1a_contracts.assessment_package_problems(package)`; any problem raises `PackageSealRefusedError(PACKAGE_SCHEMA_INVALID, ...)`. The demo1a schema (sha256 `a83d07fa51b3f00e...`, verified) would reject a new-schema document. Importing it is therefore not an option, whatever its closure.
- **Closure of the writer passes both sweeps** (measured above: no forbidden top; dynamic call `open` only, which is not in `FORBIDDEN_DYNAMIC`), so its byte-level helpers may be imported.
- **What the file bytes contain:** `seal_package` writes `demo1a_contracts.canonical_json_bytes(package)` = `serialize_record(package).encode("utf-8")` (`demo1a_contracts.py:515-521`; `aa4_run_record_sink.py:101-109`): sorted keys, indent 2, trailing `\n`, `ensure_ascii` default. Nothing path- or clock-dependent is written into the file. The path, `package_sha256`, `byte_count` and optional `temporary_residue` are in the return value only. So D37-09 has no conflict with the byte format; the conflict is only the schema binding.
- **Recommendation: a thin sealing function in the entry module.** Validate with `Draft202012Validator` against the new schema (refuse before touching the filesystem), serialize with `serialize_record`, confine and write with the certified writer's `_confined_target(segments, *, root)` (`:205`) and `_atomic_write_bytes(data, *, output_path, root)` (`:327`), imported by name, unedited. Both take bytes and know nothing of schemas. They are underscore-private, so add a signature-pin test (inspect parameters and one real round-trip into `tmp_path`) that fails if the certified module is ever changed. Rationale against copying: the helpers carry junction/symlink-cycle/hop-limit/atomic-hard-link logic (about 200 lines, several measured Windows behaviors); a copy would fork it without its test suite. If the developer prefers no private import, the fallback is a copied writer in the new layer with its own traversal/junction/already-sealed tests; that is larger and I do not recommend it.
- **Fixed file names, no run id:** write `package.json` / the seam artifact under `--out-dir` directly (a fixed name; the sealed file refuses a second write with `PACKAGE_ALREADY_SEALED`, which the fresh-process replay test must account for by using a different empty directory).
- **Output confinement (D37-12):** the entry (not the writer) must refuse an `--out-dir` that resolves under the repository's `evidence/` or `generated/`, or that is a link. The writer's own confinement only covers "inside the given root". Put this check in the entry with a named code and a disarm/restore test. Also keep `evidence/` from ever being created: `tests/test_aa4_run_record_sink.py:127` asserts it does not exist.

## Q3. CR36-W1..W4 (already closed; verify, do not re-fix)

All four findings are in `36-REVIEW.md:36-83`. Plan 36-19 closed them after the review:

| Finding | Defect | Closing commit | Named test (exists in tree) |
|---------|--------|----------------|----------------------------|
| CR36-W1 | `tests/demo3_criteria_builder.py` built an offered selection with notes as a clean ruling | `1b279feabe` (`_notes_beside_selection_problems`, `demo3_criteria_builder.py:99-110`, wired at `:129-131`) | `tests/test_demo3_criteria_ruling_record.py:232` `test_notes_beside_an_offered_selection_are_refused` |
| CR36-W2 | criteria-ruling schema validated incoherent items | `05b4132c1d` (`_shape`/`_item_shapes`/`_item_schema`, `:192-259`) | `test_demo3_criteria_ruling_record.py:448` `test_the_criteria_schema_rejects_an_incoherent_item` |
| CR36-W3 | post-criteria counts schema constrained shape only | `2911ef2171` | `tests/test_demo3_expected_counts_post_criteria.py:272` `test_the_counts_schema_rejects_an_incoherent_record` |
| CR36-W4 | hygiene sweeps missed 12 late files | `c1bd7f87d1` | `tests/test_demo3_layer_hygiene.py:136` `test_no_synthetic_criterion_value_under_docs_demo3` and the 34-file lists at `:104-117` |

Evidence: `36-19-SUMMARY.md` (RED-A/GREEN/RED-B per task; records byte-unchanged; schemas rebuilt by code); `git diff --quiet HEAD -- docs/demo3 src` exits 0 (run by me); `36-VERIFICATION.md:66` says "reported FIXED by 36-19; I did not independently re-trace them beyond the degraded-input probe and passing tests".

**Recommendation for D37-07:** replace the "fix first" plan with a first plan that (a) runs the four named tests plus `test_demo3_criteria_ruling_record.py` and `test_demo3_expected_counts_post_criteria.py` whole, (b) re-runs the RED-B legs the 36-19 ledger names (`36-RED-OBSERVATIONS.md` sections `36-19 Task 3..6`) only if the planner wants an independent re-trace, and (c) records the result. Any real residue found there is the D37-07 fix work, done RED-first and additively; no `docs/demo3` record digest may move. **This is an orchestrator-level discrepancy with CONTEXT, reported under Open Questions.** The review's Info items (CR36-I1..I4) are not in scope.

The reviewer's own sentence (`36-REVIEW.md:167-169`) "Each should be closed before Phase 37 consumes these builders and schemas for anything but the committed record" is satisfied by 36-19.

## Q4. The existing callable surface and the fixture wiring

### Signatures (verified)

- `acquire_six_class_evidence(*, profile_provider, target_provider, repository_evidence_provider, platform_evidence_provider, service_evidence_provider, organizational_evidence_provider, application_evidence_provider, ems_evidence_provider, minimum_counts) -> dict` (`demo2_evidence_acquisition.py:997-1008`). Eight zero-argument seams, never raises. Return keys `module, schema_version, mode ("FIXTURES_ONLY"), run, classes`; each `classes[<class>]` has `evidence_source_class, status, primary_reason, reasons, checks, records, observations`. Output is deterministic (no clock).
- `observation_binding_problems(result) -> list[str]` (`:1078`): `[]` only when every class's observations match its records one to one and no record id repeats across classes. The entry should refuse the run when non-empty.
- `collect_every_control(acquisition_output, observed_content) -> dict[control_id, bundle]` (`demo3_control_collectors.py:779`). `observed_content` is `{evidence_record_id: {"slot_id": str, "content": bytes}}`. Bundle keys: `control_id, evidence_class, class_status, slots, observed, evidence_record_ids, problems`. Total, never raises.
- `evaluate_every_control(bundles, applicability_records, criteria) -> list[wrapper]` (`demo3_control_evaluators.py:1053`). 21 wrappers in `CONTROL_BINDINGS` order; keys `control_id, control_result, unresolved_condition, applicability_source, mismatch_detail, input_problem`. `applicability_records` is a mapping keyed by control id; each record has the resolver's seven keys plus `applicability_source` (`_APPLICABILITY_RECORD_KEYS`, `:76-87`; any other key makes the record malformed). `criteria` is the `criteria` object of the ruled record.
- A wrapper's `control_result` carries `outcome`, `rationale.condition_codes`, `evidence_citations` (record ids), `applicability_rule_citations`, `provenance`. Probe of an unresolved wrapper: `outcome UNSUPPORTED`, codes `[EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT]`, **`evidence_citations: []`**.

### What lives under `tests/` and cannot be imported by src

`demo3_fixture_content.py` (builds the clean/mismatch/degraded cases in Python and imports the seam and synthetic criteria), `demo2_fixture_corpus.py` (`seam_for`, loaders), `demo3_applicability_seam.py`, `demo3_synthetic_criteria.py`, `demo3_degraded_matrix.py`. The src entry must rebuild the six provider seams from on-disk data itself.

### What exists on disk today and what must be created

- Existing and reusable: the four supplied-class recorded artifacts, `tests/fixtures/demo2/{service,organizational,application,ems}/{artifact.txt,supplied.json}` (sidecar keys: `control_id, evidence_record_id, evidence_source_class, fixture_marker, provenance, recorded_at_utc, slot_id, source, supplied_digest`; `artifact.txt` has no trailing newline, `i/none` per `git ls-files --eol`). `SuppliedArtifactSeam` takes `ems_facts` and `premise_codes` from the design record row (`demo2_fixture_corpus.py:69-86`); the entry reads those from `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`.
- To create: the repository- and platform-class content (the 20 `CLEAN_CONTENT` slots in `demo3_fixture_content.py:107-148`) as committed data, plus the records' `source`, `acquisition_method` (`FIXTURE_PUBLISHED_REPLY`), `recorded_at_utc` (fixture-supplied) and the per-class envelope fields (`missing_paths`, `read_error`, `commit_sha` for the repository class). Plus a mismatch variant.
- **Location constraint (verified):** `tests/test_demo2_fixture_sweep.py:29,93,136-137` `FIXTURE_TREE = tests/fixtures` with `EXPECTED_CENSUS = {"json_files": 34, "ems_class_fixture_files": 2}`. Adding any `.json` under `tests/fixtures/` changes the count and forces an edit to an existing assertion (a developer stop). **Put the new fixture directory outside `tests/fixtures/`** (for example `tests/demo3_run_fixtures/clean/` and `.../mismatch/`; `git check-ignore` reports these and the planned `docs/demo3/` names as not ignored). Apply the existing `fixture_sweep_problems(root)` function (importable) to the new root in a new test, plus the Hayes-EMS-value sweep.
- **Line-ending robustness (inference, MEDIUM):** `.gitattributes` is pinned (`test_demo1a_phase27_governance.py:268-275`, `test_demo1a_reconciliation.py:873-875`), so a `-text` entry for new files cannot be added. This working tree is `core.autocrlf=false` (`.git/config`), but `.gitattributes`'s own header says it is `true` elsewhere. To make content digests immune, store each repository/platform content as a string inside one JSON manifest (content digest computed from the decoded bytes), and compute the D37-08 corpus digest from the canonical re-serialization of the parsed manifest plus the four artifact digests, not from raw file bytes. The goldens under `docs/demo3/` have the same exposure as the Phase 34-36 goldens; compare working-tree bytes (the repository's practice) and, additively, record the LF-normalized sha256 as `tests/test_demo2_layer_confinement.py:141-143` does. Disclose rather than fix.

### Criteria and the clean fixture (important)

The entry must run under the **ruled record** (D37-08 binds its sha256); `tests/demo3_criteria_builder.py:181-183` `load_ruled_criteria()` is the tests-side loader (a src entry reads the same JSON itself via an argument or a path under `docs/demo3/`; `test_demo3_ruled_criteria_regime.py:5-7` states the evaluators' `criteria` argument is that record's `criteria` object).

Measured by me with the existing Phase 36 helpers (read-only scratch scripts):

| Regime on the existing clean content | PASS | HR | FAIL | UNSUPPORTED | fixture_evaluable | per-control diffs vs post-criteria pre-registration |
|---|---|---|---|---|---|---|
| synthetic all-admitted criteria | 10 | 6 | 0 | 5 | 16 | n/a |
| **ruled record** | 9 | 5 | **2** (013 `FIELD_VALUE_MISMATCH`, 042 `ARTIFACT_NOT_OBSERVED`) | 5 | **16** | **0** |
| ruled record, with `S013_RULESETS` tag include `refs/tags/*` and `S042_WORKFLOW_BLOB` containing `checkov` | 10 | 6 | 0 | 5 | 16 | 0 (reasons and codes match; UNSUPPORTED reasons 030/052 `OWNER_ISSUED_RECORD_ONLY`, 062 `SHAPE_UNKNOWN`, 075 `EMS_ISSUED_RECORD_ONLY`, 033 `CTRL_033_UNSUPPORTED_BY_DESIGN_RULED`) |

So the CONTEXT "Specific Ideas" figures (10/6/5, no FAIL) hold only if the new clean fixture's 013 and 042 content is authored to the **ruled** values. This is a fixture-shaped-to-fit exposure (Pitfall 3) that the comparison record's limitation list should disclose, in addition to D37-16's three. The ruled values are developer rulings, so authoring content that matches them does not set any EMS value. Pre-register these figures (and the 21-row table) before dispatching the executor, per the project memory.

## Q5. Schema and record patterns

### `EVALUATOR_OUTPUT.schema.json` (verified)

Root `$ref #/$defs/fixture_result`; `$id` `https://hayes-verify.example/demo3/evaluator_output.schema.json`. `$defs` include `control_result` (frozen copy of the demo1a def), `unresolved_condition`, `mismatch_detail`, `control_id`, `evidence_record_id`, etc. `fixture_result` and `live_result` are both closed (`additionalProperties: false`, all six keys required); they differ in one place: `fixture_result.applicability_source` admits `null | EMS_AUTHORITY | TEST_ONLY_SEAM`; **`live_result.applicability_source` admits `null | const EMS_AUTHORITY`**. Both carry the same `allOf` rule: a PASS/FAIL/HR outcome requires a non-null source. Builder: `tests/demo3_evaluator_output_builder.py` (`build_evaluator_output_schema`, `variant_schema`, `frozen_copy_defs`, `_stamp_rule`, `CAP_BASIS` at `:39-46`).

**Use `live_result` as the per-result definition of the package schema** (this makes the T-36-48 / T-36-89 refusal structural: a seam-stamped result cannot validate), and a new variant requiring `const TEST_ONLY_SEAM` for the seam artifact. Reuse the builder's `frozen_copy_defs()` and `_closed`/`_const`/`_enum` helpers by import so the copied definitions stay byte-equal to the frozen ones.

### Closed-schema test battery to copy (from `test_demo3_expected_counts_post_criteria.py:211-235` and `test_demo3_evaluator_output.py`)

For each new schema: `Draft202012Validator.check_schema`; committed record validates; `schema == builder(record)`; committed schema bytes equal `checks.canonical_text(schema).encode()`; `checks.open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems` all `[]`; `checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=FIELD_LENGTH_MEASUREMENT)` `== []` with a negative control that widens a pattern; plus rejection controls (short list, foreign reason, extra key). `FIELD_LENGTH_MEASUREMENT.json` is cited per string node via `CAP_BASIS` with `MEASURED:<source>:<field>` or `NO_REAL_EXEMPLAR:<kind>` (kinds enumerated in `demo3_schema_checks.py:34-46`; patterns pinned at `:30-33`: `^EMS-CTRL-[0-9]{3}$`, `^[0-9a-f]{64}$`, `^[0-9a-f]{40}$`). No invented caps on a field with no real exemplar (D34-02).

### Traps in `tests/demo3_schema_checks.py` that will bite new schemas

- `NAME_SHAPE` (`:48-51`) rejects any **property name** matching `score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally` (case-insensitive substring). That excludes `summary`, `generated_*`, `rate`, `rationale` (the frozen `rationale` is exempted only by applying the check to the schema with frozen copies removed: `builder.schema_without_frozen_copies`). Name new fields accordingly (for example `statement`, not `summary`; `evaluated_count`, not `ratio`).
- `$id` must not contain `result` or `evidence` (`discovery_id_problems`). Use for example `.../demo3/fixture_run_package.schema.json`.
- Every object node needs `additionalProperties: false` and `required == properties`; every string node needs `const|enum|pattern`.

### Builder and renderer pattern

`tests/demo3_post_criteria_builder.py`: `build_*` pure function from inputs read from committed files, `build_*_schema(record)`, `render_*_markdown(record)`, `markdown_problems(view_text, record)`, `write_outputs()` (LF only via `checks.canonical_text`); a rebuild test requires committed bytes equal builder bytes. Mirror it in a new `tests/demo3_fixture_run_comparison_builder.py`.

### The two pre-registration JSON shapes (verified by loading both)

Common keys: `applicability_basis` (`authority_blob, authority_path, ems_pin, resolver`), `control_total` 21, `controls` (21 rows), `design_record` (`path, sha256`), `fixture_evaluable_count`, `fixture_evaluable_complement`, `fixture_evaluable_reason_counts` (list of `{count, reason}`), `live_reachable_count`, `live_reachable_complement`, `live_reachable_reason_counts`, `record_kind`, `schema_version` `"1"`, `statement`.
- Row: `{"control_id", "fixture_evaluable": {"reason", "value"}, "live_reachable": {"reason", "value"}}`.
- Phase 34 (`EXPECTED_COUNTS.json`, sha256 `ae2c49c034ae1739...`): fixture 0/21 with reasons `CRITERION_NOT_DEVELOPER_RULED` x17, `EMS_ISSUED_RECORD_ONLY` x1, `OWNER_ISSUED_RECORD_ONLY` x2, `SHAPE_UNKNOWN` x1; live 0/21, `EMS_NOT_APPLICABLE_RULE_ABSENT` x21; extra keys `ruling_record`, `ruled_forks`, `open_forks`, `defined_terms`.
- Post-criteria (`EXPECTED_COUNTS_POST_CRITERIA.json`, sha256 `8c42d50442c14665...`): fixture 16/21 with reasons `FIXTURE_EVALUABLE_UNDER_RULING` x16, `CTRL_033_UNSUPPORTED_BY_DESIGN_RULED` x1, `EMS_ISSUED_RECORD_ONLY` x1, `OWNER_ISSUED_RECORD_ONLY` x2, `SHAPE_UNKNOWN` x1; live 0/21 all `EMS_NOT_APPLICABLE_RULE_ABSENT`; extra keys `criteria_record` (`path, ruling_commit 268fca79..., sha256 91659fae...`), `design_ruling_record` (`ruling_commit 01bd6f17...`, sha256 `b18c3250...`), `phase_34_counts`, `open_items` (`[]`), `transform`.
- **Observed-to-reason mapping the matrix function needs (one function, tested; verified against the pre-registration with 0 differences):** seam regime: result outcome in the evaluated set -> `fixture_evaluable true`, reason `FIXTURE_EVALUABLE_UNDER_RULING`; otherwise reason = the result's single stop code (`rationale.condition_codes[0]`). Package regime: `live_reachable` true only if `EVALUATOR_NOT_INVOKED` is absent from the codes (and source is `EMS_AUTHORITY`); otherwise reason = the code after `EVALUATOR_NOT_INVOKED` (`EMS_NOT_APPLICABLE_RULE_ABSENT`). The vocabulary `FIXTURE_EVALUABLE_UNDER_RULING` is a derivation token that the evaluators never emit, so a mapping function is unavoidable and is the discretion item in CONTEXT.
- Phase 34 comparison note: fixture 0 -> 16 is the expected, non-stopping difference (D37-14). A per-control field-by-field AGREE/DIFFER against Phase 34 is therefore mostly DIFFER (16 rows plus the reason change on 17 rows that become `FIXTURE_EVALUABLE_UNDER_RULING`/other); render it honestly, do not stop on it.

### Evidence references under real authority (flag for the planner)

D37-05 says the package holds "ids and digests of the evidence records it cites". Under real authority all 21 results are refused at applicability, and the probe shows `evidence_citations: []`. Read literally, the package's evidence references are empty arrays for all 21 controls and the cited references appear only in the seam artifact. See Open Questions item 3.

## Q6. Replay and child-process patterns

- Child-process pattern (verified): `subprocess.run([sys.executable, "-m", "<module>", *argv], cwd=REPO_ROOT, capture_output=True, check=False, timeout=600)` and compare raw `completed.stdout` bytes (no `text=True`) with the sealed file (`tests/test_demo1a_run_entrypoint.py:1087-1130`). `sys.executable` is the venv interpreter because pytest was launched from it, which satisfies D37-10's "never bare python". `tests/test_demo1a_run_entrypoint.py:369-372` also runs `-m ... --help`.
- Never write to the real tree from a test: that test needed a `finally` cleanup of `evidence/` (`:1099-1141`). The new tests always pass `--out-dir` under `tmp_path`; the launcher refuses `evidence/` and `generated/`.
- Nondeterminism probe (measured): the Phase 36 wrapper output for the clean case and one mismatch case is identical under `PYTHONHASHSEED` 0, 1 and 12345 (same sha256). `sort_keys=True` plus tuples in the evaluators remove dict/set ordering as a source.
- Sources to rule out, each by a named check: (1) timestamps: none in acquisition output; `recorded_at_utc` comes from fixture records; the package must have no field populated from a clock; (2) run-root or path leakage: no field, no refusal `detail` that interpolates an absolute path may reach a sealed document; the sealed return value's `relative_path` is not in the file; (3) path separators: store fixture-relative paths in POSIX form; (4) line endings: Q4 note; (5) `PACKAGE_ALREADY_SEALED`: replay writes to a second fresh directory; (6) trailing newline: `serialize_record` appends exactly one `\n`.
- The existing demo1a rule `packages_agree_except_volatile` strips three pointers (`demo1a_run_entrypoint.py:300`); D37-09 forbids it. Compare raw bytes and sha256.

## Q7. The slot-naming contract (D37-06)

Verified in `src/hayes_verify/demo3_control_collectors.py:441-460` `_slot_is_bound`: for a **non-supplied** class (repository, platform) the record's `source` must start with `"fixture:"`; take `source[len("fixture:"):]`, split on `/`, lower-case each segment; the set of design slot ids (`_DESIGN_SLOT_IDS`, sorted unique slot ids from `CONTROL_SLOTS`) whose lower-case form is a member of the segments must equal exactly `{slot_id}`. For a **supplied** class (service, organizational, application, EMS) the slot is bound by the class entry's own `slot_id`, not by `source`. The fixture form is `fixture:synthetic/<slot id lower case>/<record id>` (`demo3_fixture_content.py:_plain_record`); the Phase 35 sidecars use `fixture:tests/fixtures/demo2/<dir>/artifact.txt`, which names no design slot and is correctly not checked (supplied classes).

Implementation guidance: the entry computes the same predicate from public `CONTROL_SLOTS` (do not import the private `_DESIGN_SLOT_IDS`/`_slot_is_bound`), refuses the run with a named code (for example `SOURCE_NAMES_NO_SLOT`/`SOURCE_NAMES_SEVERAL_SLOTS`; spelling is discretion) before collection, and a test asserts the entry's predicate agrees with the collector's for every record of the clean case and for planted zero-slot, two-slot and wrong-slot sources, with a disarm leg (neutralise the entry check in memory and show the run is then not refused by the entry while the collector still marks `SLOT_RECORD_MISMATCH`). Do not use a moved module or ImportError as the RED (project pattern, R36-E7).

## Q8. Pins this phase must not break

| Pin | What it enumerates (verified) | New-file action |
|-----|------------------------------|-----------------|
| `tests/test_demo3_seam_isolation.py` | `demo3_*` closures reach no `TEST_ONLY_TOPS`; rglob name sweep; `TEST_ONLY_SEAM` literal only in the evaluators | Automatic for a `demo3_*` entry. Do not spell the marker; do not use the word `tests` as a constant in a `demo3_*` module. Add a closure assertion for the launcher by importing `seam_reach_problems` (additive). |
| `tests/test_demo2_layer_confinement.py` | network sweep over `demo2_*`/`demo3_*`; `PRE_REGISTERED_TOPS` for three modules; two orchestrator byte pins; discovery-token and bare-word sweep over the Phase 35 file list | Automatic for the entry. The `jsonschema`/`referencing` tops reached through the writer helpers are not forbidden. Do not edit the Phase 35 list. |
| `tests/test_demo3_w1_reach.py` | Hayes-EMS-value patterns over `demo2_*.py`, `demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2|demo3/**` | Applies to all new `docs/demo3/` files automatically. |
| `tests/test_demo3_layer_hygiene.py` | fixed 34-file and 9-file lists, docs-wide synthetic sweep | New sibling sweep file for Phase 37 files; never edit the lists. |
| `tests/test_demo3_module_surface.py` | three-module surface | Own surface test for the entry. |
| `tests/test_demo1a_profile_boundaries.py` | outside-glob count 50, name set, routing exemptions 10, no profile consumption around the gate | Q1 table: developer selection and same-commit bump per module; no outcome tokens in new src. |
| `tests/suite_shards.json` + `tests/test_suite_shard_partition.py` | every `test_*.py` under `tests/` listed in exactly one shard; per-shard `collected` summed to `unsharded_collected` and not below the AST floor; `seconds` ceiling 3600 judged on the recorded measurement | Add each new `tests/test_demo3_*.py` row and bump `collected`/`unsharded_collected` in the same commit (36-19 inserted one row, 0 removed). Test helper modules (non `test_` prefix) need no row. |
| Line-length gate `tests/test_lint_line_length_regression.py` | tracked `.py` under `src/` and `tests/`, 100 columns; fixed carve-out sets (single-token lines, accepted debt) pinned exactly | No new line over 100 columns; avoid new over-length single-token lines (a ruff-clean long string literal goes red only in the full suite). Run this one file after lint. |
| Credential sweep `tests/test_aa4_suite_credential_sweep.py` | tracked plus untracked-not-ignored files | New fixtures/goldens must hold no key material; a 64-hex digest is the established norm. Do not use an in-repo `--basetemp` (also denied by the guard). |
| `test_suite_wide_network_capable_imports_are_confined` | `aa4_*` surface only | No action. |
| SEC-23-01 outside-glob tripwire | see `test_demo1a_profile_boundaries.py` row | |
| `tests/test_aa4_run_record_sink.py:127` | `evidence/` must not exist | Nothing is written there; the launcher refuses it. |
| `tests/test_demo1a_reconciliation.py` | pins `.gitignore` (and the last `.gitattributes` edit commit, `:873-875`; also `test_demo1a_phase27_governance.py:268-275`) | **Do not edit `.gitignore` or `.gitattributes`.** Chosen file names are not ignored (checked with `git check-ignore`). |
| `tests/test_demo2_fixture_sweep.py` | census 34 JSON / 2 EMS-class files over all of `tests/fixtures/` | Keep new fixture data outside that tree (Q4). |
| Phase 15 discovery tokens `tests/test_demo0_*.py` | see Q1 table | Run the whole `test_demo0_*` set (background, about 55 min) after the first src module lands. |
| demo1a/demo1b package schemas | sha256 `a83d07fa51b3f00e...`, `376e1d37cdce642e...` (re-verified now) | New named test pins both digests and `git diff --quiet` (SC1); the new schemas are new files. |
| `docs/demo3` records | `EXPECTED_COUNTS.json` `ae2c49c034ae1739...`, `EXPECTED_COUNTS_POST_CRITERIA.json` `8c42d50442c14665...`, `CRITERIA_RULING_RECORD.json` `91659faecbc2c177...`, `PER_CONTROL_DESIGN_RECORD.json` `275c8f5c6bc46acc...`, `DESIGN_RULING_RECORD.json` `b18c3250c5ed63e0...`, `EVALUATOR_OUTPUT.schema.json` `5320c2d82f2c2a43...` (re-verified now) | Existing byte-unchanged tests cover the first two; Phase 37 adds a bindings test (D37-08) that recomputes each digest from the committed file. |

## Q9. Suite placement and timings

- Last measurement (`.planning/phases/36-collectors-evaluators-21-controls/36-SUITE-RUN.md:18-20,66-67`): shard-1 `3639.91s` (59 files), shard-2 `4060.24s` (77), shard-3 `4089.32s` (77); all three over the 3600 s threshold; 11 failures, all known (nine from 33-RESEARCH plus two S13 timeouts). The committed manifest `seconds` (2375.44 / 2321.62 / 2423.84) are the Phase 33 figures and are what `ceiling_problems` reads; the threshold decision stays with the developer and is not settled here.
- Recommendation: place all new `tests/test_demo3_*.py` rows in **shard-1** (shortest at 3640 s) and keep the new modules fast. The child-process replay tests are the expensive part (each spawns the venv interpreter and a local EMS git read); keep them to two children per document and share the clean-fixture run through a module-scoped fixture. Use the project's background-run and explicit-file-list form (`SUITE-SHARD-PROCEDURE.md`): `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`.
- Regression baseline to quote at close: the 11 known failure ids in `36-SUITE-RUN.md:28-45`.

## Architecture Patterns

### System Architecture Diagram

```
 command line: ./.venv/Scripts/python.exe -m hayes_verify.<launcher> --fixture-dir D --out-dir O --ems-repository-root E
                         |
                         v
 launcher (outside demo2_/demo3_ glob; may reach subprocess)
   resolve_control_applicability x21 at CONFIRMED_EMS_PIN  --> 21 records, stamped EMS_AUTHORITY
   refuse out-dir under evidence/ generated/ or a link
                         |  applicability_records (argument)
                         v
 demo3_fixture_run (pure of subprocess/network)  <------ tests: seam records (seam run only)
   load fixture dir -> six provider seams (supplied classes via SuppliedArtifactSeam)
   check every repository/platform `source` names exactly one design slot   [refuse: named code]
   acquire_six_class_evidence -> observation_binding_problems == []         [refuse otherwise]
   collect_every_control -> 21 bundles
   evaluate_every_control(bundles, applicability_records, ruled criteria) -> 21 wrappers
   assemble document: bindings (D37-08) + 21 results + evidence refs (ids, digests) + statement
   kind from stamps: all EMS_AUTHORITY -> package ; all seam -> seam artifact ; mixed -> refuse
   validate against its own closed schema -> serialize_record -> confined atomic write
                         |
                         v
 docs/demo3/<package>.json   docs/demo3/<seam artifact>.json     (goldens, rebuilt by test)
                         |
                         v
 tests builder: pure matrix function over the two committed documents
   -> compare with EXPECTED_COUNTS*.json field by field -> AGREE/DIFFER
   -> docs/demo3/<comparison>.json (+schema, +.md)       difference vs post-criteria: STOP (D37-14)
```

### Recommended structure

```
src/hayes_verify/
  demo3_fixture_run.py            # entry: pure; assemble, validate, serialize, seal
  <launcher>.py                   # -m target; resolves and stamps real applicability
tests/
  demo3_run_fixtures/clean/       # data only; not under tests/fixtures/
  demo3_run_fixtures/mismatch/
  demo3_fixture_run_builder.py    # schemas + goldens + corpus digest (builder pattern)
  demo3_fixture_run_comparison_builder.py   # matrix function, comparison record, schema, .md
  test_demo3_fixture_run_*.py     # e2e, replay, schemas, bindings, slot check, sweeps, matrix, comparison
docs/demo3/
  <package>.json  <package>.schema.json
  <seam artifact>.json  <seam artifact>.schema.json
  <comparison>.json  <comparison>.schema.json  <comparison>.md
```

### Anti-patterns to avoid

- Importing `demo1a_applicability_resolution`, `demo1a_run_entrypoint` or any `demo1a_profile_*` module from a `demo3_*` module (subprocess closure).
- Spelling any outcome token or `CONTROL_OUTCOMES` in a new src module (forces the routing-exemption edit).
- Recording `tmp_path`, a run id or a clock anywhere in a sealed document.
- Deriving the observed matrix from `demo3_support_derivation` or the design rows (D37-13: observation, not derivation).
- Adjusting fixtures or code to make a figure agree (D37-14).
- Schema-weakening REDs by editing the schema file on disk (R36-E7: in memory only).

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Canonical bytes | a second `json.dumps` call | `aa4_run_record_sink.serialize_record` | one canonicalisation shared with all sealed records |
| Confined atomic write | new link/junction logic | certified `_confined_target` + `_atomic_write_bytes` (signature-pinned) | measured Windows reparse and hard-link behavior |
| Closed-schema checks and caps | ad-hoc asserts | `tests/demo3_schema_checks.py` (`open_object_problems`, `cap_problems`, ...) | the D34-03 cap gate |
| Frozen `control_result` definition | retyped schema | `tests/demo3_evaluator_output_builder.frozen_copy_defs` | byte-equal copy of the certified def |
| Supplied-class records | hand-built record dicts | `SuppliedArtifactSeam` | digest recomputation and the disclosure |
| Import-closure analysis | a new AST walker | `test_aa4_launcher_purity.import_closure` (as the sweeps do) | a second copy drifts toward passing |
| Real applicability | any restatement | `resolve_control_applicability` at `CONFIRMED_EMS_PIN` | Hayes never sets an EMS value |

## Common Pitfalls

### Pitfall 1: the "clean" fixture FAILs two controls under the ruled record
**What goes wrong:** the existing Phase 36 content gives 9/5/2/5. **Why:** its 013 and 042 content uses `SYNTHETIC_ONLY_*` strings while the ruled record carries `refs/tags/*` and `checkov`. **Avoid:** author the new content to the ruled values; never copy `CLEAN_CONTENT` bytes. **Warning sign:** a `SYNTHETIC_ONLY_` byte in the fixture, which also trips the docs-wide sweep.

### Pitfall 2: census and outside-glob pins break on innocent additions
A `.json` under `tests/fixtures/` or a src module without a developer-approved pre-registration fails an existing assertion. Both are avoidable or are scheduled stops (Q1, Q4).

### Pitfall 3: private-name and token collisions
A name-shape property (`summary`, `rate`, `generated_*`), a Phase 15 token in a docstring, an outcome token in src, the word `tests` as a constant in a `demo3_*` module, or the marker string literal each fail an existing sweep.

### Pitfall 4: replay hides a path
Interpolating an absolute path into a refusal `detail` that reaches a sealed document makes two directories differ. The replay test must use two different directories, not the same one twice.

### Pitfall 5: piped or foreground long runs
Project memory: background every run over a minute; read pytest's own summary line; check for a second pytest process; the executor watchdog kills 600 s of silence.

### Pitfall 6: a green gate that proves nothing
Per the executor-substitutes-ImportError lesson, every new check needs a named in-memory disarm and restore leg, and the matrix test needs a planted-difference control showing the comparison reports DIFFER.

## Code Examples

```python
# Source: src/hayes_verify/demo3_control_evaluators.py:1053 and tests/demo3_fixture_content.py:build_case
bundles = collectors.collect_every_control(acquisition_output, observed_content)
wrappers = evaluators.evaluate_every_control(bundles, applicability_records, ruled_criteria)
assert len(wrappers) == 21  # in the real entry: a named refusal, never a bare assert (module-surface test bans asserts in demo3 src)
```

```python
# Source: tests/test_demo1a_run_entrypoint.py:1112 (child-process byte comparison pattern)
completed = subprocess.run(
    [sys.executable, "-m", "hayes_verify.<launcher>", "--fixture-dir", str(fixture),
     "--out-dir", str(out_a), "--ems-repository-root", str(EMS_ROOT)],
    cwd=REPO_ROOT, capture_output=True, check=False, timeout=600,
)
# second run: a different empty directory; compare (out_a / name).read_bytes() == (out_b / name).read_bytes()
```

```python
# Source: src/hayes_verify/aa4_run_record_sink.py:101-109
def serialize_record(record: dict) -> str:
    return json.dumps(record, indent=2, sort_keys=True) + "\n"
```

## State of the Art

Not applicable (internal contracts). The only drift: CONTEXT's expected seam split (10/6/5, no FAIL) was measured under the tests-only synthetic regime; the ruled regime on the existing content differs (Q4).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The EMS repository is present at the sibling path on this machine (inferred from tests that never skip on its absence; I did not touch it) | Q1 | the golden rebuild test and the launcher fail; environment, not design |
| A2 | Importing the certified writer's two underscore helpers is acceptable to the developer | Q2 | fallback is a copied writer; larger plan |
| A3 | A new `tests/demo3_run_fixtures/` location raises no other whole-tree sweep (checked the fixture census, line-length, credential, shard partition; did not grep every test for `tests/*` walks) | Q4 | a late red; executor should run the nine pin files after creating it |
| A4 | The acquisition profile may be derived from design-record rows without tripping the profile-consumption sweep | Q1 table | one more existing-assertion edit |
| A5 | CRLF-immune fixture storage (strings inside one JSON manifest) is sufficient on a machine with `autocrlf=true` | Q4 | goldens would still differ on such a machine, as the Phase 34-36 goldens would |
| A6 | `live_reachable` rule "no `EVALUATOR_NOT_INVOKED` code and `EMS_AUTHORITY`" is the right reading of "got past applicability" | Q5 | wrong only for degraded runs, which are out of scope here |

## Open Questions and Developer Stops (RESOLVED)

1. **Module pre-registration (developer selection, required).** Each new non-`demo1a_` src module forces an edit to `assert len(outside) == 50` and the `new_since_phase_23` set in `tests/test_demo1a_profile_boundaries.py:1103-1109`. Precedent: R35-P1 and R36-P2 were developer selections. Ask once at planning: pre-register 2 modules (entry + launcher) as 50 -> 52, bump in the same commit as each module. This is a forced change to an existing assertion, so under D37-17 it is a stop; it is not a loosening of any sweep. If the developer declines any new src module, the only alternative is a tests-only entry, which contradicts D37-02. **RESOLVED by R37-P1** (`37-PLANNING-RULINGS.md`): 2 modules, 50 -> 52.
2. **D37-07 premise is stale.** CR36-W1..W4 are already closed by 36-19 (Q3). Recommend the opening plan be read-only confirmation. Orchestrator decision: accept the confirmation-only plan, or rule otherwise. No forced assertion change is needed either way. **RESOLVED by R37-P2**: read-only confirmation.
3. **D37-05 vs real authority.** Under EMS authority every result is refused at applicability, so a literal "evidence the result cites" is empty for all 21 controls. Options inside D37-05: (a) carry empty citation arrays and let the seam artifact carry cited references; (b) carry per-control acquired record ids and digests from the bundle (`evidence_record_ids`) beside the citations. This is the planner's reading of "evidence references", not a research finding; flag it so it is chosen deliberately and tested. **RESOLVED by R37-P3**: empty citation lists.
4. **Fixture-shaped-to-fit disclosure.** The new clean fixture must match ruled values for 013 and 042 (Q4). Add that to the D37-16 limitation list (a fourth code), or state it in the fixture's README; planner's choice, but it must be pinned by the same named test. **RESOLVED by R37-P4**: a fourth pinned limitation code.
5. **`.gitattributes` cannot be extended** (pinned). Byte goldens depend on a checkout that does not convert line endings; disclose in the comparison record's limitations or the plan's accepted-risk rows. Not a stop unless the developer wants the pin. **RESOLVED, not put to the developer**: `accept` row T-37-69 in 37-07.
6. **Fixture directory name and the 3600 s threshold** remain open (discretion and developer respectively). **RESOLVED for planning**: the directory name is fixed by 37-02; the threshold is CARRIED to the developer (`37-CONTEXT.md` Deferred) and is not settled by any plan.

No finding requires loosening a sweep or editing a certified file. If item 1 is declined, that is a developer stop with no additive route to a src entry.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes (ran scratch scripts) | Python 3.12 (writer docstring measured 3.12.10) | none |
| `jsonschema` / `referencing` | validation | yes (import closures resolved) | in `pyproject` pin | none |
| Local EMS git repository at the sibling path | launcher; real-authority golden rebuild | not probed (guard denies the path) [ASSUMED present] | pin `62a8955dc28d9458cd1167fad314926e057c31fc` | none; the existing Phase 34-36 tests already depend on it |
| `git` | child resolver reads, shard tooling | yes | n/a | none |
| Network | nothing | not needed and not permitted | n/a | n/a |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), run as `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>` (`.planning/config.json` `workflow.test_command`) |
| Config file | `pyproject.toml` (byte-pinned; no edits) ; no `conftest.py` allowed |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_fixture_run_<module>.py` (one module, background if over a minute) |
| Full suite command | the three serial shards of `SUITE-SHARD-PROCEDURE.md` (about 1 h each); never the unsharded run |

### Phase Requirements to Test Map

Names are proposals (discretion); each row is a distinct check the plan must create.

| Req ID | Behavior | Test type | Automated command (file) | File exists? |
|--------|----------|-----------|--------------------------|--------------|
| EVAL-04 / SC1 | named e2e test runs all 21 controls and writes a package valid under the new schema | integration | `test_demo3_fixture_run_end_to_end.py::test_the_entry_runs_all_21_controls_into_a_valid_package` | Wave 0 |
| EVAL-04 / SC1 | demo1a and demo1b package schemas byte-unchanged | unit | `...::test_the_two_certified_package_schemas_are_byte_unchanged` (sha256 `a83d07fa51b3f00e...`, `376e1d37cdce642e...` + `git diff --quiet`) | Wave 0 |
| D37-03 / T-36-48, T-36-89 | package refuses a seam-stamped result; seam artifact refuses a real-stamped one; negative control each way | unit | `...::test_package_schema_refuses_test_only_seam` and `...::test_seam_schema_refuses_ems_authority` | Wave 0 |
| D37-02 | entry refuses mixed or absent stamps; closure of entry and launcher clear the D35-15 and EVAL-03 walks | unit | `...::test_entry_document_kind_follows_the_stamps`, `...::test_launcher_closure_reaches_no_seam_top` | Wave 0 |
| EVAL-04 / SC2, D37-10 | second run in a fresh process reproduces package bytes; same for the seam artifact | integration (child process) | `...::test_a_second_process_run_reproduces_the_package_byte_for_byte`, `...::test_the_seam_artifact_replays_byte_for_byte` | Wave 0 |
| D37-09 | no wall-clock or path field; different directories give identical bytes and sha256 | unit | `...::test_package_carries_no_clock_or_run_root_field` | Wave 0 |
| D37-11 | committed goldens equal a fresh run; Phase 38 cites their sha256 | integration | `...::test_committed_goldens_equal_a_fresh_run` | Wave 0 |
| D37-12 | command refuses `evidence/`, `generated/`, a link, outside root; supplies only real authority | unit | `...::test_out_dir_confinement_refusals` (each with disarm/restore) and `...::test_launcher_accepts_no_applicability_argument` | Wave 0 |
| D37-06 | slot-naming refusal with named code, disarm and restore leg, agreement with the collector predicate | unit | `...::test_source_naming_exactly_one_slot_is_enforced` | Wave 0 |
| D37-08 | bindings recomputed from committed files (design record, criteria record, both ruling commits, EMS pin, corpus digest) and fixture statement const | unit | `...::test_every_binding_digest_is_recomputed_from_the_committed_files` | Wave 0 |
| D37-04 | mismatch fixture reaches FAIL end to end and is outside the counts | integration | `...::test_the_mismatch_fixture_reaches_fail_and_is_not_counted` | Wave 0 |
| EVAL-04 / SC3, D37-13 | matrix derived from the committed documents only; planted difference reported as DIFFER | unit | `...::test_matrix_is_derived_from_the_sealed_documents`, `...::test_a_planted_difference_is_reported` | Wave 0 |
| D37-14 | observed figures equal the post-criteria pre-registration (16/21, 0/21, 21 rows); the Phase 34 difference is reported without stopping | integration | `...::test_observed_matrix_against_both_pre_registrations` | Wave 0 |
| D37-15 | comparison record: closed schema, rebuild equality, `.md` view check, no score or compliance wording sweep | unit | `...::test_comparison_record_*` | Wave 0 |
| D37-16 | limitation list pinned | unit | `...::test_limitation_codes_are_pinned` | Wave 0 |
| Hygiene | new files carry no discovery token, bare word, Hayes EMS value or `SYNTHETIC_ONLY_` byte; new fixture root passes the fixture sweep | unit | `test_demo3_fixture_run_hygiene.py` | Wave 0 |
| Cap gate | every new string field cites `FIELD_LENGTH_MEASUREMENT.json` | unit | `...::test_*_schema_caps_cite_the_measurement` | Wave 0 |
| D37-07 | W1..W4 confirmation | unit | the four named tests in Q3 plus the two full modules | exist (36-19) |

### Sampling Rate
- **Per task commit:** the new module's own test file (about a minute or less, except child-process tests, which are backgrounded) plus lint of only the files edited.
- **Per wave merge:** the new `tests/test_demo3_fixture_run_*.py` set plus `tests/test_demo3_seam_isolation.py`, `test_demo2_layer_confinement.py`, `test_demo3_w1_reach.py`, `test_demo3_layer_hygiene.py`, `test_demo3_module_surface.py`, `test_demo2_fixture_sweep.py`, `test_demo1a_profile_boundaries.py`, `test_suite_shard_partition.py`, `test_lint_line_length_regression.py`.
- **After the first src module and again at close:** every `tests/test_demo0_*.py` (background, about 55 min).
- **Phase gate:** the three shards, compared against the 11 known failure ids.

### Wave 0 Gaps
- [ ] All new `tests/test_demo3_fixture_run_*.py` modules and the two builders listed above.
- [ ] The fixture directories and their sweep.
- [ ] The two src modules, each with its pre-registration bump in the same commit (after the developer selection).
- [ ] Shard rows and `collected` bumps in `tests/suite_shards.json`.
- [ ] Pre-registered ground truth: the orchestrator measures the 21 expected observed rows (and 10/6/0/5 on the corrected clean content) before dispatch; mine are in Q4.

## Security Domain

`security_enforcement` is absent from config, so it is enabled.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no (no credential is read or held) | n/a |
| V3 Session Management | no | n/a |
| V4 Access Control | yes (output confinement; seam unreachable from the live path) | `_confined_target`, `evidence/`/`generated/` refusal, EVAL-03 sweeps |
| V5 Input Validation | yes (fixture directory content, `source` strings, applicability stamps) | closed schemas via `Draft202012Validator`; the slot-naming check; refuse-before-write |
| V6 Cryptography | yes (digests only) | `hashlib.sha256`; never hand-roll |
| V8/V12 Files and resources | yes (atomic confined write, no overwrite) | certified atomic hard-link publish |

### Known Threat Patterns

| Pattern | STRIDE | Standard Mitigation (each must be a named check in the plan) |
|---------|--------|----------------------|
| Seam-stamped result sealed as a package (T-36-48, T-36-89) | Spoofing/Tampering | `live_result`-based package schema; `test_package_schema_refuses_test_only_seam` with negative control |
| Seam reachable from the live path | Elevation | `test_demo3_seam_isolation.py` walks plus the new launcher closure test |
| Output written under `evidence/` or `generated/` or outside root | Tampering | entry/launcher refusal tests with disarm legs |
| Path or clock leaking into a sealed document | Information disclosure / replay drift | `test_package_carries_no_clock_or_run_root_field`, replay tests |
| Slot spoofing through `source` (T-36-115) | Spoofing | `test_source_naming_exactly_one_slot_is_enforced` |
| Out-of-sample or opaque supplied bytes persisted (36-17, D37-05) | Information disclosure | schema has no field for bundles or raw observations; a test asserts the package key set |
| Aggregate score or compliance claim | Repudiation / misleading output | `NAME_SHAPE` check plus a wording sweep on the new `.json`/`.md`/schemas |
| Digest drift unnoticed | Tampering | bindings test recomputing every digest from committed files |

Every `mitigate` row in the plan must name one of the tests above (or its renamed equivalent) and the task that creates it, per CLAUDE.md.

## Sources

### Primary (HIGH confidence): this repository, read in this session
- `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_seam_isolation.py`, `tests/test_aa4_launcher_purity.py:104-141`, `tests/test_aa4_suite_offline.py:311-600`
- `src/hayes_verify/demo1a_assessment_package_writer.py`, `demo1a_contracts.py:503-530`, `aa4_run_record_sink.py:101-116`, `demo1a_applicability_resolution.py:911-1074`, `demo2_evidence_acquisition.py:997-1105`, `demo3_control_collectors.py:441-460,760-793`, `demo3_control_evaluators.py:74-90,1046-1075`
- `tests/demo3_fixture_content.py`, `demo2_fixture_corpus.py`, `demo3_synthetic_criteria.py`, `demo3_applicability_seam.py`, `demo3_criteria_builder.py`, `demo3_evaluator_output_builder.py`, `demo3_schema_checks.py`, `demo3_post_criteria_builder.py`, `demo3_w1_builder.py`, `demo3_design_gate.py:287-297`
- `tests/test_demo1a_profile_boundaries.py:563-642,1023-1109`, `test_demo2_fixture_sweep.py`, `test_demo3_layer_hygiene.py`, `test_demo3_module_surface.py`, `test_demo3_w1_reach.py`, `test_demo3_ruled_criteria_regime.py`, `test_suite_shard_partition.py`, `test_demo1a_run_entrypoint.py:1087-1141`
- `docs/demo3/*.json` (loaded and hashed), `.planning/phases/36-collectors-evaluators-21-controls/{36-REVIEW,36-19-SUMMARY,36-14-SUMMARY,36-17-SUMMARY,36-SUITE-RUN,36-VERIFICATION}.md`, `.planning/suite-runtime/SUITE-DURATIONS-RECORD.md`
- Scratch measurements (venv interpreter, read-only): import closures of nine modules; 21-wrapper dumps under synthetic and ruled criteria; the corrected-content run; `PYTHONHASHSEED` 0/1/12345 identity.

### Secondary / Tertiary
None. No external source was needed.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new and every component read in source.
- Architecture (Q1, Q2): HIGH for the sweeps and closures (measured with the project's own analyser); MEDIUM for the claim that two modules is the right count (planning judgment).
- Pitfalls: HIGH for the census, outside-glob, name-shape and clean-fixture findings (each reproduced or read at file:line).

**Research date:** 2026-10-08
**Valid until:** until any of `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo2_fixture_sweep.py`, `tests/suite_shards.json` or `src/hayes_verify/demo3_*` changes (about 30 days otherwise).
