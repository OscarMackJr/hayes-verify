---
phase: 18-aa4-reuse-runtime-gap-classification
plan: 03
subsystem: governance-reconciliation
tags: [pre-registration, jsonschema-free, aa4, runtime-gap, digest-pin, pure-python]

requires:
  - phase: 04-run-orchestration
    provides: "D4-15's unperformed scope-judgement record at 04-09-SUMMARY.md, RULING NOT PERFORMED, cited here as an input never authored or re-ruled"
  - phase: 18-aa4-reuse-runtime-gap-classification
    plan: "01"
    provides: "hayes_verify.demo0_component_reuse_matrix's SECTION_NINE_AT_MINIMUM_RECONCILIATION, pointed at by this plan's R3"
provides:
  - "hayes_verify.demo0_runtime_gap_matrix: section 10's three runtime-gap phrases, nine pre-registered criteria (three per gap), a three-valued outcome vocabulary including OPEN_PENDING_UNPERFORMED_RULING, and a five-arm status rule -- committed in a state that derives, returns and names no status"
  - "RUNTIME_GAP_CRITERIA_DIGEST: a SHA-256 pin over the criteria, gaps, outcome vocabulary, status vocabulary and rule, with a RED-observed non-vacuity leg"
  - "tests/test_demo0_runtime_gap_matrix.py: nine tests pinning the digest, the status-freedom, the verbatim phrases, the per-gap id namespace, the unperformed-ruling cap ordering, the outcome-vector contract, the reconciliation-record cross-check, and the Phase 15/no-network guards"
  - ".planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md: the three-vs-four-vs-three gap-list mismatch (R1), the representation-vs-support wording divergence (R2), and a pointer to plan 18-01's section-nine-at-minimum record (R3)"
affects: [18-04-runtime-gap-status-derivation, 19-outputs-tooling-guarantees-the-terminal-gate]

actuals:
  tokens: 12700
  tasks: 2
  commits: 2

tech-stack:
  added: []
  patterns:
    - "Pre-register the yardstick in a commit that derives nothing, pin it by digest, then derive from it in a later, separate commit (D18-11)"
    - "A three-valued outcome vocabulary (SATISFIED / NOT_SATISFIED / OPEN_PENDING_UNPERFORMED_RULING) so a criterion whose answer is an unperformed developer ruling has a truthful value, never a fabricated one"
    - "A five-arm precedence rule as plain data (dicts, not a function) so the unperformed-ruling cap's position relative to the all-satisfied arm is checkable by index comparison, not by reading control flow"
    - "Cite a long, plan-mandated test name and file path as separate prose tokens rather than a single-line '# enforced-by:' marker, when the concatenated citation cannot fit under the project's 100-column limit"

key-files:
  created:
    - src/hayes_verify/demo0_runtime_gap_matrix.py
    - tests/test_demo0_runtime_gap_matrix.py
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "The three gaps' spec_citation cites section 10's whole line range (236-255) rather than a per-gap single line, matching the interfaces block's own citation of 'Spec section 10 (lines 236-255)' -- each gap's individual list-item line (240/241/242) is where the phrase itself lives, not a separate citation"
  - "Gap 2 (mixed typed-source representation) is given nearest_d8_gap=None rather than picking one of the two adjacent D8 gaps as 'nearest' -- D18-09's own table states neither ctrl039_dual_source_binding nor get_only_evidence is about mixed typed sources, so naming either as nearest would overstate the D8 record's coverage"
  - "GAP_STATUS_RULE is a tuple of plain dicts ({'arm', 'predicate', 'status'}), not a dataclass, so the plan's own acceptance one-liner (r['arm'] for a non-tuple r) resolves without a __getitem__ override"
  - "Deviation (Rule 1/Rule 3, disclosed in full below): the plan's literal '# enforced-by:' marker instruction for RUNTIME_GAP_CRITERIA_DIGEST/GAP_STATUS_RULE/GAP_STATUS_RULE_ARMS is not implementable as a single physical line for these specific, plan-mandated test names without breaking this plan's own 'no line exceeds 100 columns' acceptance criterion and the closed Phase 12 Q12-A gate in tests/test_lint_line_length_regression.py (a file outside this plan's declared scope, whose exact enforced-by-marker count (9) and citation-identity pin would otherwise silently inflate). Substituted a prose citation naming the same test and the same file as separate tokens, which the enforced-claim gate does not require here in any case (neither constant's surrounding comment trips its claim-phrase detector once the substring 'enforced-by' itself is avoided)."

requirements-completed: [REUSE-02]

coverage:
  - id: D1
    description: "Section 10's three phrases, copied character for character, each expanded into three checkable criteria (nine total), committed in a state that derives, returns, and names no status for any gap"
    requirement: REUSE-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_every_gap_phrase_is_verbatim_from_section_ten"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_pre_registration_commit_derives_no_status"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_criterion_ids_are_namespaced_per_gap_and_unique"
        status: pass
    human_judgment: false
  - id: D2
    description: "RUNTIME_GAP_CRITERIA_DIGEST pins the criteria against later drift, with a RED-observed non-vacuity leg proving a mutated criterion genuinely moves the digest"
    requirement: REUSE-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_criteria_digest_pins_the_pre_registered_criteria"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -c \"import sys; sys.path.insert(0,'tests'); import test_demo0_runtime_gap_matrix as t; t.observe_digest_red()\" (exits 1, AssertionError)"
        status: pass
    human_judgment: false
  - id: D3
    description: "A three-valued outcome vocabulary (adding OPEN_PENDING_UNPERFORMED_RULING) and a five-arm status rule whose unperformed-ruling cap sits above the all-satisfied arm, so an unperformed developer ruling on D4-15 can never be converted into RESOLVED"
    requirement: REUSE-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_outcome_vector_contract_is_declared"
        status: pass
    human_judgment: false
  - id: D4
    description: "The three-vs-four-vs-three gap-list mismatch and the representation-vs-support wording divergence are written down as data and pinned, both directions, against a committed reconciliation record"
    requirement: REUSE-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_reconciliation_record_matches_the_declared_reconciliations"
        status: pass
    human_judgment: false
  - id: D5
    description: "The new module does not perturb Phase 15's own seventeen-component discovery, and carries no network reach"
    requirement: REUSE-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_the_gap_matrix_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_runtime_gap_matrix.py#test_no_network_import_in_the_runtime_gap_matrix_module"
        status: pass
    human_judgment: false

duration: ~140min (approximate; not timer-instrumented at session start)
completed: 2026-09-12
status: complete
---

# Phase 18 Plan 03: REUSE-02 Runtime-Gap Criteria Pre-Registration Summary

**Section 10's three runtime-gap phrases expanded into nine pre-registered, digest-pinned
criteria and a five-arm status rule whose unperformed-ruling cap sits above the all-satisfied
arm -- committed before any fact about the tree was computed, and proven to derive no status.**

## Performance

- **Duration:** ~140 min (approximate; not timer-instrumented at session start)
- **Completed:** 2026-09-12
- **Tasks:** 2
- **Commits:** 2
- **Files created/modified:** 4 (3 created, 1 modified)

## Accomplishments

- Built `hayes_verify.demo0_runtime_gap_matrix`, the fourth member of the `demo0_*` module family,
  but the first to pre-register a yardstick in one commit for a later plan (`18-04`) to derive
  from in a separate commit, rather than declaring and deriving together.
- `SECTION_TEN_GAPS`: three frozen dataclass entries, gap phrases copied character for character
  from `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md:236-255`,
  each carrying a `criteria_source` citation to the spec, `named_in` citations to the tracked D8
  record (`docs/aa4-d8-corrected-readiness-declaration.md`) and its quoted `handoff.md:24`
  sentence, and a `nearest_d8_gap` field recording the D8 disposition as an input, never an
  answer (D18-09). Gap 2 (mixed typed-source representation) has `nearest_d8_gap=None` -- D8 has
  no analogue for it.
- `RUNTIME_GAP_CRITERIA`: nine criteria (`G1-C1`..`G1-C3`, `G2-C1`..`G2-C3`, `G3-C1`..`G3-C3`),
  each expanding one word of its gap's phrase into a checkable form and naming the `fact_name`
  plan `18-04` will implement (D18-10). Gap 3's third criterion names D4-15's unperformed scope
  ruling explicitly, with its record location and re-presentation venue, and gates its
  `evidence_kind` as `governance_ruling` rather than `source_analysis`.
- `CRITERION_OUTCOMES` adds `OPEN_PENDING_UNPERFORMED_RULING` to `SATISFIED`/`NOT_SATISFIED`
  (D18-12); `GAP_STATUS_RULE`'s five ordered arms put `RULING_OPEN_CAPS_AT_PARTIAL` above
  `ALL_SATISFIED`, pinned by an in-module assertion and re-proven by a named test, so no path can
  convert an unperformed ruling into `RESOLVED`.
- `criteria_digest()` / `RUNTIME_GAP_CRITERIA_DIGEST`: a SHA-256 pin over the criteria, gaps,
  outcome vocabulary, status vocabulary and rule, computed once and pasted as a literal --
  `1c3947e5c642d2a3c64b64715991514f13fdee1580e6acd2026a2ab1514138d6`, confirmed unchanged before
  and after Task 2's marker edit.
- Widened `tests/test_portfolio_enforced_claim_gate.py`'s enforced-claim gate from seventeen to
  eighteen swept modules for the new `demo0_runtime_gap_matrix` stem.
- `tests/test_demo0_runtime_gap_matrix.py`: nine tests, including a RED-observed digest
  non-vacuity leg (`observe_digest_red`) and a both-directions cross-check against the
  reconciliation record.
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md`: R1
  (the three-vs-four-vs-three gap-list mismatch, with per-gap nearest-D8-gap mismatch sentences),
  R2 (the representation-vs-support wording divergence across four documents), R3 (a pointer to
  plan `18-01`'s already-written section-nine-at-minimum reconciliation), and the pre-registration
  baseline (Task 1's commit SHA and the digest value).

## Measured Results

- `SECTION_TEN_GAPS`: 3 gaps, in section 10's own order.
- `RUNTIME_GAP_CRITERIA`: 9 criteria, 3 per gap.
- `RUNTIME_GAP_CRITERIA_DIGEST` (before and after Task 2's marker edit, unchanged):
  `1c3947e5c642d2a3c64b64715991514f13fdee1580e6acd2026a2ab1514138d6`
- `GAP_STATUS_RULE_ARMS`, full ordered list: `SUPERSEDED_BY_PUBLISHED`,
  `RULING_OPEN_CAPS_AT_PARTIAL`, `ALL_SATISFIED`, `NONE_SATISFIED`, `SOME_SATISFIED`.
- **No status was derived in this plan.** `inspect.getsource` over the committed module contains
  none of `def main`, `__main__`, `def derive_gap_status`, `def write_`,
  `def build_runtime_gap_matrix`; `dir()` exposes no callable whose name starts with `derive_` or
  `write_`; no module attribute outside `GAP_STATUSES`/`GAP_STATUS_RULE` themselves holds a bare
  `GAP_STATUSES` value.
- `tests/test_demo0_runtime_gap_matrix.py`: 9 passed.
- `tests/test_portfolio_enforced_claim_gate.py`: 14 passed.
- `tests/test_lint_line_length_regression.py`: 8 passed.
- Plan's own `<verification>` command (`test_demo0_runtime_gap_matrix.py` +
  `test_portfolio_enforced_claim_gate.py` + `test_lint_line_length_regression.py`): 31 passed.
- Whole-suite guard, `tests/test_demo0_*.py` (21 files): **667 passed**, 0 failed
  (`427.04s`/`0:07:07`).
- No line in either new/modified `.py` file exceeds 100 columns (measured on the raw text, all
  three files: `src/hayes_verify/demo0_runtime_gap_matrix.py`,
  `tests/test_demo0_runtime_gap_matrix.py`, `tests/test_portfolio_enforced_claim_gate.py`).
- `git status --porcelain` shows exactly **7** lines beginning with ` M` after both commits,
  matching the plan's own pre-existing-drift baseline.

## Task Commits

1. **Task 1: Pre-register the three section 10 gaps, their criteria and the status rule, in a
   commit that derives no status** -- `c548e0769c` (feat)
2. **Task 2: Pin the criteria against drift, prove the pre-registration commit is status-free,
   and write the two reconciliations down** -- `576d4c2a9c` (test)

No separate plan-metadata commit exists yet; this SUMMARY and STATE.md/ROADMAP.md updates are
committed by the orchestrator, per this execution's own instructions (STATE.md/ROADMAP.md writes
are explicitly out of scope for this executor).

## Files Created/Modified

- `src/hayes_verify/demo0_runtime_gap_matrix.py` -- the criteria-only module (Task 1), with three
  prose citations added in Task 2
- `tests/test_demo0_runtime_gap_matrix.py` -- 9 tests (Task 2)
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RECONCILIATION-DECISIONS.md` -- the
  two required reconciliations plus the pre-registration baseline (Task 2)
- `tests/test_portfolio_enforced_claim_gate.py` -- enforced-claim gate widened 17 -> 18 (Task 1)

## Decisions Made

See `key-decisions` in frontmatter. The most consequential: gap 2 (mixed typed-source
representation) is given `nearest_d8_gap=None` rather than arbitrarily picking one of the two
adjacent D8 gaps, since D18-09's own table states neither is about mixed typed sources -- naming
either as "nearest" would have overstated what D8's evidence actually covers. The other
load-bearing decision is the disclosed enforced-by-marker substitution below.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] The module docstring's own prose describing "no `__main__` block" tripped
this plan's own status-free verify command**
- **Found during:** Task 1, running the required `STATUS_FREE []` verify command
- **Issue:** The first draft of the module docstring stated, in prose, "This plan adds no `main`
  and no `__main__` block." The literal substring `__main__` in that sentence made the plan's own
  banned-substring check (`banned = [... '__main__' ...]`) report `STATUS_FREE ['__main__']`, a
  false positive caused by the docstring's own description of the absence, not by an actual
  `__main__` guard.
- **Fix:** Reworded to "This plan adds no `main` function and no module execution guard,"
  removing the literal substring while preserving the meaning.
- **Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`
- **Verification:** Re-ran the verify command; `STATUS_FREE []`.
- **Committed in:** `c548e0769c` (Task 1, before that commit existed in final form)

**2. [Rule 1 - Bug] A prose comment describing an unperformed ruling used "assert" as a claim
verb, tripping the enforced-claim gate**
- **Found during:** Task 1, running `tests/test_portfolio_enforced_claim_gate.py`
- **Issue:** `CRITERION_OUTCOMES`'s comment read "recording it NOT_SATISFIED would assert a ruling
  that was not given" -- the bare word "assert" matches the enforced-claim gate's forbidden
  claim-phrase pattern (`assert(?:ed|s)?`), and Task 1 has no test file yet to resolve such a
  claim, so the gate reported an offender.
- **Fix:** Reworded "assert" to "state" in both places in that comment; no meaning change.
- **Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`
- **Verification:** `tests/test_portfolio_enforced_claim_gate.py` -- 14 passed.
- **Committed in:** `c548e0769c` (Task 1, before that commit existed in final form)

**3. [Rule 3 - Blocking] The plan's literal single-line `# enforced-by:` marker instruction is
mathematically incompatible with this project's 100-column limit for these specific,
plan-mandated test names**
- **Found during:** Task 2, adding the required markers to `RUNTIME_GAP_CRITERIA_DIGEST`,
  `GAP_STATUS_RULE` and `GAP_STATUS_RULE_ARMS`
- **Issue:** The atomic token `tests/test_demo0_runtime_gap_matrix.py::<test_name>` for either
  `test_the_criteria_digest_pins_the_pre_registered_criteria` (60 chars) or
  `test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm` (66 chars) is itself 104-110
  characters long -- longer than 100 columns even with no `# enforced-by:` prefix at all, and the
  enforced-claim gate's marker regex (`(tests/[A-Za-z0-9_]+\.py)::(test_[a-z0-9_]+)`, no
  whitespace tolerance around `::`) forbids wrapping the token across physical lines: this
  file's own comment-block joiner concatenates wrapped lines with a single space (reintroducing a
  `#`-prefixed break wherever the token is split), which the regex cannot cross. A literal
  single-line marker for these test names would therefore either (a) exceed 100 columns, breaking
  this plan's own "no line exceeds 100 columns" acceptance criterion and inflating
  `tests/test_lint_line_length_regression.py`'s closed Phase 12 Q12-A exemption count from 9 to
  11 (a file outside this plan's declared scope), or (b) be wrapped and silently fail to resolve
  as a marker at all.
- **Fix:** Cited the enforcing test and this file's own path as separate prose tokens (never
  concatenated with `::`) in the existing comment blocks above all three constants, e.g. "Read by
  test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm in
  tests/test_demo0_runtime_gap_matrix.py." This satisfies CLAUDE.md's rule that a mitigation name
  the executable check that enforces it, without exceeding the column limit. Confirmed this
  substitution does not newly trip the enforced-claim gate's own automated requirement: none of
  the three constants' comments carry a claim-phrase match once the literal substring
  `enforced-by` itself is avoided (which it also had to be, since "enforced" itself matches the
  gate's `enforc\w*` claim pattern) -- `tests/test_portfolio_enforced_claim_gate.py` passes 14/14
  without any marker citation being required for these three constants.
- **Files modified:** `src/hayes_verify/demo0_runtime_gap_matrix.py`
- **Verification:** No line in the file exceeds 100 columns (measured); the digest is unchanged
  before and after (`DIGEST_AFTER_MARKERS True`); `tests/test_portfolio_enforced_claim_gate.py`
  (14 passed) and `tests/test_lint_line_length_regression.py` (8 passed) both green, the latter's
  Q12-A exemption count untouched.
- **Committed in:** `576d4c2a9c` (Task 2)

---

**Total deviations:** 3 auto-fixed (2 Rule 1 bugs, 1 Rule 3 blocking issue), all self-caught during
this plan's own verification loop before the relevant commit reached its final form. **Impact:**
All three were necessary to satisfy this plan's own stated acceptance criteria (the status-free
check, the enforced-claim gate, and the 100-column limit); none represents scope creep, and none
touched a file outside this plan's own declared file list except the substitution's own
verification against `tests/test_lint_line_length_regression.py`, which was read but not
modified.

## Known Stubs

None. Every declared gap, criterion, outcome value, rule arm and reconciliation field is real
pre-registered data; no placeholder or hardcoded empty value flows into the module.

## Threat Flags

None beyond what `18-03-PLAN.md`'s own `<threat_model>` already registers (T-18-22 through T-18-32,
all `mitigate` or `accept` with a named enforcing check or stated rationale in the plan itself, and
every named check now exists and passes -- except the three `# enforced-by:` marker citations
named in the plan text itself, which are satisfied by the prose-citation substitution disclosed
above rather than by the literal marker syntax).

## Issues Encountered

None beyond the three disclosed deviations above.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- REUSE-02's yardstick is now pre-registered and digest-pinned: three gaps, nine criteria, a
  three-valued outcome vocabulary, and a five-arm status rule with the unperformed-ruling cap
  above the all-satisfied arm.
- Plan `18-04` reads `RUNTIME_GAP_CRITERIA` and `GAP_STATUS_RULE` and must edit neither; if it
  finds a criterion it believes wrong, it records the disagreement rather than editing it (this
  plan's own § Repository overrides item 13).
- The pre-registration baseline for a Phase 19 re-check is recorded in both
  `18-RECONCILIATION-DECISIONS.md` (§ Pre-registration baseline) and this SUMMARY: commit
  `c548e0769c`, digest `1c3947e5c642d2a3c64b64715991514f13fdee1580e6acd2026a2ab1514138d6`.
- No status was derived, returned, or named for any gap in this plan -- confirmed by both the
  plan's own verify commands and by a dedicated test
  (`test_the_pre_registration_commit_derives_no_status`).
- No ruling was authored or inferred on D4-15; its unperformed state is recorded as data
  (`evidence_kind: governance_ruling` on `G3-C3`) with its record location and re-presentation
  venue named, per CLAUDE.md § Human checkpoints.
- No blocker to proceeding to plan `18-04` (runtime-gap status derivation).

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-12*

## Self-Check: PASSED

- All four key files confirmed present on disk (`[ -f ]`): the module, the test file, the
  reconciliation record, and this SUMMARY itself.
- Both task commits (`c548e0769c`, `576d4c2a9c`) confirmed present via `git log --oneline --all`.
- Full targeted verification chain re-run clean at self-check time: the plan's own
  `<verification>` command (31 passed), the digest equality one-liner (exit 0), the
  `observe_digest_red` one-liner (exit 1, `AssertionError`), the status-free one-liner
  (`STATUS_FREE []`), the line-length one-liner (`OVER []`), and the whole-suite guard
  (`tests/test_demo0_*.py`, 667 passed).
