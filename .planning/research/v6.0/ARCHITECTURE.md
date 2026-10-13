# Architecture Patterns -- v6.0 DEMO-4 (Generalized Assessment Run Service)

**Domain:** fail-closed governed repository-assurance engine (brownfield Python 3.12; library + one `-m` CLI, no listener)
**Researched:** 2026-10-13
**Overall confidence:** HIGH on what the existing modules, gates and pins say (read from source, file:line cited);
MEDIUM on the new-component design (derived from this codebase's own patterns, labelled **[design]**);
LOW on shard timing slack (no pytest run, per the brief).

Read-only research. No pytest, no network, nothing under `../ems`. Labels: **[read]** = seen in source at the cited
line; **[counted]** = a figure I measured, with the method named; **[design]** = my proposal, not a finding;
**[inferred]** = deduced from read text, not run.

---

## 0. Findings that shape everything else (read these first)

1. **The demo3 layer is fixture-marked end to end, so "wire demo3 to the live transport" is not a thin wire.**
   The `fixture:` source marker is enforced in four places and a schema:
   `demo2_evidence_acquisition.py:119,640-644` (`_every_class_record_is_fixture_marked`, chain position 3 at `:232-244`),
   `demo2_supplied_artifact_seam.py:73,243`, `demo3_control_collectors.py:441,444-457` (slot binding parses the text after
   `fixture:`), `demo3_fixture_run.py:291`, and `docs/demo3/ACQUISITION_OUTPUT.schema.json:42` (`"^fixture:[^ \t\r\n]+$"`).
   The v4.1 live providers stamp `live_github_api:` (`demo1b_live_repository_evidence_provider.py:35,107-110`,
   `demo1b_live_platform_evidence_provider.py:39`). Fed straight into `acquire_six_class_evidence`, every live record
   would be refused `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`. Section 4 gives three options and a recommendation; this is the
   one decision the requirements step must put to the developer.
2. **Every new `src/hayes_verify/*.py` module trips a developer-ruled tripwire.**
   `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` asserts
   `len(outside) == 52` (`:1117`) and a `new_since_phase_23` set of 17 names (`:1102-1119`). I counted 71 non-`__init__`
   modules (`ls src/hayes_verify/*.py` = 72) and 19 `demo1a_*` modules, so 71 - 19 = 52 **[counted]**, matching the pin.
   Phases 29-37 each bumped it under a recorded developer selection (docstring `:1063-1089`). Budget the module count.
3. **Naming decides which gates see a module.** `demo1b_*` is forbidden to the service: `test_every_phase_30_module_imports_only_its_pinned_allowlist`
   asserts `set(_PHASE_30_MODULE_IMPORTS) == set(PHASE_30_MODULES_LANDED) == on_disk` where `on_disk` is the glob
   `demo1b_*.py` minus `demo1b_contracts.py` (`tests/test_demo1b_phase30_governance.py:705-714`); a new `demo1b_*.py` is red.
   `aa4_*` is forbidden too: the AA4 suite gates derive their surface from the `aa4_`/`test_aa4_` prefix
   (`tests/test_aa4_suite_offline.py:524-556`). `demo2_*`/`demo3_*` modules are swept for network-freeness
   (`tests/test_demo2_layer_confinement.py:79-99`, `test_every_demo2_and_demo3_module_closure_is_network_free`), so a module that
   reaches the transport must **not** carry those prefixes. Use a neutral prefix: `run_service_*`.
4. **There is no suite-wide gate that stops a neutrally named module importing `demo1b_github_transport`.**
   `_NETWORK_CAPABLE_MODULES` lists stdlib heads only (`tests/test_aa4_suite_offline.py:311-325`) and is applied to the
   `aa4_` surface (`:565-576`); the demo1b confinement gate applies to files named `demo1b_*` (`test_demo1b_network_capable_imports_are_confined`,
   `test_demo1b_phase30_governance.py:626-650`, sanctioned set `:52-54` = the transport alone). So a `run_service_live_entry.py`
   that imports the transport is **not caught by any existing test**. The mitigation must be a **new** gate created by a task
   in the same plan (CLAUDE.md threat-model rule). Section 5.
5. **The existing re-shard tooling assumes three shards and an unsharded baseline in more places than the rulings list.**
   Section 6 lists them, including one the hand-off did not expect: a Phase 39 test reads the **working-tree** manifest.

---

## 1. Recommended architecture

```
                        request JSON (closed schema)  --+
                        authorization JSON (closed)   --+
                                                         v
 CLI  python -m hayes_verify.run_service  (one command, JSON on stdout)           [IMPURE shell: run_service.py]
        |   injected, zero-argument seams: clock, id/seq source, store, applicability provider, fixture dir
        v
 run_service_lifecycle.py  [PURE: {__future__, typing}]
   validate_request -> check_authority -> bind_target(commit_sha exact) -> decide_next(event_log) ->
   idempotency/retry/resume decision -> build_manifest -> build_terminal(blocked|failed|sealed) -> per_control_accounting(21 rows)
        |  returns decisions + record dicts only; writes nothing, reads nothing
        v
 run_service_store.py      [IMPURE, write-capability module: exclusive-create files only, root confined]
   authorizations/ ledger (O_EXCL) | runs/<run_id>/{request,manifest,events/NNNN-STATE,terminal}.json | index/<request_digest>.json
        |
        v   (composition, unchanged)
 demo3_fixture_run.build_document / seal_document   <- fixture manifest dir (origin FIXTURE)
 demo2_evidence_acquisition -> demo3_control_collectors -> demo3_control_evaluators (inside build_document)

 run_service_live_entry.py [IMPURE, the ONLY module that imports demo1b_github_transport; NO main(), no __main__]
   make_fetch(opener=<required kw>) | RetainedResponseReplay (Fetch-shaped, no network) | live providers (unchanged)
   -> capture bytes -> retain (demo1b_retained_response_writer) -> materialise a demo3 fixture manifest  (Option C, section 4)
```

### Component boundaries (new vs composed vs modified)

| Component | Status | Responsibility | Talks to |
|---|---|---|---|
| `src/hayes_verify/run_service_lifecycle.py` | **NEW, pure** | states, transition table, request/authority/target validation predicates, idempotency + retry/resume decisions, manifest/terminal builders, 21-row accounting. Closure exactly `{__future__, typing}`; spells no outcome token (see 2.1) | none (pure) |
| `src/hayes_verify/run_service_store.py` | **NEW, impure** | the service's whole write capability: exclusive create, atomic publish, listing, read-back, root confinement, authorization ledger | `aa4_run_record_sink.serialize_record` (reuse), `demo3_fixture_run.output_refusal` (reuse) |
| `src/hayes_verify/run_service.py` | **NEW, impure shell** | library entry `execute(request, *, seams) -> dict` + `main(argv)`; composes lifecycle + store + `demo3_fixture_run`; reads env? **No** | lifecycle, store, `demo3_fixture_run`, `demo1a_contracts.document_sha256` |
| `src/hayes_verify/run_service_live_entry.py` | **NEW, impure, network-reachable by import** | builds the transport `Fetch`, the live providers, the retained-response capture, and the retained-to-fixture materialiser. Library only; no CLI in v6.0 | `demo1b_github_transport`, `demo1b_live_*_evidence_provider`, `demo1b_retained_response_writer`/`_replay_provider` (all unchanged) |
| `schemas/run_service_{request,authorization,manifest,event,terminal}.schema.json` | **NEW** | closed (`additionalProperties:false`) contracts; negative control per schema | jsonschema `Draft202012Validator` (already used, `demo3_fixture_run.py:27`) |
| `docs/demo3/*`, `demo3_*`, `demo2_*`, `fixture_package_launcher.py` | **COMPOSED UNCHANGED** | the 21-control chain | -- |
| `demo1a_*`, `demo1b_*` (all, incl. both orchestrators) | **COMPOSED/READ UNCHANGED** | see 2 | -- |
| `aa4_*`, `schemas/aa4_*` | **UNTOUCHED, not even imported** except `serialize_record` | see 5 | -- |
| `scripts/suite_shard_tools.py`, `tests/suite_shards.json`, 4 test files, 2 procedure docs | **MODIFIED** (phase 40 only) | see 6 | -- |

Module count if all four land: **+4 outside-glob modules, 52 -> 56**, each pre-registered and bumped with its own developer selection
as Phase 37 did ("Pre-register 2", `test_demo1a_profile_boundaries.py:1085-1089`). **[design]** Lowest viable count is 3
(fold `run_service_store` into `run_service`) but that destroys the "only the store writes" closure proof (2.2); I recommend 4.

---

## 2. (a) What is composed unchanged, what is new, what (if anything) is modified -- and what pins each

### 2.1 Composed unchanged (call, never edit)

| Module | Used for | What pins it (node ids) |
|---|---|---|
| `demo3_fixture_run.py` (761 lines) `build_document` `:509`, `seal_document` `:713`, `output_refusal` `:700`, `FixtureRunRefusedError` `:134`, `RUN_REFUSAL_CODES` `:89` | the 21-control transaction body; sealing the package file; output-location refusal | `tests/test_demo3_fixture_run_seal.py` (e.g. `test_out_dir_confinement_refusals` `:378`, `test_every_refusal_code_has_exactly_one_load_bearing_leg` `:455`); `test_demo3_fixture_run_entry.py`, `test_demo3_fixture_run_end_to_end.py`; goldens `docs/demo3/FIXTURE_RUN_PACKAGE.json` + `..._TEST_ONLY_ARTIFACT.json` bytes pinned by `tests/test_demo3_debt_pins.py::test_the_reader_the_bound_record_and_the_goldens_are_unchanged_since_base` (`:412`, `PINNED_COUNT = 8` `:293`) |
| `fixture_package_launcher.py` `resolve_real_applicability` `:101` | the **authority check**: 21 stamped records from the pinned EMS authority blob via a local read-only git read | its own tests (`tests/test_demo3_*launcher*`, not enumerated -- **[inferred]**); it lives outside `demo3_*` because it reaches `subprocess` through the git reader (docstring `:12-14`). The service takes the resolver as an **injected seam**, never imports it in the pure module |
| `demo2_evidence_acquisition.py` (`acquire_six_class_evidence` `:997`), `demo2_supplied_artifact_seam.py`, `demo3_control_collectors.py`, `demo3_control_evaluators.py` | inside `build_document` only | `test_demo2_*` (8 files), `tests/test_demo3_module_surface.py` (e.g. `:123`, `:227`, `:262`, `:299`), closure `test_every_demo2_and_demo3_module_closure_is_network_free` (`test_demo2_layer_confinement.py:90`) |
| `aa4_run_record_sink.serialize_record` `:101` | the one canonical serializer (`json.dumps(indent=2, sort_keys=True)+"\n"`) | precedent: already imported by `demo3_fixture_run.py:34`; `tests/test_aa4_run_record_sink.py` |
| `demo1a_contracts.document_sha256` | request digest / manifest digests | `demo1a_*` cited by blob in `docs/demo1a/DEMO_1A_CERTIFICATION.json` (v5.0 ARCHITECTURE s5, **[read]** there) -- import is safe, editing is not |
| `demo1b_github_transport.py` (`make_fetch` `:282`, `github_get` `:239`, `read_commit/tree/blob` `:384-419`, `RULED_URL_PATTERNS` `:78-83`), `demo1b_live_repository_evidence_provider.LiveRepositoryEvidenceSource` `:122`, `..._platform_...LivePlatformEvidenceSource` `:116`, `demo1b_retained_response_writer` (`RetainingFetch` `:180`, `retain_response` `:143`), `demo1b_retained_response_replay_provider.RetainedResponseReplay` `:75` | the live entry's transport, providers, retention and replay | `tests/test_demo1b_phase30_governance.py` (`:705` import allowlist, `:626` confinement), `test_demo1b_github_transport.py`, `test_demo1b_live_*_evidence_provider.py`, `test_demo1b_retained_response_*.py`, `test_demo1b_live_package_replay.py` |

**Constraint on the pure module (2.1a).** `run_service_lifecycle` must not spell a per-control outcome token. Any new
`src/hayes_verify` module that does is flagged by `test_the_outside_glob_routing_exemptions_are_the_measured_set`
(`test_demo1a_profile_boundaries.py:1048-1053`, set pinned at 10 names, `:547-558`); `demo3_fixture_run` avoids it by storing a
result's outcome "untouched inside the evaluator wrapper ... never read, compared or spelled" (docstring `:13-14`). The accounting
row should therefore carry `{control_id, source_status, evaluator_output_sha256, outcome_ref}` where the outcome is an opaque
pass-through of the wrapper, and counts are keyed by values read from data, not literals. A mutation test must prove it
(`test_run_service_assigns_no_outcome_of_its_own`, modelled on `test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own`, cited in the
routing-exemption comment `:539-546`). **[design]**

### 2.2 New sibling modules (above) -- pins they will trip and must satisfy

| Gate | Node id | What the new modules must do |
|---|---|---|
| outside-glob tripwire | `test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | pre-register the names in the plan; bump `52` and extend `new_since_phase_23` in the same commit as each module, under a developer selection |
| activation-fact guard | `test_demo0_authority_record.py::test_the_activation_fact_guard_reaches_every_production_module` (`:1308`) | derived from a glob -- passes automatically, but the scan itself may flag spelled tokens; run all `tests/test_demo0_*.py` after adding a module (project memory: Phase 15 token collision) |
| Phase 15 discovery tokens (banned in the demo2 file set `:55-63` of `test_demo2_layer_confinement.py`) | `test_no_phase_35_file_spells_a_discovery_token_or_the_bare_supported_word` | applies to demo2 files only, but avoid `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat` and the bare word "supported" in new modules for the same reason |
| pure-closure analyser | `tests/test_aa4_launcher_purity.py::import_closure` (reused by `test_demo2_layer_confinement.py:25`) | a **new** `tests/test_run_service_purity.py` asserting `import_closure(run_service_lifecycle) == {"__future__","typing"}` plus planted controls, mirroring `PRE_REGISTERED_TOPS` (`:39-43`) |
| consumption-record sweep | `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (`:1196`) | sweeps `tests/` only. New tests must not import `demo1b_run`, must not reference `demo1b_run.RUN_DIRECTORY`, and must not spell the fragments `CONSUMPTION`+`.json`, `AUDIT`+`.md`, `demo1b-`+`riskmvp-` (`:671-695`). Name the single-use ledger something else (`authorization_ledger`) |
| `.gitignore`, `pyproject.toml`, `CLAUDE.md` | `test_demo1a_reconciliation.py` (`MODIFIED_PATHS`), `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` (`test_demo1a_phase27_governance.py:~280`) | no edits; shards stay a runner mechanism |

### 2.3 Modified existing files (the complete list)

**Phase 40 (re-shard) only** -- see section 6. **No** `src/hayes_verify` module is modified in the recommended design (Option C). The only src
edit that Options A/B would force is in section 4. The demo1a/demo1b orchestrators are pinned and stay untouched:
`test_demo2_layer_confinement.py::test_the_demo1a_and_demo1b_orchestrators_are_byte_stable` (`:146`; normalised sha256 of
`demo1a_evidence_acquisition.py` and `demo1b_evidence_acquisition.py`, `:45-52`) and
`::test_git_diff_reports_both_orchestrators_unchanged` (`:151`, `git diff --quiet -- <both>` exit 0).
**Correction to the brief:** the byte pins cover the two *evidence-acquisition* orchestrators, not `demo1a_run_entrypoint.py` /
`demo1b_run.py`. Those two are pinned differently: `demo1a_run_entrypoint.py` by certification blob citation (v5.0 ARCHITECTURE s5) and
`test_demo1a_run_entrypoint.py`; `demo1b_run.py` by an exact import row (`test_demo1b_phase30_governance.py:200-222`) and an
environment-read row allowing exactly `environ`, `print`, `os` (`:61-67`). Neither needs touching and neither should be.

---

## 3. (b) Pure / impure boundary

| Concern | Where | Why / enforcing check **[design]** |
|---|---|---|
| State set, legal transitions, terminal-ness | pure `run_service_lifecycle` | `test_lifecycle_transition_table_is_total_and_terminals_are_absorbing` (table-driven over all state x event pairs) |
| Request/authorization/target validation (schema-level + exact 40-hex SHA, exact repository identity) | pure (predicates), jsonschema call in the shell | negative control per refusal code; first-match chain named by code, looked up by name at call time like `_ASSEMBLY_CHECKS` (`demo3_fixture_run.py:64-73,501-506`) so a mutation test can disarm each leg |
| Authority check logic: window, scope equality, "not consumed", mode allowed | pure, over **data** passed in (authorization dict, `now` string, ledger-lookup result) | the pure module never reads the ledger; the shell reads it and passes `consumed_by: str|None` |
| Idempotency / retry / resume decision | pure `decide_next(request_digest, event_log) -> Decision` | event_log is a tuple of already-read event dicts |
| Manifest builder, terminal-record builder, per-control accounting (21 rows) | pure | the 21 ids come from `demo3_control_collectors.CONTROL_BINDINGS` **through the shell** (the pure module cannot import it: `demo3_control_collectors` is not `{__future__,typing}`); a test pins equality of the injected list to the profile, `CONTROL_BINDINGS` pattern (`tests/test_demo3_module_surface.py:159`) |
| Clock | impure seam: zero-arg `ClockProvider` (pattern `aa4_run_orchestration.py:485`, `FixedInstantClock` `aa4_run_record_sink.py:369`) | tests inject `FixedInstantClock`; **no `datetime.now` in any new module** (the only precedent for a wall-clock is `demo1b_run.utc_clock` `:381`, which must not be imported) |
| Id / sequence source | impure seam; request-derived, not clock-derived | demo1a's `build_run_id` is clock-prefixed (`demo1a_run_entrypoint.py:391-409`) so two retries get different ids -- wrong for idempotency. Use `run_id = "SVC-" + request_digest[:16]` **[design]**; the clock only stamps events |
| Writes | **only** `run_service_store` | `test_run_service_store_is_the_only_writer` (AST: the file-open builtin / `os.link` / `mkstemp` appear only there), the shape of `aa4` `test_sink_module_is_the_only_writer_in_phase_four` (cited `aa4_run_record_sink.py:6-8`) |
| Env/credential reads | **none in v6.0** | `test_no_run_service_module_reads_the_environment` (AST: no `environ`, `getenv`, `print`); `run_service.main` writes JSON via `sys.stdout.write` only. A future live wrapper supplies `token_provider` itself (the transport itself is designed this way, `demo1b_github_transport.py:15-18`) |

Seam style: injected, zero-argument, `__call__(self)` only, bound at `__init__` (all of `demo2`, `aa4_run_orchestration`
Protocols). Add a signature test like `tests/test_demo2_seam_contracts.py::test_every_demo2_seam_call_signature_is_zero_argument` (`:91`)
for any new seam class.

**State machine [design]:**
`REQUESTED -> VALIDATED -> AUTHORIZED -> ACQUIRING -> EVALUATING -> SEALED` (terminal, complete), plus terminal `BLOCKED` (refused
before any acquisition; no side effect beyond records) and `FAILED` (an error after `AUTHORIZED`). `AUTHORIZED` is the
consumption point, written **before any acquisition** -- the same decision v4.1 took (`demo1b_run.STARTED_BEFORE_ANY_REQUEST` `:134-140`).
Every terminal record carries all 21 control rows with a `source_status` (`ACQUIRED` / `SOURCE_UNAVAILABLE` / `ACQUISITION_INCOMPLETE` /
`EVIDENCE_MISSING` / `NOT_REACHED` -- the first four are demo2's own statuses, `demo2_evidence_acquisition.py:179-212`) so "a missing
source never disappears or becomes PASS/FAIL": a `BLOCKED` run carries `NOT_REACHED` rows, never an empty list (contrast the
existing refused-run shape: empty `control_results`, per `.planning/research/v6.0/FEATURES.md` row "Terminal record for a refused run").

---

## 4. (d) The live entry: what the wiring really requires, and three options

### 4.1 What is already available (read)

- `Fetch = Callable[[str], TransportResponse]` (`demo1b_github_transport.py:118`). `RetainedResponseReplay.__call__(url) -> ReplayedResponse`
  has the same six fields (`demo1b_retained_response_replay_provider.py:40`; equality pinned by
  `test_the_replayed_response_fields_equal_the_transport_response_fields`, cited `:11-12`). So a replay **is** a `Fetch`; it can be handed to
  `LiveRepositoryEvidenceSource(fetch=..., commit_sha=..., acquisition_paths=...)` (`:137-146`) or `read_commit/read_tree/read_blob` directly.
  No `urllib` object is constructed on this path.
- The higher-fidelity seam: `make_fetch(token_provider, clock, opener=<recorded>)` runs the real `_REQUEST_CHECKS` (method/https/host/path allowlist,
  `:139-170`) then the injected `opener`, never `_urllib_open` (`:262`: `(opener or _urllib_open)(request)`). `tests/demo1b_recorded_github.py`
  already provides `RecordedFetch` (`:61`) and `RecordedOpener` (`:113`) over `tests/fixtures/demo1b/transport/recorded_responses.json`.
- "List A paths" is not a name I found in source. **[inferred]** it denotes the four `RULED_URL_PATTERNS` (`:78-83`: repo, commit, tree?recursive=1, blob),
  hard-bound to `oscarmackjr-twg/RiskMVP` (`:40-41`). The sibling FEATURES.md flagged the same gap. Requirements should pin the definition.

### 4.2 The obstacle

- Live records: `source = "live_github_api:oscarmackjr-twg/RiskMVP@<sha>:<path>"`, method `LIVE_GITHUB_COMMIT_TREE_BLOB_READ` (`:107-117`).
  They never carry bytes: `build_live_repository_evidence_record` hashes the blob and discards it (`:111`). The demo3 collectors need the bytes in
  `observed_content[evidence_record_id] = {slot_id, content}` (`demo3_fixture_run.py:425-437`, `demo3_control_collectors` docstring `:3-6`). So even with
  the marker solved, content must be captured **beside** the record (the v5.0 rule), which the live provider does not do.
- Live platform records come from `read_repository` + workflow blobs (`demo1b_live_platform_evidence_provider.py:41-45`); four classes (service, organizational,
  application, EMS) have **no** live transport at all and are `SuppliedArtifactSeam` digest-bound artifacts (`demo3_fixture_run.py:369-382`). A "live entry" can only be live
  for 2 of 6 classes by construction (v5.0 research reached the same conclusion).

### 4.3 Options

| Option | What changes | Cost / risk |
|---|---|---|
| **A. Pattern-copy live siblings** of the marker-bearing stack (acquisition, collector slot binding, run assembly) plus sibling schemas with `^live_github_api:` | +3-4 large `demo2_`/`demo3_`-shaped modules, +schemas, parallel test suites (`test_demo2_chain_load_bearing`-class mutation harnesses) | Honest provenance, zero edits to pinned code, but largest by far; every module is a tripwire bump and the suite (already ~4.5 h unsharded) grows |
| **B. Parameterise the marker** in `demo2_evidence_acquisition`, `demo2_supplied_artifact_seam`, `demo3_control_collectors`, `demo3_fixture_run` | additive default-preserving edits to four modules **and** `docs/demo3/ACQUISITION_OUTPUT.schema.json` (`^fixture:` pin, builder-generated by `tests/demo2_schema_builder.py`) and the FIXTURE_RUN_PACKAGE schema | Trips `test_demo2_chain_load_bearing.py` (`:278` row for the marker leg), `test_demo3_module_surface.py::test_the_seam_marker_and_value_ids_match_the_test_helpers` (`:262`), the schema builders' byte comparisons; contradicts "reproduce by pattern, never edit" (`demo1b_evidence_acquisition` docstring, per v5.0 ARCHITECTURE s1.5) |
| **C. Retain, then evaluate the retained copy as a fixture** (recommended) | live entry = stage 1 (acquire through `Fetch`, retain with the existing writer, capture blob bytes by `blob_sha`) -> stage 2 materialise a demo3 **fixture manifest** whose record `source` is `fixture:` + a deterministic retained-id path, run `build_document` unchanged | Zero edits to pinned code or schemas; matches Q3's wording ("proven on recorded fixtures"); network reach confined to stage 1 in one module. **Cost: honesty.** The sealed demo3 document will say it is a fixture-run package (`FIXTURE_STATEMENT`, `demo3_fixture_run.py:41`) though its bytes came from a retained live read. Mitigation: the *outer* service manifest carries `evidence_origin` and the retained-set digest, and `fixture:<retained-id>` aliases bind one-to-one to `RESP-nnnn` with `content_sha256` equality, tested; and the service never emits the inner document without the outer record |

**Recommendation: C**, MEDIUM confidence, and it must be surfaced as a **developer ruling at requirements time** (it decides what "live entry for the demo3 layer"
means). If the developer wants the package itself to say "live", only A is clean. Do not choose B (most pins, one of them a generated schema).

Practical details for C **[design]**: use a *capturing* `Fetch` wrapper (url -> body) because `RetainedResponseReplay` serves each artifact exactly once, in order
(`:75-128`), so a second pass needs a fresh `RetainedResponseReplay(root=...)`. Blob bytes: `read_blob` returns decoded bytes in `.value` (`LiveRepositoryEvidenceSource`
uses it at `:181-188`). Binary blobs cannot become the demo3 manifest's `content_text` (`demo3_fixture_run.py:358`); define the refusal.

### 4.4 Making "no network-capable code path reachable in tests" a checked fact

What already enforces what:

| Enforcer | Covers | Does not cover |
|---|---|---|
| `tests/aa4_suite_netblock.py` (`-p tests.aa4_suite_netblock`, 7 socket targets `:67-75`, installed in `pytest_configure` `:254-260`) | any in-process connect/`getaddrinfo`/`create_connection`; proven on the real transport by `test_demo1b_github_transport.py::test_an_unstubbed_fetch_is_refused_by_the_netblock` (named in the transport docstring `:19-24`) | `listen`/`accept`, `_socket.socket`, subprocess (stated in its docstring `:13-23`); **opt-in**: a plain `pytest` never loads it (`:25-31`) |
| `test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` (`:559`) | stdlib network heads in `aa4_`-prefixed files | any other prefix |
| `test_demo2_layer_confinement.py::test_every_demo2_and_demo3_module_closure_is_network_free` (`:90`) | transitive closure of `demo2_*`/`demo3_*` | `run_service_*` |
| `test_demo1b_phase30_governance.py::test_demo1b_network_capable_imports_are_confined` (`:626`) | `demo1b_*` files: only the transport may reach `urllib` | any file outside `demo1b_*` that imports the transport |

**New gates to be created by tasks in the same plan** **[design]** (each one named in the threat-model Mitigation cell):

1. `test_only_the_live_entry_imports_the_transport`: AST over `src/hayes_verify/*.py` and `tests/*.py` (not only `demo1b_*`); the set of importers of `demo1b_github_transport`
   outside `demo1b_*` equals `{run_service_live_entry.py}` exactly, with a planted-importer negative control. Closes finding 0.4.
2. `test_run_service_closure_excludes_the_transport`: `import_closure` of `run_service`, `run_service_lifecycle`, `run_service_store` contains none of
   `urllib, http, socket, ssl, subprocess` **and** none of `hayes_verify.demo1b_github_transport` (proves the CLI cannot reach the network by construction).
3. `test_live_entry_has_no_main_and_no_default_opener_path`: `run_service_live_entry` has no `main`, no `__main__` guard, and the *only* call to `make_fetch`/`github_get`
   passes `opener=` as a **required keyword** of its builder (so `opener=None` -> `_urllib_open` is unreachable unless a caller types `None`). Plus
   `test_live_builder_refuses_opener_none` (raises/returns a refusal code).
4. Every test of the live entry sits under the netblock command in its docstring (the demo1b convention: `test_every_demo1b_test_file_names_the_netblock_flag`, `:791`) --
   replicate for `tests/test_run_service_*.py`.
5. A deliberate positive control: one test drives the builder with `opener=None` **under the netblock** and expects `URLError: NetworkAccessBlockedError`
   (the exact shape already used for the transport). If a run omits `-p tests.aa4_suite_netblock` this test must not silently open a socket: guard it with
   `pytest.skip` unless `getattr(sys, "_hayes_verify_aa4_netblock_installed", False)` (`aa4_suite_netblock._STATE_KEY` `:141`).

Authorization for the live mode in v6.0: none exists and none can (Scope). The service's authorization schema allows `mode` in `{FIXTURE, RETAINED_REPLAY}` only; a
`LIVE` mode value is **rejected by the schema enum** (negative control), so no v6.0 artifact can ever authorize it.

---

## 5. (e) Keeping AA4's exact-cardinality contract untouched

What the contract is **[read]**: `schemas/aa4_sealed_run_record.schema.json:64-69` `underlying_results` is `minItems 3 / maxItems 3`; `gate_trail` `minItems 5` (`:70-74`);
`REQUIRED_UNDERLYING_MODULES` is the three-tuple (`aa4_run_orchestration.py:65-69`) pinned by `tests/test_aa4_run_orchestration.py:1049` and
`:541,838,855,1009`; `EXECUTION_STATES = {"EXECUTION_BLOCKED"}`, `RESULT_STATES = {"UNRESOLVED"}` (`:285-286`) -- the record cannot represent a complete run at all;
`aa4_run_orchestration.py` must never import the sink (`test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`, cited `aa4_run_record_sink.py:6-8`).

How v6.0 stays clear **[design]**:

- Different record kind (`RUN_SERVICE_*`), different schemas, different files, different directory prefix (`run_service_*`, outside the `aa4_` surface).
- Import only `aa4_run_record_sink.serialize_record` (established precedent, `demo3_fixture_run.py:34`). Do **not** reuse `RunRecordSink`: it names its file `<run_id>.json`,
  creates the root with `mkdir(parents=True)` (`:211`), and has no notion of a per-run directory or an event log. A sibling store is cheaper than bending it.
- Enforcing checks to create: `test_run_service_imports_no_aa4_module_except_the_serializer` (AST allowlist of the single name);
  `git diff --quiet -- 'src/hayes_verify/aa4_*.py' 'schemas/aa4_*.json' tests/test_aa4_*.py` exits 0 as a named command in each plan's verify step (the
  `git diff --quiet` idiom is already used at `test_demo2_layer_confinement.py:151-157`); and the existing AA4 tests stay in the shards.
- Do not name anything `aa4_*`/`test_aa4_*`: that would drag it under `_derive_aa4_suite_surface` (`test_aa4_suite_offline.py:538-556`), the AA4 suite coverage/lint gates and the `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` exact-equality map (`:438-459`).
- Scope: AA4/Bluto recovery is out of the milestone (PROJECT.md "Not in this milestone"); nothing here supplies `REQUIRED_UNDERLYING_MODULES`.

---

## 6. (c) Run store layout and where it may live

### 6.1 What refuses what (read)

| Location | Refuser | Kind |
|---|---|---|
| `evidence/` and `generated/` under the repo root, any spelling (case-fold, junction, share, relative, link-resolved) | `demo3_fixture_run.PROTECTED_DIRECTORY_NAMES = ("evidence","generated")` `:77`; `_output_outside_protected_trees` `:627-649`; code `OUTPUT_UNDER_PROTECTED_TREE` `:81`; enforced before any fixture is read (`run_fixture` `:747-751`). Tests: `test_demo3_fixture_run_seal.py::test_out_dir_confinement_refusals` (`:378`), `::test_a_share_spelling_of_a_protected_tree_is_refused` (`:1062`), `::test_no_seal_test_call_changes_the_real_evidence_tree` (`:846`) | runtime + test |
| `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` (the v4.1 run directory) | `demo1b_run.RUN_DIRECTORY` (`RUN_DIRECTORY_PRESENT` refusal `:149`); `test_demo1b_consumption_record.py:87-99` (`_tree_state(_REAL_RUN_DIRECTORY)` unchanged around every test) and `::test_no_test_writes_the_real_consumption_record` (`:1196`, sweeps `tests/` for writes/rebinds of the record, marker and run-dir fragments) | test |
| `.planning/v4.1-DEMO1B-CONSUMPTION.json`, `.planning/v4.1-MILESTONE-AUDIT.md`, `.planning/milestones/v4.1-MILESTONE-AUDIT.md` | `demo1b_run` start-refusal + same sweep; the audit file doubles as the D31-02 run-refusal marker (project memory) | runtime + test |
| `evidence/demo1a_runs/` generally | **no test refuses a *new* sibling path there**; it is refused only by the v4.1 amendment (CLAUDE.md "One local, non-promoted assessment package under `evidence/demo1a_runs/`", permitted once, consumed/expiring at v4.1 close) and, for anything using `demo3_fixture_run`, by the protected-tree check above | record + runtime |
| `.gitignore` lines 11-12 (`generated/`, `evidence/`) and line 9 (`.pytest-temp/`) | ignored paths are invisible to `git ls-files`-derived sweeps (credential sweep surface is derived that way, per `test_aa4_suite_offline.py` docstring and project memory) | convention |

`generated/` is ignored **and** refused by the demo3 entry; `evidence/` likewise. `.pytest-temp/` (the configured `--basetemp`, `pyproject.toml:28`) is ignored and is not
protected, which is why `tmp_path` stores work in tests (the seal tests themselves build fake roots under `tmp_path`).

### 6.2 Answer

A v6.0 fixture run store may live **only** under pytest `tmp_path` (i.e. `.pytest-temp/...`, gitignored, outside every protected name). Nothing in v6.0 creates a durable store
in the repository. Requirements **[design]**:

- `store_root` is a **required** argument of the library function and a required `--store-dir` of the CLI. No default. No constant like `RUN_OUTPUT_ROOT` (`demo1a_run_entrypoint.py:139`).
- `run_service_store` refuses, before creating anything: a root that is missing (the entry never creates it, as `_output_root_exists` `demo3_fixture_run.py:652`), a link/junction, a root under
  `evidence`/`generated` (reuse `demo3_fixture_run.output_refusal`, which already carries the identity walk), and -- new -- a root at or under `.planning/` or at the repo root itself. Test:
  `test_run_service_store_refuses_protected_and_planning_roots` with the exact spellings the seal tests use.
- A test that no run-service test changes the real `evidence/` or `.planning/` trees: copy the shape of `test_no_seal_test_call_changes_the_real_evidence_tree` (`:846`).

### 6.3 Layout **[design]** (every file write-once, canonical `serialize_record` bytes, LF, exclusive create)

```
<store_root>/                              required, injected, must exist, must pass the refusals above
  authorizations/<authorization_id>.json            issued authorization (copy, digest-checked against the request's reference)
  authorizations/<authorization_id>.spent.json      O_EXCL ledger entry {authorization_id, run_id, spent_at_utc}; its existence IS single-use
  index/<request_digest>.json                       O_EXCL {request_digest, run_id}; the idempotency index
  runs/<run_id>/request.json                        write-once; run_id = "SVC-" + request_digest[:16]
  runs/<run_id>/manifest.json                       the immutable run manifest (target, exact sha, profile ref, authority digests, control list of 21)
  runs/<run_id>/events/0001-REQUESTED.json ...      one file per transition, zero-padded seq, O_EXCL (a second writer of the same seq loses)
  runs/<run_id>/package/FIXTURE_RUN_PACKAGE.json    via demo3_fixture_run.seal_document (name from PACKAGE_FILE_NAME `:75`), when reached
  runs/<run_id>/retained_responses/RESP-nnnn.*      live entry only; layout fixed by demo1b_retained_response_writer (`RETAINED_RESPONSES_DIRNAME` `:35`)
  runs/<run_id>/terminal.json                       exactly one, last, O_EXCL; carries all 21 rows with source_status
```

Publish idiom: reuse the repository's pattern `tempfile.mkstemp` + fsync + `os.link` (`demo1b_run.write_consumption_record` `:260-294`; `demo1a_assessment_package_writer` per
the FEATURES.md reading `:299-335`), **by copy of the pattern, not import** (`demo1b_run` is unimportable here: environment/print row and the consumption-sweep).
No delete, no overwrite, no recursive removal anywhere in the module (the sink's own stated discipline, `aa4_run_record_sink.py:35-41`); an AST test asserts the absence
of `rmtree`, `unlink`, `os.remove`, `replace`, `rename`.

**Idempotency / single-use / retry rules [design]:**
- Same `request_digest` and a `terminal.json` exists -> return that terminal record, perform no side effect (no second ledger entry, no second event). Same digest, non-terminal -> `resume`.
- `.spent.json` is created at `AUTHORIZED`, before any acquisition. A second request naming the same `authorization_id` with a **different** digest -> `BLOCKED: AUTHORIZATION_ALREADY_CONSUMED`;
  an expired window (injected clock) -> `BLOCKED: AUTHORIZATION_EXPIRED`. Neither writes a `.spent` file (so an expired authorization can never be "consumed").
- Resume after a crash continues from the highest contiguous event seq, never re-spends. `BLOCKED` is never retried under the same request digest; `FAILED` is retried only when its
  code is on a declared `RETRYABLE_CODES` tuple, creating `attempt` n+1 under the same run id (attempt number inside the event name). Everything else needs a new request.
- Two concurrent starts: the loser of the exclusive create on `index/<digest>.json` or `events/0001-*.json` reads the winner's record and returns it. A test with two sequential "racers" is
  the checkable form (no threads in the pure suite); real concurrency is a stated limit.

---

## 7. (f) The six-shard change: data flow, what must change, what must be superseded

### 7.1 Data flow today and after

```
 close-run junit x3 (outside repo: C:\temp\standars\hayes-verify-run39-close-outputs\shard-{1,2,3}.xml)    [RS file :84-96]
        | merge (tool teaches repeatable --junit)                              NEW
        v
 scripts/suite_shard_tools.py assign   -> file_seconds_from_xml(xml, known_files) `:94-108`   (known = every file already in the manifest `:261`;
        |                                   a testcase whose classname maps to no known file RAISES `:105-106`; unseen files seeded 0.0 `:97`)
        |   assign(seconds_by_file, shard_count=3) `:82` ;  _cmd_assign calls assign(seconds) with NO count `:263`  -> add --shards N      MODIFIED
        |   untimed tests (~300 added after d0667e2278, RS file :92-97) get 0.0 -> need an estimate input (--estimate path=seconds)       NEW
        v
 tests/suite_shards.json   (_manifest_dict `:242-251` writes measured:false, unsharded_collected:null, names f"shard-{i}")
        v
 collect-only whole + per shard  ->  collect-check `:300-308` / collection_partition_problems `:221-235`  (already N-shard generic)
        v
 six serial runs -> summarize `:278-285`  ->  compare?  `compare(baseline_text, shard_texts, expected_failed)` `:171-218` REQUIRES a baseline (`:175`, CLI `:288-293`, `--baseline` required `:324`)
```

**Gap the rulings did not name:** RS3 chose *no* unsharded baseline, but `compare` cannot run without one. Add a second subcommand (e.g. `verify-union`) that (i) asserts the union of the six
runs' ids equals the whole-tree `--collect-only` id set (`collection_partition_problems` already does the set part) and (ii) asserts the union failed set equals the eleven known ids
(`KNOWN_FAILED_IDS` has 9, `:56`, plus the two S13 timeout ids that `test_demo3_debt_suite_measurement.py::_known_ids` adds, `:304-305`). Keep `compare` unchanged (its test
`test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` `:419` pins it). Additive only. A whole-tree `--collect-only` is cheap and gives `unsharded_collected` without a baseline run,
which satisfies the shape rule that a measured manifest needs a positive `unsharded_collected` (`test_suite_shard_partition.py:101-102`).

Order inside the phase to keep every committed state green **[design]**: (1) tool + new tests, additive; (2) manifest with six shards and `measured:false` (the shape rule allows `collected/seconds/unsharded` null,
`:103-114`; `ceiling_problems` passes for unmeasured `:151-152`); (3) the six real measurements; (4) flip `measured:true` with the recorded figures and write the new measurement record. Step 2's
`SHARD_NAMES`/shape edits are what make steps 2-4 possible, so the test edits and the manifest land together.

### 7.2 Edits forced, with the node ids that pin them

| Existing artifact | Forced edit | Test that trips if edited naively / what it pins |
|---|---|---|
| `tests/test_suite_shard_partition.py` `SHARD_NAMES` `:34`; message `:99`; `manifest_shape_problems` `:98-99` | six names; shape rule | `::test_the_manifest_has_the_pinned_shape_and_three_shards` (`:320`; its planted `*3` manifests `:324-334` and `*2` expecting a problem `:335` must be re-keyed to six/five) |
| same file, ceiling `CEILING_SECONDS = 3600` `:30,149-150` | none -- already the right threshold; but it judges the manifest's recorded seconds | `::test_every_measured_shard_is_under_the_sixty_minute_ceiling` (`:407`) |
| `tests/suite_shards.json` | six `shards`, new `collected`/`seconds`/`unsharded_collected` | `::test_every_test_file_is_assigned_to_exactly_one_shard` (`:338`: **every** test file on disk is listed; so each later v6.0 phase must add its new `tests/test_run_service_*.py` to a shard in the same commit), `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (`:392`; when `measured:true`, a shard's recorded `collected` must be >= its AST floor, `:189-190`, so later phases adding tests to a shard erode slack -- **[unmeasured]** measure each shard's `collected - ast_floor` at the start of every phase) |
| `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` (`:252`) | asserts `recorded_figures(current) == RECORDED_FIGURES` against the Phase 33 snapshot (`:54-59`; `:256`) -- **fails by design** on any new figure | supersede by a stated decision: the base-blob half (`:253,255`) stays true forever (history); the working-tree half (`:254,256-257`) is what must be re-keyed. `::test_a_moved_recorded_figure_is_reported` (`:261`) uses the base blob only and stays green |
| `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures` (`:308`) | **the hand-off's expectation is wrong here.** Line `:314` is `snapshot_problems(record, _manifest())` and `_manifest()` reads the **working tree** (`MANIFEST_PATH = ROOT/"tests"/"suite_shards.json"` `:41`, `:300-301`); `snapshot_problems` compares `unsharded_collected`, per-shard `collected` and `seconds` lists (`:248-260`) | goes red the moment the manifest has six shards. Re-key to read the manifest blob at `RUN_COMMIT` (a mechanism that already exists in this file: `manifest_files_at` `:482-485`). This is an assertion edit -> developer's to rule on (RS file `:98-101`) |
| same file, `::test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests` (`:591`) | none | reads files from the blob at `RUN_COMMIT` (`:594`, `:482-485`): stays green. This one **does** behave as the hand-off hoped |
| same file, `::test_the_manifest_untracked_files_are_pinned` (`:424`) | none if all 13 `PINNED_UNTRACKED_MANIFEST_FILES` stay listed in some shard (`untracked_manifest_files` flattens all shards `:280-283`) | reads the working manifest; a six-shard split that keeps those 13 files listed is green. Do not let the assigner drop them |
| same file, `::test_every_measured_shard_is_inside_the_two_hour_limit` (`:340`) | none | asserts `len(record["shards"]) == 3` on the **Phase 39 record file** (`:343`), which is history and unchanged. The new record gets its own test |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `EXECUTOR-DISPATCH-TEMPLATE.md` | six shards; state that RS3 departs from the unsharded-baseline step (procedure "The unsharded baseline" section) | `tests/test_suite_shard_partition.py::test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (`:487`: `command_problems == []` for both docs, `pytest_command_count(procedure) >= 3`, allowed token set `:37-49`, no selection flags, no `--basetemp`). Keep every fenced command inside `ALLOWED_PYTEST_TOKENS` |
| `39-DISPOSITION.md` rows TD33-01/02/03 | none -- supersede in a **new** record | tracked and pinned: `tests/test_demo3_debt_records.py` (row tests `:462-560,768`), `test_demo3_debt_suite_measurement.py` `ROWS_NAMING_THE_RUN_COMMIT` `:649` and `::test_the_evidence_of_the_four_rows_the_close_run_closed_is_pinned` (`:690`) |
| `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` | none | new `SUITE-MEASURE-V6-RESHARD.json` (RS file `:123-125`); needs its own judging test cloned from the Phase 39 one, with six names and a 3600 s limit |
| `scripts/suite_shard_tools.py` | `--shards N`, repeatable `--junit`, `--estimate`, `verify-union`, generic shard names | `::test_the_assignment_is_longest_first_with_a_path_tie_break` (`:463`, calls `assign(table, 3)` -- keep the positional signature), `::test_the_summary_parser_refuses...` (`:440`), `::test_the_collection_partition_check...` (`:454`) -- additive changes leave all green |

**Rule on supersession [read + design]:** Phase 39's pins are `test_demo3_debt_*` and live in tracked files; `test_no_test_function_present_at_the_phase_start_is_missing_at_head`
(`test_demo1a_phase27_governance.py:236`) only protects functions present at the *Phase 27* start, and all shard tests are Phase 33+ **[inferred, not verified by `git show`]**, so re-keying a body is
permitted by that gate. A *deletion* of a Phase 39 test is not forbidden by T-27-21 but is still a governed act: re-key bodies, keep names, and record the decision.

---

## 8. (g) Suggested build order

```
P40  Re-shard (RULED FIRST)  ------------------------------------------------------------------------------+
  40-01 tool: --shards N, repeatable --junit, --estimate, verify-union (additive)  + tests                  |
  40-02 decision record superseding CARRIED_RESHARD/TD33 pins + re-key 3 assertions (developer-ruled)       |
  40-03 six-shard manifest (measured:false) + procedure/template docs                                       |
  40-04 six serial real runs at one frozen commit -> measured:true + SUITE-MEASURE-V6-RESHARD.json         |
  (every later phase: add new test files to a shard; check floor slack)                                     |
                                                                                                            v
P41  Contract + pure core (no I/O)                          needs: nothing but P40
  schemas (closed, negative controls), run_service_lifecycle (pure), purity/closure/no-AA4/no-outcome gates,
  tripwire bump for module 1 (developer selection)
                                                                                                            v
P42  Store + lifecycle persistence                          needs: P41
  run_service_store (write-once, ledger, index, protected-root refusals), idempotency + single-use + retry/resume tests,
  terminal blocked/failed records for every refusal code (21 NOT_REACHED rows), only-writer + no-delete AST gates
                                                                                                            v
P43  Entry + fixture composition                            needs: P41, P42
  run_service.py: validate -> authority (injected resolver) -> bind exact SHA -> build_document -> seal, JSON on stdout;
  goldens byte-compared; env-free gate; closure-excludes-transport gate
                                                                                                            v
P44  Live entry (retain-then-evaluate, Option C)            needs: P43 and a DEVELOPER RULING on section 4 (before P41 is cleaner)
  run_service_live_entry (only transport importer), capturing Fetch, retained-to-fixture materialiser, replay + RecordedOpener proofs,
  the five new network gates of 4.4, mode enum excludes LIVE
                                                                                                            v
P45  Closing blocking human gate                            needs: P44
  checkpoint:human-verify, never auto-approvable (CLAUDE.md); an agent prepares a recommendation only; nothing started, nothing appended
```

Dependencies and why this order:
- **P40 first** is ruled (Q1), and is practical: every later phase's full-suite check otherwise costs ~85-100 min per shard (Q1 option text).
- P41 before P42/P43: the store and entry both consume the lifecycle's record shapes; schemas first lets goldens exist before writers.
- P42 before P43: the entry's idempotency claims are only provable once the ledger/index exist.
- P44 last among builds: it is the only one needing the section 4 ruling, it adds the only network-reachable-by-import module, and it depends on the entry to run its materialised manifest.
- The developer ruling on Option A/B/C should be **requested during requirements**, not at P44; A or B change P44 from one module into a multi-module phase and would force an earlier pre-registration of the tripwire bumps.

### Research flags for phases
- **P40:** needs phase-level care (measurement, developer-ruled assertion edits), not further research. Open **[unmeasured]**: per-shard slack `collected - ast_floor`; whether the close-run junit classnames map to every file now in the manifest (the tool raises on an unmapped testcase, `:105-106`).
- **P44:** deeper research recommended if Option A or B is chosen; with C, a spike over `tests/fixtures/demo1b/transport/recorded_responses.json` to confirm it supports the 21 controls' List A paths (it covers `README.md` and `ci.yml` blobs, `demo1b_recorded_github.py:32-33`; the 21-control design record needs more slots **[inferred]**, so new recorded fixtures are likely).
- **P41-P43:** standard patterns; the exclusive-create idioms are already in the repo.

---

## 9. Anti-patterns to avoid

| Anti-pattern | Why bad | Instead |
|---|---|---|
| Naming a module `demo1b_*`, `aa4_*`, `demo2_*` or `demo3_*` | trips the demo1b import-allowlist equality, the AA4 suite surface, or the demo2/3 network sweep (section 0.3) | `run_service_*` |
| Re-labelling `live_github_api:` as `fixture:` in place | defeats the fixture/live separation (T-21-24 per v5.0 research) | Option C with an outer provenance record, or Option A |
| Importing `demo1b_run` for its consumption machinery | v4.1-bound constants, env read, and the consumption-record test sweeps `tests/` for its names | copy the write idiom; own ledger |
| Defaulting `store_root` or pointing it at `evidence/demo1a_runs/` | governed by the v4.1 amendment; demo3's own entry refuses it | required injected root; `tmp_path` in tests |
| A `main()` in `run_service_live_entry` | creates a `-m` path to the transport; Q4 says one command | library only; gate 4.4 #3 |
| Reusing `RunRecordSink` / the AA4 sealed schema | flat `<run_id>.json`, creates root, `EXECUTION_BLOCKED`-only record, 3/3 cardinality | sibling store, new schemas, `serialize_record` only |
| Spelling outcome tokens in the pure module | trips the routing-exemption set (10) | opaque pass-through, mutation-tested |
| A mitigation cell that says "impossible by design" | CLAUDE.md: name the check | every row names a test from sections 4.4/5/6 and the task that creates it |

## 10. Scalability considerations

Not a throughput system; the relevant growth is **suite cost** and **store size**. At v6.0 scale (one fixture run per test, `tmp_path` stores) store size is irrelevant. A durable store (a later
milestone) would need retention rules, a lock-free exclusive-create index (already the design), and a non-repository location; none is proposed here. Suite cost: six shards at ~2717 s average
(RS file `:79-83`) leave ~880 s headroom per shard against 3600 s; the observed 7-13 min drift per shard (RS file `:127-130`) consumes most of it, so v6.0's own new test files (4 modules, 5 schemas, mutation
controls) should be budgeted and the shard assigner re-run at the P45 gate if a shard exceeds ~3000 s.

## Sources

All **[read]** items cite repository paths and lines above; no external source was consulted (none needed). Key files read: `.planning/RESHARD-RULINGS-2026-10-13.md`,
`.planning/v6.0-MILESTONE-START-RULINGS.md`, `.planning/phases/39-address-tech-debt-33-38/39-HANDOFF-CR38R3-W3.md` (relevant only to the future amendment red; unaffected because Q2
appends nothing), `.planning/research/v5.0/ARCHITECTURE.md`, `.planning/research/v6.0/FEATURES.md` (sibling research, used as cross-check), `scripts/suite_shard_tools.py`, `tests/suite_shards.json`,
`tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_pins.py`, `tests/test_demo3_debt_suite_measurement.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_aa4_suite_offline.py`,
`tests/aa4_suite_netblock.py`, `tests/test_demo1b_phase30_governance.py`, `tests/test_demo1b_consumption_record.py` (names/fragments only), `tests/test_demo1a_profile_boundaries.py`, and the `src/hayes_verify`
modules named in section 2. Counting methods: module counts by `ls src/hayes_verify/*.py | wc -l` (72) and `ls demo1a_*.py | wc -l` (19); shard figures by loading `tests/suite_shards.json`
(shards 69/86/86 files; recorded collected 1985/1443/1567; unsharded 4995). Not verified: that every demo3 test file's reproduction command names the netblock; behaviour of any test (no pytest was run).
