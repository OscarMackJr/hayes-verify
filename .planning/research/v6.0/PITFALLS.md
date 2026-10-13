# Domain Pitfalls -- v6.0 DEMO-4 (Generalized Assessment Run Service)

**Domain:** Adding a persistent, idempotent, single-use run lifecycle and a live-capable (never-exercised) entry to a fail-closed governed assessment pipeline, and re-sharding a pinned test suite from three shards to six
**Researched:** 2026-10-13
**Overall confidence:** HIGH for repository-internal mechanisms (read from source with line numbers). MEDIUM for Windows file-system behaviour (two Microsoft/Python docs fetched; the rest marked "assumption"). No pytest was run and no Python was run for this file.

**Phase labels (working; the roadmap may renumber, phases continue from 40):**
**P-SHARD** (re-sharding, first), **P-CONTRACT** (service contract, request schema, entry), **P-LIFECYCLE** (lifecycle + store + manifest), **P-TERMINAL** (blocked/failed records), **P-IDEM** (idempotency, single-use, retry/resume), **P-LIVE** (live entry for the demo3 layer), **P-GATE** (closing blocking gate).

**Every "Prevention" below is a proposed test or command. None exists yet unless a citation says so.** Per CLAUDE.md, a plan that cites one as a mitigation must create it in a task of that same plan. Test names are proposals.

**Evidence convention.** `[OBSERVED file:line]` = read in this repository. `[HISTORY file:line]` = the project's own record of an incident. `[GENERAL]` = general knowledge, not an incident in this repo.

---

## What the existing code already does (so the new service does not regress it)

- **Single-use today is one hard-coded global.** `CONSUMPTION_RECORD_PATH` is one fixed file, `.planning/v4.1-DEMO1B-CONSUMPTION.json` [OBSERVED src/hayes_verify/demo1b_run.py:66-68]. It is published with `mkstemp` (O_CREAT|O_EXCL) then fsync then `os.link`, "no existence pre-check ... `os.link` is the enforcement" [OBSERVED demo1b_run.py:260-294]. It is the right primitive. It is also keyed on nothing: it cannot express "this authorization id, this request".
- **The authorization is bound to v4.1.** `require_authorization_unconsumed` refuses when the v4.1 close marker exists [OBSERVED demo1b_run.py:232-249]. That authorization expired at the v4.1 close. v6.0 cannot reuse it or its constants.
- **The run id is not an idempotency key.** `build_run_id` = `RUN-` + compacted `started_at_utc` + first 8 hex of `build_input_digest`; the ruling D26-05 states two runs in different seconds differ, "narrowed ... to same-second runs" [OBSERVED src/hayes_verify/demo1a_run_entrypoint.py:391-409]. `build_input_digest` hashes only `target_contract`, `profile` and `evidence_records` [OBSERVED demo1a_run_entrypoint.py:375-388]: not the authority/applicability records, the criteria, the Hayes commit or the EMS pin.
- **Today's failure paths can end with no record.** `run_live_assessment` returns `"package": None, "written": False` for a raising finish clock, an invalid instant, and an unassemblable package [OBSERVED src/hayes_verify/demo1b_evidence_acquisition.py:1278-1299, 1335-1344]. Only an exit code survives.
- **The demo3 fixture seam never touches the transport.** `_acquire` replaces every provider with `_stub(...)` closures over manifest records [OBSERVED src/hayes_verify/demo3_fixture_run.py:346-422]. Nothing in `demo3_fixture_run.py` imports or calls `demo1b_github_transport`.
- **Bound records are re-read on every build.** `_read_bound_inputs` reads three `docs/demo3/*.json` files and two schemas from the working tree on each call [OBSERVED demo3_fixture_run.py:169-187, 531].
- **Fixture sealing refuses `evidence/` and `generated/`.** `PROTECTED_DIRECTORY_NAMES = ("evidence", "generated")`; `run_fixture` refuses output under them [OBSERVED demo3_fixture_run.py:77, 627-649, 738-761]. The v4.1 run directory is under `evidence/` [OBSERVED demo1b_run.py:101-105].
- **The seal's check-then-write has a benign TOCTOU.** `seal_document` pre-checks `_target_absent`, then `_atomic_write_bytes` publishes by `os.link`, which is the real enforcement (`PACKAGE_ALREADY_SEALED`) [OBSERVED demo3_fixture_run.py:708-735; src/hayes_verify/demo1a_assessment_package_writer.py:298-311]. It never falls back to an overwriting rename [OBSERVED writer:303].

---

## Critical Pitfalls

### Pitfall 1: Idempotency key omits a decision input, or includes a volatile one

**What goes wrong:** Two failure shapes of the same defect.
(a) *Omission.* The key is built from "the obvious fields" (repository URL, a SHA) and leaves out something the decision reads: the profile digest, the authority/applicability digest, the criteria record digest, the EMS pin, the evidence-class set, the fixture corpus digest, the Hayes commit, or the authorization id. Two different requests collide, and the second is answered with the first's result. In a fail-closed system that is an inferred PASS/FAIL for a request that was never evaluated. The repo's own precedent is exactly this shape: the 8-hex run-id suffix covers three of at least seven inputs [OBSERVED demo1a_run_entrypoint.py:375-409].
(b) *Volatile inclusion.* The key includes `started_at_utc`, an attempt counter, a pid, a path, or the store location. No two requests ever match, so "idempotent" is vacuous and a duplicate request consumes authority twice. The repo's `run_id` already has this property by ruling (clock prefix) [OBSERVED demo1a_run_entrypoint.py:396-403]; re-using `run_id` as the idempotency key would inherit it.
(c) *Truncation.* Using the existing 8-hex (32-bit) suffix as a key invites collision across a large store. [GENERAL]
(d) *Same key, different body.* A repeated key with a changed body is treated as a duplicate and returns the stored result, instead of being refused as a conflict. [GENERAL, the usual idempotency-key contract]

**Why it happens:** The key is designed by looking at the request schema, not by looking at what the decision function reads. The two lists drift.

**Consequences:** Wrong cached result; authority consumed for a request that did not match; a "duplicate" that is really a different target SHA.

**Prevention (executable):**
1. Declare the decision inputs once, as a single tuple `DECISION_INPUTS`, and compute the key as the full sha256 (never truncated) of the canonical serialisation (`contracts.document_sha256`, the repo's one canonicalisation [OBSERVED demo1a_run_entrypoint.py:378-380]) of exactly those fields.
2. `test_idempotency_key_changes_when_each_declared_decision_input_changes` -- parametrized over every name in `DECISION_INPUTS` (the parametrize list is derived from the tuple, plus `assert set(params) == set(DECISION_INPUTS)`), mutating one field and asserting the key differs.
3. `test_idempotency_key_ignores_every_volatile_field` -- clock instant, attempt number, pid, store root, output path: key unchanged.
4. `test_every_request_field_the_decision_reads_is_in_the_key` -- run the decision over a recording mapping proxy (logs every key read); assert reads is a subset of `DECISION_INPUTS`. This is the check that catches omission when someone later makes the decision read one more field.
5. `test_same_key_with_a_different_request_body_is_refused_as_a_conflict` -- stores the full request digest beside the key; a mismatch returns a named conflict code, never the stored result.
6. For each field in `DECISION_INPUTS`, the MISSING / EMPTY / None / wrong-type cases are each a separate parametrized refusal (see Pitfall 11).

**Warning signs:** A key function with fewer parameters than the decision function; a key that contains `utc` or `clock`; `[:8]` anywhere near the key.

**Phase:** P-IDEM (key), P-CONTRACT (declares `DECISION_INPUTS` in the request schema).

---

### Pitfall 2: Time-of-check/time-of-use between "authorization unconsumed" and "consumption recorded", and crash windows between consume, run and seal

**What goes wrong:**
(a) *Check without the atomic act.* The service calls `require_authorization_unconsumed()`-style pre-checks and then writes the record with a plain create. Two concurrent starts both pass the check. The v4.1 code avoids this only because `os.link` is the real gate [OBSERVED demo1b_run.py:260-294]; a new store that "simplifies" to `open(path, "x")` plus a separate marker file, or to `os.replace`, loses atomic exclusion semantics.
(b) *Consume-before-run window.* In the v4.1 entry the record is written, then the run executes; a check that fails only inside the run "refuses after the record with no request made, and the authorization is consumed" -- disclosed as P31R2-CR-01 [OBSERVED demo1b_run.py:590-601]. A generalised service has the same window plus a new one: consumed, run finished, but crash before the terminal record is sealed. The authorization reads as spent and there is no outcome.
(c) *Indistinguishable orphan.* A consumed authorization with no terminal record looks, to a reader that only checks "consumed?", like a normal completed run.
(d) *Auto-retry of an orphan.* Someone adds "resume if consumed but not sealed" that re-runs, i.e. a second attempt under a single-use authorization.
(e) *Cleanup masking.* `_remove_temporary` swallows `OSError`, so a crash or an antivirus hold leaves `.consumption-*.tmp` residue [OBSERVED demo1b_run.py:252-257; writer:314-324]. Residue in a store directory is read as a record by a naive listing.

**Windows specifics (kept separate from repo evidence):**
- `os.replace` over an open file: `os.replace` maps to `MoveFileEx` with `MOVEFILE_REPLACE_EXISTING`, which replaces the destination's contents if it exists and ACLs permit [Microsoft MoveFileExW docs, fetched 2026-10-13, HIGH]. It does *not* fail on "exists", so using it for a consume silently overwrites a prior record. Failure when another process holds the destination open without delete-sharing (antivirus, search indexer, a viewer) is a sharing-violation `PermissionError` -- [GENERAL / assumption, not quoted from the fetched page]. Either way it is the wrong primitive for single-use. Use the repo's existing publish idiom.
- `os.link`: "Availability: Unix, Windows ... Changed in version 3.2: Added Windows support" [Python os docs, fetched 2026-10-13, HIGH]. It requires a file system with hard-link support (NTFS yes; FAT/exFAT and some network shares no -- [GENERAL / assumption]). On failure the existing writer refuses `PACKAGE_WRITE_FAILED` rather than falling back [OBSERVED writer:298-311]. Keep that: a fallback to rename would defeat exclusivity.
- Exclusive create: `tempfile.mkstemp` uses `O_CREAT|O_EXCL` [OBSERVED writer:332-335]. The Python os docs list `os.O_EXCL` as available on Windows; they do not detail the semantics in the fetched section [Python os docs, MEDIUM]; the repo's own tests (planted hard link / symlink refused) are the real evidence.
- `os.fsync` on Windows calls the C runtime `_commit` [Python os docs, HIGH]. `flush()` then `fsync()` is required for a buffered file [Python os docs, HIGH]; the existing writer does both [OBSERVED writer:280-295]. A directory fsync has no Windows equivalent used here, so durability of the *name* after power loss is not guaranteed -- [GENERAL / assumption]; treat "consumed" as durable only after `os.link` returned, and make any ambiguity resolve to "consumed" (fail closed).
- Path length: `MAX_PATH` is 260 for classic Win32 calls; long paths need both a registry value and a manifest `longPathAware` opt-in [Microsoft "Maximum Path Length Limitation", fetched 2026-10-13, HIGH]. Whether the venv's `python.exe` is long-path aware on this machine was not verified (assumption). Store paths = store root + run dir + file name, under an in-repo `.pytest-temp/...` already long during tests.
- CRLF: Python text mode translates `\n` to `os.linesep` on write [GENERAL, io docs; not re-fetched]. The repo's writer says "Binary mode throughout, so Windows newline translation never touches the sealed bytes" [OBSERVED writer:341-342] and goldens are asserted LF-only [OBSERVED tests/test_demo3_fixture_run_goldens.py:276]. A new store file written with `Path.write_text(...)` or `open("w")` is CRLF on disk, so a digest computed on the in-memory string differs from the digest of the file bytes.

**Prevention (executable):**
1. One lifecycle publish function, the existing `mkstemp` + write + flush + fsync + `os.link` idiom, reused (import the writer's helper or copy its tests). `test_lifecycle_modules_never_call_replace_rename_or_move` -- AST over every new service module: no `os.replace`, `os.rename`, `shutil.move`, `Path.replace`, `Path.rename`, `open(..., "w")`, `write_text`; with a planted-source negative control per form.
2. `test_two_concurrent_consumes_of_one_authorization_publish_exactly_one_record` -- two threads released by a barrier over `consume(auth_id)`; assert one success and one `ALREADY_CONSUMED`; repeat 50 times (fixture only; no network).
3. Enumerate crash points as named constants (`AFTER_ACCEPT`, `AFTER_CONSUME`, `AFTER_ACQUIRE`, `AFTER_EVALUATE`, `BEFORE_SEAL`, `AFTER_SEAL_BEFORE_JOURNAL`) and inject a fault at each. `test_every_declared_crash_point_is_injected` (set of parametrize ids == the module's `CRASH_POINTS`) and, per point, `test_crash_at_<point>_reads_as_interrupted_and_refuses_retry_without_a_second_consumption`: the store is read after the fault; state must be `INTERRUPTED` (derived: accepted/consumed journal entry with no terminal entry), the consumption count must remain 1 on a retry attempt, and the retry returns a named refusal.
4. `test_orphaned_temp_files_are_ignored_by_the_reader_and_reported` -- plant `.consumption-x.tmp`; the reader lists it as residue, never as a record.
5. `test_store_bytes_have_no_carriage_return_and_digest_matches_file_bytes` -- every file the service writes: no `b"\r"`, and `sha256(file bytes)` equals the digest recorded in the journal.
6. `test_longest_store_path_is_under_240_characters` -- compute from the constants and a 100-character root; guards the MAX_PATH hazard without needing a long-path environment.

**Warning signs:** Any "if exists then skip" followed by a write; a store that is a single mutable JSON file; `time.sleep`/retry loops around a rename; `.tmp` files in the store listing.

**Phase:** P-LIFECYCLE (publish primitive, crash points), P-IDEM (single-use, orphan rule).

---

### Pitfall 3: Resume re-reads mutable inputs and produces a different package under the same run id

**What goes wrong:** "Resume" is implemented as "run the pipeline again from the last journaled step". The pipeline re-reads the working tree: the three bound `docs/demo3/*.json` records and schemas [OBSERVED demo3_fixture_run.py:169-187], the fixture manifest [OBSERVED demo3_fixture_run.py:149-152], the approved profile at the *current* HEAD [OBSERVED demo1b_run.py:416-424, 440-444], and the wall clock [OBSERVED demo1b_run.py:381-383]. Anything changed between the interrupt and the resume yields a package whose `bindings` digests [OBSERVED demo3_fixture_run.py:472-495] differ from the manifest sealed at the start, under the same run id. The audit trail then says one thing and the package another. Worse, the repo's working tree is permanently dirty (hundreds of unrelated paths), so "the tree did not change" cannot be assumed.

**Prevention (executable):**
1. The immutable run manifest freezes the digest of every input the run reads (bound records, schemas, fixture corpus via `fixture_corpus_sha256` [OBSERVED demo3_fixture_run.py:155-157], profile digest, authority digest, Hayes commit, target SHA).
2. Resume = verify-then-continue: before any step, recompute each frozen digest from the current bytes; any mismatch is `RESUME_INPUT_DRIFT`, a governed stop that seals a terminal BLOCKED record. Resume never re-derives a different answer.
3. `test_resume_refuses_when_each_frozen_input_changes_between_interrupt_and_resume` -- parametrized over every digest field in the manifest (set equality with the manifest schema's digest properties), mutating a copy of that input in a tmp tree.
4. `test_a_resumed_run_seals_bytes_identical_to_an_uninterrupted_run` -- run once uninterrupted; run once with a crash at each point then resume; compare `sha256` of the sealed package bytes.
5. `test_run_manifest_cannot_be_overwritten` -- second manifest write for the same run id raises the exclusive-create refusal; plus a hash chain: each journal entry records the digest of the previous one, and `test_a_removed_or_edited_journal_entry_breaks_the_chain`.
6. The package must stay free of clock and path values (it is today: "The bytes hold no clock value and no path" [OBSERVED demo3_fixture_run.py:17-18]); `test_package_bytes_contain_no_clock_or_run_id` so resume determinism is possible at all.

**Warning signs:** A resume code path that calls `build_document` unchanged; "resume" tests that only assert exit code 0.

**Phase:** P-LIFECYCLE (manifest freezing), P-IDEM (resume rule).

---

### Pitfall 4: A terminal "failed" record that drops controls, or is indistinguishable from "blocked"

**What goes wrong:**
(a) *Dropped controls.* The terminal record is built from the results list. When the stop happens before evaluation (acquisition refused, bound input unreadable, schema invalid), there are no results, so the record lists zero or few controls and the per-control accounting no longer totals the 21-control profile. A reader sees "0 failed" and cannot tell that 21 were never evaluated. This is the "missing source disappears" failure Q3 names.
(b) *Count from results, not from the profile.* `_result_count_expected` checks the 21 wrappers exist and are in binding order [OBSERVED demo3_fixture_run.py:314-321], but only on the success path; refusal paths exit before it.
(c) *Blocked == failed.* Both are "a refusal". Today the distinction is only an exit code and a free-text-ish code (`EXIT_SEAL_REFUSED`, `EXIT_RUN_FAILED`, ...) [OBSERVED demo1b_evidence_acquisition.py:631-647], and several failure paths leave no record at all [OBSERVED 1278-1299, 1335-1344]. A governed BLOCKED (missing identity, authority, binding, authorization -- a policy stop) and a FAILED (the run started and broke) have different retry semantics (Pitfall 5) and must differ in a schema-required field, not in a message string.
(d) *Failure to write the failure.* The terminal write itself fails (disk full, hold by antivirus). With no durable terminal record, the run reads as in progress forever or as success.
(e) *Aggregates sneaking in.* A "totals" field becomes a score (`compliant_count`, `percent`). The package already forbids aggregate scores [OBSERVED demo3_fixture_run.py:41-44].

**Prevention (executable):**
1. Per-control accounting is built from the profile / `collectors.CONTROL_BINDINGS`, never from results. Each of the 21 rows carries `accounting_state` in a closed enum (for example `EVALUATED`, `NOT_REACHED`, `NOT_EVALUATED_BLOCKED`) and a `reason_code`.
2. `test_terminal_record_accounts_for_every_profile_control_at_every_stop` -- parametrized over every code in `RUN_REFUSAL_CODES` [OBSERVED demo3_fixture_run.py:89] plus every new service code, plus every crash point: assert the control-id list equals the profile's 21 ids in order and that the per-state counts sum to `len(profile)`.
3. `test_every_refusal_code_maps_to_exactly_one_terminal_kind` -- a table `CODE_TO_TERMINAL_KIND`; assert `set(table) == set(all codes)` (a code added without a mapping fails) and values in `{BLOCKED, FAILED}`.
4. Schema: `terminal_kind` enum required, `oneOf` branches with `additionalProperties: false`, and a negative control that a record with both/neither kind is rejected (`test_blocked_and_failed_terminal_records_are_schema_distinct`).
5. `test_failure_to_write_the_terminal_record_leaves_an_interrupted_state_never_a_success` -- inject an `OSError` at the terminal publish; the journal reader returns `INTERRUPTED`.
6. Sweep for aggregate keys over the new schemas and a sample record, with a planted-key negative control (same shape the v5.0 research asked for [HISTORY .planning/research/v5.0/PITFALLS.md:115]).

**Warning signs:** `len(results)` anywhere in the terminal-record builder; a terminal record whose `controls` is `[]`; `except Exception: return {"package": None ...}` copied from the existing run function.

**Phase:** P-TERMINAL (primary), P-CONTRACT (schema).

---

### Pitfall 5: Retry turns a governed BLOCKED into a second attempt that consumes authority

**What goes wrong:** "Retry" is added as a convenience. A BLOCKED request (policy stop) is re-submitted under a new attempt id, passes the idempotency lookup because the attempt id is part of the key, and reaches the consume step. Alternatively a FAILED-after-consume run is retried and consumes again, or the service decrements/rewrites a use counter instead of refusing. In both cases a stop that was a decision becomes a loop that only needs one lucky pass, and single-use authority is spent more than once.

**Prevention (executable) -- state the rules first, then test them:**
- Rule R1: a request key with a terminal BLOCKED record is final. A changed request is a *new* key and is a new request (needs its own authorization).
- Rule R2: a retry never consumes. Consumption happens once per authorization id, on first acceptance. A FAILED-after-consume or INTERRUPTED run can be inspected, never re-run under the same authorization.
- Rule R3: BLOCKED-before-consume stops leave the consumption store byte-identical (v4.1 precedent: `pre_request_refusal` runs the network-free checks "before anything is consumed" [OBSERVED demo1b_run.py:490-532, 653-667]).
- `test_retry_of_a_blocked_request_returns_the_stored_terminal_record_and_leaves_the_consumption_store_byte_identical` (snapshot every file's bytes before/after).
- `test_retry_after_a_consumed_failed_run_is_refused_and_consumption_count_stays_one`.
- `test_an_expired_or_already_consumed_authorization_is_refused_before_any_side_effect` (no file created in the store other than the terminal BLOCKED record).
- `test_attempt_id_is_not_part_of_the_idempotency_key` (also covered in Pitfall 1).
- Because the second half of the v4.1 checks runs twice (before and after the record) and can diverge [OBSERVED demo1b_run.py:590-601], the service should compute all network-free checks once and carry the result, or assert in `test_checks_run_before_consume_are_not_recomputed_after_consume` that the post-consume path takes the pre-check result as an argument.

**Warning signs:** A `--retry` flag; a counter field named `uses_remaining`; a retry test that only counts exit codes.

**Phase:** P-IDEM (primary), P-TERMINAL (kinds feed the rules).

---

### Pitfall 6: The "live entry" is proven on a fixture seam that never touches the code path that would run live; or its import makes network code reachable from a pinned closure

**What goes wrong:**
(a) *Seam bypass.* The demo3 fixture entry replaces all six providers with stubs [OBSERVED demo3_fixture_run.py:385-422]. A live entry "proven on recorded fixtures" by calling the same stubbed path proves nothing about the code that builds requests, applies the List A path restriction, handles rate limits and pagination, or hands responses to the collectors. Every test passes; the first real run is the first execution of the live wiring. v5.0 closed with this class of gap noted: "real reply shapes ... unverified" and the four supplied artifacts synthetic [HISTORY .planning/milestones/v5.0-ROADMAP.md:404-406].
(b) *Network-capable import in a pinned closure.* `demo3_*` and `demo2_*` module closures must be network-free and the sweep globs exactly those prefixes [OBSERVED tests/test_demo2_layer_confinement.py:79-81, 90-99]; `PRE_REGISTERED_TOPS` pins the exact import tops of three modules [OBSERVED same file:39-43]. The demo1b network-import gate sweeps only files matching `demo1b_*.py`, `tests/test_demo1b_*.py`, `tests/demo1b_*.py` and sanctions `urllib` for exactly one file [OBSERVED tests/test_demo1b_phase30_governance.py:52-54, 357-375, 626-648]. `os.environ` and `print` are sanctioned in exactly one module, `demo1b_run.py` [OBSERVED same file:61-67]. Consequences: a live entry named `demo3_*` that imports the transport fails the layer sweep (good, but the "fix" tempts someone to widen the sweep); a live entry named `demo4_*` or `run_service*` falls outside **both** globs and is silently unswept -- the gate cannot see it, so network reach is unguarded; a live entry named `demo1b_*` needs edits to a sanctioned-map assertion, which is a developer-ruled change.
(c) *Byte pins.* The two orchestrators are byte-pinned by sha256 and by `git diff --quiet` [OBSERVED test_demo2_layer_confinement.py:45-52, 146-157]. Wiring the live entry by editing `demo1a/demo1b_evidence_acquisition.py` turns those red.
(d) *Stand-in authority on a live path.* `document_kind_of` distinguishes real EMS authority from the test-only stand-in by stamp [OBSERVED demo3_fixture_run.py:264-279]. A live entry that accepts a mixed or stand-in set could emit a package-kind document from test-only applicability. Under real EMS authority all 21 controls are UNSUPPORTED [HISTORY v5.0-ROADMAP.md:406]; a live entry that "makes fixtures pass" by using the seam has the wrong semantics.

**Prevention (executable):**
1. Compose, do not edit: the service core takes `fetch` as an injected callable and imports no transport. Exactly one small `-m` module composes `demo1b_github_transport.make_fetch` with the core.
2. A new sweep, created in the same plan: `test_run_service_import_closure_is_allowlisted` -- derive the service surface from `Path.glob("<service_prefix>*.py")` *and* assert the derived set equals an independently re-derived `iterdir()` set (the technique the demo1b gate uses [OBSERVED test_demo1b_phase30_governance.py:378-396]); exact sanctioned map `{composition_module: {"urllib"}}`; reuse `test_aa4_launcher_purity.import_closure` (the layer sweep already asserts it is the same object [OBSERVED test_demo2_layer_confinement.py:137-139]). Negative controls: a planted `import socket`, a planted `importlib.import_module("urllib")`, and a planted module in the service directory that the glob must catch.
3. Fixture proof must go *through* `make_fetch`: replay recorded HTTP responses at the lowest seam the transport exposes (to be confirmed against `demo1b_github_transport.py` in phase research; the transport's only network call site is pinned by `test_the_transport_has_no_second_network_call_site` [OBSERVED tests/test_demo1b_github_transport.py:1279]) under the no-socket plugin (`-p tests.aa4_suite_netblock`, the repo's own reproduction command [OBSERVED demo1b_run.py:33-35]). Tests: `test_live_entry_fixture_run_issues_only_list_a_requests_through_make_fetch` (assert the replay's recorded URL set is a subset of List A and equals the expected count); `test_live_entry_fixture_run_is_load_bearing` (an in-memory disarm leg that swaps the seam for a stub makes the previous test fail -- on-disk disarm edits are denied by the classifier, per the project's note; use the `test_<rule>_is_load_bearing` in-memory form).
4. `test_live_entry_refuses_a_standin_stamped_applicability_set` and `test_live_entry_refuses_mixed_stamps` with a MISSING-stamp and an EMPTY-stamp case.
5. `git diff --quiet -- src/hayes_verify/demo1a_evidence_acquisition.py src/hayes_verify/demo1b_evidence_acquisition.py` exits 0 at every phase close (plus the existing sha pins).
6. `test_no_test_in_the_milestone_opens_a_socket` -- the netblock plugin is active in every service test (assert via a planted `socket.socket()` call that raises).
7. `test_live_entry_main_is_unreachable_without_the_credential_variable` -- absent/empty/malformed credential refuses before any record, using the transport's own token rule [OBSERVED demo1b_run.py:573-579 and the test that cross-checks it]. Never start it: no test calls the module's `main` with a real token.

**Warning signs:** a `fetch=None` default; a module whose name matches neither sweep glob; a test double named after the real transport; a live-entry test with zero recorded URLs.

**Phase:** P-LIVE (primary), P-CONTRACT (injection boundary).

---

### Pitfall 7: The general service changes frozen contracts -- AA4, the demo1a/1b/3 goldens, byte pins

**What goes wrong:** Adding run id, status, timestamps or lifecycle fields to the package schema or to a shared builder changes bytes that goldens, byte pins and schemas freeze. The committed demo3 goldens must equal a fresh run and are asserted LF-only [OBSERVED tests/test_demo3_fixture_run_goldens.py:222-250, 276]. Package schemas use `additionalProperties: false` (v5.0 start rulings D22-07/D23-20 via [HISTORY .planning/research/v5.0/PITFALLS.md:12]), so an added field fails validation everywhere. A shared builder edit can also disarm a mutant kill without editing a test (project note: subset runs hid this in Phase 20-05). A new module whose names collide with Phase 15 discovery tokens reclassifies an AUTH-04 component (project note and [HISTORY PROJECT.md:923]).

**Scope note on "AA4's exact-cardinality contract":** I searched `src`, `tests/test_aa4*`, `docs`, REQUIREMENTS and ROADMAP for a contract by that name and did not find it by name. The AA4 modules are guarded by exact import-closure purity tests (`tests/test_aa4_*_purity.py`) and the byte pins above. Treat the cardinality contract as unlocated: phase research for P-CONTRACT must name its test before the plan claims it is preserved. (LOW confidence on what it denotes.)

**Prevention (executable):**
- Service-owned fields live in a new wrapper record with its own schema; the package is embedded byte-for-byte or referenced by sha256, never extended. `test_service_package_bytes_equal_the_committed_golden_for_the_same_fixture`.
- `git diff --quiet -- <list of frozen paths>` exits 0 at each phase close, with the list derived from the existing pins (`ORCHESTRATOR_PINS`, `PINNED_PATHS` [OBSERVED tests/test_demo3_debt_pins.py:290-]) rather than retyped.
- Run every `tests/test_demo0_*.py`, `tests/test_demo3_fixture_run_goldens.py`, `tests/test_demo2_layer_confinement.py` and `tests/test_aa4_*_purity.py` after adding any `src/hayes_verify` module (the project's standing lesson [HISTORY PROJECT.md:923]); a subset green is not evidence (project note).
- Do not add names containing discovery tokens (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat` [OBSERVED test_demo2_layer_confinement.py:55-61]); `test_service_modules_spell_no_discovery_token` copied from the Phase 35 shape.
- `test_service_adds_no_field_to_any_frozen_schema` -- sha256 of every `docs/demo*/**/*.schema.json` equals the value at the v6.0 opening commit.

**Phase:** P-CONTRACT, re-checked at P-GATE.

---

### Pitfall 8: Re-sharding -- order dependence, silent manifest drift, forced edits to pinned records, untimed tests

Sub-pitfalls, each with its own evidence.

**8a. Tests whose result depends on shard order or sibling tmp leftovers.**
Observed history: a dangling junction in `.pytest-temp` failed six gap-matrix tests only in the full suite (Phase 31); two pytest processes delete each other's live `tmp_path` [HISTORY .planning/research/v5.0/PITFALLS.md:45-49 and project notes]. Six serial shards in one session means shard N sees shard N-1's leftovers, and six launches multiply the chance of a Git Bash start-up crash that runs nothing (exit 5, "add_item") [HISTORY RESHARD-RULINGS-2026-10-13.md:127-129]. The new split moves whole-repo walkers (credential sweep, gap matrix, reconciliation pin, line-length gate, suite-offline) into different shards than the Phase 39 run measured, so they run next to different leftovers.
- Prevention: run the measurement in an order different from the order used for the Phase 39 close, then compare failed ids to the eleven known ids with the existing `compare` command (`scripts/suite_shard_tools.py compare`, [OBSERVED suite_shard_tools.py:171, 288-295]). Divergence is an order-dependence finding, not noise. `test_the_measurement_record_names_the_run_order_and_the_failed_ids_equal_the_eleven_known`.
- Precondition command before each shard (harness-owned): no dangling links under `.pytest-temp` (`os.walk(..., onerror=raise)`), and the process check from the project note (`ps -W | grep -i venv | grep -ic "pytho[n]"` is 0). After each background launch: output file exists and is non-empty (`test -s <out>`) and a live process exists.
- Pre-register which shard owns each whole-repo walker file before the run (table in the plan), and assert each is present in the manifest (`test_each_named_walker_file_is_in_exactly_one_shard`).

**8b. A manifest that silently drops or duplicates a test file, or whose counts are circular.**
The file-level check exists (`test_every_test_file_is_assigned_to_exactly_one_shard` [OBSERVED tests/test_suite_shard_partition.py:338-348]) and a node-level `collect-check` [OBSERVED suite_shard_tools.py:221-236, 300-310]. Hazards: (i) the file-level test passes while a parametrization or conftest effect changes node count; the node-level check must be run and its output pinned for the new manifest, as the Phase 39 record pinned sha256 of its shard outputs [HISTORY RESHARD-RULINGS:84-90]. (ii) RS3 skips the unsharded baseline; if `unsharded_collected` is then filled with the *sum of the shard counts* the "sum equals whole" check [OBSERVED test_suite_shard_partition.py:392-404] is circular. (iii) Tests added since the measured commit ran in no shard: "No collected count or shard time exists for the tree at the close" [HISTORY v5.0-ROADMAP.md:385-388]. (iv) The 13 untracked Wave 2D files are listed in the manifest and pinned by test; a clean checkout fails the partition test [HISTORY v5.0-ROADMAP/AUDIT R2 row TD33-04; OBSERVED tests/test_demo3_debt_suite_measurement.py:424-460].
- Prevention: `unsharded_collected` comes from one whole-tree `--collect-only` run whose output sha256 is recorded; `test_unsharded_collected_is_not_derived_from_the_shard_sum` asserts the record names `source: "collect-only"` and the output hash. Run `collect-check` on the six-shard manifest and keep its output beside the new measurement record. `test_new_manifest_keeps_the_pinned_untracked_files` (the pinned set from `PINNED_UNTRACKED_MANIFEST_FILES` is a subset of the new manifest).

**8c. Pins on Phase 39 records fail "by design" and get edited quietly.**
Read from source: `test_the_manifest_recorded_figures_equal_the_base_blob` asserts that the *current working-tree manifest's* recorded figures equal the Phase 33 figures `RECORDED_FIGURES` [OBSERVED tests/test_demo3_debt_pins.py:252-257]. Any honest six-shard manifest at `tests/suite_shards.json` fails it. The partition test also hard-codes `SHARD_NAMES` of three, `CEILING_SECONDS` judged on recorded seconds, and a planted three-shard case [OBSERVED test_suite_shard_partition.py:30-34, 320-335, 407-416; listed in RESHARD-RULINGS:102-115]. The obvious "fix" -- editing `RECORDED_FIGURES` to the new numbers -- makes the pin say whatever the manifest says. CLAUDE.md-level rule: a change to an existing assertion is the developer's to rule on [HISTORY 39-HANDOFF-CR38R3-W3.md:69-71, RESHARD-RULINGS:97-100]. Also, the Phase 39 rows TD33-01..03 are "pinned by test and bound to R39; they are superseded in a new record, not rewritten" [HISTORY RESHARD-RULINGS:119-121].
- Design tension to surface to the developer (needs a ruling, do not decide in a plan): either (A) a **new manifest path** plus a new partition test, leaving the Phase 33 manifest and its pins untouched -- but then the old partition test (which reads `tests/suite_shards.json` and requires every discovered test file to be assigned) goes red as soon as any v6.0 test file is added, so the old manifest must still list files; or (B) edit the existing manifest and **re-key** the named assertions under a recorded ruling, with the old figures preserved as a base-blob comparison only. Either way the supersession must be a written record.
- Prevention (executable): a supersession record lists every edited existing test node id. `test_every_modified_existing_test_in_the_pinned_set_is_named_in_the_supersession_record` -- compare `git diff --name-only <v6.0 opening commit>..HEAD -- tests/test_suite_shard_partition.py tests/test_demo3_debt_*.py` to the record's list. `git diff --quiet <R39> -- .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json .planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md` exits 0. Confirm before touching `test_demo3_debt_suite_measurement.py` that it reads the manifest at `RUN_COMMIT` via `blob_bytes_at`, not the working tree (the file defines `RUN_COMMIT` and reads the manifest from a commit [OBSERVED test_demo3_debt_suite_measurement.py:470, 484]); `test_phase_39_record_reads_the_manifest_at_the_run_commit`.

**8d. Timing estimates for the ~300 untimed tests are wrong, and the tool concentrates them.**
Read from source: `file_seconds_from_xml` seeds every known file at `0.0` and only adds junit time [OBSERVED suite_shard_tools.py:94-108]; `assign` sorts by descending seconds and always picks the least-loaded shard, so all zero-weight files come last and every one lands on whichever shard is then lightest -- the same shard each time, because adding `0.0` does not change the loads [OBSERVED suite_shard_tools.py:82-91]. Files added after the measured commit, and tests added inside already-timed files, are therefore either all on one shard or under-counted. The CLI `assign` also takes one `--junit` and the default `shard_count` is 3 [OBSERVED suite_shard_tools.py:82, 259-262]; the three close-run junit files must be merged, and a naive double-merge doubles time.
- Prevention: `test_assign_refuses_a_zero_weight_file_without_a_declared_estimate` (an explicit estimates map with a reason per file, e.g. the nine `test_demo3_debt_*.py` gate timings of about 236 s in `39-VALIDATION.md` [HISTORY RESHARD-RULINGS:94-98]); `test_assign_with_six_shards_returns_six_and_every_file_exactly_once`; `test_merged_junit_seconds_equal_the_sum_of_the_inputs` (conservation); `test_predicted_shard_loads_are_within_ten_percent_of_the_mean` on the plan's own numbers. The final truth is the measured run: six serial shards at one frozen commit, each under the 2-hour in-session limit and under 3600 s, in a new measurement record beside `SUITE-MEASURE-PHASE-39.json`, never an edit to it [HISTORY RESHARD-RULINGS:123-125].
- Headroom: RS2 chose six shards for roughly 15 minutes of headroom against drift of 7 to 13 minutes per shard "with no cause measured" [HISTORY RESHARD-RULINGS:129-131]. Every later v6.0 phase adds tests. Add a closing re-measurement at P-GATE (six shards at the closing commit) and name the two S13 DEMO-0 timeout tests in the plan: they fail by timeout in every run [HISTORY v5.0-ROADMAP.md:380-381], so a shard that carries both is inflated; place them on different shards.

**8e. Documents and docs-tests that describe three shards.** `SUITE-SHARD-PROCEDURE.md` and `EXECUTOR-DISPATCH-TEMPLATE.md` are read by a test that checks documented commands use the bound interpreter and no selection flags [OBSERVED test_suite_shard_partition.py:487-499]. RS3 departs from the procedure's baseline step, so the procedure text must be changed and that test re-run. `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` already exists; extend its shard-name list under the same supersession record.

**Phase:** P-SHARD (all), P-GATE (re-measurement).

---

### Pitfall 9: State persisted inside the repository trips whole-repo walkers

**What goes wrong:** The lifecycle store, tmp roots and fixture packages are files. Inside the repo they are visible to: the credential sweep, the DEMO-1A reconciliation population pin, the gap-matrix walker (`demo0_runtime_gap_matrix._walk_repository_files`), the line-length gate and `git status` pins. Observed incidents: a non-ignored `--basetemp=.pytest-temp-*` made the credential sweep fail on its own temp dir (19-09 unmet) [HISTORY .planning/research/v5.0/PITFALLS.md:48]; a dangling junction in `.pytest-temp` failed six walker tests only in the full suite (Phase 31) [HISTORY same file:47]; **any edit to `.gitignore` fails the DEMO-1A reconciliation pin and was reverted twice** (project note); the v4.1 consumption record lives in tracked `.planning/` [OBSERVED demo1b_run.py:66-68].
Tension specific to this design: the repo's gitignored run area is `evidence/` [OBSERVED .gitignore:12; demo1b_run.py:101-105], but the demo3 sealer refuses outputs under `evidence/` and `generated/` [OBSERVED demo3_fixture_run.py:77, 627-649]. A service store defaulted to `evidence/` conflicts with `run_fixture`. `.pytest-temp/` is gitignored [OBSERVED .gitignore:9] and is where test stores will live.

**Prevention (executable):**
- The store root is a required explicit argument with no in-repo default. `test_store_root_inside_the_repository_is_refused_except_the_ignored_test_temp_dir`, with planted cases: `.planning/x`, `src/x`, `evidence/x`, `generated/x`, a junction pointing into the repo (`_is_link` handles symlink and junction [OBSERVED demo3_fixture_run.py:662-663]).
- `git diff --quiet -- .gitignore pyproject.toml` exits 0 at every phase close (`.gitignore` and `pyproject.toml` are pinned paths; the guard hook also denies `pyproject.toml` edits).
- `test_service_tests_do_not_change_the_repository_porcelain_count` -- compare `git status --porcelain=v1 --untracked-files=all | wc -l` before and after the service test module (the tree already has 250+ untracked paths, so compare counts, not emptiness; the project note says compare the full porcelain count after every executor).
- `test_no_service_test_leaves_a_link_or_junction_under_basetemp` (the check proposed in v5.0 research [HISTORY v5.0/PITFALLS.md:55]); planted links are created inside `try/finally` cleanups.
- Never write to `CONSUMPTION_RECORD_PATH` or any `.planning` path from a test: `test_service_never_writes_outside_the_injected_store_root` using a recording wrapper around the publish function.
- `test_no_lifecycle_record_contains_the_credential` -- plant a sentinel token, run the entry's refusal and success paths, sweep every store file for the sentinel; the existing entry already drops details that contain the token [OBSERVED demo1b_run.py:645-652].
- Run order: before any governed full-suite run, `ls .pytest-temp*` shows no stray, and `.gitignore` covers it (in-repo basetemp notes).

**Phase:** P-LIFECYCLE (store root), P-SHARD (walker ownership), every phase close.

---

## Moderate Pitfalls

### Pitfall 10: Gates probed with wrong values; MISSING and EMPTY fields fail open (the project's recurring lesson)
**What goes wrong:** The request validator, authority check and expiry check are tested with a wrong digest, a wrong SHA, a past date; not with an absent key, `None`, `""`, `[]`, `0`, a boolean, or an integer where a string is expected. "Never raises" is mistaken for "fails closed" [HISTORY PROJECT.md:922]; the reporter validating more than the decider created the previous fail-opens [HISTORY PROJECT.md:919]. Note the repo's own `type(value) is int` strictness [OBSERVED demo3_fixture_run.py:230] -- booleans are ints in Python.
**Prevention:** For every field in the request schema and in `DECISION_INPUTS`: `test_request_field_<name>_absent_none_empty_wrongtype_each_produce_a_governed_stop` generated from the schema's `properties` with `assert set(params) == set(schema["properties"])`. One shared validator used by the decider and the `status`/`show` reporter: `test_reporter_and_decider_share_one_validator` (object identity, as the layer sweep does for `import_closure`). Verify by an in-memory disarm leg that makes each check always pass and asserts a test fails (`test_<rule>_is_load_bearing`).
**Phase:** P-CONTRACT, P-IDEM.

### Pitfall 11: Authorization expiry and clock handling
**What goes wrong:** Expiry compared with the wall clock inside the check; clock read twice (check vs consume) straddling the expiry instant; a missing/malformed expiry treated as "no expiry"; sequence derived from timestamps so a clock set backwards reorders the journal. v4.1 avoided the clock for expiry by using a marker file ("No clock and no network are involved") [OBSERVED demo1b_run.py:14-16].
**Prevention:** inject one clock read per run, stored in the manifest; journal order from an integer sequence in the file name, never from timestamps; `test_expiry_field_absent_or_malformed_is_expired`, `test_clock_straddling_the_expiry_instant_is_decided_once`, `test_journal_order_is_by_sequence_not_by_timestamp` (plant a backwards clock).
**Phase:** P-IDEM.

### Pitfall 12: New exit codes and stdout collide or leak
**What goes wrong:** Run exit codes 6-14 and entry codes 20-27 are already assigned and tested disjoint [OBSERVED demo1b_evidence_acquisition.py:631-647; demo1b_run.py:152-163]. A new CLI reusing a number, or printing a Windows path (user name) or a non-ASCII exception message to a cp1252 console, breaks consumers. `demo3_fixture_run` promises details "never carry a filesystem path" [OBSERVED demo3_fixture_run.py:134-136]. `print` and `environ` are sanctioned in exactly one module [OBSERVED test_demo1b_phase30_governance.py:61-67].
**Prevention:** `test_service_exit_codes_are_disjoint_from_every_existing_exit_code_set`; `test_service_json_output_is_ascii_and_contains_no_path_separator_or_drive_letter` over every refusal; one `_emit` function and an AST test that it is the only `print`/`sys.stdout` site. Emit bytes with `ensure_ascii=True` and `\n` [GENERAL: avoids console codepage and newline translation].
**Phase:** P-CONTRACT.

### Pitfall 13: Run ids and file names as Windows paths
**What goes wrong:** Case-insensitive collision (`RUN-A` vs `run-a`), reserved device names (`CON`, `NUL`, `AUX`), trailing dots/spaces, and name length, if any part of a directory or file name derives from request input [GENERAL; the repo already folds case when comparing protected trees: `_folded_parts` casefold [OBSERVED demo3_fixture_run.py:572-574]].
**Prevention:** names come only from a closed pattern (lowercase hex plus fixed stems), `test_store_names_match_the_closed_pattern_and_planted_reserved_names_are_refused`; the longest name length is asserted (Pitfall 2, item 6).
**Phase:** P-LIFECYCLE.

### Pitfall 14: CRLF and autocrlf on fixtures and pins
**What goes wrong:** Git `autocrlf` rewrites checked-out fixtures; digests of "the fixture" differ by checkout. The repo already normalizes in places [OBSERVED tests/test_demo3_debt_pins.py:229-231; test_demo2_layer_confinement.py:141-143] and in its own tool writes with `newline="\n"` [OBSERVED suite_shard_tools.py:254-256]. New recorded transport fixtures (Pitfall 6) are JSON/HTTP bodies whose bytes feed digests.
**Prevention:** every new fixture file read as bytes (`read_bytes`), digests over bytes; `test_new_fixture_files_are_lf_only_and_end_with_one_newline` (same shape as the goldens test [OBSERVED test_demo3_fixture_run_goldens.py:276]); venv Python 3.12 `read_text` has no `newline=` (project note), so use bytes.
**Phase:** P-LIVE, P-LIFECYCLE.

### Pitfall 15: Plan-level governance failures (the cause of previous audits)
**What goes wrong:** `mitigate` threat rows naming no test (Phase 39 shipped eleven [HISTORY v5.0-ROADMAP.md:393-395]); a plan-checker PASS that sampled rows; a human checkpoint closed by agent text; an executor reaching for `git checkout --` or substituting ImportError for a RED (project notes). The closing gate is the place this is most tempting.
**Prevention:** every `mitigate` row names a test from this file and the plan task that creates it; full-script audit of all rows, with the row count asserted (project note). The P-GATE checkpoint is `checkpoint:human-verify`, never auto-approvable, and the gate document records "not performed" until the developer rules; it prepares no run (Q6). `test_claude_md_is_unchanged_across_the_milestone` -- `git diff --quiet <v6.0 opening commit> -- CLAUDE.md` exits 0 (Q2: fixture-only, no append, so the two draft-amendment tests named in `39-HANDOFF-CR38R3-W3.md` stay green and must not be touched [HISTORY 39-HANDOFF-CR38R3-W3.md:10-41]).
**Phase:** P-GATE and every plan.

---

## Minor Pitfalls

- **Stale verification digests.** `REQUIREMENTS.md`/`ROADMAP.md` are in every report's covered set; tick before the final verifier run and never hand-recompute a digest (project notes; [HISTORY PROJECT.md:924-925]).
- **GSD helper side effects.** `phase.complete`, `roadmap.update-plan-progress` and the `state.*` helpers have written false completion data or bare LFs; verify ROADMAP/STATE after each call (project notes).
- **Bare `python`.** Every command in a plan or test uses `./.venv/Scripts/python.exe` (CLAUDE.md, T-1-28); the guard hook denies bare `python` (it denied one in this research session).
- **Full-suite scheduling.** Six shards run serially (the guard denies a second concurrent pytest); background each and verify a live process and a non-empty output file.
- **A reviewer finding scope drifts.** Reproduce counts yourself before dispositioning (project note).

---

## Phase-Specific Warnings

| Phase | Likely Pitfall | Mitigation (named check) |
|-------|---------------|--------------------------|
| P-SHARD | Quiet edit of pinned Phase 39 assertions (8c) | `test_every_modified_existing_test_in_the_pinned_set_is_named_in_the_supersession_record`; developer ruling on option A vs B |
| P-SHARD | Zero-weight untimed files pile onto one shard (8d) | `test_assign_refuses_a_zero_weight_file_without_a_declared_estimate`; `test_merged_junit_seconds_equal_the_sum_of_the_inputs` |
| P-SHARD | Circular `unsharded_collected` (8b); order dependence (8a) | whole-tree `--collect-only` hash; changed run order + `compare` against the eleven known ids |
| P-CONTRACT | Key built from request schema, not the decision (1); frozen schemas touched (7) | `test_every_request_field_the_decision_reads_is_in_the_key`; schema-sha pin; golden-bytes equality |
| P-CONTRACT | Missing/empty fields fail open (10) | schema-derived absent/None/empty/wrong-type parametrization |
| P-LIFECYCLE | Overwrite-style publish, CRLF, long paths, in-repo store (2, 9, 13) | AST no-replace/rename/write_text sweep; no-CR bytes test; path-length test; store-root-in-repo refusal |
| P-LIFECYCLE / P-IDEM | Resume re-reads mutable inputs (3) | `RESUME_INPUT_DRIFT` per frozen digest; resumed-equals-uninterrupted bytes |
| P-TERMINAL | Dropped controls; blocked == failed (4) | every-refusal-code x 21-control accounting; code-to-kind table completeness; schema `oneOf` with negative control |
| P-IDEM | Retry consumes authority (5); TOCTOU / orphan (2) | retry leaves store byte-identical; concurrent-consume exactly-one; crash-point injection per named point |
| P-LIVE | Fixture seam bypasses transport; unswept module; byte pins (6, 7) | replay through `make_fetch` with URL set check; new allowlist sweep with planted-module control; `git diff --quiet` on orchestrators |
| P-GATE | Agent-authored ruling; run prepared (15) | human checkpoint recorded "not performed" until the developer rules; `CLAUDE.md` unchanged test; six-shard re-measurement at the closing commit |

## Items I could not resolve (flag for phase-level research)

- Whether the `python.exe` in `.venv` is long-path aware on this machine (assumption only; the path-length test sidesteps it).
- Whether `os.replace` onto a handle-held file raises `PermissionError` on this configuration (general behaviour, not quoted from a fetched page; the design avoids `os.replace` entirely).
- The name and test of the "AA4 exact-cardinality contract" (not found by that name).
- The exact lowest seam for transport replay (needs a read of `demo1b_github_transport.py` beyond its imports and the pinned single call site).
- Whether ReFS/Dev Drive hard links behave like NTFS for the `os.link` publish on this machine (assumption).
- Per-file timing of the two S13 timeout tests (needed to place them across shards).

## Sources

- Repository (all read 2026-10-13): `CLAUDE.md`; `.planning/PROJECT.md` (Current Milestone v6.0, Key Decisions 902-933); `.planning/v6.0-MILESTONE-START-RULINGS.md`; `.planning/RESHARD-RULINGS-2026-10-13.md`; `.planning/phases/39-address-tech-debt-33-38/39-HANDOFF-CR38R3-W3.md`; `.planning/milestones/v5.0-ROADMAP.md` (Known Gaps at Close, 370-406); `.planning/research/v5.0/PITFALLS.md`; `src/hayes_verify/demo1b_run.py`; `src/hayes_verify/demo3_fixture_run.py`; `src/hayes_verify/demo1a_assessment_package_writer.py`; `src/hayes_verify/demo1a_run_entrypoint.py`; `src/hayes_verify/demo1b_evidence_acquisition.py`; `scripts/suite_shard_tools.py`; `tests/test_suite_shard_partition.py`; `tests/test_demo3_debt_pins.py`; `tests/test_demo3_debt_suite_measurement.py`; `tests/test_demo2_layer_confinement.py`; `tests/test_demo1b_phase30_governance.py`; `tests/test_demo3_fixture_run_goldens.py`; `.gitignore`. `.planning/v5.0-MILESTONE-AUDIT-R2.md` was consulted only through its heading structure and the TD33/TD37/TD38 rows (confidence MEDIUM on those rows; its 633 lines were not read in full).
- Project memory notes (cited by topic): in-repo basetemp, `.gitignore` pinned path, executor/guard behaviour, classifier denial of on-disk disarm legs, phase-31 walker incident, state helper side effects.
- Microsoft Learn, "Maximum Path Length Limitation" (fetched 2026-10-13): https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation -- HIGH for MAX_PATH 260 and the two-condition long-path opt-in.
- Microsoft Learn, MoveFileExW (fetched 2026-10-13): https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-movefileexw -- HIGH for `MOVEFILE_REPLACE_EXISTING` replacing an existing destination.
- Python docs, `os` module (fetched 2026-10-13): https://docs.python.org/3/library/os.html -- HIGH for `os.link` Windows availability and `os.fsync` using `_commit` with the flush-then-fsync instruction; the `os.replace`/`os.rename` sections were truncated in the fetch and are not cited.
