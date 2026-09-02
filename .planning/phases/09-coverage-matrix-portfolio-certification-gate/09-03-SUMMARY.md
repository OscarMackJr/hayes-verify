---
phase: 09-coverage-matrix-portfolio-certification-gate
plan: 03
subsystem: testing
tags: [ast-gate, token-sweep, measured-equality, non-vacuity-control, D9-02, D9-03, D9-05, CERT-01]

# Dependency graph
requires:
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 01
    provides: tests/test_portfolio_phase_governance.py, the file this plan extends (never rewrites or displaces its 9 existing gates)
  - phase: 09-coverage-matrix-portfolio-certification-gate
    plan: 02
    provides: src/hayes_verify/portfolio_coverage_matrix.py::build_coverage_matrix and schemas/portfolio_coverage_matrix.schema.json, the two artifacts this plan asserts over without modifying either
  - phase: 08-identity-preservation-non-substitution
    provides: tests/test_stream_phase_governance.py's _ArithmeticVisitor/_TranscriptionValueVisitor shape and _ARITHMETIC_EXEMPTIONS measured-equality discipline, copied (never imported or widened) into a Phase-9-scoped class
provides:
  - "D9-05's two legs: a positive vocabulary pin (schema/module measured-equality) and an absence sweep (portfolio-verdict token detector over module source, schema, and matrix structural keys)"
  - "D9-03's structural gate: the matrix carries no row, column, or key that spans the three streams"
  - "D9-02's derivational anti-fusion gate: an AST visitor proving no matrix value is computed across two streams, plus an in-matrix vocabulary-disjointness check"
  - "ROADMAP criterion 1 (technical coverage matrix reports per-stream coverage and asserts no portfolio-level PASS) made fully executable, in combination with plan 09-02"
affects: [09-04, 09-05, 09-06, 09-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Assembled-fragment verdict-token detector (D9-08/T-7-18's shape) with numbered fragment-tuple constant names, since a token-named constant would itself spell the token contiguously in this file's own source -- a self-inclusion trap this plan's own acceptance criteria caught and required fixing mid-execution"
    - "Copy-never-import for a prior phase's AST gate (06-CONTEXT.md's convention): _PortfolioArithmeticVisitor duplicates _ArithmeticVisitor's structure rather than importing it, keeping tests/test_stream_phase_governance.py provably untouched"
    - "Measured-equality vocabulary pins compared on both the schema side and the module side in the same assertion chain (schema_value == MODULE_CONSTANT == literal), so schema and module cannot drift apart in silence"
    - "Every absence/structural gate ships its own mandatory non-vacuity control built from synthetic data assembled in the test body -- never from the filesystem or tmp_path (D9-08)"

key-files:
  created: []
  modified:
    - tests/test_portfolio_phase_governance.py

key-decisions:
  - "Verdict-token fragment constants renamed from _PASS_TOKEN_FRAGMENTS/_FAIL_TOKEN_FRAGMENTS/_APPROVED_TOKEN_FRAGMENTS/_CERTIFIED_TOKEN_FRAGMENTS to numbered _VERDICT_TOKEN_{ONE,TWO,THREE,FOUR}_FRAGMENTS -- the original names spelled PASS/FAIL/APPROVED/CERTIFIED contiguously in the identifier itself (e.g. '_PASS_TOKEN_FRAGMENTS' contains 'PASS'), which is exactly the self-inclusion failure D9-08 exists to prevent and which Task 1's own acceptance criterion (grep for the four joined tokens returns no match) is designed to catch. Found via that literal acceptance-criteria command before committing, not discovered later."
  - "One comment line ('...ROADMAP criterion 1's \"asserts no portfolio-level PASS\" made executable') also spelled PASS contiguously and was reworded to '...ROADMAP criterion 1's no-portfolio-level-verdict clause made executable' for the same reason -- caught by the same acceptance-criteria sweep."
  - "One docstring sentence originally quoted 'result: PASS'/'status: CERTIFIED' (RB6G18's own transcribed vocabulary) to illustrate D9-07's exemption rationale; reworded to describe the fact without spelling the literal tokens, since this file's own acceptance criterion forbids any of the four joined tokens appearing contiguously anywhere in its source, including in prose describing why they are exempt elsewhere."
  - "Forbidden-callee derivation for the anti-fusion AST gate follows the plan's literal set (sum/min/max/round/abs/divmod plus any attribute call on a name spelled 'statistics') rather than reusing Phase 8's _FORBIDDEN_DERIVATION_CALLEES list (which additionally names mean/median/fmean/average as bare names) -- the plan's own action text specifies this narrower, structurally-different rule (any statistics.* attribute, not a fixed name list), and copy-and-scope means matching the new plan's own specification, not the prior phase's."
  - "_derive_reason_prefix computes each stream's reason-code prefix as the longest common leading substring of that stream's own PRIMARY_REASON_PRECEDENCE tuple, rather than typing 'PORT_AA4_'/'PORT_RB_'/'PORT_CPP3_' as literals -- matches the plan's explicit instruction that the three prefixes be derived from the adapters themselves so the assertion cannot drift from the source of truth."
  - "_ARITHMETIC_EXEMPTIONS measured empty ({}) against the real tree: _PortfolioArithmeticVisitor finds zero arithmetic/forbidden-callee nodes anywhere in src/hayes_verify/portfolio_*.py today (build_coverage_matrix counts only with len(), which is deliberately not forbidden). Left genuinely empty rather than assumed."

requirements-completed: [CERT-01]

# Metrics
duration: ~46min
completed: 2026-09-02
---

# Phase 9 Plan 3: Coverage Matrix & Portfolio Certification Gate — No-Portfolio-Verdict & Anti-Fusion Gates Summary

**Extended `tests/test_portfolio_phase_governance.py` with two independent legs proving no portfolio-level verdict can enter the coverage matrix (a measured-equality schema/module vocabulary pin plus an assembled-fragment absence sweep), a structural gate proving the matrix carries no cross-stream row/column/key, and a copied (never widened) AST anti-fusion gate proving no matrix value is derived by arithmetic across two streams — closing ROADMAP criterion 1 together with plan 09-02, and completing CERT-01.**

## Performance

- **Duration:** ~46 min
- **Started:** 2026-09-02T22:43:00Z (approx, continuing the same session as 09-02)
- **Completed:** 2026-09-02T23:29:00Z
- **Tasks:** 3
- **Files modified:** 1

## Accomplishments

- **Task 1 (D9-05's absence leg):** Four portfolio-verdict tokens (pass/fail/approved/certified, assembled uppercase at call time from module-level fragment tuples, D9-08/T-7-18's shape) swept across every `src/hayes_verify/portfolio_*.py` module, every `schemas/portfolio_*.json` schema, and the real coverage matrix's structural dict **keys** (never transcribed values, per D9-07). Both the token detector and the recursive key walker carry their own mandatory non-vacuity control, driven against synthetic offenders before either is trusted against real data.
- **Task 2 (D9-05's positive leg + D9-03):** Every closed vocabulary the matrix schema declares (root keys, stream ids, cell keys, read states, identity labels, presence states, declared-by module names, schema_version/matrix_kind consts) asserted by `==` against a literal set and then against the module's own constants in the same assertion chain — never `in`, never `issubset`. A second test proves every cell `value` sub-schema is constrained (`enum`/`const`/closed object) and none is a bare open string. A third test proves the real matrix carries no row, column, or key that spans the three streams — root keys, per-stream `stream_id` containment, and a pinned set-level word list (summary/total/aggregate/overall/portfolio/score/ratio/count) all asserted by `==` — with a non-vacuity control planting a cross-stream id and a set-level word into a synthetic matrix.
- **Task 3 (D9-02's derivational anti-fusion gate):** `_PortfolioArithmeticVisitor` — a Phase-9-scoped copy (never an import) of Phase 8's `_ArithmeticVisitor` structure — walks the AST of every `portfolio_*.py` module for arithmetic `BinOp`/`AugAssign` and forbidden-callee `Call` nodes (`sum`/`min`/`max`/`round`/`abs`/`divmod`, plus any attribute call on a name literally `statistics`; `len` deliberately exempt). Findings are compared by measured equality against `_ARITHMETIC_EXEMPTIONS`, which is genuinely empty against the real tree today. A second check walks the real matrix's stream columns for strings carrying another stream's own reason-code prefix or adapter module name — both derived structurally from the adapters, never typed — reusing D8-08's COLLAPSED vocabulary-disjointness shape one layer up. Both gates carry mandatory non-vacuity controls (three distinct synthetic AST offender shapes plus a `len()`-only control; a deliberately contaminated synthetic column).
- Self-caught and fixed, before any commit, a self-inclusion violation this same plan's own acceptance criteria are designed to catch: the original fragment-tuple constant names (`_PASS_TOKEN_FRAGMENTS`, etc.) spelled their own tokens contiguously in the identifier text, and one section-header comment and one docstring sentence separately spelled `PASS`/`CERTIFIED` in prose. All three were found by literally running the plan's own `grep`-equivalent acceptance check and corrected before committing.

## Task Commits

Each task was committed atomically:

1. **Task 1: D9-05's absence leg — the portfolio-verdict vocabulary sweep** - `ea97f536b7` (test)
2. **Task 2: D9-05's positive leg and D9-03's no-portfolio-level gate** - `0fdc24dd15` (test)
3. **Task 3: D9-02's derivational anti-fusion gate** - `87bcdd69bd` (test)

**Plan metadata:** commit staged with this SUMMARY (see below)

## Files Created/Modified

- `tests/test_portfolio_phase_governance.py` — extended from 314 lines / 9 tests (as plan 09-01 left it) to 998 lines / 22 tests. New: `real_matrix` fixture (module-scoped, built once from `read_all_streams()` + `build_coverage_matrix`); `_walk_dict_keys`; the four assembled verdict-token fragments/functions and three sweeps plus their two non-vacuity controls (Task 1); `_load_matrix_schema`, `_CELL_DEF_NAMES`, `_SET_LEVEL_WORDS`, `_stream_ids_present_in`, `_set_level_word_keys_in`, and four tests (Task 2); `_PortfolioArithmeticVisitor`, `_scan_portfolio_arithmetic`, `_ARITHMETIC_EXEMPTIONS`, `_strings_in`, `_derive_reason_prefix`, `_column_vocabulary_offenders`, and four tests (Task 3).

## Decisions Made

See `key-decisions` in the frontmatter above. All five are scoped, self-corrected adjustments discovered during this plan's own self-verification against its literal acceptance criteria; none narrowed, weakened, or reworded the plan's required gates.

## Deviations from Plan

**1. [Rule 1 - self-caught during Task 1, before first commit] Fragment-constant names and two prose spots spelled their own verdict tokens contiguously.**
- **Found during:** Task 1, running the plan's own literal acceptance-criteria command (`grep` for the four joined verdict tokens as a contiguous string) before committing.
- **Issue:** `_PASS_TOKEN_FRAGMENTS`, `_FAIL_TOKEN_FRAGMENTS`, `_APPROVED_TOKEN_FRAGMENTS`, `_CERTIFIED_TOKEN_FRAGMENTS` each spelled their own assembled token contiguously in the identifier name itself (e.g. `_PASS_TOKEN_FRAGMENTS` contains `PASS`). A section-header comment separately spelled `PASS` and a docstring sentence separately spelled `PASS`/`CERTIFIED` while illustrating D9-07's transcribed-value exemption.
- **Fix:** Renamed the four constants to `_VERDICT_TOKEN_{ONE,TWO,THREE,FOUR}_FRAGMENTS` (no token spelled in the name), with an in-line comment stating the call-order mapping in lowercase for readability only. Reworded the comment and docstring sentence to describe the same facts without spelling the literal tokens.
- **Files modified:** `tests/test_portfolio_phase_governance.py` (identifiers and prose only — no test's assertion logic changed).
- **Commit:** folded into `ea97f536b7` (Task 1) — the offending spellings never appeared in any committed revision.

No other deviations. All three tasks' acceptance criteria and this plan's own `<verification>` block were satisfied without further correction. No architectural change, no missing critical functionality beyond the self-caught fix above, and no blocking issue required Rule 2, 3, or 4.

## Issues Encountered

- **Concurrent-git-operation false failure, self-diagnosed and not a regression.** A first full-suite run was launched in the background before Task 2/3's commits were made; while it was still running, this plan's Task 2 and Task 3 commits were made in the same working tree. That run reported two failures: `tests/test_stream_adapter_ruby.py::test_the_recorded_state_is_transcribed_from_three_named_fields` (the pre-existing flaky Ruby test already documented in `09-01-SUMMARY.md` and `.planning/STATE.md` § Blockers/Concerns, tied to the unanchored Ruby/C++ commits' dependency on the sibling worktree) and `tests/test_stream_mutation_proof.py::test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical`, which failed because its own repository-porcelain-count assertion observed the count change from 256 to 257 — caused by this plan's own concurrent `git add`/`git commit` calls running against the same working tree while the suite measured it, not by any code defect. A second, fully clean full-suite run — with no concurrent git operations — was then executed after all three task commits completed: **1098 passed, 0 failed** (571.82s baseline's 1085 + this plan's 13 new tests, exact arithmetic match). Neither failure recurred. Lesson recorded here rather than left implicit: do not run `git add`/`git commit` while a background full-suite pytest run against the same tree is still in flight.

## Known Stubs

None. Every new test asserts against either the real matrix (via `read_all_streams()` + `build_coverage_matrix`) or a synthetic value built entirely within its own test body; no hardcoded empty value or placeholder was introduced.

## Threat Flags

None. Every file this plan modified is a test file scanning already-shipped, read-only artifacts (the Phase 9 matrix module and schema, and the three stream adapters' own public constants). No new network endpoint, auth path, file-access pattern, or schema change at a trust boundary was introduced.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- ROADMAP criterion 1 ("the technical coverage matrix reports per-stream coverage and asserts no portfolio-level PASS") is now closed: plan 09-02 built the reporting half, this plan closes the assertion half with two independent legs plus the structural and derivational gates D9-03/D9-02 require.
- `CERT-01` marked complete in `.planning/REQUIREMENTS.md` by this plan's state-update step (the plan's frontmatter `requirements: [CERT-01]` and ROADMAP's own tagging of both 09-02 and 09-03 as `(CERT-01)` confirm both plans jointly discharge it).
- `git diff --quiet -- src/hayes_verify/portfolio_coverage_matrix.py schemas/portfolio_coverage_matrix.schema.json` exits 0 — no Wave 2 source module or schema was modified.
- `git diff --quiet -- tests/test_stream_phase_governance.py` exits 0 — Phase 8's own AST gate was copied in structure, never imported or widened.
- Full suite re-measured cleanly at completion: **1098 passed, 0 failed** (`./.venv/Scripts/python.exe -m pytest -q`, 541.35s, no concurrent git operations).
- The protected-worktree baseline (7 modified tracked / untracked Wave 2D paths) was not touched: all `git add` calls in this plan staged only `tests/test_portfolio_phase_governance.py`, never `git add -A`/`.`/`-a`.
- Plan 09-04 (the distinct, refusal-only certification gate module) can proceed: nothing in this plan constrains its own module or schema shape, and the vocabulary/anti-fusion disciplines this plan established (measured equality, assembled-fragment absence sweeps, copy-never-widen for prior-phase gates) are the precedent 09-04/09-05 should follow.

---
*Phase: 09-coverage-matrix-portfolio-certification-gate*
*Completed: 2026-09-02*

## Self-Check: PASSED

- FOUND: `tests/test_portfolio_phase_governance.py`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-03-SUMMARY.md`
- FOUND: commit `ea97f536b7` (Task 1)
- FOUND: commit `0fdc24dd15` (Task 2)
- FOUND: commit `87bcdd69bd` (Task 3)
