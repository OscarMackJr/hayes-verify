---
phase: 32-demo-1-acceptance-certification
verified: 2026-10-03T00:00:00Z
status: passed
score: 3/3 roadmap success criteria verified (ACCEPT-01, ACCEPT-02, ACCEPT-03)
overrides_applied: 0
re_verification: none (initial verification)
gaps: []
human_verification: []
---

# Phase 32: DEMO-1 Acceptance Certification Verification Report

**Phase Goal:** The sealed live package replays byte-identically offline; the acceptance packet presents per-state counts, actual vs pre-registered prediction and every disclosure with no aggregate score and no compliance claim; a blocking checkpoint records the developer's own ruling, structurally provable never to be recorded as accepted without it.
**Status:** passed. The full-suite result is added by the orchestrator. No pytest was run by this verifier (hard rule); test-run evidence is read from the committed ledger and SUMMARYs.
**Scope note:** the 32-08 checkpoint was performed by the developer through the orchestrator's AskUserQuestion. It was not re-ruled or re-verified; only record structure and the code-built rebuild were checked.

## Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 / ACCEPT-01 | A named replay test reproduces the sealed package from retained responses alone, no network, same byte-identity rule | VERIFIED | `tests/test_demo1b_live_package_replay.py` has `test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses` (1 def; runs under `-p tests.aa4_suite_netblock`, and asserts `sys._hayes_verify_aa4_netblock_installed is True`). Committed `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json`: `netblock: true`, `package_bytes_equal: true`, `package_differing_pointers: []`, `retained_file_set_equal: true`, `unconsumed_artifact_ids: []`, `replayed_package_sha256 == sealed_package_sha256 == 7b236e26...48e7e`, 12 RESP artifacts all json/body bytes equal, `replay_exit_code 0`. The replay depends on injected clock and HEAD, which the record itself discloses in `what_this_does_not_prove` (D32-19, developer's "Strict, with disclosed injection"). |
| SC2 / ACCEPT-02 | Packet presents per-state counts, actual vs predicted per control, every disclosure; no aggregate-score or compliance field in schema | VERIFIED | `DEMO_1_ACCEPTANCE_PACKET.json` keys: comparison, control_count (21), controls, disclosures, per_state_counts (UNSUPPORTED 21, all others 0), not_predicted, what_this_packet_is_not. Disclosure ids: W1, W2, W3, W4, W5, SEAMLESS_CLASSES, NO_PER_CONTROL_PASS_CRITERION plus six process disclosures. My own walk of the packet for keys named score/compliance/aggregate/total/verdict/percent/pass_rate found one: `not_predicted/request_ledger/request_total`, a retained-request count, not a score (see WR-10 below). The schema carries a negated compliance const and a negated aggregate const. Pinning tests exist: `test_no_schema_property_name_is_score_grade_percentage_or_compliance_shaped`, `test_every_object_schema_declares_additionalProperties_false` (named `..._declares_additional_properties_false`), `test_the_schema_admits_integers_only_at_the_pinned_pointers`, `test_no_packet_text_carries_the_pinned_vocabulary_...`, `test_every_required_disclosure_is_present_and_cited`, `test_every_disclosure_quote_is_verbatim_in_its_cited_source`. |
| SC3 / ACCEPT-03 | Structural proof a sealed package is never recorded as accepted without the verbatim ruling | VERIFIED | Probes below. Committed `DEMO_1_ACCEPTANCE_RECORD.json` is `ACCEPTED`, items MEETS x3, ruling commit `fc2ac0c888`, and is byte-identical to a code rebuild. Fabricated ACCEPTED records are refused. |

**Score:** 3/3.

## Probes (refusal paths as well as values)

Run read-only with `./.venv/Scripts/python.exe`, importing `tests/test_demo1b_acceptance_gate_record.py` as a module (no pytest). Scratch scripts are in the scratchpad.

| Probe | Result |
|-------|--------|
| Committed record vs `acceptance_record_problems` (closed schema) | `[]` |
| Committed record vs checkpoint blob at R (`acceptance_record_ruling_problems`) | `[]` |
| `build_acceptance_record(blob at R, ruling_commit=R, sha256 of checkpoint at R, packet, view, replay)` then `_canonical_text + "\n"` compared with the committed file | **True, byte-identical.** The record is a code rebuild. |
| Checkpoint sha256 at R | `23c7f799...d996`, equals the record's `sha256_at_ruling_commit` |
| `git diff --quiet fc2ac0c888 HEAD -- <checkpoint>` | exit 0, so the ruling record is unchanged since R |
| `git show --name-status fc2ac0c888` | exactly one path: the checkpoint file (committed alone). `18c30ffb26` adds the record, ledger and test file. |
| `acceptance_state_of` | Meets -> ACCEPTED/close True; Does not meet -> NOT_ACCEPTED/True; Other -> OTHER_UNRESOLVED/False; Not ruling now and None -> NOT_RULED/False; unoffered string raises `ValueError` |
| Fabricated ACCEPTED record (the committed one) against the unruled checkpoint at `R~1` | Refused with 4 problems (state not NOT_RULED, three items not the checkpoint's `None`) |
| Fabricated ACCEPTED with ACCEPTANCE selection nulled | Schema refuses (provenance must be null, state must be NOT_RULED) |
| Fabricated ACCEPTED with ACCEPTANCE state NOT_MEETS | Schema refuses (`oneOf` mismatch) |
| Record claiming ACCEPTED with item "Does not meet" vs checkpoint at R | Ruling check refuses: "ACCEPTANCE: 'Does not meet' is not the checkpoint's 'Meets'" |
| Extra key `extra` and extra key `aggregate_score` | Both refused, `additionalProperties` |

Checkpoint record structure matches the plan: three items ACCOUNTED, TRACEABLE, ACCEPTANCE, each with the pinned question, options `Meets / Does not meet / Not ruling now`, verbatim selection `"Meets"`, notes none, provenance naming the orchestrator's own AskUserQuestion. Nothing was re-ruled.

## Required Artifacts

All tracked in git and present: `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json` (+schema), `DEMO_1_ACCEPTANCE_PACKET.json/.md/.schema.json`, `DEMO_1_ACCEPTANCE_DISCLOSURES.json`, `DEMO_1_ACCEPTANCE_RECORD.json/.schema.json`; `tests/demo1b_acceptance_builder.py`, `tests/test_demo1b_live_package_replay.py`, `test_demo1b_acceptance_packet.py`, `test_demo1b_acceptance_gate_record.py`; review packet, checkpoint record, RED ledger. Working tree shows no modification of docs/demo1b or the phase's tests/src (the Wave 2D untracked noise is unrelated).

## Requirements Coverage

| Requirement | Plans | Status | Evidence |
|-------------|-------|--------|----------|
| ACCEPT-01 | 32-01, 32-02, 32-07 | SATISFIED | SC1 above |
| ACCEPT-02 | 32-03, 32-04, 32-05, 32-07, 32-11 | SATISFIED | SC2 above |
| ACCEPT-03 | 32-06, 32-07, 32-08, 32-09, 32-10 | SATISFIED | SC3 above |

All three IDs in plan frontmatter appear in REQUIREMENTS.md; no orphans (REQUIREMENTS maps only these three to Phase 32). Bookkeeping still open, by design left to the orchestrator: REQUIREMENTS.md boxes and traceability rows for ACCEPT-01..03 read `[ ]` / Pending, the ROADMAP list entry for 32-09 reads `[ ]`, and the ROADMAP phase line is still unchecked.

## Test-run evidence (read from the ledger and SUMMARYs, not re-run)

32-09 SUMMARY: gate file `40 passed`; run 1 (replay, packet, gate) `105 passed` = 26+39+40; P32-S2 (1) `92 passed`; P32-S2 (2) DEMO-0 `1119 passed`. Four per-check REDs on the record, each restored to backup sha256. 32-08 Task 1: six runs green at the pre-registered counts. Full-suite result: to be added by the orchestrator.

## Full suite at the phase close (added by the orchestrator)

Run once by the orchestrator at HEAD `813fffd2a9` (after 32-09), in the background, alone (0 other
python processes), not piped:
`./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock`

`9 failed, 4974 passed, 1 skipped in 6843.91s (1:54:03)`

Pre-registered before launch: `9 failed, 4974 passed, 1 skipped` -- the 4869 passed at `ed253cf6c5`
plus this phase's 105 tests (95 planned + 10 added by the review fixes), with 1 skipped because the
sealed package is present. The nine failures are exactly the known-failure set named in
32-RESEARCH.md, name for name:

- `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
- `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
- `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
- `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
- `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
- `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
- `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

No `test_demo0_runtime_gap_matrix*` failure and no Phase 32 file failed. A first launch was
stopped by the orchestrator after a few seconds (the tool's 2-hour background ceiling looked
tight) and relaunched unchanged; only the second run's line is the result.

## Disclosures carried (nothing dropped)

1. **Three permission-system denials and the developer rulings that resolved them.**
   - 32-02: planning defect, `_RUN_BINDING_TEST_MODULES` not in `files_modified`; stopped under D32-17; developer selected "Add to pinned set (Recommended)"; one additive line in `tests/test_demo1b_consumption_record.py` (numstat `1 0`), commit `8d8ff98f62`.
   - 32-05: classifier denied the P32-H14 fragment edit ("Security Test Removal") to the packet test; developer selected "Approve the fragment constant"; the orchestrator made the one edit (`_CONSUMPTION_RELATIVE`); the ruling covered only that constant.
   - 32-07: classifier denied the Task 2 disarm edit and its pytest ("Security Test Removal"); developer selected "I run them, you see each prompt"; the orchestrator ran RED (i) to (iv) and wrote ledger section `## 32-07 Task 2 -- derivation`; the executor made no claim about them. Test file sha256 `a6a02e65...bdc`.
2. **Orchestrator's 32-03 correction (2026-10-03).** Deviation 1 read the run entry's source by AST with a fragment-built file name, which steps around the module-name carrier sweep. The orchestrator replaced it with the plan's fallback (`builder.RULED_ACQUISITION_PATHS` against four literals, unused `import ast` removed). The drift check against the run entry's `REPOSITORY_ACQUISITION_PATHS` is therefore not carried by that file (matches WR-07/R2-IN-01). P32-S1 after: `54 passed`.
3. **Review rounds 1-4: 1 / 1 / 1 / 0 Critical.** Round 1 CR-01 (ACCEPTED record with no ruling passed every test) fixed at `92455e09f9`; round 2 R2-CR-01 (record under another name in docs/demo1b) fixed `245f46a7c7`, with R2-WR-04 `86f03cc693`; round 3 R3-CR-01/R3-WR-01 (record one directory down, or at HEAD but not in the working tree) fixed `4896e07a4d`, R3-WR-02 "Allow faithful NOT_RULED" `b9db81a7b3`; round 4 has 0 Critical, 1 Warning, 3 Info. Also fixed: WR-01 `87f26f39a1`, WR-02 `111ab5fd69`, WR-07 `49bc281e08`. Round 4 states no route reaches an unsupported ACCEPTED or `phase_may_close=True`.
4. **Carried review debt (not fixed; presented to the developer at the gate).** WR-03 (leak-scope rules miss common output routes and the fragment idiom), WR-04 (replay schema does not tie a digest pair to its equality flag), WR-05 (tight-string guard accepts `^.*$`), WR-06 (a disclosure source may cite any file on disk, including the gitignored package, or a `..` path), WR-08 (retained-set identity anchored only to itself), WR-09 ("no source changed" check misses working tree and inputs outside three prefixes), WR-10 (review packet carries per-status row tallies although D32-10 rules out any summary). Round 2 debt: R2-WR-01 (early-return rule closes only the literal shape), R2-WR-02 (unbanned skip routes), R2-WR-03 (`run_entry_reference_problems` bypass via sys.modules/globals/getattr), R2-WR-05 (acceptance-like heuristic misses wrapped/nested/case-variant records). R4-WR-01 (HEAD-bytes judgement silently skips a committed record that does not decode, or whose suffix is not lowercase `.json`, including at the canonical path; reproduced with BOM and UTF-16 and `.JSON` inputs; not Critical because the consumer's `read_text` + `json.loads` raises on them, a fresh checkout's flat sweep reports the canonical file unparseable, and no route reaches `phase_may_close=True`). Info: R2-IN-01 and others, R4-IN-01 (misleading canonical-name message for nested paths), R4-IN-02 (two discovery rules coexist), R4-IN-03 (a future fixture carrying an `acceptance_state` key fails the real-tree test). None of these blocks a success criterion; R4-WR-01 is the one that touches the ACCEPT-03 guarantee and is mitigated only by the consumer and by the fresh-checkout sweep, not by a test.
5. **32-09 count amendment.** Developer ruling on R3-WR-03, selection verbatim "Amend the counts", commit `eede204b9c`: six line-neutral replacements in 32-09-PLAN (gate 31 to 40, run 1 `95` (25+39+31) to `105` (26+39+40)); measured at `f31ebb06d5`. Likewise 32-08 recorded that the plan's `30` (gate) and `25` (replay) were superseded by the review fixes to the pre-registered `39` and `26`.
6. **Review packet names the run commit structurally.** The review packet says "the first parent of the commit that adds this text" (full hash in 32-RED-OBSERVATIONS.md) because its figure-fidelity test refuses a 40-hex token absent from the committed records. The reader must follow the ledger for the hash (`eede204b9c` is the first parent of K `f1f80e9f77`).
7. **Other recorded deviations.** 32-09 writes the record as canonical text plus one LF (the plan did not state the trailing newline; the binding test pins the same bytes); first DEMO-0 launch hit the harness background limit and was relaunched with the 7200000 ms timeout; the test file's one new import `blob_at_commit` extends an existing import. The replay is "strict with disclosed injection": clock readings and HEAD are supplied from the sealed package, not independently reproduced (D32-19).
8. **ROADMAP 32-09 entry is still `[ ]`** and ACCEPT-01..03 boxes are unticked; the orchestrator's tick and close steps remain (full suite, security audit, hand-tick, close by hand per the milestone precedent).

## Anti-Patterns

No debt markers (TBD/FIXME/XXX) were searched across the whole phase surface beyond the files read; none surfaced in the artifacts inspected. No stub or placeholder behaviour found: the record, packet and replay record are populated with real values and cross-bound by digest.

## Human Verification

None outstanding. The blocking checkpoint was performed by the developer (R `fc2ac0c888`). Verdicts on the target repository are outside this phase.

## Gaps Summary

No gaps. All three success criteria hold; the acceptance record is a code-built rebuild of the checkpoint at R, and fabricated ACCEPTED records are refused by both the schema and the ruling check.

_Verified: 2026-10-03_
_Verifier: Claude (gsd-verifier)_
