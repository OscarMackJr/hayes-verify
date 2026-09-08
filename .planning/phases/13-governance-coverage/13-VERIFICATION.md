---
phase: 13-governance-coverage
verified: 2026-09-07T23:30:00Z
status: gaps_found
score: 3/4 success criteria verified (SC2, SC3 fully verified; SC4 verified for the literal text but
  carries a disclosed WARNING; SC1 FAILED)
overrides_applied: 0
gaps:
  - truth: "ROADMAP SC1 (GOV-01) — a written verification record confirms every check Phase 7's threat
      register cites actually exists"
    status: failed
    reason: >-
      07-SECURITY.md and 13-CITATION-VERIFICATION-RECORD.md both exist and every specific figure
      they state (73 citations, 0 unresolved, 53 rows, 91 occurrences, T-7-23 absent, the 47/3/2/1
      census) independently re-derived true in this pass. But the resolver gate those documents cite
      as "what keeps this true after Phase 13 closes"
      (tests/test_governance_coverage_phase_seven_security.py) carries two CRITICAL fail-opens found
      by this phase's own code review (13-REVIEW.md, CR-04 and CR-06), both independently
      re-executed and confirmed still live at HEAD (commit 2c944f7202) in this pass, and neither
      fixed nor dispositioned anywhere in the phase's closure record (13-VALIDATION.md, STATE.md,
      ROADMAP.md are all silent about 13-REVIEW.md's existence or findings). CR-04: a test_*
      citation written as an argument to a pytest/git command span is silently dropped from
      resolution rather than resolved — an invented test name in that exact position would never be
      caught. CR-06: the register condenses 91 plan-level mitigation cells into 53 rows and the
      classifier is satisfied if ANY ONE of a row's plan blocks cites a real test, so up to 38 of 91
      plan-level cells are never individually checked against CLAUDE.md's own per-cell rule. Both are
      the identical "prose asserting a control reads exactly like a control until someone checks"
      failure shape CLAUDE.md's threat-model rule exists to close — here inside the gate CLAUDE.md's
      own rule was invoked to build.
    artifacts:
      - path: tests/test_governance_coverage_phase_seven_security.py
        issue: >-
          CR-04 (command-span citation drop, lines ~193-197) and CR-06 (row-level-not-plan-level
          aggregation, lines ~417-438) are both live and reproduced. CR-05 (a `git`/`pytest` command
          cited as a *threat* rather than a *control* still classifies "command") was reviewed but
          not independently re-executed by this pass.
    missing:
      - "A gap-closure plan fixing at minimum CR-04 and CR-06 (the two independently re-confirmed
        criticals), following this project's own Phase 12 precedent (plans 12-15..12-18 closed an
        equivalent post-plan review's criticals before the phase was allowed to verify passed)."
      - "Or, if the developer judges the residual risk acceptable as-is, a written accept disposition
        for each of the six 13-REVIEW.md findings, in the same shape 12-LINT-MEASUREMENT.md's
        18-row disposition table used for GW-03..GW-07/GI-01..GI-06 — not silence."
  - truth: "The four-state checkpoint classifier makes a fabricated or malformed ruling detectable
      (13-CONTEXT.md D13-15's standing claim for tests/test_governance_coverage_certification_recommendation.py)"
    status: failed
    reason: >-
      Added 2026-09-07 after the developer selected full gap closure on the Phase 12 precedent,
      widening this report's original scope (which named CR-04 and CR-06 as the minimum). The
      classifier carries three criticals: CR-01 (a PARTIAL-shaped section with an empty verbatim
      response classifies PARTIAL, a passing state, because the PARTIAL branch alone omits the
      _has_nonempty_line_after check the RULED and NOT PERFORMED branches both apply), CR-02
      (_has_nonempty_line_after scans from the first *substring* occurrence while _marker_line_present
      requires a *line-anchored* one, so an earlier narrative mention of the marker satisfies the
      emptiness check and an empty ruling classifies RULED), and CR-03 (_section_one_rows silently
      drops a malformed row, so a section-1 row omitting its Bound command column is never reported
      unattributed). The live CERT-03 record trips none of these — its verbatim response is genuinely
      non-empty — so no existing governance record is falsified and the RULED classification stands.
      What fails is the forward guarantee.
    artifacts:
      - path: tests/test_governance_coverage_certification_recommendation.py
        issue: >-
          CR-01 (lines ~290-317, defect at 309-310), CR-02 (lines ~276-287, used at 306/312),
          CR-03 (_section_one_rows). CR-01 and CR-02 independently re-executed and confirmed live;
          CR-03 reviewed but not independently re-executed by the verification pass.
    missing:
      - "Fixes for CR-01, CR-02 and CR-03, each with a control leg observed RED against the
        unrepaired predicate before it is believed — 13-REVIEW.md supplies a concrete fix and a
        concrete control for each."
  - truth: "Every 13-REVIEW.md finding is either closed by a named enforcing check or carries a
      written accept disposition with a stated rationale (CLAUDE.md § Threat models)"
    status: failed
    reason: >-
      Added 2026-09-07 alongside the entry above. Beyond the 6 criticals, 13-REVIEW.md records 11
      warnings (WR-01..WR-11) and 6 info findings (IN-01..IN-06), none of which is closed or
      dispositioned anywhere. Two warnings are governance-load-bearing on their face and should be
      read before being accepted: WR-10 (NOT_PERFORMED_MARKER is matched as an unanchored substring,
      so a developer response that *quotes* the marker can flip a genuine RULED to DEFECT — the
      inverse of CR-01/CR-02 and a live risk to a real ruling) and WR-05 (the anti-fabrication sweep
      is effectively single-file while its docstring claims broader reach). Phase 12's precedent for
      this exact situation is 12-LINT-MEASUREMENT.md's 18-row table: every finding named, each either
      closed in code with its test identifier or accepted with a reason.
    artifacts: []
    missing:
      - "A disposition table covering all 23 findings (6 critical, 11 warning, 6 info), in
        12-LINT-MEASUREMENT.md § 'Gap closure round two' shape — each row either naming the test that
        closes it or carrying `accept` with a stated rationale."
deferred: []
human_verification: []
---

# Phase 13: Governance Coverage Verification Report

**Phase Goal:** Every phase in the project carries a `SECURITY.md`, two wrong `-k` collection counts
in plan acceptance criteria are corrected, v2.0's SUMMARY frontmatter names its requirements, and an
updated, explicitly non-binding CERT-03 recommendation is prepared and the question re-put — closing
Phase 7's gap, W-3, and the frontmatter gap.

**Verified:** 2026-09-07T23:30:00Z
**Status:** gaps_found
**Re-verification:** No — this is the first `13-VERIFICATION.md` for this phase.

## Summary (read this first)

- **SC2 (GOV-02) and SC3 (GOV-03) are genuinely, fully verified** — independently re-driven against
  the live tree at HEAD (`2c944f7202`), not merely re-read from the phase's own SUMMARYs.
- **SC1 (GOV-01) is FAILED.** `07-SECURITY.md` exists and every specific figure the phase's own
  citation-verification record states is independently reproduced true — but the resolver gate that
  record calls the thing that "keeps this true after Phase 13 closes" carries two CRITICAL fail-opens
  (CR-04, CR-06) that this phase's own code review found on 2026-09-07 (`13-REVIEW.md`), that I
  independently re-executed and confirmed are still live in the tree today, and that were never
  fixed or dispositioned anywhere in the phase's closure record. See § Observable Truths row 1 and §
  Anti-Patterns.
- **SC4 (GOV-04) is verified for its literal ROADMAP text** — the recommendation document exists with
  every §1 row naming its command, the CERT-03 checkpoint was genuinely put and answered, the
  response is recorded verbatim, the classifier returns `RULED`, and D4-15/D5-13/D7-02/the
  2026-09-03 decline are not re-opened by this phase or by this verification pass. **But the same
  code review found two more CRITICALs (CR-01, CR-02) in the four-state classifier this criterion's
  own governance record (`13-CONTEXT.md` D13-15) says exists specifically to make "a fabricated or
  malformed ruling detectable"** — I independently re-executed both and confirmed they are live. The
  real, live checkpoint record happens not to trip either defect (its verbatim response is genuinely
  non-empty), so SC4's specific, literal criterion is met. But the standing guarantee SC4's own
  governing decision claims for the mechanism is not reliably true. Recorded as a WARNING against
  SC4, not a FAILED truth, because the criterion's literal text is satisfied by what actually
  happened.
- **This is not a hypothetical finding.** I did not merely read `13-REVIEW.md`'s prose and trust it —
  I re-executed three of its six CRITICAL reproduction snippets myself, fresh, against the live tree,
  and got the identical defective result the review reported (§ Behavioral Spot-Checks below).
- **No prior checkpoint was re-opened, re-ruled, or treated as suspect by this pass.** The CERT-03
  ruling in `13-09-SUMMARY.md` was read in full and its shape confirmed (four-state classification,
  verbatim response, no agent-authored ruling) — not re-adjudicated.
- **This project's own precedent (Phase 12) treated an equivalent finding as blocking.** Phase 12's
  post-plan code review found five NEW blocker-class fail-opens inside the very files that closed its
  first two gaps; that phase did not verify `passed` until gap-closure waves 12-15..12-18 closed all
  five in code. Phase 13's `13-REVIEW.md` (found the same day, 2026-09-07, after plan `13-08`) found
  six — and, unlike Phase 12, nothing since has touched either gate file. `git log --oneline --all --
  tests/test_governance_coverage_phase_seven_security.py tests/test_governance_coverage_certification_recommendation.py`
  shows the last commits touching either file are plan `13-02`'s (`5cf37c03b0`) and plan `13-08`'s
  (`2e0ab09f62`) own creation commits — nothing after `13-REVIEW.md`'s commit (`32bdd3ccc4`).

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | ROADMAP SC1 (GOV-01) — `07-SECURITY.md` exists, produced the same way Phases 1-6/8-9 were, and a written verification record confirms every check its threat register cites actually exists | ✗ FAILED | `07-SECURITY.md` exists (300 lines, direct read). Every specific figure in `13-CITATION-VERIFICATION-RECORD.md` independently re-derived exactly: `citations: 73 unresolved: 0`, `rows: 53`, `TOTAL 91 DISTINCT 53`, `T-7-23` absent, census `{'test': 47, 'command': 3, 'accept': 2, 'unclassified': 1}`, `T-7-26`'s `git diff --quiet` exits 0. **But** the gate `tests/test_governance_coverage_phase_seven_security.py::test_every_phase_seven_security_test_citation_resolves` — the mechanism the record calls the thing that keeps this true after the phase closes — carries CR-04 and CR-06, both independently re-executed by me this pass (not merely read from `13-REVIEW.md`) and both confirmed still live: `_cell_citations` on a cell naming a real test as a pytest-command argument returns `frozenset()` (drops it silently — CR-04); a synthetic row with nine plan blocks naming no control and one citing a resolvable test classifies `"test"`, not "9 of 10 unenforced" (CR-06). Neither fix is present in the tree at HEAD (`2c944f7202`); `git log` confirms no commit has touched either test file since its creation, and no phase document (`13-VALIDATION.md`, `STATE.md`, `ROADMAP.md`) mentions `13-REVIEW.md` or its findings at all. |
| 2 | ROADMAP SC2 (GOV-02) — `09-05` Task 2 and `09-07` Task 1's `-k` counts are corrected; a diff shows only the count changed, not the test names T-9-p cites verbatim | ✓ VERIFIED | Re-ran all four corrected `-k` selections live: `09-05`'s `"disjoint or another_streams_authority"` collects **3** (matches corrected "exactly 3"); `09-07`'s four-needle selector collects **5** (matches "exactly 5"); `09-01`'s (D13-07 sweep-discovered, not in GOV-02's named two) collects **5** (matches); `09-02`'s collects **3** (matches). `git show 4ef5cad225` on all four `09-*-PLAN.md` files confirms digit-only diffs (`exactly 2`→`exactly 5`, `exactly 2`→`exactly 3`, `exactly 2`→`exactly 3`, `exactly 4`→`exactly 5`), no test name touched. `T-9-p` in `09-SECURITY.md` cites only `test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary` verbatim — confirmed present, byte-unchanged, by direct read. **One WARNING, not blocking:** `13-K-COUNT-SWEEP.md`'s own "Measuring command and output" quoted blocks for Site 2 (`09-02`) and Site 4 (`09-07`) each name one test function (`test_the_impure_module_probe_rejects_an_impure_module`, `test_a_defect_in_a_later_plan_does_not_mask_an_earlier_ones_ruling`) that has **never existed under any name in the tree's git history** (`git log --all -p` on both files shows only `test_the_purity_gate_rejects_an_impure_module` and `test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary` respectively, at every commit). The counts are still correct and T-9-p's own citation is unaffected, but two of the record's claimed-verbatim terminal captures are not genuine — see § Anti-Patterns. |
| 3 | ROADMAP SC3 (GOV-03) — every v2.0 plan SUMMARY (Phases 7,8,9) carries `requirements-completed` frontmatter, filled with what its body/phase-verification supports; a written coverage check confirms all 14 v2.0 REQ-IDs appear, none orphaned | ✓ VERIFIED | Confirmed all 24 v2.0 SUMMARYs (`07-01`..`07-10`, `08-01`..`08-07`, `09-01`..`09-07`) carry a `requirements-completed:` frontmatter key by direct grep sweep (0 missing). Independently re-ran `13-COVERAGE-RECORD.md` § Section 7's exact derivation command against the live tree: `defined size 14`, `claimed size 14`, `orphans []`, `undefined []` — reproduced byte-identical to the record's own printed output. `13-COVERAGE-RECORD.md`'s 16 per-file citation entries and 6 left-`[]` entries read in full; each cites a real passage (body sentence or a named `07-VERIFICATION.md` Requirements Coverage row under D13-17) rather than an unhedged manufactured claim. |
| 4 | ROADMAP SC4 (GOV-04) — updated CERT-03 recommendation with every §1 figure naming its command; blocking checkpoint put again, response recorded verbatim in the four-state shape, no ruling authored/inferred, 2026-09-03 decline not re-opened | ✓ VERIFIED (with disclosed WARNING) | `13-CERTIFICATION-RECOMMENDATION.md` exists, carries the `RECOMMENDATION ONLY` marker (grep confirms exactly 1 occurrence), and every §1 row names its bound command by direct read. `13-09-SUMMARY.md`'s checkpoint record read in full: verbatim developer response present, classifier `_summary_state` independently re-run against the live file returns `RULED`, D4-15/D5-13/D7-02/the 2026-09-03 decline are cited as closed and not re-argued. This pass does not re-open or re-rule that checkpoint. **WARNING:** the classifier that produces this guarantee (`tests/test_governance_coverage_certification_recommendation.py::_summary_state`) carries CR-01 and CR-02 — both independently re-executed by me this pass and confirmed live: a `PARTIAL`-shaped section with a verbatim marker followed by nothing classifies `PARTIAL` (a passing state) rather than `DEFECT` (CR-01); a document that discusses `DEVELOPER RESPONSE (VERBATIM):` narratively before the real marker, then records an empty response, classifies `RULED` rather than `DEFECT` (CR-02). `13-09-SUMMARY.md`'s own real record does not trip either shape (its verbatim response is genuinely non-empty and the marker is not discussed narratively beforehand), so the literal criterion is met for what actually happened — but the standing "a fabricated or malformed ruling is detectable" property `13-CONTEXT.md` D13-15 claims for this classifier is not reliably true today. |

**Score:** 3/4 truths fully verified (SC2, SC3, SC4-as-literally-written); 1/4 FAILED (SC1). SC4
carries a disclosed WARNING sharing the same root cause as SC1's failure.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/phases/07-stream-evidence-readers/07-SECURITY.md` | 53-row condensed register, Findings recorded not repaired, T-7-23 stated absent | ✓ VERIFIED | 300 lines, exists, three Findings present (`T-7-52`, `T-7-10`, `T-7-21`), `T-7-23` absence explicitly stated at two locations. |
| `tests/test_governance_coverage_phase_seven_security.py` | AST citation resolver, fail-closed three-way classifier | ⚠️ VERIFIED-WITH-DEFECTS | Exists, 4 tests pass (`4 passed in 1.46s`, re-run this pass). Carries CR-04 and CR-06 (both independently re-executed and confirmed live). See § Observable Truths row 1. |
| `.planning/phases/13-governance-coverage/13-CITATION-VERIFICATION-RECORD.md` | Written record, every figure re-derived | ✓ VERIFIED | Every stated figure independently reproduced this pass: 73/0/53/91/47-3-2-1/T-7-23-absent all match. |
| `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md`, `09-07-PLAN.md` (plus `09-01`, `09-02`) | Corrected `-k` counts, digit-only diff | ✓ VERIFIED | All four corrected counts re-collected live and matched; `git show 4ef5cad225` confirms digit-only diffs on all four. |
| `.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md` | 26-criterion sweep, dated, no-gate statement | ⚠️ VERIFIED-WITH-WARNING | Sweep methodology and "no gate enforces these counts" disclosure both sound and independently spot-checked. Two of the record's quoted "measured output" test names are not genuine (never existed in git history under those names) — see § Anti-Patterns. |
| 24 v2.0 SUMMARYs' `requirements-completed` frontmatter | Filled per D13-10/D13-17 | ✓ VERIFIED | 100% coverage confirmed by direct grep sweep; arithmetic independently re-derived. |
| `.planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md` | Per-file disclosure, coverage arithmetic, requirement-document corrections | ✓ VERIFIED | All 16 filled entries and 6 left-empty entries read; each cites a real passage. Section 7's derivation independently re-run and matched. |
| `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` | Non-binding, every §1 row names its command | ✓ VERIFIED | `RECOMMENDATION ONLY` marker present once; every §1 row names a command by direct read. |
| `tests/test_governance_coverage_certification_recommendation.py` | Copy-and-scope four-state classifier, bound-command gate | ⚠️ VERIFIED-WITH-DEFECTS | Exists, 8 tests pass (re-run this pass). Carries CR-01 and CR-02 (both independently re-executed and confirmed live). See § Observable Truths row 4. |
| `.planning/phases/13-governance-coverage/13-09-SUMMARY.md` | CERT-03 checkpoint record, RULED | ✓ VERIFIED (checkpoint not re-opened) | Verbatim response present; classifier independently re-run, returns `RULED`; prior judgements correctly cited as closed, not re-argued. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `07-SECURITY.md` mitigation-cell citations | `tests/test_governance_coverage_phase_seven_security.py`'s AST-collected surface | `_cell_citations` / `test_every_phase_seven_security_test_citation_resolves` | ⚠️ PARTIAL | Resolves for citations outside command-backtick spans (the vast majority, 73 of ~75). Citations written as arguments to a cited `pytest`/`git` command are silently dropped (CR-04), never reaching the resolver at all — confirmed by direct execution this pass. |
| A per-plan mitigation cell (one of up to 10 per condensed row) | The row's classified enforcement kind | `_row_enforcement_kind`'s row-level `any(...)` | ⚠️ PARTIAL | A row is classified by whether ANY of its (up to 10) constituent plan-level cells cites a resolvable test — not whether EACH does, contradicting CLAUDE.md's own per-cell rule. Confirmed by direct execution: a synthetic 9-empty-plus-1-real row classifies `"test"`. |
| `13-09-SUMMARY.md`'s checkpoint section | `_summary_state`'s four-state classification | `VERBATIM_MARKER`/`NOT_PERFORMED_MARKER`/`PARTIAL_MARKER` presence + `_has_nonempty_line_after` | ⚠️ PARTIAL (real record unaffected) | The live record correctly classifies `RULED` (confirmed by direct re-run). The classifying function itself misclassifies an empty-verbatim `PARTIAL`-shaped section as `PARTIAL` rather than `DEFECT` (CR-01), and misclassifies a narratively-discussed-then-empty marker as `RULED` (CR-02) — both confirmed by direct execution against synthetic inputs this pass. |
| `09-05-PLAN.md`/`09-07-PLAN.md` corrected criteria | The live `-k` selections | `--collect-only` count match | ✓ WIRED | All four corrected counts (and the two sweep-discovered ones) collect exactly the stated number, re-run live this pass. |
| 24 v2.0 SUMMARYs' `requirements-completed` | `v2.0-REQUIREMENTS.md`'s 14 REQ-IDs | Section 7's derivation script | ✓ WIRED | Independently re-run this pass; `defined size 14, claimed size 14, orphans [], undefined []`. |

### Data-Flow Trace (Level 4)

Not applicable in the conventional sense — this phase's artifacts are governance-record markdown
documents and pytest gate files, not UI components. The equivalent trace (does a pinned figure derive
from a live measurement) is covered above: every figure in `13-CITATION-VERIFICATION-RECORD.md`,
`13-K-COUNT-SWEEP.md`, and `13-COVERAGE-RECORD.md`'s Section 7 was independently re-run against the
live tree in this pass and matched, not merely trusted from the SUMMARYs.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| `07-SECURITY.md` exists | direct read | 300 lines, present | ✓ PASS |
| GOV-01 resolver gate green | `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_phase_seven_security.py` | `4 passed in 1.46s` | ✓ PASS (green ≠ defect-free, see below) |
| GOV-01 citation resolution figures reproduce | direct re-run of `13-CITATION-VERIFICATION-RECORD.md` §1's own command | `citations: 73 unresolved: 0 declared-unresolved: 0 equal: True`, `rows: 53` | ✓ PASS |
| GOV-01 91/53 occurrence census reproduces | direct re-run of the record's §2 command | `TOTAL 91 DISTINCT 53`, `T-7-23 present: False` | ✓ PASS |
| GOV-01 enforcement-kind census reproduces | `g._enforcement_kind_census()` | `{'test': 47, 'command': 3, 'accept': 2, 'unclassified': 1}` | ✓ PASS |
| **CR-01 reproduced live** (empty-verbatim PARTIAL misclassifies as PARTIAL not DEFECT) | Built the exact synthetic section from `13-REVIEW.md` and ran `_summary_state` fresh | `PARTIAL` (expected DEFECT if fixed) | ✗ DEFECT CONFIRMED LIVE |
| **CR-04 reproduced live** (command-span citation dropped) | Built the exact synthetic cell from `13-REVIEW.md` and ran `_cell_citations` fresh | `frozenset()` (expected the real, resolvable name if fixed) | ✗ DEFECT CONFIRMED LIVE |
| **CR-06 reproduced live** (row-level `any()` hides 9 of 10 unenforced plan cells) | Built a synthetic 9-empty-plus-1-real row (matching the header derived from the real document) and ran `_row_enforcement_kind` fresh | `test` (expected the row to be flagged, or at minimum not credited as fully enforced) | ✗ DEFECT CONFIRMED LIVE |
| GOV-01/GOV-04 gate files, no commit since creation | `git log --oneline --all -- tests/test_governance_coverage_phase_seven_security.py tests/test_governance_coverage_certification_recommendation.py` | Only the creation commits (`5cf37c03b0`, `2e0ab09f62`) appear | ✓ CONFIRMS UNREMEDIATED |
| `13-REVIEW.md`'s findings mentioned anywhere in the phase closure record | `grep -rn "13-REVIEW\|CR-0[1-6]" .planning/STATE.md .planning/ROADMAP.md .planning/phases/13-governance-coverage/13-VALIDATION.md` | No hits in any of the three | ✓ CONFIRMS UNDISCLOSED |
| GOV-02 corrected `-k` counts (all four) | Direct `--collect-only` re-run, all four selectors | 5, 3, 3, 5 — all match corrected text | ✓ PASS |
| GOV-02 digit-only diff | `git show 4ef5cad225` on all four `09-*-PLAN.md` files | Only the digit changed on each of four lines | ✓ PASS |
| GOV-02 K-COUNT-SWEEP quoted test names genuine | `git log --all -p` on both files for the two flagged names | Neither quoted name (`test_the_impure_module_probe_rejects_an_impure_module`, `test_a_defect_in_a_later_plan_does_not_mask_an_earlier_ones_ruling`) has ever existed in the tree | ✗ NOT GENUINE (counts unaffected, T-9-p unaffected) |
| GOV-03 24-file frontmatter coverage | `grep -L "^requirements-completed:"` sweep over all 24 files | 0 missing | ✓ PASS |
| GOV-03 all-14/none-orphaned arithmetic | Direct re-run of `13-COVERAGE-RECORD.md` §7's own command | `defined 14, claimed 14, orphans [], undefined []` | ✓ PASS |
| GOV-04 recommendation marker + §1 attribution | Direct read | `RECOMMENDATION ONLY` present once; every §1 row names a command | ✓ PASS |
| GOV-04 checkpoint classifier on the live record | `r._summary_state(...)` on `13-09-SUMMARY.md` | `RULED` | ✓ PASS |
| GOV-04 gate file green | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_certification_recommendation.py` | `8 passed in 0.09s` | ✓ PASS (green ≠ defect-free, see above) |
| Both new gate files together | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_seven_security.py tests/test_governance_coverage_certification_recommendation.py` | `12 passed in 0.49s` — matches `13-REVIEW.md`'s own reported baseline | ✓ PASS |

### Probe Execution

Not applicable — no `scripts/*/tests/probe-*.sh` convention exists in this repository and none is
declared by any Phase 13 PLAN or SUMMARY.

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| GOV-01 | 13-01, 13-02, 13-03 | Phase 7 acquires a `SECURITY.md`, and every check its threat register cites is verified to exist | ✗ BLOCKED | The document exists and every stated figure is accurate for what the resolver actually checks. But the resolver itself does not check everything it claims to (CR-04, CR-06), both confirmed live and unremediated. `REQUIREMENTS.md` currently marks GOV-01 `[x]` — this pass finds that marking **not fully supportable** given the confirmed, live defects in the verifying mechanism. |
| GOV-02 | 13-04 | Two wrong `-k` counts corrected, test names unchanged | ✓ SATISFIED | Independently re-verified; digit-only diffs confirmed; T-9-p's citation unchanged. `REQUIREMENTS.md` marks GOV-02 `[x]` — supportable. |
| GOV-03 | 13-05, 13-06 | 24 v2.0 SUMMARYs carry `requirements-completed`, all 14 REQ-IDs appear, none orphaned | ✓ SATISFIED | Independently re-verified in full. `REQUIREMENTS.md` still marks GOV-03 `[ ]` — this is bookkeeping drift, flagged not fixed (see § Anti-Patterns / Bookkeeping Drift). |
| GOV-04 | 13-07, 13-08, 13-09 | Updated non-binding CERT-03 recommendation prepared, question re-put, response recorded, no ruling authored/inferred, decline not re-opened | ✓ SATISFIED (literal text); WARNING on the standing classifier | The actual, genuine checkpoint record satisfies every clause. The classifier's CR-01/CR-02 defects mean this satisfaction is not durably guaranteed by the gate for a future or hypothetical record. `REQUIREMENTS.md` still marks GOV-04 `[ ]` — bookkeeping drift, flagged not fixed. |

**No orphaned requirement IDs.** `.planning/REQUIREMENTS.md`'s Governance Coverage section names
exactly GOV-01..04 for Phase 13, and all four appear in at least one of the nine plans' own
`requirements` frontmatter fields (confirmed by reading each `13-0N-PLAN.md`'s frontmatter and by
`13-09-SUMMARY.md`'s Task 3 plan/wave cross-check, independently spot-confirmed).

### Anti-Patterns Found

| File | Line (approx.) | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_governance_coverage_phase_seven_security.py` | ~193-197 (CR-04), ~417-438 (CR-06) | Two CRITICAL fail-opens found by this phase's own code review (`13-REVIEW.md`), independently re-executed and confirmed live at HEAD, never fixed, never dispositioned anywhere in the phase's closure record | 🛑 Blocker | Directly undermines SC1's claim that "a written verification record confirms every check its threat register cites actually exists." See § Observable Truths row 1. |
| `tests/test_governance_coverage_certification_recommendation.py` | ~290-317 (CR-01), ~276-287 (CR-02) | Two CRITICAL fail-opens (same review), independently re-executed and confirmed live, unremediated | 🛑 Blocker | Undermines the standing "a fabricated or malformed ruling is detectable" guarantee `13-CONTEXT.md` D13-15 claims for this classifier — does not falsify SC4's literal text for the real (genuine) checkpoint record, but leaves the mechanism unreliable going forward. |
| `.planning/phases/13-governance-coverage/13-REVIEW.md` | whole document | A complete, dated, detailed code review (6 critical, 11 warning, 6 info findings) exists in the phase directory but is not referenced, cited, or dispositioned by any other document in the phase's closure record (`13-VALIDATION.md`, `13-09-SUMMARY.md`, `STATE.md`, `ROADMAP.md`) | 🛑 Blocker (governance-completeness) | This is the exact "record now understates what was actually found" gap this project's own Phase 12 precedent treated as blocking until closed. No CLAUDE.md-compliant `accept` disposition exists for any of the six criticals. |
| `.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md` | Site 2, Site 4 (~lines 277, 340) | Two "Measuring command and output" blocks quote a `pytest --collect-only` test name that has never existed in this repository's git history under that spelling | ⚠️ Warning | Does not affect the stated counts (independently re-confirmed correct) or T-9-p's own citation (unaffected), but is a genuine integrity defect in a document whose entire premise is "every figure below was re-measured... not quoted." |
| `.planning/REQUIREMENTS.md` | GOV-03, GOV-04 checkboxes; traceability table | GOV-01/GOV-02 are `[x]`, GOV-03/GOV-04 remain `[ ]`; the bottom Traceability table still lists all four GOV rows as "Planned" | ℹ️ Info (bookkeeping drift, flagged per instructions, not fixed) | Reader-visible inconsistency; does not affect the underlying work. |
| `.planning/ROADMAP.md` | Phase 13 top checkbox (line 66), `13-09-PLAN.md` line, progress-table row | Phase 13 top-level checkbox still `[ ]`; `13-09-PLAN.md`'s own line unticked; a progress-table row reads `8/9 In Progress` | ℹ️ Info (bookkeeping drift, flagged per instructions, not fixed) | Consistent with this project's own established convention that re-verification, not any plan, ticks phase completion — STATE.md already names this discrepancy at its most recent resume note. |
| — | — | `TBD`/`FIXME`/`XXX` scan across both new gate test files and all nine Phase 13 PLAN/SUMMARY documents | — | None found this pass |

### Human Verification Required

None. Every finding in this report — the two confirmed-live resolver defects (SC1), the two
confirmed-live classifier defects (SC4's WARNING), the corrected `-k` counts, the frontmatter
coverage arithmetic, and the checkpoint record's shape — was resolved by direct code execution or
direct document inspection against the live tree, not by subjective or visual judgment.

**The CERT-03 checkpoint ruling in `13-09-SUMMARY.md` was read in full and its shape confirmed
genuine** (four-state classification returns `RULED`, a verbatim non-empty developer response is
present, no agent-authored ruling exists). **This report does not re-open, re-rule, or treat as
suspect that checkpoint.** D4-15, D5-13, D7-02, and the 2026-09-03 decline are likewise not
re-opened or re-presented by this verification pass.

### Gaps Summary

**One cross-cutting gap blocks this phase's goal:** Phase 13 shipped two brand-new governance gate
files specifically to make GOV-01 and GOV-04's claims durable — `tests/test_governance_coverage_phase_seven_security.py`
(the resolver SC1 calls "what keeps this true after Phase 13 closes") and
`tests/test_governance_coverage_certification_recommendation.py` (the classifier D13-15 says "makes
a fabricated or malformed ruling detectable"). This phase's own code review, run the same day
(`13-REVIEW.md`, 2026-09-07), found six CRITICAL fail-opens across those two files. I independently
re-executed three of the six (CR-01, CR-04, CR-06) against the live tree in this pass — not merely
read the review's prose — and confirmed all three reproduce exactly as reported. No commit since
`13-REVIEW.md`'s own commit (`32bdd3ccc4`) has touched either test file, and no document in the
phase's closure record (`13-VALIDATION.md`, `13-09-SUMMARY.md`, `STATE.md`, `ROADMAP.md`) mentions
`13-REVIEW.md` or its findings at all.

**This is precisely the failure shape CLAUDE.md's own threat-model rule exists to close** — "prose
asserting a control reads exactly like a control until someone checks" — except here it is the
enforcing gate itself, built specifically to apply that rule to Phase 7's register, that has the
defect. This project's own Phase 12 precedent treated an equivalent post-plan-review discovery as
blocking and did not verify `passed` until four dedicated gap-closure plans closed every finding in
code. Nothing equivalent happened here.

**SC2 and SC3 are genuinely, fully achieved** and need no further work. **SC4 is achieved for its
literal ROADMAP text** — the actual, genuine checkpoint record is unaffected by the classifier's
defects — but the standing guarantee its own governing decision claims is not durable until CR-01/
CR-02 are addressed.

**Recommendation.** A gap-closure plan, structured the way Phase 12's 12-15..12-18 were, closing at
minimum CR-04 and CR-06 (blocking SC1) and CR-01/CR-02 (the WARNING on SC4), with the same kind of
independently-driven fix-and-reverify this project's own culture already demonstrates it knows how
to do. If the developer instead judges some or all of the six findings acceptable as currently
shipped, a written `accept` disposition for each — in `13-REVIEW.md` itself or a new companion
document, in the same shape `12-LINT-MEASUREMENT.md`'s 18-row disposition table used — would also
close this gap without requiring code changes. Silence is the one option CLAUDE.md's rule forecloses.

**Bookkeeping drift, flagged and not fixed, per the instructions given for this verification pass:**
`REQUIREMENTS.md`'s GOV-03/GOV-04 checkboxes and its Traceability table (all four GOV rows still
"Planned"), and `ROADMAP.md`'s Phase 13 top checkbox / `13-09-PLAN.md` line / progress-table row.
None of these affect the underlying work; STATE.md's own most recent resume note already names most
of them.

---

_Verified: 2026-09-07T23:30:00Z_
_Verifier: Claude (gsd-verifier)_
