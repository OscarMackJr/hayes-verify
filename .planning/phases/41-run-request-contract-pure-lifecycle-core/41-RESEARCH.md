# Phase 41: Run Request Contract & Pure Lifecycle Core - Research

**Researched:** 2026-10-17
**Domain:** Pure-Python contract and state-table modules plus governance gates (stdlib only; jsonschema in tests only)
**Confidence:** HIGH (every cited file, line, symbol and value below was read or executed from source on 2026-10-17; the glob-sensitivity result was measured, not inferred)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Copied from `41-CONTEXT.md` `## Implementation Decisions`. The developer selected D41-01..D41-15 at the orchestrator's own AskUserQuestion in the main session on 2026-10-17; every selection was the recommended option.

**Fixed before the discussion, not re-opened**
- Fixture-only. No run, no network, no credential, no push. CLAUDE.md Scope governs v6.0 unamended (start ruling Q2).
- Unedited files: `pyproject.toml`, `.gitignore` and any `conftest.py` are not edited, and no dependency is added.
- BLOCKED and FAILED are both final, and resume is allowed only before consumption (Q10).
- The five bound request fields are fixed by SVC-01: target repository, 40-hex commit SHA, profile digest, EMS authority pin and run authorization id.
- "Authority" has two separate meanings (REQUIREMENTS.md:28-30). Run authorization is the permission to run. EMS authority is the pinned applicability source. Neither stands in for the other.
- Pinned edits are developer stops. An edit to any existing pinned assertion or certified file is a named developer stop (Q12). The one such edit ruled here is D41-13.

**Request identity and fields**
- D41-01 Identity is a digest only. The request identity is the full sha256 of the canonical JSON of one declared tuple of decision inputs: the five bound fields plus the requested profile digest and control list (D41-04). The tuple holds no volatile field. There is no caller-supplied request key and no `IDEMPOTENCY_KEY_CONFLICT` code. Canonical JSON follows the repository's existing form `json.dumps(indent=2, sort_keys=True)+"\n"` as `serialize_record` in `aa4_run_record_sink.py:101` does; the planner confirms the exact form from source and re-implements it in the request module rather than importing it (D41-13). Phase 44 (IDEM-01) tests this identity; Phase 41 defines the tuple and the digest function.
- D41-02 The run_id carries the full digest, never truncated (research's form was `"SVC-" + digest`; exact prefix is planner discretion).
- D41-03 The EMS authority pin is the full triple: closed object `ems_commit` (40-hex), `authority_path` (const `registry/archive_assessment_applicability_authority.json`), `authority_blob` (40-hex git blob). Confirmed values `62a8955dc28d9458cd1167fad314926e057c31fc` (`demo1a_applicability_resolution.CONFIRMED_EMS_PIN`) and `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b` (`fixture_package_launcher.BOUND_AUTHORITY_BLOB`). Each sub-field that is missing or empty has its own reason code, and a triple that differs from the confirmed one is refused.
- D41-04 The request carries a profile digest and an explicit control list. `profile_digest` must equal the `document_sha256` of the approved profile (`347364b8...7a679d74`). The control list must equal the 21 approved ids exactly, with no extra, missing or duplicate id. Two distinct codes: a digest mismatch and a control-set mismatch (SC2). Class names are not part of the request. The 21 ids are injected into the pure check and tested equal to `demo3_control_collectors.CONTROL_BINDINGS`; the pure module does not import that module.

**Run authorization**
- D41-05 The run authorization is a new closed record shaped like aa4's: new schema `schemas/run_service_authorization.schema.json`, patterned on `schemas/aa4_one_run_authorization.json`. Its own `record_kind`, never `AUTHORIZATION_OF_RECORD` (trips discovery spec item 14). Fields: `authorization_id` with a pattern, `window_start_utc`, `window_end_utc`, and a closed scope object {target repository, commit SHA, profile digest}. "Out of scope" means the scope object differs from the request. The request carries only the authorization id. The check reads the authorization record as an argument, and a record whose id differs from the request's is refused.
- D41-06 Refusals use a first-match ordered chain. Each refusal yields exactly one code from an ordered `(CODE, predicate)` chain, the `demo3_fixture_run._ASSEMBLY_CHECKS` / `_refuse_unless` pattern. Codes equal their names and the code tuple derives from the chain. Stage order fixed: request schema, then profile and control set, then authorization. Each code has exactly one load-bearing leg, tested in the style of `test_every_refusal_code_has_exactly_one_load_bearing_leg`. Not the all-applicable style of aa4 `evaluate_run_authorization`.
- D41-07 The clock is injected, and a bad window is MALFORMED. The check takes `now` as one UTC string argument and never reads a clock. A missing or unparseable window is MALFORMED, a schema-level code, never treated as valid. `now < window_start` or `now >= window_end` is EXPIRED. One code covers both, so authorization keeps exactly five codes: absent, malformed, expired, out of scope and already consumed.
- D41-08 The ledger input is a set of consumed ids: "already consumed" is decided from a `frozenset[str]` of consumed `authorization_id` values passed in as an argument. Phase 41 takes no position on the consumption boundary or on how Phase 44 reads the set from disk (fork D10 stays with Phase 44).

**Lifecycle**
- D41-09 Consumption is an explicit state. States: RECEIVED -> VALIDATED -> AUTHORIZED -> CONSUMED -> ACQUIRING -> EVALUATING -> SEALED, plus the finals BLOCKED and FAILED. SEALED, not COMPLETED, because COMPLETE is in `SUCCESS_SHAPED_WORDS` (`demo1a_contracts.py:303`). No state or code may spell a `CONTROL_OUTCOMES` token (PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE), or `test_the_outside_glob_routing_exemptions_are_the_measured_set` goes red. BLOCKED and FAILED are permitted.
- D41-10 BLOCKED and FAILED split at consumption. BLOCKED is legal only from RECEIVED, VALIDATED or AUTHORIZED. FAILED is legal only from CONSUMED, ACQUIRING or EVALUATING. The totality test refuses BLOCKED after consumption and FAILED before it.
- D41-11 State is a fold over an event sequence: a pure function takes an ordered tuple of transitions, starts at RECEIVED and applies the table step by step. Any illegal step makes the whole derivation refuse. No status field exists anywhere. Phase 42's hash-chained log feeds this fold.
- D41-12 Transitions are named by their target state. The table is keyed `(from_state, to_state) -> legal/illegal`; the "event" is "enter <state>". Totality covers every ordered pair of states, self-pairs and pairs out of a final included. Each pair is classified, and the test fails on an unclassified pair or an accepted illegal one. Phase 42 rules the event-log record names; Phase 41 does not rule event names.

**Modules, tripwire, pins and schemas**
- D41-13 Two new src modules. `src/hayes_verify/run_service_lifecycle.py`: the table and the fold; import closure exactly `{__future__, typing}` under `assert_pure` (`tests/test_aa4_launcher_purity.py:144`). `src/hayes_verify/run_service_request.py`: the request, profile and authorization checks plus the identity digest; closure allowlist `{__future__, typing, json, hashlib, re, datetime}`, no jsonschema, no first-party import that pulls one in, no I/O; its hand-coded checks are proven to agree with the two schemas (D41-14) by a test that runs `Draft202012Validator` on the same planted cases. **Tripwire, ruled now:** in `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`, `len(outside)` goes 52 -> 54; `new_since_phase_23` gains exactly `run_service_lifecycle` and `run_service_request` (17 -> 19 names); `outside - new == 35` is unchanged; a docstring paragraph cites this ruling (the Phase 37 pattern, `:1095-1098`). Any other module name, or any other existing pinned assertion the planner finds it must edit, is a new developer stop and is not decided by the planner or an executor.
- D41-14 Phase 41 writes only two schemas: `schemas/run_service_request.schema.json` and `schemas/run_service_authorization.schema.json`, both Draft 2020-12 with `$id` `https://hayes-verify.local/schemas/<name>.schema.json`. Both closed under `tests/demo3_schema_checks.py`: `open_object_problems` and `unconstrained_string_pointers`. No `$id` contains "result" or "evidence" (discovery item 11), no top-level `result_states`/`evaluation_states` keys (item 12). The manifest, event and terminal schemas wait for Phases 42-43.
- D41-15 SVC-05 pins are a blob map at the v6.0 opening commit. A new named test enumerates the pinned set by glob (`src/hayes_verify/aa4_*.py`, `demo1a_*.py`, `demo1b_*.py`, `demo2_*.py`, `demo3_*.py`; `schemas/aa4_sealed_run_record.schema.json`) and compares each file's working-tree git blob with its blob at `ba327723bc234c68ba6e935f6d896cd445424098`. Two more legs: a completeness leg fails when the glob set differs from the set at that commit (file added or removed); a planted-drift leg runs in memory, so no tracked file is edited on disk. No literal hash list. As measured on 2026-10-17, `git diff --stat ba327723bc HEAD` over that set is empty.

**Gates required by SC5, each created by a task in the same plan as its module**
- A purity gate per new module (D41-13 closures), with a planted impure module as the negative control, in the style of `tests/test_portfolio_purity.py:39-72`: helpers imported not copied, plus an exact-set `tops == {...}`.
- A network-import gate covering `run_service_*`, because `tests/test_demo2_layer_confinement.py` only globs `demo2_*`/`demo3_*`. It uses `network_reach_problems` and `FORBIDDEN_TOPS`, with a planted violation.
- The D41-15 pin test.
- Each gate must fail on a planted violation.

### Claude's Discretion

The developer was offered "I'm ready for context" with these items named as discretion, and selected it. They remain bounded by the rulings above.
- Reason-code prefix and exact names. Use UPPER_SNAKE `Final[str]` constants equal to their names. The research suggested an `SVC_` prefix. Do not reuse aa4's `ORCH_` codes.
- How the planted "EMS authority supplied in place of a run authorization" case (SC3) is refused. It may be a shape mismatch under the closed authorization schema (MALFORMED), or a dedicated code. If a dedicated code is added, the "five distinct codes" of SC3 must still hold as five for the five named defects. The planner states which and why.
- The target repository field form (URL vs owner/name), consistent with the Phase 38 request's `target_proposal`.
- Whether the pure functions return a small result object or a code-or-None.
- Test file names and how tests divide into files. Every new test file goes into a shard in `tests/suite_shards.json` with an estimate in `tests/suite_estimates.json`.

### Deferred Ideas (OUT OF SCOPE)

None. The forks routed to later phases remain theirs: event names (Phase 42); the run_id prefix in store paths (Phase 42); the terminal record fields and accounting vocabulary (Phase 43); the consumption boundary and the ledger read (Phase 44).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SVC-01 | One closed request schema binding repository, 40-hex SHA, profile digest, EMS pin, authorization id; missing/empty field refused with its own code | Closed-schema helpers verified (`open_object_problems`, `unconstrained_string_pointers`); per-field degenerate-value matrix (Pitfall 10); schema/hand agreement traps (trailing newline, Unicode digits) measured; chain + leg pattern located |
| SVC-03 | Profile and control set validated against the approved 21-control profile before any side effect | Profile digest value and computation verified (`document_sha256`); 21 ids verified from `CONTROL_BINDINGS` (a tuple of triples, not ids); no-file-created proof design |
| SVC-04 | Absent / malformed / expired / out-of-scope / already-consumed authorization each refused with a distinct code; EMS authority never read as run authorization | aa4 pattern read (`evaluate_run_authorization`); window semantics divergence noted; SC3 planted-case design; clock/ledger injection |
| SVC-05 | Every new service module has a network-import gate and a purity gate in the same plan; AA4 schema, `aa4_*` and certified demo1a/1b/2/3 code byte-unchanged by named pin tests | `assert_pure` cannot take an allowlist (measured); `network_reach_problems` signature; pin-test mechanics incl. CRLF working-tree hazard (5 files) |
| LIFE-01 | Declared states and legal transitions; illegal transition refused; state derived from write-once records | 9 states, 81 ordered pairs, 12 legal pairs; fold design; no state spells an outcome token (verified) |
</phase_requirements>

## Summary

Phase 41 is a build-from-pure-parts phase: two new stdlib-only modules, two new closed schemas, and a set of governance gates. Every precedent the CONTEXT cites exists in source and behaves as described, with the exceptions listed in "CONTEXT citation audit" below. The two things most likely to hurt the plan are (1) `assert_pure` cannot be given an allowlist, so D41-13's request-module closure must be pinned with `import_closure` plus an exact-set check (the demo2 layer already does this with `PRE_REGISTERED_TOPS`), and (2) the working tree holds five `aa4_*` files in CRLF whose committed blobs are LF, so a naive "working-tree git blob" comparison in D41-15 is red on this machine unless it normalises line endings as the existing Phase 39 and demo2 pins do.

The glob-sensitivity question (CONTEXT item 5/6) was settled by measurement rather than by reading alone. A scratch copy of the working tree (no `.git`) was built outside the repository, two prototype modules and two prototype schemas were added to it, and 3,647 tests across every file that globs `src/hayes_verify` or `schemas` were run with and without the prototypes. The failure sets were identical (344 ids, all caused by the copy having no `.git` and no `../ems`), the component-discovery output was byte-identical (sha256 `e9e6803d...09eb12`) in the real repo, the copy with the prototypes and the copy without, and the only test the prototypes turned red was the ruled tripwire (`assert 54 == 52`). **No developer-stop pin exists beyond D41-13.** Two process traps do exist (a HEAD-tree pin on manifest files, and the dispatch template's rule 4) and are listed below; neither is a new pinned assertion.

**Primary recommendation:** Build four serial plans (pins -> lifecycle -> request -> authorization), each committing its own test files together with their `tests/suite_shards.json` and `tests/suite_estimates.json` entries (shard-6), bump the tripwire one module at a time ending exactly at the ruled 54 / 19 / 35, return `str | None` refusal codes from a call-time-looked-up `(CODE, predicate_name)` chain, and keep the schema `control_ids` array free of count and uniqueness constraints so that extra/missing/duplicate ids reach the control-set code (SC2) instead of dying in stage 1.

## CONTEXT citation audit (verified from source)

Items marked CORRECT were read and match. Items marked DRIFT or NOTE need the planner's attention.

| CONTEXT citation | Result |
|---|---|
| `serialize_record` at `aa4_run_record_sink.py:101` | CORRECT. Body: `json.dumps(record, indent=2, sort_keys=True) + "\n"`. No `ensure_ascii` kwarg (default True, output is ASCII), no `separators` kwarg (with `indent` set, Python's default item separator is `","` and key separator `": "`). Encoded UTF-8 by `record_sha256`. `tests/demo3_schema_checks.py:canonical_text` is a second copy of the same call. Measured: a re-implementation equals `serialize_record` on a non-ASCII, unsorted, nested dict. |
| `import_closure` :104, `assert_pure` :144 in `tests/test_aa4_launcher_purity.py` | CORRECT lines. **NOTE:** `assert_pure(source, module_name)` takes no allowlist. It checks `tops <= ALLOWED_IMPORTS` where `ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` is a module constant, and `dynamic == []` against `FORBIDDEN_CALLS = {__import__, import_module, eval, exec, compile, open, print, input, breakpoint}` matched by bare name OR attribute name. So D41-13's request-module allowlist cannot pass through `assert_pure` (measured: `disallowed imports: ['datetime','hashlib','json','re']`). |
| `test_portfolio_purity.py:39-72` | CORRECT: `:39` helpers-imported-not-copied, `:53` allowlisted, `:59` exact set, `:72` impure-module control. |
| `FORBIDDEN_TOPS` at `test_demo2_layer_confinement.py:39` | DRIFT (minor). `FORBIDDEN_TOPS` is `:34`; `:39` is `PRE_REGISTERED_TOPS`. `network_reach_problems` :65 and `layer_modules` :79-81 are correct. |
| `demo3_schema_checks.py:107` | CORRECT (`open_object_problems` :107, `unconstrained_string_pointers` :127). |
| `CONTROL_BINDINGS:46-68` | CORRECT lines. **NOTE:** it is a `tuple[tuple[str, str, str], ...]` of `(control_id, collector_id, evaluator_id)` triples, not a tuple of ids. The equality test must project `[triple[0] for triple in CONTROL_BINDINGS]`. |
| `EXPECTED_COUNTS_POST_CRITERIA.json:2-7` | CORRECT lines. **NOTE (naming):** that object's keys are `authority_blob`, `authority_path`, `ems_pin`, `resolver`. The commit sub-field there is `ems_pin`, not `ems_commit`, and a fourth key `resolver` exists. D41-03's `ems_commit` is a deliberate rename and drops `resolver`; say so in the schema description. |
| `CONFIRMED_EMS_PIN` / `BOUND_AUTHORITY_BLOB` values | CORRECT (`demo1a_applicability_resolution.py:97`, `fixture_package_launcher.py:45`; both imported and printed). |
| `document_sha256` at `demo1a_contracts.py:524`, profile digest | CORRECT. It is `sha256(canonical_json_bytes(doc))`, and `canonical_json_bytes` delegates to `serialize_record`. Computed on the approved profile: `347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74`. The raw file bytes hash to the same value (file is canonical LF), and `DEMO_1A_CERTIFICATION.json:63` carries it as `canonical_json_sha256`. |
| `SUCCESS_SHAPED_WORDS` :303 | CORRECT. **NOTE:** the substring ban is applied only to `RUN_STATUSES` (`tests/test_demo1a_result_rules.py:403`). Nothing applies it to lifecycle states. `is_success_shaped("VALIDATED")` is True (contains `VALID`); no test fails on that. Confirm that is acceptable, or rename VALIDATED (a developer-ruled name, so do not change it unilaterally). |
| Tripwire `:1095-1124` | CORRECT. Test starts `:1056`; Phase 37 paragraph `:1095-1098`; `assert len(outside) == 52` `:1124`. Literals: 52; 17 names in `new_since_phase_23`; `len(outside - new) == 35`. **NOTE:** the set holds file names with the `.py` suffix (`"demo3_fixture_run.py"`), so the two additions are `"run_service_lifecycle.py"` and `"run_service_request.py"`. |
| `_ASSEMBLY_CHECKS` / `_refuse_unless` at `demo3_fixture_run.py:64-73, 501-506` | CORRECT. `_ASSEMBLY_CHECKS` is a tuple of `(CODE, predicate_name)`; `_refuse_unless(code, *arguments, detail)` looks the predicate up in `globals()` at call time and raises `FixtureRunRefusedError(code, detail)`. Call-time lookup is what lets a test disarm one predicate by rebinding the module attribute. |
| "exactly one load-bearing leg" test | Located: `tests/test_demo3_fixture_run_seal.py:455`, `tests/test_demo3_fixture_run_entry.py:665`, `tests/test_demo3_chain_load_bearing.py:83` (the cleanest template), `tests/test_demo2_chain_load_bearing.py:374`. |
| `aa4_run_orchestration.py:822-940` | CORRECT. **NOTE (semantic divergence):** aa4 expires on `instant > normalized_end or instant < normalized_start` (end inclusive) and reports every applicable code. D41-07 is `now >= window_end` (end exclusive) and first-match. State the divergence in the module docstring. |
| `test_demo1b_consumption_record.py:670-690` | CORRECT (`:669-690`). |
| `demo0_component_discovery.py:325-338, 378-392` | CORRECT (item 11 starts :325, item 12 :350, item 14 :378). |
| `test_demo3_seam_isolation.py:201,266` | CORRECT. |
| `RUN_AUTHORIZATION_REQUEST.json` `target_proposal.repository` | `"https://github.com/oscarmackjr-twg/RiskMVP"` (a URL), with sibling `repository_owner` / `repository_name`. The Phase 38 schema pins it as `const`. |
| D41-15 "git diff --stat empty" | CORRECT: re-measured, empty for the five globs plus the schema (and for all of `src` and `schemas`). |

## Architectural Responsibility Map

This is a library phase with no browser, server or database tier. The tiers below are the repository's own layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Request shape and field checks | Pure core (`run_service_request.py`) | Contract (`schemas/run_service_request.schema.json`) | Hand-coded checks decide; the schema documents and is proven to agree (D41-13/14) |
| Profile and control-set check | Pure core | Test side (reads the approved profile and `CONTROL_BINDINGS`) | Constants injected into the pure module; equality to the sources is a test, never an import |
| Run-authorization check | Pure core | Contract (authorization schema) | Record, `now` and consumed-id set are arguments; no clock, no disk |
| EMS pin vs run authorization separation | Contract (disjoint shapes and id pattern) | Pure core | Separation is structural: different schema, different id pattern, MALFORMED on cross-supply |
| Lifecycle table and fold | Pure core (`run_service_lifecycle.py`) | -- | Total table plus a fold over a tuple; no status file anywhere |
| Purity / network / pin enforcement | Test gates | -- | SC5: gates created in the same plan as the module |
| Shard assignment of new tests | Governance data (`tests/suite_shards.json`, `tests/suite_estimates.json`) | -- | D40-12 routes new test files to the lightest shard with an estimate |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `json`, `hashlib`, `re`, `datetime`, `typing` | 3.12.10 (venv) | Request module (D41-13 allowlist) | The ruled allowlist; none follows into other stdlib under `import_closure` (it never follows stdlib), measured tops are exactly the direct imports |
| Python stdlib `typing` (+ `__future__`) | 3.12.10 | Lifecycle module | Ruled closure `{__future__, typing}`; verified `assert_pure` OK on a prototype |

### Supporting (test side only)
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| jsonschema (`Draft202012Validator`) | 4.26.0 [VERIFIED: importlib.metadata in `./.venv`] | Prove hand-coded checks agree with the schemas | Tests only; already a project dependency (`pyproject.toml`, `jsonschema>=4.23,<5`) |
| pytest | 8.4.2 [VERIFIED: pycache tag `pytest-8.4.2` in `tests/__pycache__`] | Runner | `addopts = "--basetemp=.pytest-temp"` is already in `pyproject.toml`; never pass a base-temp flag (guard denies) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `import_closure` + exact-set pin for the request module | Monkeypatching `test_aa4_launcher_purity.ALLOWED_IMPORTS` and calling `assert_pure` | Mutates a shared constant used by every purity test in the process; the exact-set pin has precedent (`PRE_REGISTERED_TOPS` carries `{"__future__","hashlib","typing"}` for `demo2_supplied_artifact_seam`). Use the pin. |
| `re.fullmatch(pattern_string, value)` | `re.compile(...)` module-level | **`re.compile(...)` is flagged by `import_closure` as a dynamic call** (`FORBIDDEN_CALLS` matches the attribute name `compile`; measured). Use `re.fullmatch`/`re.match` with a string pattern. |

**Installation:** none. No package is added (D41 fixed: no dependency, `pyproject.toml` unedited).

## Package Legitimacy Audit

No external package is installed or recommended by this phase. Every import is Python stdlib; `jsonschema` and `pytest` are existing project dependencies. slopcheck was not run because there is nothing to check.

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
caller (tests now; Phase 43 entry later)
   |  request: dict   authorization: dict|None   consumed_ids: frozenset[str]   now: str
   v
+------------------------- run_service_request.evaluate_request -------------------------+
| Stage 1  request schema   (hand-coded, mirrors request schema)                          |
|   not-an-object -> unknown field -> per-field INVALID codes (repo, sha, digest,         |
|   control_ids, EMS pin object, EMS sub-fields, authorization id)        --code--> STOP  |
| Stage 2  profile + control set (constants injected: digest, 21 ids, EMS triple)         |
|   digest mismatch -> control-set mismatch -> EMS pin mismatch           --code--> STOP  |
| Stage 3  authorization (record arg, now arg, consumed-id set arg)                       |
|   bad now -> absent -> malformed -> expired -> out of scope -> consumed --code--> STOP  |
+-----------------------------------------------------------------------------------------+
   | None (accepted)                                  | code (refused, nothing written)
   v                                                  v
request_digest(request) -> "SVC-" + 64 hex            Phase 42 rejected-request journal (later)
   |
   v   (Phase 42 event log supplies the tuple of entered states)
run_service_lifecycle.derive_state(entered: tuple[str, ...]) -> state | refusal
   RECEIVED > VALIDATED > AUTHORIZED > CONSUMED > ACQUIRING > EVALUATING > SEALED
   BLOCKED <- {RECEIVED, VALIDATED, AUTHORIZED}      FAILED <- {CONSUMED, ACQUIRING, EVALUATING}
```

### Recommended Project Structure
```
src/hayes_verify/
|-- run_service_lifecycle.py      # table + fold; closure {__future__, typing}
`-- run_service_request.py        # request/profile/authorization checks + identity; closure {__future__, typing, json, hashlib, re, datetime}
schemas/
|-- run_service_request.schema.json
`-- run_service_authorization.schema.json
tests/
|-- test_run_service_pins.py              # D41-15 blob map
|-- test_run_service_lifecycle.py         # LIFE-01 totality, fold, split
|-- test_run_service_gates.py             # shared network gate over run_service_*.py, lifecycle purity, token sweeps
|-- test_run_service_request.py           # SVC-01, SVC-03, identity, schema agreement
|-- test_run_service_request_gates.py     # request-module exact closure pin + pre-registered membership
`-- test_run_service_authorization.py     # SVC-04
tests/suite_shards.json, tests/suite_estimates.json   # one entry per new test file, shard-6
```
File names deliberately avoid the reserved sweeps: no `aa4_`/`test_aa4_`, `demo1b_`, `demo2_`/`demo3_` (the banned-set is derived from `tests/demo3_*.py` stems), `stream_`, `portfolio_` prefixes, and no `one_run` anywhere in any path (see Pitfall 9).

### Pattern 1: call-time-looked-up ordered chain (D41-06)
**What:** a module-level tuple of `(CODE, predicate_name)`, a tuple of codes derived from it, and a driver that looks each predicate up by name in `globals()` at call time so a test can rebind exactly one predicate.
**When to use:** all three stages. Predicates return True when the input passes.
```python
# Source: src/hayes_verify/demo3_fixture_run.py:64-73, 501-506 (pattern, adapted)
SVC_COMMIT_SHA_INVALID: Final[str] = "SVC_COMMIT_SHA_INVALID"   # constant equals its name

_REQUEST_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_REQUEST_NOT_AN_OBJECT, "_is_an_object"),
    (SVC_COMMIT_SHA_INVALID, "_commit_sha_ok"),
    # ...
)
REQUEST_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _REQUEST_CHECKS)

def _first_refusal(checks, *arguments) -> str | None:
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None
```
`globals` is not in `FORBIDDEN_CALLS` (measured list above), so the purity gate stays green.

### Pattern 2: one load-bearing leg per code (the test)
**What:** for each `(code, predicate_name, driver)`: `before = driver()` equals the code; `monkeypatch.setattr(module, predicate_name, lambda *a, **k: True)`; `follow_on = driver()` differs from the code; `monkeypatch.undo()`; `restored = driver()` equals the code again. Plus a `_leg_problems` helper reporting `unlegged`, `undeclared`, `duplicated`, `misnamed`, and negative controls (`legs + (legs[0],)` -> duplicated, `legs[1:]` -> unlegged).
**Source:** `tests/test_demo3_chain_load_bearing.py:56-105` (template), `tests/test_demo3_fixture_run_entry.py:620-680`.
**Constraint:** the disarm is an in-memory `monkeypatch.setattr` rebinding; never an on-disk edit (the runtime classifier denies on-disk disarm legs, per project memory), and never `with ... as monkeypatch:`.

### Pattern 3: purity gate for a module whose allowlist is wider than `{__future__, typing}`
```python
# Source: tests/test_portfolio_purity.py:39-72 (helpers imported not copied) + tests/test_demo2_layer_confinement.py:39,90-100 (exact tops)
from test_aa4_launcher_purity import assert_pure, import_closure   # imported, never def'd here

REQUEST_TOPS = frozenset({"__future__", "typing", "json", "hashlib", "re", "datetime"})

def test_request_module_closure_is_exactly_the_declared_set():
    tops, dynamic = import_closure(REQUEST_MODULE, "hayes_verify.run_service_request")
    assert tops == REQUEST_TOPS, sorted(tops)
    assert dynamic == [], dynamic

def test_lifecycle_module_closure_is_exactly_future_and_typing():
    assert_pure(LIFECYCLE_MODULE, "hayes_verify.run_service_lifecycle")
    tops, dynamic = import_closure(LIFECYCLE_MODULE, "hayes_verify.run_service_lifecycle")
    assert tops == frozenset({"__future__", "typing"}) and dynamic == []
```
Negative control: `assert_pure` on a real impure module (`stream_portfolio_reader.py`, as `test_portfolio_purity.py:72` does), plus a planted module under `tmp_path` that imports `os` (not in the request allowlist) and one that calls `open(...)`, each reported by the exact-set check. Build planted import text from fragments (`"im" + "port " + name`) as the precedents do.

### Pattern 4: network gate for a glob the existing sweep does not cover
```python
# Source: tests/test_demo2_layer_confinement.py:65-82, 100-135
from test_demo2_layer_confinement import FORBIDDEN_TOPS, network_reach_problems

def service_modules():
    return [(p, f"hayes_verify.{p.stem}") for p in sorted(SRC.glob("run_service_*.py"))]

def test_every_run_service_module_closure_is_network_free():
    swept = service_modules()
    assert {p.stem for p, _ in swept} >= {"run_service_lifecycle"}   # pre-registered membership; add request in its plan
    assert network_reach_problems(swept) == []
```
`network_reach_problems(sources: list[tuple[Path, str]]) -> list[str]` reports `forbidden imports [...]` for `tops & FORBIDDEN_TOPS` and `dynamic call X` for `{__import__, import_module, eval, exec}`. `FORBIDDEN_TOPS` = `{urllib, http, socket, subprocess, ssl}` union `_NETWORK_CAPABLE_MODULES` = `{subprocess, socket, http, urllib, requests, httpx, ftplib, telnetlib, smtplib, asyncio, importlib}`. Planted violations to copy: direct import per name, aliased `from http import client as c`, function-local import, transitive reach via the real first-party `hayes_verify.demo1a_git_reader` (reaches `subprocess`), and a `__import__("sock"+"et")` dynamic site. Importing these names from `test_demo2_layer_confinement` imports no `test_*` function, so no test is collected twice.

### Pattern 5: byte-pin by blob map at the opening commit (D41-15)
```python
# Source: tests/test_demo3_debt_pins.py:225-240 (CRLF rule), tests/test_demo2_layer_confinement.py:141-143, src/hayes_verify/demo1a_git_reader.py:421 (walk_blobs), :534 (read_blob_bytes)
import hashlib
from hayes_verify import demo1a_git_reader as reader      # four read verbs only; no subprocess in the test file

K = "ba327723bc234c68ba6e935f6d896cd445424098"
def git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()   # git's object id, not a security use

def pin_problems(pinned: dict[str, str], committed: dict[str, bytes], working: dict[str, bytes]) -> list[str]:
    out = []
    for path, blob in sorted(pinned.items()):
        data = working.get(path)
        if data is None:
            out.append(f"{path}: missing from the working tree"); continue
        if b"\r" not in committed[path]:
            data = data.replace(b"\r\n", b"\n")      # checkout line endings are not drift
        if git_blob_id(data) != blob:
            out.append(f"{path}: blob differs from the one at {K}")
    return out
```
Measured on this machine: `walk_blobs(K)` maps 2,431 paths; the glob set is **44** files (aa4 8, demo1a 19, demo1b 9, demo2 2, demo3 5, plus the schema) on disk and at K, identical both ways; 39 match on raw bytes and **5 match only after CRLF->LF** (`aa4_git_object_provider`, `aa4_github_app_launcher`, `aa4_live_runtime`, `aa4_real_evidence`, `aa4_run_orchestration`: `git ls-files --eol` reports `i/lf w/crlf`). `git hash-object` on those five also disagrees with the committed blob, so do not shell out to it. The test needs only `walk_blobs` and `read_blob_bytes`; the `ls-tree` verb is not in the reader's four-verb allowlist, and `walk_blobs` is built from `cat-file` alone.

### Anti-Patterns to Avoid
- **Importing `serialize_record`, `document_sha256`, `CONTROL_BINDINGS` or any first-party module into the request module.** `aa4_run_record_sink` pulls `os`/`pathlib`-class imports; the closure then fails. Re-implement the canonical form (one line) and prove agreement in a test.
- **A schema with `minItems`/`maxItems`/`uniqueItems` on `control_ids`.** It sends a 20- or 22-id list or a duplicate to stage 1, so SC2's own control-set code is never reached for the cases SC2 names. Keep the array free of count constraints and let stage 2 decide.
- **`\d` in a pattern or hand-coded regex.** Python's `\d` matches Unicode digits; `datetime.strptime` accepts them too (measured: `re.fullmatch(r'\d{4}', '١٢٣٤')` matches). Use `[0-9]`.
- **Relying on `$` in schema patterns.** jsonschema applies Python `re.search`, so `^[0-9a-f]{40}$` accepts `"<40 hex>\n"` (measured True). See Pitfall 2.
- **Reading a clock, a file or the environment in either module.** The purity gate forbids it; the SC2 test also asserts no file appears.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Import-closure analysis | Another AST walker | `import_closure` / `assert_pure` imported from `tests/test_aa4_launcher_purity.py` | Non-vacuity already proven; a copy is guarded against by a "not copied" test |
| Network-reach sweep | A new forbidden-module list | `network_reach_problems`, `FORBIDDEN_TOPS` from `tests/test_demo2_layer_confinement.py` | Same list, same transitive-first-party follow |
| Schema closedness | Ad hoc `additionalProperties` assertions | `open_object_problems`, `unconstrained_string_pointers`, `discovery_id_problems`, `name_shape_problems` from `tests/demo3_schema_checks.py` | Shared definition of "closed" |
| Reading a git blob at a commit from a test | `subprocess` in the test file | `hayes_verify.demo1a_git_reader` (`walk_blobs`, `read_blob_bytes`, `resolve_head_commit`, `is_ancestor`) | Hardened env, four read verbs; precedent `tests/test_demo3_debt_pins.py` |
| One-leg-per-code proof | New harness | `_leg_problems` / `test_the_check_is_load_bearing` shape from `tests/test_demo3_chain_load_bearing.py` | In-memory disarm, accepted by the runtime classifier |
| Canonical JSON for the digest | A new serializer variant | The one-line `json.dumps(..., indent=2, sort_keys=True) + "\n"` re-implemented, agreement-tested against `serialize_record` | Repo determinism idiom (D4-03) |

**Key insight:** every gate this phase needs already exists as an importable helper. The work is wiring them to `run_service_*` and writing the planted negative controls, not inventing analysers.

## Common Pitfalls

### Pitfall 1: `assert_pure` cannot validate the request module
**What goes wrong:** the plan writes `assert_pure(REQUEST_MODULE, ...)` and it fails with `disallowed imports: ['datetime','hashlib','json','re']`.
**Why:** `ALLOWED_IMPORTS` is a fixed `{__future__, typing}`.
**How to avoid:** `import_closure` + `tops == {...}` + `dynamic == []` (Pattern 3). The lifecycle module does use `assert_pure`.
**Warning signs:** a plan task that passes a third argument to `assert_pure`.

### Pitfall 2: hand-coded checks and the schema disagree on two input classes
**What goes wrong:** the agreement test (D41-14) is green on common cases and the module still accepts or refuses differently from the schema.
**Why (measured):** (a) jsonschema 4.26.0 accepts `"a"*40 + "\n"` against `^[0-9a-f]{40}$`; `re.fullmatch` refuses it. (b) `\d` and strptime accept non-ASCII digits. (c) a calendar-invalid timestamp such as `2026-02-30T00:00:00Z` passes any regex but fails `datetime.strptime`; (d) a `tuple` is not a JSON array to jsonschema (`type: array` rejects it) so the hand check must require `type(value) is list`; a `bool` is rejected by `type: string`.
**How to avoid:** every pattern-constrained string also carries `minLength`/`maxLength` (equal for fixed-width fields) so the trailing newline is refused by the schema too; use `[0-9]`; keep the hand check strict (`re.fullmatch`). For (c) the hand check is deliberately stricter than the schema: declare that as a named, asserted set (`HAND_STRICTER_THAN_SCHEMA`) in the agreement test, asserting direction, and fail on any other disagreement. Plant all four classes for every pattern field.
**Warning signs:** an agreement test that only compares counts, or that has no trailing-newline case.

### Pitfall 3: the totality test passes vacuously
**What goes wrong:** the table is complete by construction (a dict built from a loop) so "every pair is classified" cannot fail.
**How to avoid:** the table must be a hand-written, explicit legal set; the test enumerates `itertools.product(STATES, STATES)` (81 pairs for 9 states) independently of the table and requires each pair to be either in the legal set or in a separately declared illegal classification; negative controls plant an unclassified pair and an accepted illegal pair (BLOCKED after CONSUMED, FAILED before CONSUMED, any self-pair, any pair out of BLOCKED/FAILED/SEALED). The expected counts are 12 legal pairs: 6 forward steps + 3 BLOCKED + 3 FAILED.

### Pitfall 4: degenerate-value coverage (Pitfall 10 of the milestone research)
**What goes wrong:** only a wrong digest or a past date is tested; an absent key, `None`, `""`, `[]`, `0`, `True`, or an int where a string is expected fails open.
**How to avoid:** parametrise from the schema, with a coverage assertion: `assert set(params) == set(schema["properties"])` for the request, the EMS pin object, and the authorization record and its scope. Values: absent, `None`, `""`, `"   "`, `[]`, `{}`, `0`, `True`, `1`, wrong-length, uppercase hex, trailing `"\n"`, leading/trailing space. A bool is an int in Python (`type(value) is str`, never truthiness).

### Pitfall 5: the stage chain is tested only by one defect at a time
**What goes wrong:** per-code legs pass but the stage order is not pinned, so a later edit reorders stages.
**How to avoid:** a test with one request carrying a defect in every stage returns the stage-1 code; with stage 1 clean, the stage-2 code; and so on. Also a test that stage 2 and 3 predicates are never called when stage 1 refuses (counting stub via `monkeypatch.setattr`).

### Pitfall 6: SC2 "no file is created" proven only behaviourally
**What goes wrong:** a directory listing before and after a call proves nothing about a write elsewhere.
**How to avoid:** two legs. Structural: the exact-closure pin on both modules (no `os`, `pathlib`, `io`, `tempfile`, `shutil`; no `open`/`print` call site). Behavioural: `monkeypatch.chdir(tmp_path)`, snapshot `sorted(p for p in tmp_path.rglob("*"))` and the repo-relative `evidence/` and `generated/` presence before and after every refusal path, and `monkeypatch.setattr(builtins, "open", _raise)` around the calls. Use the `monkeypatch` fixture parameter only, never `with ... as monkeypatch:` (see Pitfall 8).

### Pitfall 7: shard manifest and HEAD-tree pins punish uncommitted test files
**What goes wrong (measured in the scratch copy):** adding `tests/test_run_service_x.py` without a manifest entry turns `test_every_test_file_is_assigned_to_exactly_one_shard` red; adding the entry passes it, but `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` compares the working manifest's files against the **HEAD tree** (`reader.walk_blobs(head)`) and requires the untracked set to equal the 13 pinned Wave 2D files. It is red for any manifest file not yet committed.
**How to avoid:** each plan that adds test files commits the test files and the manifest and estimates entries in one commit, then runs that node. Never judge GREEN from the working tree before the commit.
**Also:** a recorded shard `collected` must stay at or above the AST floor of its files (`count_problems`); shard-6 has slack 829, so the new files fit. Entries in `suite_shards.json` `files` lists must stay sorted.

### Pitfall 8: repo-wide sweeps that read every test file
**What goes wrong:** `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` walks every `.py` under `tests/` (`rglob`, recursive) and applies rules (j)-(x). A new test file is red if it: binds the name `monkeypatch` other than as a function parameter (so `with ... as monkeypatch:` is out), binds `_state_of`/`_tree_state`, binds `inspect` other than `import inspect`, star-imports, imports `test_demo1b_consumption_record`, `test_demo1b_go_no_go_gate_record`, `test_demo1b_live_package_replay` or `test_demo1b_run`, spells `CONSUMPTION` + `.json`, `AUDIT` + `.md` or `demo1b-` + `riskmvp-` (the three fragments), or spells the string `demo1b_run`.
**How to avoid:** none of those appear naturally; the plan's dispatch prompt names them so an executor does not introduce one. `tests/test_lint_line_length_regression.py` adds, for tracked files only: no physical line over 100 columns, no tab, no wide character, and no new single-unsplittable-token over-length line (the carve-out count is pinned at 16).

### Pitfall 9: repository-wide name sweeps
**What goes wrong:** `tests/test_d8_closure_records.py` `rglob("*one_run*")` over the whole repository (`:1076`) fails on any path containing `one_run` that is not allowlisted. `tests/test_aa4_one_run_authorization_artifact.py:190` fails any JSON under `schemas/`, `src/`, `contracts/`, `tests/` (outside the fixture dirs) that contains the reserved id prefix `FIXTURE-NOT-A-GRANT-`. Discovery item 14 matches a top-level `record_kind == "AUTHORIZATION_OF_RECORD"` in any file under `schemas/`, `contracts/`, `generated/`.
**How to avoid:** no path with `one_run` (including phase plan names and fixture directories); authorization ids in fixtures must not start with `FIXTURE-NOT-A-GRANT-`; the new authorization record's `record_kind` const is a different token (this research uses `RUN_SERVICE_AUTHORIZATION`, planner may rename).

### Pitfall 10: tokens the new src modules must not spell
Verified by reading the sweeps and by running them against prototypes:
- `test_demo1a_profile_boundaries.py` (all src modules, since the tripwire widened the scope): no non-docstring string constant equal to `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`; no name, attribute or alias `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`; no constant containing `DEMO_1A_APPROVED_` + `SUPPORTED_CONTROL_PROFILE` or `DEMO_1A_PROFILE_` + `CANDIDATE`; no constant equal to `DEMO1A_SUPPORTED_CONTROL_PROFILE` or to an unruled membership id (`R0`, `R2`, `R2P`, `R3`, `R4`); no name `profile_consumption_refusal`, `require_consumable_profile`, `supported_control_profile_errors`, `supported_control_profile_problems`, `SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME`, `APPROVED_PROFILE_PATH`. (Equality-based, so `SVC_...` codes and `SEALED` are fine; do not name a constant `APPROVED_PROFILE_PATH`.)
- Phase 15 discovery tokens `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`: item 3 and item 9 grep **file text including comments and docstrings**. Spell none, anywhere in either module.
- `tests/test_demo3_seam_isolation.py`: no string, name or attribute equal to any tests-side `demo3_*` stem or seam module name; the marker `TEST_ONLY_SEAM` is stamped only by the Phase 36 evaluators; in a non-`demo3_` module the bare word `tests` is allowed as a constant but not in an import.
- Measured: with prototypes avoiding all of the above, `discover_all_components` output is byte-identical to the baseline (sha256 `e9e6803da5ba29f4b762a44a1424acea1e8d38bd02936701291bde54cd09eb12`).

### Pitfall 11: the dispatch template forbids what the plan must do
`.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` rule 4 forbids editing anything under `src/` or `schemas/` and any existing file under `tests/` except an edit "the signed record of Phase 40 names"; rule 14 turns a forced edit into a stop. Phase 41 legitimately creates new `src/` and `schemas/` files, edits the tripwire (D41-13), and edits `tests/suite_shards.json` and `tests/suite_estimates.json` (D40-12, "the rule for Phases 41-45"). The planner's dispatch prompts must name those three exceptions explicitly, with their ruling ids, or an executor will stop at its own rule. Rule 9 still holds after each commit: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` prints `EXIT=0` (new files are committed, so they are not a diff).

### Pitfall 12: working-tree state
`CLAUDE.md` and `tests/demo3_run_request_draft.py` carry the developer's uncommitted edits (also `examples/pilot_request.json`, three `generated/wave2d/...` files and three `scripts/` files). Porcelain count at research time: 268. Never stage them; commit by explicit path.

## Code Examples

### Canonical form and identity (D41-01, D41-02)
```python
# Source: src/hayes_verify/aa4_run_record_sink.py:101-117 (re-implemented, not imported)
def canonical_text(document: dict) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"

def request_digest(identity_tuple: dict) -> str:
    return hashlib.sha256(canonical_text(identity_tuple).encode("utf-8")).hexdigest()

def run_id_of(digest: str) -> str:
    return "SVC-" + digest          # full 64 hex; a Phase 42 store maps this to a path
```
The identity tuple (a dict) holds exactly: `target_repository`, `commit_sha`, `profile_digest`, `control_ids` (sorted before hashing so the same set in another order is the same identity), `ems_authority_pin` (three sub-fields), `run_authorization_id`. A test shows each member changes the digest in turn (Phase 44 SC1 will depend on it) and that no timestamp or other volatile key is present.

### Window check (D41-07)
```python
_ZULU_WINDOW: Final[str] = "[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"

def _instant_ok(value: object) -> bool:
    if type(value) is not str or re.fullmatch(_ZULU_WINDOW, value) is None:
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")      # calendar validity only
    except ValueError:
        return False
    return True

def _in_window(start: str, end: str, now: str) -> bool:
    return start <= now < end      # one fixed-width Z form, so string order is time order
```
Accepting only the `Z` form removes the `Z`-versus-`+00:00` comparison hazard that `aa4_fixture_evidence_provider.normalize_utc_instant` documents (D3-09). Boundary tests: `now == start` valid, `now == end` EXPIRED, `now < start` EXPIRED.

### Lifecycle table and fold (D41-09..12)
```python
_LEGAL: Final[frozenset[tuple[str, str]]] = frozenset({
    (RECEIVED, VALIDATED), (VALIDATED, AUTHORIZED), (AUTHORIZED, CONSUMED),
    (CONSUMED, ACQUIRING), (ACQUIRING, EVALUATING), (EVALUATING, SEALED),
    (RECEIVED, BLOCKED), (VALIDATED, BLOCKED), (AUTHORIZED, BLOCKED),
    (CONSUMED, FAILED), (ACQUIRING, FAILED), (EVALUATING, FAILED),
})
def derive_state(entered: tuple[str, ...]) -> str | None:   # None = the whole derivation refuses
    state = RECEIVED
    for target in entered:
        if (state, target) not in _LEGAL:
            return None
        state = target
    return state
```
Measured on a prototype: closure `{__future__, typing}`, `assert_pure` OK, no state equals a `CONTROL_OUTCOMES` token. Unknown state strings are simply not in `_LEGAL`, so they refuse. SEALED, BLOCKED and FAILED have no outgoing pair.

### Load-bearing leg (Pattern 2) skeleton
```python
@pytest.mark.parametrize(("code", "predicate_name", "driver"), LEGS, ids=[leg[0] for leg in LEGS])
def test_each_request_check_is_load_bearing(monkeypatch, code, predicate_name, driver):
    assert (code, predicate_name) in request_module._REQUEST_CHECKS
    before = driver()
    monkeypatch.setattr(request_module, predicate_name, lambda *_a, **_k: True)
    follow_on = driver()
    monkeypatch.undo()
    restored = driver()
    assert before == code and follow_on != code and restored == code
```

## Recommended reason-code design (planner discretion, prescriptive)

Prefix `SVC_`, constants equal to their names, tuples derived from the chains, no `ORCH_` reuse, no outcome token. Recommended chain:

| Stage | Codes (in chain order) |
|---|---|
| 1 request schema | `SVC_REQUEST_NOT_AN_OBJECT`, `SVC_REQUEST_UNKNOWN_FIELD`, `SVC_TARGET_REPOSITORY_INVALID`, `SVC_COMMIT_SHA_INVALID`, `SVC_PROFILE_DIGEST_INVALID`, `SVC_CONTROL_IDS_INVALID`, `SVC_EMS_PIN_INVALID` (absent, `None`, not an object), `SVC_EMS_PIN_UNKNOWN_FIELD`, `SVC_EMS_COMMIT_INVALID`, `SVC_EMS_AUTHORITY_PATH_INVALID`, `SVC_EMS_AUTHORITY_BLOB_INVALID`, `SVC_RUN_AUTHORIZATION_ID_INVALID` |
| 2 profile and control set | `SVC_PROFILE_DIGEST_MISMATCH`, `SVC_CONTROL_SET_MISMATCH`, `SVC_EMS_PIN_MISMATCH` |
| 3 authorization | `SVC_CLOCK_INSTANT_INVALID` (a malformed `now`, first so it can never read as "in window"), `SVC_AUTHORIZATION_ABSENT`, `SVC_AUTHORIZATION_MALFORMED`, `SVC_AUTHORIZATION_EXPIRED`, `SVC_AUTHORIZATION_OUT_OF_SCOPE`, `SVC_AUTHORIZATION_ALREADY_CONSUMED` |

Each `*_INVALID` code covers every degenerate value of its field (absent, `None`, empty, wrong type, wrong shape), which satisfies "missing or empty is refused with that field's own code" and Pitfall 4 in one code per field. Rules and reasons:
- **Five authorization codes stay exactly five** (SC3). `SVC_CLOCK_INSTANT_INVALID` is a caller-error code outside the five defects; a test asserts the five authorization codes are pairwise distinct and that the clock code is not among them.
- **EMS applicability authority supplied as the run authorization (SC3 planted case): refuse as `SVC_AUTHORIZATION_MALFORMED`**, no sixth code. The EMS triple has none of the authorization record's required keys and the schema is closed, so the shape mismatch is the refusal. Make the separation structural and tested: (a) `test_ems_authority_triple_supplied_as_the_authorization_is_refused_malformed` uses the real confirmed values; (b) `test_authorization_id_pattern_is_disjoint_from_every_ems_pin_value` asserts that neither the confirmed commit, the blob, the path, nor the profile digest matches the authorization-id pattern (the pattern is prefix-anchored, e.g. `^RSA-[A-Z0-9][A-Z0-9-]{2,62}$`, so no 40-hex or 64-hex string can match); (c) a request whose `run_authorization_id` equals the EMS commit is refused in stage 1.
- **Id mismatch (record id differs from the request's) -> `SVC_AUTHORIZATION_ABSENT`**: for this request the named authorization was not supplied. D41-05 says "refused" without naming a code; this is a recommendation for the planner to state.
- **Control list constraints**: `SVC_CONTROL_IDS_INVALID` is for absent, non-list (`type(x) is list`), non-string or wrongly-shaped items (`^EMS-CTRL-[0-9]{3}$`). Extra, missing and duplicate ids reach `SVC_CONTROL_SET_MISMATCH`, which compares `sorted(control_ids) == sorted(APPROVED_CONTROL_IDS)` and duplicates in the same expression.
- **Authority path** is a schema `const`, so a wrong value is a stage-1 `SVC_EMS_AUTHORITY_PATH_INVALID`; wrong-but-well-formed commit/blob is stage 2 `SVC_EMS_PIN_MISMATCH`.
- **Return type**: `str | None` (the first refusal code, or `None` for accepted) from each stage function and from a composing `evaluate_request(request, authorization, consumed_ids, now)`. This matches the chain precedent and what Phase 42's rejected-request journal needs.
- **Ledger argument**: `consumed_ids` must be a `frozenset`; anything else (a `list`, `set`, `None`) raises `TypeError` at the boundary rather than defaulting to "nothing consumed" (a missing ledger must never read as an empty one). Name the test `test_a_ledger_that_is_not_a_frozenset_is_a_type_error`.
- **Target repository form**: the URL, `https://github.com/<owner>/<name>`, matching `target_proposal.repository` in the Phase 38 request. The demo1b target contract uses a decomposed host/owner/name form; the Phase 38 request, which D41 names, uses the URL. Pattern `^https://github\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$` with a `maxLength`. List A of the existing transport serves only `oscarmackjr-twg/RiskMVP`; that limitation is Phase 45's, not this schema's.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| aa4 `evaluate_run_authorization`: report every applicable code; inclusive window end | First-match chain; `start <= now < end` | D41-06/07 | Different semantics on purpose; state in the module docstring |
| `status` field on the authorization (`active`/`expired`/...) | No status; activity derived from the window and the consumed-id set | D41-05/07/08 | The new schema has no `status` or `consumed` field |
| Hand-listed module counts bumped per phase | Ruled bump plus docstring paragraph per module, same commit as the module | Phases 29-37 | Phase 37 precedent bumped 50->51 with the entry and 51->52 with the launcher |

**Deprecated/outdated:** none relevant.

## Runtime State Inventory

Not applicable (greenfield additions; no rename, refactor or migration). Nothing stores, registers or caches a string this phase renames.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Authorization-id pattern `^RSA-[A-Z0-9][A-Z0-9-]{2,62}$` and `record_kind` const `RUN_SERVICE_AUTHORIZATION` are illustrative names | Reason-code design | None functionally; planner may rename. The disjointness property is what matters |
| A2 | `SVC_CLOCK_INSTANT_INVALID` as a sixth stage-3 code outside "the five" is acceptable to the developer | Reason-code design | If the developer reads "exactly five" as the whole stage, fold it into `SVC_AUTHORIZATION_MALFORMED` (still one leg, still distinct) |
| A3 | Id-mismatch maps to ABSENT rather than OUT_OF_SCOPE or MALFORMED | Reason-code design | A reviewer may prefer another code; any choice needs exactly one leg and a stated reason |
| A4 | Sorting `control_ids` inside the identity tuple is wanted | Code examples | If the developer wants order to be part of identity, drop the sort and require the approved order in stage 2 |
| A5 | Per-module intermediate tripwire step (53 after the lifecycle plan, 54 after the request plan) is within D41-13 | Plan breakdown | See Open Question 1 |
| A6 | Shard-6 is the right shard for all new test files | Validation Architecture | D40-12 chooses the lowest recorded seconds; recorded seconds are shard-6 2923.06 < shard-1 2992.53; if a new file's AST floor exceeds shard-6 slack (829) the D5 answer is "next lightest" |

## Open Questions

1. **Per-module tripwire step.** D41-13 rules the end state (54 / 19 names / 35). The modules land in different plans, and the tripwire is red in any commit that adds a module without bumping (Phase 37 bumped in the same commit as each module). Recommendation: bump 52->53 with the lifecycle module and 53->54 with the request module, both edits inside the ruled end state, with the docstring paragraph written once. If the developer prefers a single bump, both modules must land in one plan. This is a planner confirmation, not a new pin.
2. **`fixture_package_launcher.py` is outside D41-15's glob set.** It is Phase 37 certified demo3-layer code (it appears in the tripwire's `new_since_phase_23` and holds `BOUND_AUTHORITY_BLOB`) but matches none of the five globs, so SC5's "certified ... demo3 code are byte-unchanged" is not enforced for it by the ruled pin set. Adding it is an extension of the ruled set; do not add it without the developer's word.
3. **VALIDATED is success-shaped by `is_success_shaped`.** No test applies the ban to lifecycle states today, so nothing fails. If Phase 43's terminal record later runs the ban over state names, VALIDATED will trip it. State names are developer-ruled; flag only.
4. **Unparseable `now` and ledger type.** Recommended above (clock code; `TypeError`); confirm or choose otherwise in the plan.
5. **Calendar-invalid timestamps.** The hand check refuses `2026-02-30T00:00:00Z` (MALFORMED) while the schema accepts it; the agreement test names this as the one allowed direction of disagreement.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare `python`) |
| jsonschema | schema-agreement tests | yes | 4.26.0 | none needed |
| pytest | all tests | yes | 8.4.2 | none needed |
| git (read-only verbs via `demo1a_git_reader`) | D41-15 pin test | yes | local `.git` present; commit `ba327723bc...` is an ancestor of HEAD (`git rev-list HEAD | grep -cx ba327723bc234c68ba6e935f6d896cd445424098` prints 1) | none; the test needs a real `.git` |
| `../ems` sibling checkout | not required by this phase's new tests | n/a | -- | DEMO-0 provenance tests read it and fail independently of this phase (project memory) |
| Network / GitHub / credential | none | not used | -- | fixture-only (CLAUDE.md Scope) |

**Missing dependencies with no fallback:** none.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is included.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 under `./.venv/Scripts/python.exe` (3.12.10) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`); `.planning/config.json` `workflow.test_command` = `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_<file>.py` |
| Full suite command | The governed six-serial-shard run (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, ~5.5 h). Not part of this phase's plan; the developer decides |

Only one pytest process at a time; check `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 first; background any run over a minute; never judge a run through a pipe.

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| SVC-01 | Both schemas closed and every string constrained | unit | `... tests/test_run_service_request.py::test_both_schemas_are_closed_and_every_string_is_constrained` | Wave 0 (new) |
| SVC-01 | Each bound field and each EMS sub-field refused with its own code for every degenerate value; unknown field refused (root and pin) | unit (parametrised from schema properties) | `... tests/test_run_service_request.py::test_each_field_degenerate_value_is_refused_with_its_own_code` | Wave 0 |
| SVC-01 | Hand checks agree with `run_service_request.schema.json` on the same planted cases, including trailing newline, Unicode digit, tuple-for-array | unit | `... tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema` | Wave 0 |
| SVC-01 | One load-bearing leg per stage-1 code | unit (mutation, in memory) | `... tests/test_run_service_request.py::test_each_request_check_is_load_bearing` and `::test_every_request_code_has_exactly_one_load_bearing_leg` | Wave 0 |
| SVC-01 | Identity digest: canonical form equals `serialize_record`; each tuple member changes it; no volatile key | unit | `... tests/test_run_service_request.py::test_request_digest_agrees_with_serialize_record`, `::test_each_identity_member_changes_the_digest` | Wave 0 |
| SVC-03 | Digest constant equals `document_sha256` of the approved profile; 21 ids equal `[t[0] for t in CONTROL_BINDINGS]` and the profile's control ids; EMS constants equal `CONFIRMED_EMS_PIN` / `BOUND_AUTHORITY_BLOB` / the path | unit | `... tests/test_run_service_request.py::test_injected_constants_equal_their_sources` | Wave 0 |
| SVC-03 | Digest mismatch and control-set mismatch (extra, missing, duplicate each) refused with distinct codes; EMS pin mismatch | unit | `... tests/test_run_service_request.py::test_profile_and_control_set_mismatches_have_their_own_codes` | Wave 0 |
| SVC-03 | No refusal path creates a file | unit | `... tests/test_run_service_request.py::test_no_refusal_path_creates_a_file` | Wave 0 |
| SVC-04 | Five authorization defects give five pairwise-distinct codes; window boundaries; malformed window; consumed id | unit | `... tests/test_run_service_authorization.py::test_five_defects_give_five_distinct_codes`, `::test_window_boundaries_start_inclusive_end_exclusive` | Wave 0 |
| SVC-04 | EMS applicability authority supplied as the authorization is refused; id pattern disjoint from every EMS pin value | unit | `... tests/test_run_service_authorization.py::test_ems_authority_supplied_as_the_authorization_is_refused` | Wave 0 |
| SVC-04 | Hand checks agree with `run_service_authorization.schema.json`; one leg per code; stage order pinned | unit | `... tests/test_run_service_authorization.py::test_hand_checks_agree_with_the_authorization_schema`, `::test_every_authorization_code_has_exactly_one_load_bearing_leg`, `::test_stages_run_in_the_ruled_order` | Wave 0 |
| SVC-05 | Lifecycle purity exact `{__future__, typing}`; request exact `{__future__, typing, json, hashlib, re, datetime}`; planted impure modules rejected | gate | `... tests/test_run_service_gates.py` and `tests/test_run_service_request_gates.py` | Wave 0 |
| SVC-05 | Network-free closure for every `run_service_*.py`; planted direct, aliased, local, transitive and dynamic violations each reported | gate | `... tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` | Wave 0 |
| SVC-05 | Certified blobs equal the opening-commit blobs; glob set equals the set at that commit; planted drift reported | pin | `... tests/test_run_service_pins.py` | Wave 0 |
| LIFE-01 | Every ordered pair (81) classified; planted unclassified and planted accepted-illegal each reported; BLOCKED refused after consumption, FAILED before | unit | `... tests/test_run_service_lifecycle.py::test_every_ordered_state_pair_is_classified` | Wave 0 |
| LIFE-01 | State is a fold over a tuple; illegal step refuses the whole derivation; empty tuple is RECEIVED; no state spells an outcome token | unit | `... tests/test_run_service_lifecycle.py::test_state_is_a_fold_over_the_entered_states` | Wave 0 |

### Sampling Rate
- **Per task commit:** the plan's own new test file (quick run command), a few seconds each; the pin test is the slowest (reads ~44 blobs and walks a 2,431-path tree).
- **Per plan merge:** all `tests/test_run_service_*.py` plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`, and, **after the plan's commit**, `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` and `tests/test_lint_line_length_regression.py` (both read tracked state).
- **Phase gate (before `/gsd-verify-work`):** the affected-sweep set below, in the background, then the post-commit nodes. Measured in the scratch copy: the first group ran 196 tests in 53 s; the second group (3,647 tests, ~6 min) is dominated by `test_demo0_*` and `test_demo3_*`.

Affected-sweep set (every file that globs `src/hayes_verify`, `schemas` or `tests`, or pins what they read):
`tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_demo0_*.py tests/test_demo2_layer_confinement.py tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo3_debt_suite_measurement.py tests/test_aa4_suite_offline.py tests/test_aa4_launcher_purity.py tests/test_aa4_one_run_authorization_artifact.py tests/test_d8_closure_records.py tests/test_aa4_run_record_sink.py tests/test_portfolio_purity.py tests/test_stream_identity_authority.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py`
Run every `tests/test_demo0_*.py` (project standing lesson); in the real repo two `test_demo0_summary` provenance failures can recur because they read live EMS HEAD, independent of this phase.

### Wave 0 Gaps
- [ ] `tests/test_run_service_pins.py`, `tests/test_run_service_lifecycle.py`, `tests/test_run_service_gates.py`, `tests/test_run_service_request.py`, `tests/test_run_service_request_gates.py`, `tests/test_run_service_authorization.py` -- all new
- [ ] `tests/suite_shards.json` and `tests/suite_estimates.json` -- one entry per new test file, same commit as the file (estimate = seconds of the file's own single-file run, with its summary line; entries sorted by path)
- [ ] Framework install: none

## Security Domain

`security_enforcement` is not set to false in `.planning/config.json`, so this section is included.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | Phase has no identity or credential handling (CLAUDE.md Scope) |
| V3 Session Management | no | -- |
| V4 Access Control | yes | Run authorization check: scope object must equal the request; EMS authority never accepted as run authorization (structural, tested) |
| V5 Input Validation | yes | Closed schemas (`additionalProperties: false`, required == properties, every string pattern/const/enum) plus hand-coded strict checks proven to agree with them |
| V6 Cryptography | partly | sha256 identity via `hashlib`; no key material, nothing hand-rolled (sha1 appears only to compute git object ids in the pin test, not as a security control) |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Fail-open on absent/None/empty/wrong-typed field | Tampering / EoP | Degenerate-value matrix generated from schema properties (named test below) |
| Regex semantics gap (`$` before trailing newline, Unicode digits) | Tampering | `fullmatch`, `[0-9]`, `maxLength`, agreement test with planted cases |
| Clock in the check | Tampering | `now` is an argument; closure pin forbids `time`/`datetime.now` imports of anything else; test plants a malformed `now` |
| Ledger default-to-empty | EoP | Non-frozenset ledger raises `TypeError` |
| Authority confusion (EMS pin read as run authorization) | Spoofing / EoP | Disjoint shapes and id pattern; cross-supply refused |
| Hidden I/O in a pure module | Tampering / Information disclosure | Exact closure pin + no-file-created test |

## Threat model candidates (CLAUDE.md rule: every `mitigate` row names its enforcing check)

Names are proposed; the creating plan is the task that must write the check. A row is invalid if the named test does not exist or is not created by a task in the same plan.

| ID | STRIDE | Threat | Disposition | Mitigation Plan (enforcing check; creating plan) |
|----|--------|--------|-------------|---------------------------------------------------|
| T-41-01 | Tampering / EoP | A bound field accepted when absent, None, empty, wrong-typed, bool-as-str or malformed | mitigate | `tests/test_run_service_request.py::test_each_field_degenerate_value_is_refused_with_its_own_code`, parametrised from `schema["properties"]` with `assert set(params) == set(schema["properties"])`; plan 41-03 |
| T-41-02 | Tampering | Hand-coded checks drift from the closed schemas (trailing newline, Unicode digit, tuple-for-array, calendar-invalid time) | mitigate | `test_hand_checks_agree_with_the_request_schema` (41-03) and `test_hand_checks_agree_with_the_authorization_schema` (41-04), both running `Draft202012Validator` on the same planted cases with a named `HAND_STRICTER_THAN_SCHEMA` set |
| T-41-03 | Spoofing / EoP | EMS applicability authority accepted as a run authorization | mitigate | `tests/test_run_service_authorization.py::test_ems_authority_supplied_as_the_authorization_is_refused` and `::test_authorization_id_pattern_is_disjoint_from_every_ems_pin_value`; plan 41-04 |
| T-41-04 | Tampering | Expired, not-yet-valid or window-less authorization accepted; boundary off by one | mitigate | `::test_window_boundaries_start_inclusive_end_exclusive`, `::test_a_missing_or_unparseable_window_is_malformed_never_valid`, `::test_an_unparseable_now_is_refused`; plan 41-04 |
| T-41-05 | EoP | Consumed authorization accepted because the ledger input is absent or mistyped | mitigate | `::test_an_id_in_the_consumed_set_is_refused`, `::test_a_ledger_that_is_not_a_frozenset_is_a_type_error`; plan 41-04 |
| T-41-06 | Tampering / Info disclosure | A refusal path writes a file or reads the environment | mitigate | `test_run_service_request_gates.py::test_request_module_closure_is_exactly_the_declared_set` (no `os`/`pathlib`/`io`; `dynamic == []`) and `test_run_service_request.py::test_no_refusal_path_creates_a_file`; plan 41-03 |
| T-41-07 | Tampering | Lifecycle table accepts an illegal transition (BLOCKED after consumption, FAILED before it, out of a final, self-pair) or leaves a pair unclassified | mitigate | `tests/test_run_service_lifecycle.py::test_every_ordered_state_pair_is_classified` with `::test_the_totality_check_fires_on_a_planted_unclassified_and_a_planted_accepted_pair`; plan 41-02 |
| T-41-08 | Tampering | Current state read from a mutable status file | mitigate | `test_run_service_gates.py::test_lifecycle_module_closure_is_exactly_future_and_typing` plus `test_run_service_lifecycle.py::test_state_is_a_fold_over_the_entered_states`; plan 41-02 |
| T-41-09 | Tampering | Certified aa4/demo1a/demo1b/demo2/demo3 code or the AA4 sealed-record schema edited | mitigate | `tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`, `::test_the_glob_set_equals_the_set_at_the_v6_opening_commit`, `::test_a_planted_drift_is_reported`; plan 41-01. Command leg: `git diff --stat ba327723bc234c68ba6e935f6d896cd445424098 HEAD -- 'src/hayes_verify/aa4_*.py' 'src/hayes_verify/demo1a_*.py' 'src/hayes_verify/demo1b_*.py' 'src/hayes_verify/demo2_*.py' 'src/hayes_verify/demo3_*.py' schemas/aa4_sealed_run_record.schema.json` prints nothing |
| T-41-10 | Tampering / EoP | A `run_service_*` module reaches a network or process module directly or transitively | mitigate | `test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` with the planted direct, aliased, local, transitive and dynamic cases; plan 41-02 (extended to the request module in 41-03 by `test_run_service_request_gates.py::test_the_request_module_is_in_the_swept_set`) |
| T-41-11 | Repudiation | A gate or a check is disarmed and nothing notices | mitigate | `test_every_request_code_has_exactly_one_load_bearing_leg` (41-03), `test_every_authorization_code_has_exactly_one_load_bearing_leg` (41-04), each with its `legs + (legs[0],)` and `legs[1:]` negative controls |
| T-41-12 | Tampering | The pin set silently shrinks to nothing (empty glob) | mitigate | `test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous` asserts the set is non-empty and at least one file per prefix is present; 41-01 |
| T-41-13 | Tampering | A new module names a spec token or an outcome token and reclassifies a DEMO-0 component or trips the routing sweep | mitigate | `test_run_service_gates.py::test_service_modules_spell_no_discovery_token_and_no_outcome_token` (planted token control included); 41-02, re-run by 41-03 and 41-04 with `tests/test_demo0_component_discovery.py` and `tests/test_demo1a_profile_boundaries.py` |
| T-41-14 | Tampering | A task edits an existing pinned assertion beyond D41-13 | mitigate | Per-commit command: `git show --name-status --format= HEAD` lists exactly the plan's files (dispatch template rule 8), and the only modified pre-existing test files are `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`; a deviation is a developer stop (rule 14) |
| T-41-15 | Tampering | Wrong interpreter shadows `hayes_verify` (T-1-28) | mitigate | Existing `tests/test_aa4_launcher_purity.py::test_first_party_origin_outside_repo_is_rejected`; every plan verify line uses `./.venv/Scripts/python.exe` |
| T-41-16 | Denial | A new test file is left out of the shard manifest | mitigate | Existing `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard`; each plan commits the file and its manifest entry together |
| T-41-17 | Info disclosure | Credential-shaped text lands in a research, plan or fixture file | accept | The existing `tests/test_aa4_suite_credential_sweep.py` covers tracked files; Phase 41 handles no credential and its fixtures carry no token-shaped strings |

There are no human checkpoints in Phase 41. None of these rows rests on agent-authored text.

## Proposed wave and plan breakdown

Strictly serial, because every plan that adds a test file edits `tests/suite_shards.json` and `tests/suite_estimates.json`, and two plans also edit `tests/test_demo1a_profile_boundaries.py` and `run_service_request.py`. Execution is in one working tree (`use_worktrees: false`), so parallel plans touching the same file would race.

| Wave | Plan | Delivers | Requirements | Files created / edited |
|------|------|----------|--------------|------------------------|
| 1 | 41-01 Certified-code pins | D41-15 pin test (three legs), manifest + estimates entry | SVC-05 (pin half) | `tests/test_run_service_pins.py`; edits `tests/suite_shards.json`, `tests/suite_estimates.json` |
| 2 | 41-02 Lifecycle core | Table + fold; totality and split tests; purity gate (exact `{__future__, typing}`); the shared network gate over `run_service_*.py`; token sweeps; tripwire 52->53 with `run_service_lifecycle.py` and the docstring paragraph | LIFE-01, SVC-05 (gates for module 1) | `src/hayes_verify/run_service_lifecycle.py`, `tests/test_run_service_lifecycle.py`, `tests/test_run_service_gates.py`; edits tripwire test, manifest, estimates |
| 3 | 41-03 Request contract | Request schema; request module with stage 1 and stage 2 chains, constants, identity digest, `evaluate_request` skeleton; degenerate-value, agreement, leg, identity and no-file tests; request-module closure pin; tripwire 53->54 with `run_service_request.py` | SVC-01, SVC-03, SVC-05 (gates for module 2) | `schemas/run_service_request.schema.json`, `src/hayes_verify/run_service_request.py`, `tests/test_run_service_request.py`, `tests/test_run_service_request_gates.py`; edits tripwire test, manifest, estimates |
| 4 | 41-04 Run authorization | Authorization schema; stage 3 chain in the request module; five-code, window, ledger, EMS-in-place, agreement and leg tests; phase-gate regression run and post-commit nodes | SVC-04 | `schemas/run_service_authorization.schema.json`, edits `src/hayes_verify/run_service_request.py`, `tests/test_run_service_authorization.py`; edits manifest, estimates |

Notes for the planner:
- A network-import gate and a purity gate must be created in the same plan as their module (SC5). 41-02 does this for the lifecycle module; 41-03 does it for the request module (closure pin in its own file, plus the shared network gate's membership assertion).
- 41-04 edits a module created in 41-03; the closure pin must stay green (the authorization stage uses only the allowlisted imports).
- REQUIREMENTS.md ticks, ROADMAP and STATE are the orchestrator's by hand (project memory on `requirements.mark-complete` and the `state.*` helpers); plans must not call those helpers.
- Estimates: run each new test file alone once, in the background, and copy the summary line and seconds; the file must be listed in the manifest first (the estimates loader refuses an entry for an unknown file).
- Tripwire edit: replace `assert len(outside) == 52` with the new figure, add the name(s) to `new_since_phase_23` (with the `.py` suffix), leave `len(outside - new_since_phase_23) == 35` untouched, and add one docstring paragraph in the Phase 37 style citing D41-13 and the date 2026-10-17. The file is LF-only (0 CRLF), so an `Edit` is safe.

## Developer-stop inventory

**Pins beyond D41-13 that the new modules or schemas turn red: none.** Measured in the scratch copy, with prototypes of both modules and both schemas: the only test that changed from green to red was `test_the_module_scope_figures_are_the_measured_set` (`assert 54 == 52`, the ruled bump). Everything that globs `src/hayes_verify/*.py` or `schemas/*.json` stayed green, namely:
- `test_the_outside_glob_routing_exemptions_are_the_measured_set` (set of 10 unchanged, provided no outcome token), `test_the_consumer_predicate_arms_are_the_measured_set` and both `test_no_*module*_consumes_a_profile*` sweeps (provided no consumer arm);
- `tests/test_demo0_component_discovery.py` (whole file) and `discover_all_components` output (byte-identical);
- `tests/test_demo0_authority_record.py::test_the_activation_fact_guard_reaches_every_production_module` (derives the module list by its own glob, so it covers the new modules and passes);
- `tests/test_demo3_seam_isolation.py` and `tests/test_demo3_debt_seam_and_schema.py` (src-wide name and marker sweeps);
- `tests/test_demo2_layer_confinement.py` (globs `demo2_*`/`demo3_*` only), `tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`;
- `tests/test_aa4_suite_offline.py` and `tests/test_aa4_suite_lint.py` (surface is `aa4_`/`test_aa4_`-named files only);
- schema globs: nothing counts `schemas/*.json`; `test_demo0_component_discovery`'s ambiguous-glob control needs only `>= 2`; `schemas/aa4_one_run_authorization*` and `portfolio_*`/`demo1a_*`/`demo1b_*` globs are prefix-scoped.

Caveat on the measurement: the copy had no `.git` and no `../ems`, so 344 tests fail identically with and without the prototypes (git-dependent). Those 344 cannot show a regression. The git-free discovery equality above covers DEMO-0's use of the source tree; the standing instruction to run all `tests/test_demo0_*.py` in the real repo after the first module lands remains.

**Process requirements the planner must carry into dispatch prompts (not new pins):**
1. Dispatch template rule 4 exceptions for new `src/`/`schemas/` files, the D41-13 tripwire edit, and the D40-12 manifest/estimates edits (Pitfall 11).
2. The HEAD-tree pin `test_the_manifest_untracked_files_are_pinned` is judged only after the commit that adds the test file (Pitfall 7).
3. Open Question 2 (the launcher module outside the pin set) is a developer question, not a planner call.

## Sources

### Primary (HIGH confidence) -- read or executed from source on 2026-10-17
- `src/hayes_verify/aa4_run_record_sink.py` (:101 `serialize_record`), `demo1a_contracts.py` (:274 `CONTROL_OUTCOMES`, :303 `SUCCESS_SHAPED_WORDS`, :515-524 canonical/digest), `demo1a_git_reader.py` (:102 verbs, :421 `walk_blobs`, :534 `read_blob_bytes`), `demo0_component_discovery.py` (:190-420 items 1-16), `demo3_fixture_run.py` (:64-73, :501), `demo3_control_collectors.py` (:46-68), `aa4_run_orchestration.py` (:822-940), `aa4_fixture_evidence_provider.py` (:178 `normalize_utc_instant`)
- `tests/test_aa4_launcher_purity.py` (:36-158), `test_portfolio_purity.py`, `test_demo2_layer_confinement.py`, `demo3_schema_checks.py`, `test_demo1a_profile_boundaries.py` (:440-1130), `test_demo3_seam_isolation.py`, `test_demo3_debt_seam_and_schema.py`, `test_demo3_debt_pins.py` (:225-300), `test_demo3_debt_suite_measurement.py`, `test_demo3_chain_load_bearing.py`, `test_demo3_fixture_run_seal.py`, `test_demo3_fixture_run_entry.py`, `test_demo1b_consumption_record.py` (:640-1200), `test_aa4_suite_offline.py` (:311-600), `test_aa4_suite_credential_sweep.py`, `test_lint_line_length_regression.py`, `test_d8_closure_records.py` (:1020-1085), `test_aa4_one_run_authorization_artifact.py`, `test_suite_shard_partition.py`, `test_suite_shard_six_tools.py`, `test_suite_shard_six_measurement.py`, `test_suite_shard_completeness*.py`
- `schemas/aa4_one_run_authorization.schema.json`, `docs/demo3/RUN_AUTHORIZATION_REQUEST.json` and `.schema.json`, `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json`, `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `docs/demo1a/DEMO_1A_CERTIFICATION.json`, `tests/suite_shards.json`, `tests/suite_estimates.json`
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`, `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/phases/40-six-shard-governed-suite/40-CONTEXT.md` (D40-09..12), `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` (Phase 41-45), `.planning/v6.0-MILESTONE-START-RULINGS.md`, `.planning/research/v6.0/PITFALLS.md` (7, 10, 11)
- Executed: jsonschema 4.26.0 pattern, bool, tuple and newline behaviour; `import_closure` on prototype modules; blob-map script over `ba327723bc...`; `discover_all_components` hash comparison; pytest runs in the scratch copy (196 tests, then 3,647 tests with and without the prototypes; failure sets identical at 344 ids; shard-manifest simulation with one extra test file)

### Secondary / Tertiary
- None. No web source was needed; no claim rests on training data alone.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- stdlib only; versions read from the venv.
- Architecture: HIGH -- every precedent read from source; prototypes ran against the real gates.
- Pitfalls: HIGH for the measured ones (1, 2, 7, 8, 9, 10); MEDIUM for the reason-code naming (planner discretion, labelled A1-A4).
- Glob-sensitivity ("no further developer stop"): HIGH for the swept tests listed; the 344 git-dependent tests in the scratch copy are not evidence either way and are covered by the standing real-repo run.

**Research date:** 2026-10-17
**Valid until:** 2026-11-16 (the repository is stable; re-check if `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json` or any pinned `aa4_*`/`demo*` file changes before planning)
