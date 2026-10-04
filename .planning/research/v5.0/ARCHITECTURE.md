# Architecture Patterns -- v5.0 DEMO-2+3 integration

**Domain:** fail-closed governed repository-assurance engine (brownfield Python; not a web app)
**Researched:** 2026-10-03
**Confidence:** HIGH on existing seams, pins and the evaluator/record shape (read from source and
schemas); MEDIUM on the new-component design (derived from this codebase's own patterns); MEDIUM-LOW
on suite shard timings (no per-file durations were measured; no pytest was run, per the brief).

Read-only. No pytest, no network, nothing under `../ems`.

---

## 1. Findings that shape everything else

1. **The evaluators judge nothing about content today.** All 21 `evaluator_ems_ctrl_NNN` are one-line
   delegations to `_evidence_quality_codes` (`demo1a_control_evaluators.py:413-493`). A clean bundle
   does not PASS; it emits `UNSUPPORTED` under `EVALUATION_CRITERION_UNDECLARED`. `_control_result_of`
   hard-codes `outcome = STOP_OUTCOME`. Making a control "machine-evaluable" therefore needs (a) a
   declared per-control criterion, and (b) a way for the evaluator to see evidence *content*.
2. **The frozen `$defs/evidence_record` has six fields and no content** (id, class, source,
   acquisition_method, recorded_at_utc, content_sha256). `build_repository_evidence_record` hashes
   the blob bytes and discards them. So an evaluator can see only that a path existed and its hash.
   "Artifact presence" is the ceiling of the current design, and the milestone rule says presence is
   never effectiveness. Content must travel **beside** the record (the D24-10 precedent for
   `commit_sha`), never inside it.
3. **Both orchestrators hard-bound to two classes.** `ACQUIRED_EVIDENCE_SOURCE_CLASSES` is a
   two-member tuple in both `demo1a_evidence_acquisition.py:118` and
   `demo1b_evidence_acquisition.py:106`, and the result shape is a pinned fourteen-key dict. The four
   remaining controls (030 SERVICE, 052 ORGANIZATIONAL, 062 APPLICATION, 075 EMS) are deliberately
   routed through `outcome_when_authority_absent` with no refusal code. The profile maps classes
   1:1 for all 21: 15 repository, 2 platform, one each for the other four
   (measured from `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`).
4. **Applicability is the real gate on evaluators.** `evaluate_control` reaches a control's evaluator
   only when the record is `APPLICABLE` / `RESOLVED_APPLICABLE` (D25-05). With the EMS authority
   publishing zero `not_applicable_rule` entries (W1, `EMS_NOT_APPLICABLE_RULE_ABSENT`), a real run
   resolves 21/21 UNSUPPORTED regardless of any evaluator work. **v5.0 can prove evaluator wiring only
   under synthetic resolved-applicable fixtures** (the Hayes-declared hypothetical
   `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`), and every artifact must say so. A closing
   run request must state that a real run is still expected to yield 21/21 UNSUPPORTED unless EMS acts.
5. **Two parallel stacks already exist:** `demo1a_*` (fixture, certified) and `demo1b_*` (live,
   transport proven offline, authorization consumed/expired). The codebase's established way to
   diverge is "reproduce by pattern, never import" (`demo1b_evidence_acquisition.py` docstring), each
   module with an import-closure allowlist test. v5.0 should extend that pattern, not edit either
   stack.

## 2. Recommended architecture

Add a third, additive layer; leave demo1a/demo1b byte-stable.

```
 profile (approved, unchanged) ----------------------------------------------+
 NEW per-control evidence proposals (Hayes record, not EMS) -> criteria       |
                                                                              v
 target contract --> target resolver (demo1a / demo1b, unchanged)
        |
        v
 NEW demo2_* acquisition (six-class, pattern-copied orchestrator, pure)
   seams (zero-arg Protocols, all bound at __init__):
     repository (reuse demo1a/demo1b providers, unchanged)
     platform   (reuse, unchanged)
     NEW service / organizational / application / ems providers
        |  records (six-key, frozen)   +   NEW observations beside the records
        v
 NEW demo3_* collectors (bundle = records + observations, per-control not per-class)
        |
 existing demo1a_applicability_resolution (unchanged) --> applicability records
        v
 NEW demo3_* evaluators: criterion engine, PASS/FAIL/UNSUPPORTED/HUMAN_REVIEW per declared criterion
        v
 existing package writer / schema family (NEW sibling schema for any widened shape)
```

### New versus modified

| Component | Status | Notes |
|---|---|---|
| `docs/demo3/` per-control evidence proposal record + new schema | NEW | Hayes proposals; one row per control: evidence required, source class, criterion or recorded unsupported reason. Sibling of the profile, never an edit of it. |
| `demo2_evidence_acquisition.py` | NEW | Pattern copy of the orchestrator; `ACQUIRED_EVIDENCE_SOURCE_CLASSES` = all six; same first-match chain; accepts both the `fixture:` and `live_github_api:` markers plus new markers for the four classes. Pure; allowlist test. |
| Four providers (`demo2_service_..`, `_organizational_..`, `_application_..`, `_ems_..`) | NEW | Each a zero-argument `__call__ -> dict` source class mirroring `RepositoryEvidenceSource` / `PlatformEvidenceSource`; digest recomputed from bytes read; committed recorded fixtures only. |
| Observation extractors (pure, per class) | NEW | Run where the bytes are, emit `observations[evidence_record_id] = {digest, facts}`; digest binding is checked downstream so a fact cannot be detached from its record. |
| `demo3_control_collectors.py` | NEW | Per-control (not per-class) bundle; resolves the "records associate by class" limit stated in `demo1a_control_collectors.py`. Reuses nothing by import except the allowed seam. |
| `demo3_control_evaluators.py` + criterion table | NEW | 21 evaluators bound to declared criteria; unchanged applicability gate semantics (re-implemented by pattern or invoked from demo1a, see 5). |
| `demo2_run_entrypoint` / run-request builder | NEW | Fixture entry first; the run-request is a document + builder, not a runnable credential path. |
| W1 request record to EMS | NEW doc | Filed as a new `EMSREQ-*` entry; see 4. Do not rewrite `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (read by `test_demo1a_phase28_governance`, `test_demo1a_certification_gate_record`). |
| Suite shard manifest + shard-partition test | NEW | Section 6. |
| `tests/test_demo1a_profile_boundaries.py` | MODIFIED (additive) | Routing/outside-glob exemptions for new outcome-assigning modules, as Phase 30 did (`_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`). Additive rows only; no test function may disappear (T-27-21 check). |
| `tests/test_demo1b_phase30_governance.py` allowlist rows | UNCHANGED | Only touched if a demo1b module's imports change; avoid by not editing demo1b modules. |
| demo1b live transport (`demo1b_github_transport`, live providers) | REUSED unchanged | A live run request names these; the four new classes have no live transport in v5.0 (fixtures only), so the request must say which classes a live run could actually reach. |

## 3. Data flow changes

- **Records stay six-field and frozen.** New: an `observations` mapping beside them, keyed by
  `evidence_record_id`, each entry carrying the digest it was extracted from. A new test recomputes
  that digest from the fixture bytes and refuses a mismatch. Never put facts in `$defs/evidence_record`.
- **Bundle granularity changes** from per-class (identical record tuples for sibling controls) to
  per-control: the proposal table names which evidence ids/observations answer which control.
- **Outcomes become reachable.** Today `control_result.outcome` is always `STOP_OUTCOME`. The
  `control_result` outcome enum is already six-valued in the shared defs, so PASS/FAIL need no enum
  widening, but a new rule is required for what a clean bundle means; `EVALUATION_CRITERION_UNDECLARED`
  remains the fallback for any control with no declared criterion (the recorded unsupported reason).
- **Unresolved routing is unchanged and must stay so.** UNRESOLVED applicability -> existing
  `AUTHORITY_ABSENT_REASONS` -> profile `when_authority_absent` (UNSUPPORTED for all 21). v5.0 adds no
  new route and no override; the measured supported count is computed from fixture runs with
  explicitly synthetic applicability and reported as such, never as "21 evaluable against EMS".
- **Acquisition result shape:** do not add keys to the pinned fourteen-key dict in demo1a/demo1b.
  The demo2 orchestrator has its own shape (pattern copy), with a test pinning it.
- **Package shape:** a package carrying observations or the four new markers cannot validate against
  `demo1a_assessment_package.schema.json` (`^fixture:` pin) or `demo1b_live_assessment_package.schema.json`
  (`^live_github_api:`). Create a **third sibling schema** (as Phase 29 did) rather than editing either.

## 4. Per-control evidence mapping and unresolved applicability

- Mapping is a Hayes **proposal** with an explicit authority label ("proposed by Hayes; EMS has not
  ruled"). Test that every one of the 21 profile ids has exactly one row (cardinality from the profile
  read through the Phase 23 gate, not a retyped literal -- the `CONTROL_BINDINGS` pattern), and that each
  row carries either a criterion or a recorded unsupported reason, with the final supported count
  derived by a test, not typed.
- A criterion must be about the observed fact, not compliance. Existing text: "artifact presence is
  never treated as effectiveness". Name an enforcing test per criterion kind that fails when a
  presence-only rule is labelled PASS-as-effective.
- W1 request: new entry in a new file (e.g. `docs/demo3/`), citing the eight
  `archive_classification_prerequisites` fields and the Hayes-side `additionalProperties: false`
  contract fact already recorded. Hayes files, never sets. A test asserts no Hayes artifact sets
  `not_applicable_rule` or `default_applicability_result`, and that the 21 records remain unresolved.
- The `target_classification` input stays `None` for external targets; do not populate it (the target
  contract schema cannot carry it, ruled closed D22-07/D23-20).

## 5. Pinned or certified -- do NOT touch

| Artifact | Why |
|---|---|
| `src/hayes_verify/demo1a_contracts.py`, `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`, `demo1a_run_entrypoint.py` | Cited by blob in `docs/demo1a/DEMO_1A_CERTIFICATION.json` (`git_blob`); certified replay depends on them. |
| `docs/demo1a/DEMO_1A_CERTIFICATION.{json,md}`, `DEMO_1A_CERTIFYING_MEASUREMENT.json`, `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.*`, `DEMO_1_ACCEPTANCE_*` | Certification records, digests/blobs pinned. |
| `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` and the Phase 23 gate path | Developer-approved; consumed through the approval gate. Per-control mapping goes in a new sibling file. |
| `src/hayes_verify/demo1a_evidence_acquisition.py`, `demo1b_evidence_acquisition.py` | Fourteen-key result shape, two-class constant, per-module import-closure rows in `test_demo1a_evidence_acquisition.py` and `test_demo1b_phase30_governance.py`. Pattern-copy instead. |
| `schemas/demo1a_*.json`, `schemas/demo1b_live_*.json`, `demo1a_contract_defs.schema.json` | Certified contracts; `source` patterns are the fixture/live separation (T-21-24). Add new sibling schemas. |
| `.gitignore` | Pinned in `MODIFIED_PATHS` of `tests/test_demo1a_reconciliation.py`; failure only appears in the full suite (project memory). Also copied by `test_demo1a_golden_package_sweep_coverage`. Evidence under `evidence/` is already ignored. |
| `pyproject.toml` | `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` and `test_pytest_configuration_is_unmodified...`. Shards must be a runner mechanism, not config (also: no `conftest.py`, no `addopts` change; `addopts` is already `--basetemp=.pytest-temp`). |
| `.gitattributes`; DEMO-0 artifacts under `generated/demo`, `docs/demo` | Byte-unchanged checks since v3.0 (phase 27 governance, `test_demo1a_demo0_byte_unchanged`). No untracked file may appear under those dirs. |
| Every existing test function | `test_no_test_function_present_at_the_phase_start_is_missing_at_head`: edits must be additive. |
| `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` | Read by certification and phase 28 governance tests; file the W1 request elsewhere. |
| `tests/aa4_suite_netblock.py` | Reused as-is: every shard command keeps `-p tests.aa4_suite_netblock`. New provider tests must pass under the block (it blocks 7 socket entry points; subprocess and `listen/accept` are not covered, so keep a separate import-confinement test). |

## 6. Cross-cutting test constraints new modules must satisfy

- Each new module needs an import-closure allowlist test and a "does not import its providers" test
  (the demo1a/demo1b pattern) plus a zero-argument-seam signature test; each mitigation row in a plan
  names a real test (CLAUDE.md).
- **Banned discovery tokens (Phase 15, D24-01):** the gathering verb for control evaluation,
  `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`,
  `live_evaluat` must not appear in new `src/hayes_verify` modules, or `demo0_component_discovery`
  silently reclassifies an AUTH-04 component. Run all `tests/test_demo0_*.py` after adding a module.
- Modules that assign an outcome need routing-exemption rows in `test_demo1a_profile_boundaries.py`
  with a test that earns them.
- Name new test modules `test_demo2_*` / `test_demo3_*`, not `test_demo1a_*`, to stay out of the
  `test_demo1a_phase_governance` bare-python sweep glob; still never write a bare `python` in them.
- New text files with long lines: `test_lint_line_length_regression` pins the exact E501 carve-out set;
  run it after any lint pass.
- Synthetic fixtures must contain real-shaped values (Phase 32 lesson: 31-char cap vs 33-36 real).

## 7. Suite-runtime phase: deterministic split

**Constraints measured from the tree.** 185 `tests/*.py` files; pytest config and `pyproject.toml` are
pinned (no markers, no `addopts`, no `conftest.py`, no xdist); `addopts` carries a fixed
`--basetemp=.pytest-temp`, which the guard hook forbids overriding and which collides across concurrent
pytest runs (project memory). So: **sequential shards, selected by explicit file lists on the command
line, each with `-p tests.aa4_suite_netblock`.** Parallelism is not available and is not needed to
fit a 2-hour limit if each shard is background-run.

**Design.**
1. A committed shard manifest (JSON, outside `tests/test_*.py` so it is not itself collected) assigns
   every `tests/test_*.py` file to exactly one named shard. Assignment is explicit, not hash- or
   alphabet-derived, so it is reviewable and stable under additions; a hash rule would silently
   reshuffle on every added file.
2. A new test (`test_suite_shards_partition_the_tests_directory`-shaped) asserts: manifest files
   exist; union equals `sorted(tests.glob("test_*.py"))`; shards are pairwise disjoint; no file is
   unassigned. This is the enforcing check that adding a test file without assigning it fails the
   suite -- the failure mode that would otherwise silently drop coverage. Add its negative control
   (an injected unassigned file is reported).
3. A count contract: `./.venv/Scripts/python.exe -m pytest --collect-only -q` per shard, with the
   shard counts required to sum to the whole-suite collected count. Record both in the manifest and
   test them against a fresh collect-only (collection runs no tests; cheap). Pinned populations
   (reconciliation 289/282/7, group counts) are data inside tests, not test-count dependent, so file
   sharding cannot change them.
4. A thin runner script prints the exact per-shard commands (it must emit `./.venv/Scripts/python.exe`,
   never bare `python`; the guard hook denies it). Run each with `run_in_background`; never two at once.

**Why file-level sharding is safe for the pinned and walker tests.** The governance sweeps
(`test_demo1a_phase_governance`, `test_demo0_phase_governance`,
`test_governance_coverage_phase_seven_security`, `test_aa4_suite_coverage`, credential sweep, lint
tests) read files from disk via `glob`/`git ls-tree`, not from the set of collected tests, so running
a subset does not change what they scan. They stay green or red identically per shard. Two
interaction hazards to design around:
- **Whole-repo walkers see leftover state.** In-repo basetemp leftovers broke walkers (a dangling
  junction in `.pytest-temp` failed six gap-matrix tests, Ph 31). Shards share `.pytest-temp`, so the
  runner should check for strays between shards and keep walker tests in a shard that runs first or
  last by manifest, not interleaved. Verify `.pytest-temp/` is ignored (it is, `.gitignore`) -- but
  do not edit `.gitignore`.
- **Cross-file imports** (`from test_demo0_phase_governance import ...` in phase 26/27 governance)
  resolve by module path, not by co-running, so the importer and importee need not share a shard.

**Candidate shard boundaries (unmeasured; the phase must measure).** Group by cost class, not
alphabet: (a) git-subprocess-heavy governance (`test_demo1a_phase2x_governance`, `test_demo0_*`; the
DEMO-0 regression alone took ~609 s), (b) pipeline/entry/replay (`test_demo1a_run_entrypoint`,
`test_demo1b_run`, certification replay), (c) legacy AA4 + portfolio/stream/family suites, (d) schema,
unit and pure-module tests. Obtain durations with one `--durations=0` background run of the current
full suite (about 1h54m, still inside the limit) before assigning, then balance toward ~25-40 min per
shard with headroom as v5.0 adds tests. Confidence on boundaries: LOW until measured.

**Governance of the split itself.** Recording the contract is a written record (manifest + test +
timing table); no production behaviour changes. The final milestone gate should still run every shard
and require all green, with the summed passed-count compared to the collect-only total.

## 8. Suggested build order

1. **Suite-runtime maintenance** (Section 7). Zero `src/` change. Must come first so every later phase
   can run the governed suite; its shard-partition test then guards all later test additions.
2. **Per-control evidence design (documents + schema only).** Proposal record, its schema, W1 request
   record, cardinality/derivation tests. No code depends on it yet; later phases consume it. This is the
   place for the developer checkpoint on proposals if one is wanted -- an agent may prepare, not rule.
3. **Contracts: observations channel and sibling package schema.** Decide the beside-the-record shape,
   digest binding, new source markers, third package schema, with negative controls. Must precede any
   provider or evaluator so they test against a final shape (the v4.1 step-2 lesson).
4. **Acquisition for the four classes** (service, organizational, application, EMS) plus the six-class
   `demo2` orchestrator and fixture corpora. The four providers are independent of each other and can be
   planned in parallel inside the phase; the orchestrator depends on all four seams' envelope shape.
5. **Per-control collectors and the evaluator criterion engine for the 21**, with the synthetic
   resolved-applicable fixture runs and the derived supported count. Depends on 2, 3, 4. Highest risk
   (mutation-kill and refusal-path review; project memory: verifier alone cannot settle refusals; expect
   several review rounds; subset test runs can hide mutation-kill regressions, so shard-complete runs).
6. **Fixture end-to-end entry and replay** (determinism, package validation under the new schema,
   unresolved routing proof that real-authority applicability still gives 21/21 UNSUPPORTED).
7. **Closing blocking gate + prepared run-authorization request.** Request document and a Scope
   amendment *draft* only; `checkpoint:human-verify`, never auto-approved, never agent-ruled. States the
   expected W1 outcome, which classes any live transport could reach (the four new classes have none),
   and the credential boundary (developer holds it).

**Dependency notes.** 3 before 4 and 5; 2 before 5; 4 before 6; the W1 request has no code dependency
and can ride with 2. Research flags: phase 3 (observation channel design) and phase 5 (criteria per
control) need deeper phase-level research; phase 1 needs measured timings; phases 4 and 6 follow
existing patterns.

## 9. Anti-patterns to avoid

- **Editing the profile or either orchestrator to add a class.** Breaks certified blobs, pinned shapes
  and allowlist rows; pattern-copy to `demo2_*`.
- **Treating presence as effectiveness.** Content-free records plus a PASS rule is the exact failure
  the milestone forbids.
- **Letting a synthetic resolved-applicable run be reported as capability.** Label it fixture-only; the
  real-authority result is 21/21 UNSUPPORTED.
- **Hash- or alphabet-based sharding.** Reshuffles silently; use an explicit manifest with a partition test.
- **Concurrent shard runs** (basetemp collision) or a bare `python` in the runner.
- **Citing RESEARCH/doc line numbers inside plan tasks** that later edits shift; keep doc edits line-neutral.

## 10. Open questions for phase-level research

- How content-bearing can the four new classes be on fixtures, given no live source exists for them?
  The honest answer may be that several remain "recorded unsupported reason".
- Whether the criterion engine should be shared by pattern with the existing `_evidence_quality_codes`
  chain (keeping its precedence) or sit beside it.
- Per-file durations (Section 7) and which shards the walker tests belong in.
- Whether any existing test pins the set of modules under `src/hayes_verify` (not found; verify by
  running the governance and `test_demo0_*` tests after the first new module).

## Sources

- `src/hayes_verify/demo1a_control_evaluators.py`, `demo1a_control_collectors.py`,
  `demo1a_evidence_acquisition.py`, `demo1b_evidence_acquisition.py`,
  `demo1a_repository_evidence_provider.py`, `demo1a_run_entrypoint.py` (module docstrings and signatures)
- `schemas/demo1a_assessment_package.schema.json`, `schemas/demo1b_live_assessment_package.schema.json`
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (class per control, measured)
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` (src blob citations)
- `tests/test_demo1a_phase27_governance.py`, `tests/test_demo1a_reconciliation.py`,
  `tests/test_aa4_suite_lint.py`, `tests/aa4_suite_netblock.py`, `pyproject.toml`
- `.planning/research/v4.1/ARCHITECTURE.md`, `.planning/v5.0-MILESTONE-START-RULINGS.md`, `CLAUDE.md`
- Project memory (suite runtime, basetemp, .gitignore pin, token collision, plan-checker sampling)
