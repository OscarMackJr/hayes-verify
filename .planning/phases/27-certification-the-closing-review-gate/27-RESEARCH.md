# Phase 27: Certification & the Closing Review Gate - Research

**Researched:** 2026-09-25
**Domain:** Internal governance / certification tooling — no new external technology. Pure
extension of the existing `demo1a_*` module family (contracts, checkpoint-record, reconciliation)
already shipped in Phases 20-26 of this repository.
**Confidence:** HIGH for everything measured directly from the tree at HEAD `860f6aa110` (2026-09-25);
MEDIUM/LOW flagged individually below wherever a figure depends on a rerun this research session did
not perform (CLAUDE.md forbids the full suite; targeted single-file reruns were used only where
already cheap and safe).

## Summary

Phase 27 is not a build-a-new-thing phase. It is a **compile and gate** phase: certify what Phases
20-26 already produced, close a small, enumerable set of pre-existing test failures where the rules
allow, and stop at one blocking human checkpoint that the orchestrator — never a subagent —
performs. Every piece of machinery this phase needs already exists in the tree in a proven, tested
shape: the checkpoint-record pattern (`demo1a_profile_approval_gate.py` /
`23-CHECKPOINT-PROFILE-REVIEW.md`), the canonical-JSON digest helper
(`demo1a_contracts.canonical_json_bytes` / `canonical_json_sha256`), the reconciliation-record
builder (`demo1a_reconciliation.py`), and the replay entry point (`demo1a_run_entrypoint.
replay_sealed_package`). The task is composition and disclosure, not invention.

The single most load-bearing finding of this research: **the "two D2 accepted-residual failures"
from the v3.0 bar (19-13 run 2) are, node-id-for-node-id, the same two failures the Phase 26 close
run reports as DI-26-01 and DI-26-02.** They are not new debt Phase 27 must explain away — they are
the *same* accepted residual the v3.0 baseline already carried, still present, unchanged. This
collapses CERTIFY-03's comparison from "8 unexplained failures vs. a 2-failure baseline" to "6 new
failure clusters to gap-close (or disclose as unfixable) against a baseline that already accepted 2
of the 8."

**Primary recommendation:** Treat Phase 27 as five sequential waves — gap-closure fixes, then the
last `.gitattributes` edit, then the RECON-01/02 supersession measurement, then the certification
digests plus the certifying full suite and fresh replay, then the packet/skeleton record and the
blocking checkpoint — exactly the ordering CONTEXT.md's "Derived consequences" section pins. Do not
parallelise waves; each is a precondition for the next, and CERTIFY-01's digests are invalidated by
any tracked-file edit after they are taken.

## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CERTIFY-01 | A DEMO-1A certification package records the verified build: contracts, approved profile, fixture scenarios, golden packages, replay proof, carried debt, known limitations. | § Certification digest inputs; § Code Examples (canonical JSON / digest helper reuse); § Known limitations enumeration |
| CERTIFY-02 | A review-gate packet names every decision needed to open DEMO-1B: target repository, exact commit SHA, owner approval, exact supported-control profile, evidence-source classes, single-use authorization, any CLAUDE.md amendment. Agents prepare; gate is reached-not-performed until the developer rules. | § Checkpoint-record machinery to reuse; § Evidence-class reachability; § Checkpoint item ordering |
| CERTIFY-03 | A full-suite measurement shows the suite no smaller/no less green than v3.0 close (2481 passed, only the two D2 residuals). Written record confirms no test relaxed/deleted, no DEMO-0 artifact changed, `pyproject.toml` byte-unchanged. | § The v3.0 bar and the 8 current failures (full mapping table); § DI-25-01 root cause; § DI-26-04 supersession; § DI-26-06 timeout handling |

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

- **D27-01 — When the gate is ruled.** "Ask at 27's checkpoint (Recommended)." Phase 27 runs
  unattended up to one blocking `checkpoint:human-verify` checkpoint. There the orchestrator asks
  each item as its own question and records each answer verbatim, in the Phase 21/23 pattern: an
  agent-written review packet, plus a skeleton checkpoint record in which every item reads NOT YET
  ASKED / NOT YET RULED until the orchestrator alone writes it. The record is committed alone,
  before any tracking write. The checkpoint is never auto-approved — not by `workflow.auto_advance`,
  not by `workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by the standing
  unattended ruling, which says to stop *at* this gate.
- **D27-02 — "Yes, closes with gaps (Recommended)."** Phase 27 and v4.0 may close once the gate has
  been reached and the record is honest. Unruled items stay NOT YET RULED and carry into v4.1, which
  cannot open until every one is ruled. A partial ruling closes only the part ruled on.
- **D27-03 — "Record it, stop (Recommended)."** A rejection of a load-bearing item is recorded
  verbatim; remaining items are still asked, independently. What a rejection means for v4.1 is a
  separate milestone-level question. No gap-closure plan is spawned inside Phase 27 by a rejection.
  No pre-declared stop rules (unlike Phase 23).
- **D27-04 — "Both, separate items (Recommended)."** The checkpoint includes one item asking the
  developer to accept or reject the DEMO-1A certification package (a build record, never a
  compliance claim) **separately** from the DEMO-1B items. Rejecting the certification does not
  block recording the other answers.
- **D27-05 — "Measured options (Recommended)."** The profile and evidence-source-class items offer
  concrete, measured alternatives, each with its consequence. At minimum: the full approved profile
  (21 controls, six classes), and a subset restricted to the classes a read-only GitHub API run can
  reach. Each option lists the controls it excludes and how they would resolve
  (UNSUPPORTED/HUMAN_REVIEW). No recommendation labels, as in Phase 23. Which classes a read-only
  GitHub API run can reach is a research question; the packet must cite evidence per class, not
  assert it.
- **D27-06 — "Criteria + free text (Recommended)."** The target repository, exact commit SHA and
  owner-approval items state the criteria a target must meet: outside the EMS/Hayes baselines;
  condition 6, a supported technology for the target class (Phase 23's O6 ruling assigned to this
  gate); a 40-hex SHA; evidence of owner approval. Items take the developer's free-text answer,
  recorded verbatim. No agent verifies, looks up, resolves or contacts anything named.
- **D27-07 — "Ask as separate items (Recommended)."** Phase 23's open items become their own
  checkpoint items, each marked as **not** a DEMO-1B precondition:
  - item 5: whether, and to whom, `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` is sent;
  - item 6: whether any later phase may draw on an origin/main row, and whether to retire
    `RECORDED_EMS_PIN` for one milestone-wide pin record;
  - item 7: any risk acceptance rated high or above.
- **D27-08 — "Draft text, you adopt (Recommended)."** The packet includes agent-drafted wording for
  the single-use authorization (bound to the target tuple named) and the CLAUDE.md § Scope amendment
  DEMO-1B needs. Options: adopt as drafted, adopt with edits (free text, verbatim), or not adopt now.
  Drafts are labelled agent drafts; adopting one is the developer's act. CLAUDE.md is not edited in
  Phase 27.
- **D27-09 — "Still asked, bound later (Recommended)."** Every item is asked independently. An
  authorization adopted without a named target tuple is recorded incomplete — not valid until a
  later ruling binds the tuple. Nothing is inferred.
- **D27-10 — "Gap-close, then measure (Recommended)."** Before the certifying full-suite run, plan
  fixes for every one of the 8 attributed failures from the Phase 26 close run (371791fb07: 8 failed
  / 3941 passed / 1 skipped) that can be fixed within the rules: DI-25-01 x2, DI-25-02, DI-26-04,
  DI-26-01, DI-26-02, DI-25-03 x2. Whatever cannot be fixed within the rules is a checkpoint item;
  DI-25-02 is the likely case (a Wave 2D path). No existing test is relaxed or deleted.
- **D27-11 — "Yes, Phase 27 writes it (Recommended)."** Phase 27 is the RECON-01/02 baseline's "next
  owner" DI-26-04/R26-03 named. It writes a dated supersession record: a new measurement of the
  289-path population, with date and cause (`.gitattributes` `-text` pins added in 26-05). It
  supersedes `BRANCH_MEASUREMENT_COMMIT` by record, never by silent re-pin, as the
  `test_demo1a_reconciliation.py` docstring requires. Does not touch `../ems` or Wave 2D paths.
- **D27-12 — "Research, then planner picks (Recommended)."** For DI-25-01: research establishes
  when/why the repo-local `core.autocrlf` became `false`; the planner picks the fix. Hard limits: no
  weakening of any existing assertion; no rewrite of the DEMO-0 file ("the file is never rewritten to
  'fix' it"); no `git checkout`/`reset`/`stash`/`clean`. Disposition recorded whatever it is.
- **D27-13 — "Record it, rerun that file (Recommended)."** If the certifying full run fails only on a
  `TimeoutExpired` in `test_demo0_terminal_determinism` (DI-26-06), the full run's summary line is
  recorded exactly as printed, then that file is rerun alone with no other pytest running; both
  results go into the certification. The full run is never re-described as green.
- **D27-14 — "docs/demo1a/ JSON + MD, test-pinned (Recommended)."** The certification lives in
  `docs/demo1a/` as a JSON record (working name `DEMO_1A_CERTIFICATION.json`) carrying digests of
  the contracts, approved profile, fixture scenarios, golden packages, replay proof and debt
  register, plus a generated Markdown view. A named test fails if any entry is dropped or any digest
  drifts. Mirrors the Phase 23 packet/profile pattern (`test_demo1a_profile_checkpoint_record.py`).
- **D27-15 — "Fresh run at certification (Recommended)."** The replay proof is a fresh run of the
  Phase 26 entry point's replay over the three goldens, at the certifying commit. Records the
  command, its JSON output and the digests. Phase 26's tests are cited too, but certification rests
  on its own measurement. Fixtures only; output goes under the gitignored run root (Phase 21 D4).
- **D27-16 — "Enumerated, each cited (Recommended)."** Known limitations enumerated one entry each,
  each citing the record or test that demonstrates it. At least: every DEMO-1A result is non-PASS/
  FAIL so RESULT-02 is structurally unreachable; DEMO-0 measured 0 of 80 controls demo-eligible;
  results are fixture-only. Opening statement: the package certifies the build, not any target's
  compliance. No aggregate score or grade anywhere.
- **D27-17 — "Planner decides by rule (Recommended)."** Planner decides line-ending pins and sweep
  coverage for new files, bound by: any new file a test byte-compares gets an explicit line-ending
  pin (WR-02, N1, N2 precedent); any new tracked file widens the declared-paths set; because a
  `.gitattributes` edit moves a RECON population path again, **D27-11's supersession measurement
  must be taken after the last `.gitattributes` edit in the phase**.

### Claude's Discretion

- Module and test naming, the JSON schema shape of the certification record, and the checkpoint
  record module (reuse `demo1a_profile_approval_gate.py` / `demo1a_checkpoint_ancestry.py`
  patterns).
- Exact option labels/descriptions for each checkpoint item, subject to D27-05 (no recommendation
  labels on profile/class options) and a test pinning the labels, as in Phase 23's `OFFERED_OPTIONS`.
- Order of checkpoint items. Suggested: certification first (D27-04), then DEMO-1B items, then
  Phase 23 items 5-7 and any unfixable-failure items.
- Line-ending pins and sweep coverage, under D27-17's rule.

### Deferred Ideas (OUT OF SCOPE)

None — the discussion stayed within phase scope. Opening v4.1/DEMO-1B, and adopting any CLAUDE.md
amendment into the file, are outside this phase by the boundary CONTEXT.md states:
- Naming, contacting, looking up, evaluating or verifying any target repository. DiagramTelerikBlazor,
  Telerik, PBCONNECT, Hometown and Bluto stay unauthorized. The packet states criteria; it never
  proposes a target.
- Any live run, network access, GitHub App use, evidence acquisition, workflow dispatch, push, merge
  or binding activation. The replay proof runs on fixtures only.
- Editing `CLAUDE.md`. The packet drafts a § Scope amendment for adoption; the edit belongs to
  v4.1's opening, and only if adopted.
- Any change to `pyproject.toml`, the Phase 21 contracts, the approved profile, or any DEMO-0
  artifact under `generated/demo/` or `docs/demo/`.
- Opening v4.1/DEMO-1B, or writing any DEMO-1B requirement, phase or plan.
- Wave 2D paths (protected worktree, T-1-11) and anything under `../ems`.
</user_constraints>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Certification digest computation & JSON/MD record | API/Backend (internal Python module, `demo1a_*` namespace) | Database/Storage (`docs/demo1a/` committed artifact) | Same tier every prior `demo1a_*` contract/record module used; reuses `demo1a_contracts.canonical_json_bytes` |
| Full-suite measurement & timing record | API/Backend (pytest, subprocess, orchestrator-driven) | — | No live service; a local, reproducible measurement written into a phase doc |
| Fresh replay over the three goldens | API/Backend (`demo1a_run_entrypoint.replay_sealed_package`) | Database/Storage (gitignored `evidence/demo1a_runs/`) | Reuses the exact Phase 26 pipeline; no second implementation |
| RECON-01/02 supersession measurement | API/Backend (`demo1a_reconciliation.py`'s builder, extended or invoked fresh) | Database/Storage (a new dated record file) | Same tier as the original Phase 20 reconciliation builder |
| Review-gate packet (prose + pinned option labels) | API/Backend (a `demo1a_*` module producing structured content) | Database/Storage (`.planning/phases/27-.../27-REVIEW-PACKET.md`) | Mirrors `demo1a_profile_approval_gate.py` / 23-REVIEW-PACKET.md shape exactly |
| Blocking checkpoint & skeleton/ruling record | Orchestrator (main session `AskUserQuestion`, never a subagent) | Database/Storage (`27-CHECKPOINT-...md`) | CLAUDE.md § Human checkpoints — never agent-authored, never auto-approved |
| Governance gates (declared-paths, module-count, credential sweep, line-length carve-out) | API/Backend (existing pinned test modules) | — | Every new tracked/committed Phase 27 file must widen these existing pins, not create new gates |

No browser/client, CDN or frontend-SSR tier exists anywhere in this phase — the entire DEMO-1A
surface is a CLI/library transaction with no UI (UI implementation is out of scope for the whole
milestone, per `.planning/REQUIREMENTS.md`'s Out of Scope table).

## Package Legitimacy Audit

Not applicable. This phase adds **no new external package**. Every module it needs already ships in
`src/hayes_verify/` (`demo1a_contracts.py`, `demo1a_reconciliation.py`, `demo1a_run_entrypoint.py`,
`demo1a_profile_approval_gate.py`, `demo1a_checkpoint_ancestry.py`, `demo1a_profile_ancestry.py`) or
is already an installed project dependency (`jsonschema`, `pytest`). `[VERIFIED: codebase grep]` — no
`import` of a package outside the existing `pyproject.toml` dependency set was found necessary for
any research question above.

## The v3.0 bar and the 8 current failures (full mapping)

`[VERIFIED: repository files, this session]`. The v3.0 bar (`19-CLOSE-MEASUREMENTS.md` § "K.
Gap-closure run 2", line 1132) reads:

```
R2_FULL_SUITE_SUMMARY: 2 failed, 2481 passed in 927.23s (0:15:27)
R2_FULL_SUITE_FAILED: FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
R2_FULL_SUITE_FAILED: FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

**These two node IDs are, byte for byte, DI-26-01 and DI-26-02** as recorded in
`.planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md`. This was not
stated anywhere in the existing planning record before this research session — it required
cross-referencing 19-CLOSE-MEASUREMENTS.md's run-2 failure list against 26-deferred-items.md's DI-26-01/
DI-26-02 text directly.

Full mapping of the Phase 26 close run's 8 failures (371791fb07: 8 failed, 3941 passed, 1 skipped)
against the v3.0 baseline:

| Cluster | Node ID(s) | Status vs. v3.0 baseline |
|---|---|---|
| DI-26-01 | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` | **Is** one of the two v3.0 D2 accepted residuals — unchanged, not new debt |
| DI-26-02 | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` | **Is** the other v3.0 D2 accepted residual — unchanged, not new debt |
| DI-25-01 (x2) | `tests/test_demo1a_demo0_byte_unchanged.py::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob[generated/demo/demo_0_external_target_criteria.json]` and `::test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact[generated/demo/demo_0_external_target_criteria.json]` | New since v3.0 — did not exist as a test until Phase 25 (`test_demo1a_demo0_byte_unchanged.py` is a Phase 20/25-era file). Root cause: environment drift (`core.autocrlf`), not a code or content regression — see below. |
| DI-25-02 | `tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row` | New test (post-v3.0). Cause: unrelated Wave 2D dirty file (`generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json`), out of scope to touch (T-1-11). D27-10 predicts this is the likely unfixable-within-rules case, routed to a checkpoint item. |
| DI-26-04 | `tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit` | New — a direct, disclosed, unavoidable consequence of Phase 26's own required `.gitattributes` edit (T-26-52). Fix: the D27-11 supersession record. |
| DI-25-03 (x2) | Confirmed: `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` (fails because `.claude/hooks/guard.py` and `.claude/hooks/sweep.py` are ungated and outside `scripts/`). **Second node ID of the pair is NOT independently confirmed by this research session** — `25-deferred-items.md`'s own DI-25-03 text names only this one test; the Phase 26 "2 were DI-25-03" tally (deferred-items.md, Phase 26, "Net effect on this plan's full-suite run") is not accompanied by a second name anywhere in the tree this session found. **Flagged in Assumptions Log (A1) — the planner must run `tests/test_lint_line_length_regression.py` alone (a fast, ~1s file per 19-J's own measurement) at Wave 0 to enumerate the exact second node ID before writing a fix plan.** | Pre-existing since before Phase 25 began (`.claude/hooks/guard.py`/`sweep.py` were committed the same day, before 25-01 was dispatched). Developer ruling 2026-09-22 ("Leave it as DI-25-03") deferred a fix at Phase 25's own close; that ruling does not authorize Phase 27 to fix it differently, but D27-10 now asks for gap-closure "where the rules allow" — Phase 27 is a different session with a fresh developer instruction, so this is not a re-opening of the 2026-09-22 ruling, it is a new attempt under D27-10. |

**Net accounting.** 2 of the 8 are the unchanged v3.0 residual (no action beyond re-confirming they
still match exactly). 6 are genuinely new since v3.0 and are D27-10's gap-closure targets: DI-25-01
(x2, environment/config issue — fixable), DI-26-04 (x1 — fixable by the D27-11 supersession record),
DI-25-03 (x2 — governance-surface drift, outside this phase's file set per the same CLAUDE.md
protected-worktree logic that stopped Phase 25/26 from fixing it; likely **not** fixable within the
rules either, since `.claude/hooks/` is explicitly not authorized for editing under CLAUDE.md's
protected-worktree constraint — **candidate second unfixable item for the checkpoint, alongside
DI-25-02**), and DI-25-02 (x1 — Wave 2D path, D27-10's own named likely-unfixable case).

## DI-25-01 root cause: `core.autocrlf` local-config drift

`[VERIFIED: git config, this session]`. `.git/config` (untracked, not part of the repository's
history) currently reads:

```
[core]
	autocrlf = false
```

This is a **repository-local override** of the system-wide `true` — the test module's own
docstring (`tests/test_demo1a_demo0_byte_unchanged.py:12-14`) states "This repository runs
`core.autocrlf=true` with no `.gitattributes`." That premise no longer holds, on two counts: (1) a
`.gitattributes` now exists (added at `eb38ec8e7f`, 2026-08-31, for two frozen schemas; extended in
Phase 26 for three golden `package.json` files); (2) the *local* `core.autocrlf` is measured `false`
today, though the docstring's premise was true when written.

**Timeline, reconstructed from planning-record measurements (git history cannot show this — `.git/config`
is not a tracked file, so no commit records when the local override changed):**

| Phase | Date | Measured `core.autocrlf` | Citation |
|---|---|---|---|
| 20 | 2026-09-15/16 | **`true`** `[VERIFIED: 20-RESEARCH.md:294]` — "`core.autocrlf=true` is set [VERIFIED: `git config --get core.autocrlf` → `true`, this session]" | `.planning/phases/20-.../20-RESEARCH.md:294` |
| 21 | 2026-09-17 | **`true`** (stated as a plan precondition, "autocrlf is `true` here") | `.planning/phases/21-.../21-01-PLAN.md:216` |
| 23 | 2026-09-20 (approx.) | **`true`** (stated as a plan precondition, "override 12: autocrlf is true here") | `.planning/phases/23-.../23-03-PLAN.md:199` |
| 26 (research) | 2026-09-24 | **`false`**, local override of a global `true`, first explicitly re-measured value | `.planning/phases/26-.../26-RESEARCH.md:482-486, 874` |
| 27 (this research) | 2026-09-25 | **`false`**, confirmed unchanged | `.git/config`, read directly |

**No planning record, SUMMARY, commit message or ruling anywhere in `.planning/` documents an
explicit `git config core.autocrlf false` action being taken.** `git log --all -i --grep=autocrlf`
returns no commit whose message mentions the setting (the closest hits are unrelated line-ending
*fix* commits, e.g. `e16852cadb "fix(25-02): normalise demo1a_control_evaluators.py to LF line
endings"`, which is a file-content fix, not a config change, and predates the Phase 26 `false`
measurement anyway). **Conclusion, stated as a finding rather than a guess: the local override
changed sometime between Phase 23's close (~2026-09-20/21) and Phase 26's research session
(2026-09-24), through an action outside this repository's own governed record** — most plausibly an
IDE or tool (the working tree carries an untracked `.vs/` directory and VS Code's `github-pr-owner-
number` markers in `.git/config`, suggesting an editor with its own git integration touched local
config at some point) or a manual `git config --local` invocation never written down. This is a
genuine environment fact, not a code defect, and D27-12 explicitly does not ask "who did it" to be
resolved with certainty — only "when and why," and the honest answer to "why" is **undetermined from
the written record.**

**Why the Python-leg test also fails.** `test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact`
(the "Python leg") computes `git_blob_id(normalise_line_endings(working_bytes))` in-process — this
computation is unaffected by `core.autocrlf` (it does its own explicit CRLF→LF normalisation before
hashing) — and separately calls `_git("hash-object", "--", path)`, i.e. `git hash-object`, which
**is** affected by `core.autocrlf`. With `autocrlf=false`, `git hash-object` no longer applies the
clean filter and instead hashes the raw on-disk bytes (137 CRs present), producing `8e696abd4a…`
instead of the committed `9be5952c…`. The test's own final assertion,
`assert computed == _git("hash-object", "--", path), path`, therefore fails: `computed` (the
Python-side, autocrlf-independent value) still equals the correct pin, but the second half of that
assertion — comparing it against `git hash-object`'s own output — now disagrees, because
`git hash-object` itself has changed behaviour under the local config drift. This is exactly
CONTEXT.md's own derived-consequence statement, confirmed against the actual assertion text.

**Candidate fixes, with consequences (D27-12: planner picks, under the hard limits):**

1. **Add a `.gitattributes` entry pinning `generated/demo/demo_0_external_target_criteria.json`
   `-text`** (the WR-02/N1/N2/Phase-26-golden precedent already in `.gitattributes`). Consequence:
   this makes `git hash-object` (and every future checkout) stop applying the clean filter for this
   one path, so its raw on-disk bytes are always what's hashed — but the file's raw bytes carry 137
   CRs *today*, which do **not** equal the LF-only committed blob when hashed raw. Adding `-text`
   alone would not fix the test; it would need to be paired with fixing the on-disk bytes back to
   the committed LF form. But this file is explicitly excluded from rewriting: the module's own
   docstring says "the file is never rewritten to 'fix' it" — D27-12's own hard limit. **This option
   is therefore blocked by the hard limits as stated, unless the `-text` pin is added *without*
   touching file bytes and the test's working-blob assertion is re-scoped** (see option 3).
2. **A test-side change that re-derives the expected `git hash-object` result under the *measured*
   local `core.autocrlf` value**, rather than assuming the clean filter always fires. This is
   explicitly the territory CONTEXT.md flags as a possible "weakening of an existing assertion" —
   the current assertion's whole point is that `git hash-object` and the Python computation must
   agree *unconditionally*; making the test conditional on the local config value would let a future
   config drift (in either direction) go undetected again, defeating the reason the test exists.
   **Likely disqualified** under D27-12's "no weakening of any existing assertion" limit, but the
   planner should evaluate whether normalising the *comparison* (not the assertion's strength) — e.g.
   asserting `git_blob_id(normalise_line_endings(git_hash_object_raw_bytes))` equals the pin,
   instead of trusting `git hash-object`'s own clean-filter behaviour — would preserve the same
   strength while removing the dependency on local config. This changes what is being asserted, not
   whether it is asserted, and may be the honest resolution: the test would then independently
   re-derive the "should be identical regardless of autocrlf" property in Python, rather than relying
   on git's own filter to enforce it. **This is the strongest present candidate but needs the
   planner's own judgement on whether it counts as "weakening."**
3. **Environment change: restore the repository-local `core.autocrlf` to `true`**, matching the
   system-wide default and the value every phase from 20 through 23 measured and depended on. This
   requires `git config --local core.autocrlf true` — a local environment command outside the
   repository's tracked history, not a code change, and not forbidden by CLAUDE.md's banned-verbs
   list (`clean`/`reset`/`stash`/`checkout --`). It restores the exact precondition the test's own
   docstring documents. **Consequence:** the working tree's on-disk 137-CR form of
   `demo_0_external_target_criteria.json` would not itself change (config changes don't retroactively
   re-checkout already-present files), so `git hash-object` would need the file re-materialised
   under the new config to actually clean-filter it — meaning this alone does not immediately turn
   the test green without an additional step that risks touching the forbidden file. **This is an
   environment/operator action, not something a task in the plan can execute and verify
   automatically** unless paired with a documented, narrowly-scoped re-checkout of exactly that one
   path (`git checkout -- generated/demo/demo_0_external_target_criteria.json` is explicitly on the
   banned-verbs list for `checkout --`, so even this would need a non-`checkout` mechanism, e.g.
   deleting the file from the index and re-adding it, which is unusual and risky).
4. **Disposition as unfixable-within-the-rules, routed to the checkpoint.** Given options 1 and 3 are
   blocked or awkward under the hard limits, and option 2 is the only candidate that stays inside the
   rules but requires the planner's own judgement call on "weakening," **the safest, most honestly
   disclosed path may be to record this as unfixed and put it to the developer at the checkpoint**,
   alongside DI-25-02 and (possibly) DI-25-03 — which would make D27-10's prediction ("DI-25-02 is
   the likely case") an undercount rather than an overcount. **This is a genuine open question for
   the plan, not a research conclusion** — see Open Questions below.

## DI-26-04 supersession record: what it must contain

`[VERIFIED: test source + module constant, this session]`. `BRANCH_MEASUREMENT_COMMIT =
"c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"` (`src/hayes_verify/demo1a_reconciliation.py:99`). The
failing test, `test_no_tracked_population_path_has_moved_since_the_measurement_commit`
(`tests/test_demo1a_reconciliation.py:688-696`), asserts: for every row in the 289-path population
whose `presence_class` starts with `TRACKED`, `HEAD`'s current blob for that path must equal the
row's `branch_blob` (i.e. the blob recorded *at* `BRANCH_MEASUREMENT_COMMIT`). `.gitattributes` is
row-289's own tracked population path (group "other" per `GROUP_COUNTS`), and its blob moved when
plan 26-05 appended three `-text` pins to it — a change the module's own docstring anticipates and
names the correct response for:

> "The response is a dated supersession record — a new measurement, written down, with its date and
> cause — and never a silent re-pin of these literals." (`tests/test_demo1a_reconciliation.py:7-14`)

**What the record must contain, derived from the docstring's own three named parts:**
1. **A date.** When the new measurement was taken.
2. **A cause.** Named explicitly: the `.gitattributes` `-text` pins added in plan 26-05 (T-26-52),
   and (if Phase 27 itself edits `.gitattributes` further, per D27-17) any Phase 27 addition too —
   which is exactly why D27-17 requires the supersession measurement to be taken **after** the last
   `.gitattributes` edit in the phase, so it is not itself immediately stale.
3. **A new measurement.** A fresh presence/blob state for the 289-path population (or, at minimum,
   for the row(s) whose blob has moved — `.gitattributes` is the only row DI-26-04 names as moved,
   but the full 289-row re-measurement is the safer, more literal reading of "a new measurement of
   the 289-path population" per D27-11's own wording).

**How the test consumes it without a silent re-pin.** A silent re-pin would be: editing
`BRANCH_MEASUREMENT_COMMIT`'s literal value in place, or editing the row's `branch_blob` literal in
place, with no accompanying record — exactly what the docstring forbids. The non-silent path,
consistent with this codebase's established append-only pattern (RED ledgers, dated sections, 0
deleted lines per commit — CLAUDE.md's Established Patterns list), is:
- **Add a new, separately named constant** (e.g. `SUPERSEDING_MEASUREMENT_COMMIT` or similar,
  Claude's discretion on naming) alongside — never replacing — `BRANCH_MEASUREMENT_COMMIT`, so the
  original Phase 20 measurement stays in the tree as history.
- **Write a dedicated dated record file** (JSON, under `docs/demo1a/` alongside the other DEMO-1A
  records, or as a new `.planning/phases/27-.../` document — Claude's discretion, but it must be a
  *tracked* file so it widens the declared-paths set per D27-17) that states the date, the cause,
  and the new measurement.
- **Change `test_no_tracked_population_path_has_moved_since_the_measurement_commit`'s own assertion**
  to compare against the *new* measurement (or to skip/exempt exactly `.gitattributes` with an
  inline citation of the supersession record's path) — but this edit must **cite** the supersession
  record, e.g. in a comment or docstring line naming the record's path and date, so a reader auditing
  the test's history sees why the comparison target moved, rather than a bare literal edit. This is
  what turns an otherwise-indistinguishable "re-pin" into a "supersession by record": the record
  exists independently and the code change points at it, rather than the code change *being* the
  only evidence anything happened.
- **Do not delete or weaken `test_no_tracked_population_path_has_moved_since_the_measurement_commit`
  itself** — CERTIFY-03 explicitly forbids relaxing or deleting an existing test, and D27-11 forbids
  a silent re-pin; the supersession record is the third option that satisfies both constraints
  simultaneously.

**Ordering (D27-17, restated for planning):** if Phase 27 needs to add its own `.gitattributes`
`-text` pins for any new byte-compared certification artifact (see § Governance mechanics below),
those edits must land **before** the RECON-01/02 supersession measurement is taken, or the
supersession record will itself already be stale the moment it's written.

## Evidence-class reachability (D27-05)

`[VERIFIED: docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json + src/hayes_verify/demo1a_control_collectors.py
+ src/hayes_verify/demo1a_evidence_acquisition.py, this session]`. The approved profile's 21
controls map to the six evidence-source classes exactly as follows:

| Class | Controls | Count | Acquisition built (Phase 24)? |
|---|---|---|---|
| `EMS_REPOSITORY_EVIDENCE` | EMS-CTRL-009,010,011,012,013,014,015,017,018,019,020,021,033,039,079 | 15 | **Yes** — `demo1a_repository_evidence_provider.py`, reads via `walk_blobs`/`read_blob_bytes` against the contracted commit of a *fixture* repository |
| `EMS_PLATFORM_EVIDENCE` | EMS-CTRL-022, EMS-CTRL-042 | 2 | **Yes** — `demo1a_platform_evidence_provider.py`, serves from authored/recorded fixture response JSON under `tests/fixtures/demo1a/platform/` (no live transport of any kind exists yet) |
| `EMS_SERVICE_EVIDENCE` | EMS-CTRL-030 | 1 | **No** — resolves `UNSUPPORTED` via the authority-absent fallback, no acquisition attempted |
| `EMS_ORGANIZATIONAL_EVIDENCE` | EMS-CTRL-052 | 1 | **No** — same fallback |
| `EMS_APPLICATION_EVIDENCE` | EMS-CTRL-062 | 1 | **No** — same fallback |
| `EMS_EMS_EVIDENCE` | EMS-CTRL-075 | 1 | **No** — same fallback |

This is `[VERIFIED]` and confirms REQUIREMENTS.md's own ACQUIRE-01 note verbatim: "D24-06 bounded
acquisition to TWO of the profile's six classes... The other four controls (EMS-CTRL-030/052/062/075)
resolve UNSUPPORTED through the existing authority-absent fallback with no acquisition attempted and
no refusal code."

**Whether a read-only GitHub API run (DEMO-1B) could reach each class — the orchestrator's own
hypothesis, not yet a finding, exactly as CONTEXT.md frames it:**

- **`EMS_REPOSITORY_EVIDENCE` — plausibly reachable.** The Phase 24 provider already reads
  repository content at a contracted commit through git-object-shaped primitives
  (`walk_blobs`/`read_blob_bytes`). GitHub's REST/GraphQL API exposes equivalent read-only
  operations (contents API, git trees/blobs API) against a real GitHub repository, so a live seam
  implementing the same `RepositoryEvidenceProvider` protocol against the GitHub API is the most
  direct extension path. `[ASSUMED — this is an architectural plausibility claim about GitHub's API
  surface, not verified against GitHub's current API documentation in this session; the codebase
  itself makes no live-API claim anywhere, correctly, since no live acquisition is authorized in any
  v4.0 phase.]`
- **`EMS_PLATFORM_EVIDENCE` — plausibly, partially reachable, but genuinely unclear.** The two
  committed fixture responses (`platform_response_ems_ctrl_022.json`, `_042.json`) are synthetic
  placeholders (`"detail": "synthetic recorded platform response, authored..."`) that reveal nothing
  about what a live "platform check" actually measures. ACQUIRE-02's own module docstring commits
  only to "a transport-agnostic provider seam that a live implementation can later satisfy without
  changing orchestration or evaluators" — it does not specify GitHub API, another API, or something
  else entirely as the eventual transport. **This class's reachability by a read-only GitHub API run
  specifically cannot be determined from the codebase as it stands; it depends on what EMS-CTRL-022
  and EMS-CTRL-042 actually check**, which is EMS authority content this repository does not itself
  define (EMS applicability/authority is read from `../ems`, out of scope to inspect further here
  under CLAUDE.md § Scope, and no EMS-side control text was found cross-referenced in this tree).
- **`EMS_SERVICE_EVIDENCE`, `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE`,
  `EMS_EMS_EVIDENCE` — not plausibly reachable by a repository-scoped GitHub API.** These four
  classes' names (service, organizational, application, "EMS" itself) describe evidence categories
  that are definitionally outside a single repository's GitHub API surface — organizational and
  service-level facts are not properties of a git repository's contents. No acquisition seam exists
  for any of them today (Phase 24 built none), and no fixture exists to inspect for a hint either.
  `[ASSUMED — based on the class names' plain meaning and the complete absence of any acquisition
  attempt or fixture for these four classes anywhere in the tree; not verified against an EMS
  control-text definition, which this repository does not possess.]`

**What this means for D27-05's packet item.** The "measured options" the packet must offer are: (a)
the full 21-control/six-class profile, with the caveat that 6 of 21 controls already resolve
UNSUPPORTED today regardless of DEMO-1B's transport (they have no acquisition seam at all, live or
fixture); and (b) a subset restricted to `EMS_REPOSITORY_EVIDENCE` + `EMS_PLATFORM_EVIDENCE` (17 of
21 controls), which is the *only* subset with any acquisition precedent in this codebase — but even
this cannot be asserted as "GitHub-API-reachable" with HIGH confidence for the platform class without
either (i) inspecting what EMS-CTRL-022/042 actually check (out of scope), or (ii) the developer
supplying that judgement directly. **The packet's own text must carry this same honesty** — cite the
acquisition-seam evidence for the 15+2 split precisely, and disclose, rather than assert, the
platform class's uncertain live-reachability.

## Checkpoint-record machinery to reuse

`[VERIFIED: source files, this session]`. The full pattern to mirror, in order:

1. **`OFFERED_OPTIONS` / `APPROVING_OPTIONS` constants** (`demo1a_profile_approval_gate.py:161-183`):
   a `dict[str, tuple[str, ...]]` naming every checkpoint item's exact offered option labels, and a
   parallel `dict[str, frozenset[str]]` naming which of those labels counts as approving. A pinned
   test (mirroring `tests/test_demo1a_profile_checkpoint_record.py`) asserts these constants' content
   byte-for-byte, so an option's wording can never silently drift from what a packet already promised
   the developer.
2. **A first-match refusal chain** (`_APPROVAL_CHECKS`, same file, lines 223-233): an ordered tuple of
   `(refusal_code, predicate_name)` pairs, resolved *by name* at call time so a rebinding is
   observable, walked once, first match wins. Phase 27's consumption gate for its own certification
   record (if one is needed — D27-14 requires a named test that fails on any dropped entry or drifted
   digest, which is exactly this shape) should follow the same construction.
3. **The skeleton-record markdown pattern** (`23-CHECKPOINT-PROFILE-REVIEW.md`, read in full above):
   every item starts `NOT YET ASKED` / `NOT YET RULED`; only the orchestrator (never a subagent)
   writes a ruling, verbatim, with a provenance line; the record is committed **alone**, before any
   tracking write (`.planning/STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`); a partial ruling closes
   only what it covers; the record is never auto-approved regardless of `workflow.auto_advance` /
   `_auto_chain_active` / `human_verify_mode`.
4. **`demo1a_checkpoint_ancestry.py`** (Phase 21) is the lower-level git-history-walking machinery
   both `demo1a_profile_ancestry.py` (Phase 23) and any Phase 27 equivalent should compose with,
   never re-implement — it is explicitly the reused four-verb-reader-backed walker other phases
   extend by declaring new paths in their own `*_DECLARED_PATHS` constant (see § Governance
   mechanics).
5. **`portfolio_certification_gate.py`** (v2.0 precedent, different milestone) — read for shape only,
   per CONTEXT.md's own instruction. It confirms the general idea of a "certification gate" module
   that classifies rather than trusts (`_identity_is_the_five_kind_covering`,
   `_certification_refusal_for_stream`, `evaluate_portfolio_certification`) is an established pattern
   in this codebase, not a Phase 27 invention.

**How a free-text item (D27-06) fits.** `OFFERED_OPTIONS`/`APPROVING_OPTIONS` as they exist today
pin discrete labels only. A free-text item (target repo name, SHA, owner-approval evidence) needs
either (a) a distinct constant shape (e.g. a `FREE_TEXT_ITEMS: frozenset[str]` naming which item IDs
take verbatim text instead of a pinned label set, with the record simply not populating that item's
row in `APPROVING_OPTIONS`), or (b) the existing "recorded as the option `Other`, with the text in
the notes" convention `23-CHECKPOINT-PROFILE-REVIEW.md`'s own docstring already documents ("A
free-text answer is recorded as the option `Other`, with the text in the notes"). **Option (b) is
directly reusable with no new code** — it is exactly the shape Phase 23 already built for this exact
situation. Recommend reusing it verbatim rather than inventing a new free-text mechanism.

**How "adopt with edits" (D27-08) fits.** This is a three-way choice (adopt as drafted / adopt with
edits / not adopt now) that the pinned-label pattern can express directly as three `OFFERED_OPTIONS`
entries, with the "adopt with edits" branch's free text captured the same "notes" way as (b) above.
No new machinery needed beyond adding the third label and, in the record-writer, treating "adopt with
edits" as approving-with-modified-content (the edited text becomes the effective authorization
wording, recorded verbatim in the notes) rather than a rejection.

## Certification digest inputs (D27-14/15/16)

`[VERIFIED: source, this session]`. Files/artifacts to digest, and the exact reuse points:

| Input | Path(s) | Digest mechanism to reuse |
|---|---|---|
| Contracts | `schemas/demo1a_target_contract.schema.json`, `schemas/demo1a_supported_control_profile.schema.json`, `schemas/demo1a_assessment_package.schema.json`, `src/hayes_verify/demo1a_contracts.py` | `demo1a_contracts.canonical_json_bytes` / `canonical_json_sha256` (hashlib sha256 over canonical-JSON bytes, delegating to `aa4_run_record_sink.serialize_record` — already the Phase 21 D7 pattern) for the JSON schemas; raw-bytes sha256 (the `.gitattributes`-pin pattern) for the `.py` module if it too needs a byte pin |
| Approved profile | `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` | Same canonical-JSON digest |
| Fixture scenarios | `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`, `tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json`, `_042.json` (and any others the phase enumerates) | Same |
| Golden packages | `tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json`, `phase26-substituted-repository-run/package.json`, `phase26-target-not-registered-refusal/package.json` — **already `.gitattributes`-pinned `-text`** from plan 26-05 | Same canonical-JSON digest; the `-text` pin is already in place, so no new `.gitattributes` edit needed for these three |
| Replay proof | A **fresh invocation** of `demo1a_run_entrypoint.replay_sealed_package` over the three goldens above, at the certifying commit | See "Replay invocation" below |
| Debt register | The deferred-items.md files (25, 26) plus this phase's own — Claude's discretion on exact representation, but D27-14 requires the certification JSON to "carry" it, so at minimum a structured list of DI IDs with disposition (fixed/carried/disclosed) |

**Replay invocation.** `demo1a_run_entrypoint.py`'s CLI surface (`main()`, `-m
hayes_verify.demo1a_run_entrypoint`) exposes `run_assessment` (fresh-run mode: `--target-contract`,
`--profile`, `--registry`, optional `--run-root`, `--ems-repository-root`) but **has no CLI flag for
`replay_sealed_package`** — that function is Python-API-only, taking a `sealed: dict` (the already-
sealed package's own dict), plus `registry`, `run_root`, `clock`, both evidence providers and
`ems_repository_root` from the caller (`demo1a_run_entrypoint.py:809-857`). **The planner has two
options:**
1. Widen `demo1a_run_entrypoint.py`'s own `main()` with a new `--replay-package <path>` mode. This
   edits an already-verified, already-tested Phase 26 file (allowed — it is not in CONTEXT.md's
   out-of-scope list, which only forbids editing the Phase 21 contracts, the approved profile,
   `pyproject.toml`, and DEMO-0 artifacts). Widens `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
   (already includes this file) — no new declared-path entry needed, but the module-count pin
   (`test_every_shipped_demo1a_module_is_reached_by_the_scanner`, currently 19) is unaffected since
   the module already exists; only its own governance-doc reproduction text and any changed line
   count matter for the line-length gate.
2. **Recommended:** write a small, new, dedicated Phase 27 module (Claude's discretion on name, e.g.
   `demo1a_certification_replay.py`) that imports `replay_sealed_package`,
   `build_fixture_providers`, and `default_clock` directly and drives the three goldens, writing its
   own JSON output and printing the command/output for the certification record to cite. This keeps
   the already-verified Phase 26 entry point untouched (lower risk, no re-verification burden on
   already-passing Phase 26 tests) and is the more conservative reading of D27-15's "records the
   command" — the command becomes `./.venv/Scripts/python.exe -m hayes_verify.demo1a_certification_replay`
   (or similar), a fresh, Phase-27-owned, reproducible entry point, exactly mirroring how every prior
   phase (19, 20, 21...) built its own narrow verification module rather than widening an earlier
   phase's surface. **This new module widens the module-count pin (19 → 20) and the declared-paths
   set (26 → 27+), both mechanical, expected edits.**

Output lands under the gitignored `evidence/` root (confirmed: `.gitignore:12` is a bare `evidence/`
entry, covering `evidence/demo1a_runs/` and any subpath) — consistent with Phase 21 D4's run-root
rule and D27-15's own text.

## Governance mechanics

`[VERIFIED: source, this session]`.

- **`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`** (`src/hayes_verify/demo1a_profile_ancestry.py:203-230`):
  currently **26** entries (cardinality-pinned via `_require_cardinality(..., 26)`, a `raise`-based
  check per IN-06, not a bare `assert`). Every new tracked file Phase 27 adds (certification JSON,
  certification MD, checkpoint-record module and its tests, packet MD, skeleton-record MD, any new
  fixture, any new `demo1a_*.py` module) must be added to this frozenset, and the cardinality literal
  bumped to match — the pin fires (`test_the_cardinality_pin_fires_on_a_planted_short_set`) if the
  set and the literal disagree.
- **Module-count pin** (`tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`):
  currently pinned **19** shipped `src/hayes_verify/demo1a_*.py` modules (confirmed:
  `ls src/hayes_verify/demo1a_*.py | wc -l` → 19). Any new `demo1a_*.py` module Phase 27 ships (e.g.
  a certification-record builder, a certification-replay driver, a checkpoint-record module) bumps
  this count and needs its own one-line docstring entry in the test's own explanatory listing
  ("plan 27-NN added `demo1a_....py`" — matching the existing style exactly).
- **`.gitattributes` `-text` pins:** the file already carries four documented pin groups (WR-02;
  N1/N2 Lane A; the two frozen contract schemas; the three Phase 26 goldens). Any *new* Phase 27
  artifact a test byte-compares (per D27-17's rule) needs its own `-text` line with the same
  explanatory-comment convention the existing four groups use. **This is the "last `.gitattributes`
  edit"** the D27-11 ordering constraint refers to — it must land before the RECON-01/02 supersession
  measurement.
- **Credential sweep** (`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`):
  derives its scanned surface from `git ls-files` unioned with `git ls-files --others
  --exclude-standard` — i.e. it automatically covers any newly *tracked* file with no manual
  registration step (per ACQUIRE-04's own finding: "coverage follows from placement"). **No action
  needed beyond making sure new Phase 27 files are actually tracked** (git-added) before the
  certifying full-suite run, so the sweep sees them.
- **Line-length regression gate** (`tests/test_lint_line_length_regression.py`): governs `src/*.py`
  and `tests/*.py` only (`_tracked_python_surface`); any new `demo1a_*.py` module or `test_demo1a_*.py`
  test file Phase 27 adds falls automatically under this gate's `gated` surface (no manual step), and
  must not introduce new E501 violations beyond the pinned 16-entry single-token carve-out
  (`_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16`, identity-pinned, not just count-pinned) — a new
  Phase 27 file needing a 17th carve-out entry is possible but should be avoided if the wording can
  be reflowed instead.
- **DI-26-06 (the `test_demo0_terminal_determinism` timeout margin):** confirmed still a live risk —
  the build already sat 1.4s under its 180s budget before Phase 26, and the walked history has grown
  further since. D27-13 is the exact, already-locked handling: if the certifying full run's *only*
  failure is a `TimeoutExpired` in this file, record the summary line exactly as printed, then rerun
  that one file alone (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
  tests/test_demo0_terminal_determinism.py`, confirmed pattern from 19-12's own GAP_GATE_PASS1 run,
  ~88s for 14 tests in that measurement, so a single-file rerun is well under the 600s watchdog) with
  no other pytest process running, and record both results. **Never re-describe the full run as
  green** if this happens.

## Recommended plan decomposition (wave ordering)

CONTEXT.md's own ordering constraint, restated as a concrete wave sequence:

1. **Wave 0 — targeted confirmation, no code changes.** Run `tests/test_lint_line_length_regression.py`
   alone to enumerate DI-25-03's exact second failing node ID (flagged unresolved above). Optionally
   re-confirm the DI-25-01/DI-26-04/DI-25-02 single-file reproductions cited in this research are
   still current at the plan's own HEAD (they may have moved since 2026-09-25's measurements if any
   commit landed between research and planning).
2. **Wave 1 — gap-closure fixes (D27-10).** For each of DI-25-01 (x2), DI-26-04, DI-26-01/DI-26-02
   (re-confirm unchanged, no fix needed — they are the v3.0 residual), DI-25-03 (x2), DI-25-02:
   attempt a within-the-rules fix per the analysis above; where none exists (DI-25-02 certain, DI-25-03
   likely, DI-25-01 uncertain per the four candidate fixes above), record the disposition honestly and
   route to the checkpoint. **No existing test is relaxed or deleted (CERTIFY-03's own clause).**
3. **Wave 2 — the last `.gitattributes` edit.** Add any `-text` pins Wave 1's fixes or Wave 4's new
   certification artifacts need. This must be the phase's *final* `.gitattributes` touch.
4. **Wave 3 — RECON-01/02 supersession measurement (D27-11).** Write the dated supersession record,
   after Wave 2's `.gitattributes` edits, per D27-17's ordering rule. Update
   `test_no_tracked_population_path_has_moved_since_the_measurement_commit`'s comparison target with
   an explicit citation of the new record — never a silent re-pin.
5. **Wave 4 — certification digests (D27-14).** Build the certification JSON + MD, digesting
   contracts, profile, fixture scenarios and goldens (canonical-JSON sha256, reusing
   `demo1a_contracts.canonical_json_bytes`). **Any tracked-file edit after this wave stales the
   digests** — this wave must be the last content-producing wave before the measurement wave.
6. **Wave 5 — the certifying full suite + fresh replay (D27-13/D27-15).** Run the full suite once, in
   the background, never concurrently with another pytest; record the summary line exactly as
   printed, never from a piped exit code. If the only failure is the DI-26-06 timeout, apply D27-13's
   handling. Separately, run the fresh replay over the three goldens (a new, dedicated small module —
   see § Replay invocation), recording its command and JSON output under `evidence/demo1a_runs/`.
7. **Wave 6 — the packet + skeleton record (D27-04/05/06/07/08/09).** Write `27-REVIEW-PACKET.md`
   (Phase 23 pattern) and the skeleton `27-CHECKPOINT-....md`, every item `NOT YET ASKED`/`NOT YET
   RULED`, pinned option labels tested per `OFFERED_OPTIONS`. Commit this record **alone**, before
   any tracking write.
8. **Wave 7 — the blocking checkpoint.** The orchestrator, in the main session, asks each item
   through its own `AskUserQuestion` call, never relayed through a subagent, and writes each ruling
   verbatim. This is not a plan task an executor can perform; it is the orchestrator's own act, per
   D27-01.

Waves 1-6 can be further split into individual plans by the planner; the constraint that matters is
the **wave-to-wave ordering**, not the plan count within a wave.

## Known limitations to enumerate (D27-16)

Each must be enumerated with its own citation, per D27-16's "Enumerated, each cited" rule. At
minimum, from this research:

| Limitation | Citing record/test |
|---|---|
| Every DEMO-1A result is non-PASS/FAIL; RESULT-02 is structurally unreachable | `schemas/demo1a_assessment_package.schema.json`'s closed `control_outcome` enum (RESULT-01/02, `.planning/REQUIREMENTS.md`); `tests/test_demo1a_result_rules.py` |
| DEMO-0 measured 0 of 80 controls demo-eligible | `generated/demo/demo_0_summary.json`; `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` |
| Results are fixture-only; no live acquisition occurred in any v4.0 phase | CLAUDE.md § Scope; `.planning/REQUIREMENTS.md`'s "Authority domain" statement |
| DI-25-04 — `_usable_records` does not de-duplicate by `evidence_record_id` (defence-in-depth gap, no live path demonstrated) | `.planning/phases/25-.../deferred-items.md` DI-25-04 |
| DI-25-05 — an `EVIDENCE_MISSING` result can carry non-empty `evidence_citations` (design question, not a defect) | `.planning/phases/25-.../deferred-items.md` DI-25-05 |
| DI-26-07 — platform evidence records carry the contracted commit's committer instant, not a per-fixture or run-clock instant (developer-accepted, R26-01) | `.planning/phases/26-.../deferred-items.md` DI-26-07; `26-CLOSE-RULINGS.md` R26-01 |
| DI-26-09 — carried-open items (WR-10 prose-exemption keying, IN-01 no NUL/reserved-name check, IN-03 last-wins de-dup, T-26-110/register-citation drift, caller-controlled `registry`/`ems_repository_root`) | `.planning/phases/26-.../deferred-items.md` DI-26-09; R26-04 |
| DI-26-10 — items carried open by R26-06 (goldens' time coincidence, T-26-01/02 citation shape, missing 26-12-SUMMARY note) | `.planning/phases/26-.../deferred-items.md` DI-26-10; R26-06 |
| Only the repository and platform evidence-source classes have any acquisition precedent (live or fixture); the other four resolve UNSUPPORTED unconditionally today | This research, § Evidence-class reachability; `.planning/REQUIREMENTS.md` ACQUIRE-01 |
| No aggregate score, grade or percentage anywhere in the package | RESULT-05, `tests/test_demo1a_result_rules.py::test_the_score_property_ban_fires_on_a_planted_property` |
| Whatever Wave 1 could not gap-close within the rules (DI-25-02 certain; DI-25-03 and DI-25-01 pending the plan's own disposition) | This phase's own gap-closure record, to be written |

An opening statement — "this package certifies the build, not any target's compliance" — must
precede the enumeration, per D27-16's own text.

## Common Pitfalls

### Pitfall 1: Treating the "8 failures" as 8 units of new work
**What goes wrong:** A plan that tries to "fix all 8" duplicates work on DI-26-01/DI-26-02, which are
the unchanged v3.0 baseline residual, not new debt.
**Why it happens:** Nothing in the existing planning record states the node-id identity between the
v3.0 D2 residuals and DI-26-01/DI-26-02 explicitly before this research.
**How to avoid:** Cite this research's mapping table directly in the plan; re-confirm the two node
IDs are unchanged rather than attempting a "fix."
**Warning signs:** A task with a `<verify>` step targeting
`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` or
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` expecting it to turn green.

### Pitfall 2: Fixing DI-25-01 by touching the DEMO-0 artifact
**What goes wrong:** The most "obvious" fix — normalising the file's line endings to match the
config, or re-checking it out — directly violates "the file is never rewritten to 'fix' it" and
CERTIFY-03's "no DEMO-0 artifact changed" clause.
**Why it happens:** The failure looks content-related (CR count, blob mismatch) even though the root
cause is environment config, not content.
**How to avoid:** Any fix must leave `generated/demo/demo_0_external_target_criteria.json`'s bytes
identical; the fix targets the test's assertion or the environment, never the artifact.
**Warning signs:** A task whose file list includes any path under `generated/demo/` or `docs/demo/`.

### Pitfall 3: A silent RECON re-pin
**What goes wrong:** Editing `BRANCH_MEASUREMENT_COMMIT` or a row's `branch_blob` literal directly to
make the test pass, with no supersession record.
**Why it happens:** It's the smallest possible diff and looks like "updating a pin," a pattern used
correctly elsewhere in this codebase for genuinely-corrected measurements.
**How to avoid:** The module's own docstring names this exact anti-pattern; the fix must be a new,
separately dated, separately named, cited record — never an in-place literal edit with no
accompanying record.
**Warning signs:** A diff that touches `BRANCH_MEASUREMENT_COMMIT`'s value with no new file in the
same commit.

### Pitfall 4: Taking the digests before the last governance edit
**What goes wrong:** Computing certification digests, then later adding a `.gitattributes` pin or a
declared-path entry for a file the digest already covered — silently staling the certification.
**Why it happens:** Governance bookkeeping (declared-paths, module-count, `.gitattributes`) feels like
a separate, lower-priority concern from "the real content."
**How to avoid:** Follow the wave ordering above exactly: all `.gitattributes`/declared-path/module-
count edits happen in or before Wave 2-4; digests are Wave 5; nothing tracked changes after.
**Warning signs:** A commit after the certification-digest commit that touches any file the
certification JSON names.

### Pitfall 5: Judging the full-suite run from a piped exit code
**What goes wrong:** Using `| tail` or similar on the full-suite invocation and trusting the pipe's
own exit status.
**Why it happens:** It's the natural way to capture just the last few lines of hours of output.
**How to avoid:** Redirect to a file (`> output.txt 2>&1; echo "EXIT=$?" >> output.txt`, the
established pattern in every prior phase's close-measurement doc) and read the `EXIT=` line from the
file itself, never a piped command's own exit code (CLAUDE.md memory: "Piped pytest exit code is
tail's, not pytest's").
**Warning signs:** A `<verify>` one-liner containing `| tail` or `| grep` immediately after the pytest
invocation with no `EXIT=` marker written to the output file.

### Pitfall 6: Running the full suite with a stray `.pytest-temp-*` or a concurrent python process
**What goes wrong:** A stray basetemp directory from a prior run, or a concurrent pytest process,
corrupts either the credential sweep (unaccounted skip, per Phase 19's own § H finding) or the run
itself (guard.py denies concurrent pytest; shared basetemp collisions, per CLAUDE.md memory).
**How to avoid:** Follow the exact 19-09/19-13 precondition sequence: list `.pytest-temp-*`
directories, confirm none is stray before the run starts, confirm 0 running python processes
(`tasklist //FI "IMAGENAME eq python.exe" //NH`), never pass `--basetemp` explicitly (the default,
in-repo, `.pytest-temp/` location is itself gitignored and handled by the credential sweep's own
pinned-unreadable-paths accounting).
**Warning signs:** Any `--basetemp=...` flag in the certifying full-suite invocation.

## Code Examples

### Cardinality pin pattern (reuse verbatim shape for any new declared-path or module-count constant)
```python
# Source: src/hayes_verify/demo1a_profile_ancestry.py:203-234
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS: Final[frozenset[str]] = frozenset(
    {
        # ... one literal path string per line ...
    }
)
_require_cardinality(
    "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
    PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS,
    26,  # bump this literal in the same commit that adds/removes a path
)
```

### Canonical-JSON digest (reuse for every certification digest entry)
```python
# Source: src/hayes_verify/demo1a_contracts.py:515-530
def canonical_json_bytes(document: dict) -> bytes:
    ...  # delegates to aa4_run_record_sink.serialize_record

def canonical_json_sha256(document: dict) -> str:
    """The sha256 hex digest of `canonical_json_bytes(document)`."""
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
```

### Checkpoint free-text item (reuse verbatim convention)
```markdown
<!-- Source: 23-CHECKPOINT-PROFILE-REVIEW.md's own documented convention -->
A free-text answer is recorded as the option `Other`, with the text in the notes.
```

### Full-suite invocation, background-safe, exit-code-honest (reuse verbatim shape)
```bash
# Source: 19-CLOSE-MEASUREMENTS.md § H, adapted (drop D19-38's now-superseded -p flag choice per
# current pyproject.toml netblock plugin path if it has changed; confirm at plan time)
./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock \
  > "<scratch-output-path>/full-suite.txt" 2>&1; \
  echo "EXIT=$?" >> "<scratch-output-path>/full-suite.txt"
# Read the summary and EXIT= lines FROM THE FILE, never from a piped exit code.
```

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | DI-25-03's second failing node ID is a companion test in `tests/test_lint_line_length_regression.py` affected by the same `.claude/hooks/*.py` ungated-surface cause, but this research could not independently confirm its exact name. | § The v3.0 bar and the 8 current failures | A gap-closure task written against a guessed node ID would fail its own `<verify>` step; must be confirmed by a Wave 0 targeted run before the plan names it. |
| A2 | A read-only GitHub API run could plausibly reach `EMS_REPOSITORY_EVIDENCE` via GitHub's contents/git-trees API. | § Evidence-class reachability | If GitHub's API cannot supply the specific evidence shapes EMS-CTRL-009 etc. require (e.g. requires access git-notes, LFS content, or private submodules the API handles differently), the packet's D27-05 options would overstate reachability. Not verified against GitHub's current API docs. |
| A3 | `EMS_PLATFORM_EVIDENCE`'s live reachability is genuinely undetermined (not merely unresearched) because the codebase's own fixtures are synthetic placeholders and the EMS-side control definitions for EMS-CTRL-022/042 are out of scope to inspect. | § Evidence-class reachability | If the developer or EMS authority already has a clear answer, the packet may understate confidence unnecessarily; low risk since D27-05 explicitly wants honest, cited uncertainty rather than a guess. |
| A4 | The repository-local `core.autocrlf` drift from `true` to `false` happened via an untracked, undocumented action (IDE or manual `git config`) between Phase 23's close and Phase 26's research session, with no way to pin an exact date from this repository's own history. | § DI-25-01 root cause | If a developer recalls an explicit reason (e.g. deliberately set for a specific tool), the "undetermined" framing in the certification record would be wrong; low risk since the record correctly states it could not be determined rather than inventing a reason. |
| A5 | Widening `demo1a_run_entrypoint.py`'s CLI (option 1 in § Replay invocation) is within Phase 27's authorized scope, since CONTEXT.md's out-of-scope list does not name this file. | § Certification digest inputs | If the developer intends this file to be as frozen as the Phase 21 contracts, editing it would be an overreach; recommend option 2 (new dedicated module) specifically to avoid this risk. |

## Open Questions

1. **Is DI-25-01 fixable within the rules at all, or is it a fourth checkpoint item alongside DI-25-02
   (and possibly DI-25-03)?**
   - What we know: three of the four candidate fixes (§ DI-25-01 root cause) are blocked or awkward
     under D27-12's hard limits; the fourth (re-deriving the comparison in Python rather than trusting
     git's own clean filter) is plausible but requires a judgement call on whether it "weakens" the
     existing assertion.
   - What's unclear: whether the planner's judgement call on option 2 should be made unilaterally or
     surfaced to the developer as part of the checkpoint's disposition record.
   - Recommendation: the plan should attempt option 2 first (it is the only genuinely rules-compliant
     candidate), verify it against a synthetic RED control (config forced to each of `true`/`false`,
     both must pass) before trusting it, and if it cannot be made to work, route to the checkpoint
     alongside DI-25-02.

2. **How many checkpoint items does the developer actually see, given D27-10's gap-closure attempt
   might leave 1-3 of the 6 new-since-v3.0 failures unfixed?**
   - What we know: D27-10 predicts DI-25-02 as "the likely case." This research's own analysis
     suggests DI-25-03 is equally likely unfixable (protected `.claude/hooks/` path), and DI-25-01 is
     uncertain.
   - What's unclear: the exact final count until Wave 1 actually executes.
   - Recommendation: the plan should not hard-code an expected count of unfixable items in its own
     success criteria; state the criterion as "every unfixed failure is disclosed as its own
     checkpoint item, whatever that count turns out to be."

3. **Does "any risk acceptance rated high or above" (D27-07 item 7) scope to Phase 27's own threat
   register only, or to the cumulative register across Phases 21-27?**
   - What we know: Phase 23's own item 7 text ("No Phase 23 plan requests one, so none is put to you
     here") scoped to Phase 23 only.
   - What's unclear: whether Phase 27's equivalent item should re-scan Phases 24-27 (since 23's own
     item 7 already covered through Phase 23) or just Phase 27's own new threat rows.
   - Recommendation: scope to Phase 27's own plans' threat registers, consistent with Phase 23's own
     precedent of scoping to itself; note in the packet that Phases 21-23's item-7-equivalent
     coverage is inherited, not re-asked.

4. **Exact naming and JSON schema shape for `DEMO_1A_CERTIFICATION.json`** (Claude's Discretion per
   CONTEXT.md) — left fully open for the planner; no research constraint beyond D27-14's content list
   and the "test-pinned, fails if any entry dropped or digest drifts" requirement.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (installed; `[VERIFIED: repeated use throughout this session and every prior phase's close record]`) |
| Config file | `pyproject.toml` (`[tool.pytest...]` section — byte-unchanged is itself a CERTIFY-03 clause; do not edit) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <specific test file>` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock` (no path filter; never `--basetemp`; background, never concurrent with another pytest) |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CERTIFY-01 | Certification record carries every digest; a named test fails on any dropped entry or drifted digest | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py` (or whatever name the plan chooses) | ❌ Wave 4 — module and test both new |
| CERTIFY-02 | Packet + skeleton record exist, option labels pinned, nothing pre-ruled | unit + manual (the checkpoint itself) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification_checkpoint.py` (or chosen name) for the record-shape assertions; the ruling itself is **manual-only**, performed by the orchestrator, never automated | ❌ Wave 6 — new |
| CERTIFY-03 | Full suite no smaller/no less green than v3.0 (2481 passed, 2 residual); no test relaxed/deleted; DEMO-0 artifacts and `pyproject.toml` byte-unchanged | integration (full suite) + unit (byte-unchanged pins, already-existing) | Full suite: see above. Byte-unchanged: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_demo0_byte_unchanged.py`; `pyproject.toml` unchanged: `git diff --quiet HEAD~<phase-start> -- pyproject.toml` (or against the phase-start commit) | ✅ (byte-unchanged tests already exist; the full-suite run itself is the phase's own measurement, not a pre-existing test file) |

### Sampling Rate
- **Per task commit:** targeted single-file pytest run for whatever file(s) the task touched
  (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`), plus
  `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_credential_sweep.py` if the
  task added a new tracked file.
- **Per wave merge:** re-run every gap-closure target file together
  (`tests/test_demo1a_demo0_byte_unchanged.py tests/test_demo1a_reconciliation.py
  tests/test_lint_line_length_regression.py`) plus the governance-pin tests
  (`tests/test_demo1a_phase_governance.py`, `tests/test_demo1a_profile_ancestry.py` or its Phase-27
  successor) before moving to the next wave.
- **Phase gate:** the full suite (Wave 5), backgrounded, exit code read from file, never piped;
  followed by the fresh replay run.

### Wave 0 Gaps
- [ ] Confirm DI-25-03's exact second failing node ID (`tests/test_lint_line_length_regression.py`
      alone) — needed before Wave 1's gap-closure plan can name a concrete `<verify>` target.
- [ ] Re-confirm DI-25-01/DI-26-04/DI-25-02's single reproductions are unchanged at the plan's actual
      starting HEAD (this research's measurements are pinned to `860f6aa110`, 2026-09-25; if any
      commit lands between research and plan execution, re-measure).
- [ ] No new test framework or fixture infrastructure is needed — pytest, `-p tests.aa4_suite_netblock`
      and the existing `demo1a_*` fixture directories already cover every behavior this phase adds.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | This phase performs no authentication; the checkpoint is a human governance gate, not an auth boundary |
| V3 Session Management | No | N/A |
| V4 Access Control | Partial — file-write confinement | Reuses the existing atomic, confined-root package writer pattern (`demo1a_assessment_package_writer.py`) if the certification writer needs the same path-traversal/junction/symlink refusals; otherwise N/A since the certification record is a simple, single-target write under `docs/demo1a/` |
| V5 Input Validation | Yes | JSON Schema (`jsonschema` library, `Draft202012Validator`, already the project's standard) for the certification record's own shape, mirroring every prior `demo1a_*` schema |
| V6 Cryptography | Partial | sha256 digests only, for content-identity (not secrecy) purposes — `hashlib.sha256`, already the project's standard via `canonical_json_sha256`; never hand-roll a hash |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A checkpoint record that reads as ruled when it was not performed | Repudiation / Spoofing (of developer intent) | The skeleton-record pattern (`NOT YET ASKED`/`NOT YET RULED` defaults, orchestrator-only write, committed alone before consumption) — already a CLAUDE.md-mandated control, not a new one this phase invents |
| A threat-register row naming a mitigation that was never built | Repudiation | CLAUDE.md's own threat-model rule: every `mitigate` row must name an existing or phase-created enforcing check; `accept` rows need a rationale. Applies to this phase's own plans exactly as to every prior phase's |
| A digest that silently drifts after being taken (tampering with the certified build's own definition) | Tampering | The wave-ordering constraint (digests last, before the immutable measurement wave) plus a named test asserting the digest matches a fresh recomputation, mirroring `test_demo1a_profile_checkpoint_record.py`'s own pattern |
| A supersession record that quietly replaces history instead of appending to it | Repudiation / Tampering (of the audit trail) | The append-only, dated, cited-record convention already established for RED ledgers and now required for the RECON-01/02 supersession by D27-11 |

## Sources

### Primary (HIGH confidence — read directly from the repository this session)
- `.planning/phases/27-certification-the-closing-review-gate/27-CONTEXT.md` — full developer-ruling record
- `.planning/REQUIREMENTS.md` — CERTIFY-01..03, full v4.0 requirement chain, DEMO-1B bounds
- `.planning/STATE.md` frontmatter — Phase 26 close state, 8-failure attribution summary
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` — the v3.0 bar (run 2: 2 failed, 2481 passed) and its exact failing node IDs
- `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` — DI-25-01..05
- `.planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md` — DI-26-01..10, close rulings R26-01..06
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-VERIFICATION.md` — 11/11 must-haves, final close figures
- `tests/test_demo1a_demo0_byte_unchanged.py`, `tests/test_demo1a_reconciliation.py` — DI-25-01/DI-26-04's own tests and docstrings
- `.gitattributes`, `.git/config` — existing pins, current local `core.autocrlf` value
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-RESEARCH.md`,
  `.planning/phases/21-contracts-the-contracts-review-gate/21-01-PLAN.md`,
  `.planning/phases/23-supported-control-profile-its-approval-gate/23-03-PLAN.md`,
  `.planning/phases/26-assessment-package-orchestration-entry-point/26-RESEARCH.md` — the
  `core.autocrlf` timeline
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` — 21-control/six-class mapping
- `src/hayes_verify/demo1a_control_collectors.py`, `src/hayes_verify/demo1a_evidence_acquisition.py` — acquisition scope (15+2 of 21)
- `src/hayes_verify/demo1a_profile_approval_gate.py`, `demo1a_checkpoint_ancestry.py`,
  `demo1a_profile_ancestry.py`, `demo1a_contracts.py`, `demo1a_run_entrypoint.py` — reusable machinery
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md`,
  `23-REVIEW-PACKET.md` — the checkpoint-record and packet pattern to mirror
- `./CLAUDE.md` — threat-model rule, human-checkpoint rules, environment invariants, scope

### Secondary (MEDIUM confidence)
- `tests/test_lint_line_length_regression.py`, `tests/test_demo1a_phase_governance.py`,
  `tests/test_aa4_suite_credential_sweep.py` — governance-gate mechanics, read but not independently
  re-executed this session (targeted reruns recommended at Wave 0)

### Tertiary (LOW confidence, flagged in Assumptions Log)
- GitHub API reachability claims for `EMS_REPOSITORY_EVIDENCE`/`EMS_PLATFORM_EVIDENCE` (A2, A3) — not
  verified against GitHub's own API documentation in this session, and not verifiable against EMS's
  own control definitions (out of scope, `../ems`)

## Metadata

**Confidence breakdown:**
- Standard stack: N/A — no external technology; HIGH confidence this phase needs none
- Architecture (checkpoint/digest/reconciliation reuse): HIGH — every pattern cited was read directly
  from working, tested source in the tree
- The 8-failure mapping and the v3.0-residual identity finding: HIGH — both node-id lists were read
  verbatim from committed planning records and compared directly
- DI-25-01 root cause: HIGH on the mechanism (autocrlf/hash-object interaction, confirmed against the
  actual test assertion text); MEDIUM on the exact fix recommendation (genuinely a planner judgement
  call, not a settled fact)
- DI-26-04 supersession requirements: HIGH — directly derived from the test's own docstring and code
- Evidence-class reachability: MEDIUM for the repository/platform split (verified from code); LOW for
  the live-GitHub-API-specific reachability claim (flagged A2/A3)
- Pitfalls: HIGH — five of six are drawn from this codebase's own documented incidents (CLAUDE.md
  memory entries, prior phase SUMMARY findings), not generic advice

**Research date:** 2026-09-25
**Valid until:** This research is tied to HEAD `860f6aa110` and the Phase 26 close state. Any commit
that changes `.git/config`'s `core.autocrlf`, adds/removes a tracked file, or lands a new full-suite
run invalidates the specific node-id and count figures above (though not the architectural/pattern
findings). Re-measure before planning if more than a few days, or any intervening commit, separates
this research from plan execution.
