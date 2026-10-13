# Feature Landscape -- v6.0 DEMO-4 (Generalized Assessment Run Service)

**Domain:** A fixture-only, governed, auditable run service (Python library + one `-m` CLI, JSON output, no listener)
that turns the existing acquisition, collector, evaluator and package primitives into one transaction with a persistent
lifecycle. Not a product feature space.
**Researched:** 2026-10-13
**Confidence:** MEDIUM-HIGH on existing-vs-new (read directly from this tree; cited file:line). MEDIUM on the
state-machine and idempotency conventions (general industry patterns; no web research was needed or done, so those are
labelled **[pattern]** and are design proposals, not findings about this repo). LOW on anything not opened: I did not
open `demo1a_assessment_package_writer.py` beyond grep hits, the demo2/demo3 collector/evaluator bodies, the tests,
or `.planning/phases/38-*/` (the GATE-02 run-request record). Those are marked **[assumption]**.

## Labelling and scope rules

- **[exists]** = verified by reading source. **[new]** = not present in the tree as far as read. **[pattern]** = general
  practice for run/job services, offered as a proposal for the developer's/planner's ruling. **[assumption]** = not
  verified by reading.
- No feature below needs a live run, a credential, a network call, or an edit to CLAUDE.md. No compliance score, no
  aggregate pass percentage. `run_status` stays the existing three-token enum with the SUCCESS_SHAPED_WORDS ban
  (`demo1a_contracts.py:294-309`).
- The AA4 exact-cardinality contract is the **sealed-run-record schema**: `underlying_results` is `minItems 3, maxItems 3`
  and `gate_trail` is `minItems 5` (`schemas/aa4_sealed_run_record.schema.json:64-73`), with
  `REQUIRED_UNDERLYING_MODULES` the three AA4 modules (`aa4_run_orchestration.py:65-69`) and five `GATE_NAMES`
  (`:50-56`). The general service must write a **different record kind** and never import, extend or relax these.
  Note the already-present trap: `demo3_fixture_run.py:34` imports `serialize_record` from `aa4_run_record_sink`, so a
  reuse of the AA4 *serializer* is established precedent; reuse of the AA4 *record schema or sink class* is not.

## Reading note for the roadmapper: what already exists, in one table

| Behaviour the roadmap wants | demo1a entry | demo1b entry | demo3 fixture entry | Verdict |
|---|---|---|---|---|
| Single `-m` entry, JSON out | **Yes**. stdout = sealed `package.json` bytes; stderr marker when nothing sealed (`demo1a_run_entrypoint.py:13-22`) | Prints `key: value` lines, not JSON (`demo1b_run.py:548-563,695-701`) | `fixture_package_launcher` argparse CLI, prints refusal code only (`fixture_package_launcher.py:3-20,48-62`) | Partial. No entry covers all of: demo3 layer + lifecycle + JSON status. **New: one unified request-driven entry.** |
| Plan (profile) validation | Yes, via Phase 23 gate `require_approved_profile` (`:678-679`) | Same gate (`demo1b_run.py:441-444`) | **No.** demo3 reads a fixture manifest and a bound design record; no profile gate (`demo3_fixture_run.py:513-531`) | Gate exists; demo3 layer has no plan validation. **New for demo3.** |
| Target / exact SHA binding | `require_resolved_target` + registry (`:675-677`); evidence bound to commit by D24-10 | Frozen contract bytes hashed (`demo1b_run.py:396-401`), live resolver | Manifest `target.commit_sha` only; no registry resolution (`:94,387-402`) | Exists in demo1a/1b; **new for demo3**. |
| Authority / authorization check | **None.** grep: 3 hits for "authorization/consum" in `demo1a_run_entrypoint.py`, all prose [assumption: not re-read] | Hard-coded one-run constants (`demo1b_run.py:79-99`); not a general authority object | None | **New: a general authorization object, window, scope, and a check against it.** The only precedent for a *schema'd* authorization is AA4's (`aa4_run_orchestration.py:244-248`, fields `authorization_id`, `window_start_utc`, `window_end_utc`, `consumed`, `status` at schema `:56-61`). |
| Run id | `RUN-<UTC compact>-<8 hex of input digest>` (`:391-409`), D26-05 | Fixed directory name (`demo1b_run.py:102-104`) | None; one fixed file name per output dir (`demo3_fixture_run.py:75-76`) | demo1a id is *clock-prefixed*, so it is **not** a request identity. **New: a request id/key.** |
| Persistent lifecycle (states over time) | **None.** One-shot: build package then seal it (`:753-806`) | **None.** One consumption record then one package | **None.** build then seal | **Entirely new.** |
| Exclusive, atomic, never-overwrite write | Yes: `seal_package` -> mkstemp + fsync + `os.link` (writer grep `:10-14,299-335`) | Yes: same idiom for the consumption record (`demo1b_run.py:260-294`) | Yes: `_atomic_write_bytes` (`demo3_fixture_run.py:729`), `PACKAGE_ALREADY_SEALED` | **Reuse.** The create-exclusive primitive is the foundation of every new idempotency feature. |
| Terminal record for a refused run | **Partial.** Target/profile/evaluation-incomplete refusals still seal a schema-valid package with empty `control_results` and `NO_CONTROL_RESOLVED` (`:674-688,741-746`). **But** a malformed clock seals nothing (`:427-438,661-662`) | **Partial.** Same, plus transport refusals; but pre-package refusals (steps 1-6, `demo1b_run.py:603-652`) write nothing and a raising finish clock writes no package (`demo1b_evidence_acquisition.py:955-957`) | **No.** Every refusal is a raised `FixtureRunRefusedError`; nothing is sealed (`demo3_fixture_run.py:134-141,509-560`) | **Mostly new.** Empty `control_results` is the *existing* shape for a refused run; it violates the per-control-accounting rule below. |
| Per-control accounting | Counts per state (`:500-506`), but **a refused run has zero rows for 21 controls** | Same | `_result_count_expected` insists on exactly the 21 ids in binding order (`demo3_fixture_run.py:314-321`) for the *success* path only | **New for terminal records.** |
| Single-use consumption record | No | **Yes**, a single global file, no key (`demo1b_run.py:66-67,232-249`) | No | Exists as a *one-run global* mechanism; **new as a per-request/per-authorization mechanism.** |
| Missing source not silently dropped | demo2 has `SOURCE_UNAVAILABLE` / `EVIDENCE_MISSING` / `ACQUISITION_INCOMPLETE` (`demo2_evidence_acquisition.py:203-212`); demo3 evaluators branch on `class_status == EVIDENCE_MISSING` (`demo3_control_evaluators.py:436,517,536`) | demo1b refuses with `EXIT_ACQUISITION_REFUSED` (13) and skips evaluation (`demo1b_evidence_acquisition.py:643,943-946`) | Fixture manifest minimum counts checked by acquisition | Per-class/per-control handling **exists**; carrying it into a *service-level* terminal record with all 21 rows is **new**. |

## Category: SHARD (maintenance group; do not re-open the rulings)

Ruled: six shards (RS2), close-run timings (RS3), this milestone is the vehicle and the phase goes first (Q1).
`.planning/RESHARD-RULINGS-2026-10-13.md:79-134` already names each forced edit. The one research-level point is how it
interacts with feature size: every later phase in v6.0 runs the full suite, so SHARD must be first and must land a
**new** measurement record rather than edit `SUITE-MEASURE-PHASE-39.json` (RS file `:123-125`).

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| Six-shard manifest, `suite_shard_tools.py assign` over merged close-run junit, `SHARD_NAMES`/`CEILING_SECONDS` test update | Table stakes (ruled) | Med | **New**; edits to existing tests are the developer's to rule on and are enumerated in RS file `:98-121` | `tests/suite_shards.json`, `scripts/suite_shard_tools.py`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_pins.py` |
| Supersede (not edit) `test_the_manifest_recorded_figures_equal_the_base_blob` and TD33-01..03 via a stated decision | Table stakes (ruled) | Med | **New** record; the pinned tests are history | RS file `:109-121` |
| Six serial real measurements at one frozen commit, each < 3600 s, compared by failed id with the eleven known ids | Table stakes (ruled) | Med (wall-clock bound; >2 h each is out of session) | **New** record beside the Phase 39 one | `.planning/suite-runtime/` |
| Cap on service-test cost: each new service test file must be placed into a shard by the tool, not by hand | Differentiator | Low | New | shard tool `assign`; the ~300 untimed tests are placed by estimate (RS3) so v6.0's own new tests inherit the estimate problem |

**Anti-feature:** a new unsharded baseline run (RS3 rejected it); re-opening RS2 shard count; tuning to "just under 60"
(RS2 chose headroom for observed 7-13 minute drift).

## Category: CONTRACT (run-service contract and entry)

**Industry shape [pattern].** A run service has (a) a *request* document: who/what/which profile/which target+SHA/which
authority/which key, validated before anything is written; (b) a *run* resource addressed by an identifier the service
assigns or derives deterministically from the request; (c) an immutable *manifest* fixed at creation; (d) an
append-only *event/state log*; (e) a *result*. Nearly all of this is **new** here; what exists are the leaf
primitives (gates, collectors, evaluators, sealed package).

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| **Run request schema** (draft-2020-12, `additionalProperties: false`, negative control): request key, profile reference (id+sha, resolved only through the Phase 23 gate), target (repository identity + 40-hex SHA), authorization reference, mode `fixture` or `recorded-transport` | Table stakes | Med | **New.** The run request has precedent only as a GATE-02 *prepared* document (Phase 38, [assumption: not read]); the `demo1b_run` constants are the closest live analogue | `demo1a_contracts.document_sha256` for canonical digest; `demo1a_profile_approval_gate`; `demo1a_target_resolution` |
| **Plan validation** = request shape + profile approval + "profile control set equals the 21 bound controls" | Table stakes | Med | Gate **exists**; the 21-set equality check for demo3 is **new** (demo3 hard-codes `collectors.CONTROL_BINDINGS`, `demo3_fixture_run.py:270,315`) | `demo1a_profile_approval_gate.require_approved_profile`; `demo3_control_collectors.CONTROL_BINDINGS` |
| **Authority check** = authorization record present, `status == active`, within window at the request clock, scope matches profile+target+SHA, not consumed. Refusal codes mirror AA4's tiers (unavailable / absent / malformed / expired / consumed / not active) | Table stakes | Med | **New** as a general check. Vocabulary is borrowable from `aa4_run_orchestration.py:88-90,104-106` but the AA4 module must not be imported (it asserts its own purity closure) | A new, service-owned authorization schema; clock injected as in `demo1a_run_entrypoint.ClockProvider` (`:322-340`) |
| **Exact target/SHA binding**: the request's SHA must equal the SHA in the fixture manifest (`demo3_fixture_run._TARGET_KEYS`, `:94`), the registry registration, and every evidence record's commit; any disagreement is a named refusal, never a coerce | Table stakes | Med | Binding **exists** for demo1a/1b (D24-10, `demo1a_run_entrypoint.py:601-605`); **new** for demo3 which today trusts the manifest | `demo2_evidence_acquisition` repository-commit mismatch check (`EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, `:210`) |
| **Immutable run manifest**: request digest, profile digest, target+SHA, authorization id, hayes_commit, EMS pin, control id list (21), schema versions, fixture corpus digest; written once at creation, never rewritten | Table stakes | Med | `run_manifest` **exists** but it is a *finish-time* object carrying `started/finished` instants (`demo1a_run_entrypoint.py:470-479`) and the volatile-pointer list pins three fields (`:288`). The creation-time frozen manifest is **new**; do not overload `run_manifest` | `fixture_corpus_sha256` (`demo3_fixture_run.py:155-157`), `hayes_commit` via `demo1a_git_reader.resolve_head_commit` |
| **One `-m` command** with one JSON document on stdout (the result envelope), non-zero exit codes in a documented, disjoint table | Table stakes | Low-Med | demo1a emits package bytes and has exit codes 0,6-10; demo1b adds 11-14 and its own entry codes 20-27 (`demo1b_run.py:154-163`). **New**: a service-level exit table that does not collide with those (precedent: `test_the_entry_exit_codes_are_disjoint_from_the_run_exit_codes`) | argparse, as `fixture_package_launcher.build_parser` |
| **Service-level result envelope** distinct from the package: `{run_id, state, terminal_record_path/sha, package_sha256|null, refusal codes}` | Table stakes | Low | **New** | -- |
| Library function and `-m` over the same implementation | Table stakes | Low | **Exists as a pattern** (D26-02, `demo1a_run_entrypoint.py:1-12`) | -- |
| Reuse demo3 for evaluation, never re-decide an outcome in the service | Table stakes | Low | **Exists as a rule**: "A result's outcome is stored untouched ... never read, compared or spelled here" (`demo3_fixture_run.py:12-13`); `test_the_run_assigns_no_outcome_of_its_own` precedent (`demo1b_evidence_acquisition.py:951-952`) | `demo3_control_evaluators` |

**Anti-features:** HTTP listener/framework (ruled out, Q4); a general `--profile` that accepts anything (profiles only
through the Phase 23 gate); caller-supplied applicability or stamps (demo3 and the launcher already forbid it,
`fixture_package_launcher.py:7-8,51-62`); a CLI `--force`/`--overwrite`/`--resume-anyway` flag; a service that writes
under `evidence/` or `generated/` without going through the confined output root (`demo3_fixture_run.py:77,627-649`).

## Category: LIFECYCLE (state machine and persistence)

**Industry shape [pattern].** Job/workflow engines keep an append-only event log per run and derive current state by
fold; legal transitions are a closed table; terminal states are absorbing; a transition is the only mutating act and
is written (fsync) before its side effect is attempted ("intent before action"). The repository's own idiom is
create-exclusive files, never overwrite, never delete (`aa4_run_record_sink.py:27-30`, writer `os.link`), so the
lifecycle should be **a directory of exclusive, sequence-numbered, hash-chained event files**, not a mutable status
file. A mutable `status.json` would be the first overwrite in the project's persistence story.

**Proposed state table [pattern; for ruling, not a finding]:**

```
RECEIVED --validate--> VALIDATED --authority--> AUTHORIZED --consume--> CONSUMED
   |                       |                        |                       |
   +--refuse--> BLOCKED    +--refuse--> BLOCKED     +--refuse--> BLOCKED    +--> ACQUIRING --> EVALUATING --> SEALING --> COMPLETED
                                                                                 |               |              |
                                                                                 +---------------+--------------+--> FAILED
```

- Pre-consumption refusals end in **BLOCKED** (nothing was spent; the run may be re-requested under a *new* request key
  or, after the cause is repaired, the same key per RETRY below).
- Post-consumption errors end in **FAILED** (authority is spent).
- **COMPLETED** means "a sealed package exists and every one of the 21 controls has exactly one result"; it is not a
  success claim. The control outcomes inside it are the evaluator's, and `run_status` stays the 3-token enum. Do not add
  a COMPLETED-PASS name. `SUCCESS_SHAPED_WORDS` already bans `COMPLETE` inside `run_status` tokens
  (`demo1a_contracts.py:303-309`); keep lifecycle state names in a separate field and enum, and add a test that no
  lifecycle token leaks into `run_status`.
- Terminal states: BLOCKED, FAILED, COMPLETED. Absorbing. A fourth, **ABANDONED/INTERRUPTED**, is a *derived* view (see
  RETRY), never a written terminal state, because nothing can write after a crash.

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| Closed state enum + legal-transition table as a single constant, with a test that enumerates every (from,to) pair and rejects the illegal ones | Table stakes | Med | **New** | -- |
| Append-only event log: one exclusive file per transition (`events/000001-RECEIVED.json`, ...), each carrying prior event digest | Table stakes | Med-High | **New**; mechanism (mkstemp+fsync+`os.link`) **exists** and is reusable | `demo1a_assessment_package_writer._atomic_write_bytes` is private (`_` prefix) and `demo3_fixture_run` already imports it by that name (`:729`); a service module must either do the same (precedent) or a public wrapper must be added **[needs a ruling: touching the certified writer is the developer's call]** |
| Current-state derivation by replay of the log (pure function), including detection of gaps/forks | Table stakes | Med | **New** | -- |
| Run directory layout: `<service_root>/<run_id>/{request.json, manifest.json, events/, package.json|terminal.json}`; confined root, link/protected-tree checks | Table stakes | Med | Confinement checks **exist** (`demo3_fixture_run.py:593-687`, `demo1a_run_entrypoint.py:147-211`); **new** layout | the three output predicates; `evidence/`-style gitignored root. **Pitfall to flag to the planner:** `generated/` and `evidence/` are protected trees for demo3 output (`:77`); the service root must not be in `generated/`. |
| Deterministic `run_id` derived from the request digest (not a clock) | Table stakes | Low | demo1a's id is clock-prefixed (`:391-409`) and would make two identical requests two different runs. **New**: id from request digest (see IDEMPOTENCY) | `document_sha256` |
| Injected clock only for event timestamps; every instant in the manifest/terminal record is optional-volatile and listed in an allowlist, so replay equality can be stated | Table stakes | Med | Pattern **exists** (volatile pointers, `:288-310`) | `packages_agree_except_volatile` |
| `status` read-only subcommand/function: prints derived state of a run id, writes nothing | Differentiator | Low | **New** | event replay |
| Hash-chained events so tampering is detectable (each event cites the SHA-256 of its predecessor) | Differentiator | Low-Med | **New** | -- |

**Anti-features:** mutable `status.json`; database/queue/worker/daemon; a "cancel" or "abort" API (nothing is running
in a separate process; cancel has no meaning for a synchronous library call and invites a second writer); deletion or
garbage collection of old runs (the repo's sinks never delete, `aa4_run_record_sink.py:27-30`); wall-clock timeouts or
background retry (nondeterminism with no fixture value).

## Category: TERMINAL (blocked/failed records and per-control accounting)

**What exists.** A refused demo1a/demo1b run still seals a package, but with `control_results: []`, all six
`per_state_counts` zero and `run_status = NO_CONTROL_RESOLVED` (`demo1a_run_entrypoint.py:664-672,741-742`), and records
the refusal as a `known_limitations` entry (`:441-450`). That is truthful but it **drops the 21 controls from the
record**: a reader cannot tell "21 controls, none evaluated because the target was refused" from "no controls in scope".
demo3 seals nothing on refusal. AA4's sealed record has a fixed 3-and-5 shape and is for a different purpose.

**A terminal record is complete when it holds [pattern + existing field names]:**

1. `record_kind` (a **new** kind, e.g. `DEMO4_RUN_TERMINAL_RECORD`), `schema_version`, `run_id`, `request_digest`,
   `request_key`.
2. `terminal_state` in {BLOCKED, FAILED, COMPLETED}; for BLOCKED/FAILED a `primary_reason` plus the full ordered
   `reasons[]` (AA4's tiered-precedence idea, `aa4_run_orchestration.py:115-145`, is the model: a derived "gate not
   reached" code ranked last so it never displaces a real cause).
3. `stage_reached` and the **gate trail**: one entry per service gate in fixed order, each `PASSED | REFUSED |
   NOT_REACHED`, so a reader sees where it stopped. (Same idea as AA4's `gate_trail`; distinct schema.)
4. `authorization_disposition`: authorization id or null, and one of `NOT_PRESENTED | ABSENT | MALFORMED | EXPIRED |
   ALREADY_CONSUMED | NOT_ACTIVE | VERIFIED_NOT_CONSUMED | CONSUMED_THIS_RUN`. Null where nothing was presented; never a
   fabricated id.
5. `target_binding` as requested, plus the resolved binding when resolution got that far, else an explicit
   `UNRESOLVED` marker.
6. `profile_binding` (digest of the requested profile; gate result).
7. **`control_accounting`: exactly 21 rows, one per bound control id, in `CONTROL_BINDINGS` order**, each either
   an evaluator result (COMPLETED path) or an explicit `NOT_EVALUATED` row naming `reason_code` and the gate that
   stopped it. `NOT_EVALUATED` is a *new row state outside the six `CONTROL_OUTCOMES`* (`demo1a_contracts.py:274-281`)
   precisely so it can never be counted as PASS, FAIL, or NOT_APPLICABLE. Add a test that `NOT_EVALUATED` is not in
   `CONTROL_OUTCOMES` and never appears inside `per_state_counts`.
8. **`source_accounting`**: per evidence class (the six in `acquisition.SIX_EVIDENCE_SOURCE_CLASSES`), one row with
   `status` from the existing vocabulary (`SOURCE_UNAVAILABLE`, `EVIDENCE_MISSING`, `ACQUISITION_INCOMPLETE`,
   `EVIDENCE_ARTIFACT_REFUSED`, ... `demo2_evidence_acquisition.py:203-212`) or `NOT_ATTEMPTED`. Missing is stated, never
   omitted.
9. `known_limitations` (minItems 1; the demo1a/1b shape, `demo1b_evidence_acquisition.py:661-664`) including a fixed
   statement that the record is a fixture run, is not a live assessment, carries no score (precedent:
   `FIXTURE_STATEMENT`, `demo3_fixture_run.py:41-44`).
10. `package_ref`: sha256 of the package if one was sealed, else `null` with a reason. A BLOCKED/FAILED run may still
    reference a partial/refusal package; never a half-written one (sealing is atomic).
11. `manifest_ref`: sha256 of the immutable manifest event.
12. Counts: `per_state_counts` for the six outcomes **plus** `not_evaluated` as a separate integer; a schema-level
    invariant `sum(per_state_counts) + not_evaluated == 21` and `len(control_accounting) == 21`, checked by the
    validator, not by prose.

**Accounting invariants (each needs a named test):**

- I1. `control_accounting` has exactly the 21 ids of `CONTROL_BINDINGS`, each once, in order (extends the existing
  `_result_count_expected`, `demo3_fixture_run.py:314-321`, which today proves this only for success).
- I2. For every terminal state, including a clock-refused one (today the one case that seals nothing, `:427-438`).
- I3. A missing source yields `NOT_EVALUATED`/`UNSUPPORTED`-family rows carrying the existing missing-source reason
  (demo3 evaluators already route `EVIDENCE_MISSING` / `ACQUISITION_INCOMPLETE` to UNSUPPORTED, `demo3_control_evaluators.py:436,517`
  [assumption on the exact outcome token: not read]); never PASS, never FAIL.
- I4. Control ids come from the bound design record, never from the request (a request cannot add or remove a control).
- I5. A terminal record is schema-valid before it is written (`_document_valid` idiom, `:324-338`), and the
  validator is **additionalProperties: false** with a negative control.
- I6. **Cardinality quarantine**: a test that the new record kind is rejected by `aa4_sealed_run_record.schema.json`
  and that the AA4 schema file, `aa4_run_orchestration.py` and `aa4_run_record_sink.py` are byte-unchanged (pin by
  git blob id, the way D26-02 pinned `cli.py`/`orchestration.py`: `demo1a_run_entrypoint.py:40-44`).

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| Terminal record schema + validator + sealing for BLOCKED, FAILED, COMPLETED | Table stakes | High | **New**; sealing idiom exists | `serialize_record` / `record_sha256` (`aa4_run_record_sink.py:101-116`) as pure helpers only; writer atomic write |
| 21-row control accounting on every terminal state | Table stakes | Med | **New** (exact-count check exists only for success) | `CONTROL_BINDINGS` |
| Source accounting for the six classes | Table stakes | Med | Per-class statuses **exist**; roll-up row **new** | `demo2_evidence_acquisition` |
| Reason precedence (tiers: could-not-verify > verified-and-failed > derived "not reached") | Differentiator | Med | Model **exists in AA4** (`:71-145`); new vocabulary for the service, `SVC_`-prefixed to avoid collision | -- |
| Seal-on-every-path including clock failure (the sole existing path that seals nothing) | Table stakes | Med | **New**; requires the terminal record to take its instant from a fallback marker such as `INSTANT_UNAVAILABLE` rather than refusing | `_instant_of` (`:412-424`) |
| Containment: failure of the *terminal write itself* is reported on the envelope and exit code, never as silence | Table stakes | Med | Pattern **exists** (seal refusal reported beside the stage refusal, WR-05, `:645-646`) | -- |

**Anti-features:** a compliance score, pass percentage, "readiness", RAG status or traffic light (project rule and
`SUCCESS_SHAPED_WORDS`); reusing `PASS` for "ran with no error"; omitting controls that were not reached; an
"unknown" outcome that downstream can coerce to PASS; deleting a partial run directory to "clean up" a failure (a
partial directory is evidence; the repo never deletes).

## Category: IDEMPOTENCY and SINGLE-USE AUTHORIZATION

**Industry shape [pattern].** An idempotency key names the *intent*; the service stores `(key -> request fingerprint ->
outcome)`. Same key + same fingerprint = the same stored outcome returned (replayed), no new side effect. Same key +
different fingerprint = a hard **conflict** refusal (never a silent new run). Different key + same business content is a
*different request*; whether it is allowed depends on authorization single-use, not on the key.

**What a "duplicate request" is [proposed definition, for ruling]:** a request whose `request_key` equals an existing
run's key. The `request_digest` (canonical SHA-256 of the whole request document, via `document_sha256`) is the
fingerprint. Equality cases:

| Case | Behaviour | Side effects |
|---|---|---|
| Same key, same digest, run is terminal | Return the stored envelope; `replayed: true`; exit code of the original run mapped from the terminal record | None |
| Same key, same digest, run exists non-terminal | Not a duplicate to "join"; return `IN_PROGRESS_OR_INTERRUPTED` with derived state; no work started. See RETRY | None |
| Same key, different digest | Refuse `IDEMPOTENCY_KEY_CONFLICT`; the existing run is untouched | None; but **record the refusal** in a service-level rejected-requests journal so the attempt is auditable **[needs a ruling: this is a write; keep it append-only and keyed by the conflicting digest]** |
| Different key, same authorization id | Allowed only if that authorization is unconsumed; otherwise `AUTHORIZATION_ALREADY_CONSUMED` | None |
| Concurrent same-key requests | The create-exclusive `RECEIVED` event decides; the loser reads the winner | None |

**Single-use consumption [pattern + existing precedent].** The only existing mechanism is `demo1b_run`'s: a global
record published with mkstemp+fsync+`os.link`; `os.link` is the enforcement and there is no existence pre-check at the
write (`demo1b_run.py:260-294`); a start is refused whenever the record exists (`:245-249`); an expiry marker refuses
every start (`:238-244`). It explicitly leaves the "started point" as a ruled choice between consuming before any
request and consuming at the first request (`:16-19,140`), and **discloses a crash window**: a failure between the
record and the request consumes the authorization with no request made (`:598-601`, P31R2-CR-01). The new service
should adopt the same exclusive-publish mechanism but **key it per authorization id**, and decide the consumption point
explicitly:

- **Recommended consumption point: after all network-free validation passes and immediately before the first side
  effect (first acquisition read / first evaluator call).** This is demo1b's "before any request" point with the
  `pre_request_refusal` idea built in (`demo1b_run.py:490-532`): a refusal discovered by a free check never spends the
  authorization. Rationale: a validation failure must not burn a single-use authorization; a post-consumption failure
  must (the side effect may have happened).
- **What must exist after a crash between consumption and sealing:** (1) the consumption record, which is never
  deleted; (2) the event log up to and including `CONSUMED`; (3) the immutable manifest. Together these let a reader
  derive "this run consumed authorization A and did not reach a terminal state". Consumption record contents: authorization
  id, request key, request digest, run id, consumed-at, the consumption point name, and the manifest digest.
- **Order of writes:** `manifest` -> `RECEIVED` event -> validation events -> **consumption record** -> `CONSUMED`
  event. The consumption record is written *before* the event so a crash between them leaves the stronger
  fact (spent) on disk and the log merely behind. Derived state treats "consumption record exists, log stops earlier" as
  `INTERRUPTED_AFTER_CONSUMPTION`.
- **Expired authority is refused before consumption** and the refusal is a BLOCKED terminal record that does not touch
  the consumption store. Test: expired + unconsumed -> BLOCKED with `authorization_disposition = EXPIRED` and the
  consumption directory byte-unchanged.
- **Already-consumed is refused before anything else that has a side effect**, including for a *different* request
  key naming the same authorization.
- A BLOCKED run is **not** a consumed authorization; a FAILED run **is** (post-consumption).

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| `request_key` + canonical `request_digest`; key-to-run mapping by deterministic run id | Table stakes | Med | **New** | `demo1a_contracts.document_sha256` |
| Same-key/same-digest returns stored outcome without re-execution (replay-of-result, not re-run) | Table stakes | Med | **New**. Different from demo1a `replay_sealed_package`, which *re-executes* the pipeline to prove determinism (`:809-857`); name them differently (`replay` vs `reuse`) or they will be confused | -- |
| Same-key/different-digest -> `IDEMPOTENCY_KEY_CONFLICT` | Table stakes | Low | **New** | -- |
| Per-authorization exclusive consumption record | Table stakes | Med | Mechanism **exists** (`demo1b_run.py:260-294`); per-id keying and service wiring **new** | `os.link` publish idiom; **do not reuse `demo1b_run`'s global path or constants** (it pins v4.1 values) |
| Authorization lifecycle: unconsumed/active/expired/consumed derived from window + consumption record, never from a mutable `consumed: true` field the service flips | Table stakes | Med | **New.** AA4's schema carries a `consumed` boolean supplied by the record (`aa4_sealed_run_record.schema.json:56-61`); a service that edited that would be the first overwrite | clock seam |
| Crash-window disclosure and a test that fakes a crash after consumption (fault injection at each write boundary) | Table stakes | Med-High | demo1b documents and tests the equivalent (`test_a_check_failing_only_in_the_run_consumes_with_no_request`, `demo1b_run.py:599-601`); **new** generalised crash matrix | injected writer seam |
| Rejected-request journal (append-only, keyed by digest) | Differentiator | Med | **New** | -- |
| Authorization issuer/ruling provenance field (cites a committed ruling record by path+commit, like `AUTHORIZATION_RULING_RECORD_*`, `demo1b_run.py:87-91`) | Differentiator | Low | Pattern **exists** | -- |

**Anti-features:** a TTL cache or in-memory key set (no persistence = no idempotency); a lock file that is deleted on
completion (the repo never deletes; a lock cannot prove history); "refresh"/extend an expired authorization
(authority is a human act; the service may never issue or extend one, same rule as a human checkpoint in CLAUDE.md);
a CLI flag to bypass the consumption check "for tests" (tests inject a fixture store, not a flag); any authorization
fixture that resembles the real v4.1 one (`AA4-BLUTO-ONE-RUN-002`, `AUTHORIZED_PROFILE`) -- fixtures must be visibly
synthetic and marked.

## Category: RETRY / RESUME / RE-RUN

**Definitions to freeze (they are routinely conflated) [pattern]:**

- **Retry** = a new attempt at the *same request key and digest* after a run ended **BLOCKED** (nothing consumed).
- **Resume** = continuing the *same run* from its last durable event after an **interruption** (no terminal state).
- **Re-run** = a *new request key*, a new run, a new authorization.
- **Replay-verification** = re-executing the pipeline from a sealed package to check determinism (exists:
  `replay_sealed_package`), which produces a second package under a fresh `run_id` and never touches the first.

**Rules, safe vs refused:**

| Situation | Rule | Why |
|---|---|---|
| Run ended BLOCKED before consumption; cause repaired (e.g., authority window now valid, profile fixed) | **Retry allowed with the same key only if the request digest is unchanged**; a repaired *input* that is part of the request changes the digest -> new key. The retry appends `RETRY_BEGAN` to the same log (new attempt number) rather than creating a second run | Nothing was spent; the stored BLOCKED is history, not erased. Attempt number is part of the event, so duplicate side effects are impossible |
| Run ended BLOCKED because an authorization was EXPIRED | **Refused as retry.** Needs a new authorization, therefore a new request (new key) | Repair needs a human act the service must not perform |
| Run ended FAILED (post-consumption) | **Retry refused.** Terminal; authority is spent. A re-run needs a new authorization and key | Side effects may have occurred |
| Run COMPLETED | **Retry refused**; same key returns the stored outcome (reuse) | Idempotent |
| Run interrupted before consumption (log stops at RECEIVED/VALIDATED/AUTHORIZED, no consumption record) | **Resume allowed**: continue from last event; re-validation must re-run and must match the manifest digests, else refuse `MANIFEST_DRIFT` and seal BLOCKED | Nothing spent; deterministic fixtures make this safe |
| Run interrupted after consumption, before terminal | **Resume refused as continuation of side effects**; the service may only *seal a terminal FAILED record* (`INTERRUPTED_AFTER_CONSUMPTION`) from the durable log. It must not re-acquire or re-evaluate | A resume that repeats acquisition is a duplicate side effect. On fixtures it would be harmless; for the live-entry code path (below) it is not, so the rule must be written once and tested on the fixture transport counting calls |
| Run interrupted during SEALING (temporary file exists, no `package.json`) | Treat as post-consumption interruption: seal FAILED terminal; never complete the half-sealed package; temp names are left (never deleted) | Atomic publish means a published package is complete; an unpublished one must not be guessed at |
| Any retry/resume where `hayes_commit`, profile digest, EMS pin or fixture corpus digest differ from the manifest | **Refused** `MANIFEST_DRIFT` | Immutable manifest is the evidence of what the run was |
| Same key, different digest | Conflict (see IDEMPOTENCY) | -- |
| Two processes resuming one run | Exactly one wins the exclusive next-sequence event file; the loser sees `EVENT_SEQUENCE_TAKEN` and stops without side effects | The create-exclusive primitive is the lock |

Resume of a terminal FAILED/BLOCKED record by *rewriting* it is never permitted: the terminal file is created
exclusively; only a **new event** (RETRY_BEGAN) may follow a BLOCKED terminal, and then it is a new attempt with its
own terminal record `terminal-<attempt>.json`. **[needs a ruling]** whether "terminal absorbing" admits RETRY_BEGAN after
BLOCKED (an engineer's call: easier to say BLOCKED is absorbing and retry = new key; this file recommends the stricter
simpler rule below).

**Recommendation (opinionated): make BLOCKED and FAILED both strictly absorbing and define "retry" as "new request key
with the same content, which is a new run".** Then there is exactly one resume case (interrupted *before* consumption),
exactly one refusal reason for everything else, and the state machine has no back-edges. The only cost is that an
unchanged BLOCKED request needs a new key, which is acceptable because a BLOCKED run rarely has an unchanged cause.
Keep the weaker attempt-numbered retry as a rejected alternative recorded in the research.

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| Written retry/resume/re-run decision table (above), exposed as a pure function `classify_resubmission(log, consumption, request) -> {REUSE, RESUME, CONFLICT, REFUSE_*}` | Table stakes | Med | **New** | event replay |
| Resume-before-consumption with manifest-drift refusal | Table stakes | Med-High | **New** | immutable manifest |
| Post-consumption interruption seals FAILED without repeating side effects; test counts transport calls via fixture and asserts zero on resume | Table stakes | Med-High | **New**; call-counting fake exists as pattern in demo1b tests [assumption] | recorded fetch fixture |
| Crash matrix: inject a crash at each of the N write boundaries and assert the derived state and the allowed next action | Table stakes | High | **New** (generalises demo1b's single documented window) | injected writer |
| Exclusive-sequence event files as the only concurrency control (no OS locks) | Differentiator | Low | **New** on an **existing** primitive | -- |

**Anti-features:** automatic or background retry; exponential backoff (no time-based behaviour on fixtures); "resume
from step N" flags; resuming after consumption to "finish the job"; deleting a `.tmp` or a half run to allow a retry;
any rule that lets a FAILED run be re-opened.

## Category: LIVE-ENTRY (demo3 layer wired to the v4.1 read-only transport, fixture-proven only)

**What exists.**
- demo3 layer takes **fixture manifest content** (`records`, `supplied`) and builds acquisition from stub seams
  (`demo3_fixture_run._acquire`, `:385-422`); it has no transport.
- The v4.1 live path (`demo1b_evidence_acquisition.run_live_assessment`) wires the **demo1a** collectors/evaluators to
  `RetainingFetch` over a GitHub fetch, with 4 repository paths (`README.md`, `SECURITY.md`, `CODEOWNERS`,
  `.github/workflows/ci.yml`, `demo1b_run.py:124-129`) and a retained-response writer
  (`demo1b_evidence_acquisition.py:96-97,996`). The demo1a layer evaluates a different, smaller control surface than
  the 21-control demo3 layer [assumption: not re-verified in this pass; the v5.0 FEATURES file's W1 note says 21
  controls refuse at applicability in demo1a].
- demo1b's transport is `make_fetch(token_provider=..., clock=...)` (`demo1b_run.py:631`), "List A paths only" is the
  existing path constraint [assumption: I did not open the transport module to confirm the List A definition; the
  milestone brief names it].

**What is new.** A live entry that (a) builds the demo3 **repository-class** records from the transport's retained
responses instead of from a manifest, (b) leaves the other five classes to come from the supplied/manifest seams or to
be reported `SOURCE_UNAVAILABLE`/`NOT_ATTEMPTED` in `source_accounting`, (c) is proven against **recorded** responses.

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| **Recorded-transport fixture**: a `fetch` callable replaying committed HTTP-shaped responses keyed by URL, failing the test on any URL not recorded or not in List A | Table stakes | Med | **New** fixture; the `fetch: Callable[[str], object]` seam it plugs into **exists** (`demo1b_run.py:430,631`) | `demo1b_github_transport.make_fetch` signature; `tests/fixtures/demo1b/` [assumption: layout] |
| **Adapter**: retained responses -> demo3 plain records (`_plain_record` shape: id, class, source, method, `recorded_at_utc`, `content_sha256`) with the `fixture:` source prefix problem resolved | Table stakes | High | **New.** Hazard: `SOURCE_NAMES_NO_SINGLE_SLOT` and `FIXTURE_SOURCE_PREFIX` checks (`demo3_fixture_run.py:286-307`) are written for fixture sources; a live-derived record would not carry the fixture prefix, so either the demo3 check is parameterised (touches a pinned, certified file) or the adapter rewrites source strings (a fabrication risk). **Needs a ruling before planning** | `demo2_evidence_acquisition.FIXTURE_SOURCE_PREFIX`, `demo3_fixture_run.source_slot_problems` |
| **Path allowlist enforced at the service boundary** (List A only; any other path is a named refusal before the fetch is called), with a negative control test | Table stakes | Low-Med | Pattern **exists** (`REPOSITORY_ACQUISITION_PATHS` pinned by a test mirror, `demo1b_run.py:120-129`); **new** for the demo3 21-control path set | transport |
| **Hard no-live guard**: the live-entry function refuses unless handed an injected fetch; the CLI has **no** mode that constructs `make_fetch`, reads the credential env var, or names a real target. A test greps/AST-checks the module for `os.environ` and for the transport constructor | Table stakes | Med | **New.** (Remember CLAUDE.md: a "mitigate" must name a test; this one needs a task that writes it.) | `demo1b_run` is the only module that reads the credential (`:1-9`); the new module must not |
| Request mode `recorded-transport` exists in the contract and is the only transport mode the CLI accepts in v6.0; `live` is a reserved enum value that always yields BLOCKED `LIVE_MODE_NOT_AUTHORIZED` | Table stakes | Low | **New** | CLAUDE.md § Scope (unamended) |
| Parity test: for one target, fixture-manifest run and recorded-transport run produce byte-identical `control_accounting` where the evidence bytes are equal | Differentiator | Med | **New**; demo1a's replay equality test is the model (`:84-100`) | volatile pointer allowlist |
| Retained-response linkage: each evidence record cites the retained response id/digest | Differentiator | Med | Writer **exists** (`demo1b_retained_response_writer`, `RetainingFetch`) | -- |

**Anti-features:** any `--live` flag or env-driven switch; reading `GITHUB_*`/credential environment variables from the
service; constructing the real transport in the service module; a "dry-run that really makes one HEAD request";
re-pointing `demo1b_run.py` constants (they are the v4.1 consumed authorization and the v4.1 audit marker refuses every
start after close, `:238-244`); fetching beyond List A "to discover" what is missing; following redirects off-host.

## Category: GATE (closing blocking human checkpoint)

CLAUDE.md § Human checkpoints binds this: never satisfied by agent text, never auto-approvable, a partial ruling closes
only the part ruled on, and the correct record for an unperformed checkpoint is that it has not been performed.

| Feature | Class | Complexity | Existing vs new | Dependencies |
|---|---|---|---|---|
| Review packet: what was built, the state table, the retry/resume table, the terminal record schema, the crash matrix result, the list of fixtures, the explicit list of things *not* done (no live run, no amendment) | Table stakes | Low-Med | Pattern **exists** (Phase 27/31/38 gate records) | prior gate records [assumption: not read] |
| Questions put to the developer through the orchestrator's own `AskUserQuestion`, answers recorded verbatim, committed alone, no subagent relay | Table stakes | Low | **Exists** as process (start rulings file `:11-16`) | -- |
| Gate test that parses the ruling record for the verbatim selections and fails while the checkpoint is unperformed ("rehearse answered forms in memory before asking" per project memory) | Table stakes | Med | Pattern **exists** (Phase 38/39 gate tests) | -- |
| Items explicitly deferred to the developer: whether a run authorization or Scope amendment is next, DEMO-5; the gate may not prepare a run command | Table stakes | Low | Q6 | -- |

**Anti-features:** preparing a run request or an executable command; drafting an amendment text for CLAUDE.md in this
milestone; auto-approval under `workflow.auto_advance`; the gate "recommending" in a form that reads as a ruling.

## Cross-cutting dependencies

```
SHARD (first) -> everything (every later phase runs the six-shard full suite)

CONTRACT:request schema -> plan validation -> authority check -> target/SHA binding -> manifest
LIFECYCLE:event log + state table -> (needed by) IDEMPOTENCY, RETRY/RESUME, TERMINAL
TERMINAL:accounting schema -> (needed by) LIVE-ENTRY terminal paths, GATE review packet
IDEMPOTENCY:request_key/digest + authorization consumption record -> RETRY/RESUME rules
RETRY/RESUME rules -> crash-matrix tests -> LIVE-ENTRY (call-count assertion on the recorded fetch)
CONTRACT + LIFECYCLE + TERMINAL + IDEMPOTENCY + RETRY -> LIVE-ENTRY -> GATE
```

Hidden coupling worth stating to the roadmapper: the sealed terminal record must be designed **before** the event log's
file layout is frozen (the log's last event cites the terminal record's digest), and the consumption record format must
be fixed before the crash matrix is written.

## MVP recommendation (ordering within the milestone)

1. SHARD (ruled first).
2. CONTRACT + LIFECYCLE core: request schema, state table, event log, immutable manifest, exit table. Pure/in-memory
   state machine first; persistence second.
3. TERMINAL: schema, 21-row accounting, seal-on-every-path, cardinality quarantine tests (I1-I6).
4. IDEMPOTENCY + SINGLE-USE: key/digest, consumption record, authority check, expired/consumed refusals.
5. RETRY/RESUME rules + crash matrix (do not skip; it is where the "duplicate side effects" exit criterion is actually
   proven).
6. LIVE-ENTRY on recorded fixtures.
7. GATE.

**Defer / out:** HTTP, UI (DEMO-6), reporting/score/export (DEMO-5), review dispositions (DEMO-7), AA4/Bluto recovery,
setting any EMS value, GATE-02's draft amendment.

## Items that need a developer or planner ruling before requirements are final

1. Whether the service may call the certified writer's private `_atomic_write_bytes` (precedent: `demo3_fixture_run.py:729`
   does) or a public wrapper is added to a certified file.
2. Attempt-numbered retry vs strictly-absorbing BLOCKED (this file recommends strictly absorbing).
3. The consumption point (this file recommends "after all network-free validation, before the first side effect"),
   which is a **new** decision parallel to demo1b's open "started point" ruling (`demo1b_run.py:16-19`).
4. How the live-entry adapter satisfies demo3's fixture-prefix source check without fabricating a prefix.
5. Whether the rejected-request journal is in scope (it is a write the exit criteria do not require).
6. Name and location of the service run root and the matching `.gitignore` coverage. Memory notes warn `.gitignore` is a
   pinned population path and in-repo temp directories break whole-repo walkers; the root should be an injected
   argument defaulting under the already-ignored `evidence/` tree (check before assuming).

## Sources and confidence

All HIGH confidence (read directly) unless noted.
- `src/hayes_verify/demo1b_run.py:1-708` (consumption record, started-point, crash window disclosure, exit codes).
- `src/hayes_verify/demo1a_run_entrypoint.py:1-132,370-570,572-857` (stage refusal sealing, clock refusal, run id, replay).
- `src/hayes_verify/demo3_fixture_run.py:1-761` (assembly/output predicate chains, exact-21 check, atomic seal, no
  refusal record).
- `src/hayes_verify/fixture_package_launcher.py:1-70` (CLI and refusal-code-only output).
- `src/hayes_verify/aa4_run_orchestration.py:1-150`, `src/hayes_verify/aa4_run_record_sink.py:1-200`,
  `schemas/aa4_sealed_run_record.schema.json:55-85` (AA4 shape, tiers, 3/5 cardinality, exclusive write).
- `src/hayes_verify/demo1a_contracts.py:270-309` (six outcomes, three run statuses, success-word ban).
- `src/hayes_verify/demo2_evidence_acquisition.py:195-235` (missing-source codes).
- `src/hayes_verify/demo1b_evidence_acquisition.py:625-665,898-967` (governed-stop behaviour, exit codes).
- `.planning/v6.0-MILESTONE-START-RULINGS.md`, `.planning/RESHARD-RULINGS-2026-10-13.md`, `.planning/PROJECT.md:19-49`,
  roadmap `## DEMO-4` (`EMS_Hayes_Verify_..._Roadmap_2026-09-09.md:385-393`, explicitly non-normative).
- MEDIUM/LOW: **[pattern]** items are general run-service conventions (idempotency-key conflict semantics, event-sourced
  state, intent-before-action); no external sources were consulted in this pass.
- Not read (assumptions): `demo1a_assessment_package_writer.py` body, `demo3_control_collectors.py`,
  `demo3_control_evaluators.py` bodies beyond grep hits, `demo1b_github_transport.py` (List A definition),
  `demo1b_retained_response_writer.py`, any test file, Phase 38 run-request record.
