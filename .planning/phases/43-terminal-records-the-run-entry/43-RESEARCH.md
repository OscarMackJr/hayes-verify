# Phase 43: Terminal Records & the Run Entry - Research

**Researched:** 2026-10-20
**Domain:** Python library + one `-m` command over the Phase 41/42 run service; write-once terminal records; fixture-only replay
**Confidence:** HIGH for code facts (read or measured in this session); MEDIUM for recommended designs. Every unruled item is listed under "Open Questions for the Developer". None of them is decided here.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

On 2026-10-20 the developer selected D43-01..D43-17 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are
in `43-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

The rationale text below paraphrases each option as it was offered; none of it is the developer's
own words. "(Recommended)" marks the orchestrator's recommendation, and selecting it is the
developer's ruling. Every selection in this phase was the recommended option.

#### What a run executes
- **D43-01 The package comes from `build_document` and is published by the store.**
  - The completed path calls the certified `demo3_fixture_run.build_document`, which writes nothing.
  - It publishes the package bytes through `run_service_store`'s own exclusive publish (D42-06) into
    `runs/<run_id>/`.
  - That gives one write path, already swept by the Phase 42 no-delete and no-overwrite gates.
  - `run_fixture` and demo3's own writer are not used. demo3 is called and never edited (D41-15 pin
    set).
- **D43-02 The fixture corpus is bound in the manifest.**
  - Add `fixture_corpus_sha256` to the run manifest, computed by demo3's existing
    `fixture_corpus_sha256` (`demo3_fixture_run.py:155`) and written at acceptance.
  - This ruling authorizes the edits it needs, and only those edits:
    - `schemas/run_service_manifest.schema.json`;
    - the manifest builder and well-formedness check in `run_service_chain.py`;
    - `run_service_store.submit_request`, which must take the corpus digest or the fixture
      directory.
  - Replay re-reads the corpus, refuses on a digest mismatch, rebuilds and compares bytes.
  - Phase 45 adds retained-response digests to the manifest the same way, as its own field (D42-18).
  - Any Phase 42 test whose pinned assertion this field breaks is named in the plan. An edit beyond
    adding this field is a new developer stop.
- **D43-03 Consumption is a CONSUMED event only.**
  - The completed and failed paths write the CONSUMED event, which D41-09 requires before
    ACQUIRING.
  - The library takes `consumed_ids` as an argument, as `submit_request` already does.
  - The `-m` command passes an empty frozenset until Phase 44 replaces it with the ledger read.
  - An identical request is already refused, because the same `run_id` hits `STORE_RECORD_EXISTS`
    on the manifest.
  - The terminal record's `known_limitations` and the plan both state this limitation.
- **D43-04 Applicability is injected into the library, and the command reads pinned committed
  records.**
  - **First ruling, still standing.** The `run_service` library takes the stamped real-authority
    records as an argument. It checks that every record cites the request's EMS triple, meaning the
    pin and the authority blob.
  - **Superseding ruling: "Pinned committed records".** It replaced the first selection's "resolve in
    the `-m` module" half. The resolver reaches `subprocess`, and through `demo1a_git_reader.py:257`
    it reaches `os.environ`, so a resolving `-m` module could not meet SC5. What replaces it:
    - The 21 real-authority records are resolved once at the confirmed pin and committed as one
      file. The file's sha256 is a pinned constant.
    - The `-m` command reads only that file. It checks the digest and the EMS triple, then injects
      the records.
    - A test re-resolves the records through `fixture_package_launcher.resolve_real_applicability`
      and asserts byte equality, so drift fails.
  - The command's closure therefore reaches no `subprocess` and reads no environment variable. The
    `-m` module is a `run_service_*` module under the existing sweeps.
  - The command checks the pinned file before submission. A refused file writes nothing and exits
    34 (D43-17).
- **D43-05 Replay covers both the package and the terminal record.**
  - `replay(run)` re-reads the inputs the manifest binds: the request, the authorization, the corpus
    by digest and the EMS triple.
  - It rebuilds the package and the terminal record and compares both byte for byte with the sealed
    files.
  - Two goldens are committed for the clean corpus, at a fixed injected `now` and Hayes commit.
  - The terminal record is deterministic because every instant and commit in it is injected.

#### Terminal vocabulary
- **D43-06 `terminal_state` holds SEALED, BLOCKED or FAILED.**
  - These are the lifecycle's own final states (D41-09), the same tokens as the final event that
    cites the record.
  - No other run-outcome vocabulary is created.
- **D43-07 Every row is EVALUATED or NOT_EVALUATED.** Each `control_accounting` row carries a
  `control_id` and an `accounting_state`.
  - EVALUATED rows occur only under SEALED. They copy the evaluator's `outcome` and
    `unresolved_condition` untouched from the package, which the service never reads, compares or
    spells (`demo3_fixture_run.py:12-13`).
  - NOT_EVALUATED rows carry the SVC reason code instead.
  - NOT_EVALUATED is outside `CONTROL_OUTCOMES` (`demo1a_contracts.py:274`), and a test says so.
  - Rows follow profile order and are built from the manifest's `control_ids`, never from whatever
    results exist (TERM-02).
- **D43-08 The record carries no counts.**
  - The schema fixes exactly 21 rows (`minItems` = `maxItems` = 21).
  - A validator checks that the row ids equal the manifest's `control_ids`, in order.
  - There is no per-outcome tally and nothing aggregate.
  - Planted 20-row and 22-row records are rejected (SC2).
- **D43-09 Names: `RUN_SERVICE_TERMINAL_RECORD`.**
  - The file is `runs/<run_id>/terminal.json`.
  - The schema is `schemas/run_service_terminal_record.schema.json`, with `$id`
    `https://hayes-verify.local/schemas/run_service_terminal_record.schema.json`, closed under D41-14.
  - A cardinality-quarantine test shows that `schemas/aa4_sealed_run_record.schema.json` rejects
    this record kind.

#### Blocked and failed detail
- **D43-10 Inputs are checked, then the authorization is spent.**
  - Every check of the run's inputs runs before the CONSUMED event, and a refusal BLOCKS. The checks
    are:
    - the injected applicability does not cite the request's EMS triple;
    - the fixture corpus digest differs from the manifest's;
    - the fixture manifest is unreadable.
  - Everything from `build_document` onward FAILS once consumed: a demo3 assembly refusal, an
    evaluator problem, or a package-publish failure.
  - A refused input never spends the authorization.
- **D43-11 `stopped_at` is the last entered lifecycle state.**
  - It is one of RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING or EVALUATING, and null only
    for SEALED.
  - It is derived from the event log through `run_service_chain.current_state`, and a test checks
    that the two are equal.
  - The schema ties BLOCKED to the three pre-consumption states and FAILED to the three
    post-consumption states (D41-10).
- **D43-12 Each stop has an `SVC_` code plus a `cause_code`.**
  - Each stop maps to one `SVC_*` code through a closed, complete code-to-state table. For example,
    `SVC_FIXTURE_ASSEMBLY_REFUSED` maps to FAILED.
  - `cause_code` holds the underlying demo3 or store code, copied untouched, or null for the
    service's own checks.
  - A table-completeness test fails on an unmapped code.
  - The final event's `reason_code` (D42-15) equals the record's `reason_code`.
- **D43-13 A missing source is named per control.**
  - demo3 already names a missing source in each control's `unresolved_condition.condition_code`,
    such as EVIDENCE_MISSING or ACQUISITION_INCOMPLETE.
  - EVALUATED rows copy that condition untouched, or null when there is none.
  - A test plants each missing-source fixture and shows the condition present and the outcome never
    PASS or FAIL (TERM-03).
  - No second acquisition call is made, and there are no per-class source rows.
- **D43-14 The field list is adopted as offered.** Every key is required, with null where a field
  does not apply, and there is one closed `oneOf` branch per `terminal_state`:

  ```
  record_kind        "RUN_SERVICE_TERMINAL_RECORD"
  schema_version     "1"
  run_id             SVC-<64 hex>
  request_digest     64 hex
  manifest_sha256    64 hex (bytes of manifest.json)
  terminal_state     SEALED | BLOCKED | FAILED
  stopped_at         null | RECEIVED..EVALUATING   (null iff SEALED)
  reason_code        null | SVC_*                 (null iff SEALED)
  cause_code         null | underlying code, copied untouched
  package_sha256     64 hex iff SEALED, else null
  sealed_at_utc      injected Z instant
  control_accounting exactly 21 rows, profile order:
    control_id            EMS-CTRL-NNN
    accounting_state      EVALUATED | NOT_EVALUATED
    outcome               copied untouched | null
    unresolved_condition  copied untouched | null
    reason_code           null | SVC_*   (NOT_EVALUATED only)
  known_limitations  minItems 1: fixture statement;
                     Phase 43 consumption limitation
  ```
  There is no score, percentage or compliance field. A planted-field control rejects one (SC4).

#### The `-m` command
- **D43-15 Two new src modules.**
  - `src/hayes_verify/run_service_terminal.py` is **pure**. It holds:
    - the record builder;
    - the 21-row accounting;
    - the SVC code-to-state table;
    - the validator that agrees with the schema.

    Its exact import closure is the planner's to propose and pin, with a planted impure module as
    the negative control.
  - `src/hayes_verify/run_service_entry.py` is **impure**. It holds:
    - the library function `run(...)`, which drives the store and demo3 `build_document` and
      publishes the package, the terminal record and the final event;
    - `main()`, so `-m hayes_verify.run_service_entry` runs the same code (the D26-02 pattern);
    - `replay`.
  - Both modules fall under the `run_service_*` network sweep and the clock-read gate. A new
    env-read gate covers the entry's closure (SC5).
  - The tripwire goes 56 → 57 → 58, one step per module commit, following D42-09 and P41-01. Each
    commit adds its module name to `new_since_phase_23`, `outside - new_since_phase_23 == 35` is
    unchanged, and one docstring paragraph cites this ruling.
  - Any other pinned assertion a plan finds it must edit is a new developer stop.
- **D43-16 Every input is an explicit flag.** The required flags are:
  - `--request <file>`
  - `--authorization <file>`
  - `--fixture-dir <dir>`
  - `--store-root <dir>`
  - `--repository-root <dir>`
  - `--now <Z instant>`
  - `--hayes-commit <40 hex>`

  Nothing comes from `__file__`, the cwd, the clock or git HEAD (D41-07, D42-04, T-1-28).
- **D43-17 The exit-code table and envelope are adopted as offered.** One JSON object goes to stdout
  for every outcome. It carries codes only, never a path or a detail.

  ```
  exit  meaning
   0    run SEALED
  30    run BLOCKED (sealed terminal record)
  31    run FAILED  (sealed terminal record)
  32    request refused before a run; journal entry written
  33    store refused (root refusal, record exists, write failed), incl. a terminal write that failed
  34    pinned applicability file refused
  35    argument / usage error (argparse's exit 2 is overridden)

  envelope keys (all present, nulls where n/a):
    record_kind "RUN_SERVICE_RESULT_ENVELOPE"
    submission  RUN_OPENED | REQUEST_JOURNALED | null
    run_id, terminal_state, terminal_record_sha256,
    package_sha256, reason_code, journal_entry
  ```
  A test asserts that the table is disjoint from every other entry's `EXIT_*` values (2, 6-14,
  20-27; precedent `tests/test_demo1b_run.py:292`).

### Claude's Discretion
The developer was offered "I'm ready for context" with these items named as discretion, and selected
it. They remain bounded by the rulings above.
- **Exact `SVC_*` code names** for the stops. They are UPPER_SNAKE `Final[str]` constants equal to
  their names. None may spell a `CONTROL_OUTCOMES` token or a success-shaped word.
- **The location and name of the pinned applicability file.** It must not be under `evidence/` or
  `generated/`, and `.gitignore` is not edited.
- **The package file name** inside `runs/<run_id>/`.
- **The event write order around the package publish.** It must respect "intent before action" and
  D42-14's rule that the terminal record is written before the final event.
- **The plan split and wave order.** It is subject to these rules:
  - each module's gates go in the same plan as the module;
  - each tripwire step goes in its module's commit;
  - every new test file goes into shard-6 of `tests/suite_shards.json`, with an estimate in
    `tests/suite_estimates.json` (D40-12).

### Deferred Ideas (OUT OF SCOPE)
- **The consumed-authorization ledger** stays with Phase 44 (D43-03). Pulling it forward was offered
  and not selected.
- **Per-class source accounting rows** were offered and not selected (D43-13).
- **Resolving real authority inside the `-m` command** was selected first, then superseded by D43-04
  once the env-read conflict with SC5 was found.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SVC-02 | The service is a Python library with exactly one `-m` command and JSON output. It opens no network listener and adds no dependency (`pyproject.toml` byte-unchanged). | § Pattern 4 (`main()`), § SC5 gate design. The existing `run_service_*` glob sweeps cover new modules automatically. The **argparse env-read** finding is in Pitfall 1. `git diff --quiet -- pyproject.toml` exits 0 at HEAD (measured). |
| TERM-01 | Every accepted run ends in exactly one terminal record, sealed once. A second seal is refused. | § Pattern 2 (write order), § SC1 matrix + sealing checker, the store's `os.link` exclusivity (`run_service_store.py:379-405`), and `lifecycle.LEGAL_TRANSITIONS`, which has no transition out of a final state (`run_service_lifecycle.py:46-61`). |
| TERM-02 | Each record accounts for all 21 controls exactly once, built from the profile. A control not evaluated carries a state distinct from every outcome. | § Pattern 3 (`prefixItems` + validator). Manifest `control_ids` == `APPROVED_CONTROL_IDS` == `CONTROL_BINDINGS` order (measured equal). NOT_EVALUATED is not in `CONTROL_OUTCOMES` (`demo1a_contracts.py:274-281`). |
| TERM-03 | BLOCKED and FAILED differ by a field and carry a reason code and stopped-at stage. A missing source is a named condition, never absent, never PASS or FAIL. | § Pattern 2. **Under real authority every control stops at the applicability gate**, so a missing source is masked (measured, see Pitfall 2 / OQ-2). |
| TERM-04 | A completed run's package replays byte for byte from its manifest. No record carries a score or compliance claim. | § Pattern 5 (replay). **The service package for the clean corpus is byte-identical to the committed `docs/demo3/FIXTURE_RUN_PACKAGE.json`** (measured). `name_shape_problems` already exists for the planted-field control (`tests/demo3_schema_checks.py:49-52, 156-162`). |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

The plan must honour each of these. They carry the same authority as the locked decisions.

| # | Directive | What it means for Phase 43 plans |
|---|-----------|----------------------------------|
| C1 | Every `mitigate` row in a `<threat_model>` names its executable enforcing check: a test name, a schema constraint or a command with an assertion. Otherwise the row is `accept` with a rationale. A gate the plan needs is created by a task in **that same plan**. | Use § Threat Seeds below. Every row names an existing test or a test a task in the same plan creates. The plan-checker verifies that each named test exists. |
| C2 | Human checkpoints are never satisfied by agent text and are never auto-approvable. A partial ruling closes only what it named. | Every item under Open Questions goes to the developer. No plan may record an answer that was not given. |
| C3 | Invoke Python only as `./.venv/Scripts/python.exe`, never as bare `python` (T-1-28). | Every verify command. A sibling worktree shadows `hayes_verify` on the system interpreter. |
| C4 | Protected worktree. Never run `git clean`, `git reset`, `git stash` or `git checkout --`. Never run `ruff check --fix` or repo-wide ruff. Lint only the files the task edits (T-1-11). | Executors revert by hand-edit only. |
| C5 | § Scope. No live run, live evidence acquisition, push, merge, workflow dispatch or binding activation. Every success criterion is checkable by fixture test, inspection or written record. The v4.1 DEMO-1B amendment does not apply to v6.0. | All stores live under `tmp_path`. The pinned-records drift test does a **local, read-only** git object read of the sibling `../ems` checkout, as the demo3 tests already do. |
| C6 | Code-review fallback over-scopes. Pass `--files` explicitly. | Review prompts list the phase files explicitly. |
| C7 | Use absolute paths in verification commands, or re-pin cwd. | Every check command. |

## Summary

Phase 43 adds three things on top of the Phase 41/42 run service (request contract, lifecycle, chained store):
- a pure terminal-record module and its closed schema;
- an impure entry module, holding `run`, `main` and `replay`;
- one manifest field.

Almost every building block already exists and was measured in this session:
- `build_document` takes 0.04 s over the clean corpus;
- the canonical serializer of `run_service_chain.record_bytes` is the same form as demo3's
  `serialize_record`;
- `current_state` gives `stopped_at`;
- the store's `os.link` publish already refuses a second write.

The real work is wiring these together inside the ruled constraints, plus four new gates:
- an env-read closure gate;
- an entry no-write gate;
- the exit-table disjointness test;
- the SC1 sealing matrix.

Five findings change how the phase should be planned:

1. **argparse reads environment variables.** In Python 3.12.10, `ArgumentParser.add_argument` calls
   `_get_formatter()` (`argparse.py:1496`). That builds a `HelpFormatter` with `width=None`, which
   calls `shutil.get_terminal_size()` (`argparse.py:173`), which reads `os.environ['COLUMNS'/'LINES']`.
   A first-party AST gate cannot see this. Only a fixed-width `formatter_class` avoids it.
2. **TERM-03 is masked under real authority.** Every control under real EMS records stops at
   applicability gate 1 (`EVALUATOR_NOT_INVOKED`) before evidence gate 2. Three missing-source plants
   each gave `{(UNSUPPORTED, EVALUATOR_NOT_INVOKED): 21}` under real records, while
   `EVIDENCE_MISSING`/`EVIDENCE_INSUFFICIENT` appeared under stand-in records. Through the ruled run
   service, a missing source is never named as `EVIDENCE_MISSING`. This needs a developer
   disposition (OQ-2).
3. **The SC5 closure is clean except two `__file__` reads.** The entry's first-party closure (14
   modules through `demo3_fixture_run` + `run_service_store`) has zero `environ`, `getenv`, cwd,
   home or `expanduser` reads and zero clock reads. The only location reads are two module-location
   `__file__` reads in certified, pinned modules: `aa4_run_record_sink.py:43` and
   `demo1a_contracts.py:42`. The gate must therefore separate *environment-variable* reads, which must
   be zero, from *module-location* reads, which must equal the pinned set exactly.
4. **The service package is already a committed golden.** The service's package for the clean
   corpus under real records is byte-identical to the committed `docs/demo3/FIXTURE_RUN_PACKAGE.json`
   (sha256 `94826fc0…e2a3`). The 21 real records resolved by the launcher and by the test driver are
   byte-identical when canonicalised: sha256
   `149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d`, 13711 bytes. Each
   resolution takes about 62 s. **This is pre-registered ground truth** for the pinned-file constant.
5. **The store has no public publish or read for the new files.** It exposes only `submit_request`,
   `append_event`, `read_run`, `read_journal` and `store_root_refusal`, and `_publish_exclusive` is
   private. D43-01 says the package goes "through `run_service_store`'s own exclusive publish". Whether
   new public store functions are authorized, or the entry calls store privates, is unruled (OQ-1).

**Primary recommendation:** Plan five sequential plans:
1. 43-01: the manifest field (D43-02), with the named Phase 42 test edits.
2. 43-02: the pure `run_service_terminal` module, its schema and gates. Tripwire 56→57.
3. 43-03: the pinned applicability file and its drift test.
4. 43-04: the impure `run_service_entry` (`run` + `main`), the store publish surface if OQ-1 allows
   it, the SC1/SC3/SC5 tests and the entry gates. Tripwire 57→58.
5. 43-05: `replay` + goldens (SC4), and the phase gate, including every `tests/test_demo0_*.py` in
   the background.

Resolve OQ-1, OQ-2, OQ-4 and OQ-5 with the developer before planning 43-04.

## Architectural Responsibility Map

There is no browser, SSR or CDN tier. The tiers here are the repository's own layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Terminal record build, 21-row accounting, code→state table, validator | Pure core (`run_service_terminal`) | — | D43-15. No I/O, closure pinned like `run_service_chain`. |
| Terminal record schema | Schema (`schemas/run_service_terminal_record.schema.json`) | Pure core validator must agree | D43-09, D41-14 closedness. |
| Manifest `fixture_corpus_sha256` | Pure core (`run_service_chain.manifest_for`) + schema | Store (`submit_request` signature) | D43-02 authorizes exactly these three edits. |
| Corpus digest computation | Certified demo3 (`fixture_corpus_sha256`) called by the entry | — | The store may not import demo3 (D42-03, `STORE_FIRST_PARTY` pin). |
| Run orchestration (input checks, events, publish order) | Impure entry (`run_service_entry.run`) | Store (all writes) | D43-01 "one write path"; D43-10/11. |
| Exclusive file writes (package, terminal, events) | Store (`run_service_store`) | — | Swept by the SC3 AST gate rules (a)-(g). |
| Package assembly and evaluation | Certified demo3 (`build_document`) | — | Called, never edited (D41-15 pin). |
| Real-authority applicability | Committed pinned file (read by the `-m` command) | Launcher re-resolution in tests only | D43-04 superseding ruling. |
| CLI parsing, envelope, exit codes | Impure entry (`main`) | — | D43-16/17. |
| Replay (rebuild and compare) | Impure entry (`replay`) | Pure core (record rebuild) | D43-05/15. |

## Standard Stack

No new dependency is allowed (SVC-02). Everything comes from the venv already in place.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`json`, `hashlib`, `re`, `argparse`, `sys`, `pathlib`) | CPython 3.12.10 [VERIFIED: `./.venv/Scripts/python.exe --version`] | Entry, CLI and pure core | Already the closure of `run_service_chain`/`store` |
| `jsonschema` | 4.26.0 [VERIFIED: pip list in venv] | Tests only (`Draft202012Validator`), and transitively demo3's own `_document_valid` | Already used by every schema test. The pure terminal module must **not** import it (closure pin). |
| pytest | 8.4.2 [VERIFIED] | Tests | Project framework |
| ruff | 0.16.3 [VERIFIED] | Lint, file-scoped only (C4) | Project lint |

### Supporting (first-party, imported, never copied unless noted)
| Module | Use |
|--------|-----|
| `run_service_chain` | `manifest_for`, `manifest_document`, `event_for`, `record_bytes`, `sha256_hex`, `current_state`, `verify_chain`, `RUN_ID_PATTERN`, `REASON_CODE_PATTERN` |
| `run_service_lifecycle` | state constants, `FINAL_STATES`, `is_legal` |
| `run_service_request` | `is_utc_instant`, `COMMIT_SHA_PATTERN`, `DIGEST_PATTERN`, `CONFIRMED_EMS_COMMIT`, `AUTHORITY_PATH`, `CONFIRMED_AUTHORITY_BLOB` |
| `run_service_store` | `submit_request`, `append_event`, `read_run`, `StoreRefusedError`, codes. The new publish/read surface depends on OQ-1. |
| `demo3_fixture_run` (entry only) | `build_document`, `load_fixture`, `fixture_corpus_sha256`, `document_kind_of`, `PACKAGE_KIND`, `FIXTURE_STATEMENT`, `FixtureRunRefusedError`, `ASSEMBLY_REFUSAL_CODES` |
| Test helpers | `import_closure`, `_targets`, `_spec_path` (`tests/test_aa4_launcher_purity.py`); `network_reach_problems`, `FORBIDDEN_TOPS` (`tests/test_demo2_layer_confinement.py`); `clock_reads` (`tests/test_run_service_authorization.py`); `discovery_token_hits`, `outcome_token_hits` (`tests/test_run_service_gates.py`); `closure_problems`, `first_party_imports` (`tests/test_run_service_chain_gates.py`); `environment_reads`, `BANNED_CALLS`, `module_level_import_problems` (`tests/test_run_service_store_gates.py`); `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems` (`tests/demo3_schema_checks.py`) |

**Installation:** none. `git diff --quiet -- pyproject.toml` exits 0 at HEAD `6fba43236c` [VERIFIED: run this session].

## Package Legitimacy Audit

No external package is installed by this phase. `pyproject.toml` must stay byte-unchanged (SVC-02, SC5).

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | — | — | — | — | not run (nothing to check) | — |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
 argv ──► main() ──parse (fixed-width formatter, add_help off)──► usage error? ──yes──► envelope, exit 35
                         │
                         ▼
          read --request / --authorization JSON files ───unreadable?──► exit 35 (OQ-8)
                         │
                         ▼
          read <repository_root>/<pinned applicability file>
          sha256 == PINNED constant?  every record cites the confirmed triple + EMS_AUTHORITY?
                         │ no ─────────────────────────────────────────────► exit 34, nothing written
                         ▼ yes
 library run(request, authorization, applicability_records, fixture_directory,
             consumed_ids=frozenset(), now, hayes_code_commit, store_root, repository_root)
                         │
     load_fixture + fixture_corpus_sha256 (acceptance digest) ── unreadable? ──► pre-run refusal (OQ-4)
                         │
                         ▼
     store.submit_request(..., fixture_corpus_sha256=digest)
        ├─ refused (stage 1-3) ──► journal entry ──────────────────────────────► exit 32
        ├─ StoreRefusedError (root, STORE_RECORD_EXISTS, write) ───────────────► exit 33
        ▼ RUN_OPENED: manifest, RECEIVED, VALIDATED, AUTHORIZED
     input-check chain (first match, predicates via globals()):
        applicability bound → fixture re-read → corpus digest equal
        └─ refusal ─► terminal BLOCKED (21 × NOT_EVALUATED, stopped_at=AUTHORIZED)
                      ─► publish terminal.json ─► append BLOCKED(terminal sha, reason) ─► exit 30
                         ▼ all pass
     append CONSUMED ─► append ACQUIRING ─► append EVALUATING      (intent before action, Pattern 2)
                         │
     build_document(fixture_directory, applicability_records, repository_root)  [certified demo3]
        └─ FixtureRunRefusedError(code) ─► terminal FAILED(SVC_FIXTURE_ASSEMBLY_REFUSED, cause=code)
                         ▼
     record_bytes(document) ─► store publish package file
        └─ StoreRefusedError(code) ─► terminal FAILED(SVC_PACKAGE_PUBLISH_REFUSED, cause=code)
                         ▼
     terminal SEALED (21 × EVALUATED, outcome/unresolved_condition copied) ─► publish terminal.json
                         ─► append SEALED(terminal sha) ─► exit 0
     (FAILED seals:  publish terminal.json ─► append FAILED(terminal sha, reason) ─► exit 31)
     (terminal or final-event write refused by the store ─► exit 33, run left unsealed: Phase 44)

 replay(run_id, request, authorization, applicability_records, fixture_directory, roots)
     read manifest/events/package/terminal ─► check request/authorization/corpus/triple digests
     ─► rebuild package (build_document) and terminal (pure builder) ─► byte-compare both ─► findings
```

### Recommended Project Structure

The two `src` modules and the schema are ruled. The file names marked * are recommendations.

```
src/hayes_verify/
├── run_service_terminal.py      # pure: builders, accounting, STATE_OF_CODE, validator (D43-15)
└── run_service_entry.py         # impure: run(), main(), replay(); `if __name__ == "__main__"` guard
schemas/
├── run_service_manifest.schema.json        # + fixture_corpus_sha256 (D43-02)
└── run_service_terminal_record.schema.json # new, closed oneOf by terminal_state (D43-09/14)
docs/run_service/                            # * new directory, not evidence/ or generated/
├── PINNED_APPLICABILITY_RECORDS.json        # * the 21 records, canonical bytes (D43-04)
└── TERMINAL_RECORD_GOLDEN.json              # * the clean-corpus SEALED golden (D43-05, OQ-10)
tests/
├── test_run_service_terminal.py             # * builder, schema agreement, SC2, SC4 planted fields
├── test_run_service_terminal_gates.py       # * exact closure, purity plant, tokens, clock
├── test_run_service_applicability_pin.py    # * digest pin + ~62 s re-resolution drift test
├── test_run_service_entry.py                # * SC1 matrix, SC3, envelope/exit codes, second seal
├── test_run_service_entry_gates.py          # * env-read closure gate, write gate, exits, one -m
└── test_run_service_replay.py               # * SC4 replay + goldens
```

`docs/run_service/` does not collide with any path on `origin/main` [VERIFIED: `git ls-tree origin/main docs/`, which lists only two Wave2D files, the onboarding guide and `docs/aa4`].

### Pattern 1: Pure module with a pinned exact closure (copy the chain-gates shape)

**What:** `run_service_terminal` imports only `run_service_chain`, `run_service_lifecycle` and `run_service_request`, plus stdlib.

**When:** D43-15. Its closure then equals `CHAIN_TOPS` = `{__future__, typing, json, hashlib, re, datetime, hayes_verify}` exactly. That was measured on `run_service_chain` [VERIFIED: closure probe].

**Example:**
```python
# Source: tests/test_run_service_chain_gates.py:36-55 (pattern, applied by import)
TERMINAL_TOPS = frozenset({"__future__", "typing", "json", "hashlib", "re", "datetime", "hayes_verify"})
TERMINAL_FIRST_PARTY = frozenset({"hayes_verify.run_service_chain",
                                  "hayes_verify.run_service_lifecycle",
                                  "hayes_verify.run_service_request"})
assert closure_problems(TERMINAL_MODULE, "hayes_verify.run_service_terminal", TERMINAL_TOPS) == []
assert first_party_imports(TERMINAL_MODULE) == set(TERMINAL_FIRST_PARTY)
```
- The planted impure negative control is a copy of the module's import lines plus one `import os` line. `closure_problems` must report `extra imports`.
- The module must not import `demo3_fixture_run`. Its closure pulls in `jsonschema`, `os`, `tempfile` and a dynamic `open` site in `aa4_run_record_sink` [VERIFIED: probe].
- The module must therefore not import `FIXTURE_STATEMENT` either. If the limitation text reuses that string, copy it, and have a test assert it equals `demo3_fixture_run.FIXTURE_STATEMENT` (OQ-13).

### Pattern 2: Write order, "intent before action" (discretion item; recommendation)

`build_document` performs both acquisition and evaluation in one call (`demo3_fixture_run.py:509-559`). The service cannot interpose between them without editing demo3, which is forbidden.

"Intent before action" means each transition is written before its side effect (`.planning/research/v6.0/FEATURES.md:89-91`). Two orders are therefore possible:

| Order | stopped_at for a build/publish failure | Intent before action |
|-------|----------------------------------------|----------------------|
| **B (recommended):** CONSUMED → ACQUIRING → EVALUATING → `build_document` → publish package → publish terminal → SEALED | always EVALUATING | Holds for both states |
| A: CONSUMED → ACQUIRING → `build_document` → EVALUATING → publish → terminal → SEALED | ACQUIRING (build) or EVALUATING (publish) | Broken for EVALUATING: evaluation already ran |

Under B, CONSUMED and ACQUIRING are reachable as `stopped_at` only through a store failure between appends, which is Phase 44's crash matrix. BLOCKED is always `stopped_at = AUTHORIZED` in Phase 43. `submit_request` writes RECEIVED, VALIDATED and AUTHORIZED together (`run_service_store.py:665-672`), so RECEIVED and VALIDATED are schema-legal but unreachable. Their negative cases are schema-only tests.

The terminal record is always published before its final event (D42-14). The final event cites `chain.sha256_hex(terminal bytes)` and carries the same `reason_code` (D43-12).

### Pattern 3: 21 rows by schema position (`prefixItems`) plus validator

The manifest's `control_ids` equals `sorted(APPROVED_CONTROL_IDS)`, which equals the `CONTROL_BINDINGS` order. This was measured as `True True True` [VERIFIED]. The manifest schema already pins it as `const` (`schemas/run_service_manifest.schema.json:22-45`).

- The terminal schema can therefore use Draft 2020-12 `prefixItems` with a per-position `control_id` `const`, `items: false`, and `minItems` = `maxItems` = 21.
- A 20-row record fails `minItems`. A 22-row record fails `items: false` and `maxItems`. A reordered record fails the consts.
- The pure validator checks `[row["control_id"] for row in rows] == manifest["control_ids"]`, as D43-08 requires.
- **Do not enumerate outcome tokens in the schema.** Constrain `outcome` as `{"type": ["string","null"], "pattern": "^[A-Z][A-Z0-9_]{0,63}$"}`. The service never spells the outcome vocabulary (D43-07). The test file, not the schema, asserts that every copied outcome is in `CONTROL_OUTCOMES` and that `NOT_EVALUATED`/`EVALUATED` are not.
- Copy `unresolved_condition`'s closed object shape from `docs/demo3/EVALUATOR_OUTPUT.schema.json` (`$defs/unresolved_condition`: `condition_code`, `control_id`, `detail`) [VERIFIED: read]. Give every string a `pattern`, so `unconstrained_string_pointers` stays `[]`.
- Each `oneOf` branch is a fully closed object, following the event-schema precedent (`schemas/run_service_event.schema.json`). `open_object_problems` requires `additionalProperties: false` and `required == properties` on every object node (`tests/demo3_schema_checks.py:107-119`).

### Pattern 4: The `-m` command (D26-02 shape) without environment reads

```python
# Recommended shape; names marked * are recommendations, not rulings
class _FixedWidthFormatter(argparse.HelpFormatter):          # * avoids shutil.get_terminal_size
    def __init__(self, prog: str) -> None:
        super().__init__(prog, width=100)

class _Parser(argparse.ArgumentParser):
    def error(self, message: str):                            # argparse's exit 2 is overridden (D43-17)
        raise _UsageError()

def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="run_service_entry", add_help=False, allow_abbrev=False,
                     formatter_class=_FixedWidthFormatter)
    for flag in ("--request", "--authorization", "--fixture-dir", "--store-root",
                 "--repository-root", "--now", "--hayes-commit"):
        parser.add_argument(flag, required=True)
    return parser

def main(argv: list[str] | None = None) -> int:
    ...                                   # one json.dumps(envelope, sort_keys=True) line to sys.stdout
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
```
- `add_help=False` makes `-h` a usage error. That keeps "one JSON object for every outcome" (OQ-7).
- `allow_abbrev=False` stops prefix matching of the seven flags.
- Test `main(argv)` in-process with `capsys`. Assert the `__main__` guard by AST.
- Do not start a subprocess from tests. No Phase 42 test does, and `runpy`/`subprocess` trip the demo1b consumption sweep's dynamic rules near run-module names (`tests/test_demo1b_consumption_record.py:656-719`).

### Pattern 5: Replay

- **Signature:** `replay(run_id, *, request, authorization, applicability_records, fixture_directory, store_root, repository_root)`.
- **Inputs:** the store never holds the request body or the authorization (`run_service_store.py:643-646`). Replay must therefore be handed them and must check them against `request_record_sha256` and `authorization_record_sha256`. It re-reads the corpus and checks it against `fixture_corpus_sha256`, and checks the records' citations against the manifest's EMS pin.
- **Rebuild:** it rebuilds the package (`build_document` → `record_bytes`) and the terminal record (pure builder, taking `sealed_at_utc` = the final event's `entered_at_utc` and `hayes_code_commit` from the manifest). It compares both byte for byte.
- **Result:** it returns a tuple of findings, `()` when both match. It writes nothing; a test snapshots the store before and after.
- **Golden equality:**
  - The package golden equals `docs/demo3/FIXTURE_RUN_PACKAGE.json` byte for byte [VERIFIED: probe `package == golden True`].
  - The demo3 package carries `bindings.fixture_corpus_sha256`, computed by the same `fixture_corpus_sha256` (`demo3_fixture_run.py:451-473`). Replay can check that the package's own binding equals the manifest's at no extra cost.

### Pattern 6: SC5 env-read closure gate (new, in the 43-04 plan)

```python
# Sketch; helpers imported from tests/test_aa4_launcher_purity.py, never copied
ENVIRONMENT_VARIABLE_NAMES = frozenset({"envi"+"ron", "envi"+"ronb", "get"+"env", "get"+"envb",
                                        "put"+"env", "unset"+"env"})
MEASURED_LOCATION_READS = frozenset({("hayes_verify.aa4_run_record_sink", "__fi"+"le__"),
                                     ("hayes_verify.demo1a_contracts", "__fi"+"le__")})

def first_party_closure_paths(source, module_name) -> dict[str, Path]: ...   # walks _targets/_spec_path
def environment_variable_reads(paths) -> list[str]: ...                      # AST Name/Attribute hits
```
| Test (recommended name) | What it asserts |
|-------------------------|-----------------|
| `test_the_entry_closure_reads_no_environment_variable` | Over every module in the closure of `run_service_entry`: zero environment-variable reads; location reads equal `MEASURED_LOCATION_READS` exactly; `subprocess` is not in the closure tops. |
| `test_the_env_read_gate_fires_on_planted_modules` | Fires on a direct `os.environ` plant, on a transitive first-party plant (a planted module that imports a planted reader), on a `getenv` plant and on a new `__file__` read. |
| `test_the_new_modules_discover_nothing_from_file_cwd_or_environment` | `environment_reads` (`tests/test_run_service_store_gates.py:981`) is `[]` on both new modules. |
| `test_the_command_reads_no_environment_variable_at_run_time` (recommended complement) | Run `main(argv)` over a fixture with `os.environ` replaced, through the `monkeypatch` **fixture**, by a recording mapping. The recorder stays empty. This is the only check that sees stdlib reads (Pitfall 1). |

### Anti-Patterns to Avoid
- **Building rows from the package's controls.** Build from `manifest["control_ids"]` (D43-07, TERM-02). The builder raises if a SEALED package's control ids differ.
- **Importing the launcher or the resolver from `run_service_entry`.** Its closure reaches `subprocess` (measured: launcher tops include `subprocess`). `test_every_run_service_module_closure_is_network_free` (`tests/test_run_service_gates.py:107-114`) would go red, because it auto-sweeps every `run_service_*.py`.
- **Naming `CONTROL_OUTCOMES` or spelling an outcome literal in a new module.** Three sweeps would fire:
  - `outcome_token_hits` through the glob sweep;
  - `test_the_outside_glob_routing_exemptions_are_the_measured_set` (`tests/test_demo1a_profile_boundaries.py:1047-1053`), which pins the exemption set at 10, so an 11th outcome-assigning module is red;
  - `_assigns_an_outcome` (`:563-584`), which flags a name, attribute or import alias of the outcome collections.
- **Using a code that is success-shaped by substring.** `is_success_shaped` matches substrings (`demo1a_contracts.py:321-325`). `INVALID` contains VALID, `ALREADY` contains READY, `INVOKED`/`BROKEN`/`TOKEN` contain OK, `ABANDONED` contains DONE, `INCOMPLETE` contains COMPLETE. Eleven *existing* `SVC_*` codes are success-shaped by this test [VERIFIED], so apply the new test to the **new** codes only. `SVC_USAGE_INVALID` is flagged; `SVC_ARGUMENTS_REFUSED` is clean [VERIFIED].
- **An `os`, `tempfile`, `shutil` or `io` import in `run_service_entry`.** All writes must go through the store (D43-01). The entry write gate should ban these imports outright. Do not apply `record_mutation_problems` to the entry: it requires exactly one `os.unlink` site and one `_remove_temporary` site (`tests/test_run_service_store_gates.py:900-978`), so it fails by construction on a module with none.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Canonical bytes / digests | New serializer | `run_service_chain.record_bytes`, `sha256_hex` | One serializer (D42-07). It is byte-equal to demo3's form, so the package golden matches. |
| Exclusive write-once publish | `open(..., "x")` or a new mkstemp loop | the store's `_publish_exclusive` (via the OQ-1 surface) | Already swept by rules (a)-(g); `os.link` is the enforcement. |
| Current state / stopped_at | Scan of event names | `chain.current_state(events)` | D43-11 requires equality with it. |
| Corpus digest | Re-hash the manifest file bytes | `demo3_fixture_run.fixture_corpus_sha256(load_fixture(dir))` | D43-02. It hashes the *parsed, re-serialised* manifest, not the raw bytes. |
| Package kind decision | Check stamps by hand | `demo3_fixture_run.document_kind_of(records) == PACKAGE_KIND` | It is public and it is the rule `build_document` itself applies. |
| Citation check | New logic | Copy `fixture_package_launcher._citations_bound` (`:68-85`) into the entry (it cannot import it). Add a test that both agree on planted cases. | The launcher is off-limits to the entry's closure. |
| Import closure, network, clock, tokens, schema closedness | New AST walkers | the imported helpers listed in Standard Stack | "Imported, not copied" tests exist in every gate file. |
| Planted-field control | Ad hoc key list | `name_shape_problems` (`score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally`) + `additionalProperties: false` | Already the project's reserved-shape check. No D43-14 field name matches it [VERIFIED by inspection]. |

**Key insight:** in this repository, almost every new invariant has an existing gate that just needs applying to the new files, by import. The new gates are narrow: the env-variable closure walk, the entry write ban, exit disjointness, the sealing checker, and the `-m` uniqueness check.

## Runtime State Inventory

This phase is not a rename. It is included because D43-02 changes a persisted record's shape.

| Category | Items Found | Action Required |
|----------|-------------|------------------|
| Stored data | None. No durable run store exists anywhere: every Phase 42 store is under `tmp_path` (CLAUDE.md § Scope, D42). Old-shape manifests exist only inside test temp dirs. | Code edit only. Phase 42 tests that build manifests change with the field. |
| Live service config | None. There is no service, daemon or listener. | — |
| OS-registered state | None. | — |
| Secrets/env vars | None. The command reads no environment variable (SC5). | — |
| Build artifacts | `src/hayes_verify/__pycache__/*.pyc` are regenerated automatically. Nothing is installed by name. | none |

## Common Pitfalls

### Pitfall 1: argparse reads `COLUMNS`/`LINES` from the environment
**What goes wrong:** the `-m` command reads environment variables, against SC5, although every first-party AST gate is green.
**Why:** `add_argument` → `_get_formatter()` → `HelpFormatter(width=None)` → `shutil.get_terminal_size()` → `os.environ['COLUMNS']` (`C:\...\Python312\Lib\argparse.py:170-174, 1494-1498, 2607-2608`) [VERIFIED: source read, Python 3.12.10].
**How to avoid:** use a `formatter_class` with a fixed `width`. Add the runtime recording-environ test (Pattern 6).
**Warning signs:** a gate that walks only first-party source claims "no env read" for a module that uses argparse.

### Pitfall 2: The missing-source condition is masked under real authority
**What goes wrong:** a TERM-03 test that expects `EVIDENCE_MISSING` through `run()` can never pass. A test that only asserts "outcome is not PASS/FAIL" passes vacuously, because all 21 rows are UNSUPPORTED regardless of evidence.
**Measured** [VERIFIED: probe over planted corpora, real records vs stand-in records]:

| Plant | Real records | Stand-in records |
|-------|--------------|------------------|
| drop all `EMS_REPOSITORY_EVIDENCE` records | 21 × (UNSUPPORTED, EVALUATOR_NOT_INVOKED) | 15 × (UNSUPPORTED, EVIDENCE_MISSING), … |
| drop all `EMS_PLATFORM_EVIDENCE` records | 21 × (UNSUPPORTED, EVALUATOR_NOT_INVOKED) | 2 × EVIDENCE_MISSING, … |
| drop the first record | 21 × (UNSUPPORTED, EVALUATOR_NOT_INVOKED) | 1 × EVIDENCE_MISSING, … |
| `minimum_counts` all 99 | 21 × (UNSUPPORTED, EVALUATOR_NOT_INVOKED) | 21 × (UNSUPPORTED, EVIDENCE_INSUFFICIENT) |
| drop one supplied entry | REFUSED `FIXTURE_MANIFEST_UNUSABLE` | REFUSED `FIXTURE_MANIFEST_UNUSABLE` |

**Why:** evaluator gate 1 (applicability) runs before gate 2 (evidence quality). "Under real authority every control stops at `EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT`" (`demo3_control_evaluators.py:9-14`).

Stand-in records cannot go through `run()`, for two reasons. They carry empty citations (`tests/demo3_applicability_seam.py:21-31`), so D43-04's triple check BLOCKS them. And they yield the TEST_ONLY kind, not a package.

`ACQUISITION_INCOMPLETE` was not produced by any plant tried.

**How to avoid:** take it to the developer (OQ-2). Recommended test set:
- through `run()`, each plant ends SEALED with every row EVALUATED and a **non-null** `unresolved_condition`;
- a pure-builder test over a stand-in artifact document shows `EVIDENCE_MISSING`/`EVIDENCE_INSUFFICIENT` copied untouched;
- a dropped supplied class ends FAILED with `cause_code = FIXTURE_MANIFEST_UNUSABLE`.

### Pitfall 3: Phase 42 call sites break on the new required manifest argument
**What goes wrong:** a required `fixture_corpus_sha256` keyword makes every existing `manifest_for`/`submit_request` call raise `TypeError`, and the pinned key set goes red.

**Named breakages (enumerate them in plan 43-01, per D43-02):**

| File | Breaking site | Edit needed |
|------|---------------|-------------|
| `tests/test_run_service_chain.py` | `MANIFEST_KEYS` (`:80-93`); `test_the_manifest_binds_every_ruled_input` (`:184`, `set(manifest) == MANIFEST_KEYS` at `:188`); `MANIFEST_DIGEST_KEYS` (`:95-100`); `test_the_manifest_builder_agrees_with_its_schema` (`:253`, iterates keys); `_manifest()` (`:113-114`); module constant `MANIFEST_BYTES` (`:117`) | — |
| `tests/test_run_service_chain.py` | ten `manifest_for` calls (`:114, :187, :209, :216, :229, :244, :247, :250, :323, :359`) | add the keyword |
| `tests/test_run_service_store.py` | `_manifest()` (`:322`); `submit_request` calls (`:817, :956, :970, :1066-1067, :1122, :1131`) | add the keyword |
| `tests/test_run_service_store_records.py` | `_manifest` (`:107`); the shared `_submit` helper (`:110-118`) | add the keyword. `test_run_service_store_journal.py` imports `_submit` from here (`:47`), so it needs no edit of its own. |

**How to avoid:**
- Make the new keyword required, with no default: a default would let an unbound manifest be written.
- Use a digest **argument**, not a fixture directory. A directory would force the store to import demo3, which changes `STORE_TOPS`/`STORE_FIRST_PARTY` (`tests/test_run_service_store_gates.py:69-89`) and is a developer stop.
- Validate the digest as a caller error (R42-02 class, never journaled).

### Pitfall 4: A path that never seals
**What goes wrong:** an exception between AUTHORIZED and the final event leaves a run with no terminal record. This breaks TERM-01 silently.
**How to avoid:**
- Use one `_seal(...)` function, looked up through `globals()`, called on every stop.
- Add a `sealing_problems(store_root, run_id)` checker, used by the SC1 matrix, which asserts:
  - exactly one `terminal.json`;
  - exactly one final event, which is the last event;
  - the final event cites `sha256(terminal bytes)`;
  - the reason codes are equal, and `sealed_at_utc == entered_at_utc`;
  - `stopped_at == current_state(events[:-1])`;
  - the record validates under the schema and the validator.
- Prove the checker load-bearing in memory: rebind `_seal` to a no-op through the `monkeypatch` fixture and the checker reports. Never disarm on disk; never write `with … as monkeypatch:`.
- Uncaught non-coded exceptions are OQ-5.

### Pitfall 5: DEMO-0 discovery reclassification
**What goes wrong:** a new src spelling or schema `$id` silently moves a DEMO-0 component.
**Checked:**
- module names `run_service_terminal`/`run_service_entry`, functions `run`/`main`/`replay`, and kinds `RUN_SERVICE_TERMINAL_RECORD`/`RUN_SERVICE_RESULT_ENVELOPE` hit none of the 17 signatures (`demo0_component_discovery.py:195-440`) [VERIFIED by reading];
- item 3 is the source token `applicability_state`, so never name a variable that;
- item 11: a schema `$id` containing `result`/`evidence` would hit, so the envelope gets no schema with such an `$id`;
- item 1 is the `pyproject` script entry, which is untouched.

**How to avoid:** run every `tests/test_demo0_*.py` in the background after each module commit (about 77 min; known fails only in `EXPECTED_FAILED_IDS`).

### Pitfall 6: Long string literals vs the E501 carve-out pin
**What goes wrong:** a ruff-clean long literal goes red only in the full suite, through `tests/test_lint_line_length_regression.py`.
**How to avoid:**
- Split the pinned 64-hex constant, the limitation texts and the copied `FIXTURE_STATEMENT` with implicit concatenation, each line under 100.
- Run `tests/test_lint_line_length_regression.py` after lint.

### Pitfall 7: Shard-6 budget and slow tests
**What goes wrong:** shard-6 rises above its 3600 s ceiling.
**Facts:**
- Shard-6 is recorded at 2923.06 s (`tests/suite_shards.json`) and ran in 1098 s in Phase 42 (`42-FULL-SUITE.md:46`).
- The re-resolution drift test costs about 62 s per resolution [VERIFIED].
- `build_document` costs about 0.04 s [VERIFIED].

**How to avoid:**
- Resolve once per module (a module-scoped fixture). Compare launcher output and the pinned file only; the driver path is byte-identical (measured).
- Add an estimate entry for each new file. Estimates are "seconds of the file's own single-file run, with its summary line", and `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` enforces that format.

### Pitfall 8: Store-level failure mid-run
**What goes wrong:** if `append_event` for CONSUMED, ACQUIRING or EVALUATING, or the terminal or final-event write, is refused (`STORE_WRITE_FAILED`, a link), no seal is possible. D43-17 maps this to exit 33.
**How to avoid:**
- State it in the plan as an `accept` threat row (Phase 44 crash matrix) with its rationale.
- Return `run_id` in the envelope when known.

### Pitfall 9: The request target is not checked against the fixture target
**What goes wrong:** `VALID_REQUEST` names `https://github.com/oscarmackjr-twg/RiskMVP@42aa362…`, while the clean corpus names `owner/repo@aaaa…` [VERIFIED]. A SEALED terminal record therefore pairs a real target with a synthetic corpus. No ruled input check compares them, and the D43-10 list is closed.
**How to avoid:** take it to the developer (OQ-11). Do not add a check without a ruling.

## Code Examples

### A BLOCKED terminal record (shape per D43-14; values illustrative)
```json
{
  "record_kind": "RUN_SERVICE_TERMINAL_RECORD",
  "schema_version": "1",
  "run_id": "SVC-<64 hex>",
  "request_digest": "<64 hex>",
  "manifest_sha256": "<sha256 of manifest.json bytes>",
  "terminal_state": "BLOCKED",
  "stopped_at": "AUTHORIZED",
  "reason_code": "SVC_FIXTURE_CORPUS_MISMATCH",
  "cause_code": null,
  "package_sha256": null,
  "sealed_at_utc": "2026-10-17T12:00:00Z",
  "control_accounting": [
    {"control_id": "EMS-CTRL-009", "accounting_state": "NOT_EVALUATED",
     "outcome": null, "unresolved_condition": null, "reason_code": "SVC_FIXTURE_CORPUS_MISMATCH"}
  ],
  "known_limitations": ["<fixture statement>", "<Phase 43 consumption limitation>"]
}
```
The record has exactly 21 rows; one is shown here. `SVC_FIXTURE_CORPUS_MISMATCH` is a recommended name only (discretion).

### Code→state table (discretion names; recommended)
```python
# run_service_terminal.py — UPPER_SNAKE Final[str] equal to their names; none success-shaped [VERIFIED]
SVC_APPLICABILITY_NOT_BOUND = "SVC_APPLICABILITY_NOT_BOUND"           # BLOCKED, cause None
SVC_FIXTURE_MANIFEST_UNREADABLE = "SVC_FIXTURE_MANIFEST_UNREADABLE"   # BLOCKED, cause None
SVC_FIXTURE_CORPUS_MISMATCH = "SVC_FIXTURE_CORPUS_MISMATCH"           # BLOCKED, cause None
SVC_FIXTURE_ASSEMBLY_REFUSED = "SVC_FIXTURE_ASSEMBLY_REFUSED"         # FAILED, cause = demo3 code (ruled example)
SVC_PACKAGE_PUBLISH_REFUSED = "SVC_PACKAGE_PUBLISH_REFUSED"           # FAILED, cause = STORE_* code
STATE_OF_CODE: Final[dict[str, str]] = {...}   # closed, complete; written out by hand (no comprehension)
```
- Table-completeness test: `set(STATE_OF_CODE)` equals the set of codes the entry can raise. Collect those codes by AST over `run_service_entry.py` (`SVC_*` constants passed to `_seal`), so an unmapped code fails.
- Cause-code test: every `cause_code` the entry passes is in `demo3_fixture_run.ASSEMBLY_REFUSAL_CODES` or `run_service_store.WRITE_REFUSAL_CODES + (STORE_ROOT_IS_A_LINK,)`.
- Collision test: none of the new codes collides with `run_service_request.REFUSAL_CODES`.

### Exit-table disjointness (measured)
Every `EXIT_*` integer constant in `src/hayes_verify/*.py` is in {0, 2-14, 20-27} [VERIFIED: AST sweep], so 30-35 are disjoint from all of them. Recommended test: an AST sweep of `src/hayes_verify/*.py` excluding `run_service_entry.py`, asserting `{30..35}` is disjoint from every other `EXIT_*` value. That is stronger than the three-module precedent at `tests/test_demo1b_run.py:292-310`.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| demo1a/1b refusals seal `control_results: []` (`FEATURES.md:134-138`) | 21 rows always, NOT_EVALUATED outside the outcome vocabulary | D43-07/08 | No "no controls in scope" ambiguity |
| FEATURES' COMPLETED, `per_state_counts`, gate trail, `source_accounting` | SEALED, no counts, `stopped_at`, per-control conditions | D43-06/08/11/13 | Smaller, no aggregate |
| Launcher resolves EMS through git at run time | Pinned committed records, re-resolved only in a drift test | D43-04 | `-m` closure free of `subprocess`/env |

**Deprecated/outdated:** FEATURES.md items 4 (`authorization_disposition`), 5, 6, 8 and 12 are not in the D43-14 field list. Do not add them.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The stdlib modules reached at run time (`tempfile.mkstemp(dir=…)`, `pathlib`, `json`, `os.path.realpath`) read no environment variable when the store is given an explicit dir. Only argparse's formatter was source-verified. | Pattern 6, Pitfall 1 | The runtime recording-environ test would fail. That test is the recommended way to settle it. |
| A2 | `rpds` (a binary `.pyd` whose bytes match "environ") does not read the environment during `jsonschema` validation. `jsonschema`, `referencing` and `attrs` have no `environ`/`getenv` in their Python source [VERIFIED by grep]; only the binary is unverified. | Pattern 6 | As A1; covered by the runtime test. |
| A3 | `build_document` raises only `FixtureRunRefusedError` on coded paths. Other exception types (KeyError, TypeError) are bugs. | Pitfall 4, OQ-5 | Unsealed runs if they occur. |
| A4 | The ~62 s resolution time holds on the executor's machine (measured once here). | Pitfall 7 | Shard estimate off. Re-measure. |

## Open Questions for the Developer (RESOLVED: R43-01..R43-13 in 43-RULINGS-RESEARCH.md)

Each item below is unruled by 43-CONTEXT.md. Agents may recommend; only the developer rules. Where a "recommended" option is listed, it is the researcher's recommendation and nothing more.

1. **OQ-1. Store surface for the package and terminal record (blocks 43-04).**
   - What we know: D43-01 says the package goes "through `run_service_store`'s own exclusive publish". `_publish_exclusive` is private, and `read_run` returns only the manifest and events. D43-02 authorizes `submit_request` edits "and only those edits" for the corpus field. The public-function pin is a superset check (`tests/test_run_service_store.py:369-379`), so new public names do not break it, provided none reaches `_write_manifest`.
   - Options:
     - **Recommended:** add three narrow public store functions with fixed file names: publish the package, publish the terminal record, and read both back. All of them keep `store_root`/`repository_root` keyword-only and required, apply `_require_root`/`_require_link_free`, and add no unlink. The existing store gates (a)-(g) then cover them unchanged.
     - The entry calls `store._publish_exclusive` and `_require_link_free` directly, which leaves the store untouched. This follows the precedent of demo3 importing `writer._atomic_write_bytes`, but the root and link checks then sit in the caller.
     - A single generic `publish_record(run_id, name, bytes)`. Not recommended: any name could be written.

2. **OQ-2. TERM-03 under real authority (measured masking, Pitfall 2).**
   - What we know: through `run()`, a missing source always appears as `EVALUATOR_NOT_INVOKED` on all 21 rows, never as `EVIDENCE_MISSING`.
   - Options:
     - **Recommended:** accept the masking as measured, with three tests: (i) each missing-source plant through `run()` is SEALED with 21 EVALUATED rows, each with a non-null `unresolved_condition` and an outcome outside {PASS, FAIL}; (ii) a pure-builder test over a stand-in artifact document shows `EVIDENCE_MISSING` and `EVIDENCE_INSUFFICIENT` copied untouched; (iii) a dropped supplied class is FAILED with `cause_code = FIXTURE_MANIFEST_UNUSABLE`. The masking is recorded in the plan and in a threat row.
     - Treat SC3's missing-source clause as unmet until a later EMS re-pin.
     - Another design. Per-class rows were deferred, so this would be a new ruling.

3. **OQ-3. R42-04's head anchor.**
   - What we know: R42-04 ("Accept now, anchor in 43") left a head anchor to the Phase 43 terminal record. D43-14 has no field that cites the log head.
   - Options:
     - **Recommended:** no new field. A named cross-check, used by `replay` and the SC1 checker, enforces: terminal present ⇔ the last event is the single final event citing its sha; `reason_code` equal; `sealed_at_utc == entered_at_utc`. Removing the final event leaves an orphan `terminal.json`, which is reported, and altering it breaks the citation. The keyless-forger limit (T-42-05) stays `accept`.
     - Amend D43-14 with a `previous_event_sha256` field.

4. **OQ-4. Fixture unreadable before a run exists.**
   - What we know: the acceptance digest needs the manifest parsed. If it is unreadable, no manifest can be written. The journal accepts only stage 1-3 codes (`run_service_chain.py:91-100`, which raises otherwise).
   - Options:
     - **Recommended:** a pre-run refusal that writes nothing. Exit 35 with `reason_code SVC_FIXTURE_MANIFEST_UNREADABLE` in the envelope. The BLOCKED `SVC_FIXTURE_MANIFEST_UNREADABLE`/`SVC_FIXTURE_CORPUS_MISMATCH` paths are then reachable only when the corpus changes between acceptance and the input check. Tests drive that by in-memory rebinding of the entry's read predicate.
     - `run()` takes the digest from its caller, so the BLOCKED paths are naturally reachable. But then the library trusts a caller-supplied digest at acceptance.

5. **OQ-5. Non-coded exceptions after CONSUMED.**
   - What we know: TERM-01 requires a seal. D43-12's `cause_code` is "copied untouched, or null for the service's own checks", so an exception type name is not a code.
   - Options:
     - **Recommended:** catch `Exception` (never `BaseException`) only after CONSUMED. Seal FAILED with a service code, e.g. `SVC_RUN_RAISED_UNEXPECTEDLY` [discretion name], with `cause_code` null.
     - Let it propagate. The run stays at EVALUATING until Phase 44 resume or crash handling.

6. **OQ-6. Envelope values for exits 32-35.**
   - What we know: D43-17 fixes the keys, not these values.
   - Recommended values:
     - 32: the journaled `SVC_*` code, and `journal_entry` = the entry file name `NNNNNN-<CODE>.json` (a name, not a path);
     - 33: the `STORE_*` code verbatim;
     - 34: one of `SVC_APPLICABILITY_FILE_UNREADABLE`, `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH` or `SVC_APPLICABILITY_FILE_NOT_BOUND`;
     - 35: `SVC_ARGUMENTS_REFUSED`. Not `…_INVALID`, which is success-shaped by substring.
   - Also: whether the envelope gets a schema file. Recommended: no file; a closed key-set test instead, which avoids discovery item 11.

7. **OQ-7. `--help`.** **Recommended:** `add_help=False`, so `-h` is exit 35 with the JSON envelope ("one JSON object for every outcome"). Also `allow_abbrev=False` and a fixed-width formatter (Pitfall 1). Alternative: keep `--help`, which prints non-JSON and exits 0.

8. **OQ-8. Unreadable or undecodable `--request`/`--authorization` file.**
   - **Recommended:** exit 35, nothing written.
   - Alternative: journal the decoded text as the submitted value (stage 1 `SVC_REQUEST_NOT_AN_OBJECT`).
   - Note: an authorization file holding JSON `null` reaches `SVC_AUTHORIZATION_ABSENT` and is journaled (exit 32).

9. **OQ-9. "An evaluator problem" (D43-10).**
   - **Recommended:** no separate code. demo3 raises `RESULT_COUNT_UNEXPECTED`/`DOCUMENT_SCHEMA_INVALID` after evaluation as assembly codes, so they are FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with that `cause_code`.
   - Alternative: split the post-evaluation causes into their own `SVC_` code.

10. **OQ-10. The package golden and the golden location.**
    - What we know: the service's clean-corpus package is byte-identical to `docs/demo3/FIXTURE_RUN_PACKAGE.json` (measured).
    - **Recommended:** compare against that existing golden, and commit only the new terminal golden under `docs/run_service/`.
    - Alternative: commit a second, identical package golden.

11. **OQ-11. Request target vs fixture target (Pitfall 9).**
    - **Recommended:** add no check, because the D43-10 list is closed. The existing `FIXTURE_STATEMENT` limitation says the record is not an assessment of any target.
    - Alternative: the developer adds a fourth BLOCKED input check.

12. **OQ-12. SC1 for pre-run refusals.**
    - What we know: SC1 says every refusal "ends in exactly one sealed record", but journal, store, pinned-file and usage refusals create no run.
    - **Recommended reading:** those paths assert zero run directories, plus exactly one journal entry (32) or no file at all (33-35). Post-acceptance stops assert exactly one sealed terminal record.

13. **OQ-13. `known_limitations` texts.**
    - **Recommended:** item 1 = `demo3_fixture_run.FIXTURE_STATEMENT` verbatim (copied into the pure module, with an equality test). Item 2, a drafted sentence: "This run's authorization is recorded as consumed only by this run's CONSUMED event; no consumed-authorization ledger exists before Phase 44, so a different request naming the same authorization is not refused as already consumed."
    - The developer approves the wording.

14. **OQ-14. Replay's refusal vocabulary, and non-SEALED runs.**
    - **Recommended:** `REPLAY_*` finding codes, returned as a tuple (D42-16 shape). Replay of a BLOCKED or FAILED run rebuilds and compares only the terminal record.
    - Low stakes. It is not named in D43 discretion, so the developer confirms.

Items that **are** discretion (named in CONTEXT) and need no question. These are recommendations only:
- write order B (Pattern 2);
- package file `runs/<run_id>/package.json`;
- pinned file `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`;
- the stop-code names in Code Examples;
- the five-plan split.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| Repo venv Python | everything (C3) | ✓ | 3.12.10 | — |
| jsonschema | tests, demo3 | ✓ | 4.26.0 | — |
| pytest | tests | ✓ | 8.4.2 | — |
| ruff | file-scoped lint | ✓ | 0.16.3 | — |
| git | pin tests, drift test reads | ✓ | 2.54.0.windows.1 | — |
| Sibling EMS checkout `../ems` holding commit `62a8955d…` and blob `26197f68…` | pinned-records generation + drift test | ✓ | object types `commit`, `blob` | none. Without it the drift test cannot run, and the DEMO-0 provenance fails already sit in `EXPECTED_FAILED_IDS` |

**Missing dependencies with no fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`addopts = "--basetemp=.pytest-temp"`, ignored by `.gitignore:9`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_terminal.py tests/test_run_service_terminal_gates.py` |
| Phase subset | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_lint_line_length_regression.py` (background it; one pytest process at a time) |
| Full suite | Not run by plans. It is six serial shards of about 49-60 min (about 5.5 h), background only. |

### Phase Requirements → Test Map
All test names are recommendations unless marked existing. Every ❌ file is created by the plan that owns its module.

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| SVC-02 | exactly one `-m` command among `run_service_*`: one `__main__` guard + `main` | unit (AST) | `… -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py -k one_m_command` | ❌ |
| SVC-02 | stdout is one JSON object with exactly the envelope keys, on every exit path | unit | `… tests/test_run_service_entry.py -k envelope` | ❌ |
| SVC-02 | no network reach, which also rules out a listener | existing glob sweep | `… tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` | ✅ (auto-sweeps new modules) |
| SVC-02/SC5 | closure reads no environment variable (AST + runtime) | unit | `… tests/test_run_service_entry_gates.py -k environment` | ❌ |
| SVC-02/SC5 | `pyproject.toml` byte-unchanged | command | `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0 | ✅ |
| SVC-02 | exit table 30-35 disjoint from every other `EXIT_*` | unit (AST) | `… tests/test_run_service_entry_gates.py -k disjoint` | ❌ |
| TERM-01 | every stop path seals exactly once (matrix over `STATE_OF_CODE` ∪ {SEALED}) | integration (tmp store) | `… tests/test_run_service_entry.py -k every_stop_path` | ❌ |
| TERM-01 | second seal refused (republish → `STORE_RECORD_EXISTS`; event after final → `STORE_TRANSITION_ILLEGAL`; same request → 33) | integration | `… tests/test_run_service_entry.py -k second_seal` | ❌ |
| TERM-01 | planted path that exits without sealing is caught (in-memory `_seal` no-op) | load-bearing | `… tests/test_run_service_entry.py -k sealing_check_is_load_bearing` | ❌ |
| TERM-02 | 21 rows from manifest `control_ids`; 20/22/reordered rejected by schema and validator | unit | `… tests/test_run_service_terminal.py -k rows` | ❌ |
| TERM-02 | NOT_EVALUATED, EVALUATED ∉ `CONTROL_OUTCOMES` | unit | `… tests/test_run_service_terminal.py -k outside_the_outcomes` | ❌ |
| TERM-03 | BLOCKED vs FAILED differ by `terminal_state`, each with `reason_code` + `stopped_at`; schema ties states | unit + integration | `… tests/test_run_service_terminal.py -k stopped_at` | ❌ |
| TERM-03 | `stopped_at == current_state(events[:-1])`; final event `reason_code` == record's | integration | `… tests/test_run_service_entry.py -k stopped_at_is_derived` | ❌ |
| TERM-03 | missing-source plants (per OQ-2 ruling) | integration + unit | `… tests/test_run_service_entry.py -k missing_source` | ❌ |
| TERM-03 | code table complete; codes equal their names, are not success-shaped, do not collide | unit | `… tests/test_run_service_terminal.py -k code_table` | ❌ |
| TERM-04 | replay rebuilds package + terminal byte for byte; equals goldens | integration | `… tests/test_run_service_replay.py` | ❌ |
| TERM-04 | planted score/compliance field rejected (root and row); `name_shape_problems == []` | unit | `… tests/test_run_service_terminal.py -k planted_field` | ❌ |
| D43-04 | pinned file sha == constant; re-resolution byte-equal (~62 s) | integration (local git read) | `… tests/test_run_service_applicability_pin.py` | ❌ |
| D43-09 | AA4 sealed-record schema rejects the kind | unit | `… tests/test_run_service_terminal.py -k quarantine` | ❌ |
| D43-15 | terminal closure == `TERMINAL_TOPS`; planted impure fires | unit | `… tests/test_run_service_terminal_gates.py` | ❌ |
| D43-15 | tripwire 56→57→58 | existing | `… tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ✅ (edited per ruling) |
| D41-15 | certified set byte-unchanged | existing | `… tests/test_run_service_pins.py` | ✅ |
| discovery | no DEMO-0 reclassification | existing | every `tests/test_demo0_*.py`, background, about 77 min | ✅ |

### Sampling Rate
- **Per task commit:** the task's own new test file, plus the gate file it touches. One process, background if over 1 min.
- **Per module commit:** the phase subset above, plus `tests/test_demo1a_profile_boundaries.py` (tripwire) and `tests/test_lint_line_length_regression.py`.
- **Per wave merge:** the phase subset, plus `tests/test_run_service_pins.py`. In the final plan, every `tests/test_demo0_*.py` in the background.
- **Phase gate:** the subset green. DEMO-0 green except `EXPECTED_FAILED_IDS`. `git diff --quiet -- pyproject.toml`. The full suite is a separate developer decision.

### Wave 0 Gaps
- [ ] `tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py` (43-02)
- [ ] `tests/test_run_service_applicability_pin.py` (43-03)
- [ ] `tests/test_run_service_entry.py`, `tests/test_run_service_entry_gates.py` (43-04)
- [ ] `tests/test_run_service_replay.py` (43-05)
- [ ] For each new file: a shard-6 row in `tests/suite_shards.json` and an entry in `tests/suite_estimates.json` (D40-12). Leave the shard-6 `collected`/`seconds` unchanged, as Phase 42 did.
- [ ] No framework install needed.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | No credential exists (§ Scope). |
| V3 Session Management | no | — |
| V4 Access Control | yes (authorization spend) | D43-10: input checks before CONSUMED. Phase 41 stage-3 authorization chain. |
| V5 Input Validation | yes | Closed Draft 2020-12 schemas, first-match chains, `is_utc_instant`/`COMMIT_SHA_PATTERN` on flags, pinned-file sha256 + triple check. |
| V6 Cryptography | integrity only | sha256 digests via `hashlib` (tamper-evidence, not authenticity; T-42-05 accept). |
| V7 Errors & Logging | yes | Envelope carries codes only, never a path or a detail (D43-17). `StoreRefusedError` detail carries only the type name. |
| V12 Files | yes | Store root refusals, link-below-root checks, exclusive `os.link` publish; the entry does no direct write. |
| V14 Configuration | yes | No env, cwd, `__file__` or clock input (D43-16); `pyproject` unchanged. |

### Threat Seeds (for each plan's `<threat_model>`; every `mitigate` row names its check, per CLAUDE.md)

| Threat (suggested id) | STRIDE | Disposition | Enforcing check (exists ✅ / created by the named plan) |
|-------|--------|-------------|------------------|
| T-43-01 A stop path exits without a terminal record | Repudiation | mitigate | `test_every_stop_path_seals_exactly_once` + `test_the_sealing_check_is_load_bearing` (43-04) |
| T-43-02 Second seal overwrites the first | Tampering | mitigate | `test_a_second_seal_is_refused` (43-04); store `os.link` gate `test_the_store_offers_no_delete_and_no_overwrite` ✅ |
| T-43-03 Entry writes outside the store | Tampering | mitigate | `test_the_entry_writes_only_through_the_store` (43-04): no `os`/`tempfile`/`shutil`/`io` import, no `BANNED_CALLS`, no write-mode `open`, no `write_bytes`/`write_text` |
| T-43-04 Closure reaches `subprocess`/network/listener | Elevation | mitigate | `test_every_run_service_module_closure_is_network_free` ✅ (auto-glob), `test_the_entry_closure_reads_no_environment_variable` (43-04) |
| T-43-05 Env read via a stdlib path (argparse) | Information disclosure / config injection | mitigate | `test_the_command_reads_no_environment_variable_at_run_time` (43-04); fixed-width formatter |
| T-43-06 Pinned records drift from EMS at the pin | Tampering | mitigate | `test_the_pinned_records_equal_a_fresh_resolution` + `test_the_pinned_file_digest_is_the_constant` (43-03) |
| T-43-07 Records not citing the triple, or seam-stamped, reach `build_document` | Spoofing | mitigate | `test_unbound_applicability_is_blocked` (43-04), with planted seam-stamped and miscited records; `-m` exit 34 test |
| T-43-08 Score/compliance field enters a record | Tampering (claims) | mitigate | `additionalProperties: false` + `test_a_planted_score_field_is_rejected` + `name_shape_problems == []` (43-02) |
| T-43-09 NOT_EVALUATED coerced into an outcome / outcome spelled in src | Tampering | mitigate | `test_the_accounting_states_are_outside_the_outcomes` (43-02); `outcome_token_hits` glob sweep ✅; `test_the_outside_glob_routing_exemptions_are_the_measured_set` ✅ |
| T-43-10 Wrong-worktree interpreter (T-1-28) | Spoofing | mitigate | every verify command uses `./.venv/Scripts/python.exe`; guard hook denies bare `python`. The plan names the command. |
| T-43-11 Tail truncation of the final event | Tampering | mitigate or accept per OQ-3 | if mitigated: `test_an_orphan_terminal_record_is_reported` (43-04/05) |
| T-43-12 Store failure mid-run leaves the run unsealed | Repudiation | accept | Phase 44 crash matrix; exit 33 reports it (D43-17) |
| T-43-13 Missing source masked by the applicability gate | Repudiation | per OQ-2 | per ruling |
| T-43-14 Identical request re-runs (no ledger) | Elevation | accept | D43-03: `STORE_RECORD_EXISTS` on the manifest; `known_limitations` item; Phase 44 |
| T-43-15 Discovery reclassification by a new spelling | Tampering | mitigate | every `tests/test_demo0_*.py` (final plan, background); `discovery_token_hits` sweep ✅ |
| T-43-16 Protected worktree damaged by an executor | Tampering | mitigate | dispatch prompts name the hand-revert path; mutation ledger audit by zero removed lines (T-1-11). The check is `git status --porcelain` count before/after each executor. |

## Sources

### Primary (HIGH confidence: read or measured in this session)
- `src/hayes_verify/run_service_store.py`, `run_service_chain.py`, `run_service_lifecycle.py`, `run_service_request.py`, `demo3_fixture_run.py`, `demo3_control_evaluators.py` (`:1-60, 430-560`), `fixture_package_launcher.py`, `demo1a_contracts.py:265-325`, `demo0_component_discovery.py:195-440`.
- `tests/test_run_service_*.py`, `tests/test_aa4_launcher_purity.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_demo1a_profile_boundaries.py:563-584, 1014-1146`, `tests/demo3_schema_checks.py`, `tests/test_demo3_fixture_run_goldens.py`, `tests/test_demo3_fixture_run_end_to_end.py`, `tests/test_demo1b_run.py:292-310`, `tests/suite_shards.json`, `tests/suite_estimates.json`.
- CPython 3.12.10 `Lib/argparse.py:164-180, 1488-1498, 2607-2608`; `shutil.get_terminal_size` source contains `environ`.
- Measurements: closure probe (first-party closure, env/location/clock reads); records probe (launcher == driver bytes, sha `149c4187…d61d`, about 62 s each; package == demo3 golden); missing-source probe (the table in Pitfall 2); `EXIT_*` sweep; `is_success_shaped` screen; `git diff --quiet -- pyproject.toml` exit 0; `git ls-tree origin/main docs/`.
- `.planning/phases/42-*/42-CONTEXT.md`, `42-RULINGS-RESEARCH.md` (R42-04), `42-RULINGS-VERIFICATION.md`, `42-RULINGS-REVIEW-6.md`, `42-VERIFICATION.md`, `42-FULL-SUITE.md`; `.planning/research/v6.0/FEATURES.md:86-202`.

### Secondary / Tertiary
- None. No web sources were needed: the domain is entirely this repository and the stdlib.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH. No new dependencies; versions measured.
- Architecture: MEDIUM-HIGH. The building blocks are verified; the flow and order are recommendations within discretion. OQ-1, -2, -4 and -5 must be ruled.
- Pitfalls: HIGH. Each one is measured or source-read.

**Research date:** 2026-10-20
**Valid until:** the next change to any `run_service_*` module, to the EMS pin, or to `docs/demo3/FIXTURE_RUN_PACKAGE.json`, or 30 days, whichever is first.
