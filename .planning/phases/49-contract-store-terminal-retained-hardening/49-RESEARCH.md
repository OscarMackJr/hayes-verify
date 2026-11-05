# Phase 49: Contract, Store, Terminal & Retained Hardening - Research

**Researched:** 2026-11-04, read-only, at HEAD `86fd130466`. The porcelain count was 268 before and after. No `src/`, `schemas/`, `tests/` or planning file other than this one was edited, and nothing was committed.
**Domain:** the run-service modules `run_service_request.py`, `run_service_lifecycle.py`, `run_service_store.py`, `run_service_terminal.py`, `run_service_retained.py` (plus the entry's retained seams and docstrings), their three schemas, and the test files that pin them.
**Confidence:** HIGH for sites, pins and the measured effects of the ruled changes. MEDIUM for the plan split. Each item marked STOP below is something only the developer can settle.

## Summary

Every figure below was measured in this session. The measuring scripts are in the session scratchpad (`...\scratchpad\r49\`): `r49_runids.py`, `r49_sources.py`, `r49_locgate.py`, `r49_schema.py`, `r49_floor.py`, `r49_code.py`, `r49_estimates.py`, `r49_eol.py`, and the in-memory mutant pytest plugin `r49_mutants.py`. The plugin applies each ruled behaviour change **in memory only** (M1 `.git` pattern, M2 `is_legal`, M3 package-into-terminal refusal, M4 non-file manifest, M6 `TERMINAL_PACKAGE_CONTENT_MISMATCH`, M7 CR43-10, M9 provenance method, M10 fixture-source allowlist, M11 `schema_version` int, M12 `None` retained directory, M13 `RecursionError`). It was run once over the whole D49-12 run-service and v6 set (1490 tests, 962 s). That run is how the forced assertion changes below were found, not estimated.

Five findings change the plan's shape.

1. **No new code is needed anywhere except `TERMINAL_PACKAGE_CONTENT_MISMATCH`, and every other ruled code exists today.** `STORE_RECORD_EXISTS`, `STORE_LOG_NOT_INTACT` (`run_service_store.py:77-84`), `RETAINED_SET_UNREADABLE`, `RETAINED_SET_BINDING_DIFFERS`, `RETAINED_OUTER_RECORD_ABSENT` (all used in `run_service_retained.py` / `run_service_entry.py`) and the CR43-10 finding `TERMINAL_VALUE_MALFORMED` already exist. `TERMINAL_PACKAGE_CONTENT_MISMATCH` is 33 characters, not success-shaped, collides with no code and names no discovery token (`r49_code.py`).
2. **Seven forced assertion or set-up changes are not named by the rulings** (F1-F7 below). They are all in `tests/test_run_service_terminal.py`, `test_run_service_resume.py` and `test_run_service_replay.py`. The v6 closing files need **no** edit: with 14 seal codes in memory both v6 files passed, because they read the service figures at freeze commit K, so the `13` in `tests/test_v6_closing_packet.py:1655` must **not** be changed to 14.
3. **One Q8 stop is a reading of B-01** (D49-08): "a new hit at HEAD is a developer stop". Read by name (a `getattr` / `__import__` string that names a location call) the extended gate has **0** hits at HEAD. Read as "any string argument" it has **3** (`st_reparse_tag` twice, `winerror` once). The recommendation is by-name, but the developer should rule it, since a stop is triggered under one reading.
4. **No new `src/hayes_verify` module is needed** (every change fits an existing module), so the AUTH-04 reclassification risk and the four crash-matrix module-name lists do not arise. The store line pins `:167/:200/:317` are not touched by any edit that belongs below line 318. Every src, schema and test file this phase may edit (28 checked) is LF on disk (`r49_eol.py`), so the T-44-120 strict-mode CRLF hazard does not arise here.
5. **The shard-6 AST floor has 105 test-function definitions of headroom** (collected 1735 against a floor of 1630, `r49_floor.py`). Phase 48 used 28 of the 133 it had. A new test file is impossible in practice (the shard partition requires every file to be assigned), so every new test goes into an existing file, and parametrising inside one `def` costs nothing against the floor.

**Primary recommendation:** plan **six plans in three waves** (§ Recommended Plan Split). Put the seven forced changes to the developer in one question before dispatch, as Phase 48 did for F1-F9 (`48-RULINGS-PLAN.md` R48-02), and put the B-01 reading in the same call.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

(Quoted from `49-CONTEXT.md` § Implementation Decisions. The developer gave every answer through the orchestrator's own `AskUserQuestion` on 2026-11-04; each selection is verbatim in `49-DISCUSSION-LOG.md`.)

**Start ruling Q8 applies throughout.** A ruled option authorizes only the codes, counts and assertions it names. Any other change to a code, count or assertion is a developer stop.

- **D49-01 (WR41-02, HCON-01):** "Reject .git, keep case (Recommended)". `TARGET_REPOSITORY_PATTERN` (`run_service_request.py:53-55`) and the target pattern in all three schemas (`run_service_request`, `run_service_authorization` scope, `run_service_manifest`) reject a trailing `.git`. The refusal is the existing stage-1 target refusal, and no new code is added. Case stays byte-exact, recorded as an `accept` threat row whose rationale is the exact scope match plus the single-use ledger; its name must cite the tests that show a case-variant request fails the scope match, and that a second run under one authorization is refused. Fixture run ids are measured before the change and again after it (SC1); if any pinned `SVC-` id moves, that is a developer stop. The pins sit in 7 test files: consumption, crash_matrix, identity, ledger, replay, resume and single_use. Named tests drive the case and `.git` variants through `identity_of`, the scope check and each schema's pattern.
- **D49-02 (IN41-01/02/03/04/06/07, HCON-02):** "Fix 03, document rest (Recommended)". IN41-03: `is_legal` returns False for non-str states, with a named test (the only behaviour change). IN41-01: the clause at `:198` is kept, with a belt-and-braces comment. IN41-02: the module docstring says the refusal chains late-bind through `globals()` by design, to support the in-memory disarm legs. IN41-04: the `derive_state` docstring says RECEIVED is implicit and never an entered state. IN41-06: the agreement test states that its scope is JSON-native values only. IN41-07: the docstring says `run_id_for` / `request_digest` mint ids for stage-2-refused requests. No code changes and no id moves.
- **D49-03 (T-43-64, HSTO-01):** "STORE_RECORD_EXISTS (Recommended)". For `package.json` only, `_publish_run_file` (`run_service_store.py:639`, reached through `publish_package` at `:653`) refuses with the existing `STORE_RECORD_EXISTS` when `terminal.json` is present. No new code. The residual race between the check and `_publish_exclusive` is stated in the docstring and in a threat row; that row either names its check or carries `accept`. A named test publishes a package into a terminal run and asserts the refusal. The store line pins at `:167/200/317` must not move, since all the edits are below them.
- **D49-04 (R2-IN42-02, HSTO-02):** "Non-file is NOT_INTACT (Recommended)". `_manifest_bytes` (`:451`) returns `STORE_RUN_ABSENT` only when `os.path.lexists` is false. A manifest path that exists but is not a file is the existing `STORE_LOG_NOT_INTACT`. `write_manifest`'s `STORE_RECORD_EXISTS` is unchanged. Named tests plant a directory at `manifest.json` and assert the code each reader returns. Any existing test that pins `STORE_RUN_ABSENT` for that plant (for example `test_run_service_store_sealed.py:269`, which plants an absent manifest) must be checked. A pinned assertion that changes beyond the non-file case is a stop.
- **D49-05 (W2, HSTO-02):** "Document as read API (Recommended)". The `read_journal` docstring (`:629`) says it is the operator and test read side, with no service consumer by design. A named test round-trips a journaled refusal through it. No behaviour change.
- **D49-06 (T-43-63 / GC43-IN-06, HTRM-01):** "New finding code (Recommended)". For SEALED, `seal_problems` (`run_service_terminal.py:577`) requires `sha256(package_bytes) == record["package_sha256"]`. On a mismatch it raises one new finding code, `TERMINAL_PACKAGE_CONTENT_MISMATCH`, placed in `SEAL_FINDING_CODES` directly after `TERMINAL_PACKAGE_PRESENCE_MISMATCH`. The tuple goes from 13 to 14. Authorized by name under Q8: exactly that one code, the count change 13 -> 14, and whatever `tests/v6_closing_packet.py` / `tests/test_v6_closing_packet.py` need in order to follow it. Anything else is a stop. The module docstring's "only presence" sentence (`:32-34`) and the `seal_problems` docstring are corrected. A named test swaps a SEALED run's package bytes and asserts the new finding. A load-bearing leg goes with it.
- **D49-07 (CR43-10, GC43-IN-05, GC43-IN-07, HTRM-02):** "Fix CR43-10, document 05/07 (Recommended)". CR43-10: `_row_value_ok` (`:384`) requires an unresolved condition's `control_id` to equal its row's. A mismatch gives the existing malformed finding. `HAND_STRICTER` in `tests/test_run_service_terminal.py:402` gains exactly one label, with a labelled mutation. GC43-IN-05: the docstring states the precedence of the applicability copy over the store's root check. Exits are unchanged. GC43-IN-07: the R43-18 bullet states the two-code split and that DIGEST_MISMATCH also covers an absent or unreadable file. No exit or code changes.
- **D49-08 (GC43B-IN-01/02, GC43C-IN-01..03, GC43D-IN-01..04):** "Additive fixes, B-02 replaced (Recommended)". B-01: the location gate in `tests/test_run_service_entry_gates.py` also scans `ast.ImportFrom` aliases and `getattr` / `__import__` calls with string arguments, and its docstring is qualified "by name". A new hit at HEAD is a developer stop. B-02: the self-referential `setitem` leg is removed (the only removed assertion, authorized) and replaced by a plant matrix over all eight pinned modules. C-01: three added plants (non-dict binding, non-str sha256, an emptied `PINNED_BOUND_FILE_SHA256S`), each asserting False. C-02: the T-43-88 correction is recorded in a Phase 49 record, and the historical `43-13-PLAN.md` is not edited. C-03: the description is corrected in the leg's comment or docstring. D-01: leg 6 asserts that demo3 refused, using a counter. D-02: leg 6 iterates over all residuals. D-03: the test also asserts `entry._bound_files_unchanged`. D-04: the docstring gains one sentence naming T-43-95 and legs 5-6. HTST-04 in Phase 50 overlaps these items; Phase 49 owns them (47-DEBT-DISPOSITION owner reading 3).
- **D49-09 (T-45-62, HRET-01):** "RETAINED_SET_UNREADABLE (Recommended)". A provenance record's `method` must be the str `"GET"` exactly. It is checked beside the status/error predicate (`run_service_retained.py:502`). A failure is the existing `RETAINED_SET_UNREADABLE`, and no new code is added. Named tests plant `"POST"`, `"get"` and a non-string, each refused, with a named load-bearing leg, while the recorded GET corpus still verifies.
- **D49-10 (CR45R3-W1, HRET-02):** "ASCII allowlist, case kept (Recommended)". In a fixture-only run, a fixture `source` is refused with the existing `RETAINED_OUTER_RECORD_ABSENT`, through the existing alias path (`_stage_two_arguments`, `run_service_entry.py:379-383`), when either it does not match `fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*`, or any of its segments equals `retained` once lowercased and stripped of `.`, `_` and `-`. No new code. Case is kept because measured fixture sources include `README.md`, `CODEOWNERS` and `.github/...`. The `_source_names_retained` / `carries_retained_alias` docstrings describe exactly what the tests prove. Named tests drive the eight CR45R3-W1 spellings. Every existing fixture source is measured as passing before the change, and the 45-file pin test and the transport sha pin still pass. `demo3_fixture_run.source_slot_problems` is not touched.
- **D49-11 (CR45-I1..I5, CR45R3-I1/I2, HRET-03):** "Fix with existing codes (Recommended)". Each item gets a named test and no new code is added. I1: the docstring says a `\n` is accepted at any position. I2: `type(index["schema_version"]) is int and == 1` (`:458`); otherwise `RETAINED_SET_UNREADABLE`. I3: a `None` retained directory raises `RetainedSetRefusedError(RETAINED_SET_BINDING_DIFFERS)` in place of the `Path(None)` TypeError (`run_service_entry.py:487` / `:363`). I4 and R3-I1: `RecursionError` is added to the retained module's `_READ_ERRORS` (`:149`), giving `RETAINED_SET_UNREADABLE`. I5: `required` in `schemas/run_service_manifest.schema.json:167-168` is alphabetised. R3-I2: the `replay` docstring says the null-binding rule is "(SEALED and FAILED only)"; BLOCKED replay is unchanged.
- **D49-12:** "Run-service + v6 + demo0 (Recommended)". The phase gate is one background run of every `tests/test_run_service_*.py`, `tests/test_v6_closing_packet.py` and `tests/test_v6_closing_gate.py`, and every `tests/test_demo0_*.py`. The governed six-shard suite waits for Phase 51.

### Claude's Discretion

- How the plans are split and waved, the exact test names, and where each docstring sentence goes.
- Which existing malformed finding CR43-10 reports, which must be one already produced by `_row_value_ok`'s failure path.
- Whether D49-09 and D49-11's I2 share a helper.
- Every plan names its permitted `src/`, `schemas/` and `tests/` paths (`.planning/v6.1-DISPATCH-RULE.md`).

### Deferred Ideas (OUT OF SCOPE)

- IN41-05 (the pin test checks the working tree, never HEAD): Phase 50, HTST-03.
- Applying the null-binding replay rule on BLOCKED (CR45R3-I2's optional half): not chosen.
- Lowercase identity canonicalisation (WR41-02's alternative): not chosen. Case variants stay distinct, and an accept row records why.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description (REQUIREMENTS.md:59-76) | Research support |
|----|-------------|------------------|
| HCON-01 | Equivalent target spellings handled per WR41-02; run ids of every fixture measured before and after | § Measured pins A (ids), § D49-01; rehearsed pattern and schema text; `.git` rejected, case kept |
| HCON-02 | IN41-01..07 each fixed or recorded | § D49-02 table: only IN41-03 changes behaviour; M2 broke 0 of 1490 tests |
| HSTO-01 | `publish_package` refuses a run that already has a terminal record; race stated in docstring and threat row | § D49-03; M3 broke only the `_unmatched` set-up (F1); ordering pitfall |
| HSTO-02 | Non-file at `manifest.json` and `read_journal` behave or are documented | § D49-04 (M4 broke 0 tests), § D49-05 |
| HTRM-01 | SEALED seal cross-check binds package content | § D49-06; M6 forced F2-F5; v6 files need no edit |
| HTRM-02 | CR43-10 and the GC43 items fixed or recorded | § D49-07, § D49-08; M7 forced F6-F7; gate hits measured at 0 by name |
| HRET-01 | Provenance `method` not exactly `"GET"` refused | § D49-09; M9 broke 0 tests; 12 recorded provenance files are all GET |
| HRET-02 | Look-alike fixture sources handled per ruling; docstring matches behaviour | § D49-10; 24 of 24 measured fixture sources pass; M10 broke 0 tests |
| HRET-03 | CR45-I1..I5 and CR45R3-I1/I2 each fixed or recorded | § D49-11 table; M11, M12, M13 broke 0 tests; manifest `required` has exactly one misplaced entry |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule.** Every `mitigate` row names an executable check that exists or is created by a task in the same plan (a test function name, a schema constraint, or a command with its assertion). Otherwise the row carries `accept` with a rationale. A gate that a plan describes but no task creates is a violation. A `checkpoint:human-verify` is never satisfied by agent text and never auto-approved.
- **Interpreter.** Always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). A PreToolUse guard denies it.
- **Protected worktree (T-1-11).** No `git clean`, `reset`, `stash`, `checkout --`, `restore --`, `merge` (the guard also matches `merge-base`). No `ruff check --fix` and no repo-wide ruff: lint only the files a task edits. Porcelain baseline: 268. Never stage `CLAUDE.md` or `tests/demo3_run_request_draft.py`.
- **Scope.** No live run, push, merge, dispatch or promotion. Every criterion is checkable by fixture test, code inspection or written record. The v4.1 DEMO-1B amendment does not apply to v6.1.
- **v6.1 dispatch rule** (`.planning/v6.1-DISPATCH-RULE.md`). Each PLAN.md carries `## Permitted paths (v6.1 dispatch rule)`. Always forbidden: `pyproject.toml`, `.gitignore` (pinned by the DEMO-1A reconciliation), any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, `../ems`. `scripts/` is a stop under the agent reading.
- **Lint contract.** Ruff-clean is not enough: the line-length regression gate pins the E501 single-token carve-out set. Keep new lines at 100 characters or fewer and run `tests/test_lint_line_length_regression.py` after lint.
- **Memory-derived rules that bind this phase:** background every pytest run longer than a minute; one pytest process at a time (fixed `.pytest-temp` basetemp collides); never judge pass/fail from a piped exit code; ruled behaviour changes need an in-memory `test_<rule>_is_load_bearing` leg because on-disk disarm edits are denied by the classifier; never write `with ... as monkeypatch:` (a v4.1 consumption-record sweep refuses it); keep planning-doc edits line-neutral.

## Architectural Responsibility Map

| Capability | Primary tier | Secondary | Rationale |
|---|---|---|---|
| Target spelling (`.git`) | Request contract (`run_service_request.py`) | Three schemas; `run_service_chain` (reads the same constant at `:378`) | One constant feeds stage 1, scope well-formedness and the manifest check; the schemas mirror it and a test pins the agreement |
| Package into a terminal run | Store (`_publish_run_file`) | Terminal seal cross-check (detective) | The store owns file publication; `seal_problems` detects a package that arrives anyway |
| Non-file manifest | Store (`_manifest_bytes`) | — | The one manifest reader behind four callers |
| Package content binding | Terminal (`seal_problems`) | Entry `_sealed_consistent` already compares the digest (D44-08) | One cross-check shared by replay, the SC1 checker and the entry |
| Retained provenance and index shape | Retained (`_provenance_reads_ok`, `_index_shape_ok`) | — | The module that reads the set |
| Fixture-source look-alikes | Retained (`_source_names_retained`) | Entry `_stage_two_arguments` / acceptance (callers, unchanged logic) | The predicate lives in retained; two entry call sites already route it |
| Docstrings (IN41, GC43, CR45) | The module they describe | — | No tier question |

## Standard Stack

No package is installed. The stack is the repository's own: venv CPython **3.12.10**, pytest **8.4.2** and `jsonschema` (Draft 2020-12) already in the venv `[VERIFIED: tool run in this session]`. `pyproject.toml:28` sets `addopts = "--basetemp=.pytest-temp"`, so two pytest runs must never overlap.

## Package Legitimacy Audit

Not applicable: the phase installs no external package. **Packages removed:** none. **Packages flagged:** none.

## Measured Pins and Baselines

### A. Fixture run ids (HCON-01 / SC1), pre-registered at HEAD `86fd130466`

`r49_runids.py` imported `hayes_verify` from this repository (asserted by path) and computed:

| Request | Run id | Pinned where |
|---|---|---|
| `VALID_REQUEST` (`tests/test_run_service_authorization.py`), target `https://github.com/oscarmackjr-twg/RiskMVP` | `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09` | The 7 files named in D49-01: `test_run_service_consumption.py:55`, `crash_matrix.py:51`, `identity.py:44` and `:91`, `ledger.py:63`, `replay.py:65`, `resume.py:79`, `single_use.py:53`. All seven are this one id. |
| Same request with `run_authorization_id` `RSA-PHASE44-TEST-02` (the second request of the single-use and identity tests) | `SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb` | Not pinned as a literal anywhere; derived in tests |

`SVC-000...0` (crash matrix `:1885`, `:2009`, `:2018`) is a placeholder literal, not a computed id. No fixture target ends in `.git`, and `identity_of` is untouched, so no id can move. **The before and after record must be a written line in the plan SUMMARY with these two values, plus a named test asserting the baseline id** (the existing `test_each_bound_field_changes_the_identity_end_to_end` asserts it at `identity.py:91`; a new `test_fixture_run_ids_do_not_move_under_the_target_rule` should assert both ids).

### B. The rehearsed D49-01 pattern (in memory, `r49_runids.py`, `r49_schema.py`)

Code pattern: prefix a negative lookahead, `(?!.*\.git$)https://github\.com/...` (the existing tail is unchanged). Schema pattern: insert `(?!.*\.git$)` after the existing `^(?!.*\n)`. The result:

| Target | Old | New code | New schema (3 of 3) |
|---|---|---|---|
| `.../oscarmackjr-twg/RiskMVP` | accept | accept | accept |
| `.../RiskMVP.git` | accept | **refuse** | **refuse** |
| `.../RiskMVP.git.git`, `.../a.git` | accept | refuse | refuse |
| `.../RiskMVP.GIT`, `.../RiskMVP.gitx` | accept | accept | accept |
| `.../OSCARMACKJR-TWG/riskmvp` | accept | accept | accept |
| `https://github.com/oscar.git/RiskMVP` (a `.git` owner, not a suffix) | accept | accept | accept |
| trailing `\n` variants | refuse | refuse | refuse |

Code and schema agree on all eleven probes. The three schema edits are **line-neutral** (`r49_schema.py`: line delta 0, canonical form kept, `Draft202012Validator.check_schema` passes). `TARGET_REPOSITORY_PATTERN` has two further readers: `run_service_request.py:145` (stage 1) and `:360` (scope), and `run_service_chain.py:378` (manifest well-formedness); all follow the constant. The retained module's own `repository_name_of` already rejects `.git` (`run_service_retained.py:717`).

### C. Store line pins

`MEASURED_LOCATION_SITES` pins `run_service_store.py` at `:167` (`realpath`), `:200` and `:317` (`absolute`) (`tests/test_run_service_entry_gates.py:108-123`), asserted by `test_the_entry_closure_reads_no_environment_variable` (`:447`). Every D49-03/04/05 edit site is at or below `:451`. **Rule for the plan:** every store docstring or code edit goes at line 318 or later and must not change the line count above it. In particular, the module docstring (lines 1-47) must not be edited. HEAD sites: `_manifest_bytes` `:451`, `read_journal` `:629`, `_publish_run_file` `:637` (CONTEXT says `:639`), `publish_package` `:653`.

### D. Location-gate hits at HEAD (D49-08 B-01), `r49_locgate.py` over the 17-module closure

| Scan | Hits at HEAD |
|---|---|
| `ast.ImportFrom` alias whose `name` is in `LOCATION_NAMES` | **0** |
| `getattr` / `__import__` call whose string argument (constant-folded across `+`) names a `LOCATION_NAMES` member | **0** |
| `getattr` / `__import__` call with *any* string argument | **3**: `demo1a_assessment_package_writer` `getattr(..., 'st_reparse_tag')` (`:160`), `getattr(..., 'winerror')` (`:189`), `run_service_store` `getattr(..., 'st_reparse_tag')` (`:178`) |

Folding matters: the review's own example is `getattr(Path("b"), "abs" + "olute")()`, a `BinOp` of two constants, so a plain `Constant` check would miss it. `MEASURED_LOCATION_READS` has **8** `(module, name)` pairs over **5** modules (`aa4_run_record_sink`, `demo1a_assessment_package_writer`, `demo1a_contracts`, `demo3_fixture_run`, `run_service_store`); "all eight pinned modules" in B-02 can only mean the eight pairs (see Open Question 3).

### E. Fixture sources (D49-10), `r49_sources.py`

The run-service fixtures are `tests/demo3_run_fixtures/clean/manifest.json` and `.../mismatch/manifest.json`: 24 distinct `fixture:` sources, **0 refused** by the allowlist or the normalised-`retained` rule. The `README.md`, `CODEOWNERS` and `.github/workflows/ci.yml` sources that motivated "case kept" are in the demo1a golden packages (`tests/fixtures/demo1a/golden/*/package.json`, spelled `fixture:demo1a-fixture-repository/...`), which no `_stage_two_arguments` call reads. The in-memory M10 run over all 1490 tests refused no existing fixture, so the pre-change measurement the ruling asks for is already done for every source a test builds. The plan should still re-assert it as a named test (`test_every_existing_fixture_source_passes_the_allowlist`) so it is not executor-derived.

### F. Provenance method (D49-09)

All 12 files in `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses/*.json` carry `"method": "GET"`; the writer sets `"method": "GET"` (`demo1b_retained_response_writer.py:166`); `_PROVENANCE_KEYS` already contains `method` (`run_service_retained.py:130-141`), so the key is present on every shaped record and the new check never sees a missing key.

### G. Shard floor and gate runtime

- `tests/suite_shards.json`: shard-6 (39 `run_service_*` files, both v6 files and 7 demo0 files) records `collected = 1735`; its AST floor is **1630**; headroom **105**. The other shards hold the remaining 24 demo0 files.
- Gate runtime (D49-12), measured: run-service plus v6, 1490 tests, **962.35 s (16 min)** under the mutant plugin, one process, no contention. Phase 48's recorded gate runs were 700.51 s and 3337.48 s for comparable sets. Per-file estimates (`tests/suite_estimates.json`): crash matrix 264 s, `test_v6_closing_packet.py` 270 s, `test_v6_closing_gate.py` 72 s, `test_run_service_applicability_pin.py` 72 s. **demo0 is the long pole:** `tests/test_demo0_*.py` collects **1119** tests (31 files). Run under the mutant plugin it reached 864 of 1119 in about 65 minutes and was then stopped by me (killed deliberately; the last running test was `tests/test_demo0_summary.py::test_the_ems_pin_is_imported_not_retyped`), so the full demo0 time is **at least 65 minutes, more likely 75 to 120**, and was not measured to the end. Its only failures were 2 of 864: `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` and `::test_a_stale_provenance_value_is_detected`. These are the memory's recurring "DEMO-0 provenance reads live EMS HEAD" failures (the plugin changes no demo0 input), so they are expected in the D49-12 gate regardless of Phase 49 and must be adjudicated by the developer or the orchestrator, not fixed here. Quote **about 1.5 to 2.5 hours** for the whole D49-12 gate, `workflow.test_gate_timeout` (2400 s) is exceeded, and the run must be a single `run_in_background` command with no other pytest alive.

## Per-Item Site Map, Target State and Current Test Coverage

Line numbers are HEAD's. "Existing tests" lists the tests that assert the current behaviour or that the change could touch, as found by grep and by the in-memory run.

### Request contract

| Item | Site | Target (from the ruling) | Existing tests | Measured effect |
|---|---|---|---|---|
| D49-01 | `run_service_request.py:53-55`; schemas `run_service_request.schema.json` (`properties.target_repository.pattern`), `run_service_authorization.schema.json` (`properties.scope.properties.target_repository.pattern`), `run_service_manifest.schema.json` (`properties.target_repository.pattern`) | Trailing `.git` refused by the existing `SVC_TARGET_REPOSITORY_INVALID` (stage 1), scope malformed (`_scope_well_formed` `:356-363`), manifest malformed; case stays | `test_hand_checks_agree_with_the_request_schema` (`test_run_service_request.py:373`, no `.git` case today), `test_each_field_degenerate_value_is_refused_with_its_own_code` (`:350`), `test_the_request_schema_is_closed_and_every_string_is_constrained` (`:333`); `test_run_service_retained_refusals.py:375` already passes `.git` to `acceptance_problem` (unaffected: it bypasses stage 1) | M1: 0 failures |
| D49-02 IN41-01 | `run_service_request.py:198` | Keep `len(set(value)) == len(value)`, add a belt-and-braces comment | none | no behaviour change |
| D49-02 IN41-02 | module docstring, `run_service_request.py:1-30` | Say the chains late-bind through `globals()` by design (`_first_refusal` `:236-243`) | none pin the text | docstring only |
| D49-02 IN41-03 | `run_service_lifecycle.py:63-65` | `type(from_state) is str and type(to_state) is str and (from_state, to_state) in LEGAL_TRANSITIONS` | `test_every_ordered_state_pair_is_classified` (`test_run_service_lifecycle.py:184`), `:212-217`, `test_run_service_single_use.py:415`; all pass only strs | M2: 0 failures. `is_legal(["RECEIVED"], "VALIDATED")` raises `TypeError` today |
| D49-02 IN41-04 | `derive_state` docstring `:68-75` | Say RECEIVED is implicit and never an entered state | `test_state_is_a_fold_over_the_entered_states` (`:220`, already asserts the behaviour) | docstring only |
| D49-02 IN41-06 | `test_run_service_request.py:373-397` | Comment: agreement scope is JSON-native values only | the test itself | comment only |
| D49-02 IN41-07 | docstrings of `identity_of` / `request_digest` / `run_id_for`, `:277-304` | Say they mint ids for stage-2-refused requests | none | docstring only |

### Store

| Item | Site | Target | Existing tests | Measured effect |
|---|---|---|---|---|
| D49-03 | `_publish_run_file` `:637-650`, for `file_name == PACKAGE_FILE_NAME`, after `_manifest_bytes` and before `_publish_exclusive` | `os.path.lexists(run_directory / TERMINAL_FILE_NAME)` raises `StoreRefusedError(STORE_RECORD_EXISTS, detail=run_id)`; `os` is already imported and `os.path` is on the store gate's allowlist (`OS_ATTRIBUTE_ALLOWLIST`, `test_run_service_store_gates.py:126`) | `test_run_service_store_sealed.py:244-260` (second publish of the same file), `:278` (type errors), `:340-351` (read back) | M3: only the `_unmatched` set-up (F1) |
| D49-04 | `_manifest_bytes` `:451-458`: `os.path.lexists(manifest_path)` false -> `STORE_RUN_ABSENT`; exists but `not is_file()` -> `STORE_LOG_NOT_INTACT`; else read | Readers behind it: `append_event` (`:592`), `read_run` (`:623`), `_publish_run_file` (`:648`), `read_sealed_files` (`:687`) | `STORE_RUN_ABSENT` is asserted at `test_run_service_store_records.py:625` and `:627`, `test_run_service_store_sealed.py:269` and listed at `test_run_service_store.py:53`; all plant an *absent* run | M4: 0 failures. No existing test plants a non-file at `manifest.json` |
| D49-05 | `read_journal` docstring `:629-634` | Say it is the operator and test read side with no service consumer by design; no code change | journal round trips exist (`test_run_service_store_journal.py:120-180`, `test_run_service_single_use.py:116`, `test_run_service_entry.py:618`) | docstring plus one new named test |

### Terminal

| Item | Site | Target | Existing tests | Measured effect |
|---|---|---|---|---|
| D49-06 | constant after `:211`; tuple `:212-226`; branch in `seal_problems` `:577-607`, inside the `else:` after `_bound_problems` and the presence check; docstrings `:32-34` and `:577-590` | `SEAL_FINDING_CODES` becomes 14 with the new code directly after `TERMINAL_PACKAGE_PRESENCE_MISMATCH`. Compare `chain.sha256_hex(package_bytes)` with `chain._parsed_dict(terminal_bytes)["package_sha256"]` for a SEALED final event. **Use `chain.sha256_hex`; no new import is needed** (the terminal closure is pinned by `test_run_service_terminal_gates.py`). | `test_run_service_terminal.py:450`, `:715`, `:640`, `:708`; `test_run_service_replay.py:215`; `test_run_service_resume.py:1322`; readers of `SEAL_FINDING_CODES`: the terminal module, `test_run_service_terminal.py:450,715`, `test_v6_closing_packet.py:1597,1655`, `tests/v6_closing_packet.py:1652` | M6: F2-F5 and the resume stand-in (F3). v6 files pass untouched |
| D49-07 CR43-10 | `_row_value_ok` `:384-395` | Add `row["unresolved_condition"] is None or row["unresolved_condition"]["control_id"] == row["control_id"]`; failure is `TERMINAL_VALUE_MALFORMED` (the finding `terminal_record_problems` already derives from `_row_value_ok`, `:476`). `_condition_ok` has already checked the dict shape by then, but the new clause must guard `type(condition) is dict` itself because `_row_value_ok` evaluates its clauses in order and `_condition_ok` sits after the new clause if appended last; put the new clause after `_condition_ok(...)`. | `test_the_builder_agrees_with_the_schema` (`:419`), `HAND_STRICTER` (`:402`) | M7: F6, F7 |
| D49-07 GC43-IN-05 | entry docstring (the precedence sentence), `run_service_entry.py` module docstring around the pre-run applicability copy (`_pre_run_applicability_refusal` `:666`) | State that an absent store root with unbound records answers `SVC_APPLICABILITY_NOT_BOUND` (34) while bound records answer `STORE_ROOT_ABSENT` (33) | none pin the text | docstring only |
| D49-07 GC43-IN-07 | entry docstring, R43-18 bullet (`:87`) | State the two-code split (`SVC_BOUND_FILE_DIGEST_MISMATCH` exit 34 from the command, `SVC_BOUND_FILES_NOT_PINNED` BLOCKED from a run) and that DIGEST_MISMATCH also covers an absent or unreadable file | `test_run_service_command.py:583` (deleted file reports DIGEST_MISMATCH) | docstring only |

### Gates and tests (D49-08), all in existing test files

| Item | Site (HEAD) | Change |
|---|---|---|
| B-01 | `tests/test_run_service_entry_gates.py:191-224` (`_named_reads`, `module_location_sites`) and the module docstring `:15-18` | Add the `ImportFrom` alias and folded-string `getattr`/`__import__` branches; qualify the docstring "by name". Pre-register 0 new hits (§ D). |
| B-02 | `test_the_location_site_gate_is_load_bearing`, `:516-540` (the `monkeypatch.setitem(globals(), "module_location_sites", collapsed)` leg) | Remove that leg, add a plant matrix: for each of the 8 `MEASURED_LOCATION_READS` pairs plant one call into a tmp copy of its module and assert the site list grows by exactly that site. One `def`, looped. |
| C-01 | `test_run_service_entry.py:1148-1159` (leg 5 of `test_the_document_bindings_check_is_load_bearing`) | Plant `bindings[key] = "x"`, `bindings[key]["sha256"] = 0`, and `monkeypatch.setattr(entry, "PINNED_BOUND_FILE_SHA256S", {})`, each asserting `_document_bindings_pinned(...) is False` |
| C-02 | a Phase 49 record (planning only) | Record that T-43-88 must cite leg 4 of `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run` (`test_run_service_entry.py` leg 4, `FIXTURE_MANIFEST_UNUSABLE`), not the SC1 row. `43-13-PLAN.md` is not edited. |
| C-03 | comment of the recheck test's leg 2, `test_run_service_entry.py:1034-1045` | Say leg 2 proves the *pair* is load-bearing and the recheck in isolation is carried by leg 1's three schema variants |
| D-01, D-02, D-03 | `test_run_service_replay.py:603-690` (`residual_run` `:708`, legs 5-6 `:733-765`) | `residual_run` wraps `fixture_run.build_document` with the existing `_Counting` (`:110`) and the test asserts `counting.refusals == [<demo3 cause>]`; leg 6 iterates all five `residuals`, and leg 5's `_bound_files_pinned` assertion is joined by `entry._bound_files_unchanged(repository_root)` |
| D-04 | docstring of `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run` (`:603-610`) | One sentence naming T-43-95 and legs 5-6 |

### Retained

| Item | Site | Target | Existing tests | Measured effect |
|---|---|---|---|---|
| D49-09 | `_provenance_reads_ok` `:500-502` | Add `type(record["method"]) is str and record["method"] == "GET"` (keeps the seam name, so the existing in-memory disarm pattern at `test_run_service_retained_gaps.py:222-232` works for a method plant) | `test_a_retained_response_that_did_not_read_is_refused` (`:206`), `test_provenance_reads_ok_is_load_bearing` (`:222`); neither plants `method` | M9: 0 failures |
| D49-10 | `_source_names_retained` `:327-336`, `carries_retained_alias` `:339-352` | A `fixture:`-prefixed source that fails `fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*` or has a segment equal to `retained` after `lower()` and stripping `.`, `_`, `-` reports True. Callers: `_stage_two_arguments` `:379` (raises `RETAINED_OUTER_RECORD_ABSENT`), acceptance `:1775` (answers exit 35, `SVC_FIXTURE_MANIFEST_UNREADABLE`), `_fixture_carries_retained_alias` `:351`. `demo3_fixture_run` is untouched. | `test_a_retained_alias_variant_is_recognised` (`gaps_two.py:140`), `test_a_fixture_only_run_over_an_alias_variant_is_refused` (`:155`), `test_source_names_retained_is_load_bearing` (`:167`), `test_carries_retained_alias_reads_the_records` (`gaps.py:173`), `test_stage_two_refuses_a_retained_alias_in_a_fixture_only_run` (`gaps.py:259`) | M10: 0 failures |
| D49-11 I1 | `decode_base64` docstring `:173-179` | Say a `\n` is accepted at any position (`"QQ=\n="` decodes, `"\n\n\n"` decodes to empty) | none | docstring only |
| D49-11 I2 | `_index_shape_ok` `:458` | `type(index["schema_version"]) is int and index["schema_version"] == 1`; the existing failure path (`:493-494` area, `_verified_view`) already answers `RETAINED_SET_UNREADABLE` | `test_run_service_retained.py` index tests | M11: 0 failures |
| D49-11 I3 | `_stage_two_arguments` `:386` (CONTEXT cites `:363` and `:487`; the `Path(given.pop(...))` is at `:386`, and `_stage_two_keywords` at `:487` is the producer of the `None`) | `RetainedSetRefusedError(RETAINED_SET_BINDING_DIFFERS, ...)` before `Path(...)`. Not reachable through `run`/`main` (`_retained_target_problem` refuses first), so the test drives `_stage_two_arguments` directly. | `test_run_service_retained_gaps.py:259` family | M12: 0 failures |
| D49-11 I4, R3-I1 | `_READ_ERRORS` `:149-156` | Append `RecursionError`; `verify_retained_set` (`:619`), `acceptance_problem` (`:733`, `:738`) and `package_binding_problem` (`:769`) all catch the tuple at exception time | `test_run_service_retained_gaps_two.py:238` disarms `_READ_ERRORS` to `()` | M13: 0 failures |
| D49-11 I5 | `schemas/run_service_manifest.schema.json:158-168` | Move `retained_set_sha256` between `request_record_sha256` and `run_id`. `r49_schema.py` shows it is the only misordered entry; the request and authorization `required` lists are already sorted. | tests compare `sorted(required)` only | schema edit is line-neutral |
| D49-11 R3-I2 | `replay` docstring `run_service_entry.py:1860-1866` | Add "(SEALED and FAILED only)" after the null-binding sentence; BLOCKED unchanged | none pin the text | docstring only |

## Forced Assertion Changes (beyond the authorized names)

Found by the in-memory run (`mut_all.log`: 8 failed, 1482 passed; plus `mut_m6_resume.log` to unmask the resume tests). Under Q8 the orchestrator should put these to the developer in one question before dispatch.

| # | Test (file:line) | Forced by | Before | After |
|---|---|---|---|---|
| F1 | `tests/test_run_service_resume.py:1275` helper `_unmatched`, used by `test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished` (`:1295`), `test_the_finish_digest_check_is_load_bearing` (`:1322`) and `test_finishable_equals_the_post_append_seal_intact` (`:1467`) | D49-03 | Set-up publishes the SEALED terminal record first (via `_residue(terminal_state="SEALED")`), then `package.json` with other bytes. M3 made the set-up raise `STORE_RECORD_EXISTS`. | Set-up only: publish the other-bytes package first, then the terminal record. Every assertion byte-unchanged. |
| F2 | `tests/test_run_service_replay.py:215`, inside `test_replay_reports_each_planted_difference` | D49-06 | The stored package of a SEALED run overwritten with other canonical bytes replays `("REPLAY_PACKAGE_DIFFERS",)` | `("REPLAY_SEAL_INCONSISTENT",)`: replay returns the seal cross-check finding before any rebuild. `REPLAY_PACKAGE_DIFFERS` stays reachable and stays asserted at `:243`, `:244`, `:500`, `:528`. The test name does not change. |
| F3 | `tests/test_run_service_resume.py:1322` `test_the_finish_digest_check_is_load_bearing`, disarmed leg (`:1331-1351`) | D49-06 | The `pre_fix` stand-in (`seal_problems(...) == ()`) finishes over the unmatched package: `disarmed["terminal_state"] == "SEALED"`, exit 0 | After D49-06 `seal_problems` itself flags the unmatched package, so the stand-in refuses (measured: `reason_code STORE_LOG_NOT_INTACT`, `terminal_state None`). Set-up of the stand-in only: it drops `TERMINAL_PACKAGE_CONTENT_MISMATCH` from the findings, so the leg still shows the entry's own D44-08 digest check is what refuses. Assertions byte-unchanged. |
| F4 | `tests/test_run_service_terminal.py:451` in `test_the_code_table_is_complete_and_shaped` | D49-06 | `len(codes) == 11 + 6 + 13` | `11 + 6 + 14` (the 13 -> 14 count is authorized by name; this is the assertion that carries it) |
| F5 | `tests/test_run_service_terminal.py:715` in `test_seal_problems_binds_package_presence_to_terminal_state` | D49-06 | `SEAL_FINDING_CODES[-1] == TERMINAL_PACKAGE_PRESENCE_MISMATCH` | `[-2]` is the presence code and `[-1]` is the new code (the ruled placement "directly after") |
| F6 | `tests/test_run_service_terminal.py:231-243`, `test_the_rows_follow_the_profile_and_number_exactly_21`, the `22_rows` case | D49-07 | `extra_row = dict(rows[-1], control_id="EMS-CTRL-999")` keeps the copied row's condition `control_id`; `terminal_record_problems` answered `("TERMINAL_ROWS_MISMATCH",)` alone | With the new rule it answers `("TERMINAL_VALUE_MALFORMED", "TERMINAL_ROWS_MISMATCH")`. Set-up only: also set the extra row's condition `control_id` to `EMS-CTRL-999`, assertion byte-unchanged. (`_sealed_mutations`' own `extra_row` at `:326` needs no change: its expectation is `(False, False)`.) |
| F7 | `tests/test_run_service_terminal.py:418-419` in `test_the_builder_agrees_with_the_schema` | D49-07 | `len(mutations) == 46` and `len({labels}) == 46` | `47` and `47`: the one new labelled mutation (suggested label `row_condition:control_id_differs`, with `HAND_STRICTER` gaining that one label) |

Not forced, measured: D49-01, D49-02, D49-04, D49-05, D49-09, D49-10 and D49-11 broke **no** existing test. The two v6 closing files, the crash matrix (687 tests) and `test_run_service_pins.py` passed unchanged under M1-M13.

**One non-failure that is a trap:** M3 also made `test_run_service_store_sealed.py::test_a_sealed_file_needs_an_opened_run` fail, but only because the plugin built the terminal path before the store validated a malformed `run_id` (`TypeError ... Path / int`). It is a fidelity artefact, not a forced change. It does show the real edit's required order: put the terminal check **after** `_run_directory(...)`, `_require_link_free(...)` and `_manifest_bytes(...)`, so a malformed id still raises `ValueError` and an absent run still answers `STORE_RUN_ABSENT`.

## Architecture Patterns

### Change flow

```
request ──check_request──► TARGET_REPOSITORY_PATTERN (.git refused)  [D49-01]
           │                 ├─ request schema   ┐
           │                 ├─ authorization scope schema  ├─ agreement test
           │                 └─ manifest schema  ┘
           ▼
 run_service_store ── _publish_run_file(package.json) ─► lexists(terminal.json)? ─► STORE_RECORD_EXISTS [D49-03]
           │          _manifest_bytes ─► lexists? no ─► STORE_RUN_ABSENT ; not a file ─► STORE_LOG_NOT_INTACT [D49-04]
           ▼
 run_service_terminal ── seal_problems ─► presence ok? ─► sha256(package) == record.package_sha256 ? [D49-06]
           │                              else TERMINAL_PACKAGE_CONTENT_MISMATCH (14th seal code)
           │          ── _row_value_ok ─► condition.control_id == row.control_id  [D49-07]
           ▼
 run_service_retained ── _provenance_reads_ok (status 200, error None, method "GET") [D49-09]
                      ── _index_shape_ok (schema_version is int 1)                   [D49-11 I2]
                      ── _READ_ERRORS += RecursionError                              [D49-11 I4]
                      ── _source_names_retained (allowlist + normalised segment)     [D49-10]
 run_service_entry ── _stage_two_arguments (None dir -> RETAINED_SET_BINDING_DIFFERS) [D49-11 I3]
                   ── docstrings: GC43-IN-05/07, replay "(SEALED and FAILED only)"
```

### Pattern 1: a ruled behaviour change keeps its seam name

Every predicate in these modules is looked up by name at call time (`globals()[...]`), and every ruled change needs an in-memory `test_<rule>_is_load_bearing` leg. Put the new condition **inside the existing named predicate** where one exists (`_provenance_reads_ok`, `_row_value_ok`, `_index_shape_ok`, `_source_names_retained`, `is_legal`, `_manifest_bytes`), so the disarm leg rebinds one name. For D49-06 and D49-03, where the check is a new branch in a larger function, add a small named helper (`_package_content_ok(entered_state, package_bytes, record)` in the terminal module, called through `globals()["_package_content_ok"]` exactly like `_package_presence_ok` at `:597`; `_terminal_absent(...)`-style helper in the store) so the leg can rebind it. A new private helper in an existing module is not a new module and adds no spec token.

### Pattern 2: the load-bearing leg, in memory

Follow `test_provenance_reads_ok_is_load_bearing` (`test_run_service_retained_gaps.py:222-232`): assert refused, `disarm = pytest.MonkeyPatch()`, `try: disarm.setattr(module, "_name", lambda ...: True) ... finally: disarm.undo()`, assert the defect now passes, assert restored. Never edit a file on disk to disarm (the classifier denies it), and never use `with pytest.MonkeyPatch.context() as monkeypatch:` (the consumption-record sweep refuses that spelling).

### Anti-patterns to avoid

- **Editing `SERVICE_FIGURES["seal_finding_codes"]` from 13 to 14** (`test_v6_closing_packet.py:1655`). The figure is compared with freeze commit K's tree, which has 13. The in-memory run proved the unmodified v6 files pass with 14 in the worktree.
- **Putting the terminal check before `_manifest_bytes` in the store** (see the trap above).
- **A new `src/hayes_verify` module** for the allowlist or the package-content check: it risks AUTH-04 reclassification, adds a crash-matrix name-list entry in four lists, and is unneeded.
- **Editing the store module docstring** (lines 1-47) or adding an import: it moves the `:167/:200/:317` pins.
- **A new test file**: breaks `test_every_test_file_is_assigned_to_exactly_one_shard`.
- **`ruff check --fix` or repo-wide ruff**, `.gitignore`, `pyproject.toml`, `conftest.py`: forbidden.
- **Editing `43-13-PLAN.md`** (C-02) or any completed-phase planning text: the record goes in a Phase 49 file.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---|---|---|---|
| Package digest | `hashlib` import in the terminal module | `chain.sha256_hex` (already used at `run_service_terminal.py:351` and `:535`) | The terminal import closure is pinned; the helper is already the module's digest |
| Canonical parse of the terminal bytes | A second JSON parse | `chain._parsed_dict(terminal_bytes)` / `chain._canonical_document` as `_bound_problems` does (`:538`) | Keeps the "canonical or no document" rule |
| Schema/hand agreement for the new target pattern | A new agreement harness | Append cases to `_agreement_cases` / `_degenerate_values` (`test_run_service_request.py`) and use `SCHEMA_NAMES` in `test_run_service_retained_gates.py:362` for the three-schema leg | The existing agreement test already fails on any hand/schema disagreement |
| Planting a provenance defect | A new writer | `_plant_provenance`, `_fresh`, `_cause` in `test_run_service_retained_gaps.py` | Same set builder and same refusal reader as the status/error plants |
| Counting demo3 refusals (D-01) | A new wrapper | `_Counting` (`test_run_service_replay.py:110`) | Already records each `FixtureRunRefusedError` code |
| Constant-folding a string for the gate | `eval` | A 6-line recursive `ast.BinOp` fold (`r49_locgate.py:fold`) | `eval` is forbidden by the purity gates; the fold is trivial |

## Common Pitfalls

1. **Running the crash matrix with uncommitted `src/`.** `test_every_swept_src_file_matches_its_head_blob` (crash matrix, ~`:8720`) fails while a swept src file differs from HEAD. Commit `src/` before the gate run (plan 49-06) and before any crash-matrix run.
2. **Moving the store line pins.** See § C. Edit only below line 318 and keep the line count above it.
3. **The `:167/200/317` literals are the only line pins in the store**, but `MEASURED_LOCATION_SITES` also pins `demo3_fixture_run.py:590/673` and three `aa4`/`demo1a` modules; no D49 item touches those.
4. **Shard floor.** Count new `def test_` names against the 105 headroom; parametrise or loop inside one def. The plan-level estimate below is about 45.
5. **v6 follow-through.** The Q8 authorization to touch `tests/v6_closing_packet.py` / `test_v6_closing_packet.py` is not needed. Do not use it. If a later measurement shows a v6 test red, that is a new finding for the orchestrator, not a licence to edit the `13`.
6. **Replay's early return.** After D49-06 a swapped SEALED package returns `REPLAY_SEAL_INCONSISTENT` before the rebuild, so a replay test that swaps a stored package expecting `REPLAY_PACKAGE_DIFFERS` (F2) is the only such case; rebuild-side `REPLAY_PACKAGE_DIFFERS` tests are unaffected.
7. **`_sealed_consistent` already compares the package digest** (`run_service_entry.py:1005-1028`, D44-08). D49-06 makes the terminal cross-check carry it too. Leave the entry check in place (it is out of scope and F3's stand-in relies on it).
8. **Case-variant `.GIT`.** The ruled rule rejects a trailing lowercase `.git` only; `.GIT` and `.gitx` stay accepted and distinct. Pin that with a named test so the accept row's rationale is true, and surface it (Open Question 2).
9. **Allowlist prefix case.** `_source_names_retained` today tests `source.lower().startswith("fixture:")`; the ruled regex is lowercase `fixture:`. A source spelled `FIXTURE:...` therefore fails the allowlist and is refused (it already fails the slot check, which is case-sensitive at `acquisition.FIXTURE_SOURCE_PREFIX`). No existing fixture uses it.
10. **Planning-doc line numbers.** Memory: plans that hard-code RESEARCH.md line numbers break when a planning edit shifts them. Reference sites by function name; the HEAD line numbers here are for orientation.
11. **DEMO-0 provenance reads live EMS HEAD** (memory). If a `tests/test_demo0_summary*.py` test fails in the gate run, check `git log` of the sibling tree through a script before attributing it to Phase 49.
12. **Line length.** New lines at 100 characters or fewer; run `tests/test_lint_line_length_regression.py` after lint (memory: ruff-clean is not the contract).

## Code Examples

Sketches for the planner, not verbatim code.

### D49-01 pattern (code and schema)

```python
# run_service_request.py:53-55 -- prefix the existing pattern; the tail is unchanged
TARGET_REPOSITORY_PATTERN: Final[str] = (
    "(?!.*\\.git$)https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*"
)
```
```json
"pattern": "^(?!.*\\n)(?!.*\\.git$)https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$"
```
(Both rehearsed: § B.)

### D49-03 / D49-04 store

```python
# _manifest_bytes (:451)
try:
    if not os.path.lexists(manifest_path):
        raise StoreRefusedError(STORE_RUN_ABSENT, detail=run_id)
    if not manifest_path.is_file():
        raise StoreRefusedError(STORE_LOG_NOT_INTACT, detail=run_id)
    return manifest_path.read_bytes()
except OSError as exc:
    raise _read_failed(STORE_LOG_NOT_INTACT, exc) from exc

# _publish_run_file (:637), after _manifest_bytes(...) and before _publish_exclusive(...)
if file_name == PACKAGE_FILE_NAME and os.path.lexists(run_directory / TERMINAL_FILE_NAME):
    raise StoreRefusedError(STORE_RECORD_EXISTS, detail=run_id)
```

### D49-06 terminal

```python
# after TERMINAL_PACKAGE_PRESENCE_MISMATCH (:211)
TERMINAL_PACKAGE_CONTENT_MISMATCH: Final[str] = "TERMINAL_PACKAGE_CONTENT_MISMATCH"
# SEAL_FINDING_CODES: insert directly after TERMINAL_PACKAGE_PRESENCE_MISMATCH (13 -> 14)

# seal_problems, in the else: branch after the presence check
if not globals()["_package_content_ok"](entered_state, package_bytes, terminal_bytes):
    found.add(TERMINAL_PACKAGE_CONTENT_MISMATCH)
```
`_package_content_ok` is True unless the state is SEALED, a package is present, the terminal record parses and `chain.sha256_hex(package_bytes) != record["package_sha256"]`. In-memory prototype `r49_mutants.py:M6` passed the crash matrix (every row's `seal_problems == ()` assertion), the replay suite apart from F2, and both v6 files.

### D49-07 `_row_value_ok` and the test extension

```python
# append after the existing _condition_ok(...) clause, so the dict shape is already proven
and (row["unresolved_condition"] is None
     or row["unresolved_condition"]["control_id"] == row["control_id"])
# test: ("row_condition:control_id_differs", _set((*condition, "control_id"), "EMS-CTRL-010"))
# HAND_STRICTER gains "row_condition:control_id_differs"; len(mutations) 46 -> 47
```

### D49-10 predicate

```python
_FIXTURE_SOURCE_ALLOWLIST = r"fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*"
def _source_names_retained(source):
    if type(source) is not str or not source.lower().startswith("fixture:"):
        return False
    if re.fullmatch(_FIXTURE_SOURCE_ALLOWLIST, source) is None:
        return True
    segments = source[len("fixture:"):].split("/")
    return any(re.sub(r"[._-]", "", s.lower()) == "retained" for s in segments)
```
(Prototype `M10` passed 1490 tests. The name `_source_names_retained` no longer says what it checks; the docstring must say it also flags non-allowlist sources, per the ruling's "docstrings describe exactly what the tests prove".)

## State of the Art

Not applicable: the phase is internal hardening with no library or ecosystem change. The pattern follows Phases 45 to 48.

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | `.GIT` (upper case) stays accepted under "keep case", i.e. only a lowercase trailing `.git` is rejected | § B, Open Question 2 | If the developer meant a case-insensitive `.git` rule, the pattern, schemas and accept row change |
| A2 | B-01 means a `getattr` / `__import__` string that names a location call, not any string argument | § D, Open Question 1 | Under the any-string reading there are 3 hits at HEAD and the ruling makes that a stop |
| A3 | "All eight pinned modules" (B-02) means the eight `(module, name)` pairs of `MEASURED_LOCATION_READS` | § D, Open Question 3 | A plant over all 17 closure modules is a larger matrix, not a stop |
| A4 | The F1, F3 and F6 changes are set-up changes (assertions byte-unchanged), as F5 was ruled in Phase 48 (R48-02) | § Forced Assertion Changes | If the developer treats them as assertion changes they are listed in the Phase 51 packet |
| A5 | The in-memory plugin is faithful to the ruled behaviour for the test-visible paths | § Summary | A real edit could differ from the prototype (for example the order of checks in `_publish_run_file`); the gate run after the real edits is the check |
| A6 | The gate plan can commit `src/` before the crash matrix runs | § Pitfalls | If src is uncommitted the swept-blob test fails; planning concern only |

## Open Questions (RESOLVED)

1. **STOP, D49-08 B-01 reading.** By name (a folded string argument naming a `LOCATION_NAMES` member): 0 hits at HEAD, no stop. Any string argument: 3 hits (`st_reparse_tag` x2, `winerror`), which the ruling makes a stop. What we know: the review's fix text says "`getattr`/`__import__` calls with a string argument", and its example names a location call. Recommendation: put the two readings to the developer neutrally in the same call as the forced-change list; plan under by-name and pre-register the 0/0/0 counts so they are not executor-derived. **RESOLVED by R49-02** (`49-RULINGS-PLAN.md`, by name, 0 hits); carried by 49-03.
2. **STOP (one question, not a code stop), forced assertion changes F1-F7.** See the table. All seven are measured, none is named by a ruling, and F4 and F7 carry counts. Put them in one question as Phase 48 did (R48-02). Recommendation to offer: authorize all seven as listed, each test renamed only if its name becomes false (none does). **RESOLVED by R49-01** (`49-RULINGS-PLAN.md`, all seven authorized as listed).
3. **Non-stop, B-02 "eight pinned modules".** There are 8 pinned `(module, name)` pairs over 5 modules. Plan one plant per pair. If the developer meant all 17 closure modules the matrix grows but nothing else changes. Surface it at the plan check. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-03 plants the 8 pairs.
4. **Non-stop, `.GIT` casing (A1).** Surface at the plan check; the accept row records the reading. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-01 keeps `.GIT` accepted.
5. **Non-stop, fixture-only alias refusal has two entry points.** The ruling names `_stage_two_arguments` (`RETAINED_OUTER_RECORD_ABSENT`), but a fresh `run`/`main` call refuses the same fixture earlier, at acceptance (`:1775`), with `SVC_FIXTURE_MANIFEST_UNREADABLE` exit 35 and nothing written (the existing `test_a_fixture_only_run_over_an_alias_variant_is_refused` pins that). Both stay unchanged; the eight-spelling tests should drive both (the direct stage-two call and the acceptance exit 35). No new code. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-05 drives both entry points.
6. **Non-stop, the three residuals (D49-08 D-02).** Whether `_bound_files_unchanged -> False` yields `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null cause for all five `residuals` (including the `_document_valid` seam) was reasoned from the handler (`except FixtureRunRefusedError` seals the bound-file stop whenever the recheck fails) but not run. The executor measures it first and pre-registers it; a different result is a stop. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-03 Task 2 measures it first.
7. **Non-stop, D49-06 and the entry's duplicate check.** `_sealed_consistent` (D44-08) keeps comparing the digest. Removing it is outside the ruling. Leave it. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-04 leaves it in place.
8. **Non-stop, D49-12 demo0.** The demo0 tests are the AUTH-04 guard. Under the mutants 862 of the first 864 passed; the 2 failures are the known EMS-HEAD provenance pair (§ G). The remaining 255 tests (from `test_the_ems_pin_is_imported_not_retyped` on) were not reached, so the first real-edit gate run is the first measurement of them. Because no new module is added, the AUTH-04 reclassification risk is nil by construction; the gate run is the confirmation, not the design. **RESOLVED (orchestrator/planner reading, not a ruling):** 49-06's gate is the measurement.

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|---|---|---|---|---|
| venv CPython | all commands | yes | 3.12.10 | none needed |
| pytest | tests | yes | 8.4.2 | none needed |
| `jsonschema` | schema agreement | yes (in the venv; used by `r49_schema.py`) | Draft 2020-12 | none needed |
| git (read verbs only) | HEAD-blob sweep, K reads | yes | repository's | none needed |
| Git Bash | commands | yes (intermittent start-up crash, memory) | — | PowerShell |
| Context7 / ctx7 | docs | not needed | — | no library question in this phase |

Nothing is missing. `slopcheck` was not run: no package is installed.

## Validation Architecture

### Test framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 on CPython 3.12.10 (venv) |
| Config | `pyproject.toml:25-28` (`testpaths = ["tests"]`, `--basetemp=.pytest-temp`); `.planning/config.json` `test_command` |
| Quick run (per file, never the crash matrix in the foreground) | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/<file>.py` |
| Phase gate (D49-12), background only | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py tests/test_demo0_*.py` |

### Phase requirements to test map

New tests are all placed in existing files. `.` = the file exists; the test is new unless a row says edited.

| Req | Behaviour | Type | File (quick run) | Status |
|---|---|---|---|---|
| HCON-01 | `.git` refused by stage 1, `identity_of`, scope and each of the 3 schema patterns; case variants accepted by pattern, refused by scope; run ids unmoved | unit | `test_run_service_request.py`, `test_run_service_authorization.py`, `test_run_service_identity.py`, `test_run_service_retained_gates.py` (3-schema leg via `SCHEMA_NAMES`) (about 12 s together) | new; plus the existing agreement test extended |
| HCON-01 | `.git` rule load-bearing (in memory) | load-bearing | `test_run_service_request.py` | new |
| HCON-02 | `is_legal` False for non-str; comment/docstring items recorded with file:line | unit + record | `test_run_service_lifecycle.py` (0.2 s) | new |
| HSTO-01 | Package into a terminal run refused with `STORE_RECORD_EXISTS`; malformed id still `ValueError`, absent run still `STORE_RUN_ABSENT`; load-bearing leg | unit | `test_run_service_store_sealed.py` (0.8 s) | new; F1 in `test_run_service_resume.py` |
| HSTO-02 | Directory at `manifest.json`: each of the four readers answers `STORE_LOG_NOT_INTACT`; absent stays `STORE_RUN_ABSENT`; `write_manifest` unchanged | unit | `test_run_service_store_records.py` (12 s) | new |
| HSTO-02 | Journaled refusal round-trips through `read_journal` | unit | `test_run_service_store_journal.py` (0.7 s) | new |
| HTRM-01 | Swapped SEALED package -> `TERMINAL_PACKAGE_CONTENT_MISMATCH` only; BLOCKED/FAILED unchanged; replay -> `REPLAY_SEAL_INCONSISTENT` (F2); load-bearing leg | unit | `test_run_service_terminal.py` (0.8 s), `test_run_service_replay.py` (10 s) | new; F2-F5 edited |
| HTRM-02 | CR43-10 mismatch -> `TERMINAL_VALUE_MALFORMED`; labelled mutation; load-bearing leg | unit | `test_run_service_terminal.py` | new; F6-F7 edited |
| HTRM-02 | B-01..D-04 | unit/static | `test_run_service_entry_gates.py` (2 s), `test_run_service_entry.py` (20 s), `test_run_service_replay.py` | new/edited |
| HRET-01 | `"POST"`, `"get"`, non-string `method` -> `RETAINED_SET_UNREADABLE`; GET corpus verifies; load-bearing leg | unit | `test_run_service_retained_gaps.py` (7 s) | new |
| HRET-02 | Eight CR45R3-W1 spellings -> alias flagged, stage two raises `RETAINED_OUTER_RECORD_ABSENT`, acceptance exit 35; every existing fixture source passes; docstring check | unit | `test_run_service_retained_gaps_two.py` (4 s) | new |
| HRET-03 | I1 decode pins; I2 `true`/`1.0` index version -> `RETAINED_SET_UNREADABLE`; I3; I4/R3-I1 deep JSON -> `RETAINED_SET_UNREADABLE`; I5 `required` sorted; R3-I2 docstring plus BLOCKED replay unchanged | unit | `test_run_service_retained.py` (48 s), `test_run_service_retained_gaps.py`, `test_run_service_retained_gaps_two.py`, `test_run_service_retained_gates.py` (I5, 9 s) | new |
| Pins | 45 certified files byte-unchanged; transport sha | regression | `test_run_service_pins.py` (5 s), `test_run_service_retained_gates.py` | existing |
| Floor | shard-6 collected count clears the AST floor | regression | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | existing |

### Sampling rate

- **Per task commit:** the quick runs of the edited files (all under 1 minute except `test_run_service_retained.py` at 48 s and `test_run_service_store_records.py` at 12 s).
- **Per plan end:** the plan's files plus `test_run_service_entry_gates.py` and `test_run_service_pins.py`; the crash matrix only in the background after `src/` is committed (about 264 s).
- **Phase gate:** the D49-12 command in the background, no concurrent pytest, never judged from a piped exit code. Measured: 16 min for the run-service and v6 part; demo0 (1119 tests) was still running after 65 minutes. Quote **about 1.5 to 2.5 hours**, with the executor watchdog in mind (it kills foreground silence at 600 s). The 2 `test_demo0_summary` provenance failures are expected (§ G) and must be listed as pre-existing in the 49-06 record.

### Wave 0 gaps

None for the framework. The "Wave 0" for this phase is the **pre-registration**, which must be committed before any `src/` edit: (a) the two fixture run ids (§ A); (b) the 0/0/0 location-gate counts (§ D); (c) the 24-of-24 fixture-source measurement (§ E); (d) the shard headroom of 105 (§ G); (e) the 12 GET provenance files (§ F). Plan 49-01 Task 1 should record them in a Phase 49 pre-registration file (planning only) before dispatching the src tasks.

## Security Domain

| ASVS | Applies | Control |
|---|---|---|
| V5 Input validation | yes | Target pattern (D49-01), provenance method and index version (D49-09, D49-11), fixture-source allowlist (D49-10) |
| V4 Access control | yes | Single-use authorization (case variants accept row), store write-once (D49-03) |
| V7 Errors and logging | yes | `RecursionError` converted to a coded refusal, no traceback (D49-11 I4) |
| V6 Cryptography | yes | `sha256` of the package via `chain.sha256_hex`; never hand-rolled |
| V2 / V3 | no | — |

### Proposed threat rows (STRIDE), each naming its enforcing check

The check named is created by the plan in the last column unless it says "exists".

| ID | Threat | STRIDE | Disposition | Enforcing check | Plan |
|---|---|---|---|---|---|
| T-49-01 | Equivalent target spelling (`.git`) mints a second run id for one repository | Spoofing | mitigate | `test_a_dot_git_target_is_refused_by_every_target_surface` (request, scope, three schemas) and `test_the_dot_git_rule_is_load_bearing`; `test_hand_checks_agree_with_the_request_schema` extended (exists) | 49-01 |
| T-49-02 | Case variant mints a distinct run id | Spoofing | **accept** (WR41-02 ruling): scope match is exact and the ledger is single-use | `test_a_case_variant_target_fails_the_authorization_scope_match` (49-01 creates); `test_a_consumed_authorization_cannot_start_a_run` (`test_run_service_single_use.py:161`, exists); `test_a_stale_consumed_set_journals_a_spent_authorization` (`:250`, exists) | 49-01 |
| T-49-03 | A package is published beside an existing terminal record (T-43-64) | Tampering | mitigate | `test_a_package_cannot_be_published_into_a_run_with_a_terminal_record` and `test_the_package_into_terminal_refusal_is_load_bearing` | 49-02 |
| T-49-04 | Race between the terminal check and the exclusive publish | Tampering | **accept**: one entry process writes a run; the exclusive link serialises writers; the race is stated in the `_publish_run_file` docstring; a package that wins it is detected by `test_seal_problems_binds_package_presence_to_terminal_state` (exists) and the D49-06 content test | 49-02 |
| T-49-05 | A directory at `manifest.json` is read as an absent run | Tampering | mitigate | `test_a_non_file_at_manifest_json_is_not_intact` (all four readers) | 49-02 |
| T-49-06 | `read_journal` has no service consumer | Repudiation | **accept**: documented read API; evidence `test_read_journal_round_trips_a_journaled_refusal` | 49-02 |
| T-49-07 | A SEALED run's package is swapped and the cross-check passes (T-43-63) | Tampering | mitigate | `test_a_swapped_sealed_package_is_a_content_mismatch`, `test_the_package_content_check_is_load_bearing` | 49-04 |
| T-49-08 | A row's unresolved condition names another control (CR43-10) | Tampering | mitigate | `test_the_builder_agrees_with_the_schema` with the new `HAND_STRICTER` label (edited), `test_the_row_condition_control_id_check_is_load_bearing` | 49-04 |
| T-49-09 | The location gate stays blind to aliased and dynamic spellings | Elevation / Tampering | mitigate | `test_the_location_gate_reports_aliased_and_dynamic_spellings` (planted `from os.path import ...` and folded `getattr`), `test_the_location_site_gate_is_load_bearing` (matrix, edited) | 49-03 |
| T-49-10 | A forged provenance `method` is accepted as a recorded GET | Spoofing | mitigate | `test_a_retained_response_with_a_forged_method_is_refused`, `test_provenance_method_check_is_load_bearing` | 49-05 |
| T-49-11 | A look-alike fixture source carries the retained outer record into a fixture-only run (CR45R3-W1) | Tampering | mitigate | `test_fixture_source_look_alikes_are_refused`, `test_source_names_retained_is_load_bearing` (exists, extended) | 49-05 |
| T-49-12 | A deeply nested retained file escapes as a traceback | Information disclosure / DoS | mitigate | `test_deeply_nested_retained_json_is_unreadable_not_a_traceback` | 49-05 |
| T-49-13 | A pinned or forbidden file is edited (`.gitignore`, `pyproject.toml`, the 45 certified files) | Tampering | mitigate | command `git diff --quiet -- .gitignore pyproject.toml` exits 0 (run by 49-06 Task N); `test_run_service_pins.py` (exists) | 49-06 |
| T-49-14 | New tests push shard-6 over its AST floor | DoS (suite) | mitigate | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (exists) run in every plan's last task | all |
| T-49-15 | A store edit moves the location-site line pins | Tampering | mitigate | `test_the_entry_closure_reads_no_environment_variable` (`test_run_service_entry_gates.py:447`, exists) | 49-02 |

## Recommended Plan Split

Six plans, three waves. Wave members edit disjoint files.

| Plan | Wave | Covers | Notes |
|---|---|---|---|
| **49-01 Contract** | 1 | D49-01, D49-02, D49-11 I5; HCON-01, HCON-02, part of HRET-03 | Task 1 records the pre-registration (§ Wave 0). Owns all three schemas, so the manifest `required` fix (I5) and the `.git` pattern are one edit of one file. |
| **49-02 Store** | 1 | D49-03, D49-04, D49-05; HSTO-01, HSTO-02 | Includes F1 (the `_unmatched` set-up) so the tree is never red between commits. |
| **49-03 Gates and test self-evidence** | 1 | D49-08 (all), C-02 record; HTRM-02 (test half) | Tests only. First task: add the B-01 scan and assert 0 new hits at HEAD before anything else. |
| **49-04 Terminal** | 2 | D49-06, D49-07 CR43-10, F2-F7; HTRM-01, HTRM-02 | After 49-02 and 49-03 because it edits `test_run_service_resume.py` (F3) and `test_run_service_replay.py` (F2), which they also edit. |
| **49-05 Retained** | 2 | D49-09, D49-10, D49-11 I1-I4 and R3-I2, GC43-IN-05/07 docstrings; HRET-01, HRET-02, HRET-03, HTRM-02 (docstring half) | Edits `run_service_entry.py` (docstrings, I3, replay docstring) and `run_service_retained.py`. After 49-03 only because 49-03 edits `test_run_service_entry.py` and the entry docstring must keep the D48-07 read-list phrases. Parallel with 49-04. |
| **49-06 Gate and records** | 3 | D49-12, T-49-13, the fixture-id before/after record, the accept-row record | `src/` committed first; one background run of the D49-12 command; no edits to src or tests. |

New test definitions: about 8 (49-01) + 6 (49-02) + 6 (49-03) + 8 (49-04) + 17 (49-05) = about 45, against 105 of headroom.

### Permitted paths (v6.1 dispatch rule): the lists the plans should carry

- **49-01**, `src/`: `src/hayes_verify/run_service_request.py`, `src/hayes_verify/run_service_lifecycle.py`. `schemas/`: `schemas/run_service_request.schema.json`, `schemas/run_service_authorization.schema.json`, `schemas/run_service_manifest.schema.json`. `tests/`: `tests/test_run_service_request.py`, `tests/test_run_service_authorization.py`, `tests/test_run_service_identity.py`, `tests/test_run_service_lifecycle.py`, `tests/test_run_service_retained_gates.py`.
- **49-02**, `src/`: `src/hayes_verify/run_service_store.py`. `schemas/`: none. `tests/`: `tests/test_run_service_store_sealed.py`, `tests/test_run_service_store_records.py`, `tests/test_run_service_store_journal.py`, `tests/test_run_service_resume.py`.
- **49-03**, `src/`: none. `schemas/`: none. `tests/`: `tests/test_run_service_entry_gates.py`, `tests/test_run_service_entry.py`, `tests/test_run_service_replay.py`.
- **49-04**, `src/`: `src/hayes_verify/run_service_terminal.py`. `schemas/`: none. `tests/`: `tests/test_run_service_terminal.py`, `tests/test_run_service_replay.py`, `tests/test_run_service_resume.py`.
- **49-05**, `src/`: `src/hayes_verify/run_service_retained.py`, `src/hayes_verify/run_service_entry.py`. `schemas/`: none. `tests/`: `tests/test_run_service_retained.py`, `tests/test_run_service_retained_gaps.py`, `tests/test_run_service_retained_gaps_two.py`, `tests/test_run_service_retained_refusals.py`.
- **49-06**, `src/`: none. `schemas/`: none. `tests/`: none.

`tests/v6_closing_packet.py`, `tests/test_v6_closing_packet.py`, the crash matrix and `tests/suite_shards.json` are **not** listed: the measurements show none needs an edit. If a later run proves otherwise, that is a stop reported to the orchestrator.

## Sources

### Primary (HIGH: read or measured in this session)

- `.planning/phases/49-.../49-CONTEXT.md`, `49-DISCUSSION-LOG.md`; `.planning/REQUIREMENTS.md:59-76`, `ROADMAP.md` § Phase 49; `.planning/v6.1-MILESTONE-START-RULINGS.md` Q7, Q8; `.planning/v6.1-DISPATCH-RULE.md`; `.planning/phases/48-entry-seal-path/48-RESEARCH.md`, `48-RULINGS-PLAN.md`; `CLAUDE.md`.
- Item sources: `41-REVIEW.md` (`:142`, `:202-275`), `43-REVIEW.md:339`, `43-REVIEW-GAPCLOSURE.md:229-270`, `-2.md:193-230`, `-3.md:169-225`, `-4.md:82-131`, `45-REVIEW.md:330-372`, `45-REVIEW-3.md:90-175`.
- Code read: `src/hayes_verify/run_service_request.py`, `run_service_lifecycle.py`, `run_service_store.py:60-100,440-470,590-700`, `run_service_terminal.py:20-50,195-300,360-607`, `run_service_retained.py:118-180,315-360,395-420,440-545,590-771`, `run_service_entry.py:310-400,465-560,1005-1062,1740-1800,1849-1935`, `run_service_chain.py:370-385`, `demo3_fixture_run.py:286-303`.
- Tests read: `test_run_service_request.py`, `_authorization.py`, `_identity.py`, `_lifecycle.py`, `_single_use.py`, `_store_sealed.py`, `_store_records.py`, `_store_journal.py`, `_terminal.py:225-470,640-760`, `_resume.py:100-175,376-406,555-578,1262-1500`, `_replay.py:100-135,196-262,600-790`, `_entry.py:1004-1175`, `_entry_gates.py:1-224,490-545`, `_retained_gaps.py:163-300`, `_retained_gaps_two.py:100-200`, `_retained_gates.py:362-450`, `_retained_refusals.py:360-392`, `test_v6_closing_packet.py:520-560,1585-1680`, `tests/v6_closing_packet.py:1640-1665`, `test_suite_shard_partition.py:150-200,392`.
- Measurements: `r49_runids.py`, `r49_sources.py`, `r49_locgate.py`, `r49_schema.py`, `r49_floor.py`, `r49_code.py`, `r49_estimates.py`, `r49_eol.py`, `r49_fpos.py`, and the mutant runs `mut_all.log` (1490 tests, 962.35 s), `mut_m6_resume.log` (51 tests, 29.26 s), `mut_demo0.log` (864 of 1119 reached, 2 known failures, stopped at about 65 minutes).

### Secondary / Tertiary

None. No web source was used.

## Metadata

**Confidence:**

- Sites and pins: HIGH (grep, AST and read).
- Forced assertion changes: HIGH for the seven found; MEDIUM for completeness, since the in-memory plugin models behaviour and not source text (docstring-pinning tests were checked by grep and none exists).
- Plan split: MEDIUM.
- Runtime: HIGH for run-service plus v6 (measured once, 16 min). LOW for demo0 (not run to the end; at least 65 minutes).

**Research date:** 2026-11-04. **Valid until:** any commit touching the six modules, the three schemas or the listed tests. Re-measure the pre-registration (§ Wave 0) before dispatch if HEAD moves.
