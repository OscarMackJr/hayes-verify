# Phase 66: The 15 Reds -- Diagnose, Fix or Re-baseline Per Test - Context

**Gathered:** 2026-11-27
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 66 takes each of the 15 tests that were red at both F (Phase 64) and F641 (Phase 64.1) and are still red in the
Phase 65 baseline BASE65. For each one it diagnoses the cause and then either fixes the test or re-baselines it by
the developer's ruling for that one test (DRED-01; v6.6 start ruling Q4, "Green the 15 reds").

- No agent decides that a red is expected.
- No agent runs or changes anything in `../ems`.
- Any existing test outside the 15 whose outcome changes against BASE65 is named by a Phase 66 plan or put to the
  developer, one test at a time (ROADMAP Phase 66 SC4).

The 15 node ids, as listed in `65-WREG-RESULT.md` § PRIOR and NAMED (all FAILED at F641 and in BASE65):

| # | Node id | BASE65 shard |
|---|---------|--------------|
| 1 | `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` | 6 |
| 2 | `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` | 2 |
| 3 | `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` | 2 |
| 4 | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | 3 |
| 5 | `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces` | 6 |
| 6 | `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify` | 6 |
| 7 | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | 5 |
| 8 | `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` | 5 |
| 9 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` | 3 |
| 10 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` | 3 |
| 11 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` | 3 |
| 12 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` | 5 |
| 13 | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | 3 |
| 14 | `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` | 3 |
| 15 | `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` | 3 |

Nodes 7, 8, 14 and 15 sit inside the 65.1 TARGETED set, where they are the "4 PRIOR reds".

</domain>

<decisions>
## Implementation Decisions

### Re-baseline mechanism
- **D66-01 -- Ruled-reds registry; the test files stay untouched.** A re-baseline means an entry in a committed
  ruled-reds record. Each entry carries the node id, the developer's ruling id, the cause class (environmental or
  defect) and the evidence. A committed test parses the record and asserts on it.
  - The compare and classify scripts of later phases (Phase 69's full suite included) treat a listed node as
    expected-red.
  - Any red that is not listed is still a STOP.
  - No test file among the 15 is edited to re-baseline it: no `xfail` marker and no skip.
  - The developer selected "Ruled-reds registry (Recommended)". Its option text read: "A committed record (for
    example `.planning/v6.6-RULED-REDS.md` plus a test that parses it) lists each ruled node id, its ruling id and its
    cause. Compare and classify scripts treat a listed node as expected-red, and any unlisted red stays a STOP. The
    test files themselves are untouched, so no byte pin moves."
- **D66-02 (follows from D66-01 and ROADMAP SC3; no extra ruling) -- the record carries 15 rows.** The test-count check
  that ROADMAP SC3 asks for runs over the diagnosis and ruled-reds record. It asserts 15 rows, each disposed as
  `fixed` or by a ruling reference. No row may carry "expected" without a ruling id.

### Environmental reds
- **D66-03 -- Diagnose first, then fix only inside hayes as a ruled change, or re-baseline with evidence.** The developer
  selected "Diagnose; fix only inside hayes (Recommended)".
  - Some reds have a confirmed environmental cause: a test reads live state that has moved, such as the live
    `../ems` HEAD (demo0 provenance) or the origin/main ref and reflog (the read-only proof). For these the diagnosis
    may propose a fix inside this repository that pins the test to a committed or fixture value.
  - That fix is put to the developer as a ruled change, never applied unasked.
  - Where no sound hayes-side fix exists, the test is presented for re-baseline as environmental, with the evidence.
  - An agent never touches `../ems` or rewrites git refs or reflogs.
  - A diagnosis must say what each proposed fix would stop the test proving, if anything.

### Ruling checkpoint shape
- **D66-04 -- Diagnose all 15, then one blocking checkpoint, one question per test.** The developer selected "Diagnose
  all, then one checkpoint (Recommended)".
  - A diagnosis plan writes the 15-row record first: the observed failure at F, F641 and BASE65, the diagnosed cause
    and the proposed disposition.
  - One blocking `checkpoint:human-verify` then asks one question per test, in the orchestrator's own
    `AskUserQuestion`. The options are fix (with the exact proposed change), re-baseline (with the cause) or leave
    and pause.
  - Fix plans are planned and executed only after the rulings.
  - The checkpoint is never auto-approved and never answered by agent-authored text. A partial ruling closes only the
    tests it names (CLAUDE.md § Human checkpoints).
  - A test left unruled stays as it was, and the phase pauses (ROADMAP SC2).
- **D66-05 (follows from existing rules; no extra ruling) -- a fix that moves a pinned file is ruled per file.** If a fix
  needs an edit to a golden, a byte-pinned file or a regen candidate, that edit is put to the developer per file at
  the same checkpoint, as its own item. The pinned files include `test_ems_v2_output_regen.py` candidates, the
  `64-WOUT-EDITS.json` paths, the `.gitignore` population pin, the DEMO-1A reconciliation pins and the shard files.
  - Such an edit also needs the regen ADMISSION_CHAIN row, if the file is a candidate.
  - The same per-file ruling applies to any change to a test whose assertion moves.

### Phase-end evidence
- **D66-06 -- The 15 targeted plus a BASE65 TARGETED compare; the full suite stays at Phase 69.** The developer selected
  "Targeted 15 + BASE65 compare (Recommended)".
  - At the phase end, one background targeted run covers the 15 nodes (fixed nodes PASSED, ruled nodes as ruled) and
    the TARGETED set, compared node by node with BASE65 by a derived copy of the 65.1 compare script.
  - The expected changes are pre-registered. Only the 15 may change outcome, each by its disposition. A new node is
    allowed only if a Phase 66 plan names it, such as the registry test.
  - Any other CHANGED, GONE or unexpected NEW node is a STOP that goes to the developer, one test at a time.
  - DREG-01's end half (the full governed six-shard suite) stays at Phase 69, as in D65.1-04. Phase 69's classifier
    must read the ruled-reds record from D66-01.

### Claude's Discretion
- The record's location and format: `.planning/` markdown or JSON, the parsing test's file name, and how compare and
  classify scripts consume it. Constraints:
  - A `.planning/*.py` file breaks the lint gate.
  - `.gitignore` is a pinned population path and must not be edited.
  - A new test file joins the shard partition. `tests/suite_shards.json` and `tests/suite_estimates.json` are pinned,
    and node 13 is itself a shard-partition red, so research must work out how a new test file is placed before
    planning it.
  - A new src module name must not collide with a spec discovery token. Run `tests/test_demo0_*.py` after adding one.
- How the diagnosis is measured: re-running the 15 nodes in a targeted background run, reading F, F641 and BASE65
  outputs, and in-memory probes.
- Plan split and wave order inside "diagnose, then checkpoint, then fix plans, then the phase-end compare".

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rules
- `CLAUDE.md` -- threat-model mitigation rule; § Human checkpoints (never auto-approved, partial ruling closes only its part); environment invariants (`./.venv/Scripts/python.exe`, protected worktree); § Scope and the v4.1 amendment.
- `.planning/ROADMAP.md` § Phase 66 -- goal and SC1-SC4.
- `.planning/REQUIREMENTS.md` -- DRED-01 (line 49), and the line-105 rule on outcome changes (only if a v6.6 plan names it, a DOUT-01 ruling covers it, or a DRED-01 ruling covers it).
- `.planning/v6.6-MILESTONE-START-RULINGS.md` § Q4 -- "Green the 15 reds".
- `.planning/v6.6-DISPATCH-RULE.md` and `.planning/v6.6-DISPATCH-CHECK.py.txt` (CHECK66) -- every v6.6 plan's permitted paths and seam. Phase 66 needs its own seam section, and the check must pass for every plan, with its `--self-test` unchanged unless ruled.

### The 15 reds and the baselines
- `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-RESULT.md` § PRIOR and NAMED -- the 15 ids.
- `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt` -- BASE65, 9395 node lines in six shard blocks, sha256 `a0ca98b9...9768`.
- `.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-SUMMARY.md` and `65-WREG-CLASSIFY.py.txt` -- the classifier (CLASS65) and `parse_baseline` / `parse_output`.
- `.planning/phases/64.1-*/64.1-WREG-BASELINE-F.txt` and the Phase 64 F-run records -- the F641 and F observations.
- `.planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-SUMMARY.md` -- the latest TARGETED compare (`4 failed, 1769 passed`, NEW 31), and the compare, expect and derive script texts with their sha256s.

### Known causes already on record (to confirm, not assume)
- Memory and records: the DEMO-0 provenance tests read the live EMS HEAD (`test_demo0_summary` failures recur once EMS HEAD moves). EMS is now frozen at 2.0.3 `1544dc1` while Hayes pins `62a8955`.
- The read-only proof tests check the origin/main ref and reflog. origin/main has diverged with an onboarding MVP: read-only reconcile, never merge.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The 65.1-05/07/08 derive, compare and expect script chain (65-04-compare.py sha `725495e7...`, and 65.1-07-compare.py = 65.1-05-compare.py sha `1700f10b...`) -- a TARGETED compare against BASE65 with pre-registered NEW and CHANGED sets.
- CLASS65 (`65-WREG-CLASSIFY.py.txt`) -- parses the baseline and outputs and classifies PRIOR, NAMED and BASELINED nodes.
- The 65.1 plan template (65.1-07 and 65.1-08): EXACT blocks, bytes-I/O apply scripts with before and after digests, gate.py against CHECK66, delta-form worktree checks (R65.1-E7), background unpiped pytest with `-p tests.aa4_suite_netblock`.

### Established Patterns
- Every outcome change is pre-registered, and a mismatch is a STOP for the developer.
- Rulings are recorded verbatim (question, options, selection) and committed alone.
- Tracking is written by hand; no `state.*` or `roadmap.*` helpers.
- The full suite is about 5.5 h (six shards) and is not run in Phase 66.

### Integration Points
- The ruled-reds record must be readable by Phase 69's full-suite classifier and by any later TARGETED compare.
- Test files of the 15 may be regen byte-pin candidates or DEMO-1A pins: check before proposing any fix (D66-05).

</code_context>

<specifics>
## Specific Ideas

- Each diagnosis row should give the observed failure text, the `E` line, at F, F641 and BASE65. Read the evidence on
  `E` lines, not on FAILED lines (R65.1-E3).
- Each row also gives the cause, its class (environmental, test defect, code defect or stale pin), the evidence and
  the proposed disposition. For a fix, the row states the exact change and what the test would stop proving.
- Group the checkpoint questions by cluster for readability, but rule each test on its own.

</specifics>

<deferred>
## Deferred Ideas

- Running the full governed suite: Phase 69 (DREG-01 end half).
- Carried 65.1 review debt (CR651-W1/W2/I1-I3, CR651R2-W2/I1/I2, CR651R3-I1): not in Phase 66's scope unless a
  developer ruling folds it in.

</deferred>

---

*Phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test*
*Context gathered: 2026-11-27*
