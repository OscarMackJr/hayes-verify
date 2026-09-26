# Phase 27 -- Close Rulings

Developer rulings given during the Phase 27 close, recorded verbatim by the orchestrator in the
main session. Nothing here is agent-authored beyond the headings, the context line and the
provenance line of each ruling. Committed alone, before any work that acts on it.

## R27-01 -- CR-03 (27-REVIEW.md): the certifying replay command fails open

**Context (orchestrator).** The Phase 27 code review (27-REVIEW.md, commit 7aa40d4cbf) found CR-03:
`main()` in `tests/test_demo1a_certification_replay.py` exits 0 when `hayes_verify` loads from
outside this repository and when the scenario set is empty. The orchestrator reproduced it
independently. That file is a digested `replay_proof` path of the certification accepted at CERT
(certifying commit f8d913d32d). The orchestrator put the choice to the developer through its own
AskUserQuestion on 2026-09-26; the developer declined that question to clarify, then gave this
ruling as typed text in the main session.

**Ruling (verbatim):**

> CR-03: fix in Phase 27, not carried. main() in tests/test_demo1a_certification_replay.py must exit non-zero (a) when hayes_verify.__file__ does not resolve under this repository's src/, and (b) when the scenario count is zero; each proven RED-first against the actual defect (the shadow import and an empty scenario set), with the RED lines quoted in the SUMMARY. No relaxation of any existing assertion. The certifying run is repeated at the resulting HEAD and the certification package digests the fixed file. The 2026-09-26 run at 074858bff6 is retained on the figures sheet as the pre-fix reference, not as the certifying run.

**Provenance:** Typed by the developer in the main session on 2026-09-26, after declining the
orchestrator's own AskUserQuestion on CR-03 to clarify; not relayed through any subagent.

**Scope (orchestrator note, not part of the ruling).** This ruling covers CR-03 as quoted. It does
not re-rule CERT: the recorded CERT acceptance (27-CHECKPOINT-DEMO1B-GATE.md, e92a5c7ad6) names
the package at certifying commit f8d913d32d, and whether it extends to the re-certified package is
a separate question the orchestrator will ask. CR-01, CR-02, CR-04, CR-05 and CR-03's
measurement-check half lie in undigested test files and are gap-closed under the standing
2026-09-17 ruling (Criticals are always gap-closed). The run at 074858bff6 is known to the
orchestrator from its own read of the developer's log `.scratch/certify.log` on 2026-09-26: its
last line was `2 failed, 4011 passed, 1 skipped in 7035.64s (1:57:15)`, with FAILED lines for
DI-26-01 and DI-26-02 only; that log has since left the working tree, so its bytes are not held.

## R27-03 -- Two forced assertion changes under R27-01's "No relaxation"

**Context (orchestrator).** The plan-checker (gap plans 27-10..27-17) found that re-certifying in
place forces two assertion changes, and that no planner may rule either one "not a relaxation".
The orchestrator put both to the developer through its own AskUserQuestion. (R27-02 is reserved
for the CERT-extension answer at 27-17, which the gap plans already name.)

**Question as asked:** R27-01 says 'No relaxation of any existing assertion'. Re-certifying in place forces two assertion changes (no alternative found by planner, checker or orchestrator): (1) _measurement_problems admits exactly one pinned failure class, MEASUREMENT-RECORD-PENDING, for the single window test, only while certifying_commit is the commit that last changed the certification, and only when its assertion line matches the predicted one; the repeated certifying run will read 3 failed (DI-26-01, DI-26-02, that window test), recorded verbatim, closed when 27-16 commits the new measurement. (2) The packet's CERT-section test compares against the measurement at your ruling commit e92a5c7ad6 instead of the live one (the packet you ruled from stays byte-frozen and pinned). Both would be audited line by line and disclosed. How do you rule?

**Options offered, in order:** `Allow both, scoped`; `Allow (2) only`; `Allow neither`

**Option selected (verbatim):** "Allow both, scoped"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-26; not relayed through any subagent.

## R27-04 -- Two assertion changes made by 27-16 (commit 1be633926d), outside R27-01/R27-03

**Context (orchestrator).** The orchestrator's audit of 27-16 found that commit 1be633926d changed
two existing assertions that no ruling covered. Both were put to the developer through the
orchestrator's own AskUserQuestion, as two questions in one call.

**Question (A) as asked:** 27-16 changed two existing assertions not covered by R27-01/R27-03. (A) test_the_timeout_rerun_is_recorded_beside_never_instead_of_the_full_run asserted 'green' appears nowhere in the measurement record; it was narrowed to skip a new failure_assertion_lines field, because DI-26-02's verbatim E line contains 'is not green'. Avoidable: store only the window test's E line (all R27-03 (1)(c) needs) and restore the original assertion byte-for-byte. How is (A) handled?

**Options offered, in order:** `Restore the assertion (Recommended)`; `Allow the narrowing`

**Option selected (verbatim):** "Restore the assertion (Recommended)"

**Free-text notes (verbatim):** none

**Question (B) as asked:** (B) test_the_measurement_check_fires_on_an_omitted_certifying_failure hard-coded DI-25-03b as the certifying failure it hides; DI-25-03b now passes, so the original cannot run (StopIteration). It was generalised to hide whichever failure lies outside the two v3.0 D2 residuals (now the R27-03 window test); its check and power are unchanged. How is (B) handled?

**Options offered, in order:** `Allow the generalisation`; `Pin the window node id`

**Option selected (verbatim):** "Allow the generalisation"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-26; not relayed through any subagent.
