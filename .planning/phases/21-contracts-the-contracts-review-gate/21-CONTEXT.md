# Phase 21: Contracts & the Contracts Review Gate - Context

**Gathered:** 2026-09-17
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 21 writes the three DEMO-1A contracts and the contracts decision record, then stops at a single
blocking human checkpoint. Its deliverables:

- **Three JSON Schemas** (CONTRACT-01..03): target contract, supported-control profile, assessment
  package. Each structural constraint needs a negative control observed firing.
- **The four hard result rules plus the closed outcome enum** (RESULT-01..05), enforced by the package
  schema by construction, each with its own named negative control.
- **A contracts decision record** (CONTRACT-04) that proposes each item and silently defaults none.
- **One blocking `checkpoint:human-verify`** (CONTRACT-05) that puts all of the above to the developer,
  along with Phase 20's 289 agent-authored judgements (`20-UAT.md` item 1).
- **The check behind success criterion 5**: no Phase 22+ artifact predates the recorded ruling.

**Not in this phase:**
- Choosing the EMS pin, fixture marker, volatile allowlist, package locations, Wave 2D bundle
  reference or origin/main adoption. The record **proposes** these; only the developer's ruling at the
  checkpoint chooses (start ruling Q12, CONTRACT-04).
- Applicability resolution (Phase 22), the profile's actual control contents and its approval gate
  (Phase 23), target resolution and acquisition (Phase 24), collectors and evaluators (Phase 25), and
  the package writer and entry point (Phase 26).
- Copying any `origin/main` code. The decision record may propose shape-level adoption only (D21-15).
- Any live access, any real run, and naming or contacting a target. CLAUDE.md § Scope is unchanged.
- Re-ruling anything already ruled: start rulings Q1-Q15, D20-19, D20-20, and the 2026-09-17 rulings
  on `20-UAT.md` item 2.

</domain>

<decisions>
## Implementation Decisions

**Provenance of every decision below.** Each was selected by the developer on 2026-09-17 through the
orchestrator's own `AskUserQuestion` in the main session, during `/gsd-discuss-phase 21`. No subagent
relayed any question or answer. Every option labelled "(Recommended)" was the orchestrator's own
recommendation; selecting it is the developer's decision. The full option sets are in
`21-DISCUSSION-LOG.md`.

**Already decided, not re-opened** (`.planning/v4.0-MILESTONE-START-RULINGS.md`):
- Contracts come first, with a stop for developer review (Q4).
- All four result rules are hard requirements (Q9).
- Replay is byte-identical canonical JSON except for an exactly pinned, non-vacuous volatile allowlist
  (Q10).
- Golden packages are tracked and swept under a named test; run output goes under an ignored root
  (Q11).
- The EMS pin is re-measured and proposed here, and confirmed only by the developer (Q12).
- Profile controls whose authority does not arrive resolve `UNSUPPORTED` or `HUMAN_REVIEW_REQUIRED`
  (Q3).

### Outcome vocabulary (RESULT-01, RESULT-03, RESULT-04)

- **D21-01: The per-control outcome enum reuses DEMO-0's tokens.** The closed enum is `PASS`, `FAIL`,
  `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP` and `NOT_APPLICABLE` (see D21-02). The same
  word means the same thing in DEMO-0 (`schemas/demo0_control_support_matrix.schema.json`) and in
  DEMO-1A. RESULT-01's wording "`HUMAN_REVIEW`" is read as `HUMAN_REVIEW_REQUIRED`. The planner must
  not introduce a second spelling. The enum has no default branch, which a named negative control
  proves. — **Reversibility:** costly — every later phase's evaluators, per-state counts and golden
  packages are written against these tokens.
- **D21-02: `NOT_APPLICABLE` is an outcome, and it must cite the EMS applicability rule source.** Like
  `PASS`/`FAIL` citing evidence records (RESULT-02), the schema rejects a `NOT_APPLICABLE` that cites
  no applicability rule source (APPLIC-03's citation shape). Unresolved or unknown applicability can
  never yield it (APPLIC-02). Phase 21 ships the schema half of this: a negative control for an
  uncited `NOT_APPLICABLE`.
- **D21-03: Missing and conflicting evidence authority are one outcome, `AUTHORITY_GAP`, with a required
  closed reason code.** The reason vocabulary distinguishes at least missing from disagreeing sources,
  following DEMO-0's `EVIDENCE_AUTHORITY_SOURCES_DISAGREE` pattern. The exact reason-code list is
  planner discretion within that constraint. The schema rejects `AUTHORITY_GAP` without a reason code.
  `AUTHORITY_GAP` stays distinct from `FAIL`, `UNSUPPORTED` and `HUMAN_REVIEW_REQUIRED` (RESULT-04).
- **D21-04: The run-level terminal status is its own closed enum.** It has a dedicated
  no-control-resolved value (illustrative name `NO_CONTROL_RESOLVED`). The schema requires that value,
  through a conditional `allOf`/`if-then` over the per-state counts, whenever zero controls resolved.
  It is never success-shaped: none of its tokens may contain a success word (e.g. PASS, SUCCESS, OK,
  COMPLETE), and a named test checks the no-resolution value against that ban. "Resolved" means an
  outcome of `PASS`, `FAIL` or `NOT_APPLICABLE`; the planner must state this definition in the schema
  description and pin it with a test. The exact token names are planner discretion within these
  constraints. The illustrative names in the discussion were examples, not rulings.

### Contract linkage (CONTRACT-01..03)

- **D21-05: The assessment package embeds an exact copy of the target contract and approved profile it
  ran under, plus a canonical-JSON sha256 digest of each.** A package can be read and replayed on its
  own. A named negative control proves a tampered embedded copy fails its digest check. The
  canonicalisation must be the same one Q10's replay comparison uses, so there is one canonical-JSON
  definition, not two.
- **D21-06: Three schema files share one common definitions schema through `$ref`.** The three files
  are `schemas/demo1a_target_contract.schema.json`,
  `schemas/demo1a_supported_control_profile.schema.json` and
  `schemas/demo1a_assessment_package.schema.json`. The common schema (name is planner discretion,
  `demo1a_` prefix per D20-11) holds the outcome enum, the 40-hex SHA pattern and the citation shapes,
  so each is defined exactly once. Validation uses `jsonschema.Draft202012Validator` with a
  `referencing.Registry`, following the existing call shape in `src/hayes_verify/aa4_evidence_contract.py`.
  Every schema has `additionalProperties: false` at every object level, with a negative control.
- **D21-07: "A profile without an approval record cannot be consumed" (CONTRACT-02) is enforced
  twice.**
  1. The profile schema requires the approval block.
  2. A minimal profile-consumption gate refuses with a named reason code when the approval block is
     absent or malformed.

  Each has its own negative control. Phase 21 ships only that refusal gate. Loading and using a real
  profile, and the profile approval gate itself, are Phase 23's job.
- **D21-08: The approval block must cite a committed ruling record by path and commit.** That record
  holds the developer's verbatim ruling. A named test checks that the cited file exists at the cited
  commit and contains a ruling section. Free-text approver fields alone do not satisfy the schema.
  Fixture profiles carry an explicit fixture-approval marker that the consumption gate can never
  accept as real approval, which a named negative control proves. This is CLAUDE.md § Human
  checkpoints made structural: an agent can author a profile, but not an approval that passes.
  — **Reversibility:** costly — Phase 23's approval gate and every golden package's embedded profile
  depend on this shape.

### Review checkpoint shape (CONTRACT-05, success criterion 5)

- **D21-09: One blocking checkpoint, at the end of the phase.** It presents:
  - the three contracts;
  - the result-rule negative controls, with their observed RED evidence;
  - the decision record (D21-13..D21-15);
  - the 289 judgements (D21-10).

  Each item is its own separate `AskUserQuestion` item, ruled and recorded verbatim in a committed
  checkpoint record before any tracking write. The checkpoint is `checkpoint:human-verify
  gate="blocking"`. It is never auto-approvable regardless of `workflow.auto_advance`, and never
  satisfied by agent-authored text. An executor that reaches it must halt, not rule (the 20-12
  precedent). The orchestrator asks the question itself; it is never relayed through a subagent.
- **D21-10: The 289 judgements are reviewed in tiers.**
  - **Read in full:** all 41 `adapt` rows and all 12 `blocked-pending-authority` rows.
  - **Grouped summary:** the 225 `reference-only` and 11 `not-relevant` rows, with a way for the
    developer to flag any individual row.

  The ruling must state exactly which rows it covers. Under CLAUDE.md's partial-ruling rule, a ruling
  closes only the rows it covers. `20-UAT.md` item 1 is updated to say precisely what was and was not
  reviewed. The reconciliation record's `judgement_review_state` is a schema `const` and is **not**
  flipped by this phase unless the planner surfaces that question to the developer at the checkpoint.
  It is never flipped by inference.
- **D21-11: A partial rejection or amendment triggers in-phase revision and a re-ask.** Gap-closure
  plans within Phase 21 revise only the rejected parts. A new blocking checkpoint then asks about
  exactly those parts. Approved parts stay approved and are not re-asked. Phase 22 does not begin until
  every part of the set is approved.
- **D21-12: "Predates the ruling" is measured by git ancestry, not timestamps.** Every commit touching a
  Phase 22-27 path must have the ruling-record commit as an ancestor
  (`git merge-base --is-ancestor`). The check runs through the existing read-only reader's allowed
  verbs (`merge-base` is already in `ALLOWED_GIT_VERBS`), with a negative control that plants a
  pre-ruling commit on a throwaway baseline. The planner must define "a Phase 22-27 path" concretely:
  phase directories plus the artifact paths those phases will create.

### Decision-record latitude (CONTRACT-04)

- **D21-13: Each decision-record item lists the real alternatives, the measured facts behind each, and
  exactly one recommendation labelled as the agent's.** The developer picks at the checkpoint. The
  contracts are drafted against the recommendation. If the developer picks otherwise, D21-11 applies.
  No item may be left with a value chosen by default.
- **D21-14: The EMS pin is framed as "measure fresh, disclose all".** The phase re-measures `../ems`
  during planning or execution and proposes the exact 40-hex HEAD, stating its branch, exact-tag status
  and dirty-path count. It also lists "request a tagged release from EMS governance" as an alternative.
  It never proposes working-tree or candidate state as authority. Measured at discussion time, as
  context only: HEAD `62a8955` (`62a8955dc28d9458cd1167fad314926e057c31fc`), branch
  `feature/ems-aa3-archive-applicability-authority`, no exact tag, 116 dirty paths, the same as at
  milestone start. The executor must re-measure rather than copy these figures.
- **D21-15: The decision record carries a sixth item, origin/main reuse for the contracts.** It states
  which of Phase 20's 41 `adapt` rows (e.g. onboarding schemas), if any, the three contract schemas draw
  on, and how. Adoption is shape-level only, with provenance per D20-11/D20-12, and no code is copied
  in this phase. The 12 `blocked-pending-authority` rows cannot be proposed for adoption.
- **D21-16: Phase 21 proves the credential sweep reaches the proposed golden package location.** A
  named test asserts the sweep (`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository`)
  covers the proposed golden directory, with a planted-marker negative control. It uses a schema-valid
  fixture package, never a real run. If the developer rules a different location at the checkpoint, the
  test is revised under D21-11. Beware: an in-repo non-ignored `--basetemp` trips this sweep. Check
  `.gitignore` before any governed full-suite run.

### Claude's Discretion

- The exact run-status token names and the exact `AUTHORITY_GAP` reason-code list, within D21-03 and
  D21-04.
- The name of the common `$defs` schema file, and the internal `$defs` layout.
- The run-identity format, as long as CONTRACT-03's "run identity distinct from target identity" is
  enforced by a named negative control.
- The evidence-source class vocabulary shape in the profile schema. Its values are Phase 23's to fill;
  Phase 21 fixes only the shape and that it is a closed set.
- The plan and wave split.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing charter and rulings
- `.planning/v4.0-MILESTONE-START-RULINGS.md` — DEMO-1 charter verbatim; Q3 (bounded profile, EMS asks),
  Q4 (contracts first), Q9 (four result rules), Q10 (replay), Q11 (package storage), Q12 (EMS pin
  procedure), Q15 (roadmap approval, and what it does not approve)
- `.planning/REQUIREMENTS.md` — CONTRACT-01..05, RESULT-01..05 exact wording; APPLIC-02/03 (constrains
  D21-02)
- `.planning/ROADMAP.md` § Phase 21 — the five success criteria
- `CLAUDE.md` — threat-model mitigation rule, § Human checkpoints, interpreter binding, protected
  worktree, § Scope

### Phase 20 inputs the checkpoint consumes
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` / `.md` — the 289 judgements (D21-10, D21-15)
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md` — item 1 pending (reviewed
  here); item 2 ruled 2026-09-17 (not re-opened)
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-CONTEXT.md` — D20-11 (`demo1a_`
  paths), D20-12 (provenance forms), D20-17/D20-18 (reader verb allowlist and its scope)

### Schema precedents
- `schemas/aa4_governed_result.schema.json` — `additionalProperties:false`, closed-enum, `allOf`
  conditional precedent
- `schemas/aa4_ctrl039_target_binding.schema.json` — target-binding shape precedent
- `schemas/demo0_control_support_matrix.schema.json` — the DEMO-0 tokens D21-01 reuses
- `schemas/demo0_summary.schema.json` — BLOCKED + reason-code run-status precedent
- `schemas/demo1a_reconciliation_record.schema.json` — the most recent `demo1a_` schema with `$ref`
  and `const`

### Research
- `.planning/research/SUMMARY.md` — Phase 1 (contracts) section and open decisions 1-4
- `.planning/research/PITFALLS.md` — Pitfall 3 (replay), Pitfall 10 (tracked vs ignored packages and
  sweep widening)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/aa4_evidence_contract.py` — `Draft202012Validator` + `referencing.Registry` call
  shape for cross-file `$ref` (D21-06)
- `src/hayes_verify/demo0_authority_record.py` — direct validator call shape
- `src/hayes_verify/demo1a_git_reader.py` — four-verb read-only reader (`cat-file`, `rev-parse`,
  `for-each-ref`, `merge-base`); usable for D21-12's ancestry check. Measuring `../ems` dirty count
  needs `status`, which is **not** in the allowlist. The planner must decide how that measurement is
  taken and recorded without widening `ALLOWED_GIT_VERBS` silently. Any widening is a threat-register
  row.
- `src/hayes_verify/demo0_summary.py` `VOLATILE_FIELD_POINTERS` and `demo0_report.py`
  `mask_volatile_claims` — the 19-07 volatile-allowlist precedent the Q10 proposal should follow
- `src/hayes_verify/aa4_run_record_sink.py` — its D3-16 comment ("never the frozen Wave 2D bundle") is
  the existing position the Wave 2D `contracts/` decision item must address
- `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` — the credential sweep D21-16
  extends coverage of
- `src/hayes_verify/aa4_fixture_evidence_provider.py` — existing `fixture:` marker precedent

### Established Patterns
- Every schema constraint gets a negative control observed RED before being trusted (Phases 19-20).
- Human rulings are recorded verbatim in a committed checkpoint record before any tracking write.
- New DEMO-1A files live at `demo1a_` paths (D20-11).
- `contracts/` holds the frozen Wave 2D bundle (`contract_freeze.json`, `consumer_manifest.json`,
  `registry`, `schemas`). It is not the repo's own `schemas/` directory.

### Integration Points
- Phase 22 consumes the target-contract shape and D21-02's applicability citation shape.
- Phase 23 fills the profile schema and builds on D21-07/D21-08.
- Phase 26's package writer targets the package schema, D21-05's digest and D21-16's golden location.

</code_context>

<specifics>
## Specific Ideas

- The checkpoint's origin/main item presents the reuse facts: module list, test list, schema list, and
  the differing family modules (research SUMMARY Orchestrator Correction 6).
- The ruling record for this phase's checkpoint is the file D21-08's approval citation pattern is
  modelled on. Keep its structure citable by path and commit.

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope.

</deferred>

---

*Phase: 21-contracts-the-contracts-review-gate*
*Context gathered: 2026-09-17*

---

## Amendment 2026-09-17 (plan-phase research follow-up)

*Appended by the `/gsd-plan-phase 21` orchestrator. Both answers below were selected by the developer
on 2026-09-17 through the orchestrator's own `AskUserQuestion` in the main session. No subagent
relayed any question or answer. The text above this section is unchanged.*

- **D21-16a (amends D21-16's test citation).** Research (21-RESEARCH.md § Open Questions 1) measured
  that `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` sweeps only the fixed
  13-file Phase-1 tuple `PHASE_FILES_OWNED` (`tests/test_aa4_launcher_purity.py:303-318`) and cannot
  reach a new directory. Asked which sweep D21-16's coverage test binds to, the developer selected:
  "Repo-wide sweep (Recommended)". The D21-16 coverage test therefore binds to
  `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`.
  The Phase-1 test and its `PHASE_FILES_OWNED` tuple are not edited.
- **D21-05a (canonical JSON).** Two in-repo serializers disagree:
  `aa4_run_record_sink.serialize_record` (`indent=2, sort_keys=True`) and
  `demo1a_reconciliation.write_record` (`sort_keys=False`). Asked how D21-05's single canonicalisation
  is settled, the developer selected: "Decision-record item (Recommended)". The choice becomes an item
  in the contracts decision record (CONTRACT-04), with both alternatives, their measured facts and one
  agent-labelled recommendation (`sort_keys=True`). The contracts are drafted against that
  recommendation, and it is ruled at the Phase 21 checkpoint (D21-11 applies to a rejection).
