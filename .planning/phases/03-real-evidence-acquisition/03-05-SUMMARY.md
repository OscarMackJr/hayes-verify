---
phase: 03-real-evidence-acquisition
plan: 05
subsystem: infra
tags: [governance, purity, protocol-seams, jsonschema-conformance, pytest]

# Dependency graph
requires:
  - phase: 03-real-evidence-acquisition
    provides: 03-01's widened `checks[].check` enum (8 -> 13) in schemas/aa4_governed_result.schema.json
  - phase: 03-real-evidence-acquisition
    provides: 03-04's aa4_fixture_evidence_provider.py seams (UtcClock, CommittedAuthorizationSource, FixtureAuthorizationSource, FixtureEvidenceSource, GovernedProvenanceSource) and normalize_utc_instant
provides:
  - "src/hayes_verify/aa4_real_evidence.py -- the pure governance module: sixteen EVIDENCE_ reason codes in three precedence groups, four zero-argument Protocol seams, pure ISO-8601 predicates, five always-evaluated checks, and the governed envelope"
  - "acquire_governed_evidence -- the module's single public entry point, injected with authorization_provider/clock_provider/evidence_provider/provenance_provider"
  - "PRIMARY_REASON_PRECEDENCE, ALL_REASON_CODES, CHECK_NAMES, AuthorizationProvider, ClockProvider, FixtureEvidenceProvider, GovernedProvenanceProvider, normalize_utc_instant"
affects: [03-06-real-evidence-tests, 03-07-phase-gates, 04-run-orchestration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Import block written complete and exact in Task 1 (per <interfaces>'s literal three-name requirement) rather than grown incrementally per task (01-04's convention) -- NamedTuple made genuinely used starting Task 1 via a _Message wrapper around the message table so ruff's F401 stays green at every task boundary; Protocol carried a transient # noqa: F401 through Task 1 only, removed in Task 2 once the four seam classes made it genuinely used"
    - "_CheckOutcome(NamedTuple) as the uniform (codes, detail) return shape for every check function, addressed by name at each call site"
    - "Prose in docstrings/comments must never quote the literal strings a later structural gate sweeps this file's text for (result_state, PROMOTED, QUALIFIED_NOT_PROMOTED, validate_result, run_evaluation, wave2d_evaluation_result) -- described, never named, matching 03-03's identical precedent for aa4_evidence_contract.py"

key-files:
  created:
    - src/hayes_verify/aa4_real_evidence.py
  modified: []

key-decisions:
  - "_Message(NamedTuple) wraps each (code, text) pair in _MESSAGES so NamedTuple is genuinely used from Task 1 onward, keeping Task 1's own ruff gate green while writing the plan's exact three-name import block complete from the start rather than growing it incrementally"
  - "GovernedProvenanceProvider is called only on the non-blocked path, mirroring the fixture evidence seam -- the plan's Task 3 action pairs them explicitly ('Otherwise call the evidence seam and the provenance seam'), so when authorization blocks, the envelope's own provenance falls back to its five keys set to None rather than invoking a seam whose result would describe evidence collection that never happened"
  - "Top-level envelope detail = {authorization: {...6 keys...}, evidence_records: [...], evidence_record_count: N, by_code: {...}} -- the plan requires the per-code detail map to live inside the top-level detail (distinct from the identical map that also populates each reasons[].detail entry, following aa4_live_runtime.py's exact reasons-list pattern); by_code is Claude's discretion for the map's key name"
  - "granted_to present as a key but neither None nor a string (an off-schema type) is treated as EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE rather than EVIDENCE_AUTHORIZATION_MALFORMED -- Rule 2 defensive handling for a shape the plan does not explicitly address, on the reasoning that a non-string/non-null grantee cannot be read as an attributable value any more than an explicit null can"

patterns-established:
  - "Prose-safe description of forbidden literals: when a module's own text is swept by an offender-literal gate the module does not itself define, describe the forbidden thing by its role (\"the frozen result schema's promotion field values\") rather than quoting it, and say so explicitly in a comment so a future reader understands the omission is deliberate"

requirements-completed: [EVIDENCE-01, EVIDENCE-02, EVIDENCE-03, EVIDENCE-05]

# Metrics
duration: 45min
completed: 2026-08-29
---

# Phase 3 Plan 5: aa4_real_evidence.py -- The Pure Governance Decision Summary

**A new, 800-line, entirely capability-free `src/hayes_verify/aa4_real_evidence.py` decides evidence-acquisition governance through four injected zero-argument seams -- sixteen `EVIDENCE_` reason codes in three precedence groups, five always-evaluated checks, and one governed envelope -- and, run against the committed `AA4-BLUTO-ONE-RUN-002` authorization of record, produces the executable fact `BLOCKED` / `EVIDENCE_AUTHORIZATION_EXPIRED` with `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` also reported.**

## Performance

- **Duration:** ~45 min
- **Started:** 2026-08-29 (session resume after 03-04)
- **Completed:** 2026-08-29
- **Tasks:** 3 completed
- **Files modified:** 1 (new)

## Accomplishments

- `src/hayes_verify/aa4_real_evidence.py` -- import closure verified as exactly `{__future__, typing}` by AST inspection after every task, and by `assert_pure`'s own allowlist mechanism once plan 03-07's Gate F-1 exists. Resolves under this checkout's `src\hayes_verify\`, not the shadowing sibling worktree (T-1-28).
- Sixteen uniquely named `EVIDENCE_` reason codes in three declared precedence groups (could-not-verify tier 1, verified-and-failed tier 2, derived-consequence tier 3), each constant's value equal to its own name -- confirmed `16 16` (no duplicates) and `True` for the equality check.
- `PRIMARY_REASON_PRECEDENCE`, `ALL_REASON_CODES` (identical -- this module has no guard-only code, unlike `aa4_live_runtime`'s `RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED`), and `CHECK_NAMES` in schema-enum order.
- `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` sits last in the precedence tuple with a boundary comment explaining why (a future "fix" into tier 1 would displace the real-world `primary_reason`) -- confirmed `PRIMARY_REASON_PRECEDENCE[-1]` prints it.
- Pure character predicates (`_is_canonical_utc_instant`, `_is_zulu_utc_instant`, `normalize_utc_instant`) map both live UTC suffix forms of one instant to the identical canonical string and map every malformed shape -- empty, whitespace-only, non-date, sub-second, non-UTC-offset, non-string -- to `None`, never a plausible-looking fallback. Confirmed both directly and via the two committed verify commands.
- Four zero-argument `Protocol` seams (`AuthorizationProvider`, `ClockProvider`, `FixtureEvidenceProvider`, `GovernedProvenanceProvider`) -- every `__call__` takes only `self`, confirmed `[['self'], ['self'], ['self'], ['self']]`.
- Four exception-containing call wrappers classify every provider exception and every non-dict/non-string result into a distinct tier-1 code with the module's own synthetic detail dict; a raising clock and an unparsable clock string are confirmed to yield distinct codes (`EVIDENCE_CLOCK_UNAVAILABLE` vs `EVIDENCE_CLOCK_MALFORMED`).
- `_merge_detail` is additive (CR-02(b)) -- confirmed `{'C': {'a': {'x': 1}, 'b': {'y': 2}}}`, the second detail did not replace the first.
- `acquire_governed_evidence`: five always-evaluated checks, every verdict recorded including passes, the fixture evidence seam and the governed provenance seam both proven never invoked when authorization blocks. Against the committed authorization of record: `BLOCKED EVIDENCE_AUTHORIZATION_EXPIRED`, reason-code set containing `EVIDENCE_AUTHORIZATION_EXPIRED`, `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`, and `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` (also `EVIDENCE_AUTHORIZATION_NOT_ACTIVE`, since the committed record's `status` is `"expired"`, not `"active"` -- reported independently per D-07's never-short-circuit discipline, and it does not displace `EXPIRED` as `primary_reason`). Envelope validates against `schemas/aa4_governed_result.schema.json` with zero errors.
- Against the synthetic active fixture authorization: `READY_STATIC None 2` with all five checks `PASS` -- the record-producing path is reachable, and only under a fixture authorization synthesized as active (D3-03).
- `promotion_boundary` check refuses any record carrying `promotion_state`, `promoted`, or `authoritative` as a *key* -- never a value comparison against the promotion vocabulary, so this module never becomes its own future gate's offender.

## Task Commits

1. **Task 1: Reason vocabulary, three-group precedence, message table, and the pure ISO-8601 predicates** -- `e44c9d42b9` (feat)
2. **Task 2: The four zero-argument Protocol seams, exception-containing call wrappers, and additive detail merge** -- `8e0595a385` (feat)
3. **Task 3: The five always-evaluated checks and the governed envelope** -- `b33bdae22c` (feat)

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP update)

## Files Created/Modified

- `src/hayes_verify/aa4_real_evidence.py` (new, 800 lines) -- `MODULE_NAME`, `SCHEMA_VERSION`, `MODE`, `CHECK_NAMES`, the sixteen `EVIDENCE_*` reason codes, `PRIMARY_REASON_PRECEDENCE`, `ALL_REASON_CODES`, `_Message`, `_MESSAGES`, `_message`, `_all_chars_in`, `_all_digits`, `_date_time_digits`, `_is_canonical_utc_instant`, `_is_zulu_utc_instant`, `normalize_utc_instant`, `AuthorizationProvider`, `ClockProvider`, `FixtureEvidenceProvider`, `GovernedProvenanceProvider`, `_call_authorization_provider`, `_call_clock_provider`, `_call_fixture_evidence_provider`, `_call_governed_provenance_provider`, `_merge_detail`, `_FIXTURE_SOURCE_PREFIX`, `_PROMOTION_FORBIDDEN_KEYS`, `_GOVERNED_PROVENANCE_KEYS`, `_AUTHORIZATION_REQUIRED_KEYS`, `_CheckOutcome`, `_check_authorization`, `_check_provenance_stamp`, `_check_contract_conformance`, `_check_evidence_source`, `_check_promotion_boundary`, `_normalize_provenance`, `acquire_governed_evidence`.

## Decisions Made

- **`_Message(NamedTuple)`.** The plan's `<interfaces>` requires the import block written exactly `from typing import Final, NamedTuple, Protocol` from Task 1 onward, with nothing more, ever. Measured empirically before writing any code: with only Task 1's content (reason vocabulary, message table, predicates), a plain `_MESSAGES: tuple[tuple[str, str], ...]` leaves both `NamedTuple` and `Protocol` genuinely unused, and ruff's default `F401` flags both. Wrapping each `_MESSAGES` entry in a `_Message(NamedTuple)` makes `NamedTuple` genuinely used starting Task 1 (still unpacks exactly like the plain tuple-of-pairs `aa4_live_runtime.py` uses, so `for known_code, text in _MESSAGES:` is unchanged). `Protocol` remained unused through Task 1 only; it carried a transient `# noqa: F401` (with a comment explaining it becomes used in Task 2) for that one task's commit, removed once the four seam classes made it genuinely used in Task 2. This is the honored-gate-over-action-prose resolution the plan's own precedent (03-03/03-04) directs: the action says "write the import block exactly... from the start"; the acceptance gate says "ruff check exits 0" at every task boundary; both hold only with this construction.
- **`GovernedProvenanceProvider` called only on the non-blocked path.** Task 3's action text is explicit that the fixture evidence seam is never called when authorization blocks (D3-04), but only implies the same for the governed provenance seam via "Otherwise call the evidence seam **and** the provenance seam" (pairing them in the non-blocked branch's own sentence). Read literally, this means both seams are gated together: when blocked, the envelope's own `provenance` field falls back to its five keys set to `None`, matching the schema's `["string","null"]` typing, rather than invoking a seam whose `collected_at_utc`/`command_or_method` would describe an evidence-collection event that never happened.
- **Top-level envelope `detail` shape.** The plan requires `detail` to carry an `authorization` sub-dict (six named metadata fields), an `evidence_records` list, an `evidence_record_count`, and "the per-code detail map." Implemented as `{"authorization": {...}, "evidence_records": [...], "evidence_record_count": N, "by_code": detail_by_code}` -- `by_code`'s exact key name is Claude's discretion (not specified beyond "the per-code detail map"). The identical `detail_by_code` map also populates each `reasons[].detail` entry, following `aa4_live_runtime.py:735-741`'s exact pattern the plan cites verbatim ("derive the envelope exactly as `aa4_live_runtime.py:735-747` does").
- **Off-schema `granted_to` type.** The plan's malformedness rule for `granted_to` is key-presence only, and its unattributability rule covers explicit `None` and whitespace-only strings. A `granted_to` value that is neither -- e.g., an integer -- is treated as `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` (Rule 2: it cannot be read as an attributable value any more than an explicit null can) rather than left unclassified.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Module's own docstring/comments quoted the six offender literals a later structural gate is described as sweeping this file's text for**
- **Found during:** Task 3 verification, running the exact command the plan's own acceptance criteria specify: `python -c "...print('OFFENDERS:', [x for x in ('result_state','PROMOTED','QUALIFIED_NOT_PROMOTED','validate_result','run_evaluation','wave2d_evaluation_result') if x in t])..."`.
- **Issue:** The first draft's module docstring explained, in prose, that the module never constructs a `wave2d_evaluation_result` because its `result_state` field forces an inferred verdict -- and a `_PROMOTION_FORBIDDEN_KEYS` comment explained that Gate B-1 forbids the literals `"PROMOTED"` and `"QUALIFIED_NOT_PROMOTED"` -- and a closing comment in `acquire_governed_evidence` repeated `result_state`/`validate_result`/`run_evaluation`. All six offender literals the plan's own verify command sweeps for were present, purely as explanatory prose about why the module avoids them -- exactly the shape 03-03's SUMMARY records for the same trap (`aa4_evidence_contract.py`'s docstring naming the sibling method/schema it must never call).
- **Fix:** Rephrased all three passages to describe the forbidden schema, field, and literals by role rather than by name (e.g., "the Wave 2D evaluation-result schema Gate B-1 forbids this phase from entering," "the two promotion vocabulary literals (the 'promoted' and 'not promoted' values of the frozen result schema's promotion field)"), with a comment at the first occurrence stating explicitly why the literals are not repeated here.
- **Files modified:** `src/hayes_verify/aa4_real_evidence.py` (before the Task 3 commit -- fixed and re-verified before committing, so the committed state never carried the offending prose).
- **Verification:** Re-ran the exact verify command: `OFFENDERS: []`, `promotion_state occurrences: 3` (all three attributable solely to `_PROMOTION_FORBIDDEN_KEYS`'s declaration and its two explanatory comments, never to a key this module writes into any dict it returns).
- **Committed in:** `b33bdae22c` (Task 3 commit -- fixed before commit).

**2. [Rule 3 - Blocking issue] Two lines exceeded ruff's configured `line-length = 100`**
- **Found during:** Task 3's own line-length audit (`<action>`'s "Keep lines within ruff's line-length = 100" instruction, checked with a length-scanning script rather than relying on ruff alone, since `E501` is outside ruff's default `E4,E7,E9,F` selection and would not have caught it).
- **Issue:** A Protocol-seam docstring comment (108 chars, a long `tests/...` path) and a ternary-expression line inside `_check_authorization` (112 chars) both exceeded 100 characters.
- **Fix:** Reflowed the docstring comment across three shorter lines; replaced the ternary with an explicit `if`/`else` block.
- **Files modified:** `src/hayes_verify/aa4_real_evidence.py` (before the Task 3 commit).
- **Verification:** Re-scanned the whole file: zero lines over 100 characters; re-ran `ruff check` (still `All checks passed!`), the AST closure check, and both functional verify commands to confirm the edits changed nothing behaviorally.
- **Committed in:** `b33bdae22c` (Task 3 commit -- fixed before commit).

---

**Total deviations:** 2 auto-fixed, both found and fixed during Task 3's own verification, before that task's commit -- neither shipped in a defective committed state.
**Impact on plan:** No scope creep. Both fixes are internal to the one new module and change no interface, export, or acceptance-criteria-visible behavior; the offender-literal fix changes only prose, and the line-length fix changes only formatting.

## Issues Encountered

None beyond the two deviations above.

## Verification Results

- Task 1 verify command: `__file__` resolves under this checkout; `16 16`; `True`; `True`; `EVIDENCE_ACQUISITION_NOT_ATTEMPTED`; `('authorization', 'provenance_stamp', 'contract_conformance', 'evidence_source', 'promotion_boundary')`; `True`; `[None, None, None, None, None, None]`.
- Task 2 verify command: `[['self'], ['self'], ['self'], ['self']]`; `({'provider_exception_type': 'RuntimeError'}, 'EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE')`; `({'provider_result_type': 'int'}, 'EVIDENCE_AUTHORIZATION_MALFORMED')`; `(None, 'EVIDENCE_CLOCK_MALFORMED')`; `(None, 'EVIDENCE_CLOCK_UNAVAILABLE')`; `{'C': {'a': {'x': 1}, 'b': {'y': 2}}}`.
- Task 3 committed-record verify command: `BLOCKED EVIDENCE_AUTHORIZATION_EXPIRED`; reason-code set `['EVIDENCE_ACQUISITION_NOT_ATTEMPTED', 'EVIDENCE_AUTHORIZATION_EXPIRED', 'EVIDENCE_AUTHORIZATION_NOT_ACTIVE', 'EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE']`; `provider_called False`; `records []`; `ENVELOPE VALID`.
- Task 3 fixture-active verify command: `READY_STATIC None 2`; `['PASS', 'PASS', 'PASS', 'PASS', 'PASS']`.
- Offender sweep: `OFFENDERS: []`; `promotion_state occurrences: 3`.
- AST import closure (run after every task): `['__future__', 'typing']`.
- `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_real_evidence.py` -> `All checks passed!` (run after every task).
- `./.venv/Scripts/python.exe -m pytest -q` -> **349 passed** (observed after every task; no new tests -- this plan's behavioural suite is plan 03-06 and its structural gates are plan 03-07 -- and no regression against the 349 baseline measured at the end of 03-04).
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` -> `{"status": "PASS", "contract_count": 5, "errors": []}`.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py tests/test_aa4_launcher_purity.py` -> exit 0 (all three byte-unchanged, D3-19/D3-28/D-01).

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence, GitHub App use against `OscarMackJr/bluto`, workflow dispatch, push, merge, or binding activation occurred while executing this plan. This plan wrote exactly one new pure Python module whose import closure is `{__future__, typing}` -- verified by AST inspection after every task -- so it holds no filesystem, clock, network, or subprocess capability of its own; every capability it reaches (the committed authorization artifact, the clock, fixture evidence, and provenance) arrives only through the four injected zero-argument seams defined in this file, never through a direct import of `hayes_verify.aa4_fixture_evidence_provider` or `hayes_verify.aa4_evidence_contract`. Running `acquire_governed_evidence` against the committed, already-expired `AA4-BLUTO-ONE-RUN-002` record of record (as this plan's own Task 3 verify command does, via `CommittedAuthorizationSource`) reads that record; it does not issue, request, revive, or consume an authorization -- it remains expired and unused, and the run produced `BLOCKED`, never an inferred `PASS`. The authorization ledger is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired, unused; Ruby controlled runs `2`; C++ bounded demonstration runs `1`.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `acquire_governed_evidence`, all sixteen `EVIDENCE_*` codes, `PRIMARY_REASON_PRECEDENCE`, `ALL_REASON_CODES`, `CHECK_NAMES`, `normalize_utc_instant`, and the four `Protocol` classes are exported and ready for plan 03-06's behavioural test suite (including `test_pure_and_provider_normalizers_agree`, `test_acquisition_not_attempted_never_outranks_its_cause`, `test_fixture_provider_is_never_invoked_when_authorization_blocks`, and the malformed/absent/expired/not-active/unattributable/clock-broken test matrix) and plan 03-07's structural gates (Gate F-1 `test_real_evidence_import_closure_is_allowlisted`, `test_real_evidence_does_not_import_its_providers`, Gate F-2, Gate F-3, and Gate B-1's AST-and-text sweep over the derived phase surface, which this plan's own Deviation #1 already rehearsed by hand against this exact file).
- `_CheckOutcome`, `_check_authorization`, `_check_provenance_stamp`, `_check_contract_conformance`, `_check_evidence_source`, `_check_promotion_boundary`, and `_normalize_provenance` are private (`_`-prefixed) but present for plan 03-06 to exercise directly if a test needs to isolate one check from the full envelope.
- D3-29's criterion-3 human checkpoint (the promotion-boundary judgement no test can settle) is not part of this plan's scope -- it is plan 03-07's `checkpoint:human-verify` task, per the plan's own division of labor ("its behavioural suite is plan 03-06; its structural gates are plan 03-07").
- No blockers. Suite is green at 349 passed (unchanged from the 03-04 baseline, since this plan adds no new test file), `contracts/`, `pyproject.toml`, and `tests/test_aa4_launcher_purity.py` are byte-unchanged, and the protected Wave 2D worktree's untracked/modified paths were not touched.

---
*Phase: 03-real-evidence-acquisition*
*Completed: 2026-08-29*

## Self-Check: PASSED

`src/hayes_verify/aa4_real_evidence.py` verified present on disk; all 3 task commit hashes
(`e44c9d42b9`, `8e0595a385`, `b33bdae22c`) verified present in `git log --oneline --all`.
