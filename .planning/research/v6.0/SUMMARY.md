# Project Research Summary -- v6.0 DEMO-4

**Project:** hayes-verify, milestone v6.0 DEMO-4 (Generalized Assessment Run Service)
**Domain:** fail-closed governed repository-assurance engine; a fixture-only, file-backed run service (Python library plus one `-m` CLI, JSON on stdout, no listener)
**Researched:** 2026-10-13
**Confidence:** MEDIUM-HIGH. Repo facts are HIGH (read from source with file:line). The new-component design is MEDIUM (design judgement, labelled [design]/[pattern] in the sources). Windows/NTFS edge behaviour is MEDIUM-LOW where it rests on training knowledge. No pytest was run and no live run happened in any research file.

Source files: `.planning/research/v6.0/STACK.md`, `FEATURES.md`, `ARCHITECTURE.md`, `PITFALLS.md`. Governing records: `.planning/v6.0-MILESTONE-START-RULINGS.md` (Q1-Q8), `.planning/RESHARD-RULINGS-2026-10-13.md` (RS1-RS4), `CLAUDE.md`. Nothing here contradicts or extends those rulings.

## Executive Summary

v6.0 is not a new product. It wraps primitives that already exist (the demo3 21-control chain, the demo1b read-only transport, the exclusive-publish idiom `mkstemp` + `fsync` + `os.link`) in one run-service transaction. The transaction has a request, an authority check, exact target/SHA binding, an immutable manifest, an append-only event log, and a terminal record that accounts for all 21 controls on every path. The researchers agree on the core shape: the service adds no dependency (`git diff --quiet -- pyproject.toml` can stay green), it stores every fact as a write-once file published by `os.link`, and it derives state by reading the directory instead of mutating a status file. Single-use, "terminal sealed once" and "manifest immutable" become one filesystem mechanism that a second publish visibly refuses.

The first phase is ruled (re-sharding to six shards, Q1/RS2/RS3). The last is ruled (a blocking human gate, Q6). Between them the researchers converge on this order: contract and pure core, then store and lifecycle, then terminal records and the fixture-run entry, then idempotency/single-use/retry/resume with a crash matrix, then the live entry. The live entry is the riskiest part. The demo3 layer is fixture-marked in four code places plus a schema, so "wire demo3 to the live transport" is not a thin wire (ARCHITECTURE s0.1). It is the one decision that must go to the developer before requirements are final.

The top risks are governance, not technology. (1) Every new `src/hayes_verify` module trips a developer-ruled tripwire (`len(outside) == 52`, `test_demo1a_profile_boundaries.py:1117`), and the module naming prefix decides which gates see the module. (2) Re-sharding forces edits to existing pinned assertions, which are the developer's to rule on, and one of those edits (`test_demo3_debt_suite_measurement.py`) is not yet verified. (3) A network-capable module outside the `demo1b_*`/`aa4_*`/`demo2_*`/`demo3_*` globs is swept by no existing test, so the "no network reachable" claim needs a new gate created in the same plan (CLAUDE.md threat-model rule). (4) Idempotency-key, single-use and crash-window errors are exactly the "mitigate with no enforcing check" class that Phase 1 and Phase 39 shipped. This synthesis does not headline agreement that is not there. The researchers disagree on a number of design points, listed in the section "Where the researchers disagree or leave open".

## Key Findings

### Recommended Stack (STACK.md)

Add nothing. The repo already holds the primitive a single-use, never-overwrite, crash-safe record needs (`demo1b_run.py:260-294` `write_consumption_record`; `demo1a_assessment_package_writer.py:327-374` `_atomic_write_bytes`). The run store is a new module reusing the idiom.

**Core technologies (all existing):**
- Python >=3.11 (venv 3.12), invoked only as `./.venv/Scripts/python.exe` (`pyproject.toml:10`; T-1-28).
- `jsonschema` `>=4.23,<5` (`pyproject.toml:12`): closed Draft 2020-12 schemas (`additionalProperties: false` plus a negative control) for request, authorization, manifest, event and terminal record.
- stdlib `os.link` (exclusive publish), `tempfile.mkstemp` (O_EXCL), `os.fsync` after `flush`, `hashlib.sha256`, `json` (canonical bytes, binary-mode writes, LF), `argparse`, an injected `clock` (pattern `demo1b_run.py:297-313`).
- `aa4_run_record_sink.record_sha256` / `serialize_record` (`aa4_run_record_sink.py:112-116`, `:101`) for digests and canonical bytes.

**Rejected, with reasons in STACK.md:** any HTTP framework (Q4); `sqlite3` (governance grounds, not technical impossibility); `msvcrt`/`fcntl`/`portalocker`/`filelock` (a lock that frees on crash is the property single-use must not have); retry/backoff libraries; workflow engines; pydantic/attrs; `pywin32`; `atomicwrites`; `os.replace` for immutable records; `pytest-xdist`/`-split`/`-shard`/`-timeout`/`-randomly`; an existence pre-check as the enforcement (TOCTOU).

**Shard tooling needs code changes, not dependencies** (`scripts/suite_shard_tools.py`, 336 lines): `_cmd_assign` calls `assign(seconds)` with the default count of 3 (`:263`, `assign` at `:82-91`); `assign` takes one `--junit` (`:315`, required); `file_seconds_from_xml` at `:94`; `compare`/`collect-check` already take repeatable `--shard` (`:325`, `:329`); `_manifest_dict` (`:242-250`) already emits `shard-{i}` for any count.

**Documented limits (accept, do not claim away):** no automatic lock release on crash; no directory-entry durability on power loss on Windows; hard links need local NTFS (a link failure must map to a named write-failed refusal, never fall back to `os.replace`); possible AV/indexer `PermissionError` (ASSUMPTION), with no retry-with-sleep loop.

### Expected Features (FEATURES.md)

Seven categories. The key point for the roadmapper is the "exists vs new" table: the leaf primitives exist, while lifecycle, request identity, a general authorization object, terminal records with 21-row accounting, and per-authorization consumption are all new.

**Must have (table stakes):**
- SHARD (ruled): six-shard manifest and tool, supersession of the Phase 33/39 pins by a stated decision, six real serial measurements each under 3600 s in a new record beside `SUITE-MEASURE-PHASE-39.json`.
- CONTRACT: closed request schema; plan validation (profile through the Phase 23 gate plus an equality check against the 21 bound controls); authority check; exact target/SHA binding; a creation-time immutable manifest (do not overload the finish-time `run_manifest`, `demo1a_run_entrypoint.py:470-479`); one `-m` command with a disjoint exit-code table; a result envelope distinct from the package.
- LIFECYCLE: closed state enum plus a legal-transition table tested pair by pair; append-only sequence-numbered event files; state derived by replay; request-derived `run_id` (demo1a's id is clock-prefixed, `:391-409`).
- TERMINAL: a new record kind with 21 `control_accounting` rows on every stop, `source_accounting` for the six evidence classes, `known_limitations` including a fixture statement, and a schema-level count invariant. Invariants I1-I6, including the cardinality quarantine pin of the AA4 files.
- IDEMPOTENCY / SINGLE-USE: request key plus canonical digest; same key and same digest returns the stored outcome (reuse, not re-run); per-authorization exclusive consumption record; expired or consumed authority refused before any side effect.
- RETRY/RESUME: a written decision table exposed as a pure `classify_resubmission`; crash matrix at each write boundary; a fixture transport that counts calls and asserts zero on resume.
- LIVE-ENTRY: recorded-transport fixture; path allowlist at the service boundary; hard no-live guard; the CLI must have no mode that constructs `make_fetch` or reads the credential variable.
- GATE: review packet, verbatim ruling record, a gate test that fails while the checkpoint is unperformed, nothing prepared or started.

**Should have (differentiators):** hash-chained events; a read-only `status`; reason-precedence tiers (`SVC_`-prefixed vocabulary); fixture-run versus recorded-transport parity test; retained-response linkage; a rejected-request journal (needs a ruling, below); an authorization-provenance field.

**Defer / out (all four files agree):** HTTP and UI (DEMO-6), score/reporting/export (DEMO-5), review dispositions (DEMO-7), AA4/Bluto recovery, setting any EMS value, the GATE-02 draft amendment, any live run.

**Anti-features carried from FEATURES.md:** mutable `status.json`; cancel/abort; deletion or GC of runs; background retry or backoff; `--force`/`--overwrite`/`--resume-anyway`; any `--live` flag or env-driven switch; a compliance score or pass percentage; reusing `PASS` for "ran with no error"; fixtures resembling `AA4-BLUTO-ONE-RUN-002`.

### Architecture Approach (ARCHITECTURE.md)

A pure lifecycle core, a single write-capable store module, an impure shell composing the unchanged demo3 chain, and one quarantined live-entry module. Four new modules, all named `run_service_*`, because `demo1b_*`, `aa4_*`, `demo2_*`/`demo3_*` each trip a different existing gate (ARCHITECTURE s0.3). No existing `src/hayes_verify` module is modified under the recommended design; Phase 40 alone edits existing files (tool, manifest, four test files, two procedure docs).

**Major components:**
1. `run_service_lifecycle.py` (pure, closure exactly `{__future__, typing}`): states, transition table, request/authority/target predicates, idempotency and resume decisions, manifest and terminal builders, 21-row accounting. It spells no per-control outcome token (the routing-exemption set is pinned at 10, `test_demo1a_profile_boundaries.py:1048-1053`).
2. `run_service_store.py` (impure): the whole write capability: exclusive create, `authorizations/<id>.spent.json`, `index/<request_digest>.json`, `runs/<run_id>/{request,manifest,events/NNNN-STATE,terminal}.json`. Root required and injected, with protected-root refusals reusing `demo3_fixture_run.output_refusal`.
3. `run_service.py` (impure shell): library `execute(...)` plus `main(argv)`; composes lifecycle, store and `demo3_fixture_run.build_document`/`seal_document` (`:509`, `:713`); reads no environment.
4. `run_service_live_entry.py` (impure, network-reachable by import): the only importer of `demo1b_github_transport`; no `main`, no `__main__`; library only.
5. Five closed `schemas/run_service_*.schema.json` files.

Unchanged and composed: `demo3_*`, `demo2_*`, `fixture_package_launcher.py`, `demo1a_*`, `demo1b_*`. `aa4_*` is untouched and not imported except `serialize_record`, which has precedent at `demo3_fixture_run.py:34`.

**Network-confinement finding.** No existing test stops a neutrally named module importing `demo1b_github_transport` (`_NETWORK_CAPABLE_MODULES` is stdlib heads only, `test_aa4_suite_offline.py:311-325`; demo1b confinement applies to `demo1b_*` files, `test_demo1b_phase30_governance.py:626-650`). ARCHITECTURE s4.4 lists five new gates to create; PITFALLS Pitfall 6(b) reaches the same finding independently.

### Critical Pitfalls (PITFALLS.md; every Prevention is a proposed test, none exists yet)

1. **Idempotency key omits a decision input or includes a volatile one** (Pitfall 1). The repo's own run-id suffix covers 3 of at least 7 inputs (`demo1a_run_entrypoint.py:375-409`). Prevention: one `DECISION_INPUTS` tuple; full sha256; `test_every_request_field_the_decision_reads_is_in_the_key`; same key with different body is a conflict.
2. **TOCTOU and crash windows between consume, run and seal** (Pitfall 2). `os.link` is the enforcement (`demo1b_run.py:260-294`); the v4.1 consume-then-fail window is disclosed as P31R2-CR-01 (`:590-601`). Prevention: one publish function; AST ban on `replace`/`rename`/`write_text`; named crash points with injected faults; orphan temp files reported as residue, never read as records.
3. **Resume re-reads mutable inputs** (Pitfall 3). Prevention: manifest freezes every input digest; resume is verify-then-continue with `RESUME_INPUT_DRIFT`; resumed bytes equal uninterrupted bytes.
4. **Terminal record drops controls, or blocked equals failed** (Pitfall 4). Today `_result_count_expected` checks 21 only on the success path (`demo3_fixture_run.py:314-321`) and several failure paths leave no record (`demo1b_evidence_acquisition.py:1278-1299, 1335-1344`). Prevention: accounting built from the profile, not from results; code-to-kind table completeness; schema `oneOf` with a negative control.
5. **Retry turns BLOCKED into a second attempt that consumes authority** (Pitfall 5). Prevention: rules R1-R3 (BLOCKED final; retry never consumes; pre-consume stops leave the store byte-identical).
6. **Live entry proven on a fixture seam that never touches the live path, or unswept** (Pitfall 6). The demo3 seam stubs every provider (`demo3_fixture_run.py:346-422`). Prevention: replay through `make_fetch` under the netblock plugin; new allowlist sweep with planted-module negative controls; `git diff --quiet` on both orchestrators.
7. **Re-sharding** (Pitfall 8): quiet edits to pinned Phase 39 assertions (8c); zero-weight untimed files piling onto one shard (8d); circular `unsharded_collected` (8b); order dependence (8a).
8. **Store inside the repo trips whole-repo walkers** (Pitfall 9). `.gitignore` is a pinned population path; do not edit it.

Moderate and minor pitfalls (gates probed with wrong values rather than MISSING/EMPTY; expiry and clock; exit-code collisions; Windows names; CRLF; plan-level governance; stale digests; helper side effects) are in PITFALLS.md Pitfalls 10-15 and the minor list; the roadmapper should treat them as per-plan checklist items, not phase drivers.

## Where the researchers disagree or leave open

This section is the most important correction to a naive reading. Nothing here is decided by this synthesis. Where something is the developer's to rule, the options are presented neutrally; a researcher's recommendation is attributed to that researcher.

### A. Disagreements between the research files

| # | Topic | What each file says | Note |
|---|---|---|---|
| D1 | Retry of BLOCKED/FAILED | FEATURES: recommends BLOCKED and FAILED both strictly absorbing, "retry" = new request key; keeps attempt-numbered retry as a rejected alternative (FEATURES "RETRY / RESUME / RE-RUN"). ARCHITECTURE s6.3: BLOCKED never retried under the same digest; FAILED retried only when its code is on a declared `RETRYABLE_CODES` tuple, creating `attempt` n+1 under the same run id. PITFALLS R1-R2: BLOCKED final; a FAILED-after-consume or INTERRUPTED run "can be inspected, never re-run under the same authorization". | ARCHITECTURE's FAILED-retry sits uneasily with PITFALLS R2 and with FEATURES (FAILED is post-consumption, authority spent). Resolution is a ruling (FEATURES item 2). |
| D2 | Request identity and conflict | FEATURES: explicit `request_key` plus `request_digest`; same key with different digest is `IDEMPOTENCY_KEY_CONFLICT`. ARCHITECTURE s6.3: index keyed by `request_digest` only; no separate key. STACK: id from `sha256(canonical(request) + target + SHA + authorization id)`. PITFALLS Pitfall 1(d): same key with different body must be refused as a conflict. | With a digest-only index, a changed body is simply a different run, so the PITFALLS conflict test has nothing to fire on. Requirements must choose one identity model. |
| D3 | `run_id` truncation | ARCHITECTURE: `run_id = "SVC-" + request_digest[:16]` (`s3`, `s6.3`). PITFALLS Pitfall 1(c): never truncate the key, and names the existing 8-hex suffix as a collision hazard. | 16 hex is 64 bits, not 32, but it is still a truncation. PITFALLS prescribes the full sha256 as the key; whether the directory name may be a prefix while the index holds the full digest is unstated. |
| D4 | Default location of the run store | FEATURES: "injected argument defaulting under the already-ignored `evidence/` tree (check before assuming)". STACK: keep the store "under the repo/`evidence/` tree on the same volume" but the live `evidence/` tree "must not be written in v6.0". ARCHITECTURE s6.2 and PITFALLS Pitfall 9: root required, no default, tmp-path only; `evidence/` and `generated/` are refused by `demo3_fixture_run.PROTECTED_DIRECTORY_NAMES` (`:77`, `:627-649`). | FEATURES' `evidence/` default conflicts with the demo3 protected-tree refusal that ARCHITECTURE and PITFALLS cite. FEATURES itself flags this as item 6. |
| D5 | Reuse of the exclusive-publish code | STACK: generalize the consumption-record path parameters, "do not fork the logic". FEATURES: do not reuse `demo1b_run`'s global path or constants; the writer's `_atomic_write_bytes` is private and `demo3_fixture_run.py:729` already imports it by that name (ruling item 1). ARCHITECTURE s6.3 and s9: copy the pattern, do not import; `demo1b_run` is unimportable (environment/print row at `test_demo1b_phase30_governance.py:61-67`, and the consumption-record sweep). PITFALLS Pitfall 2: "import the writer's helper or copy its tests". | Four positions. Importing `demo1b_run` is ruled out by ARCHITECTURE and FEATURES; whether to call the private writer helper, add a public wrapper to a certified file, or copy the idiom is open. |
| D6 | Does the live-entry module have a CLI? | ARCHITECTURE: `run_service_live_entry` has no `main` and no `__main__`; library only (Q4: one command); five gates enforce it. FEATURES: the CLI has no mode that constructs `make_fetch`. PITFALLS Pitfall 6 prevention 1 and 7: "exactly one small `-m` module composes `make_fetch` with the core" and a `test_live_entry_main_is_unreachable_without_the_credential_variable`. | PITFALLS assumes a second module with a `main`; ARCHITECTURE and FEATURES forbid it. The Q4 ruling says one command. This must be settled in requirements. |
| D7 | What "live" mode does in the contract | FEATURES: request mode `recorded-transport` is the only transport mode the CLI accepts; `live` is a reserved enum value that always yields BLOCKED `LIVE_MODE_NOT_AUTHORIZED`. ARCHITECTURE s4.4: the authorization `mode` enum is `{FIXTURE, RETAINED_REPLAY}` and a `LIVE` value is rejected by the schema enum. | Different mechanisms (a governed terminal BLOCKED record versus a schema-level rejection) and different enum names. |
| D8 | Meaning of "authority check" | FEATURES: a new general authorization object (window, scope, status, not consumed). ARCHITECTURE s2.1: the authority check is `fixture_package_launcher.resolve_real_applicability` (21 stamped records from the pinned EMS authority blob), injected as a seam, plus a separate authorization schema with a window. PITFALLS Pitfall 6(d): stand-in-stamped applicability must be refused on a live path. | FEATURES and ARCHITECTURE use "authority" for different things (authorization-to-run versus EMS applicability authority). Requirements should name them separately. |
| D9 | Terminal states and accounting vocabulary | FEATURES: BLOCKED / FAILED / COMPLETED; row state `NOT_EVALUATED`, outside the six `CONTROL_OUTCOMES` (`demo1a_contracts.py:274-281`); per-state counts plus `not_evaluated`. ARCHITECTURE: SEALED / BLOCKED / FAILED; rows carry `source_status` including `NOT_REACHED`, with the outcome an opaque pass-through. PITFALLS: `accounting_state` in `EVALUATED` / `NOT_REACHED` / `NOT_EVALUATED_BLOCKED`. | Three vocabularies for one idea. Also a tension: FEATURES wants per-outcome counts in the record, while ARCHITECTURE s2.1a forbids the pure module from spelling outcome tokens and wants counts keyed from data. |
| D10 | Consumption point | FEATURES: after all network-free validation, immediately before the first side effect (recommended; new decision parallel to `demo1b_run.py:16-19`); BLOCKED consumes nothing, FAILED does. ARCHITECTURE: `AUTHORIZED` state is the consumption point, "before any acquisition", the v4.1 decision (`STARTED_BEFORE_ANY_REQUEST`, `demo1b_run.py:134-140`). PITFALLS R2: "once per authorization id, on first acceptance". | Closely aligned in intent. The exact boundary ("first acceptance" versus "before first side effect") and the write order (FEATURES: manifest, RECEIVED, validation events, consumption record, CONSUMED event) are not identical across files. |
| D11 | Concurrency testing | PITFALLS: two threads on a barrier over `consume`, repeated 50 times. ARCHITECTURE s6.3: "no threads in the pure suite"; two sequential racers are the checkable form; real concurrency is a stated limit. | Different test designs for the same claim. |
| D12 | How `compare` works without a baseline | PITFALLS 8a: compare failed ids to the eleven known ids "with the existing `compare` command". ARCHITECTURE s7.1: `compare` requires `--baseline` (`suite_shard_tools.py:175`, CLI `:288-293`, `:324`) and RS3 chose no baseline, so a new additive `verify-union` subcommand is needed; `KNOWN_FAILED_IDS` has 9 (`:56`) plus the two S13 timeout ids (`test_demo3_debt_suite_measurement.py:304-305`). | ARCHITECTURE read the CLI; PITFALLS' wording does not reconcile with it. Not stated in RS rulings. |
| D13 | Estimate for the ~300 untimed tests | STACK: median measured time or a fixed constant, recorded as "estimated", one rule pinned by test. ARCHITECTURE: a new `--estimate path=seconds` input. PITFALLS 8d: an explicit estimates map with a reason per file, and refuse a zero-weight file without one (the tool seeds unseen files at 0.0, `:97`, so all land on the same lightest shard). | Compatible in spirit, different mechanisms. STACK calls the rule "a requirements decision". |
| D14 | Hash-chained events | FEATURES: differentiator. PITFALLS Pitfall 3 prevention 5: required (each entry records the digest of the previous one). ARCHITECTURE: not mentioned. | Optional versus required. |
| D15 | Where idempotency/single-use is built | ARCHITECTURE puts them in P42 with the store and terminal records. FEATURES puts TERMINAL before IDEMPOTENCY, then RETRY and crash matrix as a separate step, and notes a hidden coupling: the terminal record must be designed before the event-log layout is frozen. | This synthesis adopts the FEATURES ordering of concern within a slightly different phase grouping (below). |

### B. Items marked as an assumption, unverified or not found

STACK.md:
- `os.replace` Windows failure modes, AV/indexer sharing violations, and no directory fsync on Windows are training knowledge; the `os.replace` docs section was truncated in the fetch (MEDIUM-LOW).
- Windows ACL inheritance of `mkstemp` files (ASSUMPTION); NTFS-only hard-link requirement is MEDIUM, not re-verified.
- Whether `aa4_run_orchestration.py` is already pure was not checked.

FEATURES.md:
- Not opened: `demo1a_assessment_package_writer.py` beyond grep hits; `demo3_control_collectors.py` and `demo3_control_evaluators.py` bodies; `demo1b_github_transport.py` (so the definition of "List A" is unverified); `demo1b_retained_response_writer.py`; any test file; the Phase 38 run-request record.
- The exact outcome token the demo3 evaluators emit for missing evidence (`demo3_control_evaluators.py:436,517`) is an assumption.
- The authorization grep count in `demo1a_run_entrypoint.py` was not re-read.
- All [pattern] items (state machine, idempotency-key conflict semantics, event sourcing) are general practice with no external source consulted.

ARCHITECTURE.md:
- "List A paths" was not found as a name in source. ARCHITECTURE infers it denotes the four `RULED_URL_PATTERNS` (`demo1b_github_transport.py:78-83`), hard-bound to `oscarmackjr-twg/RiskMVP` (`:40-41`). FEATURES flags the same gap. Requirements should pin the definition.
- Which tests cover the launcher resolver (`tests/test_demo3_*launcher*`) is [inferred].
- That Phase 33+ shard tests are outside the Phase 27 start-set protected by `test_no_test_function_present_at_the_phase_start_is_missing_at_head` (`test_demo1a_phase27_governance.py:236`) is [inferred], "not verified by `git show`".
- `tests/fixtures/demo1b/transport/recorded_responses.json` covers `README.md` and `ci.yml` blobs (`demo1b_recorded_github.py:32-33`); the 21-control design needs more slots [inferred], so new recorded fixtures are likely.
- Unmeasured: per-shard slack `collected - ast_floor` (the AST floor, `test_suite_shard_partition.py:189-190`); whether the close-run junit classnames map to every file now in the manifest (the tool raises on an unmapped testcase, `suite_shard_tools.py:105-106`).
- Not verified: that every demo3 test file's reproduction command names the netblock; behaviour of any test.

PITFALLS.md:
- The "AA4 exact-cardinality contract" was not located by name (see verified fact 1 below).
- Whether the venv `python.exe` is long-path aware; whether `os.replace` onto a handle-held file raises `PermissionError` here; whether ReFS/Dev Drive hard links behave like NTFS; the exact lowest seam for transport replay (needs a read of `demo1b_github_transport.py`); per-file timing of the two S13 timeout tests.
- `.planning/v5.0-MILESTONE-AUDIT-R2.md` was consulted only through headings and the TD33/TD37/TD38 rows (MEDIUM).

### C. Orchestrator-verified facts (stated as verified)

1. PITFALLS Pitfall 7 says it could not locate the AA4 exact-cardinality contract. FEATURES locates it at `schemas/aa4_sealed_run_record.schema.json`; ARCHITECTURE s5 cites `:64-69`/`:70-74`, FEATURES cites `:64-73`. The orchestrator confirmed `minItems 3` / `maxItems 3` at lines 66-67 and `minItems 5` at line 72. So the PITFALLS gap is closed; PITFALLS' cardinality test can name the schema file. The three line-range citations differ in their bounds but are consistent with those lines.
2. `tests/test_demo3_debt_suite_measurement.py` defines `MANIFEST_PATH` on the working-tree `tests/suite_shards.json` (line 41) and also reads the manifest at `RUN_COMMIT` (lines 470-595). **Which assertions use which is NOT verified.** The three sources conflict here: RESHARD-RULINGS (`:112-115`) hopes the file reads the manifest at `RUN_COMMIT` and tells the phase to check before touching anything; ARCHITECTURE s7.2 states `test_the_measurement_record_holds_the_close_run_figures` (`:308`, calling `snapshot_problems(record, _manifest())` at `:314`, `_manifest()` at `:300-301`) reads the working tree and goes red once the manifest has six shards, while `::test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests` (`:591`, reading via `manifest_files_at` `:482-485`) stays green; PITFALLS 8c cites `RUN_COMMIT` at `:470` and `blob_bytes_at` at `:484` and proposes a guard test. This is phase-level research for Phase 40.

### D. Items needing a developer or planner ruling

Presented neutrally. Researcher recommendations are attributed, not adopted.

**FEATURES' six:**
1. Certified writer access: the service calls the writer's private `_atomic_write_bytes` (precedent `demo3_fixture_run.py:729`), or a public wrapper is added to a certified file, or the idiom is copied (ARCHITECTURE's position; see D5).
2. Retry model: attempt-numbered retry after BLOCKED versus strictly absorbing BLOCKED/FAILED. FEATURES recommends strictly absorbing. ARCHITECTURE describes a `RETRYABLE_CODES` form for FAILED (D1).
3. Consumption point: FEATURES recommends "after all network-free validation, before the first side effect" (D10).
4. Live-entry adapter versus demo3's fixture-prefix source check, without fabricating a prefix (see ARCHITECTURE's three options below).
5. Whether a rejected-request journal (an extra append-only write the exit criteria do not require) is in scope.
6. Name and location of the service run root, and `.gitignore` coverage (D4). Memory notes warn `.gitignore` is a pinned population path.

**ARCHITECTURE's live-entry design choice (three options, s4.3).** ARCHITECTURE recommends C at MEDIUM confidence and asks that it go to the developer at requirements time, before Phase 44 planning.
- **A.** Pattern-copy live siblings of the marker-bearing stack (acquisition, collector slot binding, run assembly) with sibling schemas using `^live_github_api:`. Adds roughly 3-4 large modules, schemas and parallel suites; zero edits to pinned code; honest provenance; largest cost; each module is a tripwire bump.
- **B.** Parameterise the `fixture:` marker in four modules and `docs/demo3/ACQUISITION_OUTPUT.schema.json`. Additive default-preserving edits, but trips `test_demo2_chain_load_bearing.py` (`:278`), `test_demo3_module_surface.py::test_the_seam_marker_and_value_ids_match_the_test_helpers` (`:262`) and schema-builder byte comparisons. ARCHITECTURE advises against it. FEATURES also names parameterising the demo3 check as touching a pinned, certified file.
- **C.** Retain, then evaluate the retained copy as a fixture: stage 1 acquires through `Fetch` and retains with the existing writer; stage 2 materialises a demo3 fixture manifest with `fixture:`-prefixed aliases bound one-to-one to retained ids, and runs `build_document` unchanged. Zero edits to pinned code. Cost, per ARCHITECTURE: the inner document says it is a fixture-run package though its bytes came from a retained live read; provenance is carried by the outer service manifest. If the developer wants the package itself to say "live", ARCHITECTURE says only A is clean.
- Also from ARCHITECTURE s4.2: live records carry no bytes (`build_live_repository_evidence_record` discards the blob), so content must be captured beside the record; four of six evidence classes have no live transport at all, so a live entry can be live for 2 of 6 classes by construction. FEATURES states the same "fabrication risk" if the adapter rewrites source strings.

**Module-scope pin 52 to 56.** `test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` asserts `len(outside) == 52` (`:1117`) and a 17-name `new_since_phase_23` set (`:1102-1119`). Four new modules take it to 56. ARCHITECTURE: each must be pre-registered and bumped with its own developer selection, as Phase 37 did ("Pre-register 2", `:1085-1089`); the lowest viable count is 3 (fold the store into the shell) but that weakens the "only the store writes" proof, and ARCHITECTURE recommends 4. The count (3 versus 4) and the selections are the developer's. Related pinned sets: routing-exemption set of 10 names (`:547-558`).

**Pins that re-sharding must supersede (RESHARD-RULINGS `:98-121`, ARCHITECTURE s7.2, PITFALLS 8c). Each is an existing-assertion edit, and per RS file `:97-101` the plan must name each edit:**
- `tests/test_suite_shard_partition.py`: `SHARD_NAMES` (`:34`, `:98-99`, `:323`), `CEILING_SECONDS = 3600` (`:30`, `:149-150`; already the right threshold), the planted three-shard case (RESHARD cites `:411`; ARCHITECTURE cites the planted `*3` manifests at `:324-334` and `*2` at `:335` inside `test_the_manifest_has_the_pinned_shape_and_three_shards` at `:320`; both ranges are shown).
- `tests/suite_shards.json`: six shards, new `collected`/`seconds`, `unsharded_collected`. Note `test_every_test_file_is_assigned_to_exactly_one_shard` (`:338`) means every later v6.0 test file must be added to a shard in its own commit.
- `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` (`:252`): fails by design on any new figure. ARCHITECTURE: the base-blob half (`:253,255`) stays true; the working-tree half (`:254,256-257`) must be re-keyed. PITFALLS 8c warns that editing `RECORDED_FIGURES` to the new numbers makes the pin say whatever the manifest says.
- `tests/test_demo3_debt_suite_measurement.py` (see verified fact 2).
- `SUITE-SHARD-PROCEDURE.md` and `EXECUTOR-DISPATCH-TEMPLATE.md` (three shards; RS3 departs from the unsharded-baseline step); the guarding test is `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (`:487`).
- `39-DISPOSITION.md` rows TD33-01/02/03: superseded in a new record, not rewritten (pinned by `tests/test_demo3_debt_records.py` `:462-560,768`; `test_demo3_debt_suite_measurement.py` `ROWS_NAMING_THE_RUN_COMMIT` `:649` and `:690`).
- PITFALLS 8c's explicit design fork, for ruling: **(A)** a new manifest path plus a new partition test, leaving the Phase 33 manifest and its pins untouched, but the old partition test (which requires every discovered test file to be assigned) then goes red as soon as any v6.0 test file is added; or **(B)** edit the existing manifest and re-key the named assertions under a recorded ruling, with the old figures kept as a base-blob comparison only. ARCHITECTURE's phase plan is written as (B) without presenting the fork.
- A new record `SUITE-MEASURE-V6-RESHARD.json` (ARCHITECTURE name; RS file only says "beside `SUITE-MEASURE-PHASE-39.json`") with its own judging test.

**Further items surfaced by the synthesis (planner or developer):**
- Whether to add the additive `verify-union` subcommand (D12) and the estimate rule (D13).
- Pin the definition of "List A" (verified-in-source definition is absent; ARCHITECTURE s4.1 inference).
- Identity model, terminal vocabulary, mode enum, `run_id` form and live-module CLI (D2, D3, D6, D7, D9).
- Whether `run_service_*` is the neutral prefix (ARCHITECTURE) or another; PITFALLS notes an unswept name (e.g. `demo4_*`) is silently unguarded.

## External context (not a ruling, not scope)

Per the developer: EMS is drafting an answer to the W1 request. A rule shape is defined in EMS but nothing is published and the pinned EMS authority is unchanged. Three Hayes-side changes (supplying classification facts, reading the new shape, re-pinning) are expected in a later milestone and are not in v6.0. The only v6.0 consequence carried by the orchestrator: the run manifest and the request identity bind the EMS authority pin. FEATURES' manifest field list includes the EMS pin, and PITFALLS' Pitfall 3 and 1 list it among frozen or decision inputs, so the research is consistent with that. Nothing is assumed about the unpublished shape, and v6.0 sets no EMS value.

## Implications for Roadmap

Suggested phase structure (phases number from 40; fixture-only; starts with the ruled re-sharding and ends with the ruled blocking human gate). This departs from ARCHITECTURE's P40-P45 only by splitting P42/P43 along the FEATURES coupling note (terminal record before event layout is frozen) and moving the six-shard re-measurement into the last build phase so the gate phase stays a pure human checkpoint. The grouping is this synthesis's recommendation and the roadmapper may re-cut it.

### Phase 40: Re-sharding (ruled first)
**Rationale:** Q1 and RS2-RS4; every later phase runs the full suite, which at about 85-100 minutes per shard on three shards is impractical.
**Delivers:** additive tool changes (`--shards N`, repeatable `--junit`, an estimate input, `verify-union`), a decision record superseding CARRIED_RESHARD and the TD33 pins, six-shard manifest (`measured:false` first so every committed state stays green, per ARCHITECTURE s7.1), updated procedure and dispatch docs, six serial real measurements at one frozen commit each under 3600 s, a new measurement record, a changed run order versus the Phase 39 close with failed ids compared to the eleven known.
**Addresses:** SHARD.
**Avoids:** Pitfall 8a-8e. Ordering from ARCHITECTURE: tool and tests, then decision record and re-keys (developer-ruled), then manifest and docs, then measurement.

### Phase 41: Contract and pure core (no I/O)
**Rationale:** the store and entry both consume record shapes; schemas first lets goldens exist before writers (ARCHITECTURE). The terminal record schema must be fixed here because the last event cites its digest (FEATURES coupling note).
**Delivers:** five closed schemas with negative controls; `run_service_lifecycle` (pure); transition-table totality test; `DECISION_INPUTS`; purity, no-AA4, no-outcome-token and discovery-token gates; first tripwire bump under a developer selection.
**Addresses:** CONTRACT, LIFECYCLE core, TERMINAL schema, I6 cardinality quarantine.
**Avoids:** Pitfalls 1, 7, 10, 12.

### Phase 42: Store and lifecycle persistence
**Rationale:** the single write-capable module and immutable manifest must exist before idempotency or crash behaviour can be proven.
**Delivers:** `run_service_store` (write-once, protected-root refusals, no delete/overwrite AST gate, store-root-required), creation-time immutable manifest, event files, state derivation.
**Addresses:** LIFECYCLE persistence.
**Avoids:** Pitfalls 2(a,e), 3, 9, 13, 14.

### Phase 43: Terminal records and the fixture-run entry
**Rationale:** the entry composes `demo3_fixture_run` and must seal a 21-row record on every refusal path before idempotency tests can assert about it.
**Delivers:** `run_service.py` (library plus the one `-m` command), seal-on-every-path including the clock-refused case, source accounting, disjoint exit-code table, env-free gate, closure-excludes-transport gate, golden byte-equality.
**Addresses:** TERMINAL, CONTRACT entry.
**Avoids:** Pitfalls 4, 7, 12.

### Phase 44: Idempotency, single-use, retry and resume, crash matrix
**Rationale:** the "no duplicate side effects" exit criterion is only provable once ledger, index, terminal records and entry exist; the consumption record format must be fixed before the crash matrix (FEATURES).
**Delivers:** authorization ledger, request key and digest rules, `classify_resubmission`, expired/consumed refusals leaving the store byte-identical, resume with drift refusal, post-consumption interruption sealing FAILED with a zero-call assertion on a counting fixture transport, crash points injected at each write boundary.
**Addresses:** IDEMPOTENCY, RETRY/RESUME.
**Avoids:** Pitfalls 1, 2, 3, 5, 11.

### Phase 45: Live entry on recorded fixtures, then closing re-measurement
**Rationale:** last build phase: the only phase that needs the live-entry ruling, the only module network-reachable by import. A closing six-shard re-measurement at the final build commit (PITFALLS P-GATE row, ARCHITECTURE s10 threshold of about 3000 s) is a final task here so the gate sees current figures.
**Delivers:** `run_service_live_entry`, capturing `Fetch` and retained-to-fixture materialiser (if Option C), replay through `make_fetch` under the netblock plugin, the five new network gates, recorded fixtures for List A paths, stand-in-stamp refusals, mode enum with no `live`.
**Addresses:** LIVE-ENTRY.
**Avoids:** Pitfalls 6, 7.

### Phase 46: Closing blocking human gate (ruled)
**Rationale:** Q6. `checkpoint:human-verify`, never auto-approvable, never satisfied by agent text; the correct record before it is performed is that it has not been performed.
**Delivers:** review packet, questions put through the orchestrator's own `AskUserQuestion`, verbatim record committed alone, gate test that fails while unperformed (rehearse answered forms in memory first). No run prepared or started; CLAUDE.md unchanged (`git diff --quiet <v6.0 opening commit> -- CLAUDE.md` exits 0).
**Addresses:** GATE.
**Avoids:** Pitfall 15.

### Phase Ordering Rationale
- Re-shard first (ruled), then pure contract before persistence before entry before idempotency before live, because each layer's tests need the previous layer's artifacts and the live entry is the only high-risk, ruling-gated step.
- The live-entry ruling should be requested during requirements (ARCHITECTURE s8), not at Phase 45, because Option A or B turns Phase 45 into a multi-module phase and moves tripwire pre-registration earlier.
- Each phase adds its test files to a shard in the same commit (`test_every_test_file_is_assigned_to_exactly_one_shard`, `:338`) and checks shard slack.

### Research Flags
Phases likely needing deeper research or phase-level care:
- **Phase 40:** measurement and developer-ruled assertion edits. Resolve fact 2 (which assertions use the working tree versus `RUN_COMMIT`), the junit classname mapping, per-shard `collected - ast_floor` slack, and placement of the two S13 timeout tests on different shards.
- **Phase 45:** deeper research if Option A or B is ruled; with Option C, a spike over `tests/fixtures/demo1b/transport/recorded_responses.json` for the 21-control List A coverage, the lowest transport replay seam, and the definition of List A.
- **Phase 44:** the crash-point set and the call-counting fixture transport; no external research, but the retry/resume table needs rulings D1/D10 first.

Standard patterns (skip research-phase): **Phase 41, 42, 43** (exclusive-create and closed-schema idioms are already in the repo, per ARCHITECTURE s8), **Phase 46** (precedent Phase 27/31/38 gate records).

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Stack | HIGH on repo facts and `os.link`/`fsync`/`O_EXCL` availability; MEDIUM-LOW on `os.replace` failure modes, AV sharing violations, directory fsync | Python 3.12 docs fetched; the rest is training knowledge, labelled ASSUMPTION. Rejection of sqlite3 and locks is design judgement (MEDIUM-HIGH). |
| Features | MEDIUM-HIGH | Existing-versus-new read from source; state machine and idempotency conventions are [pattern]; several modules and all tests unopened. |
| Architecture | HIGH on pins and gates read from source; MEDIUM on component design; LOW on shard slack | Design is derived from this codebase's patterns; one file:line claim conflicts with the hand-off and is unverified (fact 2). |
| Pitfalls | HIGH for repo mechanisms, MEDIUM for Windows file-system behaviour | Two MS docs and the Python docs fetched; every Prevention is a proposed, not existing, test. |

**Overall confidence:** MEDIUM-HIGH for the build order and boundaries; MEDIUM for the lifecycle, identity and live-entry designs, which have unresolved disagreements (section above).

### Gaps to Address
- Disagreements D1-D15: settle in requirements; D1, D2, D5, D6, D7, D9, D10 change test and schema content.
- Live-entry option A/B/C: developer ruling before requirements are final.
- Shard re-key edits and the manifest A/B fork: developer ruling in Phase 40, each edit named in the plan.
- Verification of which `test_demo3_debt_suite_measurement.py` assertions read the working tree: Phase 40 research.
- "List A" definition: pin by requirement.
- Windows assumptions (long path, `os.replace`, ReFS, AV): cover by fixture tests where possible, otherwise state as documented limits.
- Every named test in the four files is a proposal; per CLAUDE.md a plan citing one as a mitigation must create it in a task of that same plan, and every `mitigate` row must name its enforcing check.

## Sources

### Primary (HIGH confidence)
- Repository source, test and record files cited by file:line in the four research files, notably `src/hayes_verify/demo1b_run.py`, `demo3_fixture_run.py`, `demo1a_assessment_package_writer.py`, `demo1a_run_entrypoint.py`, `demo1b_evidence_acquisition.py`, `aa4_run_record_sink.py`, `scripts/suite_shard_tools.py`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_pins.py`, `tests/test_demo3_debt_suite_measurement.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_demo1b_phase30_governance.py`, `tests/test_demo1a_profile_boundaries.py`, `schemas/aa4_sealed_run_record.schema.json`.
- `CLAUDE.md`; `.planning/v6.0-MILESTONE-START-RULINGS.md`; `.planning/RESHARD-RULINGS-2026-10-13.md`.
- Python 3.12 `os` docs (`os.link`, `os.fsync`, `os.O_EXCL`), https://docs.python.org/3.12/library/os.html, fetched 2026-10-13 (STACK, PITFALLS).
- Microsoft Learn, "Maximum Path Length Limitation" and MoveFileExW, fetched 2026-10-13 (PITFALLS).

### Secondary (MEDIUM confidence)
- Project memory notes cited by topic in PITFALLS and ARCHITECTURE; `.planning/research/v5.0/*` and `.planning/milestones/v5.0-ROADMAP.md` as history.

### Tertiary (LOW confidence, needs validation)
- General run-service conventions (idempotency-key conflict semantics, event-sourced state, intent-before-action): FEATURES [pattern] items, no external source consulted.
- Windows behaviours marked ASSUMPTION in STACK and PITFALLS.

---
*Research synthesized: 2026-10-13*
*Ready for requirements: yes, after the developer rulings listed under "Items needing a developer or planner ruling" are put*
