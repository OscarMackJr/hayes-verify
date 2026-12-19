# Phase 91 reason-changed ruling

The orchestrator asked this question on 2026-12-18, in the main session, through its own AskUserQuestion call
(multiSelect false), after pass 1 at FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2 and after the run-time rulings
R91-E01..E03 (committed alone at 605bc5027c). The re-classification over the same effective outputs
($SR/91-06-class-1-2.txt) gave `FINDINGS 2`. No subagent asked, relayed or answered the question. The question and
the option labels and descriptions below are copied verbatim as asked, and the selection verbatim as the tool returned
it. It covers only the CHECK91 change it names, and the re-classification and record updates that follow from it. It
re-runs no shard.

## R91-E04 -- reason-changed reds after an Accept (header "R91-E04")

**Question as asked:** R91-E04 (STOP after pass 1, free-text class): you ruled Accept on R91-E01 and R91-E02 (the two test_demo0_summary reds whose reason text changed), and on R91-E03. Those rulings are committed alone at 605bc5027c. Re-classifying with them gives FINDINGS 2: R91-E03 is now RULED, but the two R66-C02/C03 reason_changed findings remain. CHECK91's reason_changed branch (:842, inherited unchanged from hardened CHECK86) never consults the run rulings; only an unregistered red can be cleared by an Accept. The plan requires a later classification ending FINDINGS 0, so pass 1 cannot close as it stands. No shard needs to re-run under either option below; the outputs and the effective set are final (EFFECTIVE_OK). How should this be resolved? (I lean towards the first: it follows the R91-C01 "Extend checker, RED first" precedent and keeps FINDINGS 0 meaningful. The cost is a checker rule-body change after the freeze, which 91-07's CHECK91_SAME check must then compare against the new C91C, disclosed.)

**Options offered, in order:**
- "Extend CHECK91, RED first" -- "A gap plan (91-09) changes only the reason_changed branch so that an Accept run ruling naming the node clears it as RULED. A Fix ruling keeps it as a finding, as red_case does. The change is proven by new self-test cases seen failing first, with every inherited case still passing. CHECK91 is committed alone (the new C91C), reviewed once on the diff, and the classification is re-run over the same effective outputs, expecting FINDINGS 0. 91-07's CHECK91_SAME then compares against the new C91C, disclosed."
- "Close with FINDINGS 2 disclosed" -- "No checker change. The run record states the last classification as FINDINGS 2, with both findings registered reds whose only change is the stale-field count (4 against 3, live EMS HEAD), each accepted by your ruling. The plan's FINDINGS 0 acceptance is set aside for these two nodes only, disclosed in 91-06/91-07 and carried to the v8.0 close."

**Selection (verbatim):** "Extend CHECK91, RED first"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
