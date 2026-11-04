# Phase 46 -- v6.0 Closing Gate Review Packet

Prepared by an agent. It rules on nothing.

No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.

Every figure sits on a FIG line naming its source, the git object id of that source's content and the command that reproduces it.

Text between quote or derived markers is quoted or derived by code from its source; every other line is agent-prepared.

The number sweep over agent-prepared lines does not catch a number spelled out in words, a number inside a token shaped like a listed id whether or not that id exists, or a Roman numeral written in ASCII letters. The id shapes it skips include, among others, these shapes observed in this phase's sources, with each width in words: a date, four digits, a hyphen, two digits, a hyphen and two digits; Phase, a space and one or two digits; a version, v, one or more digits, a dot and one or more digits; a lower-case hex token of seven to forty characters holding a letter; a threat id, T, a hyphen, one or two digits, a hyphen, one to three digits and an optional small letter; a decision or ruling id, D or R, two digits, a hyphen and two or three digits; DEMO, a hyphen, one or more digits and an optional capital; SHARD, a hyphen and two digits; a word of two to eight capitals other than SHARD or DEMO, a hyphen and two digits; and a token opening with two capitals and two digits, then any capitals and digits, then optionally a hyphen and two capitals, and ending in a hyphen, an optional capital and one or two digits, which holds this phase's review ids: two capitals, two digits, optionally a capital and one or more digits, a hyphen and two digits. On a heading line it also skips, among others, Phases, a space, two digits, a hyphen and two digits; Call, a space and one digit; and an item id.

The ruling-claim sweep over agent-prepared lines does not catch, among others: a claim made with a noun, such as decision, choice, approval or sign-off; a claim naming developers in the plural; a claim whose subject is not the word developer, such as one in the second person or one naming the owner or the user; a long gap between the developer and the verb, or between a passive verb and by; a verb placed before the developer without by; a semicolon, or a full stop followed by a space or a line end, between the developer and the verb; a verb outside its list; or a soft hyphen, a modifier-letter apostrophe or any other look-alike or invisible character inside the word developer or its possessive, inside the verb, or inside ruling or by.

## The service as built

The command, quoted from the docstring of the entry module:

**Quoted verbatim from src/hayes_verify/run_service_entry.py at 05698434c6 line 50 (quote SVC-COMMAND):**
> The command (SVC-02, D43-15..17). `main` is the service's one `-m` command, started as
>
>     ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request <file>
>         --authorization <file> --fixture-dir <dir> --store-root <dir> --repository-root <dir>
>         --now <Z instant> --hayes-commit <40 hex>
**End of quote SVC-COMMAND.**

The optional input flag, quoted from the same docstring:

**Quoted verbatim from src/hayes_verify/run_service_entry.py at b3ac4bc5e4 line 128 (quote SVC-RETAINED-FLAG):**
> exactly once as `--flag value`, in any order, and nothing else, plus one optional eighth flag
> `--retained-set <dir>` (D45-10): a directory of already-retained responses, an input and not a
> mode (R45 Q5). With it, `run` verifies the set and its target at acceptance and binds its digest
> in the manifest (D45-01, D45-06); `--fixture-dir` stays required; no fetch happens anywhere in
> this module. The set in the tests is the Phase 30 synthetic corpus (S16), and its origin label
> means "retained through the transport fetch seam", never "obtained from GitHub".
**End of quote SVC-RETAINED-FLAG.**

The flags of the closed parser, derived from its two flag tables:

**Derived from src/hayes_verify/run_service_entry.py at 280b7e233a by regex:\x22(--[a-z-]+)\x22: \x22 (derived FLAGS):**
> --request
> --authorization
> --fixture-dir
> --store-root
> --repository-root
> --now
> --hayes-commit
> --retained-set
**End of derived FLAGS.**

- FIG command_flags: 8 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: regex:\x22--[a-z-]+\x22: \x22 | command: ./.venv/Scripts/python.exe -I -c "import re, subprocess; t = subprocess.run(['git', 'cat-file', 'blob', '280b7e233a'], capture_output=True, check=True).stdout.decode(); print(len(re.findall(r'\x22--[a-z-]+\x22: \x22', t, re.M)))"

The lifecycle states:

**Derived from src/hayes_verify/run_service_lifecycle.py at 3781b246ce by py:hayes_verify.run_service_lifecycle.STATES (derived STATES):**
> RECEIVED
> VALIDATED
> AUTHORIZED
> CONSUMED
> ACQUIRING
> EVALUATING
> SEALED
> BLOCKED
> FAILED
**End of derived STATES.**

- FIG lifecycle_states: 9 | source: src/hayes_verify/run_service_lifecycle.py@3781b246ce | locate: py:len(hayes_verify.run_service_lifecycle.STATES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_lifecycle as m; print(len(m.STATES))"

The terminal codes and the finding codes of the terminal record:

**Derived from src/hayes_verify/run_service_terminal.py at d15d6ab2a9 by py:hayes_verify.run_service_terminal.BLOCKED_CODES (derived BLOCKED_CODES):**
> SVC_APPLICABILITY_NOT_BOUND
> SVC_FIXTURE_MANIFEST_UNREADABLE
> SVC_FIXTURE_CORPUS_MISMATCH
> SVC_BOUND_FILES_NOT_PINNED
> SVC_RESUME_INPUT_CHANGED
> SVC_RESUME_AUTHORIZATION_REFUSED
**End of derived BLOCKED_CODES.**

**Derived from src/hayes_verify/run_service_terminal.py at d15d6ab2a9 by py:hayes_verify.run_service_terminal.FAILED_CODES (derived FAILED_CODES):**
> SVC_FIXTURE_ASSEMBLY_REFUSED
> SVC_PACKAGE_PUBLISH_REFUSED
> SVC_RUN_RAISED_UNEXPECTEDLY
> SVC_BOUND_FILES_CHANGED_DURING_RUN
> SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION
**End of derived FAILED_CODES.**

**Derived from src/hayes_verify/run_service_terminal.py at d15d6ab2a9 by py:hayes_verify.run_service_terminal.STOP_CODES (derived STOP_CODES):**
> SVC_APPLICABILITY_NOT_BOUND
> SVC_FIXTURE_MANIFEST_UNREADABLE
> SVC_FIXTURE_CORPUS_MISMATCH
> SVC_BOUND_FILES_NOT_PINNED
> SVC_RESUME_INPUT_CHANGED
> SVC_RESUME_AUTHORIZATION_REFUSED
> SVC_FIXTURE_ASSEMBLY_REFUSED
> SVC_PACKAGE_PUBLISH_REFUSED
> SVC_RUN_RAISED_UNEXPECTEDLY
> SVC_BOUND_FILES_CHANGED_DURING_RUN
> SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION
**End of derived STOP_CODES.**

**Derived from src/hayes_verify/run_service_terminal.py at d15d6ab2a9 by py:hayes_verify.run_service_terminal.VALIDATOR_FINDING_CODES (derived VALIDATOR_FINDING_CODES):**
> TERMINAL_FIELDS_MISMATCH
> TERMINAL_VALUE_MALFORMED
> TERMINAL_ROWS_MISMATCH
> TERMINAL_STATE_PAIRING_MISMATCH
> TERMINAL_CODE_STATE_MISMATCH
> TERMINAL_CAUSE_PAIRING_MISMATCH
**End of derived VALIDATOR_FINDING_CODES.**

**Derived from src/hayes_verify/run_service_terminal.py at d15d6ab2a9 by py:hayes_verify.run_service_terminal.SEAL_FINDING_CODES (derived SEAL_FINDING_CODES):**
> TERMINAL_CHAIN_NOT_INTACT
> TERMINAL_RUN_UNSEALED
> TERMINAL_RECORD_MISSING
> TERMINAL_RECORD_ORPHANED
> TERMINAL_FINAL_EVENT_MISPLACED
> TERMINAL_RECORD_MALFORMED
> TERMINAL_CITATION_MISMATCH
> TERMINAL_STATE_MISMATCH
> TERMINAL_REASON_MISMATCH
> TERMINAL_INSTANT_MISMATCH
> TERMINAL_STOPPED_AT_MISMATCH
> TERMINAL_MANIFEST_MISMATCH
> TERMINAL_PACKAGE_PRESENCE_MISMATCH
**End of derived SEAL_FINDING_CODES.**

- FIG blocked_codes: 6 | source: src/hayes_verify/run_service_terminal.py@d15d6ab2a9 | locate: py:len(hayes_verify.run_service_terminal.BLOCKED_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_terminal as m; print(len(m.BLOCKED_CODES))"
- FIG failed_codes: 5 | source: src/hayes_verify/run_service_terminal.py@d15d6ab2a9 | locate: py:len(hayes_verify.run_service_terminal.FAILED_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_terminal as m; print(len(m.FAILED_CODES))"
- FIG stop_codes: 11 | source: src/hayes_verify/run_service_terminal.py@d15d6ab2a9 | locate: py:len(hayes_verify.run_service_terminal.STOP_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_terminal as m; print(len(m.STOP_CODES))"
- FIG validator_finding_codes: 6 | source: src/hayes_verify/run_service_terminal.py@d15d6ab2a9 | locate: py:len(hayes_verify.run_service_terminal.VALIDATOR_FINDING_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_terminal as m; print(len(m.VALIDATOR_FINDING_CODES))"
- FIG seal_finding_codes: 13 | source: src/hayes_verify/run_service_terminal.py@d15d6ab2a9 | locate: py:len(hayes_verify.run_service_terminal.SEAL_FINDING_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_terminal as m; print(len(m.SEAL_FINDING_CODES))"

The replay finding codes and the applicability-file codes of the entry:

**Derived from src/hayes_verify/run_service_entry.py at 280b7e233a by py:hayes_verify.run_service_entry.REPLAY_FINDING_CODES (derived REPLAY_FINDING_CODES):**
> REPLAY_RECORDS_UNREADABLE
> REPLAY_SEAL_INCONSISTENT
> REPLAY_REQUEST_MISMATCH
> REPLAY_AUTHORIZATION_MISMATCH
> REPLAY_CORPUS_MISMATCH
> REPLAY_APPLICABILITY_NOT_BOUND
> REPLAY_BOUND_FILES_NOT_PINNED
> REPLAY_STOP_DIFFERS
> REPLAY_PACKAGE_ABSENT
> REPLAY_PACKAGE_UNREBUILDABLE
> REPLAY_PACKAGE_DIFFERS
> REPLAY_TERMINAL_UNREBUILDABLE
> REPLAY_TERMINAL_DIFFERS
**End of derived REPLAY_FINDING_CODES.**

**Derived from src/hayes_verify/run_service_entry.py at 280b7e233a by py:hayes_verify.run_service_entry.APPLICABILITY_FILE_CODES (derived APPLICABILITY_FILE_CODES):**
> SVC_APPLICABILITY_FILE_UNREADABLE
> SVC_APPLICABILITY_FILE_DIGEST_MISMATCH
> SVC_APPLICABILITY_FILE_NOT_BOUND
**End of derived APPLICABILITY_FILE_CODES.**

- FIG replay_finding_codes: 13 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:len(hayes_verify.run_service_entry.REPLAY_FINDING_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(len(m.REPLAY_FINDING_CODES))"
- FIG applicability_file_codes: 3 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:len(hayes_verify.run_service_entry.APPLICABILITY_FILE_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(len(m.APPLICABILITY_FILE_CODES))"

The request-side refusal codes, in their three groups, and their total:

**Derived from src/hayes_verify/run_service_request.py at 11eaa653b4 by py:hayes_verify.run_service_request.REQUEST_REFUSAL_CODES (derived REQUEST_REFUSAL_CODES):**
> SVC_REQUEST_NOT_AN_OBJECT
> SVC_REQUEST_UNKNOWN_FIELD
> SVC_TARGET_REPOSITORY_INVALID
> SVC_COMMIT_SHA_INVALID
> SVC_PROFILE_DIGEST_INVALID
> SVC_CONTROL_IDS_INVALID
> SVC_EMS_PIN_INVALID
> SVC_EMS_PIN_UNKNOWN_FIELD
> SVC_EMS_COMMIT_INVALID
> SVC_EMS_AUTHORITY_PATH_INVALID
> SVC_EMS_AUTHORITY_BLOB_INVALID
> SVC_RUN_AUTHORIZATION_ID_INVALID
**End of derived REQUEST_REFUSAL_CODES.**

**Derived from src/hayes_verify/run_service_request.py at 11eaa653b4 by py:hayes_verify.run_service_request.PROFILE_REFUSAL_CODES (derived PROFILE_REFUSAL_CODES):**
> SVC_PROFILE_DIGEST_MISMATCH
> SVC_CONTROL_SET_MISMATCH
> SVC_EMS_PIN_MISMATCH
**End of derived PROFILE_REFUSAL_CODES.**

**Derived from src/hayes_verify/run_service_request.py at 11eaa653b4 by py:hayes_verify.run_service_request.AUTHORIZATION_REFUSAL_CODES (derived AUTHORIZATION_REFUSAL_CODES):**
> SVC_CLOCK_INSTANT_INVALID
> SVC_AUTHORIZATION_ABSENT
> SVC_AUTHORIZATION_MALFORMED
> SVC_AUTHORIZATION_EXPIRED
> SVC_AUTHORIZATION_OUT_OF_SCOPE
> SVC_AUTHORIZATION_ALREADY_CONSUMED
**End of derived AUTHORIZATION_REFUSAL_CODES.**

- FIG request_refusal_codes: 12 | source: src/hayes_verify/run_service_request.py@11eaa653b4 | locate: py:len(hayes_verify.run_service_request.REQUEST_REFUSAL_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_request as m; print(len(m.REQUEST_REFUSAL_CODES))"
- FIG profile_refusal_codes: 3 | source: src/hayes_verify/run_service_request.py@11eaa653b4 | locate: py:len(hayes_verify.run_service_request.PROFILE_REFUSAL_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_request as m; print(len(m.PROFILE_REFUSAL_CODES))"
- FIG authorization_refusal_codes: 6 | source: src/hayes_verify/run_service_request.py@11eaa653b4 | locate: py:len(hayes_verify.run_service_request.AUTHORIZATION_REFUSAL_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_request as m; print(len(m.AUTHORIZATION_REFUSAL_CODES))"
- FIG refusal_codes: 21 | source: src/hayes_verify/run_service_request.py@11eaa653b4 | locate: py:len(hayes_verify.run_service_request.REFUSAL_CODES) | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_request as m; print(len(m.REFUSAL_CODES))"

The exit codes of the command, by name:

**Derived from src/hayes_verify/run_service_entry.py at 280b7e233a by regex:^(EXIT_[A-Z_]+): Final\[int\] = [0-9]+$ (derived EXIT_NAMES):**
> EXIT_RUN_SEALED
> EXIT_RUN_BLOCKED
> EXIT_RUN_FAILED
> EXIT_REQUEST_JOURNALED
> EXIT_STORE_REFUSED
> EXIT_APPLICABILITY_FILE_REFUSED
> EXIT_ARGUMENTS_REFUSED
**End of derived EXIT_NAMES.**

- FIG exit_run_sealed: 0 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_RUN_SEALED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_RUN_SEALED)"
- FIG exit_run_blocked: 30 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_RUN_BLOCKED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_RUN_BLOCKED)"
- FIG exit_run_failed: 31 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_RUN_FAILED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_RUN_FAILED)"
- FIG exit_request_journaled: 32 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_REQUEST_JOURNALED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_REQUEST_JOURNALED)"
- FIG exit_store_refused: 33 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_STORE_REFUSED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_STORE_REFUSED)"
- FIG exit_applicability_file_refused: 34 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_APPLICABILITY_FILE_REFUSED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_APPLICABILITY_FILE_REFUSED)"
- FIG exit_arguments_refused: 35 | source: src/hayes_verify/run_service_entry.py@280b7e233a | locate: py:hayes_verify.run_service_entry.EXIT_ARGUMENTS_REFUSED | command: ./.venv/Scripts/python.exe -I -c "import hayes_verify.run_service_entry as m; print(m.EXIT_ARGUMENTS_REFUSED)"

The run service schemas:

**Derived from schemas at 257026e022 by glob:schemas/run_service_*.schema.json (derived SCHEMAS):**
> schemas/run_service_authorization.schema.json
> schemas/run_service_consumption_record.schema.json
> schemas/run_service_event.schema.json
> schemas/run_service_journal_entry.schema.json
> schemas/run_service_manifest.schema.json
> schemas/run_service_request.schema.json
> schemas/run_service_terminal_record.schema.json
**End of derived SCHEMAS.**

- FIG schema_files: 7 | source: schemas@257026e022 | locate: glob:schemas/run_service_*.schema.json | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', '257026e022'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('schemas/' + x, 'schemas/run_service_*.schema.json') for x in n))"

The retained-replay path, quoted from the docstring of the retained-set module:

**Quoted verbatim from src/hayes_verify/run_service_retained.py at 894ff8cf0d line 3 (quote RETAINED-REPLAY):**
> What it decides. Given one retained-set directory, `verify_retained_set` decides whether every
> evidence record the set presents as retained is bound one to one to a retained response, and
> whether two digest equalities hold: the stored body of each response equals its recorded
> `body_sha256` (equality 1), and the base64 content decoded from a blob body hashes to the
> `content_sha256` the fixture-run code derives from the stored materialised record (equality 2).
> It also rebuilds the materialised manifest from the base manifest, the index and the decoded
> texts, and demands the stored bytes equal the rebuilt bytes. A blob that does not decode to UTF-8
> is refused, never coerced.
**End of quote RETAINED-REPLAY.**

## Success criteria of Phases 41-45 and the tests that prove them

Each block below is quoted from that phase's verification report, from the table that maps each success criterion to the tests that prove it. No assessment is added.

### Phase 41

**Quoted verbatim from .planning/phases/41-run-request-contract-pure-lifecycle-core/41-VERIFICATION.md at 7c36f597fc line 30 (quote SC-41):**
> ### Observable Truths (ROADMAP success criteria, verbatim contract)
>
> | # | Truth | Status | Evidence |
> |---|-------|--------|----------|
> | 1 | Each of target repository, 40-hex commit SHA, profile digest, EMS authority pin, run authorization id, when missing or empty, is refused with its own code; a named test mutates each field; an unknown field is refused by the closed schema | VERIFIED | `src/hayes_verify/run_service_request.py:212-225` one first-match `(CODE, predicate)` per field and per pin sub-field. `tests/test_run_service_request.py::test_each_field_degenerate_value_is_refused_with_its_own_code` (parametrised over schema properties + pin sub-fields, >=10 degenerate values each incl. absent/None/""/blank) and `::test_an_unknown_field_is_refused_by_the_closed_schema` (root and pin, also checked against `Draft202012Validator`). Schema `additionalProperties:false` at both levels. Independent in-memory spot-check: deleting, emptying or nulling each of the five fields gives `SVC_TARGET_REPOSITORY_INVALID`, `SVC_COMMIT_SHA_INVALID`, `SVC_PROFILE_DIGEST_INVALID`, `SVC_EMS_PIN_INVALID`, `SVC_RUN_AUTHORIZATION_ID_INVALID`; extra field gives `SVC_REQUEST_UNKNOWN_FIELD`. |
> | 2 | A profile or control set differing from the approved 21-control profile is refused with its own code before any side effect; a test asserts no file is created | VERIFIED | Stage 2 `_PROFILE_CHECKS` (`run_service_request.py:228-232`): `SVC_PROFILE_DIGEST_MISMATCH`, `SVC_CONTROL_SET_MISMATCH`, `SVC_EMS_PIN_MISMATCH`. `::test_profile_and_control_set_mismatches_have_their_own_codes` (extra, missing, duplicate, empty list, wrong digest). `::test_no_refusal_path_creates_a_file` patches `builtins.open`/`io.open` to raise, chdirs to `tmp_path`, and asserts no tmp/`evidence`/`generated` change; `test_run_service_authorization.py::test_no_refusal_path_of_any_stage_creates_a_file` covers stage 3. `::test_injected_constants_equal_their_sources` ties the 21 ids to `CONTROL_BINDINGS` and the digest to `document_sha256` of the profile. Spot-check: 20 controls gives `SVC_CONTROL_SET_MISMATCH`. |
> | 3 | Absent, malformed, expired, out-of-scope, already-consumed (ledger as input) authorization each refused with five distinct codes; EMS applicability authority supplied in place of a run authorization is refused | VERIFIED | `_AUTHORIZATION_CHECKS` (`run_service_request.py:410-421`), `AUTHORIZATION_DEFECT_CODES` = the five; P41-03 clock code `SVC_CLOCK_INSTANT_INVALID` sits outside them. `test_run_service_authorization.py::test_five_defects_give_five_distinct_codes`, `::test_an_id_in_the_consumed_set_is_refused` (frozenset ledger arg), `::test_a_ledger_that_is_not_a_frozenset_is_a_type_error`, `::test_ems_authority_supplied_as_the_authorization_is_refused` (triple, the `applicability_basis` object, the request's own pin -> MALFORMED; EMS commit as request id -> stage-1 refusal; EMS commit as record id -> ABSENT), `::test_each_scope_member_mismatch_is_out_of_scope` (CR41-01 fix, one case per scope member). Spot-check reproduced all five codes and MALFORMED for the EMS pin as authorization. |
> | 4 | A totality test enumerates every state/event pair and fails on an unclassified pair or an accepted illegal transition; current state derived from write-once record inputs, never a status file | VERIFIED | `src/hayes_verify/run_service_lifecycle.py`: nine states, `LEGAL_TRANSITIONS` a hand-written 12-pair literal, `derive_state` a fold over a tuple. `tests/test_run_service_lifecycle.py::test_every_ordered_state_pair_is_classified` (81 pairs, independent `classify_pair` rule), `::test_the_totality_check_fires_on_a_planted_unclassified_and_a_planted_accepted_pair` (planted extra state -> 19 unclassified; planted `(CONSUMED, BLOCKED)` -> accepted_illegal; removed legal pair -> refused_legal), `::test_the_legal_set_is_the_twelve_ruled_pairs` (AST: no loop/comprehension), `::test_state_is_a_fold_over_the_entered_states` (no `status` name in module). No status file is possible: closure is exactly `{__future__, typing}` with `dynamic == []` (`test_run_service_gates.py::test_lifecycle_module_closure_is_exactly_future_and_typing`). |
> | 5 | Every new module has a network-import gate and a purity gate created in the same plan as the module; named pin tests prove AA4 sealed-record schema, `aa4_*`, and certified demo1a/1b/2/3 code byte-unchanged; each gate fails on a planted violation | VERIFIED | Same-commit creation confirmed by `git show --name-status`: `1309144b78` adds `run_service_lifecycle.py` + `tests/test_run_service_gates.py`; `02a22c5732` adds `run_service_request.py` + `tests/test_run_service_request_gates.py`. Planted violations: `::test_the_purity_gate_fires_on_planted_impure_modules`, `::test_the_network_sweep_fires_on_planted_violations` (direct, aliased, local, transitive, dynamic), `::test_the_exact_set_check_fires_on_planted_impure_modules`, `::test_the_request_module_is_in_the_swept_set` (planted socket). Pins: `tests/test_run_service_pins.py` (45 files by glob + 2 named, blob compare at `ba327723bc`, completeness leg, in-memory planted drift). Independent: `git diff --stat ba327723bc HEAD` over the pinned set prints 0 lines; only 4 src/schema files added since the opening commit, all `run_service_*`. |
>
> **Score:** 5/5 truths verified
>
> Developer-ruled items named in the goal (identity model D41-01/02, state vocabulary D41-09/10, module names and count D41-13, tripwire bump D41-13 + P41-01, pin count P41-02) are recorded in `41-DISCUSSION-LOG.md` with verbatim selections, committed at `fe94cdbeed` and `1c229f0dee`. The tripwire diff (`tests/test_demo1a_profile_boundaries.py`) is exactly 52 -> 54, two names added to `new_since_phase_23`, `== 35` untouched, one docstring paragraph citing the ruling (numstat 9/2 then 2/1).
**End of quote SC-41.**

### Phase 42

**Quoted verbatim from .planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md at 45389ab883 line 52 (quote SC-42):**
> | 1 | The manifest is written once when a request is accepted and binds the digest of every input the run reads; a named test shows a second write is refused and leaves the first byte-identical | VERIFIED (regression) | Store logic is unchanged since the initial report, apart from the R2-WR42-03 rename and docstrings: `git diff 9335ec9598 HEAD -- src` is the rename plus two docstrings. `manifest_for` is at `run_service_chain.py:173`. `_publish_exclusive` (`run_service_store.py:379`) publishes via `mkstemp` + `os.link`, and `FileExistsError` maps to `STORE_RECORD_EXISTS`. `submit_request` (`:633`) is now the only public route to `_write_manifest` (`:533`). Named test `test_run_service_store_records.py::test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` PASSED at HEAD (verifier's run). New since the initial report, and PASSED: `::test_write_manifest_refuses_a_manifest_the_builder_could_not_emit`, `test_run_service_store.py::test_write_manifest_is_not_public`, `::test_only_submit_request_reaches_the_manifest_writer`, and `::test_the_public_reach_check_fires_on_planted_modules` ×3 (alias, lambda, private relay; R3 Q3). *Carried forward, not re-run:* the initial verifier's independent store probe. In it, a second same or differing write gave `STORE_RECORD_EXISTS` with bytes unchanged, and missing-field, int, wrong-value, `None` and list inputs raised `ValueError` before any path was created. |
> | 2 | A named verification function reports a removed, a reordered and an altered event in a chained log (three planted negative controls), and reports a clean log as intact | VERIFIED (regression) | `run_service_chain.py` is unchanged since 9335ec9598. `verify_chain` is at `:438`. `test_run_service_chain.py::test_verify_chain_reports_each_planted_defect_with_its_own_code` PASSED at HEAD, with exact tuples MISSING 2 / REORDERED 2 / ALTERED 2 and `()` for the clean log. `::test_verify_chain_binds_the_log_to_its_manifest` and `::test_the_tail_limit_of_the_chain_is_pinned` also PASSED. Ruled limit: removing or altering the LAST event gives `()` (R42-04, "Accept now, anchor in 43", T-42-04 accept). *Carried forward, not re-run:* the initial verifier's 4-event store-log probe (clean `()`; removed, reordered, altered and byte-flipped cases each reported; wrong types reported, never raised). |
> | 3 | The store root is a required argument; a root inside a protected tree is refused; a named test using temporary directories proves a test run leaves no new file in the repository; an AST test fails if the store module offers a delete or overwrite of a written record | FAILED (clause d) | (a)-(c) VERIFIED (regression): `::test_the_roots_are_required_keyword_arguments`, `::test_store_root_refusals_on_every_spelling`, `::test_a_store_test_run_leaves_no_new_file_in_the_repository` and its negative control `::test_the_repository_listing_reports_a_planted_file` all PASSED at HEAD. The initial verifier's root-refusal probe is carried forward, not re-run. (d) **Every ruled form is closed.** The verifier planted 51 forms in memory, covering every form named by R2 Q1, R3 Q1-Q4, R4 Q1-Q2 and R5 Q1, independently of the committed plants. Each was appended to both the real store and `_CLEAN_STORE`, and every one is non-empty under `record_mutation_problems` (`RULED MISSES: []`). All 43 ruling-named plant ids are present in `MUTATION_PLANTS` (63 entries), all 63 give their expected problem, the real store gives `[]` and the clean synthetic store gives `[]`. **But** a residual class is neither ruled closed nor accepted. Non-os stdlib modules reached through the store's own imports (`tempfile._shutil.copyfile/move/copy2`, `tempfile.TemporaryDirectory._rmtree`, `pathlib.io.FileIO(p,'w')`, `tempfile._io.FileIO(p,'w')`) give record `[]` and closure `[]`, and each really mutates a file (scratch demo). See the Gaps Summary. |
> | 4 | A request refused before a run exists appends one journal entry with its reason code, the entry is not a run and consumes no authorization, and the journal rejects a rewrite of a past entry | VERIFIED (regression) | Journal code is unchanged since the initial report. `test_run_service_store_journal.py` 17/17 PASSED at HEAD, including `::test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `::test_a_refusal_consumes_no_authorization` and `::test_a_past_journal_entry_cannot_be_rewritten`. *Carried forward, not re-run:* the initial verifier's journal probe (stage-1/2/3, authorization None and request None each journaled; no `runs/`; `verify_journal == ()`; no body stored; the same authorization then accepted; rewrite of 000001 gives `STORE_RECORD_EXISTS`, bytes unchanged). Caller errors raise before any write and are never journaled (R42-02). |
**End of quote SC-42.**

### Phase 43

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md at d6c04735ce line 36 (quote SC-43):**
> ## Goal achievement: success criteria
>
> | # | Criterion (ROADMAP.md:1985-1997) | Status | Evidence |
> |---|---|---|---|
> | 1 | A named test drives every refusal and stop path on fixtures, and each ends in exactly one sealed record. A second seal is refused. A path that exits without sealing fails the test (planted negative control). | VERIFIED (two accepted residuals deferred to Phase 44, below) | `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once` is parametrized over the 17-row `MATRIX`. That covers 1 SEALED, 5 BLOCKED, 5 FAILED, 1 journaled and 5 pre-run refusals. Every `STOP_CODES` member is a row: the BLOCKED codes `SVC_APPLICABILITY_NOT_BOUND`, `SVC_FIXTURE_MANIFEST_UNREADABLE`, `SVC_FIXTURE_CORPUS_MISMATCH` and `SVC_BOUND_FILES_NOT_PINNED`, and the FAILED codes `SVC_FIXTURE_ASSEMBLY_REFUSED`, `SVC_PACKAGE_PUBLISH_REFUSED`, `SVC_RUN_RAISED_UNEXPECTEDLY` and `SVC_BOUND_FILES_CHANGED_DURING_RUN`. Each RUN_OPENED row asserts exactly one `terminal.json` and runs the `seal_problems` cross-check. Second seal: `::test_a_second_seal_is_refused` gets `STORE_RECORD_EXISTS` on a re-publish, `STORE_TRANSITION_ILLEGAL` on a second final event, and `STORE_RECORD_EXISTS` from `entry._seal`, and the store is byte-identical afterwards. Planted negative control: `::test_the_sealing_check_is_load_bearing` replaces `_seal` with a no-op, and the checker then reports `TERMINAL_RUN_UNSEALED`. Also `tests/test_run_service_entry_gates.py::test_every_stop_code_the_entry_seals_is_in_the_table`. Code: `run()` `src/hayes_verify/run_service_entry.py:636-800` and `_seal` `:454-503`. The file ran `37 passed in 42.48s` (entry) and `14 passed in 3.85s` (entry_gates). |
> | 2 | Each record holds 21 control rows built from the profile, one per control. A control not evaluated carries a state distinct from every evaluator outcome. A planted 20- or 22-row record is rejected by the schema. | VERIFIED | Every `oneOf` branch of `schemas/run_service_terminal_record.schema.json` has `control_accounting` `minItems` 21 and `maxItems` 21 (measured), and its `prefixItems` pin the profile's `control_id` order. `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21` plants `20_rows`, `22_rows` and `swapped`. Each one is `VALIDATOR.is_valid(...) is False` and gives `TERMINAL_ROWS_MISMATCH`, and a short or reordered package is refused by `control_accounting_for`. `::test_the_accounting_states_are_outside_the_outcomes` shows EVALUATED and NOT_EVALUATED are both outside `CONTROL_OUTCOMES`. Rows come from the manifest's `control_ids` (`run_service_terminal.py:241`, `:280`). The file ran `14 passed in 1.37s`. |
> | 3 | A blocked and a failed record differ by a field, and each carries a reason code and a stopped-at stage. A missing source appears as a named condition, and a test shows no missing source yields PASS or FAIL. | VERIFIED, with the missing-source clause met under the developer's ruling R43-02 | Field: `terminal_state` BLOCKED or FAILED, each with `reason_code` and `stopped_at`. The schema ties BLOCKED to the pre-CONSUMED states and FAILED to the post-CONSUMED states. `tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at` builds every stop code, and `tests/test_run_service_entry.py::test_stopped_at_is_derived_from_the_event_log` checks `stopped_at == chain.current_state(...)` and that the final event's `reason_code` equals the record's. Missing source: the developer ruled R43-02 "Accept, 3 tests (Recommended)" (43-RULINGS-RESEARCH.md:31-44). The alternative "Mark SC3 clause unmet" was not chosen. The three tests: (i) `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` takes 4 plants through `run()`. Each seals SEALED with 21 rows, every row has a non-null named condition, and no row is PASS or FAIL. Under real authority each row reads `UNSUPPORTED`/`EVALUATOR_NOT_INVOKED` (the masking). (ii) `tests/test_run_service_terminal.py::test_a_missing_source_is_copied_untouched_from_a_stand_in_artifact` shows the named EVIDENCE_* conditions copied untouched. (iii) `::test_a_dropped_supplied_class_fails_with_its_demo3_cause` gives FAILED with `FIXTURE_MANIFEST_UNUSABLE`. The sources file ran `9 passed in 2.99s`. |
> | 4 | A completed run's sealed package replays byte for byte from its manifest, compared against a golden. No terminal record contains a score or compliance field (planted-field control). | VERIFIED | `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`: the package equals `docs/demo3/FIXTURE_RUN_PACKAGE.json` and the terminal record equals `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `replay(...) == ()`, and the store is unchanged by replay. `::test_the_terminal_golden_is_independently_consistent` and `::test_replay_reports_each_planted_difference` also pass. Planted field: `tests/test_run_service_terminal.py::test_a_planted_score_field_is_rejected` rejects `score` at the root and `compliance_percent` on a row (`TERMINAL_FIELDS_MISMATCH`), and a planted `score` property in the schema trips the reserved-name shape check. The goldens are byte-identical (table below). The replay file ran `11 passed in 17.27s`. |
> | 5 | The one `-m` command emits JSON. A gate proves its module closure imports no network module and reads no environment variable. `git diff --quiet -- pyproject.toml` exits 0. | VERIFIED | `main()` is at `run_service_entry.py:969` and the single `__main__` guard at `:1017`. `tests/test_run_service_command.py::test_the_command_is_the_one_m_command_of_the_service` shows only `run_service_entry.py` has a guard. `::test_every_command_outcome_prints_one_json_envelope` covers stdout JSON for every outcome. `tests/test_run_service_entry_gates.py::test_the_entry_closure_reaches_no_process_and_no_network` runs the network sweep with a planted `subprocess` control. `::test_the_entry_closure_reads_no_environment_variable` checks a 16-module closure and `environment_variable_reads == []`, with planted controls in `::test_the_env_read_gate_fires_on_planted_modules`. At run time, `tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time` records zero `os.environ` reads under R43-14's hand-written parser, and `::test_the_entry_closure_holds_no_argument_parser_library` also passes. `git diff --quiet -- pyproject.toml` gave exit 0, and `git diff --quiet 58d4584a0f~1 HEAD -- pyproject.toml` gave exit 0 over the whole phase range. The command file ran `15 passed in 8.94s`. |
>
> **Score:** 5/5.
>
> **Goal clause "ruled by the developer".** D43-01..D43-17 were selected at the orchestrator's own
> AskUserQuestion on 2026-10-20 (43-CONTEXT.md, 43-DISCUSSION-LOG.md). That set includes the state
> and accounting vocabulary (D43-06/07), the field list (D43-14), the module names (D43-15) and the
> exit table (D43-17). R43-01..R43-13 are in 43-RULINGS-RESEARCH.md, R43-14 in 43-RULINGS-COMMAND.md,
> and R43-15..R43-31 in 43-RULINGS-REVIEW.md, which has 17 verbatim Selection lines. Only the
> developer's verbatim selections in these files count as rulings. Agent-authored text in plans,
> SUMMARYs or reviews is not a ruling, and I treat none of it as one. Where a selection contradicted
> itself (R43-21, R43-27), the orchestrator asked again (R43-23, R43-28) and did not infer. The one
> `checkpoint:human-action` task (43-12 Task 1) is satisfied by R43-24. The plan 43-10 Task 1 gate
> is satisfied by R43-19, committed at `fca6528dac`. The phase directory has no uncommitted change.
**End of quote SC-43.**

### Phase 44

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 99 (quote SC-44):**
> | # | Criterion (ROADMAP.md, Phase 44) | Status | Evidence |
> |---|---|---|---|
> | 1 | A named test changes each bound field in turn and shows a different identity. It shows the same identity across two submissions at different times. A planted volatile field in the identity makes it fail. | VERIFIED (regression check: no src change touches identity) | `tests/test_run_service_identity.py::test_each_bound_field_changes_the_identity_end_to_end` changes all six `REQUEST_FIELDS` and the EMS commit, one at a time. It asserts the changed set equals `REQUEST_FIELDS`, gets 7 distinct run ids, and shows that reordering `control_ids` does not move the id. `::test_the_identity_is_the_same_across_two_submissions_at_different_times` runs `run()` at `12:00:00Z` and `12:00:07Z` into fresh stores and gets the same run id, byte-identical manifests, and manifest sha256 `570ccc19...0687`. Planted negative control: `::test_the_production_identity_is_load_bearing_end_to_end` (added under R44-35) plants `submitted_at_utc` into the production `request_contract.identity_of`. The two end-to-end run ids and manifests then split, and they return to the baseline once restored. `::test_a_planted_volatile_identity_member_is_detected` shows `identity_stable_across` turning False. Wiring: `run_id_for` hashes `identity_of` (`run_service_request.py:277-302`), and `_existing_run` computes the id through it (`run_service_entry.py:976`). The only src change since the previous report is in `run_service_entry.py` (+50/-4, `git diff 28a7a7a44c HEAD -- src`): the new `_finishable_beside_stray_package`, its call in the FINISH_SEAL branch and docstring text. None of it touches identity. GR44-05 is accepted as known (below). |
> | 2 | A duplicate request returns the existing record. A named test shows the store is byte-identical before and after it, with no second consumption. | VERIFIED (regression check) | `tests/test_run_service_duplicate.py::test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing` covers SEALED, BLOCKED and FAILED runs. It checks every file's bytes and `st_mtime_ns` before and after, and it checks `store._publish_exclusive` is never called, zero `_acquire_document` and zero `_fixture_manifest` calls, one ledger file (none for BLOCKED), one run directory and no journal. `::test_a_duplicate_of_a_sealed_run_returns_the_existing_record` pins `RUN_EXISTS` with the stored terminal sha256 `f92ab076...` and package sha256 `94826fc0...`. `::test_a_duplicate_of_a_blocked_or_failed_run_returns_its_original_exit` gives 30 and 31 (D44-07). D44-08: `::test_a_duplicate_of_a_tampered_run_is_refused_with_exit_33` plants into the chain, seal, package and manifest. Each gives `STORE_LOG_NOT_INTACT`, exit 33, with no publish. Negative control: `::test_the_duplicate_check_is_load_bearing` disarms `_existing_run`, which gives `STORE_RECORD_EXISTS`. `::test_the_duplicate_path_calls_no_store_writer` makes all five writers raise. Code: `_existing_run` `run_service_entry.py:931-1172`. The duplicate answer is `RETURN_DUPLICATE`/`REFUSE_NOT_INTACT` at `:990-1005`, before the FINISH_SEAL branch. It is decided on `seal_intact` (`_on_disk_state` `:718-725`), which still calls `_sealed_consistent` with the stored package, so the 44-23/44-24 helper cannot change a duplicate's answer. The helper is reached only under FINISH_SEAL, whose last state is not final (`run_service_recovery.py:121`, R5). |
> | 3 | A second consumption attempt, an expired authorization and a consumed authorization are each refused and leave the store byte-identical. A run blocked before consumption consumes nothing. A FAILED run's authorization is spent, and a further attempt is a new request with a new identity. | VERIFIED under the developer's scoped reading R44-03, with WR44-06 accepted (R44-32) | "Byte-identical" is read as R44-03 ruled it ("Scoped reading (Recommended)", 44-RULINGS-RESEARCH.md:57-70): `consumed/` and `runs/` are byte-identical with exactly one new journal entry, and the race loser leaves `consumed/` byte-identical and is sealed BLOCKED. `tests/test_run_service_single_use.py::test_an_expired_authorization_cannot_start_a_run` and `::test_a_consumed_authorization_cannot_start_a_run` (through `run` and through `main`, which reads the ledger itself, D44-03) each journal exactly one entry, with runs and ledger unchanged. `::test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical`: the run seals BLOCKED `SVC_RESUME_AUTHORIZATION_REFUSED`, cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`, exit 30, the ledger is unchanged, and a direct second `publish_consumption` is `STORE_RECORD_EXISTS`. Write-once ledger: `tests/test_run_service_ledger.py::test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it`. `::test_a_run_blocked_before_consumption_consumes_nothing` covers all 7 BLOCKED rows with no ledger and no CONSUMED event. `::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request`: the same request is RUN_EXISTS 31 with the store byte-identical, and a new authorization gives a new run id that seals. `::test_blocked_and_failed_are_final_for_their_request` also checks that no lifecycle transition leaves a final state. Ledger-race negative control: `tests/test_run_service_resume.py::test_the_race_loser_seal_is_load_bearing`. Code (HEAD line numbers): the ledger publish is at `run_service_entry.py:1219-1231`, the race branch at `:1232-1249` and CONSUMED at `:1250`. The new helper writes nothing; FINISH_SEAL appends only the final event and never publishes a ledger record. Accepted residual: WR44-06 (below; its security-record half, found missing at `277b95f747`, was added at `50a325bd96`). |
> | 4 | Resume before consumption re-verifies every manifest digest and refuses when one input is changed (planted drift control). Resume after consumption is refused. | VERIFIED (regression check: the RESUME and SEAL_FAILED_INTERRUPTED branches are unchanged by 44-23/44-24) | `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding` is parametrized over 10 bindings. Four are real drifts (request record, authorization record, Hayes commit, fixture corpus) and six are planted into `chain.manifest_for` (request digest, profile digest, EMS pin, control ids, target, commit). Each seals BLOCKED `SVC_RESUME_INPUT_CHANGED` with the binding upper-cased as cause, exit 30, with nothing consumed and zero acquisitions. `tests/test_run_service_recovery.py::test_the_drift_bindings_are_the_manifest_fields_less_kind_and_run_id` ties the binding list to the manifest fields. Planted drift control: `::test_the_drift_check_is_load_bearing` disarms `_resume_drift`, and the changed commit then seals SEALED. Authorization at resume (D44-11): `::test_resume_rechecks_the_authorization_at_the_resume_instant` and `::test_the_resume_authorization_check_is_load_bearing`. After consumption (D44-13, the ruled form of "refused"): `::test_resume_after_consumption_seals_failed_interrupted_without_acquiring` (CONSUMED, ACQUIRING and EVALUATING, exit 31, zero acquisitions and rebuilds, ledger unchanged) and `::test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first`. WR44-02 fix: `::test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing`. Code (HEAD): `_resume_drift` `:834`, the RESUME branch `:1035-1099`, post-consumption seal `:1162-1168`. GR44-03 is accepted as known (below). |
> | 5 | A table-driven crash matrix stops a run at every write boundary on a counting fixture transport. For each it asserts the on-disk residue and the next invocation's action. No row yields a second consumption or an accepted run without a terminal outcome. Removing one boundary from the matrix makes a completeness test fail. | **VERIFIED** under developer rulings R44-51, R44-53, R44-106, R44-108 and R44-110, with the R44-13/R44-108 named finding and the R44-120 accepted residual | See "SC5 in detail" below. In short, every seal path R44-51 and R44-53 named now has hand-written rows, a completeness test and a phantom-publish control. Rows 84-85, which R44-56 pinned as not met, are fixed in src: they end FAILED, exit 31, with their final event. Their one remaining finding is row 86's `TERMINAL_PACKAGE_PRESENCE_MISMATCH`, exempted through `R44_106_FINISHED_ROWS` exactly as R44-108 ruled. R44-108: "SC5 counts as met for rows 84-85 with this named finding once 44-23 is verified". This report is that verification. |
**End of quote SC-44.**

### Phase 45

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at d400aedebd line 24 (quote SC-45):**
> ## Observable truths (ROADMAP success criteria)
>
> | # | Truth | Status | Evidence |
> |---|-------|--------|----------|
> | SC1 | Stage 1 reads and retains via the fetch seam; transport allowlist byte-unchanged | VERIFIED | `src/hayes_verify/demo1b_github_transport.py` sha256 is `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`, the value pinned in `test_the_transport_is_byte_unchanged`. The driver `tests/run_service_retained_stage1.py` runs `make_fetch` with an injected `RecordedOpener`. Gates file passes. |
> | SC2 | Each stage-2 record is bound one-to-one to a retained response; a planted record with no retained response is refused | VERIFIED | `run_service_retained.verify_retained_set` has `RETAINED_RESPONSE_UNBOUND` (lines 546, 638, 645) and `_set_serves_a_record`. `acceptance_problem` and `package_binding_problem` refuse on digest inequality. Read in source: a missing binding is refused too. A fixture-only call whose fixture carries a retained alias raises `RETAINED_OUTER_RECORD_ABSENT` (entry 351-368). `package_binding_problem` returns `RETAINED_OUTER_RECORD_ABSENT` or `RETAINED_SET_BINDING_DIFFERS` when `directory` is None or the digest differs. In `replay`, a FAILED retained run over any other set (or a set given for a null binding) gives `REPLAY_CORPUS_MISMATCH` (entry 1849-1851, before the reason-class branches, so every FAILED class is covered). |
> | SC3 | The manifest records true origin and the retained-set digest; a test fails if the inner document is emitted without the outer record | VERIFIED, with disclosed residue | `retained_set_sha256` is the thirteenth manifest field (null or 64-hex, one predicate, closed schema, drift binding). `_seal` refuses a SEALED package without the matching outer record (`test_run_service_retained_seal.py`). Residue: CR45R3-W1 and CR45-W2 (below). |
> | SC4 | No network reachable in tests; no live-read mode; same code path below the opener seam; four unserved classes stay supplied artifacts | VERIFIED | `tests/test_run_service_retained_gates.py` has 12 tests, including: no network, the real request checks below the opener seam, flag set closed at 8, request schema without a mode, importer allowlist, and `test_the_four_unserved_classes_remain_supplied_artifacts`. That last test asserts origin `FIXTURE_SUPPLIED` with a null `artifact_id` and `body_sha256`. R45-03 disclosure: the `run_service_retained.py` docstring states the corpus is the Phase 30 synthetic one and that `RETAINED_GITHUB_RESPONSE` means "retained through the fetch seam", "never obtained from GitHub". It is repeated in the 45-03 and 45-04 summaries. No presentation of it as GitHub evidence found. |
> | SC5 | Six shards re-measured at one frozen commit in their own record; any over 3600 s reported as measured; record names the commit | VERIFIED | `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` has phase "45", `run_commit` 34b8330f96a5df1080113cbf3c800be84a617787, six shards, run order registered, `shards_at_or_over_ceiling: []`, maximum 1901.88 s (shard-6), 8586 collected, 13 failed ids all in the known set. `git diff --quiet 34b8330f96 HEAD -- src` holds. Since then only `tests/suite_estimates.json`, `tests/suite_shards.json` and the judge changed. Judge passes. |
**End of quote SC-45.**

## SHARD-05 record

The record is `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json`.

- FIG shard05_unsharded_collected: 8586 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json@1861d675a1 | locate: json:unsharded_collected | command: ./.venv/Scripts/python.exe -I -c "import json, subprocess; d = json.loads(subprocess.run(['git', 'cat-file', 'blob', '1861d675a1'], capture_output=True, check=True).stdout); print(d['unsharded_collected'])"
- FIG shard05_known_failed_ids: 13 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json@1861d675a1 | locate: json:len(known_failed_ids) | command: ./.venv/Scripts/python.exe -I -c "import json, subprocess; d = json.loads(subprocess.run(['git', 'cat-file', 'blob', '1861d675a1'], capture_output=True, check=True).stdout); print(len(d['known_failed_ids']))"
- FIG shard05_ceiling_seconds: 3600 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json@1861d675a1 | locate: json:ceiling_seconds | command: ./.venv/Scripts/python.exe -I -c "import json, subprocess; d = json.loads(subprocess.run(['git', 'cat-file', 'blob', '1861d675a1'], capture_output=True, check=True).stdout); print(d['ceiling_seconds'])"
- FIG shard05_run_commit: 34b8330f96a5df1080113cbf3c800be84a617787 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json@1861d675a1 | locate: json:runs[0].run_commit | command: ./.venv/Scripts/python.exe -I -c "import json, subprocess; d = json.loads(subprocess.run(['git', 'cat-file', 'blob', '1861d675a1'], capture_output=True, check=True).stdout); print(d['runs'][0]['run_commit'])"

The known failed ids of the record:

**Derived from .planning/suite-runtime/SUITE-MEASURE-PHASE-45.json at 1861d675a1 by json:known_failed_ids (derived KNOWN_FAILED_IDS):**
> tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
> tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
> tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected
> tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
> tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
> tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
> tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
> tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
> tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
> tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
> tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
> tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
> tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
**End of derived KNOWN_FAILED_IDS.**

The Phase 46 packet and gate files postdate this record and are not in its counts.

## Forks ruled in each phase

For each phase, the decision ids of its CONTEXT file are derived by code, and so are the headings of each of its RULINGS files. Each list names its source and its commit.

### Phase 40

The decision ids of `.planning/phases/40-six-shard-governed-suite/40-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-CONTEXT.md at 2435858b7c by regex_ids:\bD40-[0-9]{2}\b (derived FORKS-40-CONTEXT):**
> D40-01
> D40-02
> D40-03
> D40-04
> D40-05
> D40-06
> D40-07
> D40-08
> D40-09
> D40-10
> D40-11
> D40-12
> D40-13
> D40-14
> D40-15
> D40-16
**End of derived FORKS-40-CONTEXT.**

The number of RULINGS files under `.planning/phases/40-six-shard-governed-suite`:

- FIG rulings_files_phase_40: 6 | source: .planning/phases/40-six-shard-governed-suite@5ad6b3d1e4 | locate: glob:.planning/phases/40-six-shard-governed-suite/40-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', '5ad6b3d1e4'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/40-six-shard-governed-suite/' + x, '.planning/phases/40-six-shard-governed-suite/40-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-EXPECTED-IDS.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-EXPECTED-IDS.md at 757a02440d by regex:^(###? .*)$ (derived FORKS-40-RULINGS-EXPECTED-IDS):**
> ## Q1, header "Ids edit" (verbatim)
> ## Q2, header "Plan text" (verbatim)
> ## Q3, header "Signed list" (verbatim)
> ## Q4, header "Bound test" (verbatim)
> ## Q5, header "Pass dir" (verbatim)
> ## Q6, header "Measured" (verbatim)
**End of derived FORKS-40-RULINGS-EXPECTED-IDS.**

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-ACCEPT.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-ACCEPT.md at 718493270f by regex:^(###? .*)$ (derived FORKS-40-RULINGS-PASS1-ACCEPT):**
> ## Developer statement (typed, verbatim)
> ## Q1, header "Keep awake" (verbatim)
> ## The run, as measured (orchestrator's record; outputs outside the repository)
> ## Q2, header "Shard-2" (verbatim)
> ## Q3, header "Pass 1" (verbatim)
> ## What it routes to (orchestrator's reading; the selections above are the authority)
> ## Addendum, 2026-10-16 (after 6997bfda85)
> ### Q4, header "40-08" (verbatim)
> ## Addendum 2, 2026-10-16 (after c3c752ecc7)
> ### Q5, header "Input fix" (verbatim)
> ## Addendum 3, 2026-10-16 (after 7bfb0c6aa1)
> ### Q6, header "DEMO-0 ids" (verbatim)
**End of derived FORKS-40-RULINGS-PASS1-ACCEPT.**

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-FIFTH.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-FIFTH.md at cb5d4d3171 by regex:^(###? .*)$ (derived FORKS-40-RULINGS-PASS1-FIFTH):**
> ## The conditions (one call, three questions), asked 2026-10-16 ~23:57 local
> ### Q "Keep awake" (verbatim)
> ### Q "EMS state" (verbatim)
> ### Q "Over 3600 s" (verbatim)
> ## Q "Launch", asked 2026-10-17 (verbatim)
> ## The run, as measured (orchestrator's record; outputs outside the repository)
**End of derived FORKS-40-RULINGS-PASS1-FIFTH.**

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-VOID-3.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-VOID-3.md at 4b00c52599 by regex:^(###? .*)$ (derived FORKS-40-RULINGS-PASS1-VOID-3):**
> ## The run, as measured (orchestrator's record; outputs outside the repository)
> ## Orchestrator's readings (not rulings)
> ## Q1, header "Pass 1" (verbatim)
> ## Q2, header "Shard-6" (verbatim)
> ## Developer statements (typed, verbatim)
> ## Q3, header "Shard-2" (verbatim)
> ## Q4, header "Pass 1" (verbatim)
> ## What it routes to (orchestrator's reading; the selections above are the authority)
> ## Addendum, 2026-10-15 (after 6af8f8a908)
**End of derived FORKS-40-RULINGS-PASS1-VOID-3.**

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-VOID.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-PASS1-VOID.md at baf21f3438 by regex:^(###? .*)$ (derived FORKS-40-RULINGS-PASS1-VOID):**
> ## The stop, as found (orchestrator's record; outputs outside the repository)
> ## Call 1
> ### Q1, header "UTF-8 read" (verbatim)
> ### Q2, header "Restart" (verbatim)
> ## Call 2
> ### Q3, header "Fix place" (verbatim)
> ## What it routes to (orchestrator's reading; the selections above are the authority)
**End of derived FORKS-40-RULINGS-PASS1-VOID.**

The headings of `.planning/phases/40-six-shard-governed-suite/40-RULINGS-REVIEW-R4.md`, in order:

**Derived from .planning/phases/40-six-shard-governed-suite/40-RULINGS-REVIEW-R4.md at ddd2617d09 by regex:^(###? .*)$ (derived FORKS-40-RULINGS-REVIEW-R4):**
> ## Call 1
> ### Q1, header "Fix scope" (verbatim)
> ### Q2, header "Skip hole" (verbatim)
> ### Q3, header "Record input" (verbatim)
> ## Call 2
> ### Q4, header "Skip rule" (verbatim)
> ## What it routes to (orchestrator's reading; the selections above are the authority)
**End of derived FORKS-40-RULINGS-REVIEW-R4.**

### Phase 41

The decision ids of `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/41-run-request-contract-pure-lifecycle-core/41-CONTEXT.md at 03ebc488c1 by regex_ids:\bD41-[0-9]{2}\b (derived FORKS-41-CONTEXT):**
> D41-01
> D41-02
> D41-03
> D41-04
> D41-05
> D41-06
> D41-07
> D41-08
> D41-09
> D41-10
> D41-11
> D41-12
> D41-13
> D41-14
> D41-15
**End of derived FORKS-41-CONTEXT.**

The number of RULINGS files under `.planning/phases/41-run-request-contract-pure-lifecycle-core`:

- FIG rulings_files_phase_41: 1 | source: .planning/phases/41-run-request-contract-pure-lifecycle-core@d64d00c9ff | locate: glob:.planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', 'd64d00c9ff'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/41-run-request-contract-pure-lifecycle-core/' + x, '.planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-WR.md`, in order:

**Derived from .planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-WR.md at 75f4be5660 by regex:^(###? .*)$ (derived FORKS-41-RULINGS-WR):**
> ## WR41-01, header "WR41-01" (verbatim)
> ## WR41-02, header "WR41-02" (verbatim)
> ## WR41-03, header "WR41-03" (verbatim)
> ## WR41-04, header "WR41-04" (verbatim)
> ## Not covered by these rulings
**End of derived FORKS-41-RULINGS-WR.**

### Phase 42

The decision ids of `.planning/phases/42-run-store-persistent-lifecycle/42-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-CONTEXT.md at 832bb2c3ee by regex_ids:\bD42-[0-9]{2}\b (derived FORKS-42-CONTEXT):**
> D42-01
> D42-02
> D42-03
> D42-04
> D42-05
> D42-06
> D42-07
> D42-08
> D42-09
> D42-10
> D42-11
> D42-12
> D42-13
> D42-14
> D42-15
> D42-16
> D42-17
> D42-18
> D42-19
> D42-20
**End of derived FORKS-42-CONTEXT.**

The number of RULINGS files under `.planning/phases/42-run-store-persistent-lifecycle`:

- FIG rulings_files_phase_42: 8 | source: .planning/phases/42-run-store-persistent-lifecycle@3f4f20d4dd | locate: glob:.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', '3f4f20d4dd'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/42-run-store-persistent-lifecycle/' + x, '.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-RESEARCH.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-RESEARCH.md at 36986a6070 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-RESEARCH):**
> ## R42-01, header "OQ1 unlink" (verbatim)
> ## R42-02, header "OQ2 clock" (verbatim)
> ## R42-03, header "OQ3 auth id" (verbatim)
> ## R42-04, header "Chain tail" (verbatim)
> ## R42-05, header "OQ4 roots" (verbatim)
> ## R42-06, header "Under-link" (verbatim)
**End of derived FORKS-42-RULINGS-RESEARCH.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-2.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-2.md at 5cf9b523f4 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW-2):**
> ## Q1, header "R2-WR42-02" (verbatim)
> ## Q2, header "R2-WR42-01" (verbatim)
> ## Q3, header "R2-WR42-03" (verbatim)
> ## Q4, header "R2-WR42-04" (verbatim)
> ## Q5, header "Full suite" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW-2.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-3.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-3.md at c8c36fd5d2 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW-3):**
> ## Q1, header "R3 rename" (verbatim)
> ## Q2, header "R3 lookups" (verbatim)
> ## Q3, header "R3 public" (verbatim)
> ## Q4, header "Q2 clarify" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW-3.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-4.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-4.md at b4464ba5b2 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW-4):**
> ## Q1, header "R4 strategy" (verbatim)
> ## Q2, header "R4 clarify" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW-4.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-5.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-5.md at ca3d1cc678 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW-5):**
> ## Q1, header "R5 os forms" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW-5.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-6.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-6.md at 5435ec21d4 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW-6):**
> ## Q1, header "R6 warnings" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW-6.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW.md at d9477954a1 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-REVIEW):**
> ## Q1, header "CR42-01" (verbatim)
> ## Q2, header "CR42-02" (verbatim)
> ## Q3, header "Warnings" (verbatim, multi-select)
> ## Q4, header "WR42-05 code" (verbatim)
**End of derived FORKS-42-RULINGS-REVIEW.**

The headings of `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md`, in order:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md at 9d56fa4811 by regex:^(###? .*)$ (derived FORKS-42-RULINGS-VERIFICATION):**
> ## Q1, header "SC3 residual" (verbatim)
> ## Q2, header "42-08 scope" (verbatim)
**End of derived FORKS-42-RULINGS-VERIFICATION.**

### Phase 43

The decision ids of `.planning/phases/43-terminal-records-the-run-entry/43-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/43-terminal-records-the-run-entry/43-CONTEXT.md at a026fca846 by regex_ids:\bD43-[0-9]{2}\b (derived FORKS-43-CONTEXT):**
> D43-01
> D43-02
> D43-03
> D43-04
> D43-05
> D43-06
> D43-07
> D43-08
> D43-09
> D43-10
> D43-11
> D43-12
> D43-13
> D43-14
> D43-15
> D43-16
> D43-17
**End of derived FORKS-43-CONTEXT.**

The number of RULINGS files under `.planning/phases/43-terminal-records-the-run-entry`:

- FIG rulings_files_phase_43: 3 | source: .planning/phases/43-terminal-records-the-run-entry@b883e07568 | locate: glob:.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', 'b883e07568'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/43-terminal-records-the-run-entry/' + x, '.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-COMMAND.md`, in order:

**Derived from .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-COMMAND.md at fbcaa08192 by regex:^(###? .*)$ (derived FORKS-43-RULINGS-COMMAND):**
> ## R43-14, header "Arg parser" (verbatim)
**End of derived FORKS-43-RULINGS-COMMAND.**

The headings of `.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-RESEARCH.md`, in order:

**Derived from .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-RESEARCH.md at 0a773690c4 by regex:^(###? .*)$ (derived FORKS-43-RULINGS-RESEARCH):**
> ## R43-01, header "OQ-1 store" (verbatim)
> ## R43-02, header "OQ-2 TERM-03" (verbatim)
> ## R43-03, header "OQ-4 fixture" (verbatim)
> ## R43-04, header "OQ-5 raise" (verbatim)
> ## R43-05, header "OQ-3 anchor" (verbatim)
> ## R43-06, header "OQ-6 envelope" (verbatim)
> ## R43-07, header "OQ-7/8 args" (verbatim)
> ## R43-08, header "OQ-9 eval" (verbatim)
> ## R43-09, header "OQ-10 golden" (verbatim)
> ## R43-10, header "OQ-11 target" (verbatim)
> ## R43-11, header "OQ-12 SC1" (verbatim)
> ## R43-12, header "OQ-14 replay" (verbatim)
> ## R43-13, header "OQ-13 text" (verbatim)
> ## Not covered
**End of derived FORKS-43-RULINGS-RESEARCH.**

The headings of `.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md`, in order:

**Derived from .planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md at ae2b13f594 by regex:^(###? .*)$ (derived FORKS-43-RULINGS-REVIEW):**
> ## R43-15, header "CR43-01" (verbatim)
> ## R43-16, header "Warnings" (verbatim, multi-select)
> ## R43-17, header "CR43-05" (verbatim)
> ## R43-18, header "CR43-02" (verbatim)
> ## Not ruled
> ## R43-19, header "CR43-05 how" (verbatim)
> ## R43-20, header "FAILED pkg" (verbatim)
> ## R43-21, header "GC43 gaps" (verbatim, multi-select; superseded in part by R43-23)
> ## R43-22, header "WR-01 how" (verbatim)
> ## R43-23, header "GC43 gaps" (verbatim)
> ## Not ruled (R43-21..R43-23)
> ## R43-24, header "WR-01 code" (verbatim)
> ## R43-25, header "GC43B-WR-01" (verbatim)
> ## R43-26, header "GC43B-WR-02" (verbatim)
> ## R43-27, header "GC43B Info" (verbatim, multi-select; superseded by R43-28)
> ## R43-28, header "GC43B Info" (verbatim)
> ## Not ruled (R43-25..R43-28)
> ## R43-29, header "43-13 legs" (verbatim)
> ## R43-30, header "GC43C-WR-01" (verbatim)
> ## R43-31, header "GC43C Info" (verbatim, multi-select)
> ## Not ruled (R43-30..R43-31)
> ## R43-32, header "Full suite" (verbatim)
> ## R43-33, header "GC43D Info" (verbatim)
> ## Not ruled (R43-32..R43-33)
**End of derived FORKS-43-RULINGS-REVIEW.**

### Phase 44

The decision ids of `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-CONTEXT.md at c38f07b71a by regex_ids:\bD44-[0-9]{2}\b (derived FORKS-44-CONTEXT):**
> D44-01
> D44-02
> D44-03
> D44-04
> D44-05
> D44-06
> D44-07
> D44-08
> D44-09
> D44-10
> D44-11
> D44-12
> D44-13
> D44-14
> D44-15
> D44-16
> D44-17
> D44-18
> D44-19
**End of derived FORKS-44-CONTEXT.**

The number of RULINGS files under `.planning/phases/44-idempotency-single-use-resume-crash-matrix`:

- FIG rulings_files_phase_44: 4 | source: .planning/phases/44-idempotency-single-use-resume-crash-matrix@2d9b6d3073 | locate: glob:.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', '2d9b6d3073'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/44-idempotency-single-use-resume-crash-matrix/' + x, '.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-EXECUTE.md`, in order:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-EXECUTE.md at eaaae5b524 by regex:^(###? .*)$ (derived FORKS-44-RULINGS-EXECUTE):**
> ## R44-15, header "DS-8 grep" (verbatim)
> ## R44-16, header "DS-9 id len" (verbatim)
> ## R44-17, header "DS-10 guard" (verbatim)
> ## R44-18, header "DS-11 rules" (verbatim)
> ## R44-19, header "DS-12 diff" (verbatim)
> ## R44-20, header "DS-13 est" (verbatim)
> ## R44-21, header "DS-14 grep" (verbatim)
> ## R44-22, header "DS-15 sleep" (verbatim)
> ## R44-23, header "DS-16 gate b" (verbatim)
> ## R44-24, header "DS-16 rerun" (verbatim)
**End of derived FORKS-44-RULINGS-EXECUTE.**

The headings of `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-PLAN.md`, in order:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-PLAN.md at 9908a77e62 by regex:^(###? .*)$ (derived FORKS-44-RULINGS-PLAN):**
> ## R44-11, header "DS-4 causes" (verbatim)
> ## R44-12, header "DS-5 legacy" (verbatim)
> ## R44-13, header "DS-6 stray" (verbatim)
> ## R44-14, header "DS-7 order" (verbatim)
**End of derived FORKS-44-RULINGS-PLAN.**

The headings of `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-RESEARCH.md`, in order:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-RESEARCH.md at be29c1c9aa by regex:^(###? .*)$ (derived FORKS-44-RULINGS-RESEARCH):**
> ## R44-01, header "DS-1 a-d" (verbatim)
> ## R44-02, header "DS-1e" (verbatim)
> ## R44-03, header "DS-2 SC3" (verbatim)
> ## R44-04, header "DS-3 codes" (verbatim)
> ## R44-05, header "OQ-1 acquire" (verbatim)
> ## R44-06, header "OQ-3 race" (verbatim)
> ## R44-07, header "OQ-6 journal" (verbatim)
> ## R44-08, header "OQ-7 legacy" (verbatim)
> ## R44-09, header "OQ-4 order" (verbatim)
> ## R44-10, header "OQ-8 main" (verbatim)
**End of derived FORKS-44-RULINGS-RESEARCH.**

The headings of `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md`, in order:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 944f3b1394 by regex:^(###? .*)$ (derived FORKS-44-RULINGS-REVIEW):**
> ## R44-25, header "CR44 close" (verbatim)
> ## R44-26, header "DS-17 token" (verbatim)
> ## R44-27, header "WR44-01" (verbatim)
> ## R44-28, header "WR44-02" (verbatim)
> ## R44-29, header "WR44-03" (verbatim)
> ## R44-30, header "WR44-04" (verbatim)
> ## R44-31, header "WR44-05" (verbatim)
> ## R44-32, header "WR44-06" (verbatim)
> ## R44-33, header "WR44-07" (verbatim)
> ## R44-34, header "WR44-08" (verbatim)
> ## R44-35, header "WR44-09" (verbatim)
> ## R44-36, header "GC44-01" (verbatim)
> ## R44-37, header "IN44-01" (verbatim)
> ## R44-38, header "IN44-02" (verbatim)
> ## R44-39, header "IN44-03" (verbatim)
> ## R44-40, header "IN44-04..06" (verbatim)
> ## R44-41, header "GC44-02" (verbatim)
> ## R44-42, header "GC44-03" (verbatim)
> ## Disposition table (derived from the selections above; adds nothing)
> ## R44-43, header "44-11 Q1" (verbatim)
> ## R44-44, header "44-11 Q2" (verbatim)
> ## R44-45, header "DS-18 pin" (verbatim)
> ## R44-46, header "Stale :10" (verbatim)
> ## R44-47, header "GR44-01" (verbatim)
> ## R44-48, header "GR44-02" (verbatim)
> ## R44-49, header "GR44 Info" (verbatim)
> ## R44-50, header "Full suite" (verbatim)
> ## R44-51, header "SC5 gap" (verbatim)
> ## R44-52, header "HR44 review" (verbatim)
> ## R44-53, header "Extra paths" (verbatim)
> ## R44-54, header "Full suite" (verbatim)
> ## R44-55, header "Security rec" (verbatim)
> ## R44-56, header "Rows 84-85" (verbatim)
> ## R44-57, header "JR44-01" (verbatim)
> ## R44-58, header "JR44 Warn" (verbatim)
> ## R44-59, header "JR44 Info" (verbatim)
> ## R44-60, header "Full suite" (verbatim)
> ## R44-61, header "KR44 Warn" (verbatim)
> ## R44-62, header "KR44 Info" (verbatim)
> ## R44-63, header "JR44-05 rows" (verbatim)
> ## R44-64, header "Full suite" (verbatim)
> ## R44-65, header "I-3 writes" (verbatim)
> ## R44-66, header "Rows 1-44" (verbatim)
> ## R44-67, header "Earlier runs" (verbatim)
> ## R44-68, header "LR44 Warn" (verbatim)
> ## R44-69, header "LR44 Info" (verbatim)
> ## R44-70, header "Rows 1-40" (verbatim)
> ## R44-71, header "Full suite" (verbatim)
> ## R44-72, header "LR44-01 edit" (verbatim)
> ## R44-73, header "Pre-next 1-62" (verbatim)
> ## R44-74, header "44-18 flavour" (verbatim)
> ## R44-75, header "MR44 Warn" (verbatim)
> ## R44-76, header "MR44-04" (verbatim)
> ## R44-77, header "MR44 Info" (verbatim)
> ## R44-78, header "Full suite" (verbatim)
> ## R44-79, header ":4980 glob" (verbatim)
> ## R44-80, header "MR44-05 idx" (verbatim)
> ## R44-81, header "Cross-module" (verbatim)
> ## R44-82, header "MR44-02 rest" (verbatim)
> ## R44-83, header "Grep count" (verbatim)
> ## R44-84, header "ruff format" (verbatim)
> ## R44-85, header "NR44-01" (verbatim)
> ## R44-86, header "NR44-02" (verbatim)
> ## R44-87, header "NR44-03" (verbatim)
> ## R44-88, header "NR44 Info" (verbatim)
> ## R44-89, header "Full suite" (verbatim)
> ## R44-90, header "NR44-02 edit" (verbatim)
> ## R44-91, header "NR44-03 text" (verbatim)
> ## R44-92, header "R44-85 read" (verbatim)
> ## R44-93, header "Estimates" (verbatim)
> ## R44-94, header "Line 8743" (verbatim)
> ## R44-95, developer message (verbatim)
> ## R44-96, header "PR44-01"
> ## R44-97, header "PR44-02"
> ## R44-98, header "PR44-03"
> ## R44-99, header "Full suite"
> ## R44-100, header "String args"
> ## R44-101, header "Z5 residual"
> ## R44-102, header "Frame sweep"
> ## R44-103, header "All-threads names"
> ## R44-104, header "QR44 Info"
> ## R44-105, header "Full suite"
> ## R44-106, header "Rows 84-85" (verbatim)
> ## R44-107, header "4 old rows" (verbatim)
> ## R44-108, header "U1 finding" (verbatim)
> ## R44-109, header "U2-U4 edits" (verbatim)
> ## R44-110, header "SR44-02" (verbatim)
> ## R44-111, header "src docs" (verbatim)
> ## R44-112, header "Stale text" (verbatim)
> ## Orchestrator selections under R44-95 (not developer rulings)
> ## R44-116, header "Test text" (verbatim)
> ## R44-117, header "src text" (verbatim)
> ## Orchestrator selections under R44-95 (not developer rulings)
> ## R44-120, header "UR44-03" (verbatim)
> ## R44-121, header "Info items" (verbatim)
**End of derived FORKS-44-RULINGS-REVIEW.**

### Phase 45

The decision ids of `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-CONTEXT.md`, distinct, in numeric order:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-CONTEXT.md at 502b71545d by regex_ids:\bD45-[0-9]{2}\b (derived FORKS-45-CONTEXT):**
> D45-01
> D45-02
> D45-03
> D45-04
> D45-05
> D45-06
> D45-07
> D45-08
> D45-09
> D45-10
> D45-11
> D45-12
**End of derived FORKS-45-CONTEXT.**

The number of RULINGS files under `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement`:

- FIG rulings_files_phase_45: 2 | source: .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement@b01ba0ea15 | locate: glob:.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-*.md | command: ./.venv/Scripts/python.exe -I -c "import fnmatch, subprocess; n = subprocess.run(['git', 'ls-tree', '-r', '--name-only', 'b01ba0ea15'], capture_output=True, check=True).stdout.decode().split(); print(sum(fnmatch.fnmatchcase('.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/' + x, '.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-*.md') for x in n))"

The headings of `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md`, in order:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 369b425c6b by regex:^(###? .*)$ (derived FORKS-45-RULINGS-EXECUTE):**
> ## R45-04, header "45-03 S15" (verbatim)
> ## R45-05 and R45-06 (one call, two questions), after the pre-freeze code review
> ### R45-05, header "CR45 gaps" (verbatim)
> ### R45-06, header "Warnings" (verbatim, multi-select)
> ## Orchestrator record after re-review 2 (no developer question asked; not a developer ruling)
> ## R45-07 and R45-08 (one call, two questions), on 45-VERIFICATION.md's two human items
> ### R45-07, header "CR45R3-W1" (verbatim)
> ### R45-08, header "Dirty tree" (verbatim)
**End of derived FORKS-45-RULINGS-EXECUTE.**

The headings of `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-PLAN.md`, in order:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-PLAN.md at 9fb73c4ac8 by regex:^(###? .*)$ (derived FORKS-45-RULINGS-PLAN):**
> ## R45-01, header "Research" (verbatim)
> ## R45-02, header "Autonomy" (verbatim)
> ## R45-03, header "D45-06" (verbatim)
**End of derived FORKS-45-RULINGS-PLAN.**

## Already ruled and not asked again

Each item below was given a disposition by the developer at the orchestrator's own question. It is quoted from its record and is not asked again; to reopen one, type its id under Other on DEBT_ALL.

CR45R3-W1, R45-07:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 1fd7dc40a7 line 144 (quote RULED-R45-07):**
> ### R45-07, header "CR45R3-W1" (verbatim)
>
> **Question:** Phase 45 verification scored 5/5 with no gaps but stays human_needed on two judgements.
> First, CR45R3-W1: the retained-alias check refuses every true alias spelling (case, ./, /, backslash,
> //, supplied), but not look-alike sources such as 'fixture: retained/', 'fixture:retained_/',
> 'fixture:re-tained/', a zero-width space, a Cyrillic 'а', or '%2F'. A fixture-only run over such a
> hand-edited manifest seals SEALED without an outer record. Its package is not byte-identical to the
> retained package, and nothing downstream reads those strings as retained. Fixing it now changes src
> after the SHARD-05 freeze, which voids the ~2.6 h measurement and forces a repeat. How should
> CR45R3-W1 be handled?
>
> **Options offered:**
> - "Carry as disclosed debt (Recommended)": Keep the measurement. List CR45R3-W1 in the Phase 46 review
>   packet as carried debt, with its reproduction. A later milestone can add an ASCII allowlist for
>   fixture sources.
> - "Fix now and re-measure": Gap plan 45-10 adds an ASCII allowlist (or equivalent) for fixture source
>   strings. Then 45-06's gate and 45-07's six shards are repeated at a new frozen commit (several hours).
>
> **Selected:** "Carry as disclosed debt (Recommended)"
**End of quote RULED-R45-07.**

SHARD-05, R45-08:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 1fd7dc40a7 line 164 (quote RULED-R45-08):**
> ### R45-08, header "Dirty tree" (verbatim)
>
> **Question:** Second: the six shards ran with four pre-session uncommitted edits in the working tree:
> tests/demo3_run_request_draft.py (your pending re-pin, imported by several demo3 tests) and three
> scripts/ Wave 2D files. The Phase 44 suite ran the same way. The record names commit 34b8330f96, and
> 45-07-SUMMARY discloses the four files, so 'the tree at the frozen commit' describes committed trees,
> not the exact executing tree. Do you accept the SHARD-05 record with that disclosure?
>
> **Options offered:**
> - "Accept with disclosure (Recommended)": Accept SUITE-MEASURE-PHASE-45.json as recorded. The disclosure
>   is carried into the Phase 46 review packet, as at Phase 44.
> - "Re-measure on a clean tree": You first commit or set aside your four edits yourself; agents may not
>   stash or reset here. Then the six shards are repeated.
>
> **Selected:** "Accept with disclosure (Recommended)"
>
> **Scope.** These two rulings resolve only the two human items in 45-VERIFICATION.md. Both the carried
> debt and the disclosure must appear in the Phase 46 review packet.
**End of quote RULED-R45-08.**

D45-06, R45-03:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-PLAN.md at ce9e35739c line 44 (quote RULED-R45-03):**
> ## R45-03, header "D45-06" (verbatim)
>
> The orchestrator checked the research finding before asking. The first line of
> `tests/fixtures/demo1b/transport/recorded_responses.json` is the `$comment` quoted in the question,
> and the file contains the repo id 999999999.
>
> **Question:** D45-06 chose "the existing real RiskMVP corpus"
> (tests/fixtures/demo1b/transport/recorded_responses.json) over option 2, "a labelled-synthetic corpus
> covering all five blob controls". Research found, and I checked, that this file is itself synthetic:
> its $comment reads "Synthetic recorded GitHub REST responses, authored for fixture use only (Phase 30).
> Never a live capture", and its repo id is 999999999. It still targets RiskMVP at 42aa, and nothing in
> it is fabricated in this phase. It serves only the README and ci.yml blobs (ci.yml can fill S033, S039
> and S042; S011 and S017 stay FIXTURE_SUPPLIED). How should Phase 45 proceed?
>
> **Options offered:**
> - "Keep corpus, disclose synthetic (Recommended)": use the file as-is, as D45-06 says. Every plan, the
>   retained-set index docs and the summary state that it is a Phase 30 synthetic corpus.
>   RETAINED_GITHUB_RESPONSE is defined as "retained through the transport fetch seam", never "came from
>   GitHub". No other D45 decision changes.
> - "Switch to option 2": author a new labelled-synthetic corpus that covers all five blob controls (011,
>   017, 033, 039, 042). This adds a fixture-authoring plan and replaces the D45-06 ruling.
> - "Stop and re-discuss": pause planning and reopen D45-06 in /gsd-discuss-phase 45.
>
> **Selected:** "Keep corpus, disclose synthetic (Recommended)"
>
> **Effect.** D45-06 stands as ruled, with its premise corrected: the corpus is synthetic, from Phase 30.
> Its "no recording is fabricated" holds, because no recording is authored in Phase 45. Every Phase 45
> plan and summary that names the corpus must say that it is synthetic. RETAINED_GITHUB_RESPONSE means
> "retained through the transport fetch seam". No Phase 45 text may present it as evidence obtained from
> GitHub.
**End of quote RULED-R45-03.**

CR45-C1, CR45-C2, CR45-W1, CR45-W3, CR45-W4, CR45-W5, R45-05, R45-06:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 870ed5d4cd line 64 (quote RULED-R45-05-06):**
> ### R45-05, header "CR45 gaps" (verbatim)
>
> **Question:** Code review before the SHARD-05 freeze found 2 Criticals, and I reproduced both
> independently. CR45-C1: a fixture-only run whose --fixture-dir points at a retained set's materialised/
> directory seals the retained package with retained_set_sha256 null and no target check, so the inner
> document is emitted without its outer record (an SC3/D45-03 gap). CR45-C2: replay of a FAILED retained
> run compares only refusal codes. It returns () over a substituted, tampered set and REPLAY_STOP_DIFFERS
> over the bound set itself. Test 7 in tests/test_run_service_retained_recovery.py (written by 45-04)
> asserts that inverted behaviour. The standing rule says gap-close Criticals, but the C2 fix changes test
> 7's assertions, which is your call. How should the gap plan 45-08 run, before 45-06's freeze?
>
> **Options offered:**
> - "Fix C1+C2, flip test 7 (Recommended)": Gap plan 45-08 does three things. It refuses a fixture-only run
>   whose fixture carries fixture:retained/ aliases, both at acceptance and in stage 2. For a retained
>   FAILED replay it requires a set-digest match, otherwise REPLAY_CORPUS_MISMATCH, and binds the stored
>   cause_code. It changes test 7 to expect REPLAY_CORPUS_MISMATCH over the substituted set and () over the
>   bound set. It adds load-bearing legs and reuses only the 14 existing cause codes and existing
>   reason/finding codes; any new code or count is a stop.
> - "Fix C1 only, defer C2": Close C1 now. Carry C2 as disclosed debt into the Phase 46 review packet, and
>   leave test 7 as written.
> - "Stop for re-discussion": Pause Phase 45 before the freeze and discuss both findings.
>
> **Selected:** "Fix C1+C2, flip test 7 (Recommended)"
>
> ### R45-06, header "Warnings" (verbatim, multi-select)
>
> **Question:** Which of the review's Warnings should 45-08 also fix? All fixes are additive and reuse
> existing cause codes. CR45-W2 (package published before the seal check) stays carried, as threat
> T-45-31 already accepts it.
>
> **Options offered:**
> - "W3+W4 verify gaps (Recommended)": W3: a FIXTURE_SUPPLIED index entry's fixture_corpus_sha256 is never
>   checked (a forged f*64 passes). W4: a retained response's provenance status/error is never checked
>   (status 500 passes). Both are fail-opens in verification.
> - "W5 vacuous gate tests (Recommended)": Two *_is_load_bearing tests in
>   tests/test_run_service_retained_gates.py (:158, :459) assert only the stub's return value. Rewrite
>   their disarm legs to exercise the real gate.
> - "W1 acceptance TOCTOU (Recommended)": The target is checked on one read of the set and the digest is
>   bound from a second read. Check both on one verified view, and re-check the target in stage 2.
>
> **Selected:** "W3+W4 verify gaps (Recommended)", "W5 vacuous gate tests (Recommended)", "W1 acceptance
> TOCTOU (Recommended)"
**End of quote RULED-R45-05-06.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 870ed5d4cd line 107 (quote RULED-R45-06-SCOPE):**
> **Scope.** These rulings cover CR45-C1, CR45-C2 (including the test 7 assertion change), CR45-W1,
> CR45-W3, CR45-W4 and CR45-W5. CR45-W2 and CR45-W6 stay carried: W6 is closed by C1's natural-path test.
> CR45-I1..I5 are not ruled. A new reason, cause or finding code, any other count change, or any other
> assertion change is still a developer stop.
**End of quote RULED-R45-06-SCOPE.**

R45-04:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at b48341bb7b line 19 (quote RULED-R45-04):**
> ## R45-04, header "45-03 S15" (verbatim)
>
> **Question:** 45-03 stopped (S15) after its source commit b3ac4bc5e4. I reproduced 4 failures, all in
> tests/test_run_service_crash_matrix.py. Each comes from a pin that lists the run-service modules by
> name and has no entry for the new run_service_retained module (D45-09):
> (1) TRACKED_RUN_SERVICE_FILES lists 7 names; the listing on disk now has 8.
> (2) RUN_SERVICE_MODULE_NAMES (8) and its RUN_SERVICE_MODULES list: entry now binds run_service_retained.
> (3) RUN_SERVICE_REACH_NAMES (16).
> (4) RUN_SERVICE_IMPORT_CLOSURE (17); this matches the D45-09 MEASURED_CLOSURE 17->18 bump.
> The fix is additive and confined to that one file: add one name to each pin (7->8, 8->9, 16->17,
> 17->18) and import the module into RUN_SERVICE_MODULES. Docstrings that say "seven names" would change
> to "eight". No assertion is weakened, and no src file or other test changes. D45-09 lists the only
> permitted count bumps and these four are not among them, so this needs your ruling. How should Phase 45
> proceed?
>
> **Options offered:**
> - "Authorize the four additions (Recommended)": A continuation executor adds run_service_retained to the
>   four crash-matrix pins (7->8, 8->9, 16->17, 17->18) and to RUN_SERVICE_MODULES, in its own commit. It
>   then re-runs every test_run_service_*.py and the DEMO-0 check, and finishes 45-03. Recorded as R45-04.
>   Nothing else moves.
> - "Stop the phase": Leave b3ac4bc5e4 committed with the 4 crash-matrix tests red, and stop Phase 45 for
>   re-discussion of D45-09.
> - "Revert 45-02/45-03 source": Hand-revert the run_service_retained module and the entry wiring, and
>   replan with a design that adds no module the crash matrix counts. This would contradict D45-09's
>   one-new-module ruling.
>
> **Selected:** "Authorize the four additions (Recommended)"
>
> **Scope.** The ruling covers only the edits named in the question, all in
> `tests/test_run_service_crash_matrix.py`:
> - one `hayes_verify.run_service_retained` / `run_service_retained.py` entry in each of the four pins;
> - the module in `RUN_SERVICE_MODULES`;
> - the "seven names" docstring wording that those pins' tests carry.
>
> Any other count change, or any edit to another file to make these tests pass, is still a developer stop.
**End of quote RULED-R45-04.**

WR44-03, R44-29:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 307 (quote RULED-R44-29):**
> | 1 | **WR44-03.** VERIFY_PACKAGE_THEN_SEAL seals FAILED interrupted beside a package that may be valid when today's inputs fail to rebuild it. This contradicts D44-14's literal text, and per R44-13 every later duplicate then answers 33. R44-43 widened it to any uncoded `Exception` on that path. Rows 84-85's finished run (R44-106) and the RAISED shape (R44-110) carry the same presence-mismatch finding. | Tech debt. **Deferred by the developer's ruling R44-29** "Defer to tech debt (Recommended)". It needs a design ruling on D44-14/R44-13 first. No later v6.0 phase names it. This is a deferral, not a pass. | 44-RULINGS-REVIEW.md R44-29. The current behaviour is pinned by `test_a_durable_package_that_does_not_rebuild_seals_failed`, `test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact` and `test_an_uncoded_rebuild_error_is_sealed_not_raised` (all in `tests/test_run_service_resume.py`). 44-SECURITY.md T-44-45d / AR-45d (a deferral, not an acceptance). |
**End of quote RULED-R44-29.**

WR44-06, R44-32:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 334 (quote RULED-R44-32):**
> - **WR44-06: accepted with rationale (R44-32 "Accept with rationale (Recommended)").** R44-32 asked
>   for a threat row with disposition accept, citing R44-08. It is recorded here:
>
>   | Threat ID | Category | Component | Disposition | Rationale |
>   |---|---|---|---|---|
>   | WR44-06 (R44-32) | Elevation | An authorization consumed before Phase 44 has a CONSUMED event but no ledger record. `read_consumed_ids` reads only `consumed/`, so a *different* request naming that id can pass stage 3, win `publish_consumption` and consume it a second time. | accept | R44-08 "Seal FAILED interrupted (Recommended)": no retroactive ledger record is ever written. `LEDGER_LIMITATION` (kept byte-unchanged under R44-02) discloses it on the legacy record. Resuming or back-filling the legacy run itself is T-44-19, mitigated by `test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record`. |
>
>   R44-32 also names the phase's security record. Previously: "No `44-SECURITY.md` exists yet, so
>   that half is still to be written." **Status at HEAD:** 44-SECURITY.md now exists (R44-55), but it
>   still contains no WR44-06 / R44-32 row. That half is still unwritten. This is the gap.
>   **Closed at `50a325bd96`:** 44-SECURITY.md now carries register row `R44-32-WR44-06`
>   (accept, `:400`), Accepted Risks Log entry `AR-WR44-06` (`:429`, citing R44-32 with rationale
>   R44-08, and R44-55) and an audit-trail row (`:491`); frontmatter 255/255/0. This was an
>   orchestrator correction of the record, not a new ruling.
**End of quote RULED-R44-32.**

R44-13, R44-108, R44-120, UR44-03, R44-82, R44-88, R44-110, R44-121, UR44-01, UR44-02, UR44-04, UR44-05, UR44-06, R44-106, GR44-03, GR44-04, GR44-05, GR44-06, R44-49, IN44-02, IN44-03, GC44-02, GC44-03, R44-38, R44-39, R44-41, R44-42, IN44-04, IN44-05, IN44-06, R44-40, R44-02, R44-14, D44-16:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 348 (quote RULED-R44-LIST):**
> - **R44-13 ("DS-6 stray"), extended in effect by R44-108 ("Exempt like row 86 (Recommended)").**
>   The presence-mismatch finding on rows 84, 85 and 86, with exit 33 on their duplicates. It is
>   exempted only through `R44_13_RULED_ROWS = (86,)` and `R44_106_FINISHED_ROWS = (84, 85)`, which
>   are pinned by T4.
> - **R44-120 ("Accept as residual (Recommended)").** The FAILED `SVC_PACKAGE_PUBLISH_REFUSED` record
>   beside a pre-existing package, crashed before its final event, stays exit 33 forever. It is
>   reachable only by store tampering or a foreign writer (SC5 item 4). No test pins it. 44-SECURITY.md
>   R44-120-UR44-03 / AR-R44-120 records it.
> - **R44-82 ("Accept as residual").** The open-ended dynamic-resolution class left after 44-20's
>   MR44-02 fix (pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes, and strings built
>   other than by `+` of literals) can still reach builtins or `_seal` from another module without a
>   static rule catching it. 44-SECURITY.md T-44-96c / AR-96c.
> - **R44-88 ("Pre-flight; accept -05").** NR44-05: the HEAD-blob test hard-codes SHA-1, so a SHA-256
>   repository would read every file as drifted. The pre-flight ran before FS3 (`1 passed in 0.41s`;
>   `git diff --quiet -- src` 0). 44-SECURITY.md T-44-116 / AR-116.
> - **R44-110 ("Widen in gap plan 44-24 (Recommended)").** Its question stated the RAISED residue's
>   fault-only reachability: no crash-matrix row reaches it, and only an in-memory fault after the
>   package publish does. Recording that reachability as accepted (T-44-136) and keeping T5 is R44-118,
>   an orchestrator selection.
> - **R44-121 ("Accept all; record only (Recommended)").** UR44-01, UR44-02, UR44-04, UR44-05 and
>   UR44-06 are accepted as recorded in 44-REVIEW-GAPCLOSURE-12.md. They include two src docstring
>   inaccuracies:
>   - `:960-961` says "a FAILED record", but only two reasons are accepted;
>   - `:802-806` says "byte for byte the uncrashed seal", which is untrue for the R11 shape and the
>     pre-publish RAISED shape.
>
>   UR44-07 and SR44-07 went to the secure-phase, which records them closed.
> - **Helper limits, disclosed in its own docstring (`:802-804`) and accepted with R44-106/R44-110's
>   design.** The helper "cannot tell the VERIFY arm's FAILED-interrupted record from the identical
>   record SEAL_FAILED_INTERRUPTED (R11) publishes", and it "checks only that a package is stored,
>   never its bytes: any bytes at `package.json`, from any origin, pass". It also accepts an absent
>   ledger. Each of these can only end the run FAILED (fail-closed), never SEALED.
> - **GR44-03: accepted as known (R44-49 "Accept all four as known").** RESUME reads the fixture
>   digest twice. A read that succeeds the first time and fails the second permanently seals BLOCKED
>   `SVC_RESUME_INPUT_CHANGED` with cause `FIXTURE_CORPUS_SHA256`, not "unreadable". It is not a
>   fail-open.
> - **GR44-04: accepted as known (R44-49).** The old ledger-count "second consumption" checks are
>   vacuous: the ledger is keyed by authorization id, so its count is at most 1. They still make their
>   old claims (`row_problems`, the planted `("ledger", 2)`, and `test_no_row_yields_...` through
>   `max(ledger) == 1`). The real check is `test_each_row_dispatches_its_action_and_consumes_at_most_once`.
> - **GR44-05: accepted as known (R44-49).** The old wrapper-disarm identity test
>   (`test_the_volatile_member_detector_is_load_bearing`, still at `test_run_service_identity.py:157`)
>   and its "load-bearing" header bullet remain. It disarms a test-local helper.
> - **GR44-06: accepted as known (R44-49).** The crash-matrix module header does not describe the
>   44-12 additions, and it still calls 44-09 future work (now at `:19-21` of the header text, "What
>   this does not prove yet: ... are asserted row by row in plan 44-09"; re-read at HEAD).
> - **IN44-02** (R44-38), **IN44-03** (R44-39), **GC44-02** (R44-41) and **GC44-03** (R44-42) are
>   accepted with rationale.
> - **IN44-04, IN44-05 and IN44-06** are recorded as covered by R44-09, R44-02 and R44-11, per R44-40
>   "Record as ruled (Recommended)".
> - **R44-02, R44-14 and D44-16** (T-44-15, T-44-18 and T-44-16 respectively) are carried as
>   44-SECURITY.md records them.
**End of quote RULED-R44-LIST.**

WR41-01, WR41-02, WR41-03, WR41-04:

**Quoted verbatim from .planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-WR.md at c78276808f line 13 (quote RULED-WR41):**
> ## WR41-01, header "WR41-01" (verbatim)
>
> **Question:** WR41-01: check_profile_and_control_set (stage 2) is public, and called on its own it
> ignores authority_path. A full run via evaluate_request still refuses a wrong path at stage 1. How
> should this be ruled?
>
> **Selection (verbatim):** "Fix: stage 2 checks path (Recommended)"
>
> ## WR41-02, header "WR41-02" (verbatim)
>
> **Question:** WR41-02: the request identity is byte-exact, so `https://github.com/oscarmackjr-twg/RiskMVP`,
> `.../riskmvp` and `.../RiskMVP.git` get three different digests and run ids. Note that the real target
> is mixed-case (RiskMVP), so a lowercase-only rule would refuse it. How should this be ruled?
>
> **Selection (verbatim):** "Defer to Phase 44 (Recommended)"
>
> ## WR41-03, header "WR41-03" (verbatim)
>
> **Question:** WR41-03: in tests/test_run_service_authorization.py, HAND_STRICTER_THAN_SCHEMA declares
> only Feb 30 as a window value where the hand check is stricter than the schema. The reviewer found six
> more: a leap second, 24:00, second 61, year 0000, month 00 and day 91. None of them fails open. How
> should this be ruled?
>
> **Selection (verbatim):** "Declare all seven (Recommended)"
>
> ## WR41-04, header "WR41-04" (verbatim)
>
> **Question:** WR41-04: an authorization whose window is inverted (end before start) or zero-length is
> refused SVC_AUTHORIZATION_EXPIRED, not SVC_AUTHORIZATION_MALFORMED. It is refused either way, and a
> current test pins EXPIRED. How should this be ruled?
>
> **Selection (verbatim):** "Accept EXPIRED (Recommended)"
>
> ## Not covered by these rulings
>
> - The governed six-shard full suite: the developer's instruction "run the full test suite" is the
>   decision to run it (41-HUMAN-UAT.md item 2); its result is recorded separately when measured.
> - IN41-01..07 (Info): not asked, not ruled.
**End of quote RULED-WR41.**

T-42-52:

**Quoted verbatim from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md at 92b8338aa8 line 9 (quote RULED-42-VERIFICATION):**
> ## Q1, header "SC3 residual" (verbatim)
>
> **Question:** Phase 42 SC3: the full suite passed (7508/13/1, PROBLEMS 0) and every form your
> rulings named is caught. But the re-verification found seven delete/overwrite routes the AST gate
> misses, and I reproduced all seven (0 problems each; the os.remove control gives 3). They reach
> shutil, rmtree and FileIO through modules the store already imports:
> tempfile._shutil.copyfile/.move/.copy2 (direct, from-import, or getattr),
> tempfile.TemporaryDirectory._rmtree, and pathlib.io.FileIO / tempfile._io.FileIO opened 'w'. Three
> really mutate files in a scratch directory. No ruling or accept row covers them. How should they be
> handled?
>
> **Options offered:** "Allowlist, test-only (Recommended)" / "Plant the seven forms only" / "Accept
> with a threat row"
>
> **Selection (verbatim):** "Allowlist, test-only (Recommended)"
>
> Meaning of the selected option as offered: Give tempfile and pathlib the same attribute allowlist os
> already has (R3 Q1). Any attribute the store takes from them that isn't on the list fails, so the
> whole class is closed rather than these seven forms. Each of the seven gets a planted example, and
> there are no src changes. Then a focused review of that one plan, and Phase 42 closes on its phase
> files. The full suite isn't re-run; I'll ask about that separately if you want it.
**End of quote RULED-42-VERIFICATION.**

**Quoted verbatim from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md at 385fcbe3b5 line 31 (quote RULED-42-VERIFICATION-Q2):**
> ## Q2, header "42-08 scope" (verbatim)
>
> Asked after gsd-planner drafted 42-08 and raised O-1 and O-2. Before asking, the orchestrator
> reproduced all five O-2 forms over `_CLEAN_STORE` (0 problems each from `record_mutation_problems`)
> and confirmed each attribute chain exists at runtime (Python 3.12, the repository venv).
>
> **Question:** Gap plan 42-08 implements your allowlist ruling: tempfile is allowed only mkstemp and
> pathlib only Path, the seven forms each get a planted example, and there are no src changes. Two
> things your ruling's words don't decide. (O-1) Should a literal namespace or getattr key naming the
> module, like globals()['tempfile']._shutil..., also fail? R5 Q1 made the os keys fail. (O-2) The
> planner found five more delete/overwrite routes that still pass even with 42-08, and I reproduced
> all five (0 problems each): json.codecs.sys.modules['shutil'], re.enum.sys.modules['shutil'],
> tempfile.mkstemp.__globals__['_shutil'], Path.__init__.__globals__['io'].FileIO(p,'w'), and `import
> os as o` followed by globals()['o'].system(...). Each review round has found new forms of this kind,
> which an AST gate can't fully close against code written to evade it. How should 42-08 handle O-1
> and O-2?
>
> **Options offered:** "Plan + rule f; accept O-2 (Recommended)" / "Close O-2 too, test-only" / "Plan
> + rule f only" / "Plan without rule f; accept O-2"
>
> **Selection (verbatim):** "Plan + rule f; accept O-2 (Recommended)"
>
> Meaning of the selected option as offered: Run 42-08 as planned with rule f, so O-1's module keys
> fail. Extend the T-42-52 accept to the five O-2 forms and their kind: reaching a module through
> sys.modules, __globals__ or another dunder chain, and an aliased key. These need code deliberately
> written to evade the gate, and review is the guard for that, as T-42-52 already reasons. The accept
> row cites this ruling, and SC3(d) is then decided by ruling.
**End of quote RULED-42-VERIFICATION-Q2.**

**Quoted verbatim from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-6.md at fb4650e40b line 10 (quote RULED-42-REVIEW-6):**
> ## Q1, header "R6 warnings" (verbatim)
>
> **Question:** Round 6 review of 42-08: 0 critical, 3 warnings, 3 info. The store itself is clean,
> and I reproduced all three warnings (0 problems each). WR-01 (inside your Q1 class): `class H: import
> tempfile` then `H.tempfile._shutil.copyfile(...)` passes, because an import in a class body escapes
> the new rules. WR-02: the same class-body trick works for os (`class H: import os as o`, then
> `H.o.system(...)`), a gap in the old R3 Q1 os allowlist. WR-03: `getattr(Path(p), 'open')('w')`
> passes, because 'open' as a literal getattr key was never asked about; T-42-52 accepts only a
> renamed open. The real store has no import anywhere except at module level. How should these be
> handled?
>
> **Options offered:** "Close all 3 test-only, then close (Recommended)" / "Close WR-01 only, accept
> 02/03" / "Accept all 3, close now" / "Close all 3, review again"
>
> **Selection (verbatim):** "Close all 3 test-only, then close (Recommended)"
>
> Meaning of the selected option as offered: One small plan, 42-09. Rule (g): the store may import
> only at module level, so any import in a class or function body fails, which closes WR-01 and WR-02
> together. Plus 'open' joins the literal getattr exact-name list (WR-03). Each gets a planted example
> and an in-memory disarm leg, with no src changes. Phase 42 then closes on the phase files and my own
> reproduction, with no seventh review round. The info items are left as recorded.
**End of quote RULED-42-REVIEW-6.**

T-40-69, CR40R3-01, D40-02:

**Quoted verbatim from .planning/phases/40-six-shard-governed-suite/40-VERIFICATION.md at c387b12040 line 128 (quote RULED-T-40-69):**
> - Supersession residual T-40-69 and residual CR40R3-01 (developer: "Keep, state residual
>   (Recommended)").
**End of quote RULED-T-40-69.**

**Quoted verbatim from .planning/phases/40-six-shard-governed-suite/40-VERIFICATION.md at c387b12040 line 123 (quote RULED-40-LIMITS):**
> - D40-02 (stated limit): no test ties the manifest's recorded figures to the measurement record. The
>   check that `unsharded_collected` equals the collect-only count ran once and is not a test.
> - Under D1/B1 (stated limit): edits after BOUND e052f4612d are not seen by the bound test. That
>   includes 5a8f9a18dd's manifest row and estimate entry.
**End of quote RULED-40-LIMITS.**

**Quoted verbatim from .planning/phases/40-six-shard-governed-suite/40-VERIFICATION.md at c387b12040 line 119 (quote RULED-40-EMS):**
> - For the fifth pass, EMS was detached at 62a8955 with its stash not popped, by the developer's
>   selection "Launch with EMS as is" (`notes.txt`; 40-07-SUMMARY:183-184; 40-09-SUMMARY:125).
**End of quote RULED-40-EMS.**

T-43-95, GC43C-WR-01, R43-30:

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md at d6c04735ce line 163 (quote RULED-R43-30):**
> - **T-43-95 (GC43C-WR-01, R43-30 "Accept + pin test (Recommended)").** A bound file changed and
>   restored inside the build so that demo3 refuses, or a transient read failure, seals FAILED
>   `SVC_FIXTURE_ASSEMBLY_REFUSED`. Its replay gives `REPLAY_STOP_DIFFERS` over every tree. It is
>   pinned by legs 5 and 6 of
>   `tests/test_run_service_replay.py::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`.
**End of quote RULED-R43-30.**

## Disclosures

Each disclosure below is quoted from its record. Nothing is assessed.

The CLAUDE.md swap and its re-pin, quoted from the phase context:

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CONTEXT.md at 67d7f1d1e5 line 87 (quote DISC-D46-08):**
> - **D46-08 SC3 is checked over committed trees.** The check is `git diff --quiet ba327723bc HEAD --
>   CLAUDE.md`, where `ba327723bc` is the v6.0 opening commit that recorded start rulings Q1-Q8.
>   - The developer's prepared swap is applied in the working tree but uncommitted, and the packet discloses
>     it. It removes the "Never re-open a genuinely-performed checkpoint" entry, taking the file from 9477
>     to 8091 bytes and its sha256 from `615e609a…` to `0555b210…`. The matching `CLAUDE_PREFIX_*` re-pin in
>     `tests/demo3_run_request_draft.py` is also uncommitted.
>   - The developer commits the swap themselves after the v6.0 gate, at the next milestone's opening.
>   - No agent edits, stages, commits or reverts CLAUDE.md or that re-pin in this phase.
**End of quote DISC-D46-08.**

The Phase 45 corpus, quoted from the Phase 45 verification report:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at d400aedebd line 69 (quote DISC-R45-03):**
> - **Scope**: the recorded corpus is synthetic (R45-03). Nothing in this phase is evidence obtained from GitHub.
**End of quote DISC-R45-03.**

The dirty-tree condition of the SHARD-05 run, quoted from the same report:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at d400aedebd line 56 (quote DISC-R45-08):**
> ## SHARD-05 dirty-tree disclosure
>
> 45-07-SUMMARY discloses that the working tree held pre-session uncommitted edits during the run. They are in `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py` and `tests/demo3_run_request_draft.py`, and match the pre-session `git status`. It names the files, ties them to the Phase 44 precedent and gives the registration path. The porcelain count was 268 before and after. The `.py` edits are not code changes made by this phase. I judge the disclosure adequate. One caveat: `tests/demo3_run_request_draft.py` is a test-tree file, so "src/tests/scripts equal at the frozen commit" is a statement about committed trees, not the executing tree. That is why it is listed as a judgement item.
**End of quote DISC-R45-08.**

The files named in the SHARD-05 disclosure of `45-07-SUMMARY.md`:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-07-SUMMARY.md at e41d4a3cfb line 48 (quote DISC-45-07-LIST):**
> The working tree carried pre-session uncommitted edits during the run, as at the Phase 44 full suite. They are in scripts/Build-Wave2DPriority2RemainingBacklog.ps1, scripts/Protect-HayesVerifyDefaultBranch.ps1, scripts/build_priority2_remaining_backlog.py and tests/demo3_run_request_draft.py (the developer's uncommitted re-pin). The registration is at C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/3d396b87-18f0-4c95-a4b4-f7f5187e47ac/scratchpad/45-07/registered.txt. All run outputs are in that same 45-07 directory, which is the plan's $SP/45-07.
**End of quote DISC-45-07-LIST.**

The present tracked-modified set, recorded in the ledger by this plan:

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-RED-OBSERVATIONS.md at ec9552bb9a line 668 (quote DISC-PRESENT-SET):**
> ## 46-06 Task 1 -- present tracked-modified set
>
> The output of `git status --porcelain --untracked-files=no`, recorded at HEAD 0fdd730016 before
> any 46-06 edit, verbatim:
>
> ```
>  M CLAUDE.md
>  M examples/pilot_request.json
>  M generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json
>  M generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json
>  M generated/wave2d/evaluator-expansion/priority2_remaining_summary.json
>  M scripts/Build-Wave2DPriority2RemainingBacklog.ps1
>  M scripts/Protect-HayesVerifyDefaultBranch.ps1
>  M scripts/build_priority2_remaining_backlog.py
>  M tests/demo3_run_request_draft.py
> ```
**End of quote DISC-PRESENT-SET.**

Computed by code: the two lists of paths above are not equal.

A path with no directory part is matched on the porcelain side only: the paths named in the prose disclosure are read with a directory part. The present set holds such a path.

CLAUDE.md Section Scope, quoted from the committed copy at the v6.0 opening commit:

**Quoted verbatim from CLAUDE.md at ba327723bc line 78 (quote CLAUDE-SCOPE):**
> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized in any phase of this
> milestone. The one-run authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion
> must be checkable by fixture test, code inspection, or written record.
**End of quote CLAUDE-SCOPE.**

CLAUDE.md Section Human checkpoints, quoted from the same commit:

**Quoted verbatim from CLAUDE.md at ba327723bc line 43 (quote CLAUDE-HUMAN-CHECKPOINTS):**
> ### Human checkpoints
>
> A `checkpoint:human-verify` gate is a valid mitigation, and for judgements no test can settle it is
> the only valid one. But:
>
> - It is **never** satisfied by agent-authored text. An agent may prepare a recommendation; it may
>   not rule, and it may not record a ruling that was not given.
> - It is **never** auto-approvable, regardless of `workflow.auto_advance`.
> - A partial ruling closes only the part ruled on. Do not infer approval of the remainder.
>
> If a checkpoint has not been performed, the correct record is that it has not been performed.
**End of quote CLAUDE-HUMAN-CHECKPOINTS.**

The swap removes only the entry D46-08 names; the sections quoted here are from the committed copy.

## How the questions are asked

The orchestrator asks the items through its own AskUserQuestion calls in the main session, in the calls listed under Questions as they will be asked, in that order.

ACCEPT_WHY is asked in a call of its own, right after the call that holds ACCEPT, and only when ACCEPT is answered `Do not accept`.

NEXT is a multi-select of the step labels. The option `None now -- close v6.0 only` is asked as the separate item NEXT_NONE.

An answer of `None now -- close v6.0 only` together with any step is recorded verbatim and left NOT YET RULED.

An item answered `Not ruling now` stays NOT YET RULED.

Text typed under Other is recorded verbatim and never mapped onto an option.

No option carries a preference.

The developer may decline to be asked.

R46-01 says that 'None now' selected together with a step marks that item NOT YET RULED. This gate marks both NEXT and NEXT_NONE NOT YET RULED in that case. That reading of R46-01 is the orchestrator's interpretation, not a ruling, and nothing is inferred from either answer.

## § NEXT

Next steps after v6.0.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[NEXT] (derived ITEM-QUESTION-NEXT):**
> Which next steps after v6.0 do you select? Each selection is recorded verbatim. None of them starts, prepares or appends anything in v6.0. The option 'None now -- close v6.0 only' is the separate item NEXT_NONE, because one question holds at most four options. Select any number of the four. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-NEXT.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[NEXT] (derived ITEM-OPTIONS-NEXT):**
> request a new run authorization in a later milestone -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> take up the Scope amendment in a later milestone -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> open DEMO-5 next -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> fix carried debt first -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
**End of derived ITEM-OPTIONS-NEXT.**

## § NEXT_NONE

None now, close v6.0 only.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[NEXT_NONE] (derived ITEM-QUESTION-NEXT_NONE):**
> Do you select 'None now -- close v6.0 only'? If it is selected together with any step under NEXT, both answers are recorded verbatim and both items stay NOT YET RULED; nothing is inferred from either. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-NEXT_NONE.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[NEXT_NONE] (derived ITEM-OPTIONS-NEXT_NONE):**
> None now -- close v6.0 only -- Recorded verbatim as the next-step answer. Nothing is prepared in v6.0.
> Not ruling now -- NEXT_NONE is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-NEXT_NONE.**

## § ACCEPT

The run service as built.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[ACCEPT] (derived ITEM-QUESTION-ACCEPT):**
> How do you rule on the run service as built, as the review packet shows it? A non-acceptance is recorded and spawns no gap plan in v6.0. If you select 'Do not accept', one follow-up item, ACCEPT_WHY, is asked next so that a reason can be typed. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-ACCEPT.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[ACCEPT] (derived ITEM-OPTIONS-ACCEPT):**
> Accept as built -- Recorded verbatim as the ruling on the service as built.
> Accept with the carried debt stated -- Recorded verbatim, with the debt carried as the packet lists it.
> Do not accept -- Recorded verbatim. It spawns no gap plan in v6.0; ACCEPT_WHY follows.
> Not ruling now -- ACCEPT is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-ACCEPT.**

## § ACCEPT_WHY

The reason for Do not accept.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[ACCEPT_WHY] (derived ITEM-QUESTION-ACCEPT_WHY):**
> You selected 'Do not accept' on ACCEPT. To state why, type it under Other; the text is recorded verbatim as the reason. Otherwise select one option. No option carries a preference.
**End of derived ITEM-QUESTION-ACCEPT_WHY.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[ACCEPT_WHY] (derived ITEM-OPTIONS-ACCEPT_WHY):**
> No reason given -- Recorded verbatim; ACCEPT stays as selected.
> Not ruling now -- ACCEPT_WHY is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-ACCEPT_WHY.**

## § DEBT_CR45_W2

Debt item CR45-W2 (T-45-31, T-45-61).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_CR45_W2] (derived ITEM-QUESTION-DEBT_CR45_W2):**
> How do you rule on debt item CR45-W2 (T-45-31, T-45-61), quoted from its source record in the review packet section § DEBT_CR45_W2? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_CR45_W2.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_CR45_W2] (derived ITEM-OPTIONS-DEBT_CR45_W2):**
> Let stand -- DEBT_CR45_W2 is recorded as let stand.
> Fix in the next milestone -- DEBT_CR45_W2 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_CR45_W2 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_CR45_W2.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-REVIEW.md at 1a1f8413ba line 235 (quote D-CR45-W2-REVIEW):**
> ### CR45-W2: The package is published before the D45-03 check, so the inner document is left on disk without an outer record
>
> **File:** `src/hayes_verify/run_service_entry.py:1485-1504, 661-667`
>
> **Issue:**
>
> - `_run_opened` calls `store.publish_package` and only then calls `_seal`. The retained-binding
>   refusal fires inside `_seal`.
> - On refusal, `runs/<id>/package.json` stays durable beside a FAILED record.
> - The run is then permanently `STORE_LOG_NOT_INTACT`, and its authorization is spent.
>
> T-45-31 accepts this residue. It is avoidable, though: `_sealed_record_for` already runs before
> publish for the same reason (R43-16, CR43-03).
>
> **Fix:** Call `globals()["_retained_package_problem"](manifest, document, retained_set_directory)`
> just before `store.publish_package`. On a problem, seal FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED`
> with that cause and `package=None`. Keep the `_seal` check as a backstop for the
> VERIFY_PACKAGE_THEN_SEAL path.
**End of quote D-CR45-W2-REVIEW.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at d400aedebd line 62 (quote D-CR45-W2-VERIFICATION):**
> - **CR45-W2 / T-45-31**: `_run_opened` publishes the package before the D45-03 check, so an inner document can be left on disk without an outer record on that path. T-45-31 accepts the residue, and review 2 line 347 notes it still stands.
**End of quote D-CR45-W2-VERIFICATION.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-04-PLAN.md at e081424cf0 line 277 (quote D-T-45-31):**
> | T-45-31 | Denial of Service | the defence-in-depth seal refusal leaves a package beside a FAILED record | accept | reached only when a document bypassed stage 2 (both stage-2 checks already refuse before publish); the next invocation answers `STORE_LOG_NOT_INTACT` and never SEALED, which is the safe direction, as `tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_not_intact` (Task 1) shows; a pre-publish refusal would need a new seal call site (S15) |
**End of quote D-T-45-31.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-08-PLAN.md at 61223acf29 line 521 (quote D-T-45-61):**
> | T-45-61 | Denial of Service | CR45-W2: a package published before the seal-time refusal stays beside a FAILED record | accept | R45-06 carries it: T-45-31 already accepts the residue; after 45-08 both stage-2 sites refuse before publish on every natural path, so only a document that bypassed stage 2 reaches it, and `tests/test_run_service_retained_seal.py::test_the_next_invocation_after_an_outer_record_refusal_is_not_intact` (exists) shows the next invocation is never SEALED |
**End of quote D-T-45-61.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 870ed5d4cd line 107 (quote D-R45-06-SCOPE):**
> **Scope.** These rulings cover CR45-C1, CR45-C2 (including the test 7 assertion change), CR45-W1,
> CR45-W3, CR45-W4 and CR45-W5. CR45-W2 and CR45-W6 stay carried: W6 is closed by C1's natural-path test.
> CR45-I1..I5 are not ruled. A new reason, cause or finding code, any other count change, or any other
> assertion change is still a developer stop.
**End of quote D-R45-06-SCOPE.**

## § DEBT_T45_62

Debt item T-45-62.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T45_62] (derived ITEM-QUESTION-DEBT_T45_62):**
> How do you rule on debt item T-45-62, quoted from its source record in the review packet section § DEBT_T45_62? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T45_62.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T45_62] (derived ITEM-OPTIONS-DEBT_T45_62):**
> Let stand -- DEBT_T45_62 is recorded as let stand.
> Fix in the next milestone -- DEBT_T45_62 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T45_62 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T45_62.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-08-PLAN.md at 61223acf29 line 522 (quote D-T-45-62):**
> | T-45-62 | Tampering | a retained response with `method` other than GET is accepted | accept | not ruled (R45-06's question named status/error only); the writer hard-codes `"method": "GET"` and the transport's allowlist is exactly GET (`tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged`, exists); a hand-edited provenance file is out of the verifier's ruled scope; carried to the Phase 46 review packet |
**End of quote D-T-45-62.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at d400aedebd line 64 (quote D-T-45-62-VERIFICATION):**
> - **T-45-62 (method)**: a retained response with `method: POST` still verifies (CR45-W4 note in review 2). Accepted and carried.
**End of quote D-T-45-62-VERIFICATION.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-REVIEW-2.md at a68e8a489f line 52 (quote D-T-45-62-REVIEW-2):**
> | CR45-W4 | `status 500` verified | `RETAINED_SET_UNREADABLE`. The same holds for 201, `200.0`, `error: ""` and `error: false`. `method: POST` still verifies, which T-45-62 accepts and carries. | Yes |
**End of quote D-T-45-62-REVIEW-2.**

## § DEBT_T43_63

Debt item T-43-63 (GC43-IN-06).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T43_63] (derived ITEM-QUESTION-DEBT_T43_63):**
> How do you rule on debt item T-43-63 (GC43-IN-06), quoted from its source record in the review packet section § DEBT_T43_63? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T43_63.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T43_63] (derived ITEM-OPTIONS-DEBT_T43_63):**
> Let stand -- DEBT_T43_63 is recorded as let stand.
> Fix in the next milestone -- DEBT_T43_63 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T43_63 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T43_63.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-08-PLAN.md at 5afe74b852 line 467 (quote D-T-43-63):**
> | T-43-63 | Tampering | a SEALED run's `package.json` is replaced with other bytes and the SC1 checker does not see it | accept | R43-16's option text binds package presence only; the package's content is replay's REPLAY_PACKAGE_DIFFERS, pinned by `tests/test_run_service_replay.py::test_replay_reports_each_planted_difference` (exists) |
**End of quote D-T-43-63.**

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-REVIEW-GAPCLOSURE.md at 3eea015cf9 line 243 (quote D-GC43-IN-06):**
> ### GC43-IN-06 (Info): `seal_problems` binds package presence only, so the SC1 checker passes a SEALED run whose package content was swapped
>
> **File:** `src/hayes_verify/run_service_terminal.py:544-549`, `:579-581`
>
> **Issue:** Probe PE: overwriting a SEALED run's `package.json` with other bytes gives
> `seal_problems` = `()`. The terminal record already carries `package_sha256`, so the cross-check
> could compare it. The ruled scope is "presence" (R43-16 option text; the module docstring at
> `:32-34` says so), and replay reports `REPLAY_PACKAGE_DIFFERS`, so this is recorded and not
> re-litigated.
>
> **Fix:** If wanted later, add a content check: for SEALED, require
> `sha256(package_bytes) == record["package_sha256"]`. That is a new seal finding and needs a
> ruling.
**End of quote D-GC43-IN-06.**

## § DEBT_T43_64

Debt item T-43-64.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T43_64] (derived ITEM-QUESTION-DEBT_T43_64):**
> How do you rule on debt item T-43-64, quoted from its source record in the review packet section § DEBT_T43_64? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T43_64.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T43_64] (derived ITEM-OPTIONS-DEBT_T43_64):**
> Let stand -- DEBT_T43_64 is recorded as let stand.
> Fix in the next milestone -- DEBT_T43_64 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T43_64 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T43_64.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-08-PLAN.md at 5afe74b852 line 468 (quote D-T-43-64):**
> | T-43-64 | Tampering | `store.publish_package` still accepts a package for an already-terminal run | accept | Not selected in R43-16 (the store is not named); a late package beside a BLOCKED or FAILED record is now reported by `tests/test_run_service_terminal.py::test_seal_problems_binds_package_presence_to_terminal_state` (Task 1) and replay's REPLAY_SEAL_INCONSISTENT (Task 2) |
**End of quote D-T-43-64.**

## § DEBT_CR43_07

Debt item CR43-07.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_CR43_07] (derived ITEM-QUESTION-DEBT_CR43_07):**
> How do you rule on debt item CR43-07, quoted from its source record in the review packet section § DEBT_CR43_07? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_CR43_07.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_CR43_07] (derived ITEM-OPTIONS-DEBT_CR43_07):**
> Let stand -- DEBT_CR43_07 is recorded as let stand.
> Fix in the next milestone -- DEBT_CR43_07 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_CR43_07 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_CR43_07.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-REVIEW.md at d51818aa36 line 293 (quote D-CR43-07):**
> ### CR43-07 (Info): the coded FAILED seals are inside the `except Exception`, so a builder refusal there is re-coded as RAISED_UNEXPECTEDLY, and a second failure escapes `main` without an envelope
>
> **File:** `src/hayes_verify/run_service_entry.py:530-564`, `:747-759`.
>
> **Issue:** The two coded FAILED seals and the SEALED seal all sit inside the inner `try`:
> `_seal(FAILED, SVC_FIXTURE_ASSEMBLY_REFUSED, cause=exc.code)`,
> `_seal(FAILED, SVC_PACKAGE_PUBLISH_REFUSED, ...)` and `_seal(SEALED)`. If `terminal_record_for`
> raises in any of them, for example because a demo3 code does not match `CAUSE_CODE_PATTERN`, the
> handler re-seals it as `SVC_RUN_RAISED_UNEXPECTEDLY` with a null cause. The real demo3 or store
> cause is lost.
>
> If the handler's own `_seal` raises a non-store error, the exception leaves `run`, and `main`
> prints no envelope. That would happen, for example, when `chain.current_state(events)` returns
> None on a log changed concurrently. `main` then exits 1 with a traceback, which contradicts
> D43-17's "one JSON object ... for every outcome".
>
> **Fix:** Build each terminal record before entering any publish, outside the broad handler. In
> `main`, wrap `run` so that any escaping `Exception` still prints one envelope with a fixed code.
> That code needs a ruling, because the exit table is ruled.
**End of quote D-CR43-07.**

**Quoted verbatim from .planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md at d6c04735ce line 191 (quote D-CR43-07-VERIFICATION):**
> The 23 files changed in the phase range contain no `TBD`, `FIXME`, `XXX`, `TODO`, `HACK` or
> `PLACEHOLDER` marker. I found no stub returns. The broad `except Exception` at
> `run_service_entry.py:789` is ruled (R43-04) and gated by
> `test_the_entry_catches_exception_once_and_never_base_exception`. That it also re-codes coded
> FAILED seals is CR43-07, which is unruled.
**End of quote D-CR43-07-VERIFICATION.**

## § DEBT_T44_119

Debt item T-44-119 (R44-102, R44-104).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T44_119] (derived ITEM-QUESTION-DEBT_T44_119):**
> How do you rule on debt item T-44-119 (R44-102, R44-104), quoted from its source record in the review packet section § DEBT_T44_119? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T44_119.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T44_119] (derived ITEM-OPTIONS-DEBT_T44_119):**
> Let stand -- DEBT_T44_119 is recorded as let stand.
> Fix in the next milestone -- DEBT_T44_119 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T44_119 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T44_119.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 307 (quote D-T-44-119):**
> | T-44-119 | Elevation of Privilege | frame and traceback introspection by a spelling outside the listed set (an open-ended class: every review round has found a further spelling) | accept | 44-22 | closed | Accepted under R44-102, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-102`; the broad-claim grep prints 0. |
**End of quote D-T-44-119.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 332 (quote D-AR-119):**
> | AR-119 | T-44-119 | Accepted under R44-102, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-102`; the broad-claim grep prints 0. |
**End of quote D-AR-119.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 409 (quote D-R44-102):**
> - **R44-102 ("Widen and narrow the claims (Recommended)").** Frame and traceback introspection by
>   spellings outside the listed set is an open-ended residual, on the same footing as R44-82.
>   44-SECURITY.md T-44-119.
**End of quote D-R44-102.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 412 (quote D-R44-104):**
> - **R44-104 ("Accept all four; correct the record (Recommended)").** QR44-01 (pdb command strings)
>   and QR44-04 (`walk_stack`, variable `get_field` strings) are recorded as spellings inside the
>   R44-102/R44-82 classes. QR44-02's and QR44-03's corrected statements supersede 44-22-SUMMARY.md:173
>   and the crash-matrix docstring at 9157-9160 (line numbers as cited in R44-104).
**End of quote D-R44-104.**

## § DEBT_T44_120

Debt item T-44-120 (R44-101).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T44_120] (derived ITEM-QUESTION-DEBT_T44_120):**
> How do you rule on debt item T-44-120 (R44-101), quoted from its source record in the review packet section § DEBT_T44_120? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T44_120.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T44_120] (derived ITEM-OPTIONS-DEBT_T44_120):**
> Let stand -- DEBT_T44_120 is recorded as let stand.
> Fix in the next milestone -- DEBT_T44_120 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T44_120 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T44_120.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 308 (quote D-T-44-120):**
> | T-44-120 | Tampering | Z5: a CRLF-only change on disk to a src file committed LF is invisible to the HEAD-blob node | accept | 44-22 | closed | Accepted under R44-101, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-101`. |
**End of quote D-T-44-120.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 333 (quote D-AR-120):**
> | AR-120 | T-44-120 | Accepted under R44-101, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-101`. |
**End of quote D-AR-120.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 407 (quote D-R44-101):**
> - **Z5 (R44-101 "Accept as residual (Recommended)").** A CRLF-only change on disk to a src file
>   committed with LF is invisible to the HEAD-blob test. 44-SECURITY.md T-44-120.
**End of quote D-R44-101.**

## § DEBT_T44_118

Debt item T-44-118 (R44-98).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T44_118] (derived ITEM-QUESTION-DEBT_T44_118):**
> How do you rule on debt item T-44-118 (R44-98), quoted from its source record in the review packet section § DEBT_T44_118? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T44_118.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T44_118] (derived ITEM-OPTIONS-DEBT_T44_118):**
> Let stand -- DEBT_T44_118 is recorded as let stand.
> Fix in the next milestone -- DEBT_T44_118 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T44_118 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T44_118.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 306 (quote D-T-44-118):**
> | T-44-118 | Denial of Service | on CPython 3.13+ line 8497 skips the enumeration label-set check, and the docstring at 8493 says "nine" (PR44-03) | accept | 44-22 | closed | Accepted under R44-98, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-98`. |
**End of quote D-T-44-118.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 73ea32d136 line 331 (quote D-AR-118):**
> | AR-118 | T-44-118 | Accepted under R44-98, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. 44-22-SUMMARY.md carries `accepted under R44-98`. |
**End of quote D-AR-118.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 404 (quote D-R44-98):**
> - **PR44-03 (R44-98 "Accept; correct the record (Recommended)").** On CPython 3.13+, crash-matrix
>   line 8497 skips the enumeration label-set check, and the docstring still says "nine". The
>   independent C `os.scandir` reader still backs it, so it does not fail open. 44-SECURITY.md T-44-118.
**End of quote D-R44-98.**

## § DEBT_T44_136

Debt item T-44-136 (R44-118).

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_T44_136] (derived ITEM-QUESTION-DEBT_T44_136):**
> How do you rule on debt item T-44-136 (R44-118), quoted from its source record in the review packet section § DEBT_T44_136? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_T44_136.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_T44_136] (derived ITEM-OPTIONS-DEBT_T44_136):**
> Let stand -- DEBT_T44_136 is recorded as let stand.
> Fix in the next milestone -- DEBT_T44_136 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_T44_136 is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_T44_136.**

The source records of this item, each quoted verbatim:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 277b95f747 line 384 (quote D-T-44-136):**
> | T-44-136 | Repudiation | T5 reaches the RAISED residue only through a planted fault; no real fault source is exercised | accept | 44-24 | closed | Accept disposition in the committed 44-24-PLAN.md. Basis: developer ruling R44-110 ("Widen in gap plan 44-24 (Recommended)", 44-RULINGS-REVIEW.md:2112), whose question stated "Only a fault after the publish reaches it, and no crash-matrix row covers it"; keeping T5 with this reachability recorded as accepted is R44-118, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. Stated in 44-24-SUMMARY.md section The reachability limit. |
**End of quote D-T-44-136.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md at 277b95f747 line 425 (quote D-AR-136):**
> | AR-136 | T-44-136 | Accept disposition in the committed 44-24-PLAN.md. Developer ruling R44-110 (44-RULINGS-REVIEW.md:2112) chose the widening with the fault-only reachability stated in its question; keeping T5 and recording that reachability as accepted is R44-118, an ORCHESTRATOR SELECTION under R44-95, not a developer ruling. |
**End of quote D-AR-136.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 416 (quote D-R44-118):**
> - **R44-118.** T-44-136, the RAISED residue's fault-only reachability, is recorded as accepted.
**End of quote D-R44-118.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 49afb934c6 line 295 (quote D-R44-95-SELECTIONS):**
> - **Orchestrator selections under R44-95, NOT developer rulings:** R44-96..R44-105, R44-113..R44-115,
>   R44-118 and R44-119. The developer did not see those questions.
**End of quote D-R44-95-SELECTIONS.**

## § DEBT_ALL

The debt as listed.

**Question as it will be asked:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:QUESTION[DEBT_ALL] (derived ITEM-QUESTION-DEBT_ALL):**
> How do you rule on the debt listed in the review packet section § DEBT_ALL, taken as listed? Items ruled before are cited there and are not asked again; to reopen one, type its id and your words under Other. A ruling covers only the debt that section lists. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
**End of derived ITEM-QUESTION-DEBT_ALL.**

**Options, in order, each with its description:**

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:OPTIONS[DEBT_ALL] (derived ITEM-OPTIONS-DEBT_ALL):**
> Let stand as listed -- DEBT_ALL is recorded as let stand, as listed.
> Fix in the next milestone -- DEBT_ALL is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> Not ruling now -- DEBT_ALL is recorded as NOT_RULED and listed open.
**End of derived ITEM-OPTIONS-DEBT_ALL.**

The debt below is listed by id, by phase, each with its source; nothing is quoted or assessed. Items ruled before are under Already ruled and not asked again.

### Listed debt of Phase 40

Listed from `.planning/phases/40-six-shard-governed-suite/40-VERIFICATION.md`:

**Derived from .planning/phases/40-six-shard-governed-suite/40-VERIFICATION.md at 3dfd04af47 by present:CR40-04, 05, 06, 09, 14 and Info items ; CR40R4-08..17 ; CR40R7-02..04 ; CR40R8-01..04 ; The slowest shard, shard-4, ran 3586.83 s (derived DEBT-ALL-40-VERIFICATION):**
> CR40-04, 05, 06, 09, 14 and Info items
> CR40R4-08..17
> CR40R7-02..04
> CR40R8-01..04
> The slowest shard, shard-4, ran 3586.83 s
**End of derived DEBT-ALL-40-VERIFICATION.**

Listed from `.planning/phases/40-six-shard-governed-suite/40-REVIEW-R5.md`:

**Derived from .planning/phases/40-six-shard-governed-suite/40-REVIEW-R5.md at 2ac9211851 by present:CR40R5-03 ; CR40R5-04 ; CR40R5-06 ; CR40R5-07 ; CR40R5-08 ; CR40R5-09 ; CR40R5-10 (derived DEBT-ALL-40-REVIEW-R5):**
> CR40R5-03
> CR40R5-04
> CR40R5-06
> CR40R5-07
> CR40R5-08
> CR40R5-09
> CR40R5-10
**End of derived DEBT-ALL-40-REVIEW-R5.**

### Listed debt of Phase 41

Listed from `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-VERIFICATION.md`:

**Derived from .planning/phases/41-run-request-contract-pure-lifecycle-core/41-VERIFICATION.md at 503be10238 by present:IN41-01..07 (derived DEBT-ALL-41-VERIFICATION):**
> IN41-01..07
**End of derived DEBT-ALL-41-VERIFICATION.**

### Listed debt of Phase 42

Listed from `.planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md`:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md at 13a0f9b894 by present:R2-IN42-02 (derived DEBT-ALL-42-VERIFICATION):**
> R2-IN42-02
**End of derived DEBT-ALL-42-VERIFICATION.**

Listed from `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-5.md`:

**Derived from .planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-REVIEW-5.md at ca3d1cc678 by present:R5-IN42-01..03 (derived DEBT-ALL-42-RULINGS-REVIEW-5):**
> R5-IN42-01..03
**End of derived DEBT-ALL-42-RULINGS-REVIEW-5.**

### Listed debt of Phase 43

Listed from `.planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md`:

**Derived from .planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md at 335ba2cd72 by present:T-43-12 ; T-43-13 ; T-43-14 ; T-43-31 ; T-43-34 ; T-43-38 ; T-43-50 ; T-43-52 ; T-43-54 ; T-43-57 ; T-43-68 ; T-43-72 ; T-43-77 ; T-43-84 ; T-43-86 ; T-43-89 ; CR43-08 ; CR43-09 ; CR43-10 ; CR43-11 ; GC43-IN-05 ; GC43-IN-07 ; GC43-IN-08 ; GC43B-IN-01 ; GC43B-IN-02 ; GC43C-IN-01 ; GC43C-IN-02 ; GC43C-IN-03 ; GC43D-IN-01 ; GC43D-IN-02 ; GC43D-IN-03 ; GC43D-IN-04 (derived DEBT-ALL-43-VERIFICATION):**
> T-43-12
> T-43-13
> T-43-14
> T-43-31
> T-43-34
> T-43-38
> T-43-50
> T-43-52
> T-43-54
> T-43-57
> T-43-68
> T-43-72
> T-43-77
> T-43-84
> T-43-86
> T-43-89
> CR43-08
> CR43-09
> CR43-10
> CR43-11
> GC43-IN-05
> GC43-IN-07
> GC43-IN-08
> GC43B-IN-01
> GC43B-IN-02
> GC43C-IN-01
> GC43C-IN-02
> GC43C-IN-03
> GC43D-IN-01
> GC43D-IN-02
> GC43D-IN-03
> GC43D-IN-04
**End of derived DEBT-ALL-43-VERIFICATION.**

### Listed debt of Phase 44

Listed from `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md`:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md at 960c3dd676 by present:UR44-07 (derived DEBT-ALL-44-VERIFICATION):**
> UR44-07
**End of derived DEBT-ALL-44-VERIFICATION.**

Listed from `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md`:

**Derived from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 944f3b1394 by present:R44-96 ; R44-97 ; R44-99 ; R44-100 ; R44-103 ; R44-105 ; R44-113 ; R44-114 ; R44-115 ; R44-119 (derived DEBT-ALL-44-RULINGS-REVIEW):**
> R44-96
> R44-97
> R44-99
> R44-100
> R44-103
> R44-105
> R44-113
> R44-114
> R44-115
> R44-119
**End of derived DEBT-ALL-44-RULINGS-REVIEW.**

### Listed debt of Phase 45

Listed from `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md`:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 369b425c6b by present:CR45-I1..I5 ; CR45R2-I1..I3 ; CR45R2-W2 ; CR45R2-W3 (derived DEBT-ALL-45-RULINGS-EXECUTE):**
> CR45-I1..I5
> CR45R2-I1..I3
> CR45R2-W2
> CR45R2-W3
**End of derived DEBT-ALL-45-RULINGS-EXECUTE.**

Listed from `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md`:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VERIFICATION.md at a5e979c3c7 by present:CR45R3-I1 ; 45-07 amended its own commit before any other commit ; The 45-07 judge waives three Phase 40 binding messages ; The 13 known failing ids are pre-existing and unchanged (derived DEBT-ALL-45-VERIFICATION):**
> CR45R3-I1
> 45-07 amended its own commit before any other commit
> The 45-07 judge waives three Phase 40 binding messages
> The 13 known failing ids are pre-existing and unchanged
**End of derived DEBT-ALL-45-VERIFICATION.**

Listed from `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-REVIEW-3.md`:

**Derived from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-REVIEW-3.md at 457366ec5d by present:CR45R3-I2 (derived DEBT-ALL-45-REVIEW-3):**
> CR45R3-I2
**End of derived DEBT-ALL-45-REVIEW-3.**

## Questions as they will be asked

R46-01 says that 'None now' selected together with a step marks that item NOT YET RULED. This gate marks both NEXT and NEXT_NONE NOT YET RULED in that case. That reading of R46-01 is the orchestrator's interpretation, not a ruling, and nothing is inferred from either answer.

Each entry below is derived by code from the gate module: the header, the multiSelect flag, the question, and each offered label with its description, as the call will carry them.

### Call 1

#### NEXT

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[NEXT] (derived ASK-NEXT):**
> header: Next steps
> multiSelect: true
> question: Which next steps after v6.0 do you select? Each selection is recorded verbatim. None of them starts, prepares or appends anything in v6.0. The option 'None now -- close v6.0 only' is the separate item NEXT_NONE, because one question holds at most four options. Select any number of the four. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: request a new run authorization in a later milestone -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> option: take up the Scope amendment in a later milestone -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> option: open DEMO-5 next -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
> option: fix carried debt first -- Recorded verbatim as a next step. Nothing is prepared in v6.0.
**End of derived ASK-NEXT.**

#### NEXT_NONE

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[NEXT_NONE] (derived ASK-NEXT_NONE):**
> header: Close only
> multiSelect: false
> question: Do you select 'None now -- close v6.0 only'? If it is selected together with any step under NEXT, both answers are recorded verbatim and both items stay NOT YET RULED; nothing is inferred from either. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: None now -- close v6.0 only -- Recorded verbatim as the next-step answer. Nothing is prepared in v6.0.
> option: Not ruling now -- NEXT_NONE is recorded as NOT_RULED and listed open.
**End of derived ASK-NEXT_NONE.**

#### ACCEPT

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[ACCEPT] (derived ASK-ACCEPT):**
> header: As built
> multiSelect: false
> question: How do you rule on the run service as built, as the review packet shows it? A non-acceptance is recorded and spawns no gap plan in v6.0. If you select 'Do not accept', one follow-up item, ACCEPT_WHY, is asked next so that a reason can be typed. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Accept as built -- Recorded verbatim as the ruling on the service as built.
> option: Accept with the carried debt stated -- Recorded verbatim, with the debt carried as the packet lists it.
> option: Do not accept -- Recorded verbatim. It spawns no gap plan in v6.0; ACCEPT_WHY follows.
> option: Not ruling now -- ACCEPT is recorded as NOT_RULED and listed open.
**End of derived ASK-ACCEPT.**

### Conditional call: ACCEPT_WHY

Asked alone, only when ACCEPT is recorded as `Do not accept`.

#### ACCEPT_WHY

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[ACCEPT_WHY] (derived ASK-ACCEPT_WHY):**
> header: Why not
> multiSelect: false
> question: You selected 'Do not accept' on ACCEPT. To state why, type it under Other; the text is recorded verbatim as the reason. Otherwise select one option. No option carries a preference.
> option: No reason given -- Recorded verbatim; ACCEPT stays as selected.
> option: Not ruling now -- ACCEPT_WHY is recorded as NOT_RULED and listed open.
**End of derived ASK-ACCEPT_WHY.**

### Call 2

#### DEBT_CR45_W2

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_CR45_W2] (derived ASK-DEBT_CR45_W2):**
> header: CR45-W2
> multiSelect: false
> question: How do you rule on debt item CR45-W2 (T-45-31, T-45-61), quoted from its source record in the review packet section § DEBT_CR45_W2? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_CR45_W2 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_CR45_W2 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_CR45_W2 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_CR45_W2.**

#### DEBT_T45_62

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T45_62] (derived ASK-DEBT_T45_62):**
> header: T-45-62
> multiSelect: false
> question: How do you rule on debt item T-45-62, quoted from its source record in the review packet section § DEBT_T45_62? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T45_62 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T45_62 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T45_62 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T45_62.**

#### DEBT_T43_63

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T43_63] (derived ASK-DEBT_T43_63):**
> header: T-43-63
> multiSelect: false
> question: How do you rule on debt item T-43-63 (GC43-IN-06), quoted from its source record in the review packet section § DEBT_T43_63? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T43_63 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T43_63 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T43_63 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T43_63.**

#### DEBT_T43_64

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T43_64] (derived ASK-DEBT_T43_64):**
> header: T-43-64
> multiSelect: false
> question: How do you rule on debt item T-43-64, quoted from its source record in the review packet section § DEBT_T43_64? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T43_64 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T43_64 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T43_64 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T43_64.**

### Call 3

#### DEBT_CR43_07

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_CR43_07] (derived ASK-DEBT_CR43_07):**
> header: CR43-07
> multiSelect: false
> question: How do you rule on debt item CR43-07, quoted from its source record in the review packet section § DEBT_CR43_07? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_CR43_07 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_CR43_07 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_CR43_07 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_CR43_07.**

#### DEBT_T44_119

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T44_119] (derived ASK-DEBT_T44_119):**
> header: T-44-119
> multiSelect: false
> question: How do you rule on debt item T-44-119 (R44-102, R44-104), quoted from its source record in the review packet section § DEBT_T44_119? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T44_119 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T44_119 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T44_119 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T44_119.**

#### DEBT_T44_120

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T44_120] (derived ASK-DEBT_T44_120):**
> header: T-44-120
> multiSelect: false
> question: How do you rule on debt item T-44-120 (R44-101), quoted from its source record in the review packet section § DEBT_T44_120? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T44_120 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T44_120 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T44_120 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T44_120.**

#### DEBT_T44_118

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T44_118] (derived ASK-DEBT_T44_118):**
> header: T-44-118
> multiSelect: false
> question: How do you rule on debt item T-44-118 (R44-98), quoted from its source record in the review packet section § DEBT_T44_118? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T44_118 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T44_118 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T44_118 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T44_118.**

### Call 4

#### DEBT_T44_136

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_T44_136] (derived ASK-DEBT_T44_136):**
> header: T-44-136
> multiSelect: false
> question: How do you rule on debt item T-44-136 (R44-118), quoted from its source record in the review packet section § DEBT_T44_136? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand -- DEBT_T44_136 is recorded as let stand.
> option: Fix in the next milestone -- DEBT_T44_136 is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_T44_136 is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_T44_136.**

#### DEBT_ALL

**Derived from tests/v6_closing_gate.py at c194c54861 by gate:ASK[DEBT_ALL] (derived ASK-DEBT_ALL):**
> header: Other debt
> multiSelect: false
> question: How do you rule on the debt listed in the review packet section § DEBT_ALL, taken as listed? Items ruled before are cited there and are not asked again; to reopen one, type its id and your words under Other. A ruling covers only the debt that section lists. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
> option: Let stand as listed -- DEBT_ALL is recorded as let stand, as listed.
> option: Fix in the next milestone -- DEBT_ALL is recorded for a fix in the next milestone; nothing is fixed in v6.0.
> option: Not ruling now -- DEBT_ALL is recorded as NOT_RULED and listed open.
**End of derived ASK-DEBT_ALL.**
