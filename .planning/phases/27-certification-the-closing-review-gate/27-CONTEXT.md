# Phase 27: Certification & the Closing Review Gate - Context

**Gathered:** 2026-09-25
**Status:** Ready for planning

<domain>
## Phase Boundary

A DEMO-1A certification package records the verified build; a review-gate packet names every
decision the developer must rule on to open DEMO-1B; a full-suite measurement certifies the suite
against the v3.0 close; and v4.0 stops at the human review gate -- which the orchestrator then asks,
item by item, recording the developer's answers verbatim.

Requirements: CERTIFY-01, CERTIFY-02, CERTIFY-03.

**Out of scope, do not let planning reopen:**
- Naming, contacting, looking up, evaluating or verifying any target repository (start ruling Q2).
  DiagramTelerikBlazor, Telerik, PBCONNECT, Hometown and Bluto stay unauthorized. The packet states
  criteria; it never proposes a target.
- Any live run, network access, GitHub App use, evidence acquisition, workflow dispatch, push, merge
  or binding activation (CLAUDE.md § Scope). The replay proof runs on fixtures only.
- Editing `CLAUDE.md`. The packet drafts a § Scope amendment for adoption; the edit itself belongs to
  v4.1's opening, and even then only if adopted.
- Any change to `pyproject.toml`, the Phase 21 contracts, the approved profile, or any DEMO-0
  artifact under `generated/demo/` or `docs/demo/`.
- Opening v4.1 / DEMO-1B, or writing any DEMO-1B requirement, phase or plan.
- Wave 2D paths (protected worktree, T-1-11) and anything under `../ems`.
</domain>

<decisions>
## Implementation Decisions

All decisions below were given by the developer on **2026-09-25**, each as a named option selection
in the orchestrator's own `AskUserQuestion` in the main session, **not relayed through any
subagent**. Option labels are quoted verbatim. These are developer rulings and are LOCKED. None of
them is a ruling on any gate item: every gate item is asked later, at the checkpoint.

### When the gate is ruled

- **D27-01:** Selected verbatim: **"Ask at 27's checkpoint (Recommended)"**.
  Phase 27 runs unattended up to one blocking `checkpoint:human-verify` checkpoint. At it, the
  orchestrator asks each item as its own question and records each answer verbatim, in the Phase
  21 / 23 pattern: an agent-written review packet, plus a skeleton checkpoint record in which every
  item reads NOT YET ASKED / NOT YET RULED until the orchestrator alone writes it. The record is
  committed alone, before any tracking write. The developer may rule any item or leave it unruled.
  The checkpoint is never auto-approved: not by `workflow.auto_advance`, not by
  `workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by the standing
  unattended ruling, which says to stop *at* this gate.
- **D27-02:** Selected verbatim: **"Yes, closes with gaps (Recommended)"**.
  Phase 27 and v4.0 may close once the gate has been reached and the record is honest. Unruled items
  stay NOT YET RULED and carry into v4.1, which cannot open until every one is ruled. A partial ruling
  closes only the part ruled on (CLAUDE.md § Human checkpoints).
- **D27-03:** Selected verbatim: **"Record it, stop (Recommended)"**.
  A rejection of a load-bearing item is recorded verbatim; the remaining items are still asked,
  independently. What the rejection means for v4.1 becomes a separate milestone-level question the
  orchestrator asks. No gap-closure plan is spawned inside Phase 27 by a rejection. There are **no**
  pre-declared stop rules (unlike Phase 23).
- **D27-04:** Selected verbatim: **"Both, separate items (Recommended)"**.
  The checkpoint includes one item asking the developer to accept or reject the DEMO-1A
  certification package, as a build record and never a compliance claim, **separately** from the
  DEMO-1B items. Rejecting the certification does not block recording the other answers.

### Packet item shape

- **D27-05:** Selected verbatim: **"Measured options (Recommended)"**.
  The profile and evidence-source-class items offer concrete, measured alternatives, each with its
  consequence. At minimum these are: the full approved profile (21 controls, six classes), and a
  subset restricted to the classes a read-only GitHub API run can reach. Each option lists the
  controls it excludes and how they would resolve (UNSUPPORTED / HUMAN_REVIEW). Options carry **no**
  recommendation label, as in Phase 23. Which classes a read-only GitHub API run can reach is a
  research question; the packet must cite the evidence for each class's placement, not assert it.
- **D27-06:** Selected verbatim: **"Criteria + free text (Recommended)"**.
  The target repository, exact commit SHA and owner-approval items state the criteria a target must
  meet: outside the EMS/Hayes baselines; condition 6, a supported technology for the target class,
  which Phase 23's O6 ruling assigned to this gate; a 40-hex SHA; and evidence of owner approval. The
  items take the developer's free-text answer, recorded verbatim. No agent verifies, looks up,
  resolves or contacts anything the developer names.
- **D27-07:** Selected verbatim: **"Ask as separate items (Recommended)"**.
  Phase 23's open items become their own checkpoint items, each clearly marked as **not** a DEMO-1B
  precondition, so that ruling on one says nothing about another:
  - **item 5:** whether, and to whom, the EMS authority request register
    (`docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`) is sent;
  - **item 6:** whether any later phase may draw on an origin/main row, and whether to retire
    `RECORDED_EMS_PIN` for one milestone-wide pin record;
  - **item 7:** any risk acceptance rated high or above.
- **D27-08:** Selected verbatim: **"Draft text, you adopt (Recommended)"**.
  The packet includes agent-drafted wording for the single-use authorization, bound to the target
  tuple the developer names, and for the CLAUDE.md § Scope amendment DEMO-1B needs. The options are
  to adopt as drafted, adopt with edits (free text, recorded verbatim), or not adopt now. The drafts
  are labelled agent drafts; adopting one is the developer's act. CLAUDE.md is not edited in Phase
  27.
- **D27-09:** Selected verbatim: **"Still asked, bound later (Recommended)"**.
  Every item is asked independently, whatever the answers to the others. An authorization adopted
  without a named target tuple is recorded as incomplete: it is not valid until a later ruling binds
  the tuple. Nothing is inferred.

### The suite bar (CERTIFY-03)

- **D27-10:** Selected verbatim: **"Gap-close, then measure (Recommended)"**.
  Before the certifying full-suite run, plan fixes for every one of the 8 attributed failures from
  the Phase 26 close run (371791fb07: 8 failed / 3941 passed / 1 skipped) that can be fixed within the
  rules: DI-25-01 x2, DI-25-02, DI-26-04, DI-26-01, DI-26-02 and DI-25-03 x2. Whatever cannot be fixed
  within the rules is put to the developer as a checkpoint item; DI-25-02 is the likely case, since
  it is a Wave 2D path. **No existing test is relaxed or deleted**, which is itself a CERTIFY-03
  clause.
- **D27-11:** Selected verbatim: **"Yes, Phase 27 writes it (Recommended)"**.
  Phase 27 is the RECON-01/02 baseline's "next owner" that DI-26-04 and R26-03 named. It writes a
  dated supersession record: a new measurement of the 289-path population, written down with its date
  and cause (the `.gitattributes` `-text` pins added in 26-05). It supersedes `BRANCH_MEASUREMENT_COMMIT`
  by record, never by a silent re-pin of the literals, as the `tests/test_demo1a_reconciliation.py`
  docstring requires. It does not touch `../ems` or Wave 2D paths.
- **D27-12:** Selected verbatim: **"Research, then planner picks (Recommended)"**.
  For DI-25-01, research establishes when and why the repo-local `core.autocrlf` became `false`, and
  the planner picks the fix. Hard limits: no weakening of any existing assertion; no rewrite of the
  DEMO-0 file (the test module forbids it: "the file is never rewritten to 'fix' it"); no `git
  checkout` / `reset` / `stash` / `clean`. The disposition is recorded in the certification whatever
  it is.
- **D27-13:** Selected verbatim: **"Record it, rerun that file (Recommended)"**.
  If the certifying full run fails only on a `TimeoutExpired` in `test_demo0_terminal_determinism`
  (DI-26-06), the full run's summary line is recorded exactly as printed. That file is then rerun on
  its own, with no other pytest process running, and both results go into the certification. The full
  run is never re-described as green.

### Certification form (CERTIFY-01)

- **D27-14:** Selected verbatim: **"docs/demo1a/ JSON + MD, test-pinned (Recommended)"**.
  The certification lives in `docs/demo1a/` as a JSON record (working name
  `DEMO_1A_CERTIFICATION.json`) carrying digests of the contracts, the approved profile, the fixture
  scenarios, the golden packages, the replay proof and the debt register, plus a Markdown view
  generated from it. A named test fails if any entry is dropped or any digest drifts. This mirrors the
  Phase 23 packet / profile pattern (`tests/test_demo1a_profile_checkpoint_record.py`).
- **D27-15:** Selected verbatim: **"Fresh run at certification (Recommended)"**.
  The replay proof is a fresh run of the Phase 26 entry point's replay over the three goldens, at the
  certifying commit. It records the command, its JSON output and the digests. Phase 26's tests are
  cited too, but the certification rests on its own measurement. The run uses fixtures only, and its
  output goes under the gitignored run root (Phase 21 D4).
- **D27-16:** Selected verbatim: **"Enumerated, each cited (Recommended)"**.
  Known limitations are enumerated, one entry each, and each cites the record or test that
  demonstrates it. They include at least: every DEMO-1A result is non-PASS/FAIL, so RESULT-02 is
  structurally unreachable; DEMO-0 measured 0 of 80 controls demo-eligible; and results are
  fixture-only. An opening statement says the package certifies the build, not any target's
  compliance. No aggregate score or grade appears anywhere (start ruling Q9).
- **D27-17:** Selected verbatim: **"Planner decides by rule (Recommended)"**.
  The planner decides line-ending pins and sweep coverage for the new files, bound by these rules:
  any new file a test byte-compares gets an explicit line-ending pin, because of the three prior
  incidents `.gitattributes` documents (WR-02, N1, N2); any new tracked file widens the declared-paths
  set; and because a `.gitattributes` edit moves a RECON population path again, **D27-11's
  supersession measurement must be taken after the last `.gitattributes` edit in the phase**.

### Derived consequences the planner must handle (orchestrator analysis, NOT developer rulings)

- **DI-25-01 is not a DEMO-0 change: orchestrator measurement, 2026-09-25.** For
  `generated/demo/demo_0_external_target_criteria.json`, `HEAD:`, `v3.0:` and the pinned blob are all
  `9be5952caf36c3b7b1ec71a3c1d2cace75acd585`. The on-disk file carries 137 CRs, and its bytes
  CRLF→LF-normalised hash (`--no-filters`) to that same blob. `git hash-object` of the working file
  reads `8e696abd4a…`, because `.git/config` sets `core.autocrlf=false`, overriding the system-wide
  `true` that the test module's docstring assumed ("This repository runs `core.autocrlf=true`"). So
  CERTIFY-03's "no DEMO-0 artifact changed" can be written truthfully. The failing assertion is about
  the working-tree address, not the committed bytes, and its fix is still owed under D27-12. The
  Python-leg test (`test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact`)
  normalises line endings and is also listed as failing in DI-25-01; research must explain why rather
  than assume.
- **The "two D2 accepted-residual failures" must be identified.** The v3.0 bar (19-13 run 2: 2481
  passed, only the two D2 residuals) names them without listing them here. Research must name the two
  node ids and say whether they are among the current 8, now pass, or fail differently. The
  certifying comparison needs that mapping in writing.
- **Ordering constraint.** Gap-closure fixes, then the last `.gitattributes` edit, then the RECON
  supersession measurement, then the certification digests, then the certifying full suite and the
  fresh replay, then the packet and skeleton record, then the checkpoint. Any tracked-file edit after
  the digests stales them.
- **The full suite takes hours** (2 h 18 m to 7 h 44 m in Phase 26, ~3940 tests). It must run in the
  background and never concurrently with another pytest (guard.py denies that; shared basetemp).
  Never pass `--basetemp`. Never judge pass/fail from a piped exit code.
- **Evidence-class reachability is not yet measured.** Which of the six classes a read-only GitHub
  API run can reach (D27-05) must be derived from the Phase 24 acquisition seam and Phase 25 collectors
  (what each class's collector reads), not asserted. Only the repository and platform classes are
  plausibly reachable. That is an orchestrator hypothesis, not a finding.

### Claude's Discretion

- Module and test naming, the JSON schema shape of the certification record, and the checkpoint
  record module (reuse `demo1a_profile_approval_gate.py` / `demo1a_checkpoint_ancestry.py` patterns).
- The exact option labels and descriptions for each checkpoint item, subject to D27-05 (no
  recommendation labels on the profile/class options) and to a test pinning the labels, as in Phase
  23's `OFFERED_OPTIONS`.
- The order of checkpoint items. Suggested: certification first (D27-04), then the DEMO-1B items, then
  Phase 23 items 5-7 and any unfixable-failure items.
- Line-ending pins and sweep coverage, under D27-17's rule.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings this phase inherits (closed; do not re-open)
- `.planning/v4.0-MILESTONE-START-RULINGS.md` -- the DEMO-1 charter (verbatim), Q1 (two authority
  domains, the review gate between them), Q2 (target named only at this gate), Q3 (bounded profile,
  EMS asks), Q5 (v4.0 = 1A, v4.1 = 1B), Q9 (no aggregate score), and "What the direction and rulings
  say", which lists everything the developer, and only the developer, decides at this gate.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md`
  -- the O6 ruling ("Accept: Phase 27 owns it"), which assigns condition 6 to this gate, plus the
  checkpoint-record pattern to mirror.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md` -- the packet
  pattern (prepared by an agent, rules on nothing, no recommendation labels) and § "Not asked at this
  checkpoint", the source of open items 5-7 (D27-07).
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` -- the
  verbatim-ruling protocol; the D1 EMS pin; D3/D4/D7 (volatile allowlist, golden and run-root
  locations, canonical JSON).
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md` --
  R26-01..06 (verbatim); R26-03 names the DI-26-04 remedy this phase performs (D27-11).
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-CONTEXT.md` -- D26-01..04
  (three goldens, the entry point, re-execute replay, deterministic run_id).

### The debt the certification must record and the suite bar must address
- `.planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md` -- DI-26-01..10.
- `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` -- DI-25-01..05.
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-VERIFICATION.md` -- the Phase
  26 close figures.
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` -- the
  v3.0 close measurement (19-13 run 2), the CERTIFY-03 baseline.
- `tests/test_demo1a_demo0_byte_unchanged.py` -- DI-25-01's test. Its docstring's
  `core.autocrlf=true` premise no longer holds (see derived consequences).
- `tests/test_demo1a_reconciliation.py` -- DI-26-04's test. Its docstring prescribes the dated
  supersession record.

### What the certification digests
- `schemas/demo1a_*.schema.json` and `src/hayes_verify/demo1a_contracts.py` -- the contracts.
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` -- 21 controls, six classes.
- `tests/fixtures/demo1a/golden/` -- the three Phase 26 goldens.
- `src/hayes_verify/demo1a_run_entrypoint.py` -- the entry point and replay surface.
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` -- the register behind Phase 23 item 5.

### Project governance
- `./CLAUDE.md` -- the threat-model rule, § Human checkpoints, environment invariants and § Scope.
- `.planning/REQUIREMENTS.md` §§ "Certification & Review Gate" and "DEMO-1B One-Run Acceptance (v4.1)
  -- not opened" -- CERTIFY-01..03 and the 1B bounds the packet's items derive from.
- `.planning/ROADMAP.md` § "Phase 27" -- the three success criteria.
</canonical_refs>

<code_context>
## Existing Code Insights

Measured 2026-09-25 at HEAD `860f6aa110`.

### Reusable Assets
- `src/hayes_verify/demo1a_profile_approval_gate.py` (`OFFERED_OPTIONS`) and
  `tests/test_demo1a_profile_checkpoint_record.py` -- the tested checkpoint-record and pinned-labels
  pattern.
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` and `tests/test_demo1a_checkpoint_record.py` --
  the Phase 21 checkpoint-record machinery.
- `src/hayes_verify/portfolio_certification_gate.py` and its tests -- the v2.0 certification-gate
  precedent (a different milestone's certification; read it for shape, not content).
- `src/hayes_verify/demo1a_run_entrypoint.py` -- the replay the certification re-runs (D27-15).
- `src/hayes_verify/demo1a_profile_ancestry.py` -- `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`,
  the declared-paths set every new tracked file must widen.

### Established Patterns
- The packet says "prepared by an agent, rules on nothing"; the skeleton records NOT YET ASKED /
  NOT YET RULED; the orchestrator alone writes rulings verbatim; the ruling commit contains only the
  record.
- Append-only RED ledgers (`2N-RED-OBSERVATIONS.md`): dated sections, 0 deleted lines per commit.
- Raise, never `assert`, for load-bearing pins, and every pin has a negative control.
- Tracking by hand: guard.py denies the `state.*` / `roadmap.*` helpers.

### Integration Points
- The certification JSON digests Phase 21-26 outputs. The packet reads the certification and the
  approved profile. The skeleton record reads the packet's pinned labels.
</code_context>

<specifics>
## Specific Ideas

- The packet opens as Phase 23's does, with "Prepared by an agent. It rules on nothing." Its "Already
  ruled, not asked again" section lists the start rulings, the contracts rulings, the Phase 23
  rulings and R26-01..06.
- The packet must include a description of each item as it will be asked, with its option labels
  exactly as offered and pinned by a test.
</specifics>

<deferred>
## Deferred Ideas

None -- the discussion stayed within the phase scope. Opening v4.1 / DEMO-1B, and adopting any
CLAUDE.md amendment into the file, are outside this phase by the boundary above.
</deferred>

---

*Phase: 27-Certification & the Closing Review Gate*
*Context gathered: 2026-09-25*
