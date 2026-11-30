# Phase 67 -- DOUT-01 per-file output packet (67-10 Task 1; agent-prepared, not a ruling)

Prepared by the 67-10 executor for the D67-02 output checkpoint (67-10 Task 2). The orchestrator asks each question below in its own AskUserQuestion, in packet order, in batches of up to four, exactly as written, and stops asking on the first `Stop`. Nothing here rules, and no option marked (Recommended) is a selection. The record is `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-RULINGS.md`, written and committed by the orchestrator alone.

## Provenance

- Edits table: `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-EDITS.json`, 19839 B, sha256 `94fffa161cf6f230dff46bf82bdd0ab62be7f6888cb8c2f4f9c9848d6eab7e43`, written only by `./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <SCRATCH>/67-10-work --emit67`, run twice; the two emits are byte-identical (EMITS_SAME). No value in it is typed.
- START_COMMIT_67 `47de79251a061e1d98b2b797a1247b1843721f37`. Harness: C67-G2 `5eeb4bdc97671ebb4dfa792db8793cef50841512` and its X67-11 follow-up C67-G2b `17984620d323b8627262bcfa9914049e59733714`. C67-P (the commit since which the listed nodes are red) `321e9d0a4f41c13f6c511d1816d547e8911dfdf1`.
- Each diff is the START_COMMIT_67 bytes against those bytes with the question's edits applied by the harness's own `apply_edits` (for X02, the whole file: the harness `--out` bytes, sha256-checked against the table's `new_sha256`); rendered with `difflib.unified_diff`, 2 lines of context.
- Generation-1 site values equal 67-PREREG-2.md § Site values with the approved digest (PREREG2_VALUES_SAME, 20 changed of 49; W02 new 7374 B `6a9c2aa3`; W01 unchanged). The X67-11 site (`tests/test_run_service_store_sealed.py` `CLEAN_MANIFEST_LENGTH` 1513 -> 1516, X17) is not pre-registered in 67-PREREG-2.md and is reported separately: PREREG2_VALUES_SAME covers the pre-registered sites only.
- Node lists: the 67-PREREG-2.md `cause=DERIVED` nodes of the question's file, plus the DERIVED nodes elsewhere whose test function reaches a changed definition of the file by a static name-reference closure over `tests/test_run_service_*.py` and `tests/run_service_*.py` at HEAD (module-level and function-local imports, `module.attr`, own top-level names). This closure is code inspection, not a measurement; whether each node turns green is measured only after 67-11 applies. The X67-07 node `tests/test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing` (not in 67-PREREG-2.md) is listed under the file whose value heals it, `tests/test_run_service_resume.py` (`RUN_ID`), per X67-07. A node can appear under more than one file; Coupling names, for each question, the other files whose nodes need this file too.
- Checkpoint-1 assumption (R67-02): `67-CHECKPOINT-1-FILE-CHOICE.md` selected "New profile file (Recommended)".
- Every 67-PREREG-2.md DERIVED node is listed under at least one question.

## Decisions in force (verbatim)

From 67-CONTEXT.md:

- **D67-02 -- Output rulings at their own, later checkpoint.** After the digest is approved and the regen script has
  run, a separate blocking `checkpoint:human-verify` shows every regenerated output's before/after diff, one ruling
  per file (mirrors Phase 64's WOUT checkpoint). [Selected: "Separate, after digest (Recommended)"]
- **D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that
  file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan.
  Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]

From 67-PLAN-RULINGS.md (selected, verbatim):

- R67-06: "Generation 2 in same file (Recommended)"
- R67-07: "State it at the checkpoint (Recommended)"
- R67-08: "3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"

From 67-EXECUTE-RULINGS.md (selected, verbatim):

- X67-07: "DERIVED by import (Recommended)" -- "Class it DERIVED, the resume-import family under X67-04. Record that the pre-registration missed it, and have 67-08's regeneration heal it like the other resume nodes."
- X67-11: "Add a site before 67-10 (Recommended)" -- "A follow-up harness-only commit adds one STORE_SEALED CLEAN_MANIFEST_LENGTH site, with _p67_manifest_sha_1 also returning the manifest length it measures. Same permitted paths, same rules, re-run harness, judge and delta checks. Disclosed as a pre-registration miss (RESEARCH § 5.4). Then 67-10 emits with it included."

## Call plan

13 questions, in this order: X02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, X03 `tests/test_run_service_entry.py`, X04 `tests/test_run_service_replay.py`, X05 `tests/test_run_service_resume.py`, X07 `tests/test_run_service_crash_matrix.py`, X08 `tests/test_run_service_retained_seal.py`, X09 `tests/test_run_service_command.py`, X12 `tests/test_run_service_duplicate.py`, X13 `tests/test_run_service_ledger.py`, X15 `tests/test_run_service_identity.py`, X16 `tests/test_run_service_single_use.py`, X17 `tests/test_run_service_store_sealed.py`, X18 `tests/test_run_service_terminal.py`. Batches of up to four in packet order; the first `Stop` ends the asking. Every question has the same three options; a `Keep old` or `Stop` selection halts the phase under D67-03 (the harness's `halt_reasons_67` names it).

## X02 -- docs/run_service/TERMINAL_RECORD_GOLDEN.json

**Header (AskUserQuestion):** `X02`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X02 BEGIN -->
X02, docs/run_service/TERMINAL_RECORD_GOLDEN.json (packet section X02; DOUT-01, D67-07): 1 site(s) change (whole file), 7374 B sha256 06fbadbd -> 7374 B sha256 6a9c2aa3; it turns green 2 node(s) listed below, red since C67-P. Coupling: tests/test_run_service_replay.py (X04). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X02 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X02 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 7374 B, sha256 `06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd`.
- After: 7374 B, sha256 `6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Whole file: the harness `--out` regeneration's bytes (table `whole` entry).
- Changed definitions the node closure starts from: `test_run_service_replay.TERMINAL_GOLDEN_PATH`
- Diff sha256: `25a46dc463a85b0254ebfdfa7f90b311cef9f95a1e2aff247bfeb298ea3f30f9`.

```diff
--- a/docs/run_service/TERMINAL_RECORD_GOLDEN.json (START_COMMIT_67 47de79251a)
+++ b/docs/run_service/TERMINAL_RECORD_GOLDEN.json (regenerated, 67-WOUT-EDITS.json X02)
@@ -198,10 +198,10 @@
     "This run's authorization is recorded as consumed only by this run's CONSUMED event; no consumed-authorization ledger exists before Phase 44, so a different request naming the same authorization is not refused as already consumed."
   ],
-  "manifest_sha256": "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57",
+  "manifest_sha256": "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f",
   "package_sha256": "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
   "reason_code": null,
   "record_kind": "RUN_SERVICE_TERMINAL_RECORD",
-  "request_digest": "fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09",
-  "run_id": "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09",
+  "request_digest": "5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3",
+  "run_id": "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3",
   "schema_version": "1",
   "sealed_at_utc": "2026-10-17T12:00:00Z",
```

Nodes it turns green (2):

- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte` (reads this file's values, DERIVED)
- `tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent` (reads this file's values, DERIVED)

## X03 -- tests/test_run_service_entry.py

**Header (AskUserQuestion):** `X03`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X03 BEGIN -->
X03, tests/test_run_service_entry.py (packet section X03; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 66080 B sha256 32dbf88d -> 66080 B sha256 dee2d169; it turns green 4 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X03 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X03 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 4 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 66080 B, sha256 `32dbf88dead948fe57eab61a5bcc266caa4e41c12947006da6a4cc2ee5f485e3`.
- After: 66080 B, sha256 `dee2d1694ce7a05372262ddbb5de918957d7266d69d5b5b0093bfd8bb06547b6`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (1), from the table:
  - :66 terminal_sha256 -- generation 1, E63 :66
- Changed definitions the node closure starts from: `test_run_service_entry.TERMINAL_SHA256`
- Diff sha256: `62bdf9752f51f9be4169360d5f661536ea87e7ce267367812a623e9dfe6f0904`.

```diff
--- a/tests/test_run_service_entry.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_entry.py (regenerated, 67-WOUT-EDITS.json X03)
@@ -64,5 +64,5 @@
     "FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
 )
-TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
 TERMINAL_LENGTH: Final[int] = 7374
 SEALED_EVENT_NAMES: Final[list[str]] = [
```

Nodes it turns green (4):

- `tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows` (this file, DERIVED)
- `tests/test_run_service_entry.py::test_a_second_seal_is_refused` (this file, DERIVED)
- `tests/test_run_service_entry.py::test_the_bound_file_recheck_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing` (this file, DERIVED)

## X04 -- tests/test_run_service_replay.py

**Header (AskUserQuestion):** `X04`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X04 BEGIN -->
X04, tests/test_run_service_replay.py (packet section X04; DOUT-01, D67-07): 3 site(s) change (terminal_sha256 1, manifest_sha 1, run_id 1), 39787 B sha256 c109c6f7 -> 39787 B sha256 c73b5295; it turns green 5 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X04 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X04 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 5 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 39787 B, sha256 `c109c6f767bc269946a95d222b51677728dbc34450f8e8bea7d0bdb09c1bc7d9`.
- After: 39787 B, sha256 `c73b5295fe44ca043eba70a875b09b016daf9c7a926fb16b576e1731d7668465`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (3), from the table:
  - :62 terminal_sha256 -- generation 1, E63 :62
  - :63 manifest_sha -- DERIVED_67 `MANIFEST_SHA256` (p67_manifest_sha_1)
  - :65 run_id -- DERIVED_67 `RUN_ID` (p67_run_id_1)
- Changed definitions the node closure starts from: `test_run_service_replay.MANIFEST_SHA256`, `test_run_service_replay.RUN_ID`, `test_run_service_replay.TERMINAL_SHA256`
- Diff sha256: `a6bd27f3d2e92ce1a838ee85a6058565543b649b1760237a21999240b313703b`.

```diff
--- a/tests/test_run_service_replay.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_replay.py (regenerated, 67-WOUT-EDITS.json X04)
@@ -60,8 +60,8 @@
 SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_terminal_record.schema.json"
 TERMINAL_LENGTH: Final[int] = 7374
-TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
-MANIFEST_SHA256: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
+TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
+MANIFEST_SHA256: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
 PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
-RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
 CODE_NAMES: Final[tuple[str, ...]] = (
     "REPLAY_RECORDS_UNREADABLE",
```

Nodes it turns green (5):

- `tests/test_run_service_replay.py::test_a_drift_blocked_run_replays_from_its_stored_record` (this file, DERIVED)
- `tests/test_run_service_replay.py::test_a_resume_authorization_blocked_run_replays_from_its_stored_record` (this file, DERIVED)
- `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte` (this file, DERIVED)
- `tests/test_run_service_replay.py::test_an_interrupted_failed_run_replays_from_its_stored_record` (this file, DERIVED)
- `tests/test_run_service_replay.py::test_the_terminal_golden_is_independently_consistent` (this file, DERIVED)

## X05 -- tests/test_run_service_resume.py

**Header (AskUserQuestion):** `X05`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X05 BEGIN -->
X05, tests/test_run_service_resume.py (packet section X05; DOUT-01, D67-07): 2 site(s) change (run_id 1, terminal_sha256 1), 83616 B sha256 63211241 -> 83616 B sha256 f5233ae4; it turns green 65 node(s) listed below, red since C67-P. Coupling: tests/test_run_service_applicability_pin.py (no question); tests/test_run_service_retained_gaps.py (X06, no question). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X05 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X05 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 65 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 83616 B, sha256 `63211241b6a1680151196232d399aa0dd50498e8be650bc5a441679b54013f13`.
- After: 83616 B, sha256 `f5233ae4d5dfdbcc6d2f1d68a33dcfd7586ed26d7b61c69a3446027de16bc070`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (2), from the table:
  - :79 run_id -- DERIVED_67 `RUN_ID` (p67_run_id_1)
  - :82 terminal_sha256 -- generation 1, E63 :82
- Changed definitions the node closure starts from: `test_run_service_resume.RUN_ID`, `test_run_service_resume.TERMINAL_SHA256`
- Diff sha256: `8f6c562eeb58148d0f3faff102c0717391c408a6e4a2c7989cc5d3563771e98e`.

```diff
--- a/tests/test_run_service_resume.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_resume.py (regenerated, 67-WOUT-EDITS.json X05)
@@ -77,8 +77,8 @@
 LATER: Final[str] = "2026-10-17T12:00:07Z"
 LATER_STILL: Final[str] = "2026-10-17T12:00:09Z"
-RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
 OTHER_RUN_ID: Final[str] = "SVC-" + "0" * 64
 AUTHORIZATION_ID: Final[str] = VALID_REQUEST["run_authorization_id"]
-TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
 PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 OTHER_PACKAGE_BYTES: Final[bytes] = chain.record_bytes({"planted": "other canonical bytes"})
```

Nodes it turns green (65):

- `tests/test_run_service_resume.py::test_a_blocked_resume_is_final_and_its_duplicate_returns_30` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_durable_package_is_verified_by_rebuilding_and_sealed` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_ledger_record_with_another_manifest_digest_is_not_intact` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_recovery_store_refusal_is_exit_33_and_left_for_the_next_invocation` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_run_whose_authorization_another_run_spent_seals_blocked_at_resume` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_terminal_record_beside_an_unmatched_package_is_refused_not_finished` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_a_terminal_record_without_its_final_event_is_finished` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_an_inconsistent_terminal_record_is_refused_not_finished` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_an_uncoded_rebuild_error_is_sealed_not_raised` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_finishable_equals_the_post_append_seal_intact` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_after_consumption_seals_failed_interrupted_without_acquiring` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_appends_then_compares_then_rechecks_the_authorization` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_continues_an_unconsumed_run_to_its_seal` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_raises_the_same_caller_errors_before_writing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_rechecks_the_authorization_at_the_resume_instant` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[authorization_record_sha256]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[commit_sha]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[control_ids]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[ems_authority_pin]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[fixture_corpus_sha256]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[hayes_code_commit]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[profile_document_sha256]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[request_digest]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[request_record_sha256]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding[target_repository]` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_drift_check_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_race_loser_seal_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_rebuild_error_guard_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_resume_authorization_check_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_the_verify_input_binding_check_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_verify_over_a_bound_rebuild_that_differs_still_seals_failed` (this file, DERIVED)
- `tests/test_run_service_resume.py::test_verify_over_unbound_applicability_records_still_seals_failed` (this file, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_a_dict_subclass_with_an_overridden_get_is_refused_through_run` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_a_str_subclass_citation_is_refused_through_run` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_field]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_key]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_record_key]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_stamp]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[liar_value]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_get]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[lying_list]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[ne_dict]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[raising_eq_stamp]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_each_exact_type_plant_is_refused_through_run[values_override]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_resume_over_miscited_applicability_records_is_blocked_not_bound` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[broad_except]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citation0_type]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[citations_type]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[field_str]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[key_str]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_key_str]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[record_pair]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[records_type]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[stamp_str]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_exact_type_check_is_load_bearing[value_str]` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_the_verify_applicability_binding_check_is_load_bearing` (reads this file's values, DERIVED)
- `tests/test_run_service_applicability_pin.py::test_verify_over_miscited_applicability_records_seals_failed_interrupted` (reads this file's values, DERIVED)
- `tests/test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing` (X67-07: DERIVED by import of `_assert_interrupted`; not in 67-PREREG-2.md)

## X07 -- tests/test_run_service_crash_matrix.py

**Header (AskUserQuestion):** `X07`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X07 BEGIN -->
X07, tests/test_run_service_crash_matrix.py (packet section X07; DOUT-01, D67-07): 49 site(s) change (run_id 1, terminal_sha256 12, crash_digest 36), 420671 B sha256 3b472071 -> 420671 B sha256 d4f7bdc7; it turns green 581 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X07 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X07 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 581 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 420671 B, sha256 `3b472071a99952a59b870e85c5af1eb9945f3bb36f5e3a6ee0bb814acf991d28`.
- After: 420671 B, sha256 `d4f7bdc7fd15236bc3c54f0c284b972ec77913dde4ba2948b730ac6ab5bbfa83`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (49), from the table:
  - :52 run_id -- DERIVED_67 `BASELINE_RUN_ID` (p67_run_id_1)
  - :456 terminal_sha256 -- generation 1, E63 :456
  - :1567 terminal_sha256 -- generation 1, E63 :1567
  - :1571 terminal_sha256 -- generation 1, E63 :1571
  - :1935 crash_digest -- DERIVED_67 `SEAL_ENVELOPES` (p67_crash_digest_1)
  - :1943 crash_digest -- DERIVED_67 `SEAL_ENVELOPES` (p67_crash_digest_2)
  - :1951 crash_digest -- DERIVED_67 `SEAL_ENVELOPES` (p67_crash_digest_3)
  - :1959 crash_digest -- DERIVED_67 `SEAL_ENVELOPES` (p67_crash_digest_4)
  - :1967 terminal_sha256 -- generation 1, E63 :1967
  - :1975 crash_digest -- DERIVED_67 `SEAL_RESEALED_SHA256` (p67_crash_digest_5)
  - :1976 crash_digest -- DERIVED_67 `SEAL_RESEALED_SHA256` (p67_crash_digest_6)
  - :1977 crash_digest -- DERIVED_67 `SEAL_RESEALED_SHA256` (p67_crash_digest_7)
  - :1978 crash_digest -- DERIVED_67 `SEAL_RESEALED_SHA256` (p67_crash_digest_3)
  - :2758 crash_digest -- DERIVED_67 `FRESH_FAILED_ENVELOPES` (p67_crash_digest_8)
  - :2766 crash_digest -- DERIVED_67 `FRESH_FAILED_ENVELOPES` (p67_crash_digest_9)
  - :2774 crash_digest -- DERIVED_67 `FRESH_FAILED_ENVELOPES` (p67_crash_digest_8)
  - :2782 crash_digest -- DERIVED_67 `FRESH_FAILED_ENVELOPES` (p67_crash_digest_10)
  - :2790 crash_digest -- DERIVED_67 `FRESH_FAILED_ENVELOPES` (p67_crash_digest_11)
  - :2797 crash_digest -- DERIVED_67 `FRESH_FAILED_RESEALED_SHA256` (p67_crash_digest_12)
  - :2798 crash_digest -- DERIVED_67 `FRESH_FAILED_RESEALED_SHA256` (p67_crash_digest_13)
  - :2799 crash_digest -- DERIVED_67 `FRESH_FAILED_RESEALED_SHA256` (p67_crash_digest_12)
  - :2800 crash_digest -- DERIVED_67 `FRESH_FAILED_RESEALED_SHA256` (p67_crash_digest_12)
  - :2801 crash_digest -- DERIVED_67 `FRESH_FAILED_RESEALED_SHA256` (p67_crash_digest_12)
  - :3436 crash_digest -- DERIVED_67 `CROSSTALK_TERMINAL_SHA256` (p67_crash_digest_3)
  - :3895 crash_digest -- DERIVED_67 `EXTRA_SEAL_ENVELOPES` (p67_crash_digest_12)
  - :3903 terminal_sha256 -- generation 1, E63 :3891
  - :3911 crash_digest -- DERIVED_67 `EXTRA_SEAL_ENVELOPES` (p67_crash_digest_1)
  - :3919 crash_digest -- DERIVED_67 `EXTRA_SEAL_ENVELOPES` (p67_crash_digest_11)
  - :3971 terminal_sha256 -- generation 1, E63 :3959
  - :3977 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_12)
  - :3983 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_12)
  - :3998 terminal_sha256 -- generation 1, E63 :3986
  - :4004 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_14)
  - :4010 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_14)
  - :4016 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_14)
  - :4022 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_14)
  - :4028 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_15)
  - :4034 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_15)
  - :4040 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_16)
  - :4046 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_16)
  - :4052 terminal_sha256 -- generation 1, E63 :4040
  - :4058 terminal_sha256 -- generation 1, E63 :4046
  - :4064 terminal_sha256 -- generation 1, E63 :4052
  - :4070 terminal_sha256 -- generation 1, E63 :4058
  - :4076 terminal_sha256 -- generation 1, E63 :4064
  - :4082 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_1)
  - :4088 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_1)
  - :4094 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_11)
  - :4100 crash_digest -- DERIVED_67 `EXTRA_SEAL_NEXT` (p67_crash_digest_11)
- Changed definitions the node closure starts from: `test_run_service_crash_matrix.BASELINE_RUN_ID`, `test_run_service_crash_matrix.CROSSTALK_TERMINAL_SHA256`, `test_run_service_crash_matrix.EXTRA_SEAL_ENVELOPES`, `test_run_service_crash_matrix.EXTRA_SEAL_NEXT`, `test_run_service_crash_matrix.FRESH_FAILED_ENVELOPES`, `test_run_service_crash_matrix.FRESH_FAILED_RESEALED_SHA256`, `test_run_service_crash_matrix.SEAL_ENVELOPES`, `test_run_service_crash_matrix.SEAL_RESEALED_SHA256`, `test_run_service_crash_matrix.TERMINAL_SHA256`, `test_run_service_crash_matrix.VERIFY_RESEALED_SHA256`, `test_run_service_crash_matrix.VERIFY_TERMINAL_SHA256`
- Diff sha256: `edccb6ea51903e8f5162f3fa7c1de2690dfc046dcba31dcb6624e6fd6f690b94`.

```diff
--- a/tests/test_run_service_crash_matrix.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_crash_matrix.py (regenerated, 67-WOUT-EDITS.json X07)
@@ -50,5 +50,5 @@
 from hayes_verify import run_service_retained as retained
 
-BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+BASELINE_RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
 SIDES: Final[tuple[str, str]] = ("before", "after")
 # The real publish, taken before any test rebinds the seam.
@@ -454,5 +454,5 @@
 NEXT_NOW: Final[str] = "2026-10-17T12:00:07Z"
 AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
-TERMINAL_SHA256: Final[str] = "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+TERMINAL_SHA256: Final[str] = "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
 REFUSED_REQUEST: Final[int] = 42
 # Row 10 is the first crash after the ledger record is durable (the after side of publish 5,
@@ -1565,9 +1565,9 @@
 EXPECTED_VERIFY_BOUNDARIES: Final[list[str]] = ["terminal.json", "0007-SEALED.json"]
 VERIFY_TERMINAL_SHA256: Final[str] = (
-    "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6"
+    "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96"
 )
 # Row 41's third invocation seals afresh at `THIRD_NOW`.
 VERIFY_RESEALED_SHA256: Final[str] = (
-    "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173"
+    "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6"
 )
 VERIFY_PACKAGE_SHA256: Final[str] = (
@@ -1933,5 +1933,5 @@
         30,
         None,
-        "30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d",
+        "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
         None,
     ),
@@ -1941,5 +1941,5 @@
         30,
         "SVC_AUTHORIZATION_EXPIRED",
-        "a0a8c3eb5e712e5c83781f2bffcd8d58de1e3cbe238e726af8ae72b52beae806",
+        "66960f4fe219f54194831cf60eba220ed1bb37f219c9f6063e949cb2397d2c3f",
         None,
     ),
@@ -1949,5 +1949,5 @@
         30,
         "SVC_AUTHORIZATION_ALREADY_CONSUMED",
-        "f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26",
+        "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8",
         None,
     ),
@@ -1957,5 +1957,5 @@
         30,
         "SVC_AUTHORIZATION_ALREADY_CONSUMED",
-        "df220a9b2612c93f453b67a667886f5f7aa13e736e577b42ded97c79aa854d9b",
+        "9d43d7104b8a1fbff5735bd935f6d2ac0e7e4537cec58745f1607ef24c1dbc31",
         None,
     ),
@@ -1965,5 +1965,5 @@
         0,
         None,
-        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd",
+        "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
     ),
@@ -1973,8 +1973,8 @@
 # SEAL_BLOCKED_SPENT record at the same instant.
 SEAL_RESEALED_SHA256: Final[dict[str, str]] = {
-    "input": "58e289fa9478f84a2463457a8a5d2f6c5aef91ba711f6265d02cc21947f06b97",
-    "resume_auth": "3648a05a30c75e34b92812bf2f75b3c847abd86440831b81ba6ba6fd17991633",
-    "spent": "127afc8e989436a321b221656ab4c06fb86d3a96238a357d55c8591715da2973",
-    "race": "f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26",
+    "input": "a5b1ccd369a72363e4fd355fd512300b884da406e28a4761c3044b3723d75fab",
+    "resume_auth": "7dd6ca3f6866027c4c97b5b2925db8f5791e5e9969a8a5c7eac096aeb24b7afe",
+    "spent": "88d882b45791e3668d0ec983e5eaa9dc4b37d663a34fb5fb7f4f7d037041e324",
+    "race": "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8",
 }
 # Row: the next invocation's publishes, in order.
@@ -2756,5 +2756,5 @@
         31,
         None,
-        "564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c",
+        "fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595",
         None,
     ),
@@ -2764,5 +2764,5 @@
         31,
         "FIXTURE_MANIFEST_UNUSABLE",
-        "7d19b6e82a2a92190aaed61d238e99aa6e73f1494098081b6133a47a895c4540",
+        "4521ba7eb1b15c5bacd740afa60be89bb5c8f8acc27bcf4c54bcc236b1d6b82c",
         None,
     ),
@@ -2772,5 +2772,5 @@
         31,
         None,
-        "564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c",
+        "fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595",
         None,
     ),
@@ -2780,5 +2780,5 @@
         31,
         "STORE_WRITE_FAILED",
-        "415c3394bc5e4bb547e0b50cff2c77c611df325488a6a0120443a7827dd3c475",
+        "7e34ed5a35f18c7167a5ed81992559cfee3304154840edace410f08d910208bf",
         None,
     ),
@@ -2788,5 +2788,5 @@
         31,
         None,
-        "cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df",
+        "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
         None,
     ),
@@ -2795,9 +2795,9 @@
 # seals SEAL_FAILED_INTERRUPTED afresh at the second instant.
 FRESH_FAILED_RESEALED_SHA256: Final[dict[str, str]] = {
-    "assembly_changed": "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
-    "assembly_refused": "1f660d6a705c0b3ed69b4fba38b5e5b2270057fae7be01d216688d9e990c40d2",
-    "bound_changed": "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
-    "package_refused": "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
-    "raised": "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
+    "assembly_changed": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
+    "assembly_refused": "4f2509a4a98d5141426c925bc4dda6197741be1def3e5c334e682b2242493662",
+    "bound_changed": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
+    "package_refused": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
+    "raised": "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
 }
 # Row: the next invocation's publishes, in order.
@@ -3434,5 +3434,5 @@
 EXPECTED_CROSSTALK_BOUNDARIES: Final[list[str]] = ["terminal.json", "0004-BLOCKED.json"]
 CROSSTALK_TERMINAL_SHA256: Final[str] = (
-    "f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26"
+    "51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8"
 )
 
@@ -3893,5 +3893,5 @@
         31,
         None,
-        "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
+        "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
         None,
     ),
@@ -3901,5 +3901,5 @@
         0,
         None,
-        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
     ),
@@ -3909,5 +3909,5 @@
         30,
         None,
-        "30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d",
+        "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
         None,
     ),
@@ -3917,5 +3917,5 @@
         31,
         None,
-        "cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df",
+        "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
         None,
     ),
@@ -3969,5 +3969,5 @@
     83: (
         ["terminal.json", "0007-SEALED.json"],
-        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -3975,5 +3975,5 @@
     84: (
         ["0007-FAILED.json"],
-        "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
+        "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -3981,5 +3981,5 @@
     85: (
         ["0007-FAILED.json"],
-        "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12",
+        "67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -3996,5 +3996,5 @@
             "0007-SEALED.json",
         ],
-        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4002,5 +4002,5 @@
     88: (
         ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
-        "fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d",
+        "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4008,5 +4008,5 @@
     89: (
         ["0004-CONSUMED.json", "terminal.json", "0005-FAILED.json"],
-        "fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d",
+        "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4014,5 +4014,5 @@
     90: (
         ["terminal.json", "0005-FAILED.json"],
-        "fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d",
+        "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4020,5 +4020,5 @@
     91: (
         ["terminal.json", "0005-FAILED.json"],
-        "fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d",
+        "fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4026,5 +4026,5 @@
     92: (
         ["terminal.json", "0006-FAILED.json"],
-        "bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e",
+        "93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4032,5 +4032,5 @@
     93: (
         ["terminal.json", "0006-FAILED.json"],
-        "bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e",
+        "93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4038,5 +4038,5 @@
     94: (
         ["terminal.json", "0007-FAILED.json"],
-        "383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567",
+        "7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4044,5 +4044,5 @@
     95: (
         ["terminal.json", "0007-FAILED.json"],
-        "383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567",
+        "7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1",
         None,
         "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
@@ -4050,5 +4050,5 @@
     96: (
         ["terminal.json", "0007-SEALED.json"],
-        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4056,5 +4056,5 @@
     97: (
         ["terminal.json", "0007-SEALED.json"],
-        "7cb22afcd459ed440542fc274b3cd9879bf94b62cff8550cc7afb86012c89173",
+        "f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4062,5 +4062,5 @@
     98: (
         ["0007-SEALED.json"],
-        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4068,5 +4068,5 @@
     99: (
         ["0007-SEALED.json"],
-        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4074,5 +4074,5 @@
     100: (
         [],
-        "d572434050b6cee62e01784e357941d999172cd824527e01acb1af535a8ec1a6",
+        "72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96",
         "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704",
         None,
@@ -4080,5 +4080,5 @@
     101: (
         ["0004-BLOCKED.json"],
-        "30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d",
+        "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
         None,
         "SVC_APPLICABILITY_NOT_BOUND",
@@ -4086,5 +4086,5 @@
     102: (
         [],
-        "30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d",
+        "da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a",
         None,
         "SVC_APPLICABILITY_NOT_BOUND",
@@ -4092,5 +4092,5 @@
     103: (
         ["0007-FAILED.json"],
-        "cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df",
+        "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
         None,
         "SVC_RUN_RAISED_UNEXPECTEDLY",
@@ -4098,5 +4098,5 @@
     104: (
         [],
-        "cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df",
+        "57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499",
         None,
         "SVC_RUN_RAISED_UNEXPECTEDLY",
```

Nodes it turns green (581):

- `tests/test_run_service_crash_matrix.py::test_a_fault_after_the_package_publish_never_seals_raised` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_a_stray_temp_is_ignored_and_never_deleted` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[01-manifest.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[02-manifest.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[03-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[04-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[05-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[06-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[07-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[08-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[09-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[10-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[11-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[12-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[13-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[14-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[15-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[16-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[17-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[18-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[19-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[20-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[21-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows[22-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[01-manifest.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[02-manifest.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[03-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[04-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[05-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[06-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[07-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[08-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[09-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[10-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[11-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[12-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[13-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[14-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[15-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[16-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[17-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[18-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[19-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[20-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[21-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_enumeration_and_the_case_tree_checked[22-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[01-manifest.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[02-manifest.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[03-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[04-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[05-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[06-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[07-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[08-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[09-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[10-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[11-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[12-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[13-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[14-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[15-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[16-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[17-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[18-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[19-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[20-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[21-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_invocation_tree_checked[22-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[01-manifest.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[02-manifest.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[03-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[04-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[05-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[06-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[07-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[08-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[09-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[10-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[11-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[12-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[13-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[14-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[15-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[16-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[17-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[18-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[19-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[20-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[21-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_crash_matrix_rows_with_the_next_publishes_pinned[22-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[assembly_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[bound_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[finish]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[input]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[package_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[race]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[raised]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[resume_auth]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged[spent]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[bound_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[package_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[raised]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_moved_run_opened_seal_site_is_load_bearing[resume]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[01-manifest.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[02-manifest.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[03-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[04-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[05-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[06-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[07-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[08-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[09-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[10-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[11-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[12-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[13-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[14-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[15-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[16-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[17-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[18-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[19-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[20-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[21-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_row_dispatches_its_action_and_consumes_at_most_once[22-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[assembly_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[bound_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[finish]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[input]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[package_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[race]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[raised]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[resume_auth]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_each_sited_seal_plant_fires_at_its_own_call_site_only[spent]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_extra_seal_write_boundary_has_two_rows_with_the_tree_checked` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_over_a_restored_case_tree` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_fresh_failed_seal_write_boundary_has_two_rows_with_the_tree_checked` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_recovery_write_boundary_has_two_rows` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_seal_write_boundary_has_two_rows` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_every_verify_seal_write_boundary_has_two_rows` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[100-resume-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[101-finish_blocked-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[102-finish_blocked-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[103-finish_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[104-finish_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[83-verify_failed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[84-verify_failed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[85-verify_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[86-verify_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[87-resume-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[88-resume-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[89-resume-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[90-resume-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[91-resume-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[92-resume-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[93-resume-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[94-resume-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[95-resume-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[96-resume-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[97-resume-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[98-resume-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows[99-resume-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[100-resume-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[101-finish_blocked-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[102-finish_blocked-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[103-finish_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[104-finish_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[83-verify_failed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[84-verify_failed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[85-verify_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[86-verify_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[87-resume-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[88-resume-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[89-resume-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[90-resume-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[91-resume-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[92-resume-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[93-resume-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[94-resume-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[95-resume-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[96-resume-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[97-resume-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[98-resume-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_code_classes_and_read_path_checked[99-resume-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[100-resume-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[103-finish_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[104-finish_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[83-verify_failed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[84-verify_failed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[85-verify_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[86-verify_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[89-resume-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[90-resume-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[91-resume-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[92-resume-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[93-resume-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[94-resume-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[95-resume-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[96-resume-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[97-resume-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[98-resume-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[99-resume-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[100-resume-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[101-finish_blocked-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[102-finish_blocked-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[103-finish_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[104-finish_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[83-verify_failed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[84-verify_failed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[85-verify_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[86-verify_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[87-resume-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[88-resume-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[89-resume-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[90-resume-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[91-resume-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[92-resume-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[93-resume-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[94-resume-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[95-resume-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[96-resume-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[97-resume-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[98-resume-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_state_and_both_invocation_trees_checked[99-resume-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[100-resume-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[101-finish_blocked-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[102-finish_blocked-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[103-finish_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[104-finish_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[83-verify_failed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[84-verify_failed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[85-verify_failed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[86-verify_failed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[87-resume-RSA-PHASE41-TEST-01.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[88-resume-RSA-PHASE41-TEST-01.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[89-resume-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[90-resume-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[91-resume-0005-ACQUIRING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[92-resume-0005-ACQUIRING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[93-resume-0006-EVALUATING.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[94-resume-0006-EVALUATING.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[95-resume-package.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[96-resume-package.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[97-resume-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[98-resume-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_extra_seal_matrix_rows_with_the_tree_checked[99-resume-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_finish_and_verify_paths_publish_only_missing_files` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_matrix_rows[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_over_a_restored_case_tree[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_code_classes_and_read_path_checked[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_enumeration_and_the_case_tree_checked[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_state_and_both_invocation_trees_checked[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[63-assembly_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[64-assembly_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[65-assembly_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[66-assembly_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[67-assembly_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[68-assembly_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[69-assembly_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[70-assembly_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[71-bound_changed-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[72-bound_changed-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[73-bound_changed-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[74-bound_changed-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[75-package_refused-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[76-package_refused-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[77-package_refused-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[78-package_refused-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[79-raised-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[80-raised-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[81-raised-0007-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_fresh_failed_rows_hold_with_the_tree_checked[82-raised-0007-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_no_row_is_exempted_from_the_final_event_check_under_r44_106` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[25-drift-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[26-drift-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[27-drift-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[28-drift-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[29-drift-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[30-drift-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[31-drift-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[32-drift-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[33-drift-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[34-drift-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[35-interrupted-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[36-interrupted-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[37-interrupted-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[38-interrupted-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[39-interrupted-0005-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows[40-interrupted-0005-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[25-drift-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[26-drift-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[27-drift-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[28-drift-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[29-drift-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[30-drift-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[31-drift-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[32-drift-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[33-drift-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[34-drift-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[35-interrupted-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[36-interrupted-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[37-interrupted-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[38-interrupted-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[39-interrupted-0005-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_enumeration_and_the_case_tree_checked[40-interrupted-0005-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[25-drift-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[26-drift-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[27-drift-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[28-drift-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[29-drift-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[30-drift-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[31-drift-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[32-drift-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[33-drift-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[34-drift-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[35-interrupted-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[36-interrupted-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[37-interrupted-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[38-interrupted-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[39-interrupted-0005-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_invocation_tree_checked[40-interrupted-0005-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[25-drift-0001-RECEIVED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[26-drift-0001-RECEIVED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[27-drift-0002-VALIDATED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[28-drift-0002-VALIDATED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[29-drift-0003-AUTHORIZED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[30-drift-0003-AUTHORIZED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[31-drift-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[32-drift-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[33-drift-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[34-drift-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[35-interrupted-0004-CONSUMED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[36-interrupted-0004-CONSUMED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[37-interrupted-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[38-interrupted-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[39-interrupted-0005-FAILED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_recovery_matrix_rows_with_the_next_publishes_pinned[40-interrupted-0005-FAILED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[45-input-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[46-input-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[47-input-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[48-input-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[49-resume_auth-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[50-resume_auth-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[51-resume_auth-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[52-resume_auth-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[53-spent-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[54-spent-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[55-spent-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[56-spent-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[57-race-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[58-race-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[59-race-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[60-race-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[61-finish-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows[62-finish-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[45-input-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[46-input-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[47-input-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[48-input-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[49-resume_auth-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[50-resume_auth-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[51-resume_auth-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[52-resume_auth-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[53-spent-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[54-spent-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[55-spent-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[56-spent-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[57-race-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[58-race-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[59-race-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[60-race-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[61-finish-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_code_classes_and_read_path_checked[62-finish-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[45-input-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[46-input-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[47-input-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[48-input-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[49-resume_auth-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[50-resume_auth-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[51-resume_auth-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[52-resume_auth-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[53-spent-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[54-spent-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[55-spent-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[56-spent-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[57-race-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[58-race-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[59-race-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[60-race-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[61-finish-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_enumeration_and_the_case_tree_checked[62-finish-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[45-input-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[46-input-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[47-input-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[48-input-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[49-resume_auth-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[50-resume_auth-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[51-resume_auth-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[52-resume_auth-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[53-spent-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[54-spent-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[55-spent-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[56-spent-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[57-race-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[58-race-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[59-race-0004-BLOCKED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[60-race-0004-BLOCKED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[61-finish-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_seal_matrix_rows_with_the_next_invocation_tree_checked[62-finish-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_consumption_check_fires_on_a_real_second_consumed_event` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_crash_seam_leaves_only_a_temporary_on_the_before_side` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_dispatch_record_fires_on_a_misrouted_action` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_blocked]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish_failed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_extra_seal_completeness_check_fires_when_the_seal_gains_a_publish[verify_failed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[assembly_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[bound_changed]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[package_refused]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_fresh_failed_completeness_check_fires_when_the_seal_gains_a_publish[raised]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[10]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[1]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[21]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[25]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[26]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[2]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[35]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_phantom_keyed_on_the_residue[36]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[10]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[1]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[21]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[25]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[26]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[2]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[35]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_next_publishes_pin_fires_on_a_residue_keyed_phantom[36]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_pre_ledger_acquisition_exemption_is_row_87_only` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_recovery_completeness_check_fires_when_a_publish_is_added` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_check_fires_on_a_planted_divergence` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[10]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[1]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[21]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[25]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[26]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[2]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[35]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_row_checks_alone_stay_blind_to_the_residue_keyed_phantom[36]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[finish]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[input]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[race]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[resume_auth]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_seal_completeness_check_fires_when_the_seal_gains_a_publish[spent]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_spent_plant_key_matches_the_resume_authorization_site_and_the_sited_plant_does_not` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_load_bearing` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_stray_package_finish_is_narrow_under_r44_106` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[41-verify-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[42-verify-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[43-verify-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows[44-verify-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[41-verify-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[42-verify-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[43-verify-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_code_classes_and_read_path_checked[44-verify-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[41-verify-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[42-verify-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[43-verify-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_enumeration_and_the_case_tree_checked[44-verify-0007-SEALED.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[41-verify-terminal.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[42-verify-terminal.json-after]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[43-verify-0007-SEALED.json-before]` (this file, DERIVED)
- `tests/test_run_service_crash_matrix.py::test_verify_matrix_rows_with_the_next_invocation_tree_checked[44-verify-0007-SEALED.json-after]` (this file, DERIVED)

## X08 -- tests/test_run_service_retained_seal.py

**Header (AskUserQuestion):** `X08`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X08 BEGIN -->
X08, tests/test_run_service_retained_seal.py (packet section X08; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 13426 B sha256 4c57f40f -> 13426 B sha256 4da7094a; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X08 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X08 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 13426 B, sha256 `4c57f40fa2ce6bb530d1580d1840c95daa1e46a8b1ceef2dcf05caa592a668db`.
- After: 13426 B, sha256 `4da7094aca19d781fce6385e158a4cfec7481e933e98697d81abe5e3fc91384f`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (1), from the table:
  - :58 terminal_sha256 -- generation 1, E63 :58
- Changed definitions the node closure starts from: `test_run_service_retained_seal.FIXTURE_ONLY_TERMINAL_SHA256`
- Diff sha256: `86a4861bca076bd39b7f2617e34b6b0b0c1243b845de1b53d59bb759716f0dfb`.

```diff
--- a/tests/test_run_service_retained_seal.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_retained_seal.py (regenerated, 67-WOUT-EDITS.json X08)
@@ -56,5 +56,5 @@
 BASE_PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
 FIXTURE_ONLY_TERMINAL_SHA256: Final[str] = (
-    "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+    "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
 )
 ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"
```

Nodes it turns green (1):

- `tests/test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged` (this file, DERIVED)

## X09 -- tests/test_run_service_command.py

**Header (AskUserQuestion):** `X09`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X09 BEGIN -->
X09, tests/test_run_service_command.py (packet section X09; DOUT-01, D67-07): 2 site(s) change (terminal_sha256 2), 54312 B sha256 18baa3d3 -> 54312 B sha256 084d90d9; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X09 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X09 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 54312 B, sha256 `18baa3d399322475788cc1d05e5bd05f4338ce45833440c71312320953859d3c`.
- After: 54312 B, sha256 `084d90d9bad3a4d3ff74d2765db8664cd01f6a53afa8ac84484f8173dae27733`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (2), from the table:
  - :527 terminal_sha256 -- generation 1, E63 :527
  - :1226 terminal_sha256 -- generation 1, E63 :1226
- Changed definitions the node closure starts from: `test_run_service_command.test_every_command_outcome_prints_one_json_envelope`, `test_run_service_command.test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing`
- Diff sha256: `255e0e150acdcaa21320ca97379628a8be7ce14a417e0df535bf0116bfea7db2`.

```diff
--- a/tests/test_run_service_command.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_command.py (regenerated, 67-WOUT-EDITS.json X09)
@@ -525,5 +525,5 @@
         if case_name == "sealed":
             assert envelope["terminal_record_sha256"] == (
-                "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+                "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
             )
             assert envelope["package_sha256"] == (
@@ -1224,5 +1224,5 @@
     assert (status, err, disarmed["terminal_state"]) == (0, "", "SEALED"), disarmed
     assert disarmed["terminal_record_sha256"] == (
-        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+        "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
     )
     assert disarmed["package_sha256"] == (
```

Nodes it turns green (2):

- `tests/test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope` (this file, DERIVED)
- `tests/test_run_service_command.py::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing` (this file, DERIVED)

## X12 -- tests/test_run_service_duplicate.py

**Header (AskUserQuestion):** `X12`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X12 BEGIN -->
X12, tests/test_run_service_duplicate.py (packet section X12; DOUT-01, D67-07): 1 site(s) change (terminal_sha256 1), 19282 B sha256 4d7751cd -> 19282 B sha256 97ce7139; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X12 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X12 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 19282 B, sha256 `4d7751cdf3cfeb2fce7ee28b6e53fd038e1115790b047a66fd3212cf7eac3cf0`.
- After: 19282 B, sha256 `97ce7139f581affe537d2ec67f559b0a341183e438610c8c3eec4aef6e4a0736`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (1), from the table:
  - :179 terminal_sha256 -- generation 1, E63 :179
- Changed definitions the node closure starts from: `test_run_service_duplicate.test_a_duplicate_of_a_sealed_run_returns_the_existing_record`
- Diff sha256: `2b47ab6b6a31bd640e1b3d32d80894ccb704e8a3be4e31fe3f97788b5501d687`.

```diff
--- a/tests/test_run_service_duplicate.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_duplicate.py (regenerated, 67-WOUT-EDITS.json X12)
@@ -177,5 +177,5 @@
     assert duplicate["terminal_record_sha256"] == hashlib.sha256(terminal_bytes).hexdigest()
     assert duplicate["terminal_record_sha256"] == (
-        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+        "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
     )
     assert duplicate["package_sha256"] == hashlib.sha256(package_bytes).hexdigest()
```

Nodes it turns green (1):

- `tests/test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record` (this file, DERIVED)

## X13 -- tests/test_run_service_ledger.py

**Header (AskUserQuestion):** `X13`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X13 BEGIN -->
X13, tests/test_run_service_ledger.py (packet section X13; DOUT-01, D67-07): 3 site(s) change (run_id 1, manifest_sha 1, terminal_sha256 1), 26466 B sha256 1da9edb5 -> 26466 B sha256 47a0841b; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X13 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X13 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 26466 B, sha256 `1da9edb5f23e3664b0f9339180d6de7246bd85b891a95c03c1c16933a5be1d61`.
- After: 26466 B, sha256 `47a0841bc7b4f58f4bfefeb55e3176891e450cab3d68a940ba9182bb33b63650`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (3), from the table:
  - :63 run_id -- DERIVED_67 `RUN_ID` (p67_run_id_1)
  - :65 manifest_sha -- DERIVED_67 `MANIFEST_SHA256` (p67_manifest_sha_1)
  - :496 terminal_sha256 -- generation 1, E63 :496
- Changed definitions the node closure starts from: `test_run_service_ledger.MANIFEST_SHA256`, `test_run_service_ledger.RUN_ID`, `test_run_service_ledger.test_a_run_publishes_its_ledger_record_before_consumed`
- Diff sha256: `fa5a28534b1e5c2076a9c146a3af0a32997e2d0489a24073581b8882d4f7268a`.

```diff
--- a/tests/test_run_service_ledger.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_ledger.py (regenerated, 67-WOUT-EDITS.json X13)
@@ -61,7 +61,7 @@
 
 AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
-RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
 ZERO_RUN_ID: Final[str] = "SVC-" + "0" * 64
-MANIFEST_SHA256: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
+MANIFEST_SHA256: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
 CONSUMED_AT_UTC: Final[str] = "2026-10-17T12:00:00Z"
 LATER_UTC: Final[str] = "2026-10-17T12:00:07Z"
@@ -494,5 +494,5 @@
     assert document["manifest_sha256"] == _sha256(manifest)
     assert envelope["terminal_record_sha256"] == (
-        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+        "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
     )
 
```

Nodes it turns green (1):

- `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed` (this file, DERIVED)

## X15 -- tests/test_run_service_identity.py

**Header (AskUserQuestion):** `X15`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X15 BEGIN -->
X15, tests/test_run_service_identity.py (packet section X15; DOUT-01, D67-07): 5 site(s) change (run_id 4, manifest_sha 1), 10158 B sha256 b526077c -> 10158 B sha256 37af0f34; it turns green 5 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X15 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X15 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 5 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 10158 B, sha256 `b526077c2f59cc4b2aa5c8acbad5847aec1a59817337168ef8488d2acfe0f458`.
- After: 10158 B, sha256 `37af0f34351b05a68fae2cf35693b4a234ae011789f4a5eca614a604009d9ed3`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (5), from the table:
  - :44 run_id -- DERIVED_67 `BASELINE_RUN_ID` (p67_run_id_1)
  - :45 manifest_sha -- DERIVED_67 `MANIFEST_SHA256` (p67_manifest_sha_1)
  - :91 run_id -- DERIVED_67 `test_each_bound_field_changes_the_identity_end_to_end` (p67_run_id_1)
  - :214 run_id -- DERIVED_67 `test_fixture_run_ids_do_not_move_under_the_target_rule` (p67_run_id_1)
  - :217 run_id -- DERIVED_67 `test_fixture_run_ids_do_not_move_under_the_target_rule` (p67_run_id_2)
- Changed definitions the node closure starts from: `test_run_service_identity.BASELINE_RUN_ID`, `test_run_service_identity.MANIFEST_SHA256`, `test_run_service_identity.test_each_bound_field_changes_the_identity_end_to_end`, `test_run_service_identity.test_fixture_run_ids_do_not_move_under_the_target_rule`
- Diff sha256: `e6d631ad4783bd23cd74d26a8ffbe5a2aec1ec4832879af7e1a1b43d9945a733`.

```diff
--- a/tests/test_run_service_identity.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_identity.py (regenerated, 67-WOUT-EDITS.json X15)
@@ -42,6 +42,6 @@
 from hayes_verify import run_service_request as request_contract
 
-BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
-MANIFEST_SHA256: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
+BASELINE_RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
+MANIFEST_SHA256: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
 SECOND_INSTANT: Final[str] = "2026-10-17T12:00:07Z"
 OTHER_COMMIT: Final[str] = "0123456789abcdef0123456789abcdef01234567"
@@ -89,5 +89,5 @@
 def test_each_bound_field_changes_the_identity_end_to_end() -> None:
     baseline = request_contract.run_id_for(copy.deepcopy(VALID_REQUEST))
-    assert baseline == "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+    assert baseline == "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
     changes = {
         ("target_repository",): "https://github.com/oscarmackjr-twg/OtherRepository",
@@ -212,8 +212,8 @@
     second = _changed(("run_authorization_id",), "RSA-PHASE44-TEST-02")
     assert request_contract.run_id_for(copy.deepcopy(VALID_REQUEST)) == (
-        "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+        "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
     )
     assert request_contract.run_id_for(second) == (
-        "SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb"
+        "SVC-db07cf24b37c1be7276ea7ab70cdc3e0e2dc4a9cbabaf7dcd4d6f8a1b3da0280"
     )
 
```

Nodes it turns green (5):

- `tests/test_run_service_identity.py::test_a_planted_volatile_identity_member_is_detected` (this file, DERIVED)
- `tests/test_run_service_identity.py::test_each_bound_field_changes_the_identity_end_to_end` (this file, DERIVED)
- `tests/test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule` (this file, DERIVED)
- `tests/test_run_service_identity.py::test_the_identity_is_the_same_across_two_submissions_at_different_times` (this file, DERIVED)
- `tests/test_run_service_identity.py::test_the_production_identity_is_load_bearing_end_to_end` (this file, DERIVED)

## X16 -- tests/test_run_service_single_use.py

**Header (AskUserQuestion):** `X16`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X16 BEGIN -->
X16, tests/test_run_service_single_use.py (packet section X16; DOUT-01, D67-07): 1 site(s) change (run_id 1), 18206 B sha256 756881f6 -> 18206 B sha256 aca467b9; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X16 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X16 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 18206 B, sha256 `756881f691390c39ea1e2529e3e53e7f11480c23f83d2b2853bf6f0f5b0f1e70`.
- After: 18206 B, sha256 `aca467b9281ea5b8bdd8c2cf488154b35e0f384fe73c3d0b66de4a8f6eb9be6d`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (1), from the table:
  - :53 run_id -- DERIVED_67 `BASELINE_RUN_ID` (p67_run_id_1)
- Changed definitions the node closure starts from: `test_run_service_single_use.BASELINE_RUN_ID`
- Diff sha256: `3ff94fe553d423b56648232668165a575d910aca900fd77ecf6274689d1e42ed`.

```diff
--- a/tests/test_run_service_single_use.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_single_use.py (regenerated, 67-WOUT-EDITS.json X16)
@@ -51,5 +51,5 @@
 from hayes_verify import run_service_request as request_contract
 
-BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
+BASELINE_RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
 OTHER_RUN_ID: Final[str] = "SVC-" + "0" * 64
 EXPIRED_NOW: Final[str] = "2026-11-02T00:00:00Z"
```

Nodes it turns green (2):

- `tests/test_run_service_single_use.py::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request` (this file, DERIVED)
- `tests/test_run_service_single_use.py::test_a_new_authorization_is_a_new_identity` (this file, DERIVED)

## X17 -- tests/test_run_service_store_sealed.py

**Header (AskUserQuestion):** `X17`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X17 BEGIN -->
X17, tests/test_run_service_store_sealed.py (packet section X17; DOUT-01, D67-07): 2 site(s) change (manifest_sha 1, manifest_length 1 (the X67-11 site)), 21542 B sha256 f96cdceb -> 21542 B sha256 6d1ec950; it turns green 2 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X17 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X17 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 2 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 21542 B, sha256 `f96cdceb0ac819d8a504d0a3e4c3ee7748a26dbafd48469f9ea6743c082831ac`.
- After: 21542 B, sha256 `6d1ec950bdea98dfdb34a1e08da2d9372a3636e7d08bc28916726cd5a46c5839`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (2), from the table:
  - :65 manifest_sha -- DERIVED_67 `CLEAN_MANIFEST_SHA256` (p67_manifest_sha_1)
  - :67 manifest_length -- DERIVED_67 `CLEAN_MANIFEST_LENGTH` (p67_manifest_sha_1)
  - The `CLEAN_MANIFEST_LENGTH` edit is the X67-11 site: added by C67-G2b under X67-11, not pre-registered in 67-PREREG-2.md, so PREREG2_VALUES_SAME does not cover it; the table records it as 1513 -> 1516.
- Changed definitions the node closure starts from: `test_run_service_store_sealed.CLEAN_MANIFEST_LENGTH`, `test_run_service_store_sealed.CLEAN_MANIFEST_SHA256`
- Diff sha256: `26c85d25d35db25e441c9e29bdcf48943d5da23365683c30cc10f937dcde2cb7`.

```diff
--- a/tests/test_run_service_store_sealed.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_store_sealed.py (regenerated, 67-WOUT-EDITS.json X17)
@@ -63,7 +63,7 @@
 )
 CLEAN_MANIFEST_SHA256: Final[str] = (
-    "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
-)
-CLEAN_MANIFEST_LENGTH: Final[int] = 1513
+    "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
+)
+CLEAN_MANIFEST_LENGTH: Final[int] = 1516
 BAD_CORPUS_DIGESTS: Final[tuple[object, ...]] = (
     CLEAN_CORPUS_SHA256[:63],
```

Nodes it turns green (2):

- `tests/test_run_service_store_sealed.py::test_an_opened_run_binds_the_corpus_digest_in_its_manifest` (this file, DERIVED)
- `tests/test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest` (this file, DERIVED)

## X18 -- tests/test_run_service_terminal.py

**Header (AskUserQuestion):** `X18`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X18 BEGIN -->
X18, tests/test_run_service_terminal.py (packet section X18; DOUT-01, D67-07): 1 site(s) change (sealed_record 1), 38482 B sha256 f695b6a6 -> 38482 B sha256 9f1eea91; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X18 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X18 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically, and the generation-1 values equal 67-PREREG-2.md; Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 38482 B, sha256 `f695b6a6b1e19ae70d19d473e72e6446dc2475bc9610f4a6d5f55e53924fc55d`.
- After: 38482 B, sha256 `9f1eea918efe3e68793993021441b0028e54846814176eaa4506a47ea72230ed`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (1), from the table:
  - :84 sealed_record -- DERIVED_67 `SEALED_RECORD_SHA256` (p67_sealed_record_1)
- Changed definitions the node closure starts from: `test_run_service_terminal.SEALED_RECORD_SHA256`
- Diff sha256: `a5396f1be9c7e7430d518fd00f1189158f182c70604834325dcb59391273d233`.

```diff
--- a/tests/test_run_service_terminal.py (START_COMMIT_67 47de79251a)
+++ b/tests/test_run_service_terminal.py (regenerated, 67-WOUT-EDITS.json X18)
@@ -82,5 +82,5 @@
 PACKAGE_SHA256: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
 SEALED_RECORD_SHA256: Final[str] = (
-    "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
+    "2a8d4371f7f4f4b4a935803eddacb0b2c30396aaf992d826b9b609f7ca4308a0"
 )
 SEALED_RECORD_LENGTH: Final[int] = 9862
```

Nodes it turns green (1):

- `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21` (this file, DERIVED)

## Unchanged outputs

No question is asked for these; the regeneration leaves them byte-unchanged.

- X01 (W01) `docs/ems_v2/ems_v2_run_service_package_golden.json`: 28818 B, sha256 `500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704` at START_COMMIT_67; the harness `--out` regeneration reproduces it byte for byte. R67-08: W01 `bindings.ems_pin` stays unchanged.
- X06 `tests/test_run_service_retained_gaps.py`: 1 generation-1 site(s), none changes; 35362 B, sha256 `0a27c6d8d35108d677443f6e165f16351ebafdb73d9a3d178eb2953d03a2430f` at START_COMMIT_67.
- X10 `tests/test_run_service_retained_recovery.py`: 1 generation-1 site(s), none changes; 13773 B, sha256 `2c4090a5decdf14c38d1ea42532d09eba521d8cfbfa3f9459d1c8bf7ed65fff5` at START_COMMIT_67.
- X11 `tests/test_run_service_retained_entry.py`: 2 generation-1 site(s), none changes; 16386 B, sha256 `3765da2b0a9f450d46ab86dfa33b38fb13448b569d7256c248797e338995f438` at START_COMMIT_67.
- X14 `tests/test_run_service_retained_gaps_two.py`: 1 generation-1 site(s), none changes; 27846 B, sha256 `ed85edba55e2ed3ea5931de183df8de9ba1da82b4f649b7ccdb471ef42be902f` at START_COMMIT_67.

R67-08 ("3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"): the reasons and the pinned bytes of the files left unchanged are in `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-UNCHANGED-RECORD.md`.
