# Phase 66: The 15 Reds -- Diagnose, Fix or Re-baseline Per Test - Research

**Researched:** 2026-11-27
**Domain:** test-governance diagnosis of 15 long-standing reds (pytest, git read-only state, committed planning records)
**Confidence:** HIGH for causes and pin constraints (each one measured this session); MEDIUM for fix rehearsals (in memory, not run as pytest)

Written by the phase researcher (an agent). This record rules on nothing. Every disposition below is a candidate
for the developer's per-test ruling (D66-03/04/05). "Recommended" marks an agent recommendation, never a ruling.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

#### Re-baseline mechanism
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

#### Environmental reds
- **D66-03 -- Diagnose first, then fix only inside hayes as a ruled change, or re-baseline with evidence.** The developer
  selected "Diagnose; fix only inside hayes (Recommended)".
  - Some reds have a confirmed environmental cause: a test reads live state that has moved, such as the live
    `../ems` HEAD (demo0 provenance) or the origin/main ref and reflog (the read-only proof). For these the diagnosis
    may propose a fix inside this repository that pins the test to a committed or fixture value.
  - That fix is put to the developer as a ruled change, never applied unasked.
  - Where no sound hayes-side fix exists, the test is presented for re-baseline as environmental, with the evidence.
  - An agent never touches `../ems` or rewrites git refs or reflogs.
  - A diagnosis must say what each proposed fix would stop the test proving, if anything.

#### Ruling checkpoint shape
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

#### Phase-end evidence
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

### Deferred Ideas (OUT OF SCOPE)
- Running the full governed suite: Phase 69 (DREG-01 end half).
- Carried 65.1 review debt (CR651-W1/W2/I1-I3, CR651R2-W2/I1/I2, CR651R3-I1): not in Phase 66's scope unless a
  developer ruling folds it in.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| DRED-01 | Each of the 15 tests red at both F (Ph 64) and F641 (Ph 64.1) is diagnosed, then fixed or re-baselined; every re-baseline ruled per test by the developer; environmental causes named as such; no agent decides a red is expected. [Q4] | § Diagnosis (all 15, F/F641/BASE65/fresh E lines, cause, evidence, candidate fixes, pinned files); § Ruled-reds registry; § Checkpoint shape; § Phase-end compare |
| DREG-01 (line 105 rule only) | An existing test may change outcome against the baseline only if a v6.6 plan names it, a DOUT-01 ruling covers it, or a DRED-01 ruling covers it. | § Phase-end compare (pre-registered CHANGED = the fixed set; widened TARGETED66 file set covering every file a fix touches and every reader of an edited file) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat model rule:** every `mitigate` row names its enforcing check (test name, schema constraint, or a command
  with its assertion), or the row is `accept` with rationale. A gate the plan needs must be created by a task in the
  same plan. The plan-checker treats a `mitigate` row without a named check as an issue.
- **Human checkpoints:** never satisfied by agent text, never auto-approvable (whatever `workflow.auto_advance`
  says), and a partial ruling closes only what it names. An unperformed checkpoint is recorded as unperformed.
- **Interpreter binding (T-1-28):** always `./.venv/Scripts/python.exe`, never bare `python`. A sibling worktree
  shadows `hayes_verify`.
- **Protected worktree (T-1-11):** never `git clean`, `git reset`, `git stash` or `git checkout --`. Never
  `ruff check --fix` or a repo-wide `ruff check src tests`. Lint only the edited files.
- **Scope:** no live run, no evidence acquisition, no push, merge or workflow dispatch, no binding activation. Every
  success criterion is checkable by fixture test, code inspection or written record. The v4.1 one-run authorization
  is consumed and does not extend to v6.6.
- **Anti-patterns:** override any workflow-emitted bare `python`. Scope code review explicitly (`--files`). Use
  absolute paths or re-pin cwd in verification commands.
- **Lane E:** CLAUDE.md is append-only and line-cited. R65-03: any v6.6 plan listing `CLAUDE.md` is refused by CHECK66.

## Summary

All 15 reds were re-measured in one background run at HEAD `768dc3831b`. The run printed `15 failed in 527.16s
(0:08:47)`, exit 1. The output sha256 is `ad8121f14b9ec052b2d62a67ba6b9a1f7cc7e60a8bc53cbaf70ffdf45ae3baa6`.
Every `E` line equals its BASE65 `E` line. BASE65's six shard outputs were found retained, and they match the sha256s
in the BASE65 header. The F and F641 outputs were also retained. F, F641 and BASE65 agree on every node except one
byte position in #14, where a short blob id kept moving. [VERIFIED: measured this session]

The 15 fall into **six clusters, all with measured single causes**. Two of the leads in the brief were **not
confirmed**:
- **Reconciliation fresh build (#12)** does not involve `.gitignore` or untracked files. An in-memory fresh build
  differs from the committed record only in the REF layer: `holds: false`, `REFLOG_UNAVAILABLE`.
- **The read-only proof cluster (#9-#12)** is not caused by the 83-commit origin/main divergence. Those tests pass.
  The cause is that `.git/logs/refs/remotes/origin/main` is 0 bytes while the ref still equals the pinned commit.
  The truncation was recorded on 2026-09-27 in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json`.

Nine of the 15 already have a prior diagnosis (Phase 50, `50-XF-DIAGNOSIS.md`) with the same causes. They also have
earlier "Keep as expected" and "Accept the new outcome" rulings (Phase 50 XF, Phase 62 R62-B1, Phase 63 F2, Phase 64
F01-F11/S2/P01). **None of those is a DRED-01 ruling.** Q4 "Green the 15 reds" asks again, so each test needs a fresh
per-test question. The earlier rulings are evidence to quote, not dispositions to carry forward.

Hard pin constraints decide most dispositions:
- `docs/demo1a/**` and `src/hayes_verify/demo1a_*.py` are never edited (R65-02). That blocks every repair of the
  reflog cluster (#9-#12).
- `tests/test_demo1a_certification_replay.py` is blob-pinned by `docs/demo1a/DEMO_1A_CERTIFICATION.json`. That
  blocks test-side fixes for #5 and #6.
- `../ems` and `evidence/` are out of bounds for agents. That leaves #1-#3 without a sound hayes fix.

Sound, rehearsed hayes-side fixes exist for #7, #8, #13, #14 and #15, and arguably #4.

**Primary recommendation:** Run the phase as follows: seam plus check-case plan, then diagnosis record, then one
blocking per-test checkpoint, then fix plans per cluster, then the registry and shard-manifest plan, then one
TARGETED66 compare.
- The recommended mix is fix #7, #8, #13, #14 and #15, and re-baseline #1, #2, #3, #5, #6, #9, #10, #11 and #12 as
  environmental.
- #4 has a fix candidate, but this research recommends re-baselining it; the developer decides.
- Put the registry at `.planning/v6.6-RULED-REDS.json`.
- Put its test at `tests/test_v66_ruled_reds.py`, with one row in shard-6 of `tests/suite_shards.json`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Diagnosis record (15 rows, E lines, causes) | Planning records (`.planning/phases/66-*`) | -- | Written record; SC1 is checked by record |
| Per-test rulings | Orchestrator `AskUserQuestion` -> `.planning` rulings record | -- | D66-04; never an agent |
| Ruled-reds registry | Planning record (`.planning/v6.6-RULED-REDS.json`) | Test layer (`tests/test_v66_ruled_reds.py`) | D66-01/02; read by the compare script and the Phase 69 classifier |
| Test fixes (#7, #8, #14/#15, #4) | Test layer (`tests/*.py`) | -- | Every candidate fix is in test code; no `src/` edit is needed or permitted (demo1a src never-edited) |
| Shard placement and counts (#13, new file) | Test infrastructure data (`tests/suite_shards.json`) | -- | Read by `tests/test_suite_shard_partition.py` and 7 other readers |
| Live state the env reds read | Environment: `.git/logs`, `evidence/`, `../ems`, untracked `src/` file | -- | Outside agent write scope (D66-03, CLAUDE.md § Scope) |
| Dispatch seam | Planning (`.planning/v6.6-DISPATCH-RULE.md` + CHECK66) | -- | D65-07: appended by ruling before the first plan |
| Phase-end evidence | Scratch scripts (compare/expect) + one background pytest | Planning SUMMARY | D66-06 |

## Diagnosis of the 15 (preliminary; for the diagnosis plan to record)

Sources:
- **Fresh run:** `66-research/15-out.txt`, sha256 `ad8121f1...aa6`.
- **BASE65:** `ph65/65-03-shard-{1..6}.txt`. Their sha256s equal the BASE65 header (`413b213d...`, `077e1ab7...`,
  `fd92ea13...`, `19cb3330...`, `38750f5f...`, `2436b882...`).
- **F641:** `ph641/64.1-04-shard-{1,2,4,5,6}.txt` plus `64.1-04-shard-3-rerun.txt` (sha256 `00b19f2a...944c`). The
  original shard-3 file is cut at 13% by Kernel-Power 506 and holds no failures.
- **F:** `ph64/64-09-shard-{2,4,5,6}.txt` plus `64-09-shard-{1,3}-rerun.txt` (shard-3 rerun sha256 `ba1a9caa...b0ba`).

Every row below: the E line is identical at F, F641, BASE65 and fresh unless stated.
[VERIFIED: `66-research/extract_e.py` over all four sets]

### Cluster EMS (live `../ems`) -- #1, #2, #3

**#1 `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`** (shard 6)
- **E:** `AssertionError: registry/real_repository_onboarding_pilot_authority.json classified 'UNRESOLVED', expected
  CANDIDATE -- D15-10's fixture is no longer a candidate source, this test's premise no longer holds` at
  `tests/test_demo0_source_classifier.py:1309`.
- **What it reads:** `path_git_state(path, repository_root=_EMS_ROOT)` for two untracked onboarding files in the live
  sibling clone (`_EMS_ROOT = (_REPOSITORY_ROOT / "../ems").resolve()`, `:38`).
- **Why UNRESOLVED:** UNRESOLVED with no `provider_error` is row 2 (`SOURCE_PATH_ABSENT`) or row 3
  (`SOURCE_PATH_GITIGNORED`) of `classify_source` (`src/hayes_verify/demo0_source_classifier.py:329-333`). Which of
  the two was not measured; it would need a read of `../ems`.
- **Since when:** PASSED at `50-08-RUN-NODES.txt:932`; FAILED at the Phase 62 baseline (2026-11-23,
  `62-02-SUMMARY.md:76`).
- **Prior ruling:** R62-B1 "Accept as reference (Recommended)".
- **Cause class:** ENVIRONMENTAL. [VERIFIED: code + records; reason code ASSUMED]
- **Candidate fixes:**
  - (a) Replace the live read with a committed git-state fixture. That would stop the test proving that a *real*
    untracked EMS file cannot raise DEMO-eligibility; the synthetic tests already prove that. Not recommended.
  - (b) The developer restores the two files in `../ems` (a developer action outside agent scope).
- **Pinned files:** none (the file is not a regen candidate or a WOUT path; `tests/suite_shards.json` lists it by path
  only).
- **Recommended:** re-baseline ENVIRONMENTAL.

**#2 `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`** (shard 2) and
**#3 `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`** (shard 2)
- **E:** `AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []`, `Left contains 3 more items, first extra item:
  'ems_commit'`, at `:409` (#2) and `:404` (#3).
- **What it reads:** `m.provenance_mismatches(..., ems_repository_root=REPO_ROOT.parent / "ems")`
  (`tests/test_demo0_summary.py:41`, `:373-379`). It compares the committed `generated/demo/demo_0_summary.json`
  (`ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc`, `ems_branch` `feature/ems-aa3-archive-applicability-authority`,
  `ems_latest_tag` `ems-v0.6.0-wave2c`) with the live EMS identity.
- **Item count:** Phase 50 saw 2 items (`ems_commit`, `EXTERNAL_REPOSITORIES_MODIFIED`). Now there are 3. The middle
  item is not visible without `-vv`. It is one of `ems_branch` / `ems_latest_tag` / `ems_dirty_path_count`.
  [ASSUMED]
- **Since when:** known-failed since `SUITE-MEASURE-PHASE-40.json` (2026-10-17).
- **Prior rulings:** Phase 50 provenance cluster "Keep as expected (Recommended)"; R62-B1.
- **Cause class:** ENVIRONMENTAL (EMS HEAD moved; EMS is now frozen at 2.0.3 `1544dc1` per memory).
- **Candidate fixes:**
  - (a) Regenerate `demo_0_summary.json`. That runs a builder that reads `../ems`, re-pins DEMO-0 to a moved EMS, and
    cascades into the demo0 summary pins. Not recommended.
  - (b) Compare against the recorded pin instead of live HEAD. That stops proving the summary is live-current.
- **Side effect of any fix:** both ids sit in `scripts/suite_shard_tools.py` `EXPECTED_FAILED_IDS` (`:110-114`,
  `:324-328`), and `scripts/` is never written. If they pass, the old `union-check` reports them `absent`
  (`50-XF-DIAGNOSIS.md:74-76`).
- **Pinned files:** none directly.
- **Recommended:** re-baseline ENVIRONMENTAL, both.

### Cluster EVIDENCE (the consumed DEMO-1B package) -- #4, #5, #6

The measured fact behind all three:
- `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/` exists, holding 25 files dated 2026-10-01 18:22.
- It is git-ignored (`.gitignore:12 evidence/`).
- It is the run directory of `.planning/v4.1-DEMO1B-CONSUMPTION.json`, committed at `a0117dfbeb` on 2026-10-01. It is
  the one local package that the CLAUDE.md v4.1 amendment permitted.

Agents may not delete it, and it is the authorized record of the consumed run. [VERIFIED]

**#4 `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`** (shard 3)
- **E:** `AssertionError: evidence/demo1a_runs` / `assert not True` at `:1549`. The test loops over the
  `replay["removed_paths"]` of `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` and asserts each is absent.
- **Prior rulings:** DI-31-SUITE-01 (carried), Phase 50 "Keep as expected (Recommended)", 64-WREG F01 "Accept the new
  outcome".
- **Cause class:** ENVIRONMENTAL.
- **Candidate fix F4a:** a test-logic edit in this file. A removed path may exist only if its whole tree is exactly the
  run directory named by the consumption record. The paths must be built from fragments, because
  `tests/test_demo1b_consumption_record.py` sweep (q) refuses the literals `"CONSUMPTION" + ".json"` and
  `"demo1b-" + "riskmvp-"` outside their homes (`:669-690`).
  - It stops proving that every replay-removed path is absent. It proves "absent, or only the authorized package".
  - The file is not certification-digested (its `tests_modified_since_phase_start` range ends at the certifying
    commit). It is not a regen candidate or a WOUT path.
  - Ruling needed.
- **Recommended:** re-baseline ENVIRONMENTAL. F4a is a sound alternative for the developer to weigh.

**#5 `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`** (shard 6) and
**#6 `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`** (shard 6)
- **E:** `assert True is False` / `where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence').exists`
  at `:315` (#5) and `:448` (#6). Every earlier assertion passes. The shadowed-import lead is confirmed **not** the
  cause: `:443-447` pass.
- **Fix blocked:**
  - `tests/test_demo1a_certification_replay.py` is in the `replay_proof` group of
    `docs/demo1a/DEMO_1A_CERTIFICATION.json` at git_blob `4f88a9c416a244d5b96a8611999c2dc8faee238b`, which equals
    `HEAD:tests/test_demo1a_certification_replay.py`.
  - `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` (`:606-626`) asserts
    that the HEAD blob equals the measured-commit blob.
  - Any edit turns that test red, and the certification record is never-edited (R65-02, `docs/demo1a/**`).
- **Prior rulings:** F02/F09 "Accept"; Phase 50 "Keep as expected (Recommended)".
- **Cause class:** ENVIRONMENTAL.
- **Recommended:** re-baseline ENVIRONMENTAL, both.

### Cluster REFLOG (origin/main reflog 0 bytes) -- #9, #10, #11, #12

The measured facts behind all four:
- `.git/logs/refs/remotes/origin/main` is 0 bytes. Every file under `.git/logs/refs/remotes/origin/` is 0 bytes,
  with mtime 2026-11-26 20:42.
- `git rev-parse refs/remotes/origin/main` = `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` = `ORIGIN_MAIN_COMMIT`.
- The HEAD reflog starts at 2026-10-27 22:33, so git reflog expiry has run.
- No `gc.*` or `maintenance.*` config is set. Git is now 2.56.1.

The first truncation is recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json`: 2026-09-27 13:40:06,
cause "Unknown", likely auto gc. That record carries the developer instruction that "no reflog line is recreated: a
reconstructed entry would be fabricated evidence. The REF layer's refusal ... is left in force."
- The ref did not move, so this is no fetch, and not the 83-commit divergence:
  `test_no_origin_main_only_commit_is_reachable_from_head` and `test_the_origin_only_walk_agrees_with_git_rev_list`
  are not red.
- [VERIFIED: read-only git; record read]

| # | Node | E line | Where |
|---|------|--------|-------|
| 9 | `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record` (shard 3) | `the reflog line carries no identity segment, so this sweep has nothing to do` / `assert ''` | `:1151` |
| 10 | `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim` (shard 3) | `assert False is True` (`all_layers_hold`) | `:524` |
| 11 | `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch` (shard 3) | `assert None is not None` (the `ref_value` assert at `:488` passes) | `:491` |
| 12 | `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build` (shard 5) | `At index 4381 diff: b'f' != b't'` | `:750` |

- **#12 measured in memory:** `66-research/probe_recon.py` builds the record fresh. The committed file is 819249 bytes
  and the fresh one 819030. The only diff hunk is the REF layer: `holds true->false`, `reason null->
  "REFLOG_UNAVAILABLE"`, `newest_reflog_entry {...}->null`, `all_layers_hold true->false`. The committed record is
  `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`, never-edited.
- **Prior rulings:** DI-28-SUITE-01, Phase 50 "Keep as expected (Recommended)", F04/F05/F06/F11 "Accept".
- **Cause class:** ENVIRONMENTAL (git housekeeping removed the pinned evidence).
- **Candidate fixes:**
  - (a) Recreate the reflog line. That is fabricated evidence (record above) and an agent ref/reflog write
    (D66-03). Not offered.
  - (b) Change the REF layer to accept REFLOG_UNAVAILABLE. That edits `src/hayes_verify/demo1a_readonly_proof.py`,
    which is never-edited.
  - (c) Test-side fixture substitution. That stops proving no fetch happened, which is the whole purpose of the tests.
  - (d) Re-record the committed record. That edits `docs/demo1a/`, which is never-edited.
- **Recommended:** re-baseline ENVIRONMENTAL, all four.

### Cluster PROFILE (stale pins vs committed modules) -- #7, #8 (both shard 5, inside the 65.1 TARGETED set)

**#7 `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`**
- **E:** `assert 62 == 60` (`len(outside)`) at `:1160`.
- **Measured:** the outside-glob set holds 61 tracked modules plus 1 untracked, `src/hayes_verify/evaluator_registry.py`.
  That file is Wave 2D work, untracked since 2026-08-13, and the test's disk glob counts it.
- **History:** pin 59->60 at `894ff8cf0d` (45-02, 2026-11-01). The tracked count was 59 then, so **the pinned 60
  already counted the untracked file**. `ems_v2_decision_reader.py` (61-01) brought tracked to 60.
  `ems_v2_run_records.py` (62-03 `adcb1c1c74`, 2026-11-23) brought it to 61. So the test is red in a clean clone too
  (61 vs 60). That matches 64-RESEARCH's clean-clone "green at f46c390cc9, red since adcb1c1c74".
- **Cause class:** STALE_PIN (a committed module not added) plus worktree dependence (an untracked file counted).
- **Prior rulings:** F03 "Accept: module_scope_figures"; earlier disclosed, not ruled (`63-RULINGS-PLAN.md`).
- **Candidate fix F7a (rehearsed in memory, all assertions hold):**
  - Restrict `globbed`, `outside` and `all_source` in this one test to the names tracked at HEAD.
  - Change `60 -> 61`.
  - Add `"ems_v2_run_records.py"` to `new_since_phase_23`, which keeps `35`.
  - It stops proving that an *untracked* module under `src/hayes_verify/` moves the figure. The tripwire still fires
    on any new committed outside-glob module.
  - F7b (pin 62) is rejected: worktree-dependent, red in a clean clone.

**#8 `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`**
- **E:** `Extra items in the left set: 'ems_v2_decision_reader.py'` at `:1052`.
- **Measured:** `_assigns_an_outcome` (`:563-584`) matches a non-docstring string constant in `CONTROL_OUTCOMES`. The
  decision reader carries `"NOT_APPLICABLE"` in `EXPECTED_RESOLUTION`
  (`src/hayes_verify/ems_v2_decision_reader.py:90-96`). That is a 2.0.3 *applicability result* that shares a name
  with the demo1a control outcome. The source comment says "No result is ever built from it".
- **Since:** 61-01 `75980ad9d9` (2026-11-21).
- **Cause class:** STALE_PIN (a detector name collision, not a code defect).
- **Prior ruling:** F10 "Accept the new outcome".
- **Candidate fix F8a:** add `"ems_v2_decision_reader.py"` to `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (`:547-560`) and
  change `10 -> 11`. It stops the tripwire firing if the decision reader later really assigns control outcomes.
  - F8b (narrowing `_assigns_an_outcome`) is not recommended. That helper is imported by
    `test_demo1a_control_collectors.py`, `test_demo3_module_surface.py` and `test_demo3_fixture_run_launcher.py`.
- **Pinned files for both:**
  - `tests/test_demo1a_profile_boundaries.py` is not a regen candidate, not a WOUT path, and not certification-digested.
  - It is a `_MODULE_NAME_HOMES` entry of `tests/test_demo1b_consumption_record.py` (`:913-920`). So
    `test_demo1b_consumption_record.py`, already in TARGETED, must stay green.
  - Function names must not change: `tests/test_suite_shard_completeness.py` `removed_tests`.
- **Forward note:** Phase 68's new fetch-command module (outside the glob) will move #7 again, and that phase must
  name it.
- **Recommended:** fix F7a and F8a (one plan, one file).

### Cluster SHARD -- #13 `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (shard 3)

- **E:** `shard counts sum to 8863, not 9387` at `:396`.
- **Cause:** the S2 ruling `"Minimal: shard-6 and the sum"` (`64-SUITE-RULINGS.md` § S2) set shard-6 to 3371 and
  `unsharded_collected` to 9387, but left shards 1-5 at 46/1493/1151/1497/1305.
  - The developer chose Minimal knowing it left this node red. The option text named the node.
  - The rejected `"Numbers only, all six (Recommended)"` would have made it green.
- **Measured now:**
  - `count_problems` reports only the sum.
  - AST floors are 19/786/1102/897/806/1761. Every recorded count clears its floor; shard-3 has headroom 49.
  - A whole-tree `--collect-only` at HEAD collects **9426**. By shard: 57/1534/1628/1498/1305/3404.
- **Cause class:** STALE_PIN (ruled minimal edit).
- **Prior rulings:** Phase 63 F2 "Carry red to Ph 64 (Recommended)"; S2 "Minimal".
- **Candidate fix F13a ("numbers only, all six"):** re-record all six `collected` and `unsharded_collected` from one
  collect-only, measured at the **final** Phase 66 test tree (after the registry test file exists). Seconds and files
  are unchanged.
  - It stops proving nothing.
  - It is fragile: every later test added in Phases 67-69 re-reds it unless that phase re-records.
- **Readers of `tests/suite_shards.json`** (all must be in the phase-end compare):
  - `test_suite_shard_partition`, `test_suite_shard_six_tools`, `test_suite_shard_six_measurement`,
    `test_suite_shard_completeness`, `test_suite_shard_signed_list`, `test_suite_shard_phase45_measurement`,
    `test_demo3_debt_pins`, `test_demo3_debt_suite_measurement`, `test_v61_closing_packet`, `test_v62_closing_packet`.
  - The non-partition readers read the manifest **at fixed commits** (`BASE_COMMIT`, `RUN_COMMITS`, `OPENING_COMMIT`)
    or only its seconds. So a numbers-only edit is predicted not to move them. [VERIFIED by code reading; must be
    rehearsed]
- **Recommended:** fix F13a, in the same commit as the registry row (one manifest edit).

### Cluster V62 PACKET -- #14, #15 (both shard 3, inside the 65.1 TARGETED set)

**#14 `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`** and
**#15 `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`**
- **E (#14):** `At index 2006 diff: b'2' != b'e'` at `:1326`. At F the right byte was `b'9'`: the blob id moves with
  each entry edit.
- **E (#15):** `code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD`
  (2 items) at `:1349`.
- **Measured:**
  - The only diff is `55-REVIEW-PACKET.md:28-29`: `run_service_entry.py@25030a9006` (packet) vs `@e7002ed692`
    (HEAD).
  - The **values are unchanged**: `exit_codes = 0,30,31,32,33,34,35,36`, `exit_code_count = 8`.
  - `code_figure_lines(commit)` and `packet_problems(..., commit=...)` already take a commit. `head_inputs()` already
    reads the carry texts at `packet_commit()` (`658444f155`).
- **Rehearsed in memory:** `packet_problems(text, inputs=..., commit=packet_commit())` is `[]`. `render_packet` with
  `render_code_section` bound to `packet_commit()` equals the committed text.
- **Cause class:** TEST_DEFECT. A closed record is compared with live HEAD code.
- **Prior rulings:** R64-03 "Keep old / Stop only (Recommended)". That ruling did **not** select "Also offer a logic
  fix ... pinning the render to the packet's commit".
  - D64-10: "The closed packet records under `.planning/phases/55-*` are never edited."
  - WOUT P01 "Keep old (Recommended)".
- **Candidate fix F14a:** pin the code section to `packet_commit()` in the render and in the sweep. That is a test-logic
  change in `tests/v62_closing_packet.py` and/or `tests/test_v62_closing_packet.py`.
  - The second file is WOUT P01's path (kind `packet`, `edits []`). It is not a regen candidate.
  - It stops proving that the closed v6.2 packet's Q11 code figures still describe HEAD's entry module. That property
    is arguably wrong for a closed record.
  - The packet itself is untouched (D64-10).
  - The ruling must expressly supersede R64-03 for Phase 66.
- **F14b (re-render 55-REVIEW-PACKET.md):** rejected (D64-10). It is also not durable: Phase 67 may edit the entry.
- **Recommended:** fix F14a (one plan).

### Summary table

| # | Node (short) | Shard | Cluster | Cause class | Recommended disposition | Pinned files touched by the fix |
|---|---|---|---|---|---|---|
| 1 | source_classifier::candidate_source | 6 | EMS | ENVIRONMENTAL | re-baseline | -- |
| 2 | demo0_summary::stale_provenance | 2 | EMS | ENVIRONMENTAL | re-baseline | -- |
| 3 | demo0_summary::every_provenance | 2 | EMS | ENVIRONMENTAL | re-baseline | -- |
| 4 | cert_gate_record::replay_output | 3 | EVIDENCE | ENVIRONMENTAL | re-baseline (F4a offered) | F4a: `tests/test_demo1a_certification_gate_record.py` (not digested) |
| 5 | cert_replay::each_golden | 6 | EVIDENCE | ENVIRONMENTAL | re-baseline (fix blocked) | would move `DEMO_1A_CERTIFICATION.json` blob pin -> blocked |
| 6 | cert_replay::shadowed | 6 | EVIDENCE | ENVIRONMENTAL | re-baseline (fix blocked) | same as #5 |
| 7 | profile_boundaries::module_scope | 5 | PROFILE | STALE_PIN + worktree | fix F7a | `tests/test_demo1a_profile_boundaries.py` |
| 8 | profile_boundaries::routing_exemptions | 5 | PROFILE | STALE_PIN | fix F8a | same file |
| 9 | readonly_proof::no_reflog_identity | 3 | REFLOG | ENVIRONMENTAL | re-baseline | fix needs never-edited src/docs |
| 10 | readonly_proof::layers_hold | 3 | REFLOG | ENVIRONMENTAL | re-baseline | same |
| 11 | readonly_proof::origin_main_ref | 3 | REFLOG | ENVIRONMENTAL | re-baseline | same |
| 12 | reconciliation::fresh_build | 5 | REFLOG | ENVIRONMENTAL | re-baseline | `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (never-edited) |
| 13 | shard_partition::collected_counts | 3 | SHARD | STALE_PIN | fix F13a | `tests/suite_shards.json` (pinned, ruled per file; supersedes S2) |
| 14 | v62_packet::render | 3 | V62 | TEST_DEFECT | fix F14a | `tests/v62_closing_packet.py` / `tests/test_v62_closing_packet.py` (WOUT P01; supersedes R64-03) |
| 15 | v62_packet::every_sweep | 3 | V62 | TEST_DEFECT | fix F14a | same |

None of the 15 test files is a regen candidate. The candidates are the 15 paths of `_WHOLE_OWNER ∪ module_paths() ∪
{ENTRY_SOURCES}`: 13 `tests/test_run_service_*.py`, the ems_v2 package golden and `TERMINAL_RECORD_GOLDEN.json`. No
fix touches `.gitignore`, a golden, one of the 45 run-service byte pins, `tests/suite_estimates.json`, or a v6, v61 or
v62 closing-packet *input*. [VERIFIED: in-memory listing]

## Clusters and dependencies

- **One cause, several nodes:**
  - EVIDENCE covers #4-#6, REFLOG #9-#12, EMS #2/#3 (#1 reads EMS by another path), PROFILE #7/#8 (one file) and
    V62 #14/#15 (one fix).
  - A fix in a cluster is still ruled per test. #10 cannot go green alone: it depends on #11's REF layer.
- **#13 depends on every new test node in Phase 66.**
  - With F13a, the counts must be measured after the registry test file (and any fix-added test) is final.
  - The registry row and the count edit are **one** manifest edit, in the same commit as the new test file
    (precedent R62-01: "in the same commit as the file").
  - If #13 is re-baselined, only the row goes in. The failure text stays `sum to 8863, not 9387`, and shard-6's
    floor (1761 + k) stays far below 3371.
- **F7a/F8a share a file.** Do them in one plan, and rehearse both together.
- **F4a must not reuse fenced literals.** The consumption-record sweep (q) refuses a `.json` record-name literal or a
  run-directory literal outside its homes.
- **#5/#6 (blocked) and #4 (fixable) share a cause.** A split disposition is allowed (per test), but the checkpoint
  must say so.
- **Phase 67/68 coupling:**
  - An edit to `run_service_entry.py` does not re-red #14/#15 under F14a. It would under F14b.
  - A new outside-glob src module (Phase 68 fetch) re-reds #7.
  - A new test file re-reds #13 under F13a.
  - Each later phase must name these.

## Ruled-reds registry (D66-01/02) -- proposal

**Location and format:** `.planning/v6.6-RULED-REDS.json`, a milestone-level file, so Phase 69 finds it without a
phase path.
- UTF-8, LF only, canonical: `json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"`.
- It is generated by a scratch script from the verbatim rulings record and the diagnosis record, never hand-typed.
- JSON rather than markdown, because three consumers parse it: the test, the compare, and Phase 69's classifier.
- `.planning/*.json` is safe: no test walks `.planning/` (grep of `tests/*.py`: none). The lint gate trips only on a
  tracked `.py` outside `scripts/` (`planning-py-file-breaks-lint-gate`). The key-material sweep is scoped to 13
  phase-1 files.
- Under CHECK66 a new `.planning/` path is allowed unless it is never-edited.

```json
{
  "baseline": {"path": ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt", "sha256": "<BASE65 sha256>"},
  "record_kind": "V66_RULED_REDS",
  "rows": [
    {
      "cause_class": "ENVIRONMENTAL",
      "cluster": "REFLOG",
      "disposition": "REBASELINED",
      "evidence": "origin/main reflog 0 bytes; ref == ORIGIN_MAIN_COMMIT; DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json",
      "expected_outcome": "FAILED",
      "node": "tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
      "ruling_id": "R66-C11",
      "selected_label": "<verbatim>"
    }
  ],
  "rulings_record": ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-RULINGS-CHECKPOINT.md",
  "schema_version": 1
}
```

- `disposition` is in {`FIXED`, `REBASELINED`}. `expected_outcome` is `PASSED` for FIXED and `FAILED` for
  REBASELINED. `cause_class` is in {`ENVIRONMENTAL`, `STALE_PIN`, `TEST_DEFECT`, `CODE_DEFECT`}. Every row carries a
  `ruling_id`, FIXED rows too, because every fix is ruled (D66-03/05).
- FIXED rows also carry `fix_commit` (40-hex), filled by the registry plan from `git log`.

**Parsing test:** `tests/test_v66_ruled_reds.py`. Proposed node ids, to pre-register in the plan:
- `::test_the_record_is_canonical_json_with_the_closed_key_set`
- `::test_the_record_holds_exactly_the_fifteen_phase_65_prior_nodes`. It reads the 15 `CLASS PRIOR` lines of
  `65-WREG-RESULT.md`.
- `::test_every_row_is_fixed_or_rebaselined_with_a_ruling_id` (SC3: 15 rows, no "expected" without a ruling).
- `::test_every_ruling_id_resolves_to_a_verbatim_selection_naming_its_node`. It checks the `## R66-Cnn` heading, the
  `**Option selected (verbatim):**` line, and that the label prefix agrees with the disposition.
- `::test_an_environmental_row_carries_evidence`
- `::test_the_record_check_is_load_bearing[<plant>]`, with in-memory plants `fourteen_rows`, `sixteen_rows`,
  `duplicate_node`, `foreign_node`, `expected_disposition`, `missing_ruling_id`, `unknown_ruling_id`,
  `label_disagrees`, `non_canonical_bytes`. Each asserts its exact problem message. Do this in memory: the classifier
  denies on-disk disarm legs.

That is 5 + 9 = 14 nodes. All are NEW and PASSED at the phase end.
- Write the test RED-first against an absent record: a named problem, not an ImportError ("Executors substitute
  ImportError for RED").
- No variable named `monkeypatch` except as a fixture parameter, and no `_state_of`/`_tree_state` names: the
  consumption-record sweep bans rebinding them.

**New file in the shard partition (measured):**
- `test_every_test_file_is_assigned_to_exactly_one_shard` requires every `tests/**/test_*.py` on disk to be in
  exactly one shard's sorted `files` list. So the new file **must** get a manifest row.
- No HEAD test requires a `tests/suite_estimates.json` entry. The estimates test only refuses an entry for an
  *unknown* file.
- The procedure (`SUITE-SHARD-PROCEDURE.md:98-108`) says a new file goes to the lightest shard (and gets an estimates
  entry). The lightest is shard-6 at 2923.06 s, with room: floor 1761 vs recorded 3371.
- Precedents R59-01/R62-01 appended rows only (shard-3, sorted insert) and added no estimates entry.
- **Recommend:** one line `"tests/test_v66_ruled_reds.py",` at its sorted position in shard-6, between
  `tests/test_v62_closing_packet.py` and `tests/test_v6_closing_gate.py` (`'6' < '_'`). No estimates entry, following
  R62-01. Put this to the developer as its own per-file item (D66-05) with the R62-01 row form, and note the
  procedure deviation. **Alternative:** host the tests in an existing unpinned file, which avoids the manifest edit.
  The only plausible host is unrelated (e.g. `tests/test_run_service_applicability_pin.py`), so this is not
  recommended.
- `tests/suite_estimates.json` stays untouched in every option.

**Consumers:**
- The phase-end compare loads the record. REBASELINED nodes must be FAILED in both BASE65 and the run. FIXED nodes
  must be CHANGED FAILED->PASSED. The 15 listed ids must equal exactly the 15 BASE65 FAILED ids.
- Phase 69's classifier uses the same rule. Any red not listed is a STOP. A listed REBASELINED node that passes is
  CHANGED and a STOP.

## Phase 66 seam (D65-07) -- measured

**Required form** (`v6.6-DISPATCH-RULE.md` § Phase seams; `parse_seams` in CHECK66):
- Exactly three lines: the heading `## Seam -- Phase 66`, a `- existing: ` line, then a `- new: ` line.
- Each value is `none` or backticked paths joined by `, `.
- The next line must be blank or end of file.
- No never-edited path may be named.
- Append it at the end, preceded by an `## Amendment -- ...` paragraph (precedent 65.1-01). The file must stay LF
  (`R.prefix` refuses a CR byte); the pinned first 11308 bytes are unchanged.

Candidate (maximal; fix plans use only the subset their rulings select):

```
## Seam -- Phase 66
- existing: `tests/suite_shards.json`, `tests/test_demo1a_certification_gate_record.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_v62_closing_packet.py`, `tests/v62_closing_packet.py`
- new: `tests/test_v66_ruled_reds.py`
```

**Measured in memory** (`66-research/seam_probe.py`; the rule file sha256 `559f04b8...8891` is unchanged before and
after):

| Run | Default | `--self-test` |
|---|---|---|
| real rule (now) | `PLANS 13`, `PROBLEMS 0` | `SELF-TEST 57/57` |
| real + candidate seam | `PLANS 13`, `PROBLEMS 0`; `check_rule` `[]`; `parse_seams` -> 65, 65.1, 66 | **`SELF-TEST 56/57`**: `CASE rule appended Phase 66 seam -> no problem FAIL` |

**So adding the seam needs a self-test change** (ruled, like R65-E5 / case 416).
- Three self-test cases append a literal `## Seam -- Phase 66`: `rule appended Phase 66 seam -> no problem`, the
  `R.seam` negative, and `rule seam naming a never-edited path -> R.seam`. Once the real heading exists:
  - the first fails ("seam heading appears twice");
  - the never-edited case **passes vacuously**. Its only problem becomes `phase 66: seam heading appears twice`,
    because `parse_seams` `continue`s before the never-edited check (measured).
- **Rehearsed change** (`66-research/selftest_rehearse.py`):
  - Move all three to an unused id (`69.9`).
  - Add one control: `rule duplicated Phase 65 seam heading -> R.seam`, asserting `appears twice`.
  - Result: `SELF-TEST 58/58` on both the real and the seam-appended rule; the default stays `PLANS 13 PROBLEMS 0`.
  - With `69.9` the never-edited case reports `seam lists never-edited path .gitignore`, so it is no longer vacuous.
- Phases 67-69 hit the same trap. A computed-free id (the first of a fixed candidate list not in
  `parse_seams(real_text)`) is the robust variant.
- The rule and check files are **not** in the V66BASE tree, so CHECK66 treats edits to them as new `.planning/`
  paths. They need no seam entry. `tests/suite_shards.json` is in the base and needs the seam.
- **Timing:** D65-07 says the seam is appended by ruling "before their first plan". Recommend a planning ruling
  (R66-01: the seam text; R66-02: the check-case change), asked by the orchestrator before execution. Plan 66-01
  then applies both, the 65.1-01 precedent. Fix plans list only the ruled subset.

## Phase-end compare (D66-06)

**Base set:** the 65.1 TARGETED set (49 files: 39 `tests/test_run_service_*.py` plus 10 `TARGETED_NAMED`), which
already contains #7, #8, #14 and #15. Widen it to **TARGETED66**:
- the 11 other red node ids, as exact node ids (not whole files): #1, #2, #3, #4, #5, #6, #9, #10, #11, #12, #13;
- the whole file of every test file a Phase 66 plan edits: `test_demo1a_profile_boundaries.py` and
  `test_v62_closing_packet.py` are already in; add `test_demo1a_certification_gate_record.py` (64 base nodes) if F4a
  is ruled;
- every reader of an edited data file: if `suite_shards.json` changes, the 8 shard and debt readers (156 base nodes);
  v61/v62 are already in;
- `tests/test_demo1a_certification.py` (17), to prove the digest pin did not move;
- `tests/test_v66_ruled_reds.py` (NEW).

BASE65 is restricted to these nodes. Measured: BASE65 parses to 9395 nodes with 15 FAILED and 1 SKIPPED. HEAD
collect-only gives 9426 = 9395 + the 31 nodes 65.1 added.

**Derivation:** derive `66-NN-compare.py` from `65.1-08-compare.py` (sha256 `1700f10b...0600`) by exact, digest-checked
byte replacements (the 65.1-08-derive pattern). Changes:
1. Replace `TARGETED_NAMED` with the TARGETED66 files, and add `TARGETED_NODES` (the 11 ids). `_targeted_files`
   stays; base and run restriction accept `file in files or node in TARGETED_NODES`.
2. Load `.planning/v6.6-RULED-REDS.json` and check it as the registry test does.
3. Expected: CHANGED == {FIXED rows}, each `FAILED -> PASSED`. Every REBASELINED row is FAILED in base and run. NEW ==
   the 31 65.1 ids + the 14 registry ids + any fix-added ids, all PASSED. GONE == empty.
4. Keep `RUN_NODES_OUTSIDE_TARGETED` as a hard refusal.

Pre-register the whole compare output in the plan (`expect.py` -> `EXPECT_OK`).

| Disposition mix | Expected CHANGED (FAILED->PASSED) | Ruled reds (FAILED) | Run summary failed count |
|---|---|---|---|
| Recommended (fix 7, 8, 13, 14, 15) | 5 | 10 (1-6, 9-12) | 10 |
| Recommended + F4a | 6 | 9 | 9 |
| All re-baselined | 0 | 15 | 15 |
| Fix 7, 8, 14, 15 only (13 re-baselined) | 4 | 11 | 11 |
| Any unruled test | -- (phase pauses; no compare) | -- | -- |

Any other CHANGED, GONE or unexpected NEW node is a STOP, put to the developer per test.

## Checkpoint shape (D66-04, D66-05)

**One question per test**, asked in the orchestrator's own `AskUserQuestion`. The tool allows at most 4 options per
question; "Other" is automatic. Batch about 4 questions per call, grouped by cluster for reading. Each node gets its
own ruling line.

Question template (fix available):
> "R66-C07, tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set (66-DIAGNOSIS.md
> #7): FAILED at F, F641, BASE65 (`assert 62 == 60`). Cause (STALE_PIN + worktree): ems_v2_run_records.py (62-03) never
> added; untracked Wave 2D evaluator_registry.py counted by the disk glob. Prior: F03 'Accept'. Fix, re-baseline, or
> leave and pause?"

Options:
- `Fix F7a (Recommended)`: "Applies exactly diff sha256 <...> to tests/test_demo1a_profile_boundaries.py: tracked-only
  names, 60->61, ems_v2_run_records.py into new_since. Stops proving: an untracked src module moves the figure."
- `Re-baseline: stale pin`: "Registry row REBASELINED, cause STALE_PIN; the test stays as written."
- `Leave and pause`: "No change; the phase pauses (SC2)."

For a test with no sound fix (e.g. #11), offer only `Re-baseline: environmental (Recommended)` and `Leave and pause`.
State why the fix is not offered, as R64-03 did.

**Per-file items (D66-05), each its own question:**
- the `tests/suite_shards.json` edit: row form, shard-6 vs shard-3, and counts F13a;
- the `tests/v62_closing_packet.py` / `tests/test_v62_closing_packet.py` logic change, expressly superseding R64-03
  for Phase 66;
- the F4a edit, if offered.

The seam text (R66-01) and the CHECK66 case change (R66-02) are planning rulings, asked before 66-01.

**Rehearse the answered record before asking** (the Phase 39 lesson: 19 of 40 gate tests failed once answered):
- The registry test and the compare are built before the checkpoint, in scratch.
- Run their check functions in memory over synthetic answered records for every reachable mix: all fixed, all
  re-baselined, the recommended mix, the mix with F4a, one with a label that disagrees with its disposition, and a
  partial ruling (must report the unruled nodes).
- Record each result in the diagnosis record.
- Use per-agent scratch prefixes.
- The checkpoint record carries the verbatim question, options and selection. It is committed alone. A partial ruling
  closes only what it names; ask again for the rest ("A ruling covers only what its question named").

## Recommended plan split and waves

| Wave | Plan | autonomous | Files (outside `.planning/`) | Content |
|---|---|---|---|---|
| 0 (planning) | -- | orchestrator | -- | R66-01 seam text, R66-02 CHECK66 case change: verbatim rulings before 66-01 |
| 1 | 66-01 | true | none | Append the Phase 66 seam + amendment; apply the rehearsed self-test change (58/58); gate CHECK66 |
| 2 | 66-02 | true | none | `66-DIAGNOSIS.md`: 15 rows, E lines with source sha256s, causes, evidence, candidate fixes with exact diffs + sha256 + "stops proving", in-memory rehearsals of every fix and of the answered-record forms. Optional: one background `-vv` run of #2/#3 for the 3-item list (the test reads `../ems` itself, read-only, as every run does) |
| 3 | 66-03 | **false** | none | Blocking `checkpoint:human-verify`: one question per test + the per-file items; writes `66-RULINGS-CHECKPOINT.md` verbatim, committed alone. Pauses on any unruled test |
| 4 | 66-04 | true | `tests/test_demo1a_profile_boundaries.py` | F7a + F8a (if ruled) |
| 4 | 66-05 | true | `tests/v62_closing_packet.py` and/or `tests/test_v62_closing_packet.py` | F14a (if ruled) |
| 4 | 66-06 | true | `tests/test_demo1a_certification_gate_record.py` | F4a (only if ruled) |
| 5 | 66-07 | true | `tests/test_v66_ruled_reds.py` (new), `tests/suite_shards.json` | Registry JSON (generated), parsing test RED-first, then green, shard-6 row + F13a counts from one collect-only at the final tree |
| 6 | 66-08 | true | none | Derive compare/expect, one background TARGETED66 run, compare, `EXPECT_OK` |

Wave-4 plans touch disjoint files but must run **sequentially**: the guard denies concurrent pytest, and the
fixed-basetemp collision applies. Plans for tests ruled re-baseline are dropped, not written. 66-07 must follow every
fix plan, because the counts need the final tree.

## Standard Stack

No new libraries. Everything uses the repo's existing tooling.

| Tool | Version (measured) | Purpose |
|---|---|---|
| `./.venv/Scripts/python.exe` | 3.12.10 | every script and pytest run |
| pytest | 8.4.2 | targeted runs with `-q -rA -p tests.aa4_suite_netblock` |
| ruff | 0.16.3 | lint of edited files only |
| git | 2.56.1.windows.1 | read-only verbs only |
| CLASS65 `parse_baseline` / `parse_output` / `file_of` / `counts_agree` | `65-WREG-CLASSIFY.py.txt` | node parsing for compare scripts (never re-implemented) |

## Package Legitimacy Audit

Not applicable: this phase installs no external package. No slopcheck run was needed.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Parsing pytest output / BASE65 | a regex over `PASSED|FAILED <id>` | CLASS65 `parse_baseline`/`parse_output` via exec | measured: a naive regex mis-parses parametrized ids with spaces (it gave 9317 nodes vs CLASS65's 9395) |
| TARGETED compare | a new compare script | byte-replacement derivation of `65.1-08-compare.py` with digest checks | house pattern; pre-registered `EXPECT_OK` |
| Shard counts | the shard sum as `unsharded_collected` | one whole-tree `--collect-only` | `test_unsharded_collected_is_the_collect_only_count_not_the_shard_sum` |
| Ruling text | agent paraphrase | verbatim question, options and selection, committed alone | CLAUDE.md § Human checkpoints |
| "Prove nothing was written" (F4a) | an existence check | the `_tree_state` before/after pattern (`test_demo1b_consumption_record.py:70-78`), under a new name (the name `_tree_state` is rebind-banned) | existing idiom |
| Registry bytes | hand-typed JSON | generated canonical JSON plus a canonical-bytes assertion | prevents drift |

## Common Pitfalls

### Pitfall 1: Byte-pin and digest traps
**What goes wrong:** a "fix" edits a file whose blob is pinned elsewhere. **Seen here:** `test_demo1a_certification_replay.py`
-> `test_every_digest_matches_the_committed_blob_at_head`. **Avoid:** before planning any test edit, grep
`docs/demo1a/DEMO_1A_CERTIFICATION.json`, `64-WOUT-EDITS.json` and the regen candidate list. Include the pin-holder
test in TARGETED66.

### Pitfall 2: The consumption-record sweep
**What goes wrong:** a new or edited test contains `"CONSUMPTION" + ".json"`, `"AUDIT" + ".md"` or
`"demo1b-" + "riskmvp-"` as a literal, or rebinds `monkeypatch`, `_state_of` or `_tree_state`. **Avoid:** build such
names from fragments, and keep `tests/test_demo1b_consumption_record.py` in TARGETED66. It is already in TARGETED.

### Pitfall 3: Removed or renamed test defs
`tests/test_suite_shard_completeness.py` (`removed_tests`, from the opening commit to HEAD) and
`test_suite_shard_six_tools.py` (asserts the two demo0 defs exist) catch any removed or renamed `def test_*`.
Fixes keep names.

### Pitfall 4: CRLF/LF mix and git decoding
- `ROADMAP.md` is CRLF on disk (3321 CRLF lines). REQUIREMENTS, STATE, the rule file, CONTEXT and `suite_shards.json`
  are LF.
- The rule file must stay CR-free (`R.prefix`).
- Edit by bytes, and measure after every edit.
- `git show` with `text=True` decodes as cp1252: compare bytes or set `PYTHONUTF8=1`.

### Pitfall 5: Piped pytest exit codes
`| tail` reports tail's exit code. Run unpiped into a file, write `$?` to a file, and read pytest's own summary line.

### Pitfall 6: basetemp
Never pass `--basetemp` (the guard denies it; an in-repo basetemp trips the credential sweep and the whole-repo
walkers). Check `ps -W | grep -i venv | grep -ic "pytho[n]"` = 0 before every launch, because the fixed basetemp
collides across sessions.

### Pitfall 7: Crash matrix and discovery tokens
No new `src/hayes_verify/run_service_*.py` (R45-04; four name lists in the crash matrix). No new src module is
proposed, so the Phase 15 discovery-token collision does not arise. If one ever is, run `tests/test_demo0_*.py`.

### Pitfall 8: Worktree-dependent measurements
#7 shows that an agent measuring in this protected worktree pinned a number that counts an untracked file. Pin
tracked-only, or rehearse in a clean clone of the local repo under scratch (Phase 64 S2 "clone delta" precedent).

### Pitfall 9: The self-test vacuity trap
A literal `Phase 66` in CHECK66's self-test passes vacuously once the real seam exists (measured above).

### Pitfall 10: Threat-row audits
- Parse `<threat_model>` from the **last** block, and assert the row count.
- Exclude the threat block itself when checking that a named test exists.
- The plan-checker samples rows, so demand a scripted every-row audit.

### Pitfall 11: Executor hazards
- Executors reach for forbidden git undo verbs. Name the hand-revert path (bytes from a pre-edit backup) in every
  dispatch.
- Compare the full porcelain count (268 now; 16 under `src tests`) after every executor.
- Never `git merge-base` (guard): use `git rev-list HEAD | grep -cx <sha>`.

### Pitfall 12: Stale "known failed" lists
`scripts/suite_shard_tools.py` `KNOWN_FAILED_IDS` / `EXPECTED_FAILED_IDS` and `SUITE-MEASURE-PHASE-55.json` list nine
or eleven of the 15. They are frozen (`scripts/` is never written). The registry supersedes them for v6.6, and must
not be reconciled with them by editing.

## Code Examples

### The seam section (exact form CHECK66 parses)
```
## Seam -- Phase 66
- existing: `tests/suite_shards.json`, `tests/test_demo1a_profile_boundaries.py`
- new: `tests/test_v66_ruled_reds.py`
```

### Rehearsed CHECK66 self-test change (in memory; `selftest_rehearse.py`)
```python
# Three occurrences, inside the self-test only:
#   b"\n## Seam -- Phase 66\n"  ->  b"\n## Seam -- Phase 69.9\n"
# plus one added control, before case "rule malformed seam -> R.seam":
case("rule duplicated Phase 65 seam heading -> R.seam", lambda: any(
    "appears twice" in d for s, d in check_rule(
        real_rule + b"\n## Seam -- Phase 65\n- existing: none\n- new: none\n")))
# measured: SELF-TEST 58/58 with and without the Phase 66 seam
```

### F14a shape (rehearsed; exact diff to be produced by 66-02)
```python
# tests/v62_closing_packet.py render_packet: render_code_section(packet_commit(root)) instead of render_code_section()
# tests/test_v62_closing_packet.py sweep:   p.packet_problems(text, inputs=inputs, commit=p.packet_commit())
# in memory: sweep [] and render == committed packet text
```

## State of the Art (this repo)

| Old approach | Current approach | When | Impact |
|---|---|---|---|
| Hard-coded `KNOWN_FAILED_IDS` in `scripts/suite_shard_tools.py` | Ruled-reds registry JSON + parsing test (D66-01) | Phase 66 | Phase 69 reads the registry, not the scripts list |
| Phase 50 "Keep as expected" per cluster | One ruling per test (D66-04) | Phase 66 | Cluster rulings are evidence only |
| Literal phase ids in CHECK66 self-test | Unused or computed id | proposed R66-02 | Avoids the duplicate/vacuity trap for 67-69 |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | #1's UNRESOLVED is SOURCE_PATH_ABSENT or SOURCE_PATH_GITIGNORED (no `../ems` read made) | Diagnosis #1 | Low: either way environmental; the evidence text in the registry would need the precise code |
| A2 | The middle mismatch item of #2/#3 is `ems_branch`, `ems_latest_tag` or `ems_dirty_path_count` | Diagnosis #2/#3 | Low: the evidence text only; a `-vv` run in 66-02 settles it |
| A3 | The reflog truncation was git auto gc / reflog expiry | REFLOG | Low: the cause is recorded as "Unknown"; disposition unaffected |
| A4 | A numbers-only `suite_shards.json` edit moves no reader except node 13 (code reading: readers use fixed commits or seconds) | SHARD | Medium: rehearse in a scratch clone before the checkpoint, as S2 did |
| A5 | F7a/F8a/F14a turn no other node in their files red (rehearsed on the target nodes' assertions only) | PROFILE, V62 | Medium: 66-02 must rehearse each whole file (e.g. in a scratch clone) |
| A6 | EMS is frozen at 2.0.3 `1544dc1` (from memory, not re-read) | EMS | Low |

## Open Questions (need a developer ruling before or at planning)

1. **Seam timing and content (R66-01).** D65-07 wants the seam before the first plan, but the fix set is known only
   after the checkpoint. Recommend ruling the maximal candidate seam now (above), with fix plans listing only their
   ruled subset. The alternative is to append it after the checkpoint, which would supersede D65-07 for Phase 66.
2. **CHECK66 self-test change (R66-02).** It is needed; without it the self-test is 56/57. Choose the fixed `69.9`
   form or the computed-free-id form.
3. **The shard row form for the new test file.** Shard-6 (procedure: lightest), or shard-3 (R62-01 precedent). No
   estimates entry (precedent), or an entry (procedure). Asked at the checkpoint as a per-file item.
4. **#13 durability.** F13a will re-red on the next test added in Phases 67-69. Should those phases re-record counts
   under a standing rule, or should #13 be re-baselined instead?
5. **#4 split from #5/#6.** F4a is sound but treats the cluster unevenly. The developer may prefer to re-baseline all
   three.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| venv Python | all | yes | 3.12.10 | -- |
| pytest | runs | yes | 8.4.2 | -- |
| ruff | lint of edited files | yes | 0.16.3 | -- |
| git (read-only) | ancestry, blobs | yes | 2.56.1 | -- |
| Retained F/F641/BASE65 shard outputs | diagnosis E lines | yes (Temp scratch of earlier sessions; sha256s above) | -- | the 66-02 fresh run (also retained: `66-research/15-out.txt`) |
| `../ems` | read by #1-#3 tests themselves | not touched by agents | -- | a developer `!` command if the precise state is wanted (D50-14 precedent) |

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (testpaths `tests`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <edited file>` (background if over 1 minute) |
| Full suite command | not in Phase 66 (Phase 69); phase gate = the TARGETED66 run |

### Phase Requirements -> Test Map
| Req / SC | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| SC1 | 15 rows with F/F641/BASE65 failure and cause; environmental named | record + script | `66-02` record-check script over `66-DIAGNOSIS.md` (15 ids == the CLASS PRIOR lines) | Wave 0 (66-02) |
| SC2 | fixed nodes PASSED at phase end; re-baselines carry a verbatim ruling; unruled -> pause | targeted + record | TARGETED66 compare `COMPARE_OK` + `EXPECT_OK`; `tests/test_v66_ruled_reds.py::test_every_ruling_id_resolves_to_a_verbatim_selection_naming_its_node` | Wave 0 (66-07, 66-08) |
| SC3 | 15 rows, each fixed or with a ruling ref, no "expected" without a ruling | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v66_ruled_reds.py` | Wave 0 (66-07) |
| SC4 | no `../ems` command; no un-named outcome change | targeted + scan | compare: CHANGED == FIXED rows only, GONE 0; a scratch-script scan `grep -c "\.\./ems"` = 0 over the plan's scripts; the guard hook | Wave 0 (66-08) |
| CHECK66 | every 66 plan passes the dispatch check | script | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` -> `PROBLEMS 0`; `--self-test` -> `SELF-TEST 58/58` | exists (case change in 66-01) |

### Sampling Rate
- **Per task commit:** the edited test file alone (background), plus `tests/test_demo1b_consumption_record.py` after
  any test edit.
- **Per wave merge:** CHECK66 default and self-test.
- **Phase gate:** the TARGETED66 compare `COMPARE_OK` / `EXPECT_OK` before verify.

### Wave 0 Gaps
- [ ] `tests/test_v66_ruled_reds.py`: covers SC3 (and SC2's ruling resolution)
- [ ] `.planning/v6.6-RULED-REDS.json`: generated record
- [ ] `66-NN-compare.py` / `expect.py` in scratch, derived from 65.1-08's
- [ ] the CHECK66 self-test case change (R66-02)

## Security Domain

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 / V3 / V4 | no | no auth surface; read-only GitHub not used |
| V5 Input Validation | yes (registry parsing) | closed key set, enum dispositions, canonical bytes, plants in `test_the_record_check_is_load_bearing` |
| V6 Cryptography | no | sha256 digests only, via `hashlib` |
| V14 Config | yes | CHECK66 seam; never-edited set enforced by `D.never` / `R.seam` |

### Known Threat Patterns (candidate STRIDE rows; each names its check)

| Pattern | STRIDE | Mitigation (named check) |
|---|---|---|
| Agent decides a red is expected | Elevation | `checkpoint:human-verify` in 66-03 (never auto-approved) + `test_every_ruling_id_resolves_to_a_verbatim_selection_naming_its_node` |
| Registry hand-edited after the ruling | Tampering | `test_the_record_is_canonical_json_with_the_closed_key_set` + `test_the_record_check_is_load_bearing[non_canonical_bytes]` |
| `../ems` touched | Tampering | the guard hook's `../ems` denial + per-plan `grep -c "\.\./ems" <scratch scripts>` = 0 (the task creates the scan) |
| Reflog or refs rewritten | Repudiation | `sha256sum .git/logs/refs/remotes/origin/main` = `e3b0c442...b855` and `git rev-parse refs/remotes/origin/main` = `ee9aa255...` before and after each plan |
| An un-named outcome change slips through | Tampering | TARGETED66 compare `COMPARE_OK` with pre-registered `EXPECT_OK` |
| A pinned blob moved | Tampering | `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`, `tests/test_run_service_pins.py`, `tests/test_ems_v2_output_regen.py` in TARGETED66 |
| Wrong interpreter tests the sibling worktree | Spoofing | `./.venv/Scripts/python.exe` only (guard hook); T-1-28 |
| Worktree damage | Tampering | porcelain count = 268 before and after (delta form, R65.1-E7); no banned git verbs (guard) |

## Sources

### Primary (HIGH confidence; read or measured this session)
- `66-research/15-out.txt`: the fresh run, `15 failed in 527.16s`; `extract_e.py` over F, F641, BASE65 and fresh.
- BASE65 shard outputs (sha256 = the BASE65 header); `65-WREG-RESULT.md`; `65-WREG-CLASSIFY.py.txt` (parse_baseline: 9395 nodes).
- `.planning/v6.6-DISPATCH-RULE.md`, `.planning/v6.6-DISPATCH-CHECK.py.txt` (in-memory default and self-test probes).
- `50-XF-DIAGNOSIS.md`, `50-CHECKPOINT-XF.md`; `64-WREG-RULINGS.md`, `64-WREG-RESULT.md`, `64-SUITE-RULINGS.md` § S2,
  `64-WOUT-RULINGS.md` § P01, `64-RULINGS-PLAN.md` § R64-03, `64-CONTEXT.md` D64-10; `62-02-SUMMARY.md` (R62-B1),
  `62-RULINGS-PLAN.md` § R62-01; `63-WREG-RULINGS.md` § F2.
- `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json`; `docs/demo1a/DEMO_1A_CERTIFICATION.json`;
  `.planning/v4.1-DEMO1B-CONSUMPTION.json`; `SUITE-SHARD-PROCEDURE.md` § A new test file.
- The test sources cited by line above; in-memory probes `probe_recon.py`, `seam_probe.py`, `selftest_rehearse.py`
  and the F7a/F14a rehearsals.
- A whole-tree `--collect-only` at HEAD: `9426 tests collected`.

### Secondary
- Memory entries (EMS frozen at 1544dc1; Phase 39 rehearsal lesson; guard-hook behaviours).

## Metadata

**Confidence breakdown:**
- Causes: HIGH. Each one was measured. A1/A2 affect evidence wording only.
- Pin constraints: HIGH. Measured via the digest test, the regen candidate listing, WOUT and the never-edited set.
- Fix rehearsals: MEDIUM. They were in memory against the target assertions; whole-file rehearsal is still to come in
  66-02.
- Seam and self-test: HIGH. Measured in memory with the real check.

**Research date:** 2026-11-27
**Valid until:** the next commit to `src/`, `tests/` or `.git/logs`, or any EMS movement. Re-measure in 66-02.
