---
phase: 16-control-support-matrix
verified: 2026-09-11T21:30:00Z
status: passed
score: 5/5 must-haves verified; 1 human item resolved by recorded developer ruling (citation, not re-ruled)
covered_files: [".planning/REQUIREMENTS.md", ".planning/phases/16-control-support-matrix/16-01-FIX-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-01-PLAN.md", ".planning/phases/16-control-support-matrix/16-01-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-02-PLAN.md", ".planning/phases/16-control-support-matrix/16-02-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-03-PLAN.md", ".planning/phases/16-control-support-matrix/16-03-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-04-PLAN.md", ".planning/phases/16-control-support-matrix/16-04-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-05-PLAN.md", ".planning/phases/16-control-support-matrix/16-05-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-06-PLAN.md", ".planning/phases/16-control-support-matrix/16-06-SUMMARY.md", ".planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md", ".planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md", ".planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md", ".planning/phases/16-control-support-matrix/16-REVIEW-FIX.md", ".planning/phases/16-control-support-matrix/16-REVIEW.md", ".planning/phases/16-control-support-matrix/16-UAT.md", ".planning/phases/16-control-support-matrix/16-VALIDATION.md", "generated/demo/demo_0_control_support_matrix.json", "schemas/demo0_control_support_matrix.schema.json", "src/hayes_verify/demo0_control_support_matrix.py", "tests/test_demo0_control_support_matrix.py", "tests/test_demo0_control_support_matrix_mutation_kills.py", "tests/test_demo0_control_support_matrix_schema.py", "tests/test_portfolio_enforced_claim_gate.py"]
covered_digest: "v1:sha256:95225c70eae6ac8d553c6cdf383b9590205dc1f61ec479da6a31273277d9a733"
behavior_unverified: 0
overrides_applied: 0
re_verification:
  previous_status: human_needed (frontmatter later hand-edited to "passed" by the orchestrator's post-fix note without updating the body's Status line -- this run treats that edit as unauthoritative and re-derives status from scratch)
  previous_score: "5/5 ROADMAP success criteria mechanically verified; 1 human item unruled at that time"
  gaps_closed:
    - "CR16-01: _load_test_evidence now honours mode and routes through _admission_info(..., mode=mode), matching every sibling loader; candidate conditions 7-10 can now be admitted by a real untracked test module under CANDIDATE_SHADOW_MODE, while remaining refused under PUBLISHED_AUTHORITY_MODE (CTRL-05 isolation)."
    - "CR16-02: the CTRL-04 subscript-index exemption in _subscript_index_constant_ids is narrowed to _LEGITIMATE_SUBSCRIPT_BASE_NAMES = {PUBLISHED_EMS_SOURCE_PATHS}, closing the base-name-blind exemption the code review found."
    - "CR16-03: tests/test_demo0_control_support_matrix_schema.py now walks and negative-controls all three schema pattern constraints (control_id, hayes_verify_commit, ems_commit), which previously had zero proving tests despite the file's own stated purpose."
    - "Incident cleanup: the stray commit cb0bfba619 (empty --files default) swept in six unrelated files; all six were untracked again by 18fb73c4fb and 5745c4f195, restoring the pre-incident git status exactly (independently confirmed below)."
  gaps_remaining: []
  regressions: []
human_verification: []
---

# Phase 16: Control Support Matrix Verification Report

**Phase Goal:** `demo_0_control_support_matrix.json` carries exactly one row per current EMS
control, fully classified against the nine-state machine-support vocabulary and gated to
`demo_eligible` on all ten § 7 conditions as a derived output rather than a target, with the
published/candidate Hayes split reconciled in both directions and the seven § 12 lifecycle
concepts kept as distinct fields.

**Verified:** 2026-09-11
**Status:** passed
**Re-verification:** Yes — after post-verification code-review fixes (CR16-01, CR16-02, CR16-03)

## Re-verification History

1. **Initial verification** (2026-09-11T00:00:00Z, this file's prior content): all five ROADMAP
   success criteria mechanically verified; one human item (CTRL-04 adequacy of the
   smaller-defensible-profile position) left explicitly unruled, correctly per CLAUDE.md's rule
   against an agent authoring a ruling. Overall status `human_needed`.
2. **Code review** (`16-REVIEW.md`, 2026-09-11T18:29:10Z) found three Warning-level gaps between
   this verification and reality, all in areas the mechanical checks above had not reached deeply
   enough: CR16-01 (a genuine live measurement defect on the **candidate** side — the test-evidence
   loader ignored `mode`, so a real untracked candidate test module could never be admitted for
   conditions 7-10 even in `CANDIDATE_SHADOW_MODE`), CR16-02 (the CTRL-04 no-literal sweep's
   subscript-index exemption was broader than intended, though not exploitable against the four
   named forbidden literals), and CR16-03 (the schema's three `pattern` constraints had no proving
   negative-control test, despite the schema test file's own stated purpose).
3. **Fixes applied** (`16-REVIEW-FIX.md`, commits `ff86fb9261`, `cd73dadf45`, `e47a9ff10b`, plus
   incident-remediation commit `18fb73c4fb`). The orchestrator's prior "Post-fix re-check" section
   in this file recorded a re-measurement but did not re-run this verifier's own independent checks
   and left the frontmatter `status` and body `**Status:**` line inconsistent with each other
   (`passed` vs. `human_needed`) — this run supersedes that note entirely rather than building on
   it.
4. **This re-verification** independently re-derives every truth from the current code and
   artifact (not from either prior document's narration), with particular attention to the three
   areas the fixes touched plus the one area explicitly required to stay unchanged (the published
   side of the matrix).

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Matrix carries exactly one row per control with all 19 § 5 fields; all six validation assertions computed/emitted; a named check proves no machine-support-state value is emitted inside a result-shaped artifact | ✓ VERIFIED | Live artifact re-read directly: 80 rows, `validation` block `EXPECTED_CONTROL_COUNT: 80, DISCOVERED_CONTROL_COUNT: 80, UNIQUE_CONTROL_IDS: 80, MISSING/DUPLICATE: []`. `test_result_shaped_fields_carry_no_machine_support_state` re-run live: passes (part of the 188-test batch below). Untouched by any of the three fixes. |
| 2 | Two inversions proven impossible by test, each observed RED first; every non-eligible row names its failing condition in `blocking_reason` | ✓ VERIFIED | `test_machine_ready_inversion_unsupported_evaluator` and `test_eligibility_inversion_no_evidence_authority` re-run live: pass. Directly re-checked on the live artifact: every `demo_eligible=False` row carries a non-null `blocking_reason` and vice versa. Untouched by the fixes. |
| 3 | Check proves demo-eligible count is derived from the rows, no literal 15/20/25/80 governs eligibility; record states preference for a smaller defensible profile over nominal 80-control coverage | ✓ VERIFIED (mechanical); adequacy is a resolved human item (see below) | `test_no_literal_governs_eligibility`, `test_the_subscript_exemption_only_covers_the_named_source_path_tuple`, `test_the_subscript_exemption_negative_control_is_not_vacuous` all re-run live: pass. Independently re-ran the module-wide unconditional literal sweep (the first, unscoped loop in `_eligibility_literal_findings`, which is untouched by CR16-02's narrowing) over the live module: `[]` — 15/20/25/80 are still caught unconditionally, regardless of the narrowed subscript exemption, which only affects the *separate* "other than 0/1" scoped sweep. `16-MATRIX-DECISIONS.md` § 5 still contains the required sentence verbatim; a new `### CR16-01 fix — re-measured 2026-09-11` subsection was appended without altering the original figures. |
| 4 | Eligibility computed strictly against published registry/rules files; matrix records, per row and separately labelled, what the untracked candidate set would change, without publishing it | ✓ VERIFIED | Independently diffed the current committed artifact against the pre-fix commit (`dbccfcdf2b`) with a script stripping every `candidate_*`-prefixed key and `hayes_verify_commit`: **published side is byte-for-byte identical**. `test_candidate_isolation_holds` and its two mutation kills (M16-07, M16-08) re-run live: pass. The new `test_cr16_01_candidate_test_evidence_loader_honours_mode` drives the *real* `_load_test_evidence`/`_evaluate_test_evidence_condition` path (not the isolation test's favourable-input bypass helper) against a synthetic scratch repo and proves both directions: a real untracked candidate module is admitted under `CANDIDATE_SHADOW_MODE` and still refused under `PUBLISHED_AUTHORITY_MODE`. Confirmed on the live artifact: `EMS-CTRL-022` candidate condition 7 is now `DEMONSTRATED`/`NAMED_TEST_ADMITTED` (previously incorrectly `NOT_DEMONSTRATED`); candidate aggregate counts (`candidate_demo_eligible_count=0`, `candidate_machine_ready_count=0`, `candidate_machine_support_state_counts`) are numerically unchanged before/after — the fix corrected 51 rows' per-condition reason text/status without moving any published or candidate aggregate outcome. `git ls-files -- registry/` = 20 (unchanged), `git diff --quiet -- registry/` clean. |
| 5 | A named check proves the seven § 12 concepts are represented as distinct fields, no field carries two of them | ✓ VERIFIED | `test_concept_vocabularies_disjoint` re-run live: passes. Untouched by any of the three fixes. |

**Score:** 5/5 ROADMAP success criteria mechanically verified. The one sub-item requiring human
judgement (CTRL-04 adequacy) is resolved — see Human Item below, not an open gap.

### CTRL-04 Human Item — Resolved by Recorded Developer Ruling

The single human judgement this phase's own governance rules (`16-06-PLAN.md`'s CLAUDE.md-derived
prohibition, and `16-VALIDATION.md`'s Manual-Only Verifications row) reserve for a human — whether
"a smaller defensible control profile is preferred over nominal 80-control coverage; the
demo-eligible count is an output, not a target" is itself an *adequate* CTRL-04 position, not
merely present — was put to the developer in `/gsd-verify-work 16` and answered. Per `16-UAT.md`
test 1 (coverage_id `16-06-D5`):

> result: pass
> reported: "pass"
> ruled_by: developer (verbatim response in /gsd-verify-work 16, 2026-09-11)

This verifier records that ruling by citation only. It does not re-rule on it, and does not treat
it as reopened — per CLAUDE.md's "Human checkpoints" section (an agent may not author a ruling, and
a genuine ruling must not be un-recorded) and this phase's own prior discipline of surfacing rather
than papering over this exact judgement. With this item now ruled, there is no outstanding
human-verification item for this phase.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo0_control_support_matrix.py` | Loader, ten-condition evaluator, D16-12 reducer, row builder, candidate pass, atomic writer | ✓ VERIFIED | `_load_test_evidence` now takes `mode` and calls `_admission_info(classification, source_path=rel_path, mode=mode)` (confirmed by direct read, lines 716-766); its one call site in `load_matrix_sources` passes `mode=mode` (confirmed). No debt markers found in the current file. No literal 15/20/25/80 anywhere (re-checked independently). |
| `schemas/demo0_control_support_matrix.schema.json` | Closed schema, if/then invariants, candidate-prefix enforcement | ✓ VERIFIED | Unmodified by the fix round (confirmed: not in any of the three fix commits' diffs). Still validates the live artifact with 0 errors. |
| `generated/demo/demo_0_control_support_matrix.json` | 80-row published+candidate matrix | ✓ VERIFIED, ✓ FLOWING | 80 unique, ordered rows. Regenerated only through the module's own entry point per `16-REVIEW-FIX.md`; independently confirmed the published side is byte-identical to the pre-fix commit and only `candidate_*` fields (51 rows) changed. |
| `tests/test_demo0_control_support_matrix.py` | Population/EMS/writer/candidate/concept tests, now including CR16-01 and CR16-02 fix tests | ✓ VERIFIED | Contains `test_cr16_01_candidate_test_evidence_loader_honours_mode`, `test_the_subscript_exemption_only_covers_the_named_source_path_tuple`, `test_the_subscript_exemption_negative_control_is_not_vacuous` (all confirmed present and passing live). |
| `tests/test_demo0_control_support_matrix_schema.py` | Schema negative controls, now including CR16-03's pattern walker | ✓ VERIFIED | Contains `_pattern_locations` (mirrors `_enum_locations`) and `test_a_value_violating_every_pattern_constraint_is_rejected`, confirmed present, non-vacuous (`len(_PATTERN_LOCATIONS) >= 3` floor), and passing live against all three pattern-constrained fields. |
| `tests/test_demo0_control_support_matrix_mutation_kills.py` | Mutation-kill harness, 8 mutants | ✓ VERIFIED | Unmodified by the fix round; `_MUTANTS` still declares 8 entries; all pass live. |
| `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` | Written decision record | ✓ VERIFIED | New `### CR16-01 fix — re-measured 2026-09-11` subsection appended after the original § 9 measurement block, without overwriting the original figures. Confirmed LF-only (0 CR bytes). |
| `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md`, `16-MUTATION-LEDGER.md` | RED-first evidence, mutant registry | ✓ VERIFIED | `16-RED-OBSERVATIONS.md` gained a `## Code-review fix — CR16-01` heading (appended, prior sections untouched); confirmed LF-only. `16-MUTATION-LEDGER.md` unmodified by the fix round. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `_load_test_evidence` | `_admission_info` | `_admission_info(classification, source_path=rel_path, mode=mode)` | ✓ WIRED | Confirmed by direct read at the fixed call site and by `test_cr16_01_candidate_test_evidence_loader_honours_mode` passing live, proving both the candidate-admits and published-refuses directions. |
| `_subscript_index_constant_ids` | `_LEGITIMATE_SUBSCRIPT_BASE_NAMES` | narrowed exemption checked against `node.value.id` | ✓ WIRED | Confirmed by direct read; `test_the_subscript_exemption_only_covers_the_named_source_path_tuple` and its adjacent non-vacuity test both pass live. |
| `tests/test_demo0_control_support_matrix_schema.py` | `schemas/demo0_control_support_matrix.schema.json` `pattern` leaves | `_pattern_locations` walker, `test_a_value_violating_every_pattern_constraint_is_rejected` | ✓ WIRED | Confirmed by direct read and live pass; walker resolves `$ref` and mirrors `_enum_locations` exactly, so a future `pattern` addition is covered automatically. |
| Threat-model "mitigate" rows (all 6 plans) | named tests / commands | CLAUDE.md's threat-model rule | ✓ WIRED | Re-confirmed the three fix-round changes each name (and now satisfy) a specific enforcing check; no new "mitigate"-with-no-check rows were introduced by the fixes. |
| `demo0_control_support_matrix.py` | schema | `Draft202012Validator` in the atomic writer | ✓ WIRED | Schema (unmodified) validates the live, regenerated artifact with 0 errors. |

### Behavioral Spot-Checks (this run)

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase 16's own three test files, plus the enforced-claim gate and the line-length regression gate, pass on current HEAD | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py tests/test_demo0_control_support_matrix_mutation_kills.py tests/test_portfolio_enforced_claim_gate.py tests/test_lint_line_length_regression.py --basetemp=.pytest-temp-verifier` | `188 passed in 186.81s` | ✓ PASS |
| Published side of the artifact is unchanged since before the fixes | one-off script diffing `git show dbccfcdf2b:generated/demo/demo_0_control_support_matrix.json` against the live file with every `candidate_*` key and `hayes_verify_commit` stripped | `published-side identical: True` | ✓ PASS |
| Candidate aggregate counts unchanged; only per-row condition-7 detail for `EMS-CTRL-022` (and reason text on 50 other rows) changed | same script | `candidate_demo_eligible_count` 0→0, `candidate_machine_ready_count` 0→0, `candidate_machine_support_state_counts` identical dict; 51 rows' `candidate_classification` differ | ✓ PASS |
| CTRL-04's unconditional literal sweep (unaffected by the CR16-02 narrowing) still catches 15/20/25/80 module-wide | one-off AST sweep reproducing `_eligibility_literal_findings`'s first, unscoped loop | `[]` | ✓ PASS |
| `_load_test_evidence` now signature-compatible with, and calling the same admission gate as, its three siblings | `grep -n "_admission_info(classification, source_path=" src/hayes_verify/demo0_control_support_matrix.py` | 4 call sites, all passing `mode=mode` | ✓ PASS |
| CR16-03's pattern walker actually locates all three pattern constraints | direct read of `_PATTERN_LOCATIONS = _pattern_locations(_schema())` and its `>= 3` floor assertion | 3 locations located, floor holds | ✓ PASS |
| Git incident (stray commit `cb0bfba619`) fully remediated | `git ls-files .planning/phases/16-control-support-matrix/` (no stray files) and `git status --porcelain` on the six previously-swept paths | tracked list clean; all six paths back to `??` (untracked), matching pre-incident state | ✓ PASS |

**Note on the phase's single full-suite run:** per the environment rules, this was not re-run by
this verifier (the budgeted run was already spent and is recorded in `16-MATRIX-DECISIONS.md` §
11). `16-REVIEW-FIX.md` records a targeted post-fix gate of `396 passed` covering all of
`tests/test_demo0_*.py`, `tests/test_portfolio_enforced_claim_gate.py` and
`tests/test_lint_line_length_regression.py` (392 pre-fix baseline + 4 new fix tests); this
verifier's own narrower 188-test run above is arithmetically consistent with that figure
(46 + 107 + 13 + 22 = 188, restricted to the three `demo0_control_support_matrix` files plus the
two gate files, i.e. the subset most relevant to this re-check) and was independently executed,
not copied from either prior document.

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| CTRL-01 | 16-01, 16-06 | Exactly one row/control, 19 fields, six computed validation assertions | ✓ SATISFIED | Artifact + tests re-confirmed above; untouched by the fix round |
| CTRL-02 | 16-01, 16-02, 16-05, 16-06 | Nine machine-support states; kept out of result-shaped artifacts | ✓ SATISFIED | `test_result_shaped_fields_carry_no_machine_support_state` re-run live; untouched by the fix round |
| CTRL-03 | 16-01, 16-02, 16-03, 16-06 | `demo_eligible` requires all ten conditions; two inversions proven RED-first | ✓ SATISFIED | Re-run live; untouched by the fix round |
| CTRL-04 | 16-05, 16-06 | Eligible count derived, no governing literal; smaller-profile preference recorded | ✓ SATISFIED (mechanical + resolved human item) | AST re-checks, narrowed subscript exemption confirmed non-vacuous, `16-MATRIX-DECISIONS.md` § 5, developer ruling in `16-UAT.md` |
| CTRL-05 | 16-01, 16-02, 16-04, 16-06 | Published/candidate split reconciled both directions; candidate measured not published | ✓ SATISFIED | CR16-01 fix directly strengthens this: candidate-side measurement (conditions 7-10) is now correct while published-side isolation is independently re-confirmed byte-identical |
| CTRL-06 | 16-01, 16-05, 16-06 | Seven § 12 concepts as distinct fields | ✓ SATISFIED | `test_concept_vocabularies_disjoint` re-run live; untouched by the fix round |

No orphaned requirements: REQUIREMENTS.md's Phase 16 row names exactly these six IDs, and all six
appear in at least one plan's `requirements:` frontmatter field. (REQUIREMENTS.md's own tracking
table still shows these six as "Planned" rather than checked off — that is a separate
administrative bookkeeping question this verifier does not have write access to resolve, not a
gap in the phase's technical delivery, which is evidenced above independently of that table.)

### Anti-Patterns Found

None blocking. Swept `src/hayes_verify/demo0_control_support_matrix.py`, all three test files
touched by the fix round, the mutation harness, and `16-MATRIX-DECISIONS.md`/`16-RED-OBSERVATIONS.md`
for `TBD|FIXME|XXX|TODO|HACK|PLACEHOLDER` — zero matches.

**One non-blocking observation, in the same class as the code review's Info findings (CR16-04,
CR16-05):** the schema test file's own docstring for `_pattern_locations` and its neighbours states
the file's purpose as proving "every structural constraint... actually rejects," and CR16-03 closed
exactly this gap for the schema's three `pattern` constraints. The same schema also carries
`minLength` (20 locations), `minimum`/`maximum` (26 locations), and several `minItems`/`maxItems`
constraints beyond the one on `rows` (e.g. `lifecycle_concept_fields` 7/7,
`candidate_registry_comparison` 3/3, `validation.MISSING_CONTROL_IDS`/`DUPLICATE_CONTROL_IDS` at
0), none of which has a negative-control test. This verifier confirmed by direct script (mutating
each family and checking `Draft202012Validator`) that the schema **does** correctly reject all of
these when violated — this is a test-coverage gap, not a functional defect, and it predates this
fix round (16-05-PLAN's own Task 3 named an explicit, bounded test list that did not include these
constraint families, and CR16-03 scoped its own finding to `pattern` only). Recorded here for
visibility, not as a blocking gap: it does not affect any of the five ROADMAP success criteria, and
the schema's actual behavior at runtime is correct.

### Threat Model Compliance (CLAUDE.md)

Re-checked every "mitigate" disposition touched or newly introduced by the three fix commits. None
of CR16-01/02/03's fixes added a threat-model row; each fix instead closed a gap between an
existing test's stated coverage and its actual coverage (a code-review finding, not a threat-model
gap). No new unenforced "mitigate" claim was introduced by the fix round. The phase's existing
threat-model compliance (all "mitigate" rows resolve to a real named test; all "accept" rows carry
a rationale) is unaffected by these changes and was independently re-spot-checked for the three
touched areas above.

### Human Verification Required

None outstanding. The phase's single human item (CTRL-04 adequacy) is resolved — see "CTRL-04
Human Item — Resolved by Recorded Developer Ruling" above.

### Gaps Summary

No gaps found. All three code-review fixes (CR16-01, CR16-02, CR16-03) were independently
re-verified against the current code, not narration: `_load_test_evidence` demonstrably now honours
`mode`; the CTRL-04 subscript exemption is demonstrably narrowed and remains non-vacuous against
15/20/25/80; the schema's `pattern` constraints demonstrably now have a proving negative control.
The published side of the matrix is demonstrably byte-identical to before the fixes, and the
candidate-side aggregate figures are demonstrably unchanged (only per-row measurement text for
`EMS-CTRL-022` and 50 sibling rows improved in accuracy). The incident during the fix run (stray
commit `cb0bfba619`) was fully remediated and independently confirmed clean. The phase's single
human item is resolved by a recorded, verbatim developer ruling, cited rather than re-ruled. One
non-blocking, pre-existing test-coverage observation (schema numeric/length/array-size constraints
lack negative controls, unlike `pattern`/`enum`/`additionalProperties`) is recorded above for
visibility but does not block this phase's goal achievement.

---

*Verified: 2026-09-11*
*Verifier: Claude (gsd-verifier)*

## Post-completion note — why `verification.status` reads `stale` (orchestrator, 2026-09-11)

After this report was committed (`53bd6e1318`, status `passed`, fresh `covered_digest`), phase
completion ticked CTRL-01..06 in `.planning/REQUIREMENTS.md` (`2dadabe88c`). That file is one of this
report's `covered_files`, so the digest no longer matches and `verification.status` reports `stale`.
Measured: `git diff --name-only 53bd6e1318 HEAD` intersected with `covered_files` yields exactly
`.planning/REQUIREMENTS.md`, and its diff is only the six `- [ ]` → `- [x]` checkboxes and six
traceability cells `Planned` → `Complete`. No verified content changed.

The same mechanism has already staled Phase 15's closed report (its 82 covered files include
`REQUIREMENTS.md`). It is a property of fingerprinting shared files, not drift in this phase. The
digest is deliberately **not** recomputed by hand (PROJECT.md Key Decisions). A future
`/gsd-audit-milestone` will list this phase as `stale` for this reason alone.
