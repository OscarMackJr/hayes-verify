# Phase 67 Discussion Log

**Date:** 2026-11-28
**Mode:** default (interactive). Every option was agent-prepared; "(Recommended)" marks the orchestrator's
recommendation. The developer gave no free-text notes.

This log is for human reference only. Downstream agents read `67-CONTEXT.md`.

## Areas selected

**Question:** "Phase 67 (Full 2.0.3 Re-pin) -- which areas do you want to discuss? Already settled and not re-asked: Q7 full re-pin (one 2.0.3 pin, retires WSPLIT-01), E1/E5 verify-first (done in v6.4), and that the new-profile-file vs edit choice plus the digest approval are put at a blocking checkpoint (SC2)."

**Selected:** "Checkpoint order, Pin constants & old-pin stop, Regen mechanism, History records" (all four).

## Checkpoint order

**Question:** "Checkpoint order: SC2 needs two verbatim developer rulings from a blocking checkpoint -- (a) new profile file vs edit of DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json, and (b) approval of the resulting new profile digest. Every regenerated golden depends on that digest. How should they be sequenced?"

**Options:**
- `Two checkpoints (Recommended)` -- "Checkpoint 1 early: file choice only. Then a plan builds the 2.0.3 profile and measures its digest. Checkpoint 2: digest approval, shown with the profile diff. Regens start only after checkpoint 2."
- `One combined checkpoint` -- "Research rehearses both forms (new file and edit) in memory with their digests; one checkpoint rules the choice and approves that form's digest together."
- `Choice now, digest later` -- "Rule the file choice in this discussion as a context decision, and put only the digest approval at a blocking checkpoint. (SC2 says the choice comes from a checkpoint, so this would need SC2 read loosely.)"

**Selected:** "Two checkpoints (Recommended)". Recorded as D67-01.

**Question:** "Where do the per-file output rulings (DOUT-01) sit relative to the profile checkpoint(s)?"

**Options:**
- `Separate, after digest (Recommended)` -- "A later blocking checkpoint shows every regenerated output's before/after diff, one ruling per file, after the digest is approved and the regen script has run. Mirrors Phase 64's WOUT checkpoint."
- `Same checkpoint as digest` -- "Show the profile digest and all regenerated diffs together in one blocking checkpoint (fewer stops, a much longer checkpoint)."

**Selected:** "Separate, after digest (Recommended)". Recorded as D67-02.

**Question:** "If the developer rejects the new digest at checkpoint (or rules an output file 'do not accept'), what should the phase do?"

**Options:**
- `Stop and gap-plan (Recommended)` -- "Leave that file unchanged, pause the phase, and route the rejection to a gap plan after asking how to proceed. Nothing downstream of it lands."
- `Carry as a ruled red` -- "Record the rejected output as a ruled red in a v6.7 registry (like Phase 66's) and continue with the rest." (As offered; "v6.7" was an orchestrator slip for the v6.6 registry. Not selected.)

**Selected:** "Stop and gap-plan (Recommended)". Recorded as D67-03.

## Pin constants & old-pin stop

A first form of these three questions was declined by the developer (tool use rejected, then "what is next?"). The
developer then chose "carry on with area 2, and I'll re-ask those questions, reworded if they were the problem", and
the shorter form below was asked.

**Question:** "One pin instead of two: run_service_request.py has CONFIRMED_* (old 62a8955) and APPLICABILITY_* (2.0.3) -- that pair is the WSPLIT-01 split. What shape should the single pin take?"

**Options:**
- `One set + refused old set (Recommended)` -- "One 2.0.3 constant set used everywhere; the old values kept only as a named 'superseded' set the stop refuses. The byte-pinned DEMO-1A constants stay 62a8955 as history, and the test tying them together is restructured."
- `Retarget CONFIRMED_*` -- "Point the existing CONFIRMED_* names at 2.0.3 and alias APPLICABILITY_* to them; old values appear only in the negative control."
- `You decide` -- "Planner picks the shape, provided one pin governs both and the stop is named."

**Selected:** "One set + refused old set (Recommended)". Recorded as D67-04.

**Question:** "Which stop refuses a request citing the old pin (62a8955 / blob 26197f68)?"

**Options:**
- `New named stop (Recommended)` -- "SVC_EMS_PIN_SUPERSEDED for the known old pin; any other wrong pin keeps SVC_EMS_PIN_MISMATCH. Adds a stop row, so pinned stop/crash-matrix tables move."
- `Reuse SVC_EMS_PIN_MISMATCH` -- "Old pin is just a mismatch; no new stop code, smaller blast radius."

**Selected:** "New named stop (Recommended)". Recorded as D67-05.

**Question:** "The manifest schema hard-codes 62a8955, 26197f68 and profile digest 347364b8, checked by run_service_chain.py. Re-pin those too?"

**Options:**
- `Yes, manifest too (Recommended)` -- "One pin everywhere (Q7): the manifest records 2.0.3 and the new digest. Both files join the Phase 67 seam."
- `Request only` -- "Leave the manifest as is; the retirement record must say this part of the split remains."

**Selected:** "Yes, manifest too (Recommended)". Recorded as D67-06.

## Regen mechanism and History records -- agent picks, not rulings

Not asked. The developer's instruction (verbatim): "let me pick the recommended option for the remaining areas, marked
as my choices and not your rulings". The orchestrator took the option it would have recommended:

- Regen mechanism -> D67-07: extend `tests/test_ems_v2_output_regen.py` with a Phase 67 edits file and
  `ADMISSION_CHAIN` rows; one ruling per changed file. Agent pick (not a ruling).
- History records -> D67-08: dated history docs stay as written; files a test reads as live change only under a
  DOUT-01 per-file ruling. Agent pick (not a ruling).

## Deferred Ideas

- WR66-01..11, IN66-01..03 and the full suite stay at Phase 69 (R66-E8, D66-06).
