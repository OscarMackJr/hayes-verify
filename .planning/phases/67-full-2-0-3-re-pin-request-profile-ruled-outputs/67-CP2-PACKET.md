# Phase 67 -- checkpoint 2 packet (agent-prepared, not a ruling)

**Status.** This packet is agent-prepared by the 67-04 executor, Task 2. It is not a ruling and records no
selection. Checkpoint 2 (D67-01: approval of the 2.0.3 profile digest, shown with the diff) is a blocking
`checkpoint:human-verify`, run by the orchestrator in its own AskUserQuestion at 67-05 Task 1, never
auto-approved, and satisfied by no agent text (CLAUDE.md § Human checkpoints). "(Recommended)" marks the
orchestrator's recommendation, not a ruling. In force: C67-R1 `d3d1d04f9a` selected "New profile file
(Recommended)" (R67-02); R67-05 "Copy DEMO-1A block (Recommended)" (67-PLAN-RULINGS.md); D67-01 and D67-03
(67-CONTEXT.md). The question, the options in order and each description below are copied from 67-04-PLAN.md
§ The CP2 question, with `<LENGTH>` and `<DIGEST>` replaced by the measured values. No file outside
`.planning/` has been written and APPROVED_PROFILE_DIGEST has not moved.

## CP2 -- profile digest approval

**Header:** `CP2 digest`

**Question (verbatim):** "CP2 -- approve the 2.0.3 profile digest (D67-01, DPIN-02). The candidate docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json is the DEMO-1A profile with only ems_pin.ems_commit changed, 62a8955dc28d9458cd1167fad314926e057c31fc -> 1544dc19ba235d732c832d1651895550ed5a265d; its approval block is the DEMO-1A block unchanged (R67-05). 8107 bytes, raw sha256 = canonical document_sha256 = 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c. The diff shown has one changed line. Approving makes 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c the run service's APPROVED_PROFILE_DIGEST and lets the re-pin and the regeneration start. Options are agent-prepared. Approve or reject?"

**Options offered, in order:** `Approve the digest (Recommended)`; `Reject the digest`.

**Option descriptions, in order:**

1. `Approve the digest (Recommended)` -- "67-06 writes the file with exactly the packet's bytes and moves APPROVED_PROFILE_DIGEST to 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c; the DEMO-1A profile stays byte-unchanged."
2. `Reject the digest` -- "No profile file is created and no constant moves; the phase stops and you are asked how to proceed; the answer routes to a gap plan (D67-03)."

**Digest shown:** `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`

**Length shown:** 8107 bytes (raw sha256 = canonical `document_sha256`; no CR; ends in one LF).

## Diff

Unified diff (difflib, 3 lines of context) of the DEMO-1A profile bytes against the candidate bytes below:
one removed and one added content line, `ems_pin.ems_commit` only. The candidate's `approval` block equals
the DEMO-1A block by value and by serialized bytes; every other key is equal by value; it validates against
`schemas/demo1a_supported_control_profile.schema.json` with 0 errors (registry-bound Draft 2020-12; the same
validator rejects a non-commit `ems_commit`, 2 errors) and has 0 semantic problems. Two builds were
byte-identical.

```diff
--- docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
+++ docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json
@@ -241,7 +241,7 @@
     }
   ],
   "ems_pin": {
-    "ems_commit": "62a8955dc28d9458cd1167fad314926e057c31fc"
+    "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d"
   },
   "evidence_source_classes": [
     "EMS_APPLICATION_EVIDENCE",
```

## Candidate profile

The block below is the candidate's exact bytes: its text plus one LF equals the file 67-06 writes to
`docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` if, and only if, CP2 approves the digest above.
It was copied from the build output, never retyped. `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`
stays byte-unchanged (8107 bytes, `347364b8...`).

#### EXACT profile

```json
{
  "approval": {
    "approval_kind": "DEVELOPER_RULING_RECORD",
    "approved_on": "2026-09-19",
    "ruling_record": {
      "commit": "3c8e899f0cc489028e50396e6c0dd38f7355289a",
      "path": ".planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md"
    }
  },
  "controls": [
    {
      "collector_id": "hayes.collector.ems_ctrl_009",
      "control_id": "EMS-CTRL-009",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_009",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_010",
      "control_id": "EMS-CTRL-010",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_010",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_011",
      "control_id": "EMS-CTRL-011",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_011",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_012",
      "control_id": "EMS-CTRL-012",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_012",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_013",
      "control_id": "EMS-CTRL-013",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_013",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_014",
      "control_id": "EMS-CTRL-014",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_014",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_015",
      "control_id": "EMS-CTRL-015",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_015",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_017",
      "control_id": "EMS-CTRL-017",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_017",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_018",
      "control_id": "EMS-CTRL-018",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_018",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_019",
      "control_id": "EMS-CTRL-019",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_019",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_020",
      "control_id": "EMS-CTRL-020",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_020",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_021",
      "control_id": "EMS-CTRL-021",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_021",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_022",
      "control_id": "EMS-CTRL-022",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_022",
      "evidence_source_classes": [
        "EMS_PLATFORM_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_030",
      "control_id": "EMS-CTRL-030",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_030",
      "evidence_source_classes": [
        "EMS_SERVICE_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_033",
      "control_id": "EMS-CTRL-033",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_033",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_039",
      "control_id": "EMS-CTRL-039",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_039",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_042",
      "control_id": "EMS-CTRL-042",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_042",
      "evidence_source_classes": [
        "EMS_PLATFORM_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_052",
      "control_id": "EMS-CTRL-052",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_052",
      "evidence_source_classes": [
        "EMS_ORGANIZATIONAL_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_062",
      "control_id": "EMS-CTRL-062",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_062",
      "evidence_source_classes": [
        "EMS_APPLICATION_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_075",
      "control_id": "EMS-CTRL-075",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_075",
      "evidence_source_classes": [
        "EMS_EMS_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    },
    {
      "collector_id": "hayes.collector.ems_ctrl_079",
      "control_id": "EMS-CTRL-079",
      "control_version": "1.0.0",
      "evaluator_id": "hayes.evaluator.ems_ctrl_079",
      "evidence_source_classes": [
        "EMS_REPOSITORY_EVIDENCE"
      ],
      "human_review_triggers": [],
      "when_authority_absent": "UNSUPPORTED"
    }
  ],
  "ems_pin": {
    "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d"
  },
  "evidence_source_classes": [
    "EMS_APPLICATION_EVIDENCE",
    "EMS_EMS_EVIDENCE",
    "EMS_ORGANIZATIONAL_EVIDENCE",
    "EMS_PLATFORM_EVIDENCE",
    "EMS_REPOSITORY_EVIDENCE",
    "EMS_SERVICE_EVIDENCE"
  ],
  "profile_id": "PROFILE-demo1a-supported-controls",
  "profile_kind": "DEMO1A_SUPPORTED_CONTROL_PROFILE",
  "profile_version": "1.0.0",
  "schema_version": "1.0.0"
}
```

## Record skeleton (unruled; for the orchestrator to fill)

The orchestrator alone writes `67-CHECKPOINT-2-DIGEST.md` (UTF-8, LF) in the 67-03-PLAN.md § Record form.
The skeleton below is indented by four spaces so that this packet holds exactly one CP2 section and one
digest-shown line; remove the four-space indent from every line when writing the record. The question,
options and digest-shown lines must stay byte-for-byte equal to the packet's lines above. Fill `<date>`,
`<C67-P2 hash>`, the selected label (in double quotes, exactly as offered) and the free-text notes
(verbatim, or `none`).

```text
    # Phase 67 -- checkpoint 2 record (profile digest approval)

    **Source.** The developer's selection in the orchestrator's own AskUserQuestion during /gsd-execute-phase 67 (plan 67-05, Task 1), <date>. Packet: .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP2-PACKET.md at commit <C67-P2 hash>. Options are agent-prepared; (Recommended) marks the orchestrator's recommendation.

    ## CP2 -- profile digest approval

    **Question (verbatim):** "CP2 -- approve the 2.0.3 profile digest (D67-01, DPIN-02). The candidate docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json is the DEMO-1A profile with only ems_pin.ems_commit changed, 62a8955dc28d9458cd1167fad314926e057c31fc -> 1544dc19ba235d732c832d1651895550ed5a265d; its approval block is the DEMO-1A block unchanged (R67-05). 8107 bytes, raw sha256 = canonical document_sha256 = 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c. The diff shown has one changed line. Approving makes 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c the run service's APPROVED_PROFILE_DIGEST and lets the re-pin and the regeneration start. Options are agent-prepared. Approve or reject?"

    **Options offered, in order:** `Approve the digest (Recommended)`; `Reject the digest`.

    **Digest shown:** `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`

    **Selected (verbatim):** Not ruled.

    **Free-text notes (verbatim):** Not ruled.
```
