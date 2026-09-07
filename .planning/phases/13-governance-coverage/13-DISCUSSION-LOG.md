# Phase 13: Governance Coverage - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-07
**Phase:** 13-governance-coverage
**Areas discussed:** Phase 7 SECURITY.md production, Retro-filling 24 v2.0 SUMMARYs, The two wrong
`-k` counts, CERT-03 re-put

All four offered gray areas were selected for discussion. Sixteen questions were put; the developer
selected the recommended option on every one.

---

## Area selection

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 7 SECURITY.md production | Who writes it, and what happens when a cited check does not exist | ✓ |
| Retro-filling 24 v2.0 SUMMARYs | Field spelling, evidence standard, disclosure, empty-field policy | ✓ |
| The two wrong `-k` counts | In-place vs note, exact vs floor, sweep scope, enforcement | ✓ |
| CERT-03 re-put | New vs updated document, where the ruling lands, scope of "all four" | ✓ |

**User's choice:** all four.

---

## Phase 7 SECURITY.md production (GOV-01)

### Q1 — How should 07-SECURITY.md be produced?

| Option | Description | Selected |
|--------|-------------|----------|
| secure-phase, then verify | `/gsd:secure-phase 7` produces the register; a separate Phase 13 plan independently verifies every cited check. Keeps GOV-01's two halves as two halves; the auditor does not grade its own citations | ✓ |
| secure-phase output as-is | Accept the auditor's register. Literal reading of "produced the same way", but GOV-01's verification sentence would have nothing behind it | |
| Hand-authored in-plan | Phase 13 writes it directly from the ten plans' threat tables. Full control, but not "the same way", and 53 rows of hand transcription | |

**User's choice:** secure-phase, then verify.

### Q2 — What form does the existence verification take?

| Option | Description | Selected |
|--------|-------------|----------|
| Executable gate + written record | Resolver extracts every `test_*` citation and asserts it resolves to a collected test, with a non-vacuity control, reusing plan `10-08`/`10-10`'s shapes; plus the written record ROADMAP SC1 asks for | ✓ |
| Written record only | A `## Verification Method` table like `09-SECURITY.md`'s. Satisfies SC1 literally and costs one plan, but nothing fails if a cited test is later renamed | |
| Executable gate only | Let the green run be the record. Smallest artifact, but a passing test is not a written record a reader can audit | |

**User's choice:** Executable gate + written record.

### Q3 — What happens when a cited check was never written?

| Option | Description | Selected |
|--------|-------------|----------|
| Record, don't repair | Numbered Finding in `07-SECURITY.md`, as `09-SECURITY.md` did with its three. Phase 7 is closed; building new checks is unauthorized scope | ✓ |
| Repair every gap | Write the missing check, observed red first. Strongest end state, but unbounded work inside a four-item phase | |
| Split by severity | Repair the genuinely unprotected, record the compensated. Honest, but the severity call is the audit's own opinion and the phase size becomes unpredictable | |

**User's choice:** Record, don't repair.

### Q4 — What does the resolver do with non-test enforcement kinds?

| Option | Description | Selected |
|--------|-------------|----------|
| Resolve tests; classify the rest | Fail on any unresolvable `test_*`; enumerate and classify command citations and `accept` rows in the record; a row that is none of the three is a Finding | ✓ |
| Tests only | Command and accept rows out of the gate's surface. Smallest, but a row could evade the check by being written as a command | |
| Resolve commands too | Re-run each cited shell command. Strongest, but puts subprocess grep pipelines in the suite and reaches files Phase 12 just reflowed | |

**User's choice:** Resolve tests; classify the rest.

**Notes:** Grounding presented before the questions — 53 distinct `T-7-NN` IDs (`T-7-23` never used),
96 row occurrences across 10 plans, most cells already citing `file.py::test_name`. Phase 8's
SECURITY.md enumerates 67 rows; Phase 9's condenses to 24 plus a Verification Method table and three
unrepaired Findings.

---

## Retro-filling 24 v2.0 SUMMARYs (GOV-03)

### Q1 — Which spelling of the frontmatter field wins?

| Option | Description | Selected |
|--------|-------------|----------|
| Keep the hyphen, correct the docs | `requirements-completed` is what ~30 shipped SUMMARYs across six phases carry, including all of Phases 10–12. Fill it; note the underscore as a transcription slip | ✓ |
| Rename to the underscore | Make the tree match the requirement text. Rejected: rewrites the key in ~30 shipped records for a cosmetic gain | |
| Write both keys | Either reader resolves. Rejected: two keys that can disagree is the drift shape D10-01/D11-02 prevent | |

**User's choice:** Keep the hyphen, correct the docs.

### Q2 — What evidence licenses a REQ-ID claim?

| Option | Description | Selected |
|--------|-------------|----------|
| The SUMMARY's own body, cited | Only what that file's prose, tags or acceptance record already names, with the passage cited per file. The field indexes what the record says rather than adding a claim | ✓ |
| The v2.0 audit's traceability table | Complete by construction, but imports one document's after-the-fact judgement into 24 others and makes the audit unfalsifiable by its own sources | |
| The plan's own requirements field | Cheap and mechanical, but a plan states intent and a SUMMARY states outcome — they diverge exactly when a plan under-delivered | |

**User's choice:** The SUMMARY's own body, cited.

### Q3 — How is editing 24 closed records disclosed?

| Option | Description | Selected |
|--------|-------------|----------|
| Standalone disclosure record | Frontmatter-only edits plus `13-COVERAGE-RECORD.md` naming every file, REQ-ID, supporting passage, and every file left empty with why. Follows D11-07 / `10-BOUNDARY-DECISIONS.md` §6 | ✓ |
| In-file dated notes | Disclosure where the reader is, but scattered across 24 files with no coverage picture, and it edits bodies as well as frontmatter | |
| No disclosure — frontmatter is metadata | Cheapest and defensible, but 24 files edited with no written trace is indistinguishable from drift to a later audit | |

**User's choice:** Standalone disclosure record.

### Q4 — Evidence vs ROADMAP SC3's "non-empty"?

| Option | Description | Selected |
|--------|-------------|----------|
| Evidence wins; correct SC3 | Plans that completed no requirement keep `[]`, named in the record with what they delivered instead; SC3's "non-empty" corrected in place with disclosure. SC3's all-14-appear half still met exactly | ✓ |
| SC3 wins; every file gets a REQ-ID | Meets the criterion verbatim, but manufactures "completed" claims for enabling work — the opposite of GOV-03's purpose | |
| Split the field | A second "contributed to" key. More expressive, but invents a project-wide frontmatter key mid-milestone that nothing asks for | |

**User's choice:** Evidence wins; correct SC3.

**Notes:** Grounding presented — field absent in 9 files (`07-01`, `07-09`, all of Phase 8), empty in
9, non-empty in 6 naming 5 of 14 REQ-IDs; 9 orphaned. Bodies already name REQ-IDs the frontmatter
does not declare, e.g. `08-07-SUMMARY.md` names IDENT-01/02/03 and REF-02/03.

---

## The two wrong `-k` counts (GOV-02)

### Q1 — In-place correction or dated note?

| Option | Description | Selected |
|--------|-------------|----------|
| In place, disclosed | Change the count, nothing else on the line; record both edits with before/after and the measuring command. D11-07's route, right here because the text is genuinely false — D12-12's distinction | ✓ |
| Dated correction note appended | Never edits a closed record's claim. Rejected: D12-12 already called this resolution-by-supersession, and there the original was not false | |
| In place, no separate disclosure | Smallest footprint, but inconsistent with the GOV-03 disclosure decision, and that inconsistency would itself be a finding | |

**User's choice:** In place, disclosed.

### Q2 — Keep `exactly`, or convert to a floor?

| Option | Description | Selected |
|--------|-------------|----------|
| Keep `exactly`, state the true count | `exactly` is what made the over-collection detectable; a floor would have absorbed both drifts silently. The plans are closed, so future drift is a documentation fact, not a failing gate | ✓ |
| Convert to `at least N` | Matches the 25 project-wide uses, including two lines above the wrong one. Drift-proof, but weakens a closed criterion to make a documentation error unrepeatable | |
| State both | Carries measurement and intent, but rewrites more of the criterion than the fix needs | |

**User's choice:** Keep `exactly`, state the true count.

### Q3 — Two names, or all 26?

| Option | Description | Selected |
|--------|-------------|----------|
| Sweep all 26, correct what's wrong | One `--collect-only` run per selector; record measured vs stated for all 26. Closing 2 and leaving 24 unmeasured repeats the pattern this milestone exists to end | ✓ |
| The two W-3 names only | GOV-02's literal scope and the smallest closed-record diff, but leaves 24 in the same class unmeasured | |
| Sweep and report, correct only the two | Consistent with the GOV-01 record-don't-repair decision, but leaves known-wrong text standing for a two-character fix | |

**User's choice:** Sweep all 26, correct what's wrong.

### Q4 — Does anything keep the counts true afterwards?

| Option | Description | Selected |
|--------|-------------|----------|
| No in-suite gate; the sweep table is the record | Nested pytest would share `--basetemp=.pytest-temp` with its parent and can delete the outer run's live `tmp_path` — a measured hazard here. And a red suite would only mean an unrelated test was added to a closed phase. The record must state that no gate enforces it | ✓ |
| Ship a pinned-count gate | Strongest durability, but needs the nested-pytest subprocess and reddens the suite for documentation reasons | |
| Static `-k`-expression resolver | Avoids the basetemp hazard, but reimplements pytest's `-k` semantics as a new engine with its own drift, for closed plans | |

**User's choice:** No in-suite gate; the sweep table is the record.

**Notes:** Grounding presented — 26 `collects exactly N` criteria project-wide vs 25 `collects at
least N`; re-measured 2026-09-06, `09-05` Task 2 collects 3 (states 2) and `09-07` Task 1 collects 5
(states 4). W-3's figures still hold after Phases 10–12.

---

## CERT-03 re-put (GOV-04)

### Q1 — Does the 2026-09-03 decline's "all four" bind this phase's scope?

| Option | Description | Selected |
|--------|-------------|----------|
| CERT-03 only — the written scope holds | D4-15, D5-13 and D7-02 stay terminal as recorded; Phase 9's no-re-presentation gates stay green and unwidened; REQUIREMENTS.md § Out of Scope, written with the decline in front of it, already made this call | ✓ |
| All four — my decline named them together | The reading the record most directly supports, but would require amending REQUIREMENTS.md § Out of Scope in writing and giving the Phase 9 gates a scoped sibling | |
| CERT-03 now, the other three flagged | Nothing re-presented, no gate moved, but the ambiguity recorded in writing | |

**User's choice:** CERT-03 only — the written scope holds.
**Notes:** This question was put because the developer's own 2026-09-03 words —
*"I will decline to rule on all four. These decisions will be deffered until a future
maintainance/cleanup milestone."* — point at this milestone, while REQUIREMENTS.md scopes Phase 13 to
CERT-03 alone. **The selection is a scoping decision, not a ruling on any of the four judgements.**
No agent inferred it; it was put as its own question and answered.

### Q2 — Where does the updated recommendation live?

| Option | Description | Selected |
|--------|-------------|----------|
| New `13-CERTIFICATION-RECOMMENDATION.md` | Phases 10–12 changed the gate itself, so re-measuring produces a different document; a new one supersedes by citation and leaves what was actually read reconstructable. Requires copy-and-scope siblings of three path-pinned Phase 9 gates | ✓ |
| Update the Phase 9 document in place | GOV-04's word is "updated", and that file has in-place precedent (§1 re-measured 1155 → 1162 post-checkpoint with the prior figure preserved). Rejected: most rows move this time, and a second checkpoint would rest on a twice-rewritten Phase 9 identity | |
| New document plus a pointer in the old | Best navigation, but edits a closed, checkpoint-bearing record for a convenience | |

**User's choice:** New `13-CERTIFICATION-RECOMMENDATION.md`.

### Q3 — Where is the response recorded, and what classifies it?

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 13 SUMMARY + copy-and-scope classifier | Ruling heading in `13-NN-SUMMARY.md`; classifier scoped to that heading and Phase 13's SUMMARY surface, copied from `test_portfolio_certification_record.py`, itself copied from `test_d8_closure_checkpoint_d4_15.py`. Phase 9's gate is neither covering nor touched | ✓ |
| Record it in the recommendation document | One artifact for a reader, but puts a ruling record inside a document whose identity is "RECOMMENDATION ONLY — no ruling is recorded in this document" | |
| Phase 13 SUMMARY, no classifier | Cheapest, but the classifier is what makes a fabricated or malformed ruling detectable (T-9-r, T-9-f) | |

**User's choice:** Phase 13 SUMMARY + copy-and-scope classifier.

### Q4 — How is the blocking checkpoint held?

| Option | Description | Selected |
|--------|-------------|----------|
| Inline, and the plan says so | Task marked non-delegable with the Phase 9 rationale restated; every other task runs under `gsd-executor`. The response exists only in the orchestrating session's transcript, and any paraphrase in transit is indistinguishable from an invented ruling | ✓ |
| Delegated with verbatim relay | Uniform execution model, but this is the precise mechanism CLAUDE.md records as having caused a genuine ruling to be flagged as fabricated in Phase 2 | |
| Inline, no constraint written down | Same outcome this time, but a practice nothing records is the unenforced-claim shape this milestone exists to close | |

**User's choice:** Inline, and the plan says so.

---

## Claude's Discretion

- Plan and wave decomposition across GOV-01..04, and their ordering (GOV-04's re-measurement last).
- Whether `13-COVERAGE-RECORD.md`, the `-k` sweep table and GOV-01's written verification record are
  one document or three — the GOV-03 disclosure must be standalone and citable; the rest is open.
- The register shape for `07-SECURITY.md`: 53 enumerated rows (Phase 8's shape) or condensed lettered
  groups (Phase 9's). `T-7-23`'s absence to be stated rather than passed over.
- New test file names and locations, subject to D12-19's `aa4_` / `test_aa4_` prefix constraint.
- Full-suite run budget — not pre-set; last measured 1291 passed / 0 failed in 425.71s, with
  8.5–30 min observed variance in this tree.
- Symbol-form citations rather than line numbers in anything this phase writes.

## Deferred Ideas

- Repairing any Phase 7 threat row whose enforcing check does not exist (D13-03 records only).
- Re-putting D4-15, D5-13 or D7-02 — terminal, and confirmed so by the Q1 selection above.
- Retro-filling `requirements-completed` across v1.0's Phases 1–6 SUMMARYs — not measured here.
- A continuous gate over the 26 `collects exactly N` criteria, if nested-pytest `--basetemp`
  isolation is ever solved.
- The remaining v1.0 `tech_debt` items — Phase 14's triage; not pre-empted.
- Making `requirements-completed` a milestone-close gate — tooling work outside this milestone.
