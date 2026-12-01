# Phase 67 -- DOUT-01 packet addendum: X13 asked again (X67-17, X67-18; agent-prepared, not a ruling)

Prepared by the 67-11 executor after X67-17 ("Add site, re-ask X13 (Recommended)") and X67-18 ("Separate re-ask record (Recommended)"). The orchestrator asks the one question below in its own AskUserQuestion, exactly as written. Nothing here rules, and no option marked (Recommended) is a selection. The record is `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-RULINGS-X13R.md`, written and committed by the orchestrator alone; it must cite this file's sha256 on its one `**Packet addendum sha256:** ` line. The original packet `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-PACKET.md` (sha256 `22c26b81a7cd781a2c876f3c416a4e442505a99e610482d85817150c9a156ea2`) and the original X13 section of 67-WOUT-RULINGS.md are unchanged; under X67-18 that section no longer admits X13.

## Provenance

- Edits table: `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-EDITS.json`, 20116 B, sha256 `71cd2b7ca5ce3416d53aa6e46c09a67f15f6b846c8d3c5f4592bb85cd372a7e1`, written only by `./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <SCRATCH>/67-11b-emit-work --emit67` (two byte-identical regenerations). Against its previous bytes (sha256 `94fffa161cf6f230dff46bf82bdd0ab62be7f6888cb8c2f4f9c9848d6eab7e43`) only question X13 differs.
- The change: one DERIVED_67 site added under X67-17, `tests/test_run_service_ledger.py` :489 (the consumption record's sha256, `_p67_manifest_sha_1` key `consumed_sha256`), not in 67-PREREG.md. Previously 3 edits, after 26466 B sha256 47a0841b; now 4 edits, after 26466 B sha256 5799463e.
- START_COMMIT_67 `47de79251a061e1d98b2b797a1247b1843721f37`. Diff: the START_COMMIT_67 bytes against those bytes with the question's edits applied by the harness's own `apply_edits`; `difflib.unified_diff`, 2 lines of context. Node list: the 67-PREREG-2.md `cause=DERIVED` nodes of the file plus the static name-reference closure, as in 67-WOUT-PACKET.md (code inspection, not a measurement).

## Decisions in force (verbatim)

- **D67-02 -- Output rulings at their own, later checkpoint.** After the digest is approved and the regen script has
  run, a separate blocking `checkpoint:human-verify` shows every regenerated output's before/after diff, one ruling
  per file (mirrors Phase 64's WOUT checkpoint). [Selected: "Separate, after digest (Recommended)"]
- **D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that
  file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan.
  Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]

- X67-17: "Add site, re-ask X13 (Recommended)" -- "Following the X67-11 precedent: (1) a follow-up harness commit adds a derived :489 site and its producer. (2) The X67-13 disarm-leg strings are re-measured, because they embed the X13 tree hash. (3) The harness re-emits, and 67-WOUT-EDITS.json changes only X13's after-bytes. (4) The orchestrator re-asks X13's CP3 question alone and records it as a new section. (5) --apply67 runs again, then the fileset is re-run. The other 12 rulings stand."
- X67-18: "Separate re-ask record (Recommended)" -- "New file 67-WOUT-RULINGS-X13R.md holds one `## X13` section in the same form, citing the X13-only packet addendum's sha256. An additive harness change makes the Phase 67 admitted/halt sets read the original record, then let that committed re-ask file replace only the ids it names, with no repeated id. New in-memory tests prove a Keep old or Stop override halts. The shared parser, its second-section refusal and pinned test, and 67-WOUT-RULINGS.md all stay unchanged. Lands with C67-G2c. It's new governance-test surface, so review rounds are likely."

## X13 -- tests/test_run_service_ledger.py

**Header (AskUserQuestion):** `X13`

**Question (verbatim; the single paragraph between the two markers):**

<!-- QUESTION X13 BEGIN -->
X13, tests/test_run_service_ledger.py (packet section X13; DOUT-01, D67-07): 4 site(s) change (run_id 1, manifest_sha 1, consumed_sha256 1 (the X67-17 site), terminal_sha256 1), 26466 B sha256 1da9edb5 -> 26466 B sha256 5799463e; it turns green 1 node(s) listed below, red since C67-P. Coupling: none (every node listed is in this file). Accept the regenerated file, Keep old (file unchanged; the tree stays red on these nodes and the phase stops and routes to a gap plan, D67-03), or Stop?
<!-- QUESTION X13 END -->

**Options, in order (label -- description, verbatim):**

- `Accept (Recommended)` -- "67-11 writes exactly the edits of question X13 in 67-WOUT-EDITS.json with --apply67."
- `Keep old` -- "The file stays byte-unchanged. The tree stays red on the 1 nodes named in this section, and under D67-03 the phase then stops and routes to a gap plan (R67-07)."
- `Stop` -- "Pause the phase: no later question is asked and nothing is written (D67-03)."

Recommendation basis (agent, not a ruling): every value is the harness's emit from a fresh generation-2 regeneration against START_COMMIT_67, twice byte-identically; the new :489 value is the consumption record of the same clean run whose run id and manifest digest are this file's other derived edits (X67-16 measured it moving only through them). Keep old leaves the listed nodes red and stops the phase under D67-03.

- Before: START_COMMIT_67 bytes, 26466 B, sha256 `1da9edb5f23e3664b0f9339180d6de7246bd85b891a95c03c1c16933a5be1d61`.
- After: 26466 B, sha256 `5799463e95b3a79407f5cf1456e1d48409eb52ccd5c9afa4e8dd6346a5da8c2e`.
- HEAD bytes equal the START_COMMIT_67 bytes: True.
- Edits (4), from the table:
  - :63 run_id -- DERIVED_67 `RUN_ID` (p67_run_id_1)
  - :65 manifest_sha -- DERIVED_67 `MANIFEST_SHA256` (p67_manifest_sha_1)
  - :489 consumed_sha256 -- DERIVED_67 `test_a_run_publishes_its_ledger_record_before_consumed` (p67_manifest_sha_1)
  - :496 terminal_sha256 -- generation 1, E63 :496
- Changed definitions the node closure starts from: `test_run_service_ledger.MANIFEST_SHA256`, `test_run_service_ledger.RUN_ID`, `test_run_service_ledger.test_a_run_publishes_its_ledger_record_before_consumed`
- Diff sha256: `697244749567bc37a163de99909fb6b82c6c9be17452cf56bb51152e108d0316`.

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
@@ -487,5 +487,5 @@
     data = (store_root / "consumed" / "RSA-PHASE41-TEST-01.json").read_bytes()
     assert len(data) == 342
-    assert _sha256(data) == "f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0"
+    assert _sha256(data) == "37d28c23af69c038451680ba509e42b34c14042993610831d0536c293c95d137"
     document = json.loads(data.decode("utf-8"))
     run_id = envelope["run_id"]
@@ -494,5 +494,5 @@
     assert document["manifest_sha256"] == _sha256(manifest)
     assert envelope["terminal_record_sha256"] == (
-        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
+        "6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755"
     )
 
```

Nodes it turns green (1):

- `tests/test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed` (this file, DERIVED)
