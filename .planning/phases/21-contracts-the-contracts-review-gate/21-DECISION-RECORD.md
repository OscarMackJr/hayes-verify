# Phase 21 -- Contracts Decision Record (CONTRACT-04)

**What this is.** Seven decision items behind the three DEMO-1A contracts (`21-01`..`21-04`): the
EMS commit pin, the fixture source marker, the volatile-field allowlist, the golden and ignored
package locations with their sweep coverage, the frozen Wave 2D `contracts/` bundle reference,
origin/main reuse for the contracts, and the canonical JSON form. This record **proposes and
chooses nothing**. Every recommendation below is the agent's own judgment, prepared for the
developer's review -- never a developer ruling, never an approval, never a default.

The three contracts (`schemas/demo1a_target_contract.schema.json`,
`schemas/demo1a_supported_control_profile.schema.json`,
`schemas/demo1a_assessment_package.schema.json`) were drafted against the recommendations named
below (D21-13). If the developer's ruling at the `21-08` blocking checkpoint picks a different
alternative for any item, D21-11 governs: an in-phase gap-closure plan revises only the affected
parts, and a new checkpoint asks about exactly those parts. Approved parts stay approved and are
not re-asked.

**Rulings live only in `21-CHECKPOINT-CONTRACTS-REVIEW.md`.** Every item's `### Ruling` section
below is a pointer to that file, never a recorded decision. This record contains no developer
ruling, no approval and no default -- an unruled item is the correct, honest state of every row
here until the checkpoint is performed.

## D1 — EMS commit pin

**Decision ids:** D21-14

### Alternatives

- **A1:** pin the re-measured `../ems` HEAD commit (committed objects only)
- **A2:** request a tagged release from EMS governance and pin nothing until it exists

**Excluded, not offered:** EMS working-tree state and candidate records. Neither supplies the
exact, reproducible commit identity a pin requires, and start ruling Q12 requires the pin to be
re-measured and developer-confirmed, never taken from an uncommitted state.

### Measured facts

- `../ems` HEAD, re-measured at execution time: `62a8955dc28d9458cd1167fad314926e057c31fc` [measured: `git -C ../ems rev-parse HEAD`, 2026-09-17]
- `../ems` branch: `feature/ems-aa3-archive-applicability-authority` [measured: `git -C ../ems rev-parse --abbrev-ref HEAD`, 2026-09-17]
- `../ems` carries no exact tag at this HEAD; the command exits non-zero with a "no tag exactly matches" message [measured: `git -C ../ems describe --tags --exact-match HEAD`, 2026-09-17]
- `../ems` commit date at this HEAD: `2026-08-17T11:25:14-04:00` [measured: `git -C ../ems log -1 --format=%cI HEAD`, 2026-09-17]
- `../ems` dirty-path count at execution time: 116, from a read-only, lock-free status read that writes nothing to `../ems` [measured: `git --no-optional-locks -C ../ems status --porcelain`, 2026-09-17]
- Every figure above is unchanged from the context-only figures recorded at discussion time -- same HEAD, same branch, no exact tag either time, same 116 dirty paths -- so nothing in `../ems` moved between discussion time and this execution [measured: comparison against 21-07-PLAN.md's own "Context-only figures" paragraph and 21-CONTEXT.md's D21-14, 2026-09-17]
- Only committed objects at the pinned commit would ever be read by any DEMO-1A code consuming this pin; no DEMO-1A module reads `../ems`'s working tree or its untracked candidate `new_repository_onboarding_*_authority.json` files [cited: .planning/research/SUMMARY.md:77]

### Agent recommendation

**Recommended alternative:** A1 — pin `../ems` HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`

This is the agent's own recommendation, not a developer ruling. A1 is proposed because a Git
commit is immutable and already exists at the measured, re-confirmed HEAD above; A2 has no commit
to pin today, so choosing it would leave DEMO-1A's authority source undetermined rather than
merely deferred. The developer decides at the `21-08` checkpoint.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D1. Not recorded here.

## D2 — Fixture source marker

**Decision ids:** CONTRACT-04 (fixture-marker item; ACQUIRE-03 precedent)

### Alternatives

- **A1:** reuse `aa4_fixture_evidence_provider.FIXTURE_SOURCE_PREFIX` (`fixture:`) as the required prefix of `evidence_record.source`
- **A2:** a separate closed `source_marker` field beside a free `source` string

### Measured facts

- `FIXTURE_SOURCE_PREFIX = "fixture:"` is defined once, at `aa4_fixture_evidence_provider.py:57` [cited: src/hayes_verify/aa4_fixture_evidence_provider.py:57]
- Repository-wide usage today: the constant is defined and used in `aa4_fixture_evidence_provider.py`, redefined privately as `_FIXTURE_SOURCE_PREFIX` and checked in `aa4_real_evidence.py`, and referenced from three test files (`test_aa4_fixture_evidence_provider.py`, `test_aa4_real_evidence.py`) -- eight hits total, no third spelling anywhere [measured: `git grep -n FIXTURE_SOURCE_PREFIX -- src tests`, 2026-09-17]
- `21-03`'s `evidence_record.source` pattern already requires the `fixture:` prefix: `^fixture:[^ \t\r\n]+$` [cited: schemas/demo1a_assessment_package.schema.json:171]
- The named test enforcing it today: `tests/test_demo1a_assessment_package_schema.py::test_an_evidence_record_without_the_fixture_source_marker_is_rejected` [cited: tests/test_demo1a_assessment_package_schema.py:240]
- A2 would require changing the already-shipped `21-03` schema (adding a new closed field, keeping `additionalProperties: false` intact at that level), which needs a D21-11 gap-closure review since `21-03` is already committed against A1's shape [measured: schema inspection, 2026-09-17]
- ACQUIRE-03 (Phase 24) requires that "a package containing unmarked evidence is refused" [cited: .planning/REQUIREMENTS.md:171-173]

### Agent recommendation

**Recommended alternative:** A1 — reuse `FIXTURE_SOURCE_PREFIX` (`fixture:`)

This is the agent's own recommendation, not a developer ruling. A1 is already the shipped
precedent, already enforced by `21-03`'s schema and its named negative control, and needs no new
field. A2 would duplicate the same fact in two places (a free `source` string plus a separate
marker field) for no measured benefit over the single-prefix form. The developer decides at the
`21-08` checkpoint; if the ruling picks A2, D21-11 governs the schema revision.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D2. Not recorded here.

## D3 — Volatile-field allowlist

**Decision ids:** start ruling Q10, CONTRACT-04

### Alternatives

- **A1:** an exact RFC 6901 pointer set -- `/run_manifest/run_id`, `/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc` -- stripped with raise-on-unresolved (the `demo0_summary.strip_volatile_fields` precedent)
- **A2:** regex masking of rendered text (the `demo0_report.mask_volatile_claims` precedent)
- **A3:** no volatile fields at all -- derive `run_id` from input digests and record no wall-clock times

### Measured facts

- Each of A1's three proposed pointers resolves in the committed valid fixture: `/run_manifest/run_id` -> `RUN-20260917T000000Z-0a1b2c3d`, `/run_manifest/started_at_utc` -> `2026-09-17T00:00:00Z`, `/run_manifest/finished_at_utc` -> `2026-09-17T00:00:01Z` [measured: bound-interpreter one-liner walking the three pointers over tests/fixtures/demo1a/contracts/assessment_package.valid.json, 2026-09-17]
- `strip_volatile_fields` raises `Demo0SummaryInvalidError` on an unresolved pointer rather than silently no-oping on a stale allowlist entry [cited: src/hayes_verify/demo0_summary.py:1589-1601]
- `mask_volatile_claims` operates on rendered report text, replacing a claim's printed value with the literal `<volatile>`, never the underlying JSON -- DEMO-1A's assessment packages have no such rendered-report step today [cited: src/hayes_verify/demo0_report.py:406-422]
- `evidence_records[*].recorded_at_utc` in the same fixture is a fixture-authored constant (`2026-09-17T00:00:00Z` on both records), not a build-time stamp, so it is not proposed as volatile here [measured: fixture inspection over tests/fixtures/demo1a/contracts/assessment_package.valid.json, 2026-09-17]
- The actual two-run byte-comparison replay test is PACKAGE-03's, Phase 26 -- this item only proposes the allowlist shape that test will consume [cited: .planning/REQUIREMENTS.md:195-196]
- A3 (no volatile fields at all) would make the allowlist the empty set, which start ruling Q10's own requirement -- "an exactly pinned, **non-vacuous** volatile allowlist" -- rules out directly [cited: .planning/phases/21-contracts-the-contracts-review-gate/21-RESEARCH.md "Already decided, not re-opened" bullet on replay/Q10]

### Agent recommendation

**Recommended alternative:** A1 — the three-pointer RFC 6901 allowlist, raise-on-unresolved

This is the agent's own recommendation, not a developer ruling. A1 reuses the shipped, tested
`strip_volatile_fields` shape and its three pointers are measured above to resolve in the
committed fixture; A2 operates on rendered text that DEMO-1A packages do not produce; A3 is
excluded outright by Q10's own non-vacuous requirement. The developer decides at the `21-08`
checkpoint.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D3. Not recorded here.

## D4 — Golden and ignored package locations, with sweep coverage

**Decision ids:** D21-16, D21-16a

### Alternatives

- **A1:** golden `tests/fixtures/demo1a/golden/<scenario>/package.json` tracked, run output `evidence/demo1a_runs/` ignored
- **A2:** golden `docs/demo1a/golden/`, run output `generated/demo1a/`

### Measured facts

- `git check-ignore -v` re-run now over all four candidate paths: `tests/fixtures/demo1a/golden/x.json` is not ignored (exit 1, no output); `evidence/demo1a_runs/x.json` is ignored, matched by `.gitignore:12` (`evidence/`); `docs/demo1a/golden/x.json` is not ignored (exit 1, no output); `generated/demo1a/x.json` is ignored, matched by `.gitignore:11` (`generated/`) [measured: `git check-ignore -v -- <path>`, four commands, 2026-09-17]
- The three `21-05` tests proving sweep coverage of A1's golden location, all measured passing there: `test_every_golden_package_file_is_on_the_credential_sweep_surface`, `test_a_marker_planted_in_the_golden_directory_fails_the_repository_wide_sweep`, `test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface` [cited: .planning/phases/21-contracts-the-contracts-review-gate/21-05-SUMMARY.md coverage items D1-D4]
- The sweep never reads ignored paths: the ignored-run-root boundary test proves a marker planted under `evidence/demo1a_runs/` never reaches the sweep's own derived scan surface at all, which is the fact that makes A1's golden-location coverage claim meaningful rather than vacuous [cited: tests/test_demo1a_golden_package_sweep_coverage.py::test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface]
- `generated/` is one of the four fixed DEMO-0 discovery search roots; `evidence/` is not among them [cited: src/hayes_verify/demo0_component_discovery.py:118-123]
- `tests/fixtures/demo1a/**/*` is inside `demo1a_adoption_manifest.ADOPTION_SCAN_GLOBS`, so a golden package placed at A1's location is also swept for undeclared adoption, not credentials alone [cited: src/hayes_verify/demo1a_adoption_manifest.py:115-120]
- `.gitattributes` pins `-text` only for six named byte-hashed paths today; no A1-location golden package carries that pin yet, so Phase 26's byte-identical replay test over a tracked golden package will need its own `-text` pin when that phase writes one [cited: .gitattributes:16,30-31,45-46]

### Agent recommendation

**Recommended alternative:** A1 — golden under `tests/fixtures/demo1a/golden/`, run output under ignored `evidence/demo1a_runs/`

This is the agent's own recommendation, not a developer ruling. A1 is measured above to already
have zero sweep-coverage gap (`21-05`'s three named tests). A2's `docs/demo1a/golden/` is not
ignored either, so it is not obviously worse on the ignore axis, but it has no measured sweep
coverage of its own today; A2's `generated/demo1a/` for run output is ignored -- exactly like
A1's `evidence/demo1a_runs/` -- so neither location differs there. The developer decides at the
`21-08` checkpoint; if the ruling picks a different location, D21-16's coverage test is revised
under D21-11.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D4. Not recorded here.

## D5 — Frozen Wave 2D contracts/ bundle reference

**Decision ids:** CONTRACT-04 (D3-16 precedent)

### Alternatives

- **A1:** reference no frozen bundle -- the DEMO-1A contracts are self-contained under `schemas/demo1a_*`
- **A2:** `$ref` `contracts/schemas/wave2d_evidence_record.schema.json` for evidence records
- **A3:** cite `contracts/contract_freeze.json` digests as provenance only, no `$ref`

### Measured facts

- The seven tracked `contracts/` paths: `consumer_manifest.json`, `contract_freeze.json`, `registry/evaluation_status_vocabulary.json`, `schemas/wave2d_evaluation_request.schema.json`, `schemas/wave2d_evaluation_result.schema.json`, `schemas/wave2d_evidence_record.schema.json`, `schemas/wave2d_provenance_envelope.schema.json` [measured: `git ls-files contracts`, 2026-09-17]
- `aa4_run_record_sink.py`'s own docstring already states the standing rule: this module "never reaches the frozen Wave 2D schema bundle (D3-16); its schema directory is this repository's own top-level schema directory, not that bundle" [cited: src/hayes_verify/aa4_run_record_sink.py:23-25,45-47]
- Two of the seven `contracts/` paths carry a `-text` byte-hash pin (`contracts/schemas/wave2d_evidence_record.schema.json`, `contracts/schemas/wave2d_provenance_envelope.schema.json`); none of the four `demo1a_*` contract schemas is among them [cited: .gitattributes:33-46]
- None of the four `demo1a_*` contract schemas (`demo1a_target_contract`, `demo1a_supported_control_profile`, `demo1a_assessment_package`, `demo1a_contract_defs`) contains a `$ref` into `contracts/` [measured: bound-interpreter one-liner grepping `"$ref"` in the four `schemas/demo1a_*.schema.json` files for a `contracts` substring, 2026-09-17]
- origin/main modifies `contracts/contract_freeze.json` and `contracts/consumer_manifest.json` (both `MODIFIED`, both judged `reference-only`, neither `adapt`) [measured: docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json rows for these two paths, 2026-09-17]

### Agent recommendation

**Recommended alternative:** A1 — reference no frozen Wave 2D bundle

This is the agent's own recommendation, not a developer ruling. The existing repository rule
already states the schema directory the DEMO-1A modules load from is never the frozen bundle, and
this measurement confirms none of the four shipped schemas violates it. A2 would put a schema the
sink module's own docstring calls forbidden one `$ref` away; A3's provenance-only citation names a
value nothing in the shipped contracts currently consumes. The developer decides at the `21-08`
checkpoint.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D5. Not recorded here.

## D6 — origin/main reuse for the contracts

**Decision ids:** D21-15

### Alternatives

- **A1:** the three contracts draw on no origin/main row, and each considered row is recorded with why
- **A2:** record shape-level references to named `adapt` rows with commit:path:blob provenance, no code copied

### Measured facts

- All 41 rows whose `rows[].outcome.final_state` is `adapt`, with each row's judged group, origin blob and whether the contracts draw on it, generated from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by a scratchpad script -- never typed by hand, and selected by `outcome.final_state`, never by `judgement.technical_state` (which reads `adapt` on 53 rows, including the 12 `blocked-pending-authority` rows) [measured: scratchpad script selecting `rows[].outcome.final_state == "adapt"`, 2026-09-17]

| Path | Group | Origin blob | Drawn on by the contracts? |
|------|-------|-------------|------------------------------|
| `schemas/effective_applicability_snapshot.schema.json` | onboarding-test-or-schema | `3b9fcc30bcff62a5f532f681cfa193ec1f4685e6` | No -- models an EMS-authority applicability snapshot per control (with a `policy_sha256` and `authority` field); DEMO-1A's applicability resolution is Phase 22's, and D21-02 already decides `NOT_APPLICABLE` cites an EMS applicability rule source directly rather than nesting a snapshot object like this one. |
| `schemas/evidence_resolution.schema.json` | onboarding-test-or-schema | `f4f74ddef609aa3f815b00ebd5d4c2e843539209` | No -- a per-control evidence-resolution-state enum (`RESOLVED`/`MISSING`/`STALE`/`CONFLICTING`/...) for the onboarding pilot; DEMO-1A's own evidence-quality vocabulary is Phase 25's (EVALUATE-02), reusing DEMO-0's `AUTHORITY_GAP`/`UNSUPPORTED` tokens (D21-01) rather than this schema's states. |
| `schemas/onboarding_orchestration_manifest.schema.json` | onboarding-test-or-schema | `9c4c4d1daae77709f23a41d16cf02a1c5d7a6eca` | No -- pins `execution_mode` const `SYNTHETIC_PILOT` and hand-supplied-result counters for the WS1-WS10 pilot; CONTRACT-03's own run manifest has no synthetic-pilot mode and no hand-supplied-result concept. |
| `scripts/create_wave2d_batch_run.py` | script | `b7c01d480e09e18c85be5b1b887b2aa4716a2712` | No -- a Wave 2D batch-run driver script, unrelated to the DEMO-1A contract shapes. |
| `src/hayes_verify/aa4_live_evaluator.py` | aa4-live-evaluator | `42c61638c8906e20b99573ca25544918dca2489b` | No -- a live-evaluator execution surface is out of scope for every phase of this milestone (CLAUDE.md scope); the contracts model a sealed package, not an evaluator runtime. |
| `src/hayes_verify/contract_hashing.py` | other | `17217dd9a1d80f8a510803ba8a0edd95f61d663f` | No -- considered directly for D7 (canonical JSON form): `SHA256_CANONICAL_TEXT_V1` canonicalises line endings and a BOM but performs no JSON key-ordering step, so it cannot supply the order-independent digest D7 needs; `demo1a_contracts.canonical_json_bytes` delegates to `aa4_run_record_sink.serialize_record` instead. |
| `src/hayes_verify/evaluator_families/dependency_supply_chain.py` | evaluator-registry-or-family | `1a34c170d00736024d461a2096afb4df82113292` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `src/hayes_verify/evaluator_families/release_integrity.py` | evaluator-registry-or-family | `05d133cf5f6fbe86ce9906f5821cffb07a5e72c9` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `src/hayes_verify/evaluator_families/test_quality.py` | evaluator-registry-or-family | `e8da0bb09d79fa55ec7ab35f87d4ebf836570738` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `src/hayes_verify/evaluator_registry.py` | evaluator-registry-or-family | `421fb3cf1ef3634a4b66a07bc42ff9c6de9f77ed` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `src/hayes_verify/onboarding_checkout.py` | onboarding-module | `f0345398b756a894af7ea5dba7f95002b1433ce7` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/onboarding_classification.py` | onboarding-module | `8689f3f9341c68570c1c5c29b5cb85b4195b3bde` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/onboarding_execution.py` | onboarding-module | `15d62fc9b7e64773494e47238985e4022c162dfc` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/onboarding_identity.py` | onboarding-module | `350482437708f5e591b4b95517343c2f76464a9a` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/onboarding_plan.py` | onboarding-module | `99202fee975f73039dd731f197149c5b0dec8eba` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/onboarding_review.py` | onboarding-module | `58a00cfa004826ad0ce264bc1e48820bde942b46` | No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object. |
| `src/hayes_verify/wave2d_targets.py` | other | `00702a1d65decd2bb3d35a81a6c640718c108c4d` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/fixtures/wave2d/organization_test_evaluator.py` | other | `b66a07419976667d416aeba0636bbaa3055f2889` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_aa4_live_evaluator.py` | aa4-live-evaluator | `a4814dc186579b7b6bf279aa7f6d91c924d108ac` | No -- a live-evaluator execution surface is out of scope for every phase of this milestone (CLAUDE.md scope); the contracts model a sealed package, not an evaluator runtime. |
| `tests/test_aa4_run_orchestration.py` | other | `090ec8d0b35c14188caf447232f545439b5b9aeb` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_archive_target_contract.py` | other | `acc58703102589a46ddd24b9b45fe1d5f4c0f9b4` | No -- exercises `hayes_verify.contracts.ContractBundle` against the frozen Wave 2D `contracts/` bundle for an `ARCHIVED_REPOSITORY_SNAPSHOT` target type; D5 already declines to `$ref` that bundle from the DEMO-1A contracts, so this test's target shape is not drawn on either. |
| `tests/test_contract_hashing.py` | other | `3ab6c982aaa1bd5fee3e81ecab0bef38d1c59b34` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_contracts.py` | other | `a49fcbccf59d1ea4a077c4d1626869b0a663b9c4` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_dependency_supply_chain_family.py` | evaluator-registry-or-family | `fa6ecf01f95249754bfec679994edd640d7b9091` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_dependency_supply_chain_v110.py` | evaluator-registry-or-family | `e0324d9411a0cfd25f26c17376ecf49fec2ea5be` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_evaluator_registry.py` | evaluator-registry-or-family | `02cdd6afa4f83b26f9648dcd6075d6bcaf460d9b` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_onboarding_applicability.py` | onboarding-test-or-schema | `583cc1663fcde10492bcaca8034fb3e92473c6f8` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_checkout.py` | onboarding-test-or-schema | `5524c0f64d088eedc413dae5c1f1fd52f36919b4` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_classification.py` | onboarding-test-or-schema | `1e3ab0f64c7f220e0e9aac444398f7ed7565fd51` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_execution.py` | onboarding-test-or-schema | `636f11165f2e0f1c9c7957be8a2fe418fec39e71` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_identity.py` | onboarding-test-or-schema | `c68672c9d787b83e0342c9d0b5bfdec9ab0f6856` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_plan.py` | onboarding-test-or-schema | `6faeee60d2bdd21ffd5c312e8a235749ee8a40a5` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_reassessment.py` | onboarding-test-or-schema | `bb52a6b64acf1987de1dfa4ff90f6f2f33fb42f8` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_onboarding_review.py` | onboarding-test-or-schema | `79fda30d555303ccb2e621dd50aedbe648268d6f` | No -- tests one of the onboarding modules above, none of which the contracts draw on. |
| `tests/test_release_integrity_family.py` | evaluator-registry-or-family | `e86d04c61f815c6f944cb16119896cba985bab40` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_test_quality_ctrl026_ctrl032_ctrl060.py` | evaluator-registry-or-family | `3007c5484ce59f724ad7c9c4189fef90de5bc9b4` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_test_quality_family.py` | evaluator-registry-or-family | `5b90dd0ba352efd71481352a808aa3dadc8ca8a7` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_test_quality_v19.py` | evaluator-registry-or-family | `fb684e39052c6b4af6f8da4001283b4001dda68d` | No -- Phase 21 ships contracts only; no collector or evaluator code exists yet (Phase 25), so this evaluator-registry surface has no contract-shaped consumer to draw on. |
| `tests/test_wave2d_batch_runtime.py` | other | `15cfb029c2b975ccf8f4195404714a6b0f781842` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_wave2d_organization_runtime_integration.py` | other | `db92c39f0a93f5828c76f730615fb6306fab9dc2` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |
| `tests/test_wave2d_organization_targets.py` | other | `247776f3b1374495b19584fc1775966bf64cdbd3` | No -- Wave 2D organization/target runtime surface, a different assessment product from DEMO-1A's fixture-only contracts. |

- origin/main's onboarding surface: 11 `onboarding_*.py` modules (WS1-WS10), 11 `test_onboarding_*.py` test files and 9 onboarding-shaped schemas exist there, diverged from this branch at merge-base `c10105fd7f` (2026-08-14) [cited: .planning/research/SUMMARY.md:80-81]
- origin/main's own onboarding capability inventory claims `supported_control_count` 46 and `unsupported_control_count` 34 against `baseline_registry_version` 1.10 -- a different definition of "support" from DEMO-0's ten-condition eligibility (0 of 80 on this branch); neither figure corrects the other, and both are non-authoritative for DEMO-1A [cited: .planning/research/SUMMARY.md:82]
- Three blocked paths -- `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py` -- were added independently on both sides of the merge base (divergent histories, no common ancestor of the current shipped versions); they are named here in prose only, never in the adapt table above, because their `rows[].outcome.final_state` is `blocked-pending-authority`, not `adapt` [cited: .planning/research/SUMMARY.md:85]
- `src/hayes_verify/demo1a_adoption_manifest.py`'s adoption set stays empty for this phase: no code from any row above is copied into any DEMO-1A module [cited: tests/test_demo1a_adoption_manifest.py::test_the_adoption_set_is_empty_and_stays_empty]

### Ineligible (blocked-pending-authority, D21-15)

- `scripts/build_wave2d_batch_requests_scoped.py`
- `scripts/run_registry_evaluator.py`
- `scripts/run_wave2d_batch_registry_scoped.py`
- `scripts/validate_contract_bundle.py`
- `src/hayes_verify/aa4_live_runtime.py`
- `src/hayes_verify/aa4_real_evidence.py`
- `src/hayes_verify/aa4_run_orchestration.py`
- `src/hayes_verify/onboarding_applicability.py`
- `src/hayes_verify/onboarding_orchestrator.py`
- `tests/test_aa4_live_runtime.py`
- `tests/test_aa4_real_evidence.py`
- `tests/test_onboarding_orchestrator.py`

The 12 paths above are excluded from D6's alternatives and recommendation entirely. They are
selected by `rows[].outcome.final_state == "blocked-pending-authority"` on exactly these 12, never
by `rows[].outcome.authority_blocked` (true on 157 rows) and never by
`rows[].judgement.technical_state` (which reads `adapt` on 53 rows, including these same 12)
[measured: docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json, `outcome.final_state` field over all 289 rows, 2026-09-17]

### Agent recommendation

**Recommended alternative:** A1 — the three contracts draw on no origin/main row

This is the agent's own recommendation, not a developer ruling. None of the 41 `adapt` rows
measured above supplies a shape the three already-drafted contracts need that they do not already
have from their own precedents (`aa4_governed_result.schema.json`,
`demo0_control_support_matrix.schema.json`, `aa4_evidence_contract.py`'s registry pattern); the
five rows closest in subject matter (the three onboarding schemas, `contract_hashing.py`, and the
Wave 2D archive-target test) were each read directly and are recorded with why above, not waved
past. A2 remains available for a later phase should a genuinely matching shape appear once
applicability resolution (Phase 22) or evaluator wiring (Phase 25) is built. The developer decides
at the `21-08` checkpoint; if the ruling picks A2 for a named row, D21-11 governs the revision.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D6. Not recorded here.

## D7 — Canonical JSON form

**Decision ids:** D21-05, D21-05a

### Alternatives

- **A1:** `aa4_run_record_sink.serialize_record`'s form -- `indent=2`, `sort_keys=True`, default `ensure_ascii`, one trailing LF
- **A2:** `demo1a_reconciliation.write_record`'s form -- `indent=2`, `sort_keys=False`, `ensure_ascii=False`, one trailing LF

### Measured facts

- `aa4_run_record_sink.serialize_record` is `json.dumps(record, indent=2, sort_keys=True) + "\n"` [cited: src/hayes_verify/aa4_run_record_sink.py:101-109]
- `demo1a_reconciliation.write_record` writes `json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)` plus one trailing `"\n"` [cited: src/hayes_verify/demo1a_reconciliation.py:1791-1793]
- Over `{"b": 1, "a": "é", "c": [2, 1]}`, the two forms produce different bytes: A1's bytes sha256 is `cb154cd545467b7856f012dcbbe2e78441ff66ce23f3a521e4d6a3173830f350`, A2's bytes sha256 is `d7752182b9ff370b05e921a1e856b33625a1a79997b26b6786395a63d4ae7347` [measured: bound-interpreter one-liner calling serialize_record and the write_record form over the same dict, 2026-09-17]
- Rebuilding the same document with reversed key insertion order (`{"c": [2, 1], "a": "é", "b": 1}`) reproduces A1's bytes exactly but changes A2's bytes -- A1 is insertion-order independent, A2 is not [measured: bound-interpreter one-liner rebuilding the document with reversed key order and comparing both forms' bytes, 2026-09-17]
- origin/main's `contract_hashing.py` (`SHA256_CANONICAL_TEXT_V1`) strips a UTF-8 BOM and canonicalises `\r\n`/`\r` to `\n`, but performs no JSON key-ordering step of any kind -- it settles neither side of this choice [measured: `git cat-file -p ee9aa255451591e1e64c611b2ffbcb6e60e43ede:src/hayes_verify/contract_hashing.py`, 2026-09-17]
- `demo1a_contracts.canonical_json_bytes` already delegates to `aa4_run_record_sink.serialize_record` (A1's form), drafted against this item's recommendation per D21-05a [cited: src/hayes_verify/demo1a_contracts.py]
- `schemas/demo1a_assessment_package.schema.json` already pins `canonical_json_form` to the const `JSON_SORT_KEYS_INDENT_2_LF` in every package [cited: schemas/demo1a_assessment_package.schema.json:125]

### Agent recommendation

**Recommended alternative:** A1 — `aa4_run_record_sink.serialize_record`'s `sort_keys=True` form

This is the agent's own recommendation, not a developer ruling. A1 is this repository's
established determinism idiom and the only one of the two measured forms that is insertion-order
independent (measured above): reversing the input's key order changes A2's bytes but reproduces
A1's exactly, which is what "canonical" needs to mean for a digest computed over it. `21-01` and
`21-03` were already drafted against A1 per D21-05a; A2 is named as the sole other
in-repository serializer, not because it is competitive on the facts measured here. The developer
decides at the `21-08` checkpoint; if the ruling picks A2 instead, D21-11 governs the revision.

### Ruling

Recorded only in 21-CHECKPOINT-CONTRACTS-REVIEW.md § D7. Not recorded here.
