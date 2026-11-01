# Phase 45: Live Entry on Recorded Responses & Closing Re-measurement - Research

**Researched:** 2026-10-31
**Domain:** In-repo Python service layer (run_service_* modules), recorded-response replay, pytest shard measurement. No external packages.
**Confidence:** HIGH on code facts (read from source this session); MEDIUM on ceiling prediction; two design gaps flagged as Open Questions.

<user_constraints>
## User Constraints (from CONTEXT.md)

Decisions D45-01..D45-12 are binding and are in `45-CONTEXT.md` (`## Implementation Decisions`, lines 39-169). They are not
re-typed here to avoid drift; the planner must read that file. One-line index:
- D45-01 retained set = supplied input, digest bound in manifest at acceptance; both seams run stage 2; supersedes R44-05 fetch half.
- D45-02 two chained digest equalities; non-UTF-8 blob refused with its own code.
- D45-03 `_seal` refuses retained-binding mismatch (FAILED, own code) + static gate: stage 2 sole src caller of demo3 build on retained path.
- D45-04 one manifest field `retained_set_sha256`, always present, null for fixture-only; MANIFEST_FIELDS 12 -> 13; schema + DRIFT_BINDINGS.
- D45-05 every slot filled from retained response or fixture; `fixture:`-aliased records; outer record lists true origin; only 5 blob controls servable (011, 017, 033, 039, 042).
- D45-06 use `tests/fixtures/demo1b/transport/recorded_responses.json` as-is; request target must equal retained-set target for retained runs.
- D45-07 per-record origin index lives inside the retained set; covered by `retained_set_sha256`.
- D45-08 no new src module imports the transport; stage 1 driven from tests only.
- D45-09 one new module `run_service_retained.py`; permitted bumps: tripwire 59->60, ENTRY_FIRST_PARTY 7->8, MEASURED_CLOSURE 17->18, MANIFEST_FIELDS 12->13. Any other count change = developer stop.
- D45-10 one optional flag (`--retained-set DIR`), parser 7 -> 8 flags, no mode field anywhere; mode-enumeration test.
- D45-11 `measure-record --phase` default "40"; new record `SUITE-MEASURE-PHASE-45.json`; new judge test.
- D45-12 ceiling hit reported not adjusted; failed id outside the 13 `EXPECTED_FAILED_IDS`, or any error = stop for developer.

### Claude's Discretion
Retained-set layout and the `retained_set_sha256` computation (deterministic, test-pinned); names of new refusal codes; which control slots README/ci.yml serve (derived, never forced); additive crash-matrix/completeness rows; plan breakdown and waves (serial, one pytest process at a time).

### Deferred Ideas (OUT OF SCOPE)
List B transport paths; labelled-synthetic corpus covering all five blob controls; reserved `live` value / mode enum.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LIVE-01 | Stage 1 reads through the transport fetch seam, retains with content; allowlist byte-unchanged | `make_fetch(opener=RecordedOpener)` + `RetainingFetch` (tests-only); allowlist pins listed in section "Transport and pins" |
| LIVE-02 | Stage 2 evaluates retained copy with demo3 chain unchanged; one-to-one binding by digest | `build_document` over a materialised manifest; two named equalities; Open Q1 on materialisation |
| LIVE-03 | Manifest records true origin + retained-set digest; inner document never without outer record | `retained_set_sha256` (13th field); `_seal` check; static gate; Open Q2 on package binding |
| LIVE-04 | Same code path below opener seam; no network in tests; no live mode; four classes remain supplied | `github_get` real checks run under `RecordedOpener`; netblock; mode-enumeration test |
| SHARD-05 | Six shards re-measured at one frozen commit into own record | `measure-record --phase`; section "SHARD-05" |
</phase_requirements>

## Summary

All pinned counts in D45-09 are confirmed exactly as the decision states, so no developer stop arises there: module-scope outside-glob tripwire is `59` (`tests/test_demo1a_profile_boundaries.py:1154`, test passes today in 0.2 s), `ENTRY_FIRST_PARTY` has 7 names (`tests/test_run_service_entry_gates.py:60-70`, asserted `:382`), `MEASURED_CLOSURE` has 16 names and the asserted figure is `len(closure) == 17` (`:391`, the 17 is the 16 plus the entry module itself), `MANIFEST_FIELDS` has 12 (`src/hayes_verify/run_service_chain.py:104-118`). The three gate files plus pins pass today (34 passed in 14 s).

Two findings need the developer's eyes before or during planning (neither changes a ruled number, both change a premise): (1) the "real RiskMVP corpus" of D45-06 is a **synthetic** corpus authored in Phase 30 (its own `$comment`: "Synthetic recorded GitHub REST responses, authored for fixture use only (Phase 30). Never a live capture"; repo id 999999999; README text says "Synthetic fixture content for Phase 30; never a live capture"). Using it as-is still honours "no recording is fabricated in this phase", but the origin label RETAINED_GITHUB_RESPONSE must not be read as "came from GitHub". (2) The suite has grown from 7227 collected tests at the Phase 40 measurement (shard-4 at 3586.83 s, 13.2 s under the ceiling) to 8465 at Phase 44 close (commit message of 1d4dce0c9a), so a shard at or over 3600 s in SHARD-05 is likely; D45-12 already covers that (report, never adjust), but the gate must expect it.

Two integration gaps in the decisions are flagged as Open Questions because resolving them means a choice the decisions did not make: how stage 2 hands a materialised manifest to `build_document` (which reads a directory, and `tempfile` is barred by the no-environment closure gate), and that the demo3 package's own `bindings.fixture_corpus_sha256` is the digest of whatever manifest `build_document` was given, which will not equal the run manifest's `fixture_corpus_sha256` for a materialised manifest, breaking two existing comparisons (`run_service_entry.py:916` and `:1529-1533`).

**Primary recommendation:** Build `run_service_retained.py` as a self-contained, read-only module (stdlib only: `hashlib`, `json`, `base64`, `re`, `pathlib`, `typing`; at most imports already in the entry closure), do NOT import `demo1b_retained_response_replay_provider` (it would add a second module to the closure and break the 17 -> 18 bump), thread one optional `retained_set_directory=None` keyword through `run` / `_existing_run` / `_run_opened` / `_verified_rebuild` / `replay` and both seams, and put every new refusal behind existing terminal reason codes with new `cause_code`s (see Open Q3).

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Stage 1 read + retain | Test-only driver (tests/) | demo1b transport + writer (byte-pinned) | D45-08: no src run_service module may import the transport |
| Retained-set verify + origin index + materialise | `run_service_retained.py` (pure, read-only) | demo1b writer layout contract | D45-09; network-free sweep covers it automatically (glob `run_service_*.py`) |
| Evaluate (demo3 chain) | `demo3_fixture_run.build_document` (byte-pinned, unchanged) | - | LIVE-02 "unchanged" |
| Bind digest at acceptance / drift on resume | `run_service_chain` + `run_service_store.submit_request` + `run_service_recovery.DRIFT_BINDINGS` | manifest schema | D45-04 |
| Seal check | `run_service_entry._seal` | `run_service_terminal` | D45-03 |
| CLI flag | `run_service_entry._parse_arguments` / `main` | - | D45-10 |
| Shard measurement | `scripts/suite_shard_tools.py` | `tests/suite_shards.json`, judge test | D45-11 |

## Standard Stack

No new external packages. Nothing to install; no Package Legitimacy Audit is required (no `npm`/`pip` installs; slopcheck not run). [VERIFIED: codebase read]

| Tool | Version | Purpose |
|------|---------|---------|
| Python (venv) | 3.12 (`.venv/Scripts/python.exe`) | all code |
| pytest | 8.4.2 (per `tests/__pycache__` tags) | tests; `pyproject.toml:28` sets `addopts = "--basetemp=.pytest-temp"` already, never pass your own |
| jsonschema Draft202012Validator | already used by demo3 and chain tests | closed schemas |

## Architecture Patterns

### System Architecture Diagram

```
STAGE 1 (tests only, netblock on)
 RecordedOpener(corpus) --> make_fetch(token_provider, clock, opener=...) --> RetainingFetch(root=DIR)
   |  real allowlist/token/Request/classify path runs; only the socket call replaced   |
   v                                                                                   v
 transport.read_repository/commit/tree/blob  ------------------------------>  DIR/retained_responses/RESP-nnnn.{body,json}
                                                                               + origin index (new)  + materialised manifest (Open Q1)
                                                                               = "retained set"; retained_set_sha256 over all of it

ACCEPTANCE (run_service_entry.run)
 --retained-set DIR --> retained.verify(DIR)  (body_sha256, contiguity, UTF-8, target==request target)
                    --> digest --> store.submit_request(..., retained_set_sha256=digest|None) --> manifest (13 fields, write-once)

STAGE 2 (inside _run_opened, after CONSUMED)           REBUILD (_verified_rebuild, replay)
 _acquire_document (counted) --\                        _rebuild_document (uncounted) --\
        retained.materialise(DIR, base fixture) --> fixture_run.build_document (unchanged) --> package
                                                                |
                                      _seal: package binding == manifest.retained_set_sha256 ?  else FAILED(cause)
                                                                v
                                              terminal record (SEALED) + package (inner document)
```

### Recommended structure
```
src/hayes_verify/run_service_retained.py      # NEW: read, verify, index, materialise. No writes, no env, no transport, no resolve()/absolute()
src/hayes_verify/run_service_entry.py         # thread optional retained_set_directory; seams; _seal check; parser 8 flags
src/hayes_verify/run_service_chain.py         # MANIFEST_FIELDS 13; manifest_for(retained_set_sha256=None); manifest_is_well_formed
src/hayes_verify/run_service_store.py         # submit_request(..., retained_set_sha256=None) passes through (:695-740)
src/hayes_verify/run_service_recovery.py      # DRIFT_BINDINGS + CAUSE_OF_BINDING gain the field (:130-152)
schemas/run_service_manifest.schema.json      # add property + required (null | 64-hex)
tests/run_service_retained_stage1.py          # NEW test-only driver (not named demo1b_*; see Pitfall 8)
tests/test_run_service_retained_*.py          # NEW tests, each assigned a shard in tests/suite_shards.json in its own commit
scripts/suite_shard_tools.py                  # --phase
tests/test_suite_shard_phase45_measurement.py # NEW judge, committed after the measurement, outside the measured tree
```

### Transport and pins (item 1) [VERIFIED: source read]
- Allowlist: `ALLOWED_HTTP_METHODS = frozenset({"GET"})` (`demo1b_github_transport.py:46`), `RULED_URL_PATTERNS` four `fullmatch` regexes (`:78-83`), `_REQUEST_CHECKS` 4 first-match checks (`:157-162` region), `github_get` (`:239-279`), `make_fetch(*, token_provider, clock, opener=None)` (`:282-293`), `read_repository/read_commit/read_tree/read_blob` (`~:320-448`; `read_blob` verifies sha, base64, `size`, git blob sha1).
- The file is byte-pinned twice: it is in the 45-file v6 pinned set (`tests/test_run_service_pins.py:39`, prefix `demo1b_`) and `tests/test_demo3_run_request_endpoints.py:28` `TRANSPORT_SHA256 = 47b45c97...0e6f0`, asserted by `test_the_transport_digest_is_bound` (`:156`, also `!= CR` and equals HEAD blob). Allowlist behaviour pins: `tests/test_demo1b_github_transport.py` `test_the_http_verb_allowlist_is_pinned_to_exactly_get` (`:53`), `test_only_the_four_ruled_repository_paths_are_admitted` (`:109`), `test_an_unstubbed_fetch_is_refused_by_the_netblock` (`:1368`). SC1's "byte-unchanged" pin test already exists; Phase 45 should add a thin test that re-asserts it by name in its own gate file rather than editing these.
- Importers of the transport today (src): `demo1b_live_platform_evidence_provider`, `demo1b_live_repository_evidence_provider`, `demo1b_live_target_resolution`, `demo1b_retained_response_writer`. D30-07 sanctions only `demo1b_github_transport.py` importing `urllib` (`tests/test_demo1b_phase30_governance.py:52-54`). The D45-10 mode-enumeration "no src module outside the byte-pinned demo1b set imports the transport" must be an AST import walk over `src/hayes_verify/*.py`, with a planted-violation control.

### The `_seal` / acquisition seams (item 2) [VERIFIED]
- `_acquire_document(**arguments)` `run_service_entry.py:314-316` and `_rebuild_document` `:319-322` are one-line forwarders to `fixture_run.build_document`; docstrings at `:314` and `:319` say "Phase 45 puts ..." and must be rewritten (D45-01). Because both take `**arguments`, adding a kwarg is compatible with every monkeypatch stand-in (`tests/test_run_service_ledger.py:558`, `test_run_service_crash_matrix.py:532-533`).
- **Three** call sites, not two: `_run_opened` `:1269` (via `_acquire_document`), `_verified_rebuild` `:905` (via `_rebuild_document`), and `replay` `:1527` which calls `fixture_run.build_document(**rebuilding)` directly. `replay` re-checks `_acceptance_digest(...) != manifest["fixture_corpus_sha256"]` (`:1516`) and `bindings["fixture_corpus_sha256"] == manifest[...]` (`:1529-1533`). `test_the_acquisition_seam_is_the_one_counted_build` (`tests/test_run_service_ledger.py:565-600`) pins that exactly `{_acquire_document, _rebuild_document, replay}` call `build_document`; keeping a non-retained branch in each satisfies it, moving the call out entirely breaks it (a non-additive edit to name line by line).
- `_seal(*, run_id, manifest, manifest_bytes, terminal_state, reason_code, cause_code, package, now, store_root, repository_root)` `:510-559`; it builds the terminal record with `terminal.terminal_record_for(manifest=..., package=...)`, publishes it, appends the final event. It is called through `globals()["_seal"]` at 6+ sites (`:1215`, `:1249`, `:1276`, `:1291`, `:1302`, `:1311`). To perform the D45-03 check, `_seal` needs either the retained digest recovered from the package (see Open Q2) or from the manifest only; a check that only compares the manifest to itself would be vacuous.
- `submit_request(..., fixture_corpus_sha256, ...)` `run_service_store.py:695-740` validates and passes `fixture_corpus_sha256` to `chain.manifest_for` (`run_service_chain.py:176-214`). `manifest_for` is called in 10 test sites in `test_run_service_chain.py` and by `_resume_drift` (`entry:834-860`) and `_pre_run_applicability_refusal` (`entry:447-484`). Give the new parameter a default of `None` so existing calls stay valid, but the manifest then always carries the key.
- Manifest well-formedness: `manifest_is_well_formed` (`chain.py:~340-370`, ends with the digest `_matches` at `:369`); `test_run_service_chain.py:329` counts `len(mutations) == 12 + 1 + 10 + 2 + 1 + 1 + 1 + 1` (12 = one per field removed, 10 = one per drift field) -> becomes 13 and 11 plus a new null/64-hex pair; `test_run_service_recovery.py:415-417` asserts `set(bindings) == chain.MANIFEST_FIELDS - {"record_kind","run_id"}` and `len == 10` -> 11. Files that mention `fixture_corpus_sha256` and must be checked for hand-built manifests (counts): `test_run_service_chain.py` 13, `_entry.py` 3, `_entry_sources.py` 7, `_recovery.py` 2, `_replay.py` 2, `_resume.py` 5, `_store.py` 6, `_store_records.py` 2, `_store_sealed.py` 9, `_terminal.py` 1; also `demo3_run_request_packet.py` 2 (builder). The 42/43 rule requires naming each in the plan.

### Pinned counts (item 3) [VERIFIED by reading and by running the gate files: 34 passed]
| Pin | Location | Current | After |
|-----|----------|---------|-------|
| outside-glob modules | `tests/test_demo1a_profile_boundaries.py:1154` `assert len(outside) == 59`; `:1155-1158` `new_since_phase_23 <= outside`, `len(outside - new_since_phase_23) == 35`; docstring history `:1056-1125`; `new_since_phase_23` is a frozenset literal that must gain `"run_service_retained.py"`; the glob set at `:~1138-1146` lists the `run_service_*` names too | 59 | 60 |
| `ENTRY_FIRST_PARTY` | `tests/test_run_service_entry_gates.py:60-70`, asserted `:382` against `first_party_imports(ENTRY)` | 7 names | 8 (adds `hayes_verify.run_service_retained`) |
| `MEASURED_CLOSURE` | `:72-91` (16 names), asserted `:389-391` as `set(closure) == MEASURED_CLOSURE | {ENTRY_NAME}` and `len(closure) == 17` | 17 | 18 |
| `MANIFEST_FIELDS` | `run_service_chain.py:104-118` | 12 | 13 |
- The closure bump is exactly +1 only if `run_service_retained` imports no first-party module outside the existing closure. `demo1b_retained_response_replay_provider` is NOT in the closure (it imports only hashlib/json/re/pathlib/typing so it is network-free, but importing it would make the closure 19 and trip a count D45-09 does not permit). Reimplement the small reader (contiguous `RESP-0001..n`, `artifact_id`/`body_file` binding, `body_sha256`) inside the new module.
- Other closure pins that a careless new module trips (all in `test_run_service_entry_gates.py`, not in the permitted-bump list): `MEASURED_LOCATION_READS` (`:~93-101`, exact set of `resolve`/`absolute`/`realpath`/`__file__` sites) and `MEASURED_LOCATION_SITES` (`:~103-119`, 15 sites with line numbers in `demo3_fixture_run` 590/673 and `run_service_store` 167/200/317) -> the new module must not call `.resolve()`, `.absolute()`, `os.path.realpath`, `getcwd`, or spell `__file__`; `environment_variable_reads(closure) == []` (no `tempfile`, no `os`); `dynamic == [("hayes_verify.aa4_run_record_sink","open")]` in `test_the_entry_closure_reaches_no_process_and_no_network` -> no `open(...)` call anywhere in the closure (use `Path.read_bytes`); `write_problems(ENTRY) == []` forbids `write_text`/`open`/`os` in the entry. Any of these failing is a count change outside D45-09 = developer stop.
- Also `tests/test_run_service_pins.py:39` `PINNED_COUNT = 45`: prefixes `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_`; `run_service_retained` is outside it (good). `tests/test_run_service_gates.py:103 test_every_run_service_module_closure_is_network_free` and `:141 ..._no_discovery_token_and_no_outcome_token` sweep `run_service_*.py` by glob, so the new module is covered with no edit. Discovery tokens (`tests/test_demo2_layer_confinement.py:55-61`): `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat` must not appear anywhere in the module text, including comments and docstrings; the outcome-token sweep also bans the literal control-outcome strings (e.g. the word `PASS` as a string constant) and names `CONTROL_OUTCOMES` etc.

### run_service_* pattern and the `-m` entry (item 4) [VERIFIED]
- Modules: lifecycle (81 lines), request (459), chain (668), store (873), terminal (607), recovery (221), entry (1658). The entry pattern: every swapped function is looked up at call time via `globals()["name"]` so tests can monkeypatch; follow it.
- `_parse_arguments` (`entry:643-669`) requires exactly `2 * len(flags)` string tokens and each flag once. With an optional flag the length rule becomes "14 or 16"; a `--retained-set` appearing twice, alone, or with a `--` value must be refused. `_PATH_FLAGS` (`:232`, asserted `tests/test_run_service_command.py:~1018`) needs `retained_set` added so a relative path is exit 35 (R43-15). `main` (`:1594-1651`) passes the new value to `run`.
- Existing argument-refusal test `tests/test_run_service_command.py:360-400` builds 24 refusal lists and asserts `len(lists) == 24` and 7 `omitted_*` cases: it stays valid only if the new flag is optional; add a separate additive test (omitting it is valid; omitting any of the seven is still refused).
- No mode-enumeration test or network-unreachable gate exists yet. Nearest: `test_the_entry_closure_reaches_no_process_and_no_network` and `test_the_entry_closure_holds_no_argument_parser_library` (`test_run_service_command.py:921`).

### The corpus (item 5) [VERIFIED: measured with the venv Python]
- File `tests/fixtures/demo1b/transport/recorded_responses.json`, sha256 `378770e7...dfdc9` (pinned in `tests/demo1b_recorded_github.py` docstring), LF endings (`git ls-files --eol`: `i/lf w/lf`), 5 responses: repo, `commits/42aa362c76980a934fbaa470e603b48c7ef4b0b7`, `git/trees/a1a1...a1?recursive=1`, `git/blobs/f94eb130...` (README.md), `git/blobs/c7dc17de...` (`.github/workflows/ci.yml`). Real byte properties: README decoded 73 bytes, ci.yml 107 bytes, both pure ASCII/UTF-8, LF only (no CR), no BOM, declared `size` equals decoded length, git blob SHA-1 of each equals its `sha`. So the D45-02 UTF-8 refusal cannot be exercised by this corpus; its test needs a planted non-UTF-8 blob (e.g. `\xff`) built in memory with a correct blob sha. Headers are three of the four allowlisted names, and `retrieved_at_utc` is the fixed `2026-09-28T00:00:00Z`.
- Retained body bytes = `body_bytes()` of `tests/demo1b_recorded_github.py:~57`, i.e. `json.dumps(body, indent=2, sort_keys=True) + "\n"`, the JSON object with a base64 `content` wrapped at 60 chars with `\n`. `body_sha256` hashes that JSON text; `content_sha256` hashes the decoded text: two different digests (D45-02 trap confirmed).
- The tree contains only `.github`, `.github/workflows`, `.github/workflows/ci.yml`, `README.md`. There is no CODEOWNERS and no standard document. Slot map (`docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, `demo3_control_collectors.CONTROL_SLOTS :137-160`): blob slots are `S011_CODEOWNERS_BLOB`, `S017_STANDARD_BLOB`, `S033_WORKFLOW_BLOB`, `S039_WORKFLOW_BLOB`, `S042_WORKFLOW_BLOB`. Derivation from the tree path: ci.yml (a workflow) serves S033/S039/S042 (one response, several slots: the one-to-one rule in D45-02/LIVE-02 is record-to-response; decide whether one response may back three records, or whether each slot needs its own retained fetch of the same blob; recommend the latter since `RetainingFetch` records each call as its own RESP and the transport allows repeat GETs, keeping "one record = one response"). README.md is not a CODEOWNERS file; whether it may serve S017 "standard blob" is a judgement the slot map does not settle, so by "never forced to fit" S011 and S017 stay FIXTURE_SUPPLIED unless a derivation rule is written down. Expect outcomes on these controls to differ from the golden clean fixture because ci.yml content (`name: ci`, `uses: actions/checkout@v4`, no `environment:` line) is not the fixture's `_WORKFLOW_TEXT` variants (`tests/demo3_fixture_content.py:126-150`); the run is still expected to SEAL, but no golden digest can be reused.
- Target: base fixture says `repository_name: "owner/repo"`, `commit_sha: "a"*40` (`demo3_fixture_run_corpus.py:31,121`; `demo3_fixture_content.py:30`). `_plain_record`/`_acquire` read `manifest["target"]["repository_name"]` and `["commit_sha"]`; the materialised manifest must therefore carry RiskMVP and `42aa...`. Note the demo3 `repository_name` is `owner/repo` form, while the request's `target_repository` is the URL form `https://github.com/<owner>/<name>` (`run_service_request.py:53`); the D45-06 equality check must normalise explicitly and be tested both ways.

### measure-record and shards (item 6) [VERIFIED]
- `scripts/suite_shard_tools.py`: `"phase": "40"` hard-coded at `:517`; parser `:874-885` (flags: `--manifest --whole --run* --run-commit --run-order --measured-on --pass-number --prior-record --write-record --write-manifest`); `EXPECTED_FAILED_IDS` `:249` (13 = `KNOWN_FAILED_IDS` + 2 S13 timeouts + 2 DEMO-0 provenance ids); `_cmd_measure_record :643`; `--prior-record` validation hard-codes the 12-key record shape (`:~745-760`). The record `statements` (`:~500-512`) still cite D40-02 and are phase-neutral text; a Phase 45 record will reuse them verbatim (fine, note it).
- Existing record `SUITE-MEASURE-PHASE-40.json`: pass 1 at `0ea7d9c5b20864fd8ddee73b753c400d2562c287`, measured 2026-10-17, 7227 collected; shard seconds 2992.53 / 3296.49 / 3074.73 / 3586.83 / 3241.42 / 2923.06; file counts per shard 1/47/48/49/50/81 files; 13 failed ids, 1 skipped (shard-6).
- Judge `tests/test_suite_shard_six_measurement.py`: constants `RECORD_RELATIVE` (`:37`), `RUN_COMMITS` tuple of literals (`:47`), `WEIGHTS_BY_PASS` pointing at `40-ASSIGNMENT-WEIGHTS.json`, `RECORD_KEYS`, `RUN_KEYS`; it already states "the next measurement is SHARD-05 in Phase 45". It is in shard (manifest line ~319). Its docstring says this file is in no measured shard run's content because a test reading the record cannot be inside the measured tree. For Phase 45 the weights-based "manifest blob at run commit is the six-shard assignment" limb has no weights file (D45-12: no re-sharding), so the new judge must define that limb differently (e.g. manifest blob at the frozen commit has the six shards, covers the whole collect-only set with no id in two shards) rather than copying the Phase 40 limb.
- D45-11's "Phase 40 record still rebuilds byte for byte" cannot be shown from the original outputs (the repo keeps only `output_sha256`); prove it with the existing planted-output harness (`tests/test_suite_shard_six_tools.py:598-640`, `test_the_measure_record_command_builds_a_canonical_record_from_the_outputs`): run with no `--phase` and with `--phase 40` on the same planted outputs and assert identical bytes, and that `--phase 45` changes only the `phase` value.
- Procedure facts: `SUITE-SHARD-PROCEDURE.md` § Record `:182-242`. `measure-record` runs only after the last pass, refuses a union failure / id outside its shard's files / counts not summing to collect-only, writes the record always, writes the manifest (`measured: true`, counts, seconds) only when no shard is at or over 3600 s, else prints `CEILING <names>` and exits 1 with the record written. Under D45-12 a `CEILING` exit is the expected report path, not an error, but "any error" or a non-expected failed id stops the phase before the record is written. The frozen-commit rule: the record and manifest go in the commit after the frozen one; nothing else in src/tests may change after freezing.
- How shards run: see § Re-sharding / § Run in the procedure; serial, one pytest process at a time, each shard ~50-60 min (memory: "6 serial shards of 49-60 min (~5.5 h)"), background only via `run_in_background`, `-p tests.aa4_suite_netblock`.

### Anti-Patterns to Avoid
- Importing `demo1b_retained_response_writer` or the transport from any `run_service_*` module (writer imports the transport; network sweep fails).
- Having `run` fetch anything: there is no fetch in stage 2.
- Adding a request/authorization/manifest `mode` field (D45-10).
- Computing `retained_set_sha256` over anything non-deterministic (directory listing order, mtimes, platform line endings). Hash a canonical, sorted manifest of (relative name, sha256 of bytes) pairs; pin it with a golden-digest test and a mutation test per file kind (body, json, index).
- Using `with ... as monkeypatch:` anywhere in a test (v4.1 consumption-record sweep fails only in the full suite); hold disarms on a second `pytest.MonkeyPatch()` and never count ImportError as RED.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Stage 1 retention | a new writer | `demo1b_retained_response_writer.RetainingFetch` / `retain_response` from tests | byte-pinned, already writes `RESP-nnnn.{body,json}` with `body_sha256` |
| Opener double | a fake socket | `tests/demo1b_recorded_github.RecordedOpener` | runs the real allowlist/token/Request/classify path (LIVE-04) |
| Blob decode + sha check | new base64 logic in stage 1 | `transport.read_blob` (stage 1) ; in stage 2 only re-derive digests | already checks size and git blob sha1 |
| Canonical bytes / hashing | new JSON canonicalisation | `chain.record_bytes` / `chain.sha256_hex` (`request_contract.canonical_text`) | the one canonical form for records |
| Evaluation | any new evaluator or collector | `fixture_run.build_document` unchanged | LIVE-02 |
| Closed-schema validation | hand checks | `Draft202012Validator` with `additionalProperties: false` | D41-14 pattern |

## Common Pitfalls

### Pitfall 1: package binding digest diverges (see Open Q2)
`_assemble` writes `bindings.fixture_corpus_sha256 = fixture_corpus_sha256(manifest)` (`demo3_fixture_run.py:492`) for the manifest it was given. A materialised manifest has a different digest than the base fixture's. `_verified_rebuild` (`entry:916`) and `replay` (`:1529-1533`) compare that binding to `manifest["fixture_corpus_sha256"]` and would fail with `PACKAGE_DIFFERS`/None. Decide the rule once and test both seams plus replay.

### Pitfall 2: tempfile / env read
A materialiser that uses `tempfile` reads the environment and trips `environment_variable_reads(closure) == []`. No writes at run time either (crash-matrix boundaries are the store's). See Open Q1.

### Pitfall 3: new terminal reason codes are a big edit
`BLOCKED_CODES`/`FAILED_CODES` (`terminal.py:89-103`), `STATE_OF_CODE` ("eleven entries, no loop", `:~107-125`), the terminal-record schema (reason-code enum repeated ~10 times, `schemas/run_service_terminal_record.schema.json:1077-1419+`), and exit mapping all enumerate them, with count assertions. D45-09 permits no such count change, so a new reason code is a developer stop. `cause_code` is free-form within `^[A-Z][A-Z0-9_]{2,63}$` for `CAUSED_CODES` reasons (`terminal.py:318-322`, `FIXTURE_ASSEMBLY_REFUSED` is one), so new refusals fit as causes under `SVC_FIXTURE_ASSEMBLY_REFUSED` with no terminal/schema edit (Open Q3).

### Pitfall 4: src uncommitted
`tests/test_run_service_crash_matrix.py:8714 test_every_swept_src_file_matches_its_head_blob` fails if any tracked src file differs from HEAD. Commit src before running the crash matrix or any gate. (The worktree also carries untracked `src/hayes_verify/evaluator_registry.py` / `evaluator_families/` from Wave 2D; they are untracked, so the module-scope tripwire passes today; do not touch them.)

### Pitfall 5: the 24-row crash matrix is hand-spelled and 8.7k lines
Stage 2 writes nothing new, so no new write boundary exists (the package/terminal/event publishes are unchanged). Additions needed are tests of refusal paths (retained set unreadable or tampered after acceptance -> FAILED), not new boundaries. Edits to `test_run_service_crash_matrix.py` must be additive.

### Pitfall 6: DEMO-0 discovery token collision
After adding the module run all 31 `tests/test_demo0_*.py`. Also `DEMO-0 provenance reads live EMS HEAD`: two `test_demo0_summary` failures recur when EMS HEAD moves; they are among the 13 expected failed ids, do not treat as new.

### Pitfall 7: ceiling
Suite size 7227 -> 8465 since the Phase 40 measure with shard-4 at 3586.83 s. [ASSUMED: scaling is roughly linear and spread across shards] at least one shard likely lands at or over 3600 s in SHARD-05. D45-12 says report; the manifest is then NOT written (`CEILING`, exit 1) and `measured` stays as is; the planner must write the gate hand-off accordingly and must not "fix" it.

### Pitfall 8: test helper placement
A tests-only helper importing the transport should not be named `demo1b_*` (that puts it on the D30-07 demo1b surface with its own docstring/netblock-flag requirements, `test_demo1b_phase30_governance.py:705-800`). Any test file must carry the netblock reproduction line in its docstring if on that surface; for `test_run_service_*` files give it anyway (`-p tests.aa4_suite_netblock`). Whether another sweep restricts which tests import the transport was not checked [ASSUMED none]; run `tests/test_demo1b_phase30_governance.py` and `tests/test_demo2_layer_confinement.py` after adding the helper.

### Pitfall 9: real-authority resolver
Not reachable here: `main` reads the pinned applicability file as bytes (`entry:1594+`), and no new code should call `demo1a_applicability_resolution` / the git reader (subprocess + `os.environ`). Test `tests/test_run_service_entry_gates.py:~365` already asserts it is not in the closure.

### Pitfall 10: `.gitignore` and basetemp
Never edit `.gitignore` (pinned population path); `pyproject.toml` `addopts` already supplies `--basetemp=.pytest-temp`; do not pass your own and ensure no stray `.pytest-temp-*` leftovers before a governed run.

## Code Examples

Stage 1 (tests only), composition of existing pinned parts [CITED: src read]
```python
# tests/run_service_retained_stage1.py  (sketch; names are proposals)
opener = double.RecordedOpener()                     # tests/demo1b_recorded_github.py:113
fetch  = transport.make_fetch(token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                              clock=double.fixed_clock, opener=opener)
retained = RetainingFetch(fetch, root=dir_)          # writes dir_/retained_responses/RESP-nnnn.{body,json}
transport.read_repository(retained); transport.read_commit(retained, commit_sha=double.COMMIT_SHA)
transport.read_tree(retained, tree_sha=double.TREE_SHA)
transport.read_blob(retained, blob_sha=double.CI_BLOB_SHA)   # once per slot that needs it
```

The two D45-02 equalities (stage 2, pure)
```python
body = (dir_/"retained_responses"/f"{rid}.body").read_bytes()
assert hashlib.sha256(body).hexdigest() == provenance["body_sha256"]            # equality 1 (stored bytes)
content = base64.b64decode(json.loads(body)["content"].replace("\n",""), validate=True)
text = content.decode("utf-8")                                                   # non-UTF-8 -> own refusal, never coerced
assert hashlib.sha256(text.encode("utf-8")).hexdigest() == record["content_sha256"]  # equality 2 (what demo3 `_plain_record` hashes)
```

## State of the Art

| Old | Current | Impact |
|-----|---------|--------|
| R44-05: fetch inside `_acquire_document` | D45-01: supplied retained set, stage 2 inside the same counted seam | no fetch after consumption; single-use semantics unchanged |
| Reserved `live` mode (research FEATURES) | no mode; optional flag only | structural "no live mode" |

## Runtime State Inventory
Not a rename/refactor phase; omitted. (Existing on-disk run stores from Phases 42-44 are test tmp dirs only; no persisted manifests exist outside tests, so the 13th field needs no data migration. [ASSUMED: no committed manifest fixture holds a 12-field run manifest; grep found `fixture_corpus_sha256` only in builders and tests.])

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Suite growth makes at least one shard hit 3600 s | Pitfall 7 | Gate expects a report that does not occur (harmless) |
| A2 | No sweep forbids a tests-side helper importing the transport | Pitfall 8 | Extra governance edit discovered late |
| A3 | No committed 12-field run manifest exists outside test builders | Runtime State | A golden would need regeneration |
| A4 | Pytest 8.4.2 from pyc tags | Standard Stack | none |

## Open Questions (RESOLVED)

1. **How does stage 2 give `build_document` a manifest?** `build_document(*, fixture_directory, applicability_records, repository_root)` calls `load_fixture(directory)` (reads `manifest.json`), is pinned (prefix `demo3_`), and must run unchanged. D45-05 says stage 2 "materialises a demo3 fixture manifest", but run-time code may not write (no new write boundary, entry write gate), may not use `tempfile` (env), and cannot pass an in-memory dict. Recommendation: stage-1 tooling writes the derived `manifest.json` into the retained set (e.g. `DIR/materialised/manifest.json`), covered by `retained_set_sha256`; at run time `run_service_retained` re-derives it in memory from (base fixture manifest + verified retained responses + origin index) and refuses unless byte-equal to the stored file, then passes `fixture_directory=DIR/materialised`. This keeps stage 2 read-only. Needs a one-line developer/planner confirmation because it moves the "materialise" action partly to stage 1. **RESOLVED (agent selection of the recommendation within 45-CONTEXT Claude's Discretion, under R45-02; not a developer ruling):** stage 1 writes `materialised/manifest.json` into the set; stage 2 re-derives it in memory and refuses unless it is byte-equal.
2. **Where does the "retained-set binding" live in the package that `_seal` checks (D45-03)?** The demo3 package schema is closed and unchangeable; its only digest is `bindings.fixture_corpus_sha256`. Options: (a) in retained runs let the manifest's `retained_set_sha256` be checked against a value recomputed by `run_service_retained` at seal/rebuild time, plus compare `package.bindings.fixture_corpus_sha256` to the materialised-manifest digest recorded in the retained index (recommended; update `_verified_rebuild :916` and `replay :1529` for the retained case only); (b) put the binding in the terminal record (needs terminal/schema changes = count change = developer stop). Pick (a) unless the developer prefers (b). **RESOLVED (agent selection, as Q1): option (a); no demo3 package schema edit and no terminal schema edit.**
3. **New refusal codes.** D45-02/03/06 ask for "own code" refusals (UTF-8, seal mismatch, target mismatch). Recommend cause codes under `SVC_FIXTURE_ASSEMBLY_REFUSED` (FAILED) for in-run refusals and, for acceptance-time refusals (before any run exists, envelope has no cause), reuse an existing pre-run reason (`SVC_FIXTURE_MANIFEST_UNREADABLE` exit 35 or `SVC_FIXTURE_CORPUS_MISMATCH`) with the specific cause visible in a test-only function result. If the developer wants top-level reason codes, that is a count change outside D45-09 = developer stop. **RESOLVED (agent selection, as Q1): cause codes under `SVC_FIXTURE_ASSEMBLY_REFUSED`; acceptance-time refusals reuse `SVC_FIXTURE_MANIFEST_UNREADABLE`; no new top-level reason code.**
4. **One response, three slots (S033/S039/S042).** Recommend three separate retained fetches of the ci.yml blob (RESP per slot) to keep record-to-response one-to-one; confirm. **RESOLVED (agent selection, as Q1): three retained responses RESP-0004..0006 from repeat fetches of the unchanged corpus; nothing fabricated.**
5. **Does a run with `--retained-set` still need `--fixture-dir`?** The parser is closed at seven required flags plus one optional; the base fixture supplies every non-blob slot, so yes, both are required (recommended; no parser relaxation). **RESOLVED (agent selection, as Q1): `--fixture-dir` stays required alongside `--retained-set`.**

## Environment Availability

| Dependency | Required By | Available | Notes |
|------------|------------|-----------|-------|
| `.venv/Scripts/python.exe` 3.12 | everything | yes | always this interpreter (T-1-28) |
| git | `measure-record` commit check, head-blob tests | yes | read-only verbs only |
| Network | none | not needed | netblock `-p tests.aa4_suite_netblock`; no live read in this milestone phase |
| Multi-hour wall-clock | SHARD-05 | - | ~5.5 h serial, run in background in the main session, one pytest process |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, jsonschema Draft 2020-12 |
| Config | `pyproject.toml` (`addopts = "--basetemp=.pytest-temp"`); netblock via `-p tests.aa4_suite_netblock` |
| Quick run | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -p no:cacheprovider tests/test_run_service_gates.py tests/test_run_service_entry_gates.py tests/test_run_service_pins.py` (34 passed, 14 s) |
| Tripwire | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (0.2 s) |
| After new module | all `tests/test_demo0_*.py` (31 files) in background |
| Full suite | never foreground; 6 shards via the shard procedure |

### Phase Requirements -> Test Map (proposed names; all new files are Wave 0)
| Req | Behavior | Test | Command target |
|-----|----------|------|----------------|
| LIVE-01 | stage 1 through fetch seam retains content; allowlist byte-unchanged | `test_stage_one_retains_every_response_with_its_content`; re-assert `test_the_transport_digest_is_bound` + the two allowlist pins by name | `tests/test_run_service_retained_stage1.py` (new), existing pins |
| LIVE-02 | each record bound 1:1 to a retained response, both equalities; planted record with no response refused; non-UTF-8 refused | `test_retained_body_digest_equals_stored_bytes`, `test_decoded_content_digest_equals_the_record`, `test_a_planted_record_with_no_retained_response_is_refused`, `test_a_non_utf8_blob_is_refused_with_its_own_code` | `tests/test_run_service_retained.py` (new) |
| LIVE-03 | manifest carries true origin + `retained_set_sha256`; document without outer record fails | `test_the_manifest_binds_the_retained_set_digest`, `test_a_package_whose_retained_binding_differs_is_failed`, `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` (AST), resume `test_drift_names_the_retained_set_digest` | new retained tests + amended chain/recovery/schema tests |
| LIVE-04 | same path below opener; no network; no live mode; four classes supplied | `test_the_opener_seam_is_the_only_replaced_call`, `test_the_command_flag_set_is_closed_at_eight`, `test_the_request_schema_is_closed_and_has_no_mode`, `test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport` (AST + planted violation), `test_the_four_unserved_classes_remain_supplied_artifacts` | new gate file |
| SHARD-05 | six shards at one frozen commit | `test_measure_record_phase_flag_defaults_to_40`, new judge `test_the_phase_45_record_*` | `tests/test_suite_shard_six_tools.py` (additive), new judge |

Threat-model rule (CLAUDE.md): each `mitigate` row must name the enforcing test above; any gate a row cites must be created by a task in the same plan; the SHARD-05 and any human checkpoint stay human-verify, never auto-approved. Every disarm test is an in-memory `test_<rule>_is_load_bearing` on a second `pytest.MonkeyPatch()`.

### Sampling Rate
- Per task commit: quick run above plus the touched file(s); lint only edited files (`ruff check <file>`, never `--fix`, never repo-wide); then the line-length regression gate (ruff-clean is not the lint contract).
- Per wave merge: all `tests/test_run_service_*.py` in background, one process at a time.
- Phase gate: all `test_demo0_*`, `test_suite_shard_*`, then SHARD-05 itself.

### Wave 0 Gaps
- [ ] `tests/run_service_retained_stage1.py` (driver), `tests/test_run_service_retained.py`, `tests/test_run_service_retained_gates.py`, new judge; each assigned in `tests/suite_shards.json` and `.planning/suite-runtime` estimates in its own commit.
- [ ] Planted non-UTF-8 blob and a planted tampered body (in memory, correct blob sha).

## Security Domain

| ASVS | Applies | Control |
|------|---------|---------|
| V5 Input validation | yes | closed schemas, closed parser, digest/UTF-8 refusal, path confinement of the retained directory (reject links, `..`, non-contiguous ids) |
| V6 Cryptography | yes | sha256 via `hashlib` only; no custom |
| V2/V3/V4 | no | no auth or sessions here; single-use authorization is Phase 44 |

| Threat | STRIDE | Mitigation (enforcing test to name) |
|--------|--------|-----------|
| Tampered retained body | Tampering | `test_retained_body_digest_equals_stored_bytes` |
| Substituted retained set after acceptance | Tampering | drift test on `retained_set_sha256`; `_seal` mismatch test |
| Path traversal / link in retained dir | Tampering | planted-link and `..` tests |
| Live read via flag or env | Elevation | flag-set + no-mode + transport-import AST tests |
| Token leakage in retained files | Info disclosure | writer is pinned; add sweep over a produced retained set for the synthetic token fragments |

## Sources

### Primary (HIGH, read from the repo this session)
- `src/hayes_verify/run_service_entry.py`, `run_service_chain.py`, `run_service_store.py`, `run_service_recovery.py`, `run_service_terminal.py`, `demo3_fixture_run.py`, `demo1b_github_transport.py`, `demo1b_retained_response_writer.py`, `demo1b_retained_response_replay_provider.py`, `scripts/suite_shard_tools.py`
- `tests/test_demo1a_profile_boundaries.py`, `test_run_service_entry_gates.py`, `test_run_service_gates.py`, `test_run_service_pins.py`, `test_run_service_command.py`, `test_run_service_ledger.py`, `test_run_service_crash_matrix.py`, `test_suite_shard_six_measurement.py`, `tests/demo1b_recorded_github.py`, `tests/fixtures/demo1b/transport/recorded_responses.json`
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `SUITE-MEASURE-PHASE-40.json`, `tests/suite_shards.json`; commit message of `1d4dce0c9a` (8465/13/1)

## Metadata
**Confidence:** stack HIGH (no new packages); architecture MEDIUM (Open Q1-Q3 are real design choices); pitfalls HIGH.
**Research date:** 2026-10-31. **Valid until:** until any src/test edit in Phase 45 lands (line numbers will shift; re-read before hardcoding any, per the plan-tasks-hardcode-line-numbers rule).

## Project Constraints (from CLAUDE.md)
- Python only as `./.venv/Scripts/python.exe`; never bare `python`/`pytest`.
- Protected worktree: no `git clean/reset/stash/checkout --`; no `ruff check --fix`; lint only edited files.
- Threat-model rows: every `mitigate` row names its enforcing check (test, schema constraint, or command), created in the same plan if new; `checkpoint:human-verify` never auto-approved and never satisfied by agent text.
- Scope: no live run, evidence acquisition, persistence, push, merge, dispatch or activation; the v4.1 one-run amendment applies to v4.1 only; every success criterion fixture-checkable.
- No `.gitignore` edit, no in-repo `--basetemp` of your own, no `monkeypatch` context-manager form in tests, no relative paths in verification commands, no `state.*`/`roadmap.*`/`requirements.*`/`phase.*` gsd helper calls.
