---
phase: 09-coverage-matrix-portfolio-certification-gate
plan: 05
subsystem: portfolio-certification-gate
tags: [test-only, ast-gate, disjointness, fixture-only-arm, D9-09, D9-10, D9-11, D9-12, CERT-02]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 04
    provides: src/hayes_verify/portfolio_certification_gate.py::evaluate_portfolio_certification and schemas/portfolio_certification_outcome.schema.json, the two artifacts this plan proves over without modifying either
  - phase: 08-identity-preservation-non-substitution
    provides: src/hayes_verify/stream_identity_authority.py::Claim/Verdict/evaluate_claim, the D8-10 predicate this plan consumes rather than reimplements
  - phase: 07-stream-evidence-readers
    provides: stream_adapter_{aa4,ruby,cpp3}.py's own PRIMARY_REASON_PRECEDENCE tuples, the source of truth for the three stream vocabularies this plan's disjointness test derives from
provides:
  - "tests/test_portfolio_certification_gate.py extended with D9-10's five dedicated driving tests (one per CERT-02 code), D9-09's three-part fixture-only-arm control (two capability legs plus the three monitored facts), and D9-11's bidirectional disjointness proof consuming stream_identity_authority.evaluate_claim"
  - "tests/test_portfolio_phase_governance.py extended with D9-12's copy-and-scoped CERTIFICATION_ namespace coverage and polarity gate (_declared_certification_codes, _CertificationCodePolarityVisitor, _portfolio_test_surface), proven disjoint from the shipped PORT_ gate's own surface"
affects: [09-06, 09-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Deliberately permissive test-local variant of a production check (skip check 3 only) to measure that a specific ordered check -- not something else -- produces a specific refusal code, mirroring the D9-09/08-06 fixture-only-arm capability-proof shape one level deeper: proving not just that the arm can fire, but that the *named check* is what fires it"
    - "D8-10 consumption at the test tier: Claim/evaluate_claim imported and driven with a real refusal's own stream_id and envelope (upheld case) plus one deliberately substituted claim (refused case), never reimplemented in the gate module or the test file"
    - "D9-12's copy-and-scope of the PORT_-scoped coverage/polarity gate: identical AST-visitor structure, identical non-vacuity control shape, retargeted prefix (CERTIFICATION_ vs PORT_) and retargeted surface glob (test_portfolio_*.py vs test_stream_*.py), proven disjoint from the original surface by set intersection rather than assumed"

key-files:
  created: []
  modified:
    - tests/test_portfolio_certification_gate.py
    - tests/test_portfolio_phase_governance.py

key-decisions:
  - "Renamed two plan-09-04-authored tests (test_the_gate_refuses_the_real_portfolio_today -> ..._as_measured; test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare_today -> ...declare, dropping the trailing _today) before adding this plan's own three today-named tests, because the un-renamed names collided with this task's own literal -k \"today or anchor_durability_of_the_three_streams\" acceptance command (which expects exactly 3 matches; the two pre-existing names also contained the substring \"today\" and would have made the real count 5). Pure identifier rename, no behavioural or scope change; verified by rerunning the literal command until it read exactly 3, matching the plan's stated criterion."
  - "Did not rename test_the_disjointness_check_fires_on_a_deliberately_colliding_code despite it also colliding with Task 2's -k \"disjoint or another_streams_authority\" literal count criterion (see Deviations) -- both plan-mandated names (test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary and test_the_disjointness_check_fires_on_a_deliberately_colliding_code) are cited verbatim by this plan's own T-9-p threat-model row, so renaming either would break that citation. Documented as an unfixable acceptance-criteria defect instead."
  - "The unreadable-arm capability control (test_the_unreadable_arm_is_proven_capable_of_firing) asserts the permissive variant produces CERTIFICATION_STREAM_BLOCKED specifically (not merely 'not unreadable'), since the fixture's AA4-derived recorded status token is still the real blocking one -- a stronger, more falsifiable assertion than the plan's own minimum ('does not produce the unreadable code')."

requirements-completed: [CERT-02]

# Metrics
duration: ~65min
completed: 2026-09-02
---

# Phase 9 Plan 5: Coverage Matrix & Portfolio Certification Gate — CERT-02 Distinctness & Fail-Closed Proof Summary

**Extended the certification gate's own test file with one dedicated driving test per CERT-02 reason code (two live, one fixture-only, two structural), D9-09's three-part fixture-only-arm control including two capability legs proving the unreadable and non-refusing arms can each actually fire, and D9-11's bidirectional vocabulary-disjointness proof consuming the shipped IDENT-03 authority predicate rather than reimplementing it; and gave Phase 9 its own copy-and-scoped CERTIFICATION_-namespace reason-code coverage and polarity gate, proven disjoint from the shipped PORT_ gate's own surface.**

## Performance

- **Duration:** ~65 min
- **Started:** 2026-09-02 (continuing the same session as 09-04)
- **Completed:** 2026-09-02
- **Tasks:** 3
- **Files modified:** 2

## Accomplishments

- **Task 1 (one dedicated driving test per code):** `tests/test_portfolio_certification_gate.py` extended with `test_the_gate_refuses_aa4_as_blocked_by_its_own_recorded_status` and `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable` (both live, against the real three envelopes), `test_the_gate_refuses_an_unreadable_stream` (fixture-only, built from a deep copy of the real AA4 envelope with `read_state` set to `BLOCKED` and the envelope schema's own `reasons`/`primary_reason` coupling satisfied), and the two structural codes' own dedicated tests (`..._a_malformed_envelope_with_its_own_code`, `..._a_drifted_schema_version_with_its_own_code`), each asserting its code is not any of the other four. Plus the three D9-09 part-3 monitored facts: `test_aa4s_recorded_status_is_a_blocking_one_today`, `test_all_three_streams_read_cleanly_today`, and `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` (pinning the measured `(reachable_from_ref, is_ancestor_of_head)` triple by `==`: `aa4: (True, True)`, `ruby: (False, False)`, `cpp3: (False, False)`).
- **Task 2 (D9-09's capability controls, D9-11's bidirectional disjointness, D8-10 consumption):** `test_the_unreadable_arm_is_proven_capable_of_firing` drives a deliberately permissive test-local variant of `_certification_refusal_for_stream` that skips only the read-state check, and asserts it produces `CERTIFICATION_STREAM_BLOCKED` (falling through to the next check) rather than `CERTIFICATION_STREAM_UNREADABLE` — measuring that the real check, not something else, produces the refusal. `test_the_non_refusing_arm_is_reachable_at_all` builds three fully-clean synthetic envelopes and asserts the outcome equals `RECOMMENDATION_PREPARED` with an empty refusal list, so the two-member outcome enum's non-refusing member is proven reachable rather than assumed. `test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary` extends the shipped three-way disjointness test to a fourth vocabulary, bidirectionally: the certification code set is disjoint from each stream and their union, no certification code carries any `PORT_` prefix, no adapter code carries `CERTIFICATION_`, and `CERTIFICATION_OUTCOMES` is disjoint from the stream union too. `test_the_disjointness_check_fires_on_a_deliberately_colliding_code` proves that mechanism can actually detect a collision (the shipped three-way test never has). `test_no_certification_refusal_rests_on_another_streams_authority` consumes `stream_identity_authority.Claim`/`evaluate_claim` directly — never reimplemented — driving each real refusal's own stream_id/envelope pair (upheld) plus one deliberately substituted claim (refused with a substitution code).
- **Task 3 (D9-12's copy-and-scoped coverage gate):** `tests/test_portfolio_phase_governance.py` extended with `_declared_certification_codes` (derives the 5-code set from the module by the same `CERTIFICATION_`-prefix-and-self-valued rule the gate module itself uses), `_iter_certification_code_references`/`_CertificationCodePolarityVisitor`/`_scan_certification_code_polarity` (structural copies of the shipped `PORT_`-scoped visitor, retargeted prefix), `_portfolio_test_surface` (globs `tests/test_portfolio_*.py`), and three tests: `test_every_declared_certification_code_is_driven_by_a_positive_assertion` (pins `len(...) == 5`, runs the synthetic positive/negative polarity control before scanning the real surface, asserts `undriven`/`negative_only` are empty), `test_the_certification_namespace_does_not_reach_into_a_streams_namespace` (every code `CERTIFICATION_`-prefixed, none `PORT_`-prefixed, D-16 self-value check), and `test_the_portfolio_test_surface_and_the_stream_test_surface_do_not_overlap` (set-intersection proof that Phase 9's own coverage gate and the shipped `PORT_` gate scan two disjoint file sets).

## Task Commits

Each task was committed atomically:

1. **Task 1: One dedicated driving test per certification reason code** — `f0e9f579aa` (test)
2. **Task 2: D9-09's capability controls and D9-11's bidirectional disjointness** — `9856c7e22e` (test)
3. **Task 3: D9-12's copy-and-scoped coverage and polarity gate** — `338ceea6a3` (test)

**Plan metadata:** commit staged with this SUMMARY (see below)

## Files Created/Modified

- `tests/test_portfolio_certification_gate.py` — extended from 15 tests (23 with parametrize) to 28 collected tests; two pre-existing test names renamed (see key-decisions)
- `tests/test_portfolio_phase_governance.py` — extended from 22 tests to 25 tests with D9-12's coverage/polarity gate

## Decisions Made

See `key-decisions` in the frontmatter above. All three are scoped, self-discovered adjustments made while satisfying this plan's own literal acceptance criteria; none narrowed, weakened, or reworded any of the plan's required gates.

## Deviations from Plan

**1. [Rule 1 - self-caught, before any commit] Task 1's own `-k "today or anchor_durability_of_the_three_streams"` acceptance command would have collected 5, not the plan's stated 3, without a rename.**
- **Found during:** Task 1, dry-running the plan's own literal acceptance-criteria command before committing.
- **Issue:** Two tests already shipped by plan 09-04 — `test_the_gate_refuses_the_real_portfolio_today` and `test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare_today` — both contain the substring `today` in their names, exactly like this plan's own three new `..._today`/`anchor_durability_of_the_three_streams`-named tests. The plan's action text names those three new tests literally and its acceptance criterion for the same task expects the `-k` command to collect exactly 3, which is only true if the two pre-existing names are excluded from the match.
- **Fix:** Renamed `test_the_gate_refuses_the_real_portfolio_today` to `test_the_gate_refuses_the_real_portfolio_as_measured`, and `test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare_today` to `test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare` (dropped the trailing `_today`). Both renames are identifier-only — no assertion, docstring claim, or coverage changed. Re-ran the literal command; it now collects exactly 3.
- **Files modified:** `tests/test_portfolio_certification_gate.py`.
- **Commit:** folded into `f0e9f579aa` (Task 1) — the un-renamed collision never appeared in a committed revision.

**2. [Documented, not fixed] Task 2's own `-k "disjoint or another_streams_authority"` acceptance command collects 3, not the plan's stated 2 — this one could not be corrected without violating the plan's own threat-model citations.**
- **Found during:** Task 2, dry-running the plan's own literal acceptance-criteria command before committing.
- **Issue:** The plan's action text mandates two specific test names for this task: `test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary` and `test_the_disjointness_check_fires_on_a_deliberately_colliding_code`. Both are required verbatim by this same plan's `<threat_model>` row T-9-p, which cites them by exact name as the enforcing check for the spoofing threat. The word "disjointness" contains "disjoint" as a substring, so `-k "disjoint"` unavoidably matches both test names — the acceptance command's own literal expectation of exactly 2 is unsatisfiable while both mandated names exist, since a third mandated test (`test_no_certification_refusal_rests_on_another_streams_authority`, matched by the `another_streams_authority` clause) is also always present.
- **Resolution:** Left both test names exactly as the plan's action text and threat-model row require — renaming either to avoid the substring collision would break the T-9-p citation, which CLAUDE.md's threat-model rule treats as more load-bearing than a literal acceptance-count command. The underlying requirement — a mandatory control proving the disjointness predicate can detect a real collision, cited by the threat model — is fully met; only the literal `-k` count in the plan's own acceptance criterion is unsatisfiable as written. Measured: the command collects 3 (`test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary`, `test_the_disjointness_check_fires_on_a_deliberately_colliding_code`, `test_no_certification_refusal_rests_on_another_streams_authority`), all three passing.
- **Files modified:** none as a result of this finding.
- **Commit:** N/A (no code change; documented here per CLAUDE.md's rule that the correct record is what actually is, not what a stale command asserts).

No other deviations. Every other stated acceptance criterion across all three tasks, and this plan's own `<verification>` block, were satisfied exactly as written. No architectural change, no missing critical functionality, and no blocking issue required Rule 2, 3, or 4.

## Issues Encountered

None beyond the two self-caught/documented findings above. `tests/test_stream_adapter_ruby.py::test_the_counts_and_negative_invariants_are_transcribed_intact` (the previously-documented flaky test tied to the unanchored Ruby/CPP3 commits' dependency on the sibling worktree `C:/temp/hayes-rb0-benchmark`) did not recur in this plan's runs. No pytest run in this plan overlapped with a `git commit` call — each task's commit landed before the next task's test run began, per the environment invariant about concurrent git activity contaminating `git status --porcelain`-based assertions.

## Known Stubs

None. Every new test asserts against either the real three envelopes (via `read_all_streams()`), a fixture built entirely within its own test body from a deep copy of a real envelope, or a fully synthetic fixture with an explicit docstring stating it is fixture-only and why. No hardcoded empty value or placeholder was introduced.

## Threat Flags

None. Every file this plan modified is a test file scanning already-shipped, read-only artifacts (the certification gate module, its schema, and the three stream adapters' own public constants). No new network endpoint, auth path, file-access pattern, or schema change at a trust boundary was introduced. `git diff --quiet -- src/hayes_verify/ schemas/` confirmed clean throughout.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CERT-02's both halves are now proven: the gate is distinct from every stream's own gate (D9-11's bidirectional disjointness, D9-12's non-`PORT_` namespace and coverage gate) and fails closed on each of the three named conditions separately (D9-10's five dedicated driving tests).
- `.planning/REQUIREMENTS.md`'s CERT-02 checkbox was already marked complete by plan 09-04's own state-update step (both 09-04 and 09-05 jointly discharge it per the plan's own `requirements: [CERT-02]` tagging); this plan's state-update step re-confirms it via `requirements.mark-complete`, idempotently.
- Full suite re-measured at completion: **1144 passed, 0 failed** (`./.venv/Scripts/python.exe -m pytest -q`, 503.05s) — the 1128-passed baseline recorded in `09-04-SUMMARY.md` plus this plan's 16 new tests (8 Task 1 + 5 Task 2 + 3 Task 3), exact arithmetic match, no regression.
- `./.venv/Scripts/python.exe -m pytest tests/test_stream_phase_governance.py tests/test_stream_portfolio_reader.py tests/test_stream_identity_authority.py -q` — 74 passed, 0 failed. The Phase 7/8 surface is unaffected.
- `git diff --quiet -- src/hayes_verify/ schemas/ pyproject.toml` exits 0 — this plan changed no source, no schema, and no dependency configuration.
- The protected-worktree baseline (7 modified tracked / untracked Wave 2D paths) was not touched: every `git add` call in this plan staged only the explicit files this plan's frontmatter names, never `git add -A`/`.`/`-a`.
- Plans 09-06 and 09-07 (the certification recommendation document, the blocking human checkpoint, and CERT-03's four-state governance-record gate) can proceed: nothing in this plan constrains their shape, and the two documented acceptance-criteria findings above (both test-name/`-k`-count mismatches, neither a functional gap) are the only open items this plan leaves behind.

---
*Phase: 09-coverage-matrix-portfolio-certification-gate*
*Completed: 2026-09-02*

## Self-Check: PASSED

- FOUND: `tests/test_portfolio_certification_gate.py`
- FOUND: `tests/test_portfolio_phase_governance.py`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-SUMMARY.md`
- FOUND: commit `f0e9f579aa` (Task 1)
- FOUND: commit `9856c7e22e` (Task 2)
- FOUND: commit `338ceea6a3` (Task 3)
