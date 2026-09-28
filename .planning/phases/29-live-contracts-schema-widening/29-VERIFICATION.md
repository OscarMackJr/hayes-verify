---
phase: 29-live-contracts-schema-widening
verified: 2026-09-28T00:00:00Z
status: passed
score: 8/8 must-haves verified
overrides_applied: 0
---

# Phase 29: Live Contracts (Schema Widening) Verification Report

**Phase Goal:** The assessment-package and target-contract schemas admit an explicit, closed
live-source marker and the ruled live GitHub target tuple shape alongside the existing fixture
constants, with every fixture-only shape still validating and still refusing exactly what it
refused before.
**Verified:** 2026-09-28
**Status:** passed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The package schema admits a second, closed, named live marker (`live_github_api:`) alongside `fixture:`, under the same tail/length/control-character rules | VERIFIED | `schemas/demo1b_live_assessment_package.schema.json` `$defs.evidence_record.properties.source.pattern` = `^live_github_api:[^ \t\r\n]+$`, read directly off disk; demo1a's stays `^fixture:[^ \t\r\n]+$`, unchanged |
| 2 | A negative control proves a fixture-marked record inside a live package, and a live-marked record inside a fixture package, are both refused | VERIFIED | `tests/test_demo1b_live_assessment_package_schema.py::test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused` and `::test_cross_marker_against_demo1a_a_live_marked_record_in_a_fixture_package_is_refused`, both in the green 33-passed run measured independently this session |
| 3 | The target-contract schema admits exactly the ruled live GitHub target tuple (repository, full 40-hex SHA, owner-approval reference, authorization reference), `additionalProperties: false` unchanged | VERIFIED | `schemas/demo1b_live_target_contract.schema.json` read off disk: `repository_host`/`repository_owner`/`repository_name` are `const`s `github.com`/`oscarmackjr-twg`/`RiskMVP`; `repository.additionalProperties` and the root `additionalProperties` are both `false`; matches the Phase 27 ruled tuple |
| 4 | A negative control proves the fixture constants still refuse a live tuple | VERIFIED | `tests/test_demo1b_live_target_contract_schema.py::test_demo1a_refuses_live_target_tuple_by_its_own_unmodified_constants` and `::test_the_live_contract_refuses_the_demo1a_fixture_contract`, both green in the 59-passed run |
| 5 | Every fixture-only (DEMO-1A) shape still validates and still refuses exactly what it refused before — DEMO-1A stays byte-identical | VERIFIED | `git diff --quiet 7971cd70aa -- 'schemas/demo1a_*' 'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a` → `EXIT=0` (measured directly); the one exception (`tests/test_demo1a_profile_boundaries.py`, DI-29-01-01) is a developer-ruled tripwire-pin bump, disclosed and out of the byte-identical scope by design; `tests/test_demo1a_certification.py` (17 passed) and `tests/test_demo1a_phase_governance.py` (8 passed) both re-run green |
| 6 | Each widened schema and const is reviewed the way Phase 21's CONTRACT-01..03 were, with every newly admitted shape backed by its own named test function rather than asserted in prose | VERIFIED | `29-REVIEW-PACKET.md`'s two `Constraint \| Named test \| RED evidence` tables, mechanically checked against the AST-derived test-function set by `tests/test_demo1b_review_gate_record.py::test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests` (in the green 23-passed run) |
| 7 | The gate is a genuine, developer-performed blocking checkpoint, never agent-authored or auto-approved | VERIFIED | `29-CHECKPOINT-CONTRACTS-GATE.md` records both items ruled "Approve", with orchestrator-AskUserQuestion provenance; ruling commit `9674daa5e1dd840ca81d33225881b3cb5c2b2020` touches only that one file (independently confirmed with `git show --name-status`); `git rev-list --count "K..T"` = 0 independently re-measured (K=`f74296ec24`, T=`f7e4bcfff7`) — no tracking write slipped in before the ruling. Per CLAUDE.md § Never re-open a genuinely-performed checkpoint, this ruling is treated as genuine and was not re-ruled or discarded |
| 8 | The approved contract bytes have not drifted since the developer's ruling | VERIFIED | Independently re-hashed all four files (`git hash-object`) against their blobs at the approval commit `9674daa5e1` (`git rev-parse 9674daa5e1:<path>`): all four match exactly, confirming `tests/test_demo1b_review_gate_record.py::test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit` (WR-01) is not vacuous |

**Score:** 8/8 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1b_contracts.py` | Loader/validator module, read-only of demo1a_contracts | VERIFIED | Exists, 9895 bytes; `_read_schema_bytes` hardened (CR-01); `build_registry` rejects duplicate `$id` (WR-03); `live_target_contract_errors`, `live_assessment_package_errors`, `live_package_semantic_problems`, `live_assessment_package_problems` (WR-04) all present |
| `schemas/demo1b_live_target_contract.schema.json` | LCONTRACT-02 | VERIFIED | Exists; ruled tuple as consts; `additionalProperties: false` at every level (checked at root and `repository`) |
| `schemas/demo1b_live_assessment_package.schema.json` | LCONTRACT-01 | VERIFIED | Exists; `live_github_api:` marker pattern confirmed distinct from `fixture:` |
| `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` | Valid live target document | VERIFIED | git blob `2076437d8bdee8957ea80fbf071e4c106fe8c68d`, matches pre-registered figure and approval-commit blob |
| `tests/fixtures/demo1b/contracts/live_assessment_package.valid.json` | Valid live package document | VERIFIED | git blob `03ede87b3651973fc520f3a4ba6bb4522b8389e9`, matches pre-registered figure and approval-commit blob |
| `tests/test_demo1b_contracts.py` | Loader guards + import allowlist | VERIFIED | 17 passed (post-CR-01/CR-02 hardening; grew from 8 in 29-01) |
| `tests/test_demo1b_live_target_contract_schema.py` | LCONTRACT-02 positive/negative controls | VERIFIED | 59 passed |
| `tests/test_demo1b_live_assessment_package_schema.py` | LCONTRACT-01 positive/negative controls | VERIFIED | 33 passed |
| `tests/test_demo1b_contracts_hardening.py` | WR-03/WR-04 review-fix tests (not in original plan set, added by code-review-fix cycle) | VERIFIED | 15 passed; exists, ruff-clean |
| `tests/test_demo1b_review_gate_record.py` | Gate constants + structural checks + WR-01/WR-02 | VERIFIED | 23 passed (grew from the planned 19 after WR-01/WR-02 review fixes) |
| `.planning/phases/29-live-contracts-schema-widening/29-REVIEW-PACKET.md` | Agent-prepared packet | VERIFIED | Opens "Prepared by an agent. It rules on nothing."; has `## LIVE_TARGET` and `## LIVE_PACKAGE` sections with constraint tables |
| `.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md` | Ruling record | VERIFIED | Both items genuinely ruled "Approve" with orchestrator AskUserQuestion provenance, dated 2026-09-28 |
| `.planning/phases/29-live-contracts-schema-widening/29-RED-OBSERVATIONS.md` | RED-first ledger | VERIFIED | 6 headed sections present (29-01 Tasks 1-3, 29-02 Tasks 1-2, 29-04 Task 1) |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `demo1b_contracts.py` | `demo1a_contracts.py` | `demo1a_contracts.load_contract_schemas()` + `package_semantic_problems()` (read-only) | VERIFIED | Confirmed by grep in module source; `demo1a_contracts.py` byte-identical to pre-phase HEAD (`git diff --quiet` EXIT=0) |
| `schemas/demo1b_live_assessment_package.schema.json` | `schemas/demo1b_live_target_contract.schema.json` | `$defs.target_binding.properties.target_contract.$ref` | VERIFIED | Package schema embeds only the live target contract; enforced by `test_the_live_package_embeds_only_a_live_target_contract` and its load-bearing leg |
| `29-CHECKPOINT-CONTRACTS-GATE.md` | `29-REVIEW-PACKET.md` | Question/options text equality | VERIFIED | `test_checkpoint_every_asked_item_records_its_pinned_question_and_options` green over the ruled record |
| `29-REVIEW-PACKET.md` constraint tables | phase's demo1b test files | AST-derived test-function-name set equality | VERIFIED | `test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests`, green |

### Code Review Closure

Phase 29 went through one full code-review cycle: `29-REVIEW.md` (2 Critical, 4 Warning, 5 Info) →
`29-REVIEW-FIX.md` (all 6 in-scope Critical/Warning fixed) → `29-REVIEW-2.md` (0 Critical, 0
Warning, 2 Info, status `clean`). Independently re-verified this session:

- CR-01 (loader traversal through a `demo1b_`-prefixed name) — fix present in
  `src/hayes_verify/demo1b_contracts.py:_read_schema_bytes`, read directly.
- CR-02 (AST allowlist blind to dotted/aliased imports) — code present; `tests/test_demo1b_contracts.py`
  17 passed (grown from 8).
- WR-01 (approved-bytes pin) — independently re-hashed all four approved files against the
  approval-commit blobs; all four match exactly.
- WR-02 (monotonicity guard against un-recording a ruling) — present in
  `tests/test_demo1b_review_gate_record.py`; file reads 23 passed.
- WR-03 (`build_registry` duplicate `$id`) and WR-04 (semantic layer for the live package) — both
  present in `src/hayes_verify/demo1b_contracts.py` and `tests/test_demo1b_contracts_hardening.py`
  (15 passed).
- The 5 unresolved Info items (IN-02, IN-04, R2-IN-01, R2-IN-02, and IN-05's own successor) are
  disclosed, non-blocking, and do not weaken any enforced invariant per 29-REVIEW-2.md § 2
  Regressions.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|--------------|--------|----------|
| LCONTRACT-01 | 29-02-PLAN.md | Assessment-package schema admits a distinct live source marker alongside `fixture:`, with negative controls proving cross-marker refusal in both directions | SATISFIED | Truths 1, 2 above; 33 passed on `tests/test_demo1b_live_assessment_package_schema.py`, re-measured this session |
| LCONTRACT-02 | 29-01-PLAN.md | Target contract admits exactly the ruled live GitHub target tuple shape, `additionalProperties: false` kept, fixture constants still refuse a live tuple | SATISFIED | Truths 3, 4 above; 59 passed on `tests/test_demo1b_live_target_contract_schema.py`, re-measured this session |

No orphaned requirements: `.planning/REQUIREMENTS.md` maps exactly LCONTRACT-01 and LCONTRACT-02 to
Phase 29, and both are declared in a plan's `requirements:` frontmatter. `REQUIREMENTS.md` still
shows both as unticked "Pending" — this is expected per the orchestrator's disclosed fact that
tracking is updated by hand after verification, not a gap.

### Anti-Patterns Found

None. Scanned every file this phase created or modified
(`src/hayes_verify/demo1b_contracts.py`, all five `tests/test_demo1b_*.py` files, both
`schemas/demo1b_*.schema.json`) for `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` and
placeholder-language patterns (`placeholder`, `coming soon`, `not yet implemented`,
case-insensitive): zero matches. `ruff check` on all edited Python files: `All checks passed!`.
`tests/test_lint_line_length_regression.py`: 8 passed.

### Human Verification Required

None. The phase's one blocking human checkpoint (D29-11, the contract-review gate) has already
been genuinely performed by the developer — both LIVE_TARGET and LIVE_PACKAGE ruled "Approve" on
2026-09-28, recorded in commit `9674daa5e1dd840ca81d33225881b3cb5c2b2020`, with orchestrator
AskUserQuestion provenance and no tracking write inserted before it (`K..T` count independently
re-measured at 0). Per CLAUDE.md § Never re-open a genuinely-performed checkpoint, this ruling is
treated as authentic and is not re-opened by this verification.

### Gaps Summary

None. All 8 derived observable truths verified; both LCONTRACT-01 and LCONTRACT-02 satisfied; all
three ROADMAP Phase 29 success criteria met; the code-review cycle closed clean (round 2: 0
Critical, 0 Warning); the blocking contract-review gate was genuinely performed by the developer
with both items approved; DEMO-1A stays byte-identical apart from the one disclosed, developer-ruled
DI-29-01-01 exception outside the byte-identical scope; no stray or uncommitted files remain under
the phase's declared surface (`schemas/demo1b_*`, `src/hayes_verify/demo1b_*`, `tests/test_demo1b_*`,
`tests/fixtures/demo1b`, the phase directory).

---

_Verified: 2026-09-28_
_Verifier: Claude (gsd-verifier)_
