# Phase 76 gap-review rulings (76-REVIEW-GAPS.md findings)

- **Asked by:** the orchestrator, with its own `AskUserQuestion`, on 2026-12-08. No subagent sat between the question
  and the answer.
- **Asked after:** `76-REVIEW-GAPS.md` (`3608a94590`: 0 critical, 2 warnings, 7 info). That review covers plans
  76-07..09. GW-01 was reproduced by the orchestrator before asking: with a non-null `retained_set_sha256`, a cited
  digest of `None`, `""`, `5` or the base digest upper-cased gave `evidence_origins` = `target-fetched` for
  EMS-CTRL-033.
- **Recording:** each selection is copied verbatim below. The developer added no free-text notes.
- **Scope:** a ruling covers only what its question named. GI-01, GI-02 and GI-04..GI-07 were not asked.

## GR76-01: GW-01, malformed cited digest reads target-fetched

**Question (verbatim):** "Phase 76 gap review GW-01 (I reproduced it). The new per-record origin rule (G76-01) counts a cited digest as "replaced by the retained set" whenever it is not equal to the base digest. So a cited content_sha256 of null, "", 5, or the same digest in upper case makes evidence_origins() return `target-fetched`: synthetic evidence shown as fetched from the target, which D5LABEL-02 forbids. A missing key gives an uncoded KeyError. build_results is only saved by the output schema rejecting the value later, under the wrong code (READ_OUTPUT_INVALID). How should this be handled?"

**Options offered:**
- Fix in a gap plan (Recommended): Add plan 76-10: a cited digest that is not a 64-char lowercase hex string is refused with the existing coded refusal ORIGIN_RECORD_UNKNOWN, before the comparison. Plants for null, empty, int, upper-case and a missing key, each asserting the coded refusal and never target-fetched.
- Carry to Phase 77: Record GW-01 as carried debt. build_results stays closed through the output schema; evidence_origins() stays fail-open when called directly.
- Accept as override: Record GW-01 as accepted; the output schema is the only guard.

**Selected (verbatim):** Fix in a gap plan (Recommended)

## GR76-02: GW-02, R018/R019 BLOCKED runs unreadable after the G76-03 binding

**Question (verbatim):** "Phase 76 gap review GW-02. Your G76-03 ruling (bind the fixture manifest in every terminal state) has a consequence the question did not show you. Stored BLOCKED runs with reason R018 (SVC_FIXTURE_MANIFEST_UNREADABLE) or R019 (SVC_FIXTURE_CORPUS_MISMATCH) bind their real corpus digest, but by definition that corpus is now unreadable or changed. So the read model can no longer read them: they are refused with READ_RECORDS_NOT_BOUND, or fail with an uncoded JSONDecodeError if the manifest does not parse. Before 76-09 they could be read, but with unbound placeholders (the WR-03 defect). The 76-09 docstring also explains this wrongly ("sentinel digest"). What do you want?"

**Options offered:**
- Accept; correct the record (Recommended): Keep the binding as ruled. In the gap plan, correct the docstring, record R018/R019 as unreachable through the read model next to the R048 note, and add a test pinning the READ_RECORDS_NOT_BOUND refusal for such a run. No code path changes.
- Make them reportable: Add a separate path so R018/R019 BLOCKED runs can be read without the corpus (for example, no placeholders shown and a coded marker). This is a new design decision needing its own plan and questions.
- Carry to Phase 77: Record GW-02 as carried debt; leave the docstring as is for now.

**Selected (verbatim):** Accept; correct the record (Recommended)

## GR76-03: GI-03 and the 76-08 observation, R043 breadth

**Question (verbatim):** "Phase 76 gap review GI-03, plus the 76-08 observation. Under G76-02 as worded, R043 (the open trailing-code pattern) accepts any well-formed trailing code that has no control_result.outcome row. That includes codes ruled under other fields (SEALED, SVC_*, EVIDENCE_BUNDLE_MALFORMED) and made-up ones, so PASS ['CRITERION_MATCHED','WELL_FORMED_UNRULED'] builds. R043's own reason text covers only the applicability code that follows EVALUATOR_NOT_INVOKED. A test pins today's behaviour. No fixture is affected. Do you want R043 narrowed?"

**Options offered:**
- Keep as ruled (Recommended): G76-02 stays as worded. Record this as an observation the developer has seen; the pin test stays.
- Narrow R043 to the Gate-1 case: A trailing code is accepted through R043 only after EVALUATOR_NOT_INVOKED; any other unruled trailing code is refused SEMANTICS_UNKNOWN_TOKEN. Amends G76-02. The pin test is re-pointed in the gap plan.
- Carry to Phase 77: Decide later; record it as open.

**Selected (verbatim):** Keep as ruled (Recommended)

## Consequence for planning

GR76-01 and GR76-02 together need one more gap plan, 76-10. GR76-03 needs no code change.
