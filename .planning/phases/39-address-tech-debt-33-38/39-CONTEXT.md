# Phase 39: Address Tech Debt 33-38 - Context

**Gathered:** 2026-10-12
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 39 delivers (ROADMAP § Phase 39; TD-01..TD-05): every item in the `tech_debt` block of
`.planning/v5.0-MILESTONE-AUDIT.md` (audited 2026-10-12 at `87b5711700`) ends in exactly one of three
states, so v5.0 can close with no unreviewed carried item:
1. **closed**, by a named executable check written in this phase or already in the tree;
2. **ruled**, by a developer ruling that is cited (already given) or given at this phase's checkpoint;
3. **NOT YET RULED**, stated as such and carried forward by name.

Fixed before this discussion and not re-opened:
- **Fixtures only.** CLAUDE.md § Scope governs unamended for v5.0. No run is prepared or started, no
  credential is used, no target repository is contacted, and no agent sends the W1 request.
- **GATE-02 is not re-opened.** The record at R `d667f67bda`
  (`38-CHECKPOINT-RUN-REQUEST-GATE.md`) and `docs/demo3/RUN_REQUEST_RULING_RECORD.json` are never
  rewritten, re-ruled or "re-verified". CLAUDE.md is byte-unchanged; applying the adopted amendment
  belongs to the next milestone's opening.
- **Rulings already given are cited, never re-asked** (D39-19 lists them).
- **Layering is additive.** Certified demo1a/demo1b code, schemas and records, the approved profile,
  both pre-registrations, the three ruling records, the goldens, `.gitignore`, `pyproject.toml` and any
  `conftest.py` stay byte-unchanged. No dependency, no network-capable import, no allowlist growth.
- **Some items cannot be closed on fixtures** and can only be accepted: the four synthetic supplied
  artifacts (030, 052, 062, 075), the unverified real reply shapes for 079 and 013, and the 11 known
  full-suite failures.

Out of scope: re-sharding the suite; fixing G2 or G7 in `src/`; editing the certified git reader;
performing the Phase 35 UAT; any live entry for the `demo3_*` layer; the v5.0 close itself.
</domain>

<decisions>
## Implementation Decisions

D39-01..26 come from 23 answers (the first, a multi-select, gives D39-01..04) the developer gave at the orchestrator's own AskUserQuestion in the main
session on 2026-10-12. The verbatim selections are in `39-DISCUSSION-LOG.md`. Rationale text restates the
option as offered; it is not the developer's own words. **None of these is an acceptance of any debt
item:** acceptance is given only at the D39-17 checkpoint. Items under "Orchestrator notes" were not
asked and are stated so they can be corrected.

### Gaps closed by a new test alone
- **D39-01 G4, the hand-kept seam list.** A test fails when a tests-side `demo3_*` module is missing from
  the banned set that `tests/test_demo3_seam_isolation.py` enforces (`TEST_ONLY_TOPS` names five tops and
  none of the Phase 37 or 38 modules).
- **D39-02 I4, the unapplied output schema.** A test validates the Phase 37 entry's acquisition output
  against `ACQUISITION_OUTPUT.schema.json`, with a negative control.
- **D39-03 CR38R3-W2, the history conditions.** Planted-history tests show each history condition of
  `binding_problems` (R an ancestor of HEAD, one parent, one changed path) can fire.
- **D39-04 The CLAUDE.md citation.** The run request cites the v4.1 Scope amendment by section name only.
  The request's bytes are bound by the gate record and must not change, so the fix is a separate test
  that pins the cited section's digest.

### Gaps closed by a change to tests-side code
- **D39-05 CR38R3-W1 is fixed in the builder.** The on-disk comparison at
  `tests/demo3_run_request_ruling_builder.py:623-625` is made checkout-independent, as 27-21 did for the
  DEMO-0 pins, RED-first with a planted CRLF checkout. `RUN_REQUEST_RULING_RECORD.json` must rebuild
  byte-identical. A moved byte or a forced change to an existing assertion is a developer stop.
- **D39-06 CR38-W3 becomes an allowlist.** A test pins the Phase 38 builders' full import closure to an
  explicit allowlist, as `test_launcher_import_closure_is_allowlisted` does, with a planted negative
  control. The seven `38-SECURITY.md` rows closed on the denylist are corrected through superseding rows
  in Phase 39's own threat model; `38-SECURITY.md` stays byte-unchanged.
- **D39-07 G5 is guarded additively.** `src/hayes_verify/demo1a_git_reader.py` is not edited. A test
  proves every `demo2_*` / `demo3_*` caller of the reader either sets the no-replace environment or binds
  its blob digest, with a planted replace ref as the negative control.
- **D39-08 37-SECURITY gets superseding rows**, as 22-12 did. The unregistered network-loopback threat is
  registered and T-37-90 is corrected through new rows in Phase 39's threat model, each naming an
  existing or newly written test. `37-SECURITY.md` stays byte-unchanged.

### Items not fixed
- **D39-09 G2 and G7 stay under the GATE-02 ruling.** They are CR37-W2 and CR37-W3, ruled "Let stand" at
  CARRIED_WARNINGS. No `src/` change and no parity test; the goldens stay as they are. The disposition
  record cites the ruling.
- **D39-10 CR38R3-W3 gets a written hand-off.** No test change. A hand-off names the "draft authorizes
  nothing" test and what the next milestone's opening must do to it when the adopted amendment is
  appended, so the red is expected.
- **D39-11 The residual is accepted itemised, not fixed.** F10, F12, CR37G-W2, the CTRL-052 disagreement
  proven only by planted facts, and the carried Info findings of all six phases each appear by id in the
  disposition record with their source record, and go to the checkpoint. None is re-triaged first.

### The suite manifest
- **D39-12 The manifest's recorded figures are not touched.** `tests/suite_shards.json` keeps
  `unsharded_collected` 4995, the three `collected` counts and the three `seconds` as the Phase 33
  measurement. A new committed sibling record holds today's figures, dated and bound to a commit.
- **D39-13 The record is written from the Phase 39 close run.** It is the last thing built; the
  three-shard close run stays the orchestrator's.
- **D39-14 A new test reads the sibling record.** It asserts every measured shard is under 7200 s
  (SUITE-01's in-session limit) and reports, without failing, which are over 3600 s. The existing ceiling
  test is untouched, and the disposition record names its limit (it judges the Phase 33 figures only).
- **D39-15 I2: the untracked set is pinned.** A new test names the manifest files git does not track and
  pins them to exactly the current set, with a planted control. The clean-checkout failure itself is
  accepted. The untracked Wave 2D files are never committed.
- **D39-16 SUITE-03 is accepted as a one-time proof.** The sibling record states the unsharded baseline
  is a Phase 33 snapshot and that later closes compare shard runs to the known-failure ids only. No
  unsharded run is made.
- **Re-sharding is not done.** CARRIED_RESHARD was ruled "Let stand" at GATE-02.

### How acceptance is recorded
- **D39-17 A light blocking checkpoint.** A disposition record lists every audit item with its evidence.
  A `checkpoint:human-verify gate="blocking"` task asks the developer through the orchestrator's own
  AskUserQuestion; answers are written verbatim and committed alone. There is no packet built by code, no
  JSON ruling record and no K/R binding test. The checkpoint is never auto-approved and never answered or
  recorded by agent text; an executor that reaches it halts and returns.
- **D39-18 One question per group.** About six to eight questions, each naming every id it covers in the
  question text. Each offers `Accept`, `Not ruling now`, and Other to pull an id out for a fix. A ruling
  covers only what its question named.
- **D39-19 Already-ruled items are cited, with a test.** Each such row quotes the ruling's source file
  and commit, and a test checks that every cited commit exists and every quoted answer matches the source
  bytes. They are not asked again. They are:
  - the five GATE-02 "Let stand" items: CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS
    (CR37-W1..W6, W8), CARRIED_REPAIR;
  - CR37G-W1 Windows-only (`37-EXECUTION-RULINGS.md` E4, "fix W2 now, carry W1 as Windows-only");
  - the in-memory disarm substitution (developer 2026-10-11, "leave it as is, keep going");
  - the 11 known failures ("Record and continue", 2026-10-05);
  - CR34-01..13 (carried by developer ruling 2026-10-05);
  - the Phase 35 findings carried under R35-G4 / R35-G6.
- **D39-20 Pulled items are fixed; the phase closes honest.** An item the developer pulls out gets a gap
  plan before the close run. An item answered `Not ruling now` stays NOT YET RULED in the record, carries
  forward by name, and the phase still closes (as D38-15).
- **D39-21 The seven Phase 38 orchestrator decisions are one question.** A single "let stand" question
  quotes all seven from `38-VERIFICATION.md` disclosure 4, with Other to overrule any one. It asks only
  whether the decisions stand and re-opens no gate answer.

### Bookkeeping and the close bar
- **D39-22 Supersede, never edit.** The disposition record states the current truth for each stale
  statement (`38-VERIFICATION.md` disclosure 8, the missing fingerprint in `36-VERIFICATION.md`, the
  unticked latency box in `34-VALIDATION.md`, the inconsistent SUMMARY frontmatter keys) and names the
  record it supersedes. Shipped records of Phases 33 to 38 stay byte-unchanged, proven by a
  `git diff --quiet` check over them.
- **D39-23 `35-UAT.md` is committed as not performed.** The file is committed unchanged; the disposition
  record states the UAT was not performed. No agent marks any test passed.
- **D39-24 The audit is committed first and re-run at close.** `.planning/v5.0-MILESTONE-AUDIT.md` is
  committed unchanged as Phase 39's first act, so every disposition row cites committed bytes. After the
  close run, `/gsd-audit-milestone` is re-run to a new file that supersedes it.
- **D39-25 The bar is coverage, not the audit's status word.** A named test over the disposition record
  proves every audit item id appears exactly once as closed (naming its check), ruled (citing its ruling)
  or NOT YET RULED. The re-audit may still read `tech_debt`; it may not contain an item absent from the
  record.
- **D39-26 Unattended to the checkpoint.** Planning and execution run without stopping except at the
  acceptance checkpoint and the standing stops of D38-17: a change to a bound record's bytes, a forced
  change to an existing assertion, an edit to a pinned or certified file, and any Critical review
  finding, which is gap-closed before close.

### Requirements and success criteria
Written into `.planning/ROADMAP.md` § Phase 39 and `.planning/REQUIREMENTS.md` on the developer's
selection "Write them as drafted": TD-01 (disposition record), TD-02 (enforcement fixes), TD-03 (suite
measurement), TD-04 (acceptance checkpoint), TD-05 (bookkeeping and hand-off), with four success
criteria.

### Orchestrator notes (not asked; stated so they can be corrected)
- **D39-03 may already be closed.** Found after the discussion: commit `8e4ff75af8` (Phase 38 validation)
  added `test_each_history_limb_of_the_binding_check_is_load_bearing` to
  `tests/test_demo3_run_request_ruling_record.py`, and its message says it closes the test half of
  CR38R3-W2. The audit at `87b5711700` still lists the item as open and says it was not re-run after
  that commit. The researcher must read that test and state which history conditions it covers. Phase 39
  adds only what is missing; if nothing is missing, the disposition row reads closed and names that test.
  The developer was not told this when selecting the item.
- **Order of work.** Audit commit and `35-UAT.md` commit; the fix plans; the disposition record; the
  checkpoint; any gap plan for pulled items; the close run; the measurement record and its test; the
  re-audit. The measurement record's test needs the record, so it lands after the close run. If that
  order cannot be made to work, it is a planning question, not a reason to use an earlier run.
- **The manifest's file lists do change.** The partition test requires every `tests/test_*.py` file to be
  assigned, so each new Phase 39 test file is added to a shard's `files` list, as Phase 38 did. D39-12
  covers the recorded figures only.
- **`REQUIREMENTS.md` was edited in this session.** It is in the covered set of every phase's
  verification report, so the digests of Phases 33 to 38 may now read stale. This is disclosed, not
  recomputed by hand. The TD boxes are ticked by hand, with derivations, before the final verifier run.
- **STATE.md's stale sentences** (Phase 38 security and validation "not yet run") are corrected by hand
  in the normal tracking write; STATE.md is not a shipped phase record.
- **The remaining test-adequacy items** (RED-evidence gaps in 38-05 and two fix-round tests, the seven
  37-04 refusal codes shown load-bearing only in memory, CR38-W6, the 38-10 step order, T-36-182, CR38-W2
  and W8) were not asked one by one. They go to the checkpoint in their groups. On-disk disarm legs stay
  replaced by in-memory `test_<rule>_is_load_bearing` tests, in Phase 39 too.
- **The checkpoint's grouping is the planner's**, pinned by test so each question's id list equals the
  disposition record's rows for that group. Options carry no recommendation label.
- **`.planning/milestone.lock`, `.planning/state.json` and `.gsd/`** are untracked and are not Phase 39's
  to commit.

### Claude's Discretion
- File, module, record and test names; the disposition record's format (a `.md` table, or JSON with a
  rendered view) and where the sibling measurement record lives; the row-id scheme for audit items
  (Phase 14 used fixed `V1-NN` ids so the census could be counted by program).
- How the D39-04 section digest is taken so that unrelated append-only edits to CLAUDE.md do not break it.
- How new test time is placed across the three shards.
- Whether a new `src/hayes_verify` module is needed at all. None is expected; if one is added it needs a
  SEC-23-01 pre-registration and an import-closure test.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### The source list and the rulings
- `.planning/v5.0-MILESTONE-AUDIT.md` — the `tech_debt` frontmatter block is the census; § "Earlier
  findings at HEAD" and § "Phase 38 connections" give the evidence per item. Untracked until D39-24
- `.planning/ROADMAP.md` § Phase 39 — goal, scope line, the four success criteria
- `.planning/REQUIREMENTS.md` — TD-01..TD-05; the out-of-scope table
- `./CLAUDE.md` — the threat-model rule; § Human checkpoints; Environment invariants; § Scope; § Never
  re-open a genuinely-performed checkpoint
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CHECKPOINT-RUN-REQUEST-GATE.md` — the
  performed GATE-02 record, R `d667f67bda`; the five CARRIED_* rulings D39-19 cites. Read, never re-rule
- `.planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md` — E4 (CR37G-W1), and the
  orchestrator decisions the gate ruled on
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-VERIFICATION.md` — disclosures 1, 2, 4
  (the seven orchestrator decisions of D39-21), 6, 7, 8
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q4, Q5, Q6

### Debt-triage and superseding-row precedents (copy the pattern, never edit)
- `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` — a census re-derived against the live tree,
  fixed row ids, supersede-not-edit, the evidence each label must carry
- `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` — how closure was recorded
- `.planning/phases/22-ems-classification-applicability-resolution/22-12-PLAN.md` — superseding threat
  rows that correct an earlier phase's rows without editing them (D39-06, D39-08)
- `.planning/phases/27-certification-the-closing-review-gate/27-21-PLAN.md` — checkout-independent pin
  controls (D39-05)

### Per-item sources
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW.md`, `38-REVIEW-R2.md`,
  `38-REVIEW-R3.md` — CR38-W2, W3, W6, W8; CR38R3-W1, W2, W3
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-SECURITY.md` — the seven rows closed on
  the denylist; T-38-44
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-SUITE-RUN.md` — the Phase 38 close run
- `.planning/phases/37-fixture-end-to-end-package/37-REVIEW.md`, `37-REVIEW-GAP.md`, `37-SECURITY.md`
  (network-loopback flag, T-37-90), `37-VERIFICATION.md`
- `.planning/phases/36-collectors-evaluators-21-controls/36-VERIFICATION.md` — the omitted fingerprint;
  T-36-182
- `.planning/phases/35-acquisition-for-the-four-classes/35-UAT.md` — untracked, 6 of 6 pending (D39-23)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-VALIDATION.md` —
  the unticked latency box
- `.planning/phases/33-governed-suite-runtime-sharded-full-suite/` — CR-33-01..06, IN-01/02
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` — § Re-sharding rule, § Stated limits; the shard
  commands
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`

### Code this phase reads or extends
- `tests/suite_shards.json`, `tests/test_suite_shard_partition.py`, `scripts/suite_shard_tools.py`
- `tests/test_demo3_seam_isolation.py` — `TEST_ONLY_TOPS`, `seam_reach_problems` (D39-01)
- `tests/demo3_run_request_ruling_builder.py` — `binding_problems` and the on-disk read (D39-03, D39-05)
- `docs/demo3/RUN_REQUEST_RULING_RECORD.json`, `docs/demo3/RUN_AUTHORIZATION_REQUEST.json` — bound; bytes
  must not move
- `src/hayes_verify/demo3_fixture_run.py` and its launcher — the entry (D39-02, D39-07); not edited for
  G2 or G7
- `src/hayes_verify/demo1a_git_reader.py` — certified, never edited (D39-07)
- `ACQUISITION_OUTPUT.schema.json` under `docs/demo2/` or `schemas/` (the researcher locates it)

### Pins this phase must not break
- The three ruling-record tests, the goldens and replay tests, `tests/test_demo3_fixture_run_comparison.py`
- `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_layer_hygiene.py`,
  `tests/test_demo3_module_surface.py`, `tests/test_demo3_w1_reach.py`
- The partition test; the line-length carve-out pin; the credential sweep;
  `test_suite_wide_network_capable_imports_are_confined`; the SEC-23-01 outside-glob tripwire; the v4.1
  consumption-record sweep (no `with ... as monkeypatch:` in any test file)
- `tests/test_aa4_run_record_sink.py` (`evidence/`); `tests/test_demo1a_reconciliation.py` (`.gitignore`)
</canonical_refs>

<code_context>
## Existing Code Insights

Measured 2026-10-12 at HEAD `87b5711700`. No `.planning/codebase/` maps exist.

### Reusable Assets
- `tests/test_demo3_seam_isolation.py` — `import_closure` and `seam_reach_problems` already take a
  `forbidden` set; D39-01 and D39-06 can build on them.
- `test_launcher_import_closure_is_allowlisted` and `assert_pure` — the allowlist pattern D39-06 names.
- `tests/demo3_schema_checks.py` — closed-schema helpers for D39-02.
- `scripts/suite_shard_tools.py` — the summary parser and run comparison the measurement record can read.
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` — ancestry checks (the guard denies `git merge-base`;
  use `git rev-list HEAD | grep -cx <K>`).

### Established Patterns
- Every check has a driving test and a load-bearing leg. On-disk disarm edits are refused by the runtime
  classifier, so in-memory `test_<rule>_is_load_bearing` tests are the rule. A moved module or an
  ImportError is not a RED.
- Every `mitigate` threat row names its enforcing test or command. A human checkpoint is a valid
  mitigation only when performed by the human.
- Tracking is written by hand; the guard denies the `state.*` and `roadmap.*` helpers. ROADMAP.md is CRLF
  throughout and REQUIREMENTS.md is LF; edit by bytes.
- Long pytest runs go to the background, pass/fail is read from pytest's own summary line, the full suite
  runs as three serial shards, and no `--basetemp` sits inside the repository.

### Measured facts
- `tests/suite_shards.json`: `manifest_version` 1, `measured` true, `unsharded_collected` 4995; shards
  69 / 86 / 77 files, `collected` 1985 / 1443 / 1567, `seconds` 2375.44 / 2321.62 / 2423.84.
  `CEILING_SECONDS = 3600` in the partition test, which reads only the recorded seconds.
- 232 `tests/test_*.py` files on disk, 219 tracked, so 13 untracked.
- The audit gives 6895 collected (2138 / 2214 / 2543) and Phase 38 close-run seconds 5186 / 4663 / 4711.
- `TEST_ONLY_TOPS` is `demo3_applicability_seam`, `demo3_synthetic_criteria`, `demo3_fixture_content`,
  `demo3_degraded_matrix`, `tests`.
- The on-disk read is `on_disk.read_bytes() != at_ruling` at
  `tests/demo3_run_request_ruling_builder.py:623-625`.
- `35-UAT.md` points at a demo script in an earlier session's scratchpad, which may no longer exist.
- The planner and executor must re-measure these; they are the orchestrator's pre-registration, not
  targets.

### Integration Points
- New: tests under `tests/test_demo3_*` and one for the suite record, each assigned in
  `tests/suite_shards.json`; the sibling measurement record; the disposition record; the checkpoint
  record; the CR38R3-W3 hand-off. One edit to an existing tests-side builder (D39-05).
- After the checkpoint: TD boxes ticked by hand with derivations before the verifier; the re-audit; the
  milestone close follows by hand, as in v2.1 to v4.1.
</code_context>

<specifics>
## Specific Ideas

- The disposition record follows Phase 14's census: fixed row ids in the audit's own YAML order, so a test
  can count that nothing was dropped or reordered.
- Checkpoint questions follow the GATE-02 wording habit: each names what it covers, says the item is not
  a run precondition where that is true, and carries no preference.
- The sibling measurement record says in plain words that the manifest's figures are a Phase 33 snapshot
  and that the existing ceiling test judges only those.
</specifics>

<deferred>
## Deferred Ideas

- **Re-sharding the suite** so each shard measures under 3600 s — let stand at GATE-02; the developer's
  decision whenever it is taken.
- **Fixing G2 and G7 in `src/`** (the entry reading the run state; slot-id case parity) — under the
  GATE-02 ruling; both bear on Run A and belong with the later milestone that builds a live entry.
- **A replace-ref guard inside the certified git reader** — D39-07 guards the callers only; an edit to
  the reader is a ruled change to a certified file.
- **Performing the Phase 35 UAT** — committed as not performed (D39-23).
- **Real exemplars for the four supplied artifacts and real reply shapes for 079 and 013** — need a run.
- **Making the "draft authorizes nothing" test amendment-aware** — the next milestone's opening, per the
  D39-10 hand-off.
- **Re-measuring the unsharded baseline** — not done (D39-16).

None of these came up as new scope; each is an audit item the developer chose not to fix here.
</deferred>

---

*Phase: 39-address-tech-debt-33-38*
*Context gathered: 2026-10-12*
