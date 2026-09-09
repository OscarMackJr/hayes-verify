---
phase: 14-v1-0-debt-triage
verified: 2026-09-08T23:59:00Z
status: gaps_found
score: 5/7 must-haves verified
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: 2/3
  gaps_closed:
    - "V1-12 (N4, `validate_evidence_record`) is now genuinely discharged by plan 14-08 -- three tests exist, are collected, and pass: test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so, test_validate_evidence_records_registry_kwarg_is_load_bearing, test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg."
  gaps_remaining: []
  regressions:
    - "Plan 14-09's own declared must-have (\"a fenced code block quoting RULED ... is not parsed as a genuine checkpoint section\") is false for the info-string fence form (```python, ```markdown, ~~~text), independently reproduced against the live tree. Plan 14-09's SUMMARY.md and ROADMAP.md's own Plans list both affirmatively claim CR-01 is closed; it is not."
    - "Plan 14-10's own declared must-have (a row-shaped line inside a fenced block is not parsed as a real disposition row) fails the same way. Plan 14-10's SUMMARY.md and ROADMAP.md's Plans list both affirmatively claim WR-01 is closed; it is not."
    - "classify_checkpoint_section (the classification step, not the section-splitting step CR-01's repair touched) is fence-blind even for a BARE fence -- independently reproduced -- and remains unaddressed by any of plans 14-08..14-11 (this is 14-REVIEW-GAPCLOSURE.md's GC-02, a second, independent BLOCKER, not merely CR-01 restated)."
gaps:
  - truth: "Plan 14-09's must-have: a fenced code block quoting RULED and DEVELOPER RESPONSE (VERBATIM) under a heading-shaped line is not parsed as a genuine checkpoint section (closes CR-01)"
    status: failed
    reason: >
      Independently reproduced against the live, committed tree (not merely trusted from
      14-REVIEW-GAPCLOSURE.md). `_FENCE_RE = re.compile(r"^(`{3,}|~{3,})\s*$")` in
      `tests/test_governance_coverage_phase_fourteen_checkpoint.py:204` matches only a BARE fence
      delimiter (no info string). CommonMark permits, and this repository routinely writes, an
      info-string opener (```python, ```markdown, ~~~text). Two confirmed failure directions:
      (a) fabrication -- a genuine NOT-PERFORMED section followed by a ```markdown-fenced block
      quoting a RULED/VERBATIM example is split into 2 sections, the second classifying "RULED"
      with no ruling given; (b) inversion -- because the info-string opener is never recognised,
      the fence's own bare CLOSING delimiter is read as an OPENER, and everything after it is
      masked. This is not synthetic: run against the real, committed
      `14-06-SUMMARY.md` (413 lines), the live scanner masks 189 lines and hides all 12 of that
      file's real headings (## Deviations from Plan, ## Verification, ## Threat Flags, etc.).
      Every one of the seven legs in
      `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` uses only a
      bare fence opener (```, ~~~, ````) -- confirmed by direct inspection of the test source
      (lines 388-490) -- so the suite proves the guarantee over exactly one delimiter form and
      is silent on the form the review calls "the overwhelmingly common Markdown form." The gate
      is green (5 passed) and the defect is untested and live.
    artifacts:
      - path: "tests/test_governance_coverage_phase_fourteen_checkpoint.py"
        issue: "_FENCE_RE (line 204) and _fenced_line_mask (lines 207-242) recognise only a bare fence opener; classify_checkpoint_section (lines 158-193) is additionally fence-blind on its own body text (see next gap)"
      - path: ".planning/phases/14-v1-0-debt-triage/14-06-SUMMARY.md"
        issue: "Committed file with 3 info-string fences; live scanner masks 189/413 lines and 12 real headings, right now, at HEAD"
      - path: ".planning/phases/14-v1-0-debt-triage/14-09-SUMMARY.md"
        issue: "Commit message and SUMMARY prose both affirmatively state 'closing CR-01' / 'close CR-01' -- SUMMARY claim contradicted by live reproduction"
      - path: ".planning/ROADMAP.md"
        issue: "Plans list entry for 14-09-PLAN.md states 'CR-01 -- a fence-aware checkpoint-section scanner' as delivered; the roadmap-level claim of closure is false for the untested fence form"
    missing:
      - "Allow an info string on the OPENING fence delimiter only (closing delimiter stays bare per CommonMark) in _fenced_line_mask, plus new test legs covering ```python, ~~~text, and the inversion shape, in tests/test_governance_coverage_phase_fourteen_checkpoint.py."
  - truth: "Plan 14-10's must-have: a V1-NN row-shaped line inside a fenced code block in 14-DEBT-CLOSURE.md is not parsed as a real disposition row (closes WR-01)"
    status: failed
    reason: >
      Independently reproduced. `tests/test_governance_coverage_phase_fourteen_debt_closure.py`
      carries a byte-for-byte identical copy of the same fence-blind `_FENCE_RE` /
      `_fenced_line_mask` (confirmed by direct read of lines 69, 92-123). Constructing a document
      with a genuine row followed by a ```markdown-fenced impostor row, `_closure_rows` returns
      `['V1-01', 'V1-91']` -- the fenced impostor is admitted as a real disposition row. Same
      result for a ~~~text tilde fence with an info string. This exact defect class is what
      `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block`'s six legs exist to
      prevent, and every one of those six legs (confirmed by direct inspection) uses only a bare
      fence. The live `14-DEBT-CLOSURE.md` itself contains zero info-string fences today (confirmed:
      `_closure_rows` correctly returns 19 rows against the current file), so this defect is not
      currently misfiring against the phase's own disposition record -- but the test suite's own
      claim that the fence guarantee holds is false, and nothing in the file's structure prevents
      a future edit (an illustrative fenced example, a quoted excerpt) from tripping it silently.
    artifacts:
      - path: "tests/test_governance_coverage_phase_fourteen_debt_closure.py"
        issue: "_FENCE_RE (line 69) / _fenced_line_mask (lines 92-123) share the checkpoint file's exact defect; _closure_rows (line 126) inherits it"
      - path: ".planning/phases/14-v1-0-debt-triage/14-10-SUMMARY.md"
        issue: "Commit message and SUMMARY prose both affirmatively state 'closes WR-01' -- contradicted by live reproduction of the same defect shape"
      - path: ".planning/ROADMAP.md"
        issue: "Plans list entry for 14-10-PLAN.md states \"WR-01's fence-aware closure-row parser\" as delivered; false for the untested fence form"
    missing:
      - "Same fix as the checkpoint file's gap, applied to tests/test_governance_coverage_phase_fourteen_debt_closure.py's own copy of _fenced_line_mask, plus new legs for the info-string and inversion shapes."
deferred: []
human_verification: []
---

# Phase 14: v1.0 Debt Triage Verification Report

**Phase Goal:** v1.0's 10 remaining `tech_debt` items are re-derived against the live tree,
classified honestly, and every still-actionable item is discharged with a named enforcing check or
re-dispositioned to `accept` with a written rationale.
**Verified:** 2026-09-08
**Status:** gaps_found
**Re-verification:** Yes — after gap closure (plans 14-08..14-11), following a prior verification
that scored `gaps_found`, 2/3.

## Goal Achievement

### What changed since the prior verification (re-verification summary)

The prior verification's sole blocking gap — V1-12 (`validate_evidence_record`, N4) ruled by the
developer ("Pin by test") but never actually pinned — **is now genuinely closed.** Plan 14-08 added
three tests to `tests/test_aa4_evidence_contract.py`; all three exist, are collected by pytest, and
pass (independently re-run this session: `3 passed, 14 deselected`). `14-DEBT-CLOSURE.md`'s V1-12 row
now reads `discharged` and names all three tests. This is a real, verified improvement — spot-checked
directly, not taken from any SUMMARY's word.

However, this re-verification surfaces a **new, independently-confirmed regression**: two of the four
gap-closure plans (14-09, 14-10) do not achieve their own declared must-haves. Both were chartered
specifically to close `14-REVIEW.md`'s CR-01 and WR-01 findings (fence-blind Markdown scanning that
lets a fenced illustrative example fabricate a genuine governance record). A follow-up code review of
the gap-closure surface itself, `14-REVIEW-GAPCLOSURE.md`, found that both "closures" only handle a
BARE fence delimiter and remain fully exploitable by an info-string fence (```` ```python ````,
```` ```markdown ````, `~~~text`) — "the overwhelmingly common Markdown form," in the reviewer's own
words. I independently reproduced every one of the review's central claims against the live,
committed tree this session, in my own process, using neither the reviewer's numbers nor the
SUMMARYs' claims as evidence. All reproduced exactly as claimed. Full detail and command output is
in the Anti-Patterns section below.

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 (SC1) | A written triage record re-examines each remaining `tech_debt` item against the live tree and classifies each honestly, with evidence stated | VERIFIED | Unchanged from prior verification; `14-DEBT-TRIAGE.md` re-derives all 19 of v1.0's original items, self-counts 19/19. No regression found. |
| 2 (SC2) | Every still-true-and-actionable item is discharged with a named enforcing test, or re-dispositioned to `accept` with a written rationale | VERIFIED (item level) | All 10 still-true-and-actionable V1-NN items now carry a genuine disposition: 8 `discharged` (including V1-12, newly closed by plan 14-08, spot-checked), 2 `accept` with a developer-ruling-cited rationale (V1-01, V1-15). `14-DEBT-CLOSURE.md`'s Counter reconciles to `{'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2}`, 0 pending. Regression-checked 8 of the 8 discharged-row citations from earlier waves: all still collect and pass (`8 passed`, this session). This truth is met at the literal item-disposition level the ROADMAP text describes. |
| 3 (SC3) | A follow-up written record confirms zero items remain in an unclassified or ambiguous state | VERIFIED | `14-DEBT-CLOSURE.md` gives all 19 rows exactly one of four defined values, 0 `requires-developer-disposition`. Independently re-ran `_closure_rows` against the live file this session: 19 rows returned, matching the document's own prose exactly. |
| 4 (14-08 must-have) | A test constructs `validate_evidence_record` directly and a contract-valid record passes through it raising nothing | VERIFIED | `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so` exists, collects, and passes; covers the valid-record-raises-nothing leg and the invalid-record-raises-`ValidationError` leg on three distinct malformed shapes. |
| 5 (14-09 must-have) | A fenced code block quoting `RULED` and `DEVELOPER RESPONSE (VERBATIM):` under a heading-shaped line is not parsed as a genuine checkpoint section | **FAILED** | See `gaps` in frontmatter. True only for BARE fences; false for the info-string form, independently reproduced against the live tree and against the real, committed `14-06-SUMMARY.md` (189/413 lines wrongly masked, 12 real headings invisible, right now). |
| 6 (14-10 must-have) | A `V1-NN` row-shaped line inside a fenced code block in `14-DEBT-CLOSURE.md` is not parsed as a real disposition row | **FAILED** | See `gaps` in frontmatter. Same defect class as #5, independently reproduced: an info-string-fenced impostor row (`V1-91`) is admitted by `_closure_rows`. Not currently misfiring against the live `14-DEBT-CLOSURE.md` (which happens to contain no info-string fences today), but the test suite's own guarantee claim is false. |
| 7 (14-11 must-have) | `14-DEBT-CLOSURE.md`'s V1-12 row reads `discharged` and names the tests that discharge it | VERIFIED | Confirmed by direct read of the row (line 53): `discharged`, naming all three of plan 14-08's tests by full `path::function` citation. |

**Score:** 5/7 truths verified. The two failures (#5, #6) are a matched pair — the same defect class,
independently confirmed live in the tracked tree — in the two plans whose entire, sole purpose was to
close the review findings named in their own plan titles.

### Deviation from a literal SC2/SC3 pass

At the strict text level of ROADMAP Success Criteria 2 and 3 — which speak only about the 19 `V1-NN`
items' own dispositions — both are met. I am not marking SC2/SC3 themselves FAILED. But the phase's
own gap-closure plans 14-09 and 14-10, both tagged `requirements: [DEBT-02]`, both explicitly named
after the review findings they exist to close (`CR-01`, `WR-01`), and both claimed closed in their own
SUMMARY.md, ROADMAP.md's Plans list, and commit messages, do not hold up under independent
reproduction. Per this project's own CLAUDE.md rule ("Threat models: a mitigation must name what
enforces it" — "Prose asserting a control reads exactly like a control until someone checks"), a
governance-integrity gate that is claimed fixed and is not, confirmed live and reproducible, is exactly
the failure mode this project has already been burned by twice in this same milestone (Phase 12,
Phase 13) and wrote the rule to prevent. This is why overall phase status is `gaps_found` despite
SC1-SC3 individually passing.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` | 19-row live-tree census (SC1) | VERIFIED | Unchanged, no regression |
| `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` | Final 19-row disposition record (SC2/SC3) | VERIFIED | V1-12 row amended to `discharged`; Counter reconciles; independently re-parsed this session, 19 rows |
| `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_*` (3 tests) | Discharge V1-12 | VERIFIED | Exist, collect, pass (`3 passed`) |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | Fence-aware checkpoint gate (CR-01 closure) | **STUB-LIKE / FALSE CLOSURE CLAIM** | Exists, 5 tests pass, but the fence guarantee is proven only for bare fences; info-string fences fabricate and invert live, on the real tracked `14-06-SUMMARY.md`. `classify_checkpoint_section` additionally fence-blind (GC-02) — reproduced with a BARE fence, independent of the info-string gap. |
| `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | Fence-aware debt-closure gate (WR-01 closure) | **STUB-LIKE / FALSE CLOSURE CLAIM** | Exists, 8 tests pass, but shares the identical fence-blind defect; not currently misfiring against `14-DEBT-CLOSURE.md`'s specific content, but the tested guarantee is false. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `14-DEBT-CLOSURE.md` discharged rows | Named test citations | Cited test function paths | VERIFIED (8/8 spot-checked this session) | All 8 citations re-run this session and pass |
| Plan 14-09's declared must-have | `_checkpoint_sections`'s actual behaviour | Fence-awareness | **NOT WIRED (regression)** | The plan's own must-have text says a fenced block is "not parsed as a genuine checkpoint section." Reproduced this session: it is parsed as one, for the info-string form. |
| Plan 14-10's declared must-have | `_closure_rows`'s actual behaviour | Fence-awareness | **NOT WIRED (regression)** | Same shape as above, reproduced against the debt-closure module. |
| Developer checkpoint ruling (V1-01/V1-12/V1-15) | `14-DEBT-CLOSURE.md` | Verbatim quotation | VERIFIED, not re-opened | Per CLAUDE.md's "Never re-open a genuinely-performed checkpoint," this ruling is not re-litigated here — only what was *done* about it is checked, which is the correct scope. |

### Anti-Patterns Found — independently reproduced this session

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 204, 207-242 | `_FENCE_RE` recognises only a bare fence delimiter; info-string fences never open | 🛑 BLOCKER (GC-01, code review; independently reproduced) | Fabrication and inversion, both reproduced live; 189/413 lines of the real, committed `14-06-SUMMARY.md` masked, 12 headings invisible, right now |
| `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | 69, 92-123 | Identical fence-blind pattern (`inspect.getsource` confirms byte-identical body/regex to the checkpoint file) | 🛑 BLOCKER (GC-01 duplicate; independently reproduced) | Not currently misfiring against `14-DEBT-CLOSURE.md`'s specific content (no info-string fences present today), but the tested guarantee is false and untested for the common form |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | 117-201 | `classify_checkpoint_section` and its three helpers operate on raw, unmasked lines — no fence awareness even where `_checkpoint_sections` correctly finds one section | 🛑 BLOCKER (GC-02; independently reproduced with a BARE fence, distinct from GC-01) | A checkpoint section whose own body quotes an illustrative `RULED`/`DEVELOPER RESPONSE (VERBATIM):` example inside a bare fence classifies `"RULED"` with zero ruling given. Reproduced this session exactly as the review states. |
| `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | 526-531 | `_fails_to_resolve` swallows `AssertionError` and returns a bare boolean; three controls (1, 2, 5) of `test_the_closure_record_resolver_can_actually_fire` prove only that *some* assertion fired, not which | ⚠️ WARNING (GC-03; independently confirmed by direct source read) | Confirmed present exactly as described; each control's "correct" outcome today is a coincidence of the tree's current contents, not a pinned reason |
| `tests/test_aa4_evidence_contract.py` | 216-254 | N4 structural pin (`registry=` kwarg) applied to `validate_evidence_record` only; `evidence_record_errors` — the function four other tests actually drive — has no structural pin at all | ⚠️ WARNING (GC-06; confirmed present by direct source read) | Narrower audit coverage than the test's own docstring justification implies |

**Independent reproduction commands and results (this session, not carried forward from any
SUMMARY or review document):**

```
GC-01(a) fabrication (checkpoint gate, info-string fence):
  sections found: 2 (expected 1 if fence-aware)
    '## Task 3 -- Checkpoint Status' -> NOT PERFORMED   (real)
    '## Task 9 -- Checkpoint Status' -> RULED            (fabricated)

GC-01(b) inversion (checkpoint gate, info-string fence before a real heading):
  sections found: 0 (real heading swallowed)

GC-02 (classify_checkpoint_section fence-blind, bare fence, single genuine section):
  sections found: 1
  classification: RULED   (bug -- no ruling given, only an illustrative fenced example)

GC-01 duplicate (debt-closure gate), info-string fence:
  info-string-fenced impostor row IDs: ['V1-01', 'V1-91']
  tilde-with-info-string-fenced impostor row IDs: ['V1-01', 'V1-91']

Live measurement against the real, committed 14-06-SUMMARY.md (413 lines):
  masked: 189
  suppressed headings: 12  (## Deviations from Plan, ## Verification, ## Threat Flags, etc.)

Every leg of test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block
(7 legs, checkpoint file) and test_the_closure_row_parser_ignores_rows_inside_a_fenced_block
(6 legs, debt-closure file) uses only a BARE fence opener (```, ~~~, ````) -- confirmed by
direct inspection of both test bodies.

Both gates currently pass in full:
  tests/test_governance_coverage_phase_fourteen_checkpoint.py -- 5 passed
  tests/test_governance_coverage_phase_fourteen_debt_closure.py -- 8 passed
  tests/test_aa4_evidence_contract.py -k validate_evidence_record -- 3 passed

All files involved are committed and clean (git status --porcelain returns nothing for any of
them) -- this is the state of HEAD, not an uncommitted work-in-progress.
```

**Assessment, per CLAUDE.md's own bar:** A gate documented as closing a named fabrication risk
(CR-01, WR-01), whose entire negative-control suite exercises only the one delimiter form that
happens to already work, and which demonstrably fabricates and inverts against the form the code
reviewer calls "the overwhelmingly common" one — including against a real, tracked file this same
phase produced — does not meet the bar "an AST gate", "a grep gate", or any named mechanism must be
proven to actually fire. This is the same shape as this project's own worked example (T-1-19/T-1-22):
prose asserting a control, until someone checks.

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| DEBT-01 | 14-01, 14-02, 14-07, 14-11 | Re-derive the 10 (19 total) remaining `tech_debt` items against the live tree, classify honestly | SATISFIED | `14-DEBT-TRIAGE.md`; REQUIREMENTS.md shows `[x]`, correctly |
| DEBT-02 | 14-01..14-11 | Every still-true-and-actionable item discharged or accepted with rationale, none left ambiguous | SATISFIED at the item-disposition level named by its own text | All 19 V1-NN rows carry a final, non-ambiguous disposition; REQUIREMENTS.md shows `[x]`, ticked by plan 14-11 from four named, individually-run evidence conditions (re-verified: `pytest --collect-only -k validate_evidence_record` against `tests/test_aa4_evidence_contract.py` collects 3, ≥2 required). **Separately and materially**, two of the plans authored under this same requirement tag (14-09, 14-10) do not achieve their own declared must-haves — see gaps above. This is not itself a DEBT-02 text violation (DEBT-02's text is about V1-NN items, not about the meta-gates' own soundness), but it is a phase-goal-level defect this verification will not paper over. |

No orphaned requirements: DEBT-01 and DEBT-02 are the only two IDs ROADMAP.md maps to Phase 14, and
both appear in at least one plan's `requirements:` frontmatter (all 11 plans, in fact, tag at least
one of the two).

### REQUIREMENTS.md / ROADMAP.md Status Judgment

- `DEBT-01`: `[x]` — **correct**, unchanged from prior verification.
- `DEBT-02`: `[x]` — **defensible at its own literal text**, ticked by plan 14-11 from four
  named, re-run evidence conditions, all of which still hold this session. I am not recommending
  this be reverted — DEBT-02's text is specifically about the 19 `V1-NN` items' dispositions, all
  of which are now genuine.
- `ROADMAP.md` Phase 14 checkbox: `[ ]` — **still correct**, and should remain unticked. The
  ROADMAP's own Plans list entries for `14-09-PLAN.md` and `14-10-PLAN.md` make an affirmative
  closure claim ("a fence-aware checkpoint-section scanner", "WR-01's fence-aware closure-row
  parser") that this verification found to be false for the common fence form. The phase is not
  ready to be marked complete.

### Human Verification Required

None. Every truth in this phase, including the two failures, is checkable by direct code
construction and execution against the live tree (as done in this session) — consistent with the
milestone's Standing Scope Constraint (no live run, no result persistence authorized). No item
requires visual, real-time, or external-service judgment.

### Gaps Summary

**Good news first:** the prior verification's sole blocker, V1-12, is now genuinely closed. Three
real tests exist, are collected, and pass, discharging the developer's "Pin by test" ruling exactly
as ruled. This was independently verified, not taken on SUMMARY's word.

**The new finding:** two of the four gap-closure plans this phase authored to answer the prior
verification — 14-09 (CR-01) and 14-10 (WR-01) — do not achieve their own declared must-haves. Both
"fence-aware" Markdown scanners recognise only a bare fence delimiter; an info-string fence (the
"overwhelmingly common" form, per the follow-up code review) is invisible to both, in both the
fabrication and inversion directions. This is not a theoretical concern: run against the real,
committed `14-06-SUMMARY.md`, the checkpoint scanner masks 189 of 413 lines and hides all 12 of that
file's real section headings, right now, at HEAD. A separate, independent defect (GC-02) means even a
BARE fence quoting an illustrative ruling inside a genuine, otherwise-honest checkpoint section
classifies `"RULED"` with zero ruling given — this is not fixed by fixing the info-string gap, and
remains open regardless.

Both plans' SUMMARY.md files, their commit messages, and ROADMAP.md's own Plans list all
affirmatively state these findings are closed. They are not. This is precisely the class of
discrepancy this verification exists to catch, and precisely the failure mode CLAUDE.md's own
"Threat models: a mitigation must name what enforces it" section was written to prevent, after this
project was already burned by it in Phase 1 (T-1-19, T-1-22, T-1-07) and again by structurally
identical fail-opens discovered post-hoc in Phase 12 and Phase 13's own gap-closure surfaces. This
is now the third time in this milestone that a phase's gap-closure wave has itself needed a further
gap-closure wave, discovered only by an independent code review going looking for the named
mechanism and not finding it working.

**What closes this phase:** a further gap-closure plan (wave 12) that:
1. Widens `_FENCE_RE` (or its replacement) in both `tests/test_governance_coverage_phase_fourteen_checkpoint.py` and `tests/test_governance_coverage_phase_fourteen_debt_closure.py` to recognise an info string on the opening delimiter (closing delimiter stays bare, per CommonMark), with new negative-control legs for `` ```python ``, `~~~text`, and the inversion shape, in both files.
2. Makes `classify_checkpoint_section` (and its three helpers) fence-aware on the section body it classifies, not only on section-splitting — GC-02 is a second, independent hole from GC-01/WR-01 and is not fixed by (1) alone.
3. Optionally, given the code review is standard-depth and non-blocking beyond GC-01/GC-02: replaces `_fails_to_resolve`'s bare-boolean swallow (GC-03) with a reason-discriminating assertion, so each of its three controls is pinned to its own actual failure reason.

Then re-run `/gsd:verify-work` against that follow-up wave, and only then tick `.planning/ROADMAP.md`'s
Phase 14 checkbox.

---

_Verified: 2026-09-08_
_Verifier: Claude (gsd-verifier)_
