---
phase: 30-live-transport-proven-offline
plan: 04
subsystem: infra
tags: [github-rest-api, evidence-acquisition, provider-seam, tdd, sec-23-01, netblock]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline
    plan: 01
    provides: src/hayes_verify/demo1b_github_transport.py (read_repository/read_commit/read_tree/
      read_blob, classify_response, TransportRefusedError), tests/demo1b_recorded_github.py
      (RecordedFetch/RecordedOpener over the byte-pinned corpus), the SEC-23-01 pin at 37
  - phase: 30-live-transport-proven-offline
    plan: 02
    provides: tests/test_demo1b_phase30_governance.py (_PHASE_30_MODULE_IMPORTS,
      PHASE_30_MODULES_LANDED, _SANCTIONED_TEST_HELPER_IMPORTS -- this plan adds two rows/entries
      to each rather than a new checker function)
  - phase: 30-live-transport-proven-offline
    plan: 03
    provides: the SEC-23-01 pin at 38 (this plan takes it to 40)
provides:
  - The live repository-evidence seam (TRANSPORT-01): LiveRepositoryEvidenceSource, commit ->
    tree -> blobs at one pinned SHA, never a ref, fitting RepositoryEvidenceProvider's four-key
    envelope exactly
  - The live platform-evidence seam (TRANSPORT-02): LivePlatformEvidenceSource, EMS-CTRL-022 from
    the repository-metadata endpoint (D30-03) and EMS-CTRL-042 from commit -> tree -> workflow
    blobs (D30-04), fitting PlatformEvidenceProvider's two-key envelope exactly
  - TRANSPORT-05 for both seams: every 403/404/429/truncated/drifted/malformed condition becomes
    a named read_error, never absence, fetched once, never retried
  - Every live record's digest recomputed from the bytes actually read, never a GitHub-declared
    field, and validated against the frozen live evidence_record def
  - D30-06 SEC-23-01 pin bumped to 40, the third and fourth of the seven pre-registered demo1b
    modules landed in one commit
affects: [30-05, 30-06, 30-07, 30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Digest-recompute-never-trust, ported to both live records: hashlib.sha256 over the blob
      bytes actually read (repository provider, CTRL-042 workflow blobs) or over
      json.dumps(document, sort_keys=True) (CTRL-022 repository metadata) -- never a GitHub sha
      or declared digest field."
    - "Classify-before-catch (Pitfall 2): every HTTP/body condition is named by
      demo1b_github_transport's typed reads (read_commit/read_tree/read_blob/read_repository)
      before either provider's try/except is ever reached; the except clauses exist only for a
      raised TransportRefusedError and, as the last layer only, any other exception -- never the
      sole classification mechanism."
    - "Class-not-mechanism (Pitfall 4, T-30-39): PLATFORM_EVIDENCE_SOURCE_CLASS is a module-local
      constant the platform provider's own record builders stamp explicitly, even though
      CTRL-042's workflow-blob reads share the identical commit -> tree -> blob mechanism the
      repository provider uses -- the class is never inferred from which transport call produced
      the bytes."
    - "First-read_error-anywhere-fails-whole (TRANSPORT-05): both seams return the full failure
      envelope (no partial records, no missing_paths) the instant any transport read along their
      walk reports a read_error -- a truncated listing or a mid-walk 403 is never partially
      acquired and never silently read as absence."

key-files:
  created:
    - src/hayes_verify/demo1b_live_repository_evidence_provider.py
    - src/hayes_verify/demo1b_live_platform_evidence_provider.py
    - tests/test_demo1b_live_repository_evidence_provider.py
    - tests/test_demo1b_live_platform_evidence_provider.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions:
  - "Both providers implemented exactly to the plan's own § Pre-registered design: five-check
    precondition validation on the repository provider's acquisition_paths, the platform
    provider's two-record CTRL-022/CTRL-042 composition, and the D30-06 pin/governance edits --
    no design choice left to this executor's discretion."
  - "Genuine RED was produced for both modules by temporarily moving each completed module out of
    src/hayes_verify/ (to the session scratchpad, never git rm/git clean) rather than fabricating
    a failing transcript, since both modules and their tests were written together from the
    plan's own fully-specified design and the first real run against each completed pair was
    already green (no bug found in either module). The one genuine bug caught before any commit
    was in a test file, not production code: see Deviations below."
  - "The schema-validation tests (test_every_record_validates_against_the_frozen_live_evidence_
    record_def in both files) wrap the $defs/evidence_record sub-schema in an absolute
    {\"$ref\": f\"{package_schema_id}#/$defs/evidence_record\"} resolved through
    demo1b_contracts.build_registry, rather than handing the bare sub-schema dict to
    Draft202012Validator directly -- a base-less sub-schema is Unresolvable for its own relative
    $ref into demo1a_contract_defs.schema.json (the exact $ref vacuity trap demo1b_contracts.py's
    own docstring warns about)."

patterns-established:
  - "Both providers reuse the transport module's typed Read (response, value, read_error) tuples
    directly rather than re-deriving classification: a provider's own try/except is only ever the
    last-layer catch for TransportRefusedError and truly unexpected exceptions, never the
    mechanism that names an HTTP or body condition."

requirements-completed: [TRANSPORT-01, TRANSPORT-02, TRANSPORT-05]

# Metrics
duration: ~90min
completed: 2026-09-28
---

# Phase 30 Plan 04: Live Transport, Proven Offline Summary

**Two live evidence provider seams -- repository (commit -> tree -> blob) and platform
(CTRL-022 repository metadata, CTRL-042 workflow blobs) -- fitting the existing demo1a Protocol
envelopes exactly, with every acquisition failure a named read_error, never absence, never
retried; 29 tests, genuine RED via temporarily-absent modules, SEC-23-01 pin at 40.**

## Performance

- **Duration:** ~90 min (not instrumented with a start-time capture this session)
- **Completed:** 2026-09-28
- **Tasks:** 3/3
- **Files modified:** 7 (4 created, 3 edited)

## Accomplishments

- `src/hayes_verify/demo1b_live_repository_evidence_provider.py`: `LiveRepositoryEvidenceSource`
  (`fetch`, `commit_sha`, `acquisition_paths`, all keyword-only), `__call__(self) -> dict`
  returning exactly `{"records", "missing_paths", "read_error", "commit_sha"}`. Walks
  `read_commit` -> its `commit.tree.sha` -> `read_tree` (recursive) -> for each sorted
  acquisition path, a matching `type == "blob"` tree entry is read with `read_blob` and becomes a
  record; an unmatched path goes to `missing_paths`. The first `read_error` anywhere returns the
  full failure envelope (no partial records, no missing paths).
  `LiveRepositoryEvidencePreconditionError` refuses at construction: a `commit_sha` not
  fullmatching `[0-9a-f]{40}`, a malformed `acquisition_paths` (not a tuple, empty, a non-str or
  empty entry, a duplicate, a leading `/`, a `\` or `\x00`, or a `""`/`.`/`..` segment).
- `src/hayes_verify/demo1b_live_platform_evidence_provider.py`: `LivePlatformEvidenceSource`
  (`fetch`, `commit_sha`), `__call__(self) -> dict` returning exactly `{"records", "read_error"}`.
  `EV-1001` from `read_repository` (CTRL-022, Metadata: read; an absent
  `security_and_analysis` block still yields the record, D30-03 disclosure); `EV-1002...` from
  `read_commit` -> `read_tree` -> every blob-typed entry directly under `.github/workflows/`
  ending `.yml`/`.yaml`, in sorted path order (CTRL-042, Contents: read).
  `PLATFORM_EVIDENCE_SOURCE_CLASS = "EMS_PLATFORM_EVIDENCE"` is stamped by this module's own
  record builders, never inferred from the shared commit -> tree -> blob mechanism (Pitfall 4).
- `tests/test_demo1b_live_repository_evidence_provider.py`: all 15 pre-registered named tests,
  including the exact fixture-shaped envelope over the recorded corpus, the four-position
  rate-limit/forbidden/not-found/truncated/sha-drift/malformed-body classification sweep, the
  never-raises-for-TransportRefusedError-or-arbitrary-exception proof (with a token-shaped
  exception message confirmed absent from the read_error), the digest-recomputed-from-bytes
  positive control, and the zero-argument call-signature check.
- `tests/test_demo1b_live_platform_evidence_provider.py`: all 14 pre-registered named tests,
  including the CTRL-022-reads-only-the-ruled-endpoint check, the workflow-path filter's five
  planted non-matching shapes (a subdirectory file, a non-yaml file, a file outside
  `.github/workflows/`, a differently-spelled directory, and a `tree`-typed entry sharing the
  yaml name), the CTRL-042-is-platform-not-repository class check, and the same
  classification/never-raises/digest/zero-argument proofs as the repository file.
- `tests/test_demo1a_profile_boundaries.py`: D30-06 SEC-23-01 pin bumped from 38 to 40 (two
  modules land together), `new_since_phase_23` gains
  `demo1b_live_repository_evidence_provider.py` and `demo1b_live_platform_evidence_provider.py`;
  the edit is confined to the frozenset literal and the `len(outside) ==` assertion in
  `test_the_module_scope_figures_are_the_measured_set`.
- `tests/test_demo1b_phase30_governance.py`: adds both modules' rows to
  `_PHASE_30_MODULE_IMPORTS` (measured AST: repository provider reads `hashlib`, `re`, and
  `REPOSITORY_OWNER`/`REPOSITORY_NAME`/`read_commit`/`read_tree`/`read_blob`/
  `TransportRefusedError`/`Fetch` on `demo1b_github_transport`; platform provider reads
  `hashlib`, `json`, and the same set plus `read_repository`), appends both to
  `PHASE_30_MODULES_LANDED` (repository first), and adds both new test files'
  `{"demo1b_recorded_github"}` sibling-helper entry to `_SANCTIONED_TEST_HELPER_IMPORTS`.
  `test_every_phase_30_module_imports_only_its_pinned_allowlist` passes against both new rows
  with zero problems.
- Wave-4 sampling recorded: `tests/test_demo1b_*.py` (nine files, one invocation) reads
  `218 passed`; the task's own five-file `<verify>` (platform + repository + governance +
  transport + resolver) reads `71 passed`, matching the pre-registered `21 + 8 + 13 + 15 + 14`;
  all four P30-H9 frozen-bytes commands print their pre-registered output, confirming DEMO-1A and
  Phase 29 bytes remain byte-identical to the phase base commit; porcelain confirmed at `265`
  both before and after each commit.

## Task Commits

Each task was committed atomically:

1. **Task 1: The repository provider and its 15 tests** - no separate commit (per the plan's own
   instruction: Task 2 commits both modules together with the SEC-23-01 pin, so the count is
   exact at the commit that lands it, P30-H15).
2. **Task 2: The platform provider and its 14 tests, the SEC-23-01 pin at 40, two governance
   rows, one commit** - `b13efb62a7` (test)
3. **Task 3: Wave-4 frozen-bytes sampling** - `bdbee4f6f5` (docs)

This plan's own metadata (this SUMMARY.md) is committed separately, alone, per the objective's
instruction.

## Files Created/Modified
- `src/hayes_verify/demo1b_live_repository_evidence_provider.py` - the live repository-evidence
  seam, commit -> tree -> blob, TRANSPORT-01/05.
- `src/hayes_verify/demo1b_live_platform_evidence_provider.py` - the live platform-evidence seam,
  CTRL-022/CTRL-042, TRANSPORT-02/05.
- `tests/test_demo1b_live_repository_evidence_provider.py` - 15 named tests.
- `tests/test_demo1b_live_platform_evidence_provider.py` - 14 named tests.
- `tests/test_demo1a_profile_boundaries.py` - D30-06 SEC-23-01 pin, 38 -> 40.
- `tests/test_demo1b_phase30_governance.py` - two new module import-allowlist rows, the
  landed-module pin, and two new test files' sibling-helper entries.
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` - the RED and GREEN
  evidence for Tasks 1 and 2, and the wave-4 sampling record for Task 3.

## Decisions Made
Beyond the plan's own pre-registered § Pre-registered design and § Tests (which left no design
choice to this executor's discretion), three operational decisions were made and are recorded
above under key-decisions: (1) genuine RED was produced for both modules by temporarily moving
each completed module aside rather than fabricating a failing transcript, matching 30-03's
precedent; (2) the schema-validation tests resolve the frozen `evidence_record` def through an
absolute `$ref` wrapper rather than a bare sub-schema, avoiding the `$ref` vacuity trap
`demo1b_contracts.py`'s own docstring names; (3) the one genuine defect the test suite itself
caught before any commit was in the platform test file's own first draft (see Deviations below),
not in either production module.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Schema-validation test handed a base-less sub-schema to the validator**
- **Found during:** Task 1, first real run of
  `test_every_record_validates_against_the_frozen_live_evidence_record_def`
- **Issue:** The test's first draft passed
  `schemas[...]["$defs"]["evidence_record"]` directly to `Draft202012Validator(..., registry=...)`.
  That sub-schema's own `$ref: "demo1a_contract_defs.schema.json#/$defs/evidence_record_id"` is
  relative, and with no base URI it is `Unresolvable` through the registry -- a
  `jsonschema.exceptions._WrappedReferencingError`, not a real schema-validity failure.
- **Fix:** Wrapped the def reference in an absolute
  `{"$ref": f"{package_schema_id}#/$defs/evidence_record"}` (using the package schema's own
  `$id` as the base), resolved through the same registry -- the resolution now matches how
  `demo1b_contracts.schema_errors` itself validates a document against a named schema.
- **Files modified:** `tests/test_demo1b_live_repository_evidence_provider.py` (this fix was made
  before the file's first commit; the equivalent platform test was written correctly the first
  time, reusing the fixed idiom).
- **Verification:** Re-ran both provider test files; both schema-validation tests pass (`15
  passed`, `14 passed`), including their `fixture:`-sourced positive controls.
- **Committed in:** `b13efb62a7` (Task 2 commit; Task 1 made no separate commit per plan).

**2. [Rule 1 - Lint] Five `E501` line-too-long spots in the platform test file**
- **Found during:** Task 2, GREEN lint verification (`ruff check`)
- **Issue:** A tuple of five planted tree-entry dicts and a tuple of four `(RawReply, expected)`
  pairs each put single-line literal-heavy entries past the 100-column cap.
- **Fix:** Extracted a small `_entry(path, kind)` helper for the planted tree entries and split
  the `(RawReply, expected)` tuple across multiple lines -- test-file-only, no production code
  touched, no test behavior changed.
- **Files modified:** `tests/test_demo1b_live_platform_evidence_provider.py`
- **Verification:** Re-ran `ruff check` (`All checks passed!`) and the platform test file (`14
  passed`, unaffected by the reformatting).
- **Committed in:** `b13efb62a7` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (one test-file bug caught by the suite itself before any
commit, one lint-only reformat). Neither touched either production provider module.
**Impact on plan:** No scope creep; no change to any pre-registered test name, count, or figure.

## Issues Encountered
None beyond the two auto-fixed items above. Both provider modules passed against their own test
suites on the first real run (no production bug in either); genuine RED for both was still
produced honestly via temporary module absence, per 30-03's established precedent, never a
fabricated transcript.

## User Setup Required
None - no external service configuration required. No live credential, network access, or
`evidence/` write occurs in this plan; every test runs under the installed netblock against the
synthetic recorded corpus and in-memory mutations of it.

## Next Phase Readiness
- `LiveRepositoryEvidenceSource` and `LivePlatformEvidenceSource` are ready for 30-06's
  `demo1b_evidence_acquisition.py` orchestrator to compose as zero-argument seams, matching the
  same `RepositoryEvidenceProvider`/`PlatformEvidenceProvider` envelope shapes 30-05's retained-
  response replay providers must also reproduce.
- The SEC-23-01 pin is at 40, with both new modules in `new_since_phase_23`; the next new
  `demo1b_*` modules (30-05's `demo1b_retained_response_writer.py` and
  `demo1b_retained_response_replay_provider.py`) are pre-registered to take it to 42 (P30-H15).
- `_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED`, and `_SANCTIONED_TEST_HELPER_IMPORTS`
  each hold two new rows/entries (not a new checker function), ready for 30-05 to add its own.
- No blockers. No live network, GitHub App, workflow dispatch, or `evidence/` write occurred in
  this plan, consistent with CLAUDE.md § Scope for every phase before the ruled v4.1 DEMO-1B
  amendment's own one-run authorization.

## Known Stubs
None. Every code path this plan built is exercised by a named test against real behavior (the
synthetic corpus, in-memory response overrides, or a raising duck-typed fetch) -- no hardcoded
empty return, no placeholder text, and no component receiving permanently-empty data.

## Threat Flags
None. This plan's threat surface is exactly what its own `<threat_model>` (T-30-35..T-30-45)
already names: branch/ref spoofing, absence-vs-failure tampering, retry tampering, digest-trust
tampering, the CTRL-042 class-confusion defect, endpoint over-reach, token-in-error disclosure,
schema-shape drift, the SEC-23-01 pin/import-row governance, and the unrelated-paths commit
guard. No file created or modified introduces a network endpoint, auth path, file-access
pattern, or schema change outside that register.

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-28*

## Self-Check: PASSED
- FOUND: `src/hayes_verify/demo1b_live_repository_evidence_provider.py`
- FOUND: `src/hayes_verify/demo1b_live_platform_evidence_provider.py`
- FOUND: `tests/test_demo1b_live_repository_evidence_provider.py`
- FOUND: `tests/test_demo1b_live_platform_evidence_provider.py`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md`
- FOUND: `.planning/phases/30-live-transport-proven-offline/30-04-SUMMARY.md`
- FOUND: commit `b13efb62a7`
- FOUND: commit `bdbee4f6f5`
