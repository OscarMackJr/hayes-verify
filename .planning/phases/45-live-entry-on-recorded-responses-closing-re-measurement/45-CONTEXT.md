# Phase 45: Live Entry on Recorded Responses & Closing Re-measurement - Context

**Gathered:** 2026-10-31
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase makes the 21-control demo3 layer reachable from the existing transport's fetch seam by
"retain, then evaluate" (start ruling Q9, LIVE-01..04), proven on recorded responses only. It then
ends with the SHARD-05 closing re-measurement of all six shards at one frozen commit. It delivers:
- stage 1: responses read through the transport's fetch seam, with the opener injected, and retained
  with their content;
- stage 2: the demo3 chain, unchanged, run over the retained copy, with every record bound one-to-one
  to a retained response by digest;
- an outer record: the manifest records the digest of the retained set, and through it the true origin
  of every evidence record;
- a named gate showing:
  - no network call is reachable in tests;
  - the one `-m` command has no mode that starts a live read;
  - the same code path runs below the opener seam;
  - the four classes with no live transport stay disclosed supplied artifacts;
- a new record of all six shards measured again at one frozen commit (SHARD-05).

**Under CLAUDE.md § Scope** (start-ruling Scope note, `.planning/v6.0-MILESTONE-START-RULINGS.md:219-221`):
- stage 1 is never run against a target;
- every response comes from the recorded corpus through an injected opener, under the netblock;
- no live read, push, merge, dispatch, activation or promotion happens in this phase.

**Not part of this phase:** Phase 46, the closing gate and its review packet. Building the List B
transport paths (branch protection, rulesets, PRs, alerts and the rest) is not part of this phase either.
The transport allowlist stays byte-unchanged (LIVE-01).

**Placement in the phase.** The SHARD-05 measurement is the last code-free step. Any code change after
its frozen commit voids it and forces a repeat (ROADMAP).

</domain>

<decisions>
## Implementation Decisions

On 2026-10-31 the developer selected D45-01..D45-12 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are in
`45-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

The rationale below paraphrases each option as it was offered; none of it is the developer's own
words. "(Recommended)" marks the orchestrator's recommendation, and selecting it is the developer's
ruling. Every selection in this phase was the recommended option, and no free-text notes were given.

The code facts the options cite came from a read-only codebase scout, a subagent, run before the area
selection. Its file:line references are inputs for the researcher and planner to confirm, not rulings.

### Retained set
- **D45-01 The retained set is a supplied input, bound in the manifest at acceptance.**
  - Stage 1 is its own step, run before any run. It writes a retained set (`RESP-nnnn` body + json),
    reusing `demo1b_retained_response_writer`.
  - The run takes the retained set as an input and binds its digest in the manifest at acceptance, as
    `fixture_corpus_sha256` is bound.
  - Both `_acquire_document` and `_rebuild_document` run stage 2 over the retained set. No fetch happens
    after consumption.
  - The write-once manifest and resume's re-verification of every binding (D44-10) are kept.
  - **This supersedes R44-05's "fetch in `_acquire_document`"** (`44-RULINGS-RESEARCH.md:93-94`). The
    replay half of R44-05 stands: the D44-16 counted acquisition seam now runs stage 2. The docstrings at
    `run_service_entry.py:314` and `:319` that say "Phase 45 puts the real fetch here" must be updated.
- **D45-02 Both digests are proven, chained.**
  - Each retained response's `body_sha256` is verified against its stored body bytes.
  - The base64 content decoded from that body must hash to the demo3 record's `content_sha256`.
  - These are two named equalities: retained body to decoded content, and decoded content to the record.
  - A blob that does not decode to UTF-8 text is refused with its own code. It is never coerced.
- **D45-03 The seal check plus a static gate enforce "never the inner document without the outer
  record" (LIVE-03).**
  - `_seal` refuses a package whose retained-set binding differs from the manifest's. The refusal is
    FAILED with its own code.
  - A static gate pins that stage 2 is the only src caller of the demo3 build on the retained path.
  - A planted document without the outer record must be refused. This is SC3's failing test.
- **D45-04 One manifest field, always present, null when there is no retained set.**
  - The field is something like `retained_set_sha256`. It holds a 64-hex digest for a retained-replay
    run and null for a fixture-only run. The schema requires the key.
  - The change sets `MANIFEST_FIELDS` from 12 to 13 (`run_service_chain.py:104-118`). It also changes the
    closed `schemas/run_service_manifest.schema.json` and `run_service_recovery.DRIFT_BINDINGS`, so resume
    re-checks the field.
  - Existing fixture manifests gain the null key.
  - The planner names every Phase 42-44 test this touches, as the 42/43 rule requires
    (42-CONTEXT:170, 43-CONTEXT:60,340). Any other manifest edit is a new developer stop.

### Evidence coverage and target
- **D45-05 Every slot is filled from a retained response or a fixture, and each record states its
  origin.**
  - Stage 2 materialises a demo3 fixture manifest. Blob slots get `fixture:`-aliased records, bound one
    to one to retained responses. The demo3 acquisition refuses any source that is not `fixture:`, which
    is why the aliases are needed.
  - Every other slot keeps its supplied or fixture content unchanged.
  - The outer record lists the true origin of each evidence record. The origin is either
    RETAINED_GITHUB_RESPONSE with its response id, or FIXTURE_SUPPLIED.
  - The demo3 chain runs unchanged, and no List B path is built.
  - With the allowlist unchanged, only REPOSITORY_BLOB_AT_PINNED_SHA slots can be served: controls 011,
    017, 033, 039 and 042 (scout: `tests/demo3_run_request_endpoints.py:182-193`).
- **D45-06 The proof uses the existing real RiskMVP corpus. No recording is fabricated.**
  - The corpus is `tests/fixtures/demo1b/transport/recorded_responses.json`, used as it is. It holds five
    URLs at commit `42aa...`: repo, commit, tree, the README blob and the ci.yml blob.
  - The materialised manifest targets RiskMVP at `42aa...`.
  - The blob slots the corpus can serve are bound to it. Other slots stay supplied or fixture, and say
    so.
  - New check: a retained-replay run's request target must equal the retained set's target. R43-10
    makes no request-versus-fixture target check, and this decision does not change that for
    fixture-only runs.
- **D45-07 The per-record origin list lives inside the retained set.**
  - The retained set carries an index file. It maps each evidence record id to its origin: a retained
    response id plus `body_sha256`, or FIXTURE_SUPPLIED with the fixture corpus digest.
  - `retained_set_sha256` covers the index, so the manifest's one new field binds it.
  - There is no second manifest field.

### Module placement, names and mode
- **D45-08 No new src module imports the transport.**
  - Stage 1 is driven only from tests: `RecordedOpener` from `tests/demo1b_recorded_github.py`, under
    the netblock. It composes existing src that is byte-pinned and unchanged: `make_fetch` with an
    injected opener, plus `RetainingFetch`.
  - No network sweep is edited. `test_every_run_service_module_closure_is_network_free` stays as it is.
  - New src is stage 2 only, as `run_service_*` code. It is network-free and passes the existing gates.
  - "No live mode" is therefore structural.
- **D45-09 One new module, `src/hayes_verify/run_service_retained.py`, with these permitted count bumps.**
  - The module holds the retained-set reader and verifier (digests, origin index, the UTF-8 refusal) and
    the materialiser.
  - Permitted bumps:
    - the module-scope tripwire, from 59 to 60, in the module's own commit
      (`tests/test_demo1a_profile_boundaries.py:1154`, plus its `new_since_phase_23` set);
    - `ENTRY_FIRST_PARTY`, from 7 to 8, and `MEASURED_CLOSURE`, from 17 to 18
      (`tests/test_run_service_entry_gates.py:60-91, :391`);
    - the `MANIFEST_FIELDS` bump from 12 to 13 that D45-04 already covers.
  - Any other count change is a new developer stop.
  - The name avoids the discovery tokens `live_evaluat` and `run_evaluation`.
- **D45-10 One optional flag, and no mode field anywhere.**
  - `main` gains one optional flag, for example `--retained-set DIR`, taking the closed parser from seven
    flags to eight. With the flag, the run is a retained replay; without it, the run is fixture-only.
  - No request, authorization or manifest mode field is added. That settles research disagreement D7
    against both FEATURES' reserved `live` value and ARCHITECTURE's mode enum.
  - A mode-enumeration test pins three things:
    - the closed flag set;
    - the closed request schema;
    - that no src module outside the byte-pinned demo1b set imports the transport.

### SHARD-05 closing re-measurement
- **D45-11 `--phase` is added to `measure-record`, with a new record and a new judge.**
  - The tool edit is one additive change: a `--phase` argument whose default is `"40"`
    (`scripts/suite_shard_tools.py:517`). A test proves the Phase 40 record still rebuilds byte for byte.
  - The new record is `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json`. It names the frozen commit
    that the gate's review packet will cite.
  - A new judge test is pinned to that path and commit. It is committed after the measurement, outside
    the measured tree, as the Phase 40 judge explains (`tests/test_suite_shard_six_measurement.py`).
- **D45-12 A ceiling hit is reported; an unexpected failure stops the phase.**
  - Phase 45 does no re-sharding. D40-14's reassignment does not apply here.
  - A shard at or over 3600 s is written into the record as measured and flagged for the gate. It is
    never adjusted.
  - A failed id outside the 13 `EXPECTED_FAILED_IDS`, or any error, stops the phase for a developer
    ruling before any record is written. Nothing is edited to make the run pass.

### Claude's Discretion
- The retained-set directory layout, and how `retained_set_sha256` is computed over the bodies, the
  json files and the origin index. This must be deterministic and must be pinned by a test.
- The new refusal codes' names, within the existing code conventions, including the UTF-8 refusal, the
  seal-time mismatch and the target mismatch.
- Which control slots the README and ci.yml blobs serve. This is derived from the slot map, never
  forced to fit.
- The crash-matrix and completeness rows needed for the retained path, as long as they are additive and
  every new write boundary is covered.
- The plan breakdown and its waves. Every plan edits the shard manifest and the estimates file, so plans
  run serially with one pytest process at a time, as in Phases 43-44.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.0-MILESTONE-START-RULINGS.md`: Q9 "C: retain, then evaluate" (:157-168), Q11 (:182-195),
  Q12 (:198-205), the Scope note (:219-221) and Q14 (:254).
- `.planning/REQUIREMENTS.md`: LIVE-01..04 (:116-125) and SHARD-05 (:48-50).
- `.planning/ROADMAP.md` § Phase 45: the goal and SC1-SC5.
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-RESEARCH.md:93-94`: R44-05,
  whose fetch half D45-01 supersedes.
- `.planning/phases/42-*/42-CONTEXT.md:170` and `.planning/phases/43-*/43-CONTEXT.md:60,340`: the
  retained digest as its own manifest field, and the rule that any other manifest edit is a new stop.
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-CONTEXT.md:177,330`: the D44-16
  counter and D44-10 resume re-verification.
- `.planning/research/v6.0/SUMMARY.md:98` (D7), `:154-155`, `:215` and `:233`, and
  `.planning/research/v6.0/ARCHITECTURE.md` s4.4 (:211-239), finding 0.4 (:24-36) and :207-209. These
  are design input only. D45-08 and D45-10 settle the parts they disagree on.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` § Record (:182-242) and § Re-sharding rule
  (:244-257, which D45-12 suspends for this phase).

### Code to change or pattern from
- `src/hayes_verify/run_service_entry.py`: `_acquire_document` (:314), `_rebuild_document` (:319), the
  acquisition call (:1269), `run` (:1338), `submit_request` binding (:1388-1397), and `main` and its
  parser (:1594, :118-135).
- `src/hayes_verify/run_service_chain.py`: `MANIFEST_FIELDS` (:104-118) and `manifest_for` (:176-214).
  Also `schemas/run_service_manifest.schema.json`.
- `src/hayes_verify/run_service_recovery.py`: `DRIFT_BINDINGS` (:130-152).
- `src/hayes_verify/demo3_fixture_run.py`: the manifest keys (:91-117), `fixture_corpus_sha256` (:155),
  `source_slot_problems` (:286), `_plain_record` (:357) and `build_document` (:509). These are unchanged
  and are the pattern to follow.
- `src/hayes_verify/demo1b_github_transport.py`: the allowlist (:46, :78-83, :157-162), `Fetch`/`Opener`
  (:118-119), `github_get` (:239-279), `make_fetch` (:282-293) and `read_blob` (:378-448). These are
  unchanged and are used only from tests.
- `src/hayes_verify/demo1b_retained_response_writer.py`: `PROVENANCE_FIELDS` (:42-53), `retain_response`
  (:143) and `RetainingFetch` (:180).
- `src/hayes_verify/demo1b_retained_response_replay_provider.py`: `RetainedResponseReplay` (:75).
- `src/hayes_verify/demo2_evidence_acquisition.py`: the six classes (:140-147),
  `SUPPLIED_EVIDENCE_SOURCE_CLASSES` (:148) and the `fixture:` check (:634-640).
- `tests/demo1b_recorded_github.py`: `RecordedFetch` (:61) and `RecordedOpener` (:113).
- `tests/fixtures/demo1b/transport/recorded_responses.json`: the real corpus (D45-06).
- `scripts/suite_shard_tools.py`: `measure-record` (parser :874-885, body :643-848, the hard-coded
  phase at :517, `EXPECTED_FAILED_IDS` at :249 and :521, and `union_problems` at :401-407).

### Gates, tests and tripwires
- `tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` (:103) and
  `::test_service_modules_spell_no_discovery_token_and_no_outcome_token` (:141).
- `tests/test_run_service_entry_gates.py`: `ENTRY_FIRST_PARTY` (:60-70), `MEASURED_CLOSURE` (:72-91),
  :368, :391, :396 and :495.
- `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  (:1056, :1125-1154).
- `tests/test_run_service_pins.py` (`PINNED_COUNT = 45`, the prefixes). A new module must NOT use an
  `aa4_`, `demo1a_`, `demo1b_`, `demo2_` or `demo3_` prefix.
- `tests/test_demo1b_github_transport.py` (:51, :109, :955, :1366) and
  `tests/test_demo3_run_request_endpoints.py::test_the_transport_digest_is_bound` (:156). Together these
  pin the allowlist byte-unchanged (SC1).
- `tests/test_demo1b_phase30_governance.py` (:52-54, :705, :791), `tests/aa4_suite_netblock.py` (:141)
  and `tests/test_aa4_suite_offline.py` (:559).
- `tests/test_suite_shard_six_measurement.py` (:37, :47) and `tests/suite_shards.json`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `make_fetch(token_provider, clock, opener=...)`: injecting `RecordedOpener` runs the real allowlist
  checks, token check, Request build, `classify_response` and typed-read decoding. Only the socket call
  is replaced. This is "the same code path below the opener seam" (LIVE-04).
- `RetainingFetch` and `retain_response`: they already write `RESP-nnnn.{body,json}` with
  `body_sha256` per response.
- `RetainedResponseReplay`: it serves each artifact once, in order, and refuses a set that is not
  contiguous.
- `build_document` takes a fixture directory and writes nothing. Stage 2 can call it unchanged on a
  materialised manifest.
- `SuppliedArtifactSeam` for the four classes with no live transport: SERVICE, ORGANIZATIONAL,
  APPLICATION and EMS.

### Established Patterns
- Write-once manifest at acceptance; digests bound beside `fixture_corpus_sha256` (D43-02).
- The counted acquisition seam (D44-16) and the uncounted rebuild seam, both looked up by name at
  call time.
- Closed schemas with `additionalProperties: false` (D41-14), and the closed `main` parser.
- In-memory RED legs. Each disarm is held on a second `pytest.MonkeyPatch()`, and ImportError never
  counts. Never `with ... as monkeypatch:`.
- Additive test commits. A non-additive edit must be named line by line in the plan and verified by an
  edit-check script.

### Integration Points
- The entry imports `run_service_retained`. Both seams call stage 2. `_seal` gains the D45-03
  retained-binding check.
- Resume drift (`_resume_drift`, entry :834) re-checks `retained_set_sha256` through `DRIFT_BINDINGS`.
- The crash matrix and recovery tables gain rows for any new write boundary.
- `tests/suite_shards.json`: every new test file is assigned to a shard in its own commit.

### Traps (avoid)
- Importing the transport from any `run_service_*` module fails the network sweep (D45-08).
- Names spelling `live_evaluat` or `run_evaluation` trip the Phase 15 discovery-token collision. After
  adding a module, run all `tests/test_demo0_*.py`.
- `body_sha256` hashes the raw JSON body, which carries base64 content; `content_sha256` hashes the
  decoded text. Do not equate them directly (D45-02).
- The fixture targets `owner/repo`, while the transport serves only RiskMVP (D45-06).
- Committed src that differs from HEAD fails `test_every_swept_src_file_matches_its_head_blob`. Commit
  src before any crash-matrix or gate run.
- `measure-record` refuses any failed set but the 13 expected ids. Never edit them to fit (D45-12).
- Do not edit `.gitignore`, which is a pinned population path, and use no in-repo `--basetemp`.

</code_context>

<specifics>
## Specific Ideas

- Record each evidence record's origin honestly. A slot that the transport cannot serve is labelled
  FIXTURE_SUPPLIED, never presented as retained (D45-05, D45-06).
- The SHARD-05 record names the exact frozen commit that Phase 46's review packet will cite (D45-11).

</specifics>

<deferred>
## Deferred Ideas

- Building the List B transport paths (branch protection, rulesets, GraphQL PRs, alerts, environments,
  licence, SBOM, community profile). This would change the allowlist, so it is a future milestone and
  not part of this phase.
- A labelled-synthetic recorded corpus that covers all five blob controls (D45-06 option 2, not
  selected).
- A reserved `live` request value or a mode enum (D45-10 options 2 and 3, not selected).

</deferred>

---

*Phase: 45-live-entry-on-recorded-responses-closing-re-measurement*
*Context gathered: 2026-10-31*
