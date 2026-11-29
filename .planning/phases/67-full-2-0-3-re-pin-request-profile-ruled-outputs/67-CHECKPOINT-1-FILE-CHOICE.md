# Phase 67 -- checkpoint 1 record (profile file choice)

**Source.** The developer's selection in the orchestrator's own AskUserQuestion during /gsd-execute-phase 67 (plan 67-03, Task 2), 2026-11-29. Packet: .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP1-PACKET.md at commit fcea6c63c1a0a3e4b00905a68fef79669246de20. Options are agent-prepared; (Recommended) marks the orchestrator's recommendation.

## CP1 -- profile file choice

**Question (verbatim):** "CP1 -- profile file choice (D67-01, DPIN-02). The 2.0.3 profile differs from the DEMO-1A profile only in ems_pin.ems_commit (R67-05). New file: a new docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json; docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json and the 45 pinned src files stay untouched, and scripts/preflight.ps1 stays true because it measures the DEMO-1A profile. Edit existing: edits docs/demo1a/** (never-edited, R65-02), breaks DEMO_1A_CERTIFICATION.json's blob and canonical-sha pin, the DEMO-1B and demo3 citations of 347364b8, the byte-pinned approval gate's 62a8955 check, and leaves scripts/preflight.ps1 stale (scripts/ is never written); under R67-02 no work starts until a separate R65-02 lift and a seam amendment are ruled. Options are agent-prepared. Which file?"

**Options offered, in order:** `New profile file (Recommended)`; `Edit the DEMO-1A profile`.

**Selected (verbatim):** "New profile file (Recommended)"

**Free-text notes (verbatim):** none
