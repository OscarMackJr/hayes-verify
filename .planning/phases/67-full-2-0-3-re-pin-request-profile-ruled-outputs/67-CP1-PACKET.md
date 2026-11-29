# Phase 67 -- checkpoint 1 packet (agent-prepared, not a ruling)

**Status.** This packet is agent-prepared by the 67-03 executor, Task 1. It is not a ruling and records no
selection. Checkpoint 1 (D67-01: the profile file choice only) is a blocking `checkpoint:human-verify`, run by the
orchestrator in its own AskUserQuestion, never auto-approved, and satisfied by no agent text (CLAUDE.md § Human
checkpoints). "(Recommended)" marks the orchestrator's recommendation, not a ruling. In force: R67-02 "Seam carries
new-file branch (Recommended)" (67-PLAN-RULINGS.md); D67-01 and D67-03 (67-CONTEXT.md). The question, the options
in order and each description below are copied exactly from 67-03-PLAN.md § The question.

## CP1 -- profile file choice

**Header:** `CP1 file`

**Question (verbatim):** "CP1 -- profile file choice (D67-01, DPIN-02). The 2.0.3 profile differs from the DEMO-1A profile only in ems_pin.ems_commit (R67-05). New file: a new docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json; docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json and the 45 pinned src files stay untouched, and scripts/preflight.ps1 stays true because it measures the DEMO-1A profile. Edit existing: edits docs/demo1a/** (never-edited, R65-02), breaks DEMO_1A_CERTIFICATION.json's blob and canonical-sha pin, the DEMO-1B and demo3 citations of 347364b8, the byte-pinned approval gate's 62a8955 check, and leaves scripts/preflight.ps1 stale (scripts/ is never written); under R67-02 no work starts until a separate R65-02 lift and a seam amendment are ruled. Options are agent-prepared. Which file?"

**Options offered, in order:** `New profile file (Recommended)`; `Edit the DEMO-1A profile`.

**Option descriptions, in order:**

1. `New profile file (Recommended)` -- "67-04 builds docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json from the DEMO-1A profile with only ems_pin.ems_commit changed, measures its digest, and checkpoint 2 asks you to approve it with the diff shown."
2. `Edit the DEMO-1A profile` -- "Nothing proceeds: the phase stops and you are asked to rule a lift of R65-02 for that file and a Phase 67 seam amendment (R67-02) before any further plan runs."

## Consequences

Restated from 67-RESEARCH.md § 2. Seam inventory, § 2.3 Conflicts with the never-edited set and the rules, rows C1
and C2 (cited by heading only).

- **C1 -- editing the DEMO-1A profile in place.** It edits `docs/demo1a/**`, which is never-edited (R65-02). It also
  breaks pins the dispatch rule does not list: `docs/demo1a/DEMO_1A_CERTIFICATION.json` pins that profile's
  `git_blob` `8c0d2f42...` and canonical sha `347364b8...`; the same digest is cited by
  `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.*`, `DEMO_1B_W1_PREDICTION.json`, and `docs/demo3/PER_CONTROL_DESIGN_RECORD.*`,
  `RUN_AUTHORIZATION_REQUEST.*`, `FIELD_LENGTH_MEASUREMENT.*`; and the byte-pinned approval gate
  (`demo1a_profile_approval_gate.py`) refuses a profile whose `ems_pin.ems_commit` is not 62a8955.
  - Edit option: needs a developer ruling lifting R65-02 for one file, a seam entry for it, edits to every pin
    above, and an edit to `scripts/preflight.ps1` (scripts/ is never written, so a second lift). It cannot be done
    inside the current rules; under R67-02 the phase stops until those are ruled.
  - New-file option: none of these are touched.
- **C2 -- `scripts/preflight.ps1`** (`EmsPin`, `ProfilePath`, `ProfileSha256`, `ProfileBytes 8107`). scripts/ is
  never written; no test reads the script.
  - New-file option: it measures the DEMO-1A profile, which stays 8107 bytes and 347364b8, so it stays true; recorded
    "left unchanged, reason" under D67-08.
  - Edit option: it goes stale and cannot be edited (see C1).

Under D67-03, a rejection at any later Phase 67 checkpoint stops the phase: the file stays unchanged, the developer
is asked, and a gap plan follows.

## Record skeleton (unruled; for the orchestrator to fill)

The orchestrator alone writes `67-CHECKPOINT-1-FILE-CHOICE.md` (UTF-8, LF) in the 67-03-PLAN.md § Record form. The
skeleton below is indented by four spaces so that this packet holds exactly one CP1 section; remove the four-space
indent from every line when writing the record. The question and options lines must stay byte-for-byte equal to the
packet's lines above. Fill `<date>`, `<C67-P1 hash>`, the selected label (in double quotes, exactly as offered) and
the free-text notes (verbatim, or `none`).

```text
    # Phase 67 -- checkpoint 1 record (profile file choice)

    **Source.** The developer's selection in the orchestrator's own AskUserQuestion during /gsd-execute-phase 67 (plan 67-03, Task 2), <date>. Packet: .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP1-PACKET.md at commit <C67-P1 hash>. Options are agent-prepared; (Recommended) marks the orchestrator's recommendation.

    ## CP1 -- profile file choice

    **Question (verbatim):** "CP1 -- profile file choice (D67-01, DPIN-02). The 2.0.3 profile differs from the DEMO-1A profile only in ems_pin.ems_commit (R67-05). New file: a new docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json; docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json and the 45 pinned src files stay untouched, and scripts/preflight.ps1 stays true because it measures the DEMO-1A profile. Edit existing: edits docs/demo1a/** (never-edited, R65-02), breaks DEMO_1A_CERTIFICATION.json's blob and canonical-sha pin, the DEMO-1B and demo3 citations of 347364b8, the byte-pinned approval gate's 62a8955 check, and leaves scripts/preflight.ps1 stale (scripts/ is never written); under R67-02 no work starts until a separate R65-02 lift and a seam amendment are ruled. Options are agent-prepared. Which file?"

    **Options offered, in order:** `New profile file (Recommended)`; `Edit the DEMO-1A profile`.

    **Selected (verbatim):** Not ruled.

    **Free-text notes (verbatim):** Not ruled.
```
