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

## R27-02 -- CERT and the re-certified package

**Context (orchestrator).** Under R27-01 the certifying replay command was fixed and the DEMO-1A
package re-certified at 11fbac04aa88ff26ef69806fbf4600dddcc2a601, superseding by record the package
certified at f8d913d32d that the developer accepted at CERT (27-CHECKPOINT-DEMO1B-GATE.md,
e92a5c7ad6). R27-03 and R27-04 scoped the assertion changes that re-certification forced. Plan
27-17 asked whether the CERT acceptance extends to the re-certified package; the orchestrator put
it to the developer through its own AskUserQuestion. This answer does not edit or re-rule the CERT
ruling in 27-CHECKPOINT-DEMO1B-GATE.md.

**Question as asked:** At the closing review gate you accepted the DEMO-1A certification package certified at f8d913d32d as a build record (CERT, recorded at e92a5c7ad6). Under your ruling R27-01 the certifying replay command was fixed and the package re-certified at 11fbac04aa: docs/demo1a/DEMO_1A_CERTIFICATION.json now digests the fixed driver, supersedes the f8d913d32d package by record, and records DI-25-03b as resolved by your commits 8e99dd42f6, 95e2d99b2f and 074858bff6. Its certifying run read `3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)`. Failures, as classified: MEASUREMENT-RECORD-PENDING (test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification); DI-26-01 (test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries); DI-26-02 (test_the_mutation_harness_is_not_vacuous_and_restores_every_module). Under your ruling R27-03 two existing assertions changed as you allowed them: (1) the measurement check admits one MEASUREMENT-RECORD-PENDING failure of the measurement-record test only, only while the measurement names the commit that last changed the certification, and only with its predicted assertion line; (2) the packet's CERT-section test compares against the measurement at e92a5c7ad6 instead of the live one. Separately, under R27-01 clause (b) the replay driver's main() test no longer uses a zero-scenario record as its reproducing case (it now uses three reproducing, sealed scenarios); that and the other 12 pre-existing lines 27-12 replaced in the replay driver are listed in 27-12-SUMMARY.md. The run at 074858bff6 is carried as the pre-fix reference. Since this plan was drafted, a further ruling, R27-04 (27-CLOSE-RULINGS.md, commit 07efa48c31), addressed two more assertion changes 27-16 made outside R27-01/R27-03: (A) restored, byte-for-byte, the existing assertion that the measurement record never states the run is green, narrowing failure_assertion_lines instead to hold only the window test's own line (applied at cbe8695fe2); (B) allowed the generalisation of the CR-01 victim node id used by the omitted-failure check. Neither is re-asked here. Does your CERT acceptance extend to the re-certified package? It certifies the build, never any target's compliance.

**Options offered, in order:** `Extends to re-certified`; `Does not extend`

**Option selected (verbatim):** "Extends to re-certified"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-26; not relayed through any subagent.

## R27-05 -- Whether CERTIFY-03 is met

**Context (orchestrator).** The validation audit (27-VALIDATION.md, 13b1898765) found CERTIFY-03 covered, with one warning: the re-certified package's certifying run records three failures, the third being R27-03 (1)'s window test. The orchestrator put the question to the developer through its own AskUserQuestion before ticking any requirement.

**Question as asked:** CERTIFY-03 requires a full-suite measurement 'no smaller and no less green than the v3.0 close (2481 passed, with only the two D2 accepted-residual failures)', plus a written record that no test was relaxed or deleted, no DEMO-0 artifact changed, and pyproject.toml is byte-unchanged. The recorded certifying run (re-certified package, 11fbac04aa) read `3 failed, 4041 passed, 1 skipped`: DI-26-01, DI-26-02 and the MEASUREMENT-RECORD-PENDING window test you allowed under R27-03 (1); it records failures_only_the_two_d2_residuals: false. Assertion changes are limited to R27-03 and R27-04 as you ruled; no test deleted, DEMO-0 and pyproject.toml unchanged (tested). Is CERTIFY-03 met?

**Options offered, in order:** `Met under R27-03`; `Not met; carry to v4.1`; `Not met; re-measure now`

**Option selected (verbatim):** "Met under R27-03"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-27; not relayed through any subagent.

## R27-06 -- P23-5's recipient, and a fix for GC2-WR-03

**Context (orchestrator).** After the Phase 27 close (87c687b850), the orchestrator reported that P23-5 (27-CHECKPOINT-DEMO1B-GATE.md, selection "Send: recipient in Other") has no recipient recorded, because the follow-up asking for it was interrupted, and that GC2-WR-03 (27-REVIEW-GAPCLOSURE-2.md: the pinned DEMO-0 check's load-bearing control depends on one CRLF working-tree copy, so a fresh or LF-normalised checkout turns it red) was carried and flagged for the developer. The developer then typed this instruction in the main session. The gate record is not edited: it is pinned to e92a5c7ad6 by test, so the recipient is recorded here.

**Ruling (verbatim):**

> For  P23-5: send to me: omack@twgglobal.com   Then Design, code adm test a fix for: GC2-WR-03,

**Provenance:** Typed by the developer in the main session on 2026-09-27, in reply to the orchestrator's close report; not relayed through any subagent.

**Scope (orchestrator note, not part of the ruling).** (A) P23-5's recipient is recorded as `omack@twgglobal.com`, verbatim. Sending the EMS authority request register is not an agent's act (27-REVIEW-PACKET.md § P23-5); no agent sends it. (B) GC2-WR-03 is authorised for a fix, which alters controls that plan 27-18 introduced in tests/test_demo1a_phase27_governance.py; the fix is scoped to that finding.
