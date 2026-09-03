---
phase: 09-coverage-matrix-portfolio-certification-gate
plan: 04
subsystem: portfolio-certification-gate
tags: [pure-module, json-schema, jsonschema-validation, purity-gate, refusal-only, D9-06, D9-09, D9-10, D9-12, D9-15, CERT-02]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 03
    provides: tests/test_portfolio_phase_governance.py's D9-05 verdict-token absence sweep, D9-03 no-portfolio-level structural gate, and D9-02 anti-fusion AST gate, which this plan's two new files are subject to unchanged
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 02
    provides: tests/test_portfolio_purity.py's shared assert_pure/import_closure import and the schema-round-trip precedent this plan's Task 3 extends
  - phase: 08-identity-preservation-non-substitution
    provides: src/hayes_verify/stream_identity_authority.py's pure-module docstring shape, un-prefixed reason-constant precedent (D9-12's direct source), and classify-never-raise ordered-refusal shape this plan copies
  - phase: 07-stream-evidence-readers
    provides: src/hayes_verify/stream_portfolio_reader.py::read_all_streams and the three stream adapters' RECORDED_STATE_SOURCES/SCHEMA_VERSION constants this plan's cross-check test reads
provides:
  - "schemas/portfolio_certification_outcome.schema.json -- the gate's own schema, additionalProperties:false at the root and every $def, refusal-only two-member outcome enum, five-member closed refusal-code enum, outcome-to-refusals allOf/if/then coupling"
  - "src/hayes_verify/portfolio_certification_gate.py::evaluate_portfolio_certification -- pure, closure exactly {__future__, typing}, three envelopes in, a well-formed refusal-only outcome dict out, never raises"
  - "The distinct, non-PORT_ CERTIFICATION_* reason namespace CERT-02 requires, and the ordered fail-closed refusal checks CERT-02's three conditions decompose into"
affects: [09-05, 09-06, 09-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Lazy malformation discovery inside check 4's own recorded-status lookup: a status-entry count other than exactly one yields CERTIFICATION_ENVELOPE_MALFORMED even though it is discovered while evaluating check 4, not check 1 -- this is what keeps a genuinely BLOCKED envelope (whose stream_recorded_state is legitimately empty) from being misclassified as malformed before check 3 (unreadable) ever gets to fire"
    - "Un-prefixed CERTIFICATION_ reason namespace, following stream_identity_authority.py's CLAIM_* precedent verbatim (D9-12): none of the five codes is PORT_-prefixed, so this module stays outside Phase 7/8's reason-code coverage and namespace gates"
    - "The gate's own pinned judgement about which recorded status tokens are blocking (BLOCKING_RECORDED_STATUS) never spells Ruby's or CPP3's own transcribed status tokens in the swept module/schema surface -- both map to an empty tuple, so only AA4's lowercase 'expired' needs to be written there; the measured triple lives only in the test file, outside the D9-05 sweep"
    - "Module-scoped real-envelope fixture (read_all_streams() called once per test session) shared across the behavioural test file, mirroring tests/test_portfolio_coverage_matrix.py's precedent"

key-files:
  created:
    - schemas/portfolio_certification_outcome.schema.json
    - src/hayes_verify/portfolio_certification_gate.py
    - tests/test_portfolio_certification_outcome_schema.py
    - tests/test_portfolio_certification_gate.py
  modified:
    - tests/test_portfolio_purity.py

key-decisions:
  - "B.1 (what 'incomplete' means): implemented exactly as 09-04-PLAN.md's <planner_decisions> fixes it -- anchor not durable (reachable_from_ref is False and is_ancestor_of_head is False) on a RESOLVED, non-blocked envelope. No alternative considered; this plan executes the planner's own settled decision."
  - "B.2 (raise-or-classify): classify, never raise -- evaluate_portfolio_certification always returns a well-formed outcome dict, matching stream_identity_authority.derive_authority_stream's and portfolio_coverage_matrix.build_coverage_matrix's own isinstance-guard-first shape."
  - "B.3 (schema_version pin): pinned at 1.1.0 and checked second, after only the minimal structural malformation check, before any semantic field (read_state, recorded status, anchor) is read."
  - "The status-entry-count-not-exactly-one check is evaluated lazily, inside check 4's own recorded-status lookup, rather than unconditionally inside check 1's malformation guard -- found during Task 2's own self-verification (Rule 1 fix, documented below) after a first draft misclassified a genuinely BLOCKED AA4-shaped envelope (whose stream_recorded_state is legitimately []) as CERTIFICATION_ENVELOPE_MALFORMED instead of CERTIFICATION_STREAM_UNREADABLE."
  - "_REQUIRED_ENVELOPE_KEYS kept minimal ({schema_version, stream_id, read_state}) rather than naming stream_recorded_state/anchor_status too -- both are read further down inside checks 4 and 5's own isinstance guards, which already yield CERTIFICATION_ENVELOPE_MALFORMED for a missing or wrong-shaped value without needing to be named twice."

requirements-completed: [CERT-02]

# Metrics
duration: ~50min
completed: 2026-09-02
---

# Phase 9 Plan 4: Coverage Matrix & Portfolio Certification Gate — Portfolio Certification Gate Summary

**Built CERT-02's deciding artifact: a distinct, pure, fail-closed portfolio certification gate (`evaluate_portfolio_certification`, closure exactly `{__future__, typing}`) whose two-member outcome vocabulary is refusal-only, with five named `CERTIFICATION_*` reason codes (two structural, three per CERT-02 condition) in a documented, fail-closed check order, plus its own JSON Schema coupling the outcome to its refusals.**

## Performance

- **Duration:** ~50 min
- **Started:** 2026-09-02 (continuing the same session as 09-03)
- **Completed:** 2026-09-02
- **Tasks:** 3
- **Files created:** 4
- **Files modified:** 1

## Accomplishments

- `schemas/portfolio_certification_outcome.schema.json`: `additionalProperties: false` at the root and every `$def`; root names exactly `schema_version`/`outcome_kind`/`outcome`/`refusals`. `outcome` is a closed two-member `enum` (`BLOCKED`/`RECOMMENDATION_PREPARED`) with no `default` and no third member. `refusals` items `$ref` a `$defs/refusal` requiring exactly `stream_id` (three-member enum) and `code` (the closed five-member `CERTIFICATION_*` enum), `additionalProperties: false`, `maxItems: 3`. An `allOf`/`if`/`then` block couples `outcome == "BLOCKED"` to `refusals` `minItems: 1` and `outcome == "RECOMMENDATION_PREPARED"` to `refusals` `maxItems: 0`, so both incoherent directions are structurally invalid. Every `$defs`/property description names its own negative-control test.
- `tests/test_portfolio_certification_outcome_schema.py`: 10 tests — 3 positive fixtures (schema self-validity, a BLOCKED fixture, a RECOMMENDATION_PREPARED fixture) plus 7 named negative controls, each proving a `jsonschema.ValidationError` genuinely fires, including the affirmative-outcome control ROADMAP criterion 4's schema-side half requires.
- `src/hayes_verify/portfolio_certification_gate.py`: `evaluate_portfolio_certification(aa4_envelope, ruby_envelope, cpp3_envelope) -> dict`. Never raises. A private per-stream refusal helper runs five ordered checks (envelope malformed; `schema_version` drift; unreadable; the stream's own recorded status blocking; anchor not durable), each with its ordering rationale written in-line, and returns at most one reason code per stream. The public entry point walks the three arguments in `STREAM_IDS` order and returns `BLOCKED` when any stream refuses, `RECOMMENDATION_PREPARED` only when none does. The module docstring carries D9-09's written ruling naming the three enforcing tests plan 09-05 creates.
- `tests/test_portfolio_certification_gate.py`: 15 tests — the outcome enum's no-affirmative-value guarantee; the real portfolio's `BLOCKED` outcome with one refusal per stream; a 7-case parametrised malformed-envelope refusal (including zero- and two-status-entry shapes); schema-version drift; the documented check ordering proven across all four adjacent pairs; a synthetic fully-clean envelope proving `RECOMMENDATION_PREPARED`'s underlying check-5 arm is structurally reachable even though D9-09 records it as fixture-only against today's real data; the adapter-table cross-check (`STREAM_IDS`, `MODULE_NAME_BY_STREAM`, `ENVELOPE_SCHEMA_VERSION`, and each adapter's exactly-one `status` `field_path`); the measured triple of the three streams' current transcribed status tokens; and the D-16 code-equals-own-name pin.
- `tests/test_portfolio_purity.py`: extended with 5 tests — the certification gate module's subset (`assert_pure`) and exact-set (`import_closure`) closure pins; the gate outcome over the three real envelopes validating against its own schema; and D9-15's capability leg — an AST scanner proving the set of write-capable call sites anywhere in `src/hayes_verify/portfolio_*.py` is exactly empty, paired with its own mandatory non-vacuity control driving the identical scanner against a synthetic writer (`open`/`.write`/`subprocess.run`) first.

## Task Commits

Each task was committed atomically:

1. **Task 1: The certification outcome schema and its negative controls** — `4f4e1b155d` (feat)
2. **Task 2: The pure certification gate module and its behavioural gates** — `23bd76331d` (feat)
3. **Task 3: Purity pins for the certification gate, and the outcome round-trip** — `bfeede0bea` (test)

**Plan metadata:** commit staged with this SUMMARY (see below)

## Files Created/Modified

- `schemas/portfolio_certification_outcome.schema.json` — the gate's own JSON Schema
- `src/hayes_verify/portfolio_certification_gate.py` — `evaluate_portfolio_certification`, `CERTIFICATION_OUTCOMES`, `CERTIFICATION_REASON_CODES`, the five `CERTIFICATION_*` codes, `BLOCKING_RECORDED_STATUS`, `RECORDED_STATUS_FIELD_PATH`, `STREAM_IDS`, `MODULE_NAME_BY_STREAM`, `ENVELOPE_SCHEMA_VERSION`, `OUTCOME_SCHEMA_VERSION`, `OUTCOME_KIND`
- `tests/test_portfolio_certification_outcome_schema.py` — schema-tier positive fixtures + 7 negative controls
- `tests/test_portfolio_certification_gate.py` — module-tier behavioural gates against the three real envelopes and constructed fixtures
- `tests/test_portfolio_purity.py` — extended with the gate's purity pins, outcome round-trip, and D9-15's no-writer capability leg

## Decisions Made

See `key-decisions` in the frontmatter above. B.1/B.2/B.3 are the plan's own settled decisions, executed as specified. The lazy status-entry-count check and the minimal `_REQUIRED_ENVELOPE_KEYS` set are both scoped implementation choices discovered during Task 2's own self-verification; neither narrows, weakens, or rewords anything this plan's acceptance criteria require.

## Deviations from Plan

**1. [Rule 1 - self-caught during Task 2, before first commit] A genuinely BLOCKED envelope with an empty `stream_recorded_state` would have been misclassified as malformed.**
- **Found during:** Task 2's own self-verification, running the behavioural test suite before committing.
- **Issue:** A first draft of `_certification_refusal_for_stream` checked "exactly one `status` entry" unconditionally as part of check 1 (malformation), before check 3 (unreadable). A real `BLOCKED` AA4 envelope (e.g. `PORT_AA4_PROVIDER_UNAVAILABLE`) legitimately carries `stream_recorded_state: []` — zero entries — so that draft would have refused it as `CERTIFICATION_ENVELOPE_MALFORMED` instead of `CERTIFICATION_STREAM_UNREADABLE`, silently reordering checks 1 and 3 in exactly the direction the plan's own ordering rationale forbids ("a stream the layer could not read has no trustworthy recorded status ... so this precedes" the recorded-status check).
- **Fix:** Moved the status-entry-count check to run lazily, inside check 4's own recorded-status lookup (only reached once checks 1-3 have already passed), so a `BLOCKED` envelope is correctly refused at check 3 before the status-entry count is ever inspected. The refusal code for a genuine count anomaly remains `CERTIFICATION_ENVELOPE_MALFORMED`, matching the plan's `<gate_shape>` text, but the point of detection moved.
- **Files modified:** `src/hayes_verify/portfolio_certification_gate.py` (before any commit of Task 2 — no separate commit; folded into `23bd76331d`).
- **Also caught, same pass:** the `test_a_malformed_envelope_is_refused_rather_than_raising` `"wrong_stream_id"` case's first draft set `malformed["stream_id"] = "aa4"` on a copy of the Ruby envelope placed in the aa4 argument position — which made the envelope's `stream_id` *match* its position instead of mismatching it, so the test would have passed for the wrong reason (or failed outright, as it did on first run) rather than exercising the intended boundary. Fixed by leaving the Ruby envelope's own `stream_id` (`"ruby"`) unmodified and relying on the position mismatch alone. `tests/test_portfolio_certification_gate.py` (before the Task 2 commit).
- **Commit:** both fixes folded into `23bd76331d` — neither incorrect shape ever appeared in a committed revision.

No other deviations. All three tasks' acceptance criteria and this plan's own `<verification>` block were satisfied without further correction. No architectural change, no missing critical functionality, and no blocking issue required Rule 2, 3, or 4.

## Issues Encountered

None beyond the self-caught fix above. The full suite was re-measured cleanly with no concurrent git operations during the run (CLAUDE.md's advisory anti-pattern), and the one previously-documented flaky test
(`tests/test_stream_adapter_ruby.py::test_the_counts_and_negative_invariants_are_transcribed_intact`,
tied to the unanchored Ruby/C++ commits' dependency on the sibling worktree `C:/temp/hayes-rb0-benchmark`) did not recur in this plan's run.

## Known Stubs

None. `evaluate_portfolio_certification` is exercised against the three real envelopes in every behavioural test, and `test_the_gate_outcome_validates_against_its_own_schema` proves the built outcome is schema-conformant end to end. No hardcoded empty value, placeholder text, or unwired data source was introduced.

## Threat Flags

None. Every file this plan created or modified is read-only and capability-free (no I/O, no network, no filesystem access beyond what pytest's own collection performs), consuming only the three already-provenance-verified envelopes `read_all_streams()` returns. `test_no_writer_exists_anywhere_in_the_phase_nine_source_surface` additionally proves, by AST inspection with a mandatory non-vacuity control, that no write-capable call site exists anywhere in the Phase 9 source surface. No new network endpoint, auth path, file-access pattern, or schema change at a trust boundary was introduced beyond what this plan's own `<threat_model>` register already names.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- `evaluate_portfolio_certification` and `schemas/portfolio_certification_outcome.schema.json` are the artifacts plan 09-05's disjointness gate, D9-09 enforcing tests, and D9-12 coverage assertion assert over.
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py schemas/stream_portfolio_envelope.schema.json` exits 0 — no Phase 7/8 file, and no other plan's file, was touched.
- No `import jsonschema` exists anywhere under `src/hayes_verify/` (the one textual match is this module's own docstring, inherited unchanged from `portfolio_coverage_matrix.py`'s identical prose, stating that fact — not an import statement).
- Full suite re-measured at completion: **1128 passed, 0 failed** (`./.venv/Scripts/python.exe -m pytest -q`, 523.48s) — the 1098-passed baseline recorded in `09-03-SUMMARY.md` plus this plan's 30 new tests (10 schema + 15 gate + 5 purity), exact arithmetic match, no regression.
- The protected-worktree baseline (7 modified tracked / untracked Wave 2D paths) was not touched: every `git add` call in this plan staged only the explicit files this plan's frontmatter names, never `git add -A`/`.`/`-a`.
- `tests/test_portfolio_phase_governance.py`'s full 22-test suite (Waves 1 and 3) re-ran clean against the two new files, confirming the D9-05 verdict-token sweep, the D9-03 structural gate, and the D9-02 anti-fusion AST gate all clear the certification gate module and schema without modification to any of those gates.
- No blockers. `.planning/REQUIREMENTS.md`'s CERT-02 checkbox is left to this plan's own state-update step; CERT-03 (the coverage/namespace disjointness gate, the certification record, and the blocking human checkpoint) remains plan 09-05 through 09-07's work, per this plan's own `<prior_wave_context>`.

---
*Phase: 09-coverage-matrix-portfolio-certification-gate*
*Completed: 2026-09-02*

## Self-Check: PASSED

- FOUND: `schemas/portfolio_certification_outcome.schema.json`
- FOUND: `src/hayes_verify/portfolio_certification_gate.py`
- FOUND: `tests/test_portfolio_certification_outcome_schema.py`
- FOUND: `tests/test_portfolio_certification_gate.py`
- FOUND: `tests/test_portfolio_purity.py`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-04-SUMMARY.md`
- FOUND: commit `4f4e1b155d` (Task 1)
- FOUND: commit `23bd76331d` (Task 2)
- FOUND: commit `bfeede0bea` (Task 3)
