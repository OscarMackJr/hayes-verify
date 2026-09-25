**Prepared by an agent. It rules on nothing.** This is Phase 27's review packet for the DEMO-1B closing review gate: every decision the developer must rule on to open DEMO-1B, and Phase 23's still-open items, so they can be ruled on from the committed records rather than from an agent's summary of them. Every figure, list, question, label and excluded-control id below is generated from docs/demo1a/DEMO_1A_CERTIFICATION.json, docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json, docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json and the fixture golden, and `tests/test_demo1a_certification_gate_record.py` fails if any of it is dropped or altered. Nothing here is a ruling, a recommendation or a default.

**How to read it.** § Questions as they will be asked holds each item exactly as the orchestrator will ask it, header, question and option labels included. The sections after it hold the material each item names. The ruling itself is recorded, verbatim and by the orchestrator alone, in .planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md, which today records every item as NOT YET ASKED and NOT YET RULED.

**The item list, in the order asked:** CERT, TARGET, SHA, OWNER, PROFILE, CLASSES, AUTHZ, SCOPE, P23-5, P23-6A, P23-6B, P23-7, UNFIXED-DI-25-03b.

**No option label carries a recommendation.** Every option is yours to choose; none is preferred, suggested or defaulted.

**There are no stop rules (D27-03).** A rejection of a load-bearing item is recorded verbatim; the remaining items are still asked, independently. What a rejection means for v4.1 is a separate milestone-level question the orchestrator asks later; no gap-closure plan is spawned inside Phase 27 by a rejection.

**CERT is separate from every DEMO-1B item (D27-04).** Rejecting the DEMO-1A certification package does not block recording any other answer, and no other item's answer implies anything about CERT.

**The gate is reached, not performed, until the developer rules.** This checkpoint carries gate="blocking" and is never auto-approved: not by workflow.auto_advance, not by workflow._auto_chain_active, not by workflow.human_verify_mode, and not by the standing unattended ruling (2026-09-17: run continuously, stop only at blocking gates), which stops at this gate.

**Where the ruling is recorded:** .planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md.

## Already ruled, not asked again

These are the developer's own earlier rulings, and prior orchestrator decisions this phase inherits without re-opening. This checkpoint does not re-open any of them.

- **Start rulings Q1-Q15** (`.planning/v4.0-MILESTONE-START-RULINGS.md`) -- especially **Q1** (two authority domains, DEMO-1A/DEMO-1B, with this review gate between them, typed verbatim by the developer), **Q2** (the target is named only at this gate; DEMO-0 names no candidate), **Q3** (a small bounded supported-control profile, EMS-side gaps become written requests, never Hayes-set values), **Q5** (v4.0 = DEMO-1A, v4.1 = DEMO-1B), and **Q9** (no aggregate score, grade or percentage anywhere).
- **Contracts C1-C3, R1-R5, D1-D7** (`21-CHECKPOINT-CONTRACTS-REVIEW.md`) -- the target, profile and assessment-package contracts (C1-C3); the closed-outcome, no-PASS-without-evidence, no-resolution and authority-gap result rules, and the no-aggregate-score rule (R1-R5); the EMS commit pin, fixture source marker, volatile-field allowlist, golden/ignored package locations, frozen Wave 2D bundle reference, origin/main reuse and canonical JSON form (D1-D7).
- **D22-07 / D22-08** -- the target contract cannot carry the eight EMS-archive-authority classification inputs (D22-07); the Phase 22 applicability-resolution ruling, carried forward unchanged (D22-08).
- **Phase 23's seven rulings** (`23-CHECKPOINT-PROFILE-REVIEW.md`) -- O6 ("Accept: Phase 27 owns it", the source of condition 6's criterion at § TARGET/SHA/OWNER below), M1 ("A non-empty rule"), M2 ("R1: 21 controls", the approved profile's own digest), V1 ("Hayes-local 1.0.0"), E1/F1/B1 ("Approve").
- **R26-01..06** (`26-CLOSE-RULINGS.md`) -- DI-26-07's platform evidence instant accepted; PACKAGE-02's run-root gap-closed; DI-26-04 confirmed as previously ruled; WR-10/IN-01/IN-03/T-26-110/--registry/--ems-repository-root carried as disclosed; the run-output-root link gap closed; three further items carried as disclosed.
- **The v3.0 D2 acceptance of DI-26-01 and DI-26-02** -- the two `test_governance_coverage_phase_fourteen_checkpoint`/`test_governance_gate_mutation_kills` failures are byte-for-byte the v3.0 close's own D2-accepted residual (`19-CLOSE-MEASUREMENTS.md`); re-opening them is outside this phase's authority.
- **D27-01..17** (`27-CONTEXT.md`) -- how and when this gate is asked, the packet's shape, the suite bar's gap-closure and certification-form rulings. **CLAUDE.md's 02-06 checkpoint ruling is protected as recorded** (CLAUDE.md § Critical anti-patterns): it is not re-ruled, re-verified or re-opened by anything in this phase.

## Questions as they will be asked

### CERT

**Header:** Cert package

**Question:** Do you accept the DEMO-1A certification package (docs/demo1a/DEMO_1A_CERTIFICATION.json, its generated view, and the certifying measurement docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json) as a record of the verified build? It certifies the build, never any target's compliance. Your answer here does not change how any other item is asked or recorded. (27-REVIEW-PACKET.md § CERT)

- Accept as build record -- Accepted as a record of the verified DEMO-1A build; not a compliance claim about any target.
- Reject -- Recorded verbatim; say why in the notes. Every other item is still asked (D27-03, D27-04).

### TARGET

**Header:** Target repo

**Question:** Which repository is DEMO-1B's single target? § TARGET states the criteria it must meet. To name one, choose Other and type it: it is recorded verbatim, and no agent verifies, looks up, resolves or contacts it. (27-REVIEW-PACKET.md § TARGET)

- Leave unnamed for now -- Recorded NOT NAMED. v4.1 cannot open until it is named.
- Type it via Other -- Choose Other and type the value; it is recorded verbatim, never verified or contacted.

### SHA

**Header:** Commit SHA

**Question:** Which exact commit of that repository does DEMO-1B assess? The criterion is a full 40-hex commit SHA. To give it, choose Other and type it: it is recorded verbatim and never resolved against any repository. (27-REVIEW-PACKET.md § SHA)

- Leave unnamed for now -- Recorded NOT NAMED. v4.1 cannot open until it is named.
- Type it via Other -- Choose Other and type the value; it is recorded verbatim, never verified or contacted.

### OWNER

**Header:** Owner OK

**Question:** What evidence shows the target's owner approved the DEMO-1B run? § OWNER states what counts. To give it, choose Other and type it: it is recorded verbatim and never verified or followed up by an agent. (27-REVIEW-PACKET.md § OWNER)

- Leave unnamed for now -- Recorded NOT NAMED. v4.1 cannot open until it is named.
- Type it via Other -- Choose Other and type the value; it is recorded verbatim, never verified or contacted.

### PROFILE

**Header:** Profile

**Question:** Which supported-control profile should DEMO-1B run? Each option's excluded controls, and how they would resolve, are in § PROFILE, measured from the approved profile and the fixture golden. No option carries a preference. (27-REVIEW-PACKET.md § PROFILE)

- Full profile: 21 controls -- The Phase 23 approved profile, unchanged; excludes none. In the fixture golden all 21 resolve UNSUPPORTED; the four controls with no acquisition seam (EMS-CTRL-030, 052, 062, 075) resolve UNSUPPORTED whatever the transport.
- Repo + platform: 17 -- Excludes EMS-CTRL-030, 052, 062, 075, which are then outside the run's declared scope and not assessed. demo1a_profile_approval_gate.py's approval chain (_digest_as_ruled) binds the approved profile's controls to the digest Phase 23's M2 ruling carried for R1 (21 controls); a 17- or 15-control document is not itself an approved profile under that gate. Selecting this option scopes which of the already-approved 21 controls' results DEMO-1B's run declares in scope; it does not produce, or require producing, a new approved-profile document.
- Repository only: 15 -- Excludes EMS-CTRL-022, 030, 042, 052, 062, 075. demo1a_profile_approval_gate.py's approval chain (_digest_as_ruled) binds the approved profile's controls to the digest Phase 23's M2 ruling carried for R1 (21 controls); a 17- or 15-control document is not itself an approved profile under that gate. Selecting this option scopes which of the already-approved 21 controls' results DEMO-1B's run declares in scope; it does not produce, or require producing, a new approved-profile document.

### CLASSES

**Header:** Evidence cls

**Question:** Which evidence-source classes may DEMO-1B acquire? § CLASSES cites, per class, what acquisition exists in this codebase and what is not verified about a read-only GitHub API run. No option carries a preference. (27-REVIEW-PACKET.md § CLASSES)

- All six classes -- 4 of the six classes have no acquisition seam in this codebase (§ CLASSES).
- Repository + platform -- The two classes Phase 24 built a fixture-backed seam for.
- Repository only -- The repository class alone.

### AUTHZ

**Header:** Single-use

**Question:** Do you adopt the agent-drafted single-use authorization in § AUTHZ? Adopting it is your act. If the target repository, commit SHA and owner approval are not all named at this gate, an adopted authorization is recorded as incomplete and is not valid until a later ruling binds them (D27-09). For Adopt with edits, give your edited wording; it is recorded verbatim. (27-REVIEW-PACKET.md § AUTHZ)

- Adopt as drafted -- The drafted wording becomes yours, as written.
- Adopt with edits -- Give your edited wording; it is recorded verbatim and becomes the adopted text.
- Not adopt now -- Nothing is adopted; v4.1 cannot open without it.

### SCOPE

**Header:** Scope amend

**Question:** Do you adopt the agent-drafted CLAUDE.md Scope amendment in § SCOPE, for v4.1's opening? CLAUDE.md is not edited in v4.0, whatever you choose. For Adopt with edits, give your edited wording; it is recorded verbatim. (27-REVIEW-PACKET.md § SCOPE)

- Adopt as drafted -- The drafted wording becomes yours, as written.
- Adopt with edits -- Give your edited wording; it is recorded verbatim and becomes the adopted text.
- Not adopt now -- Nothing is adopted; v4.1 cannot open without it.

### P23-5

**Header:** EMS requests

**Question:** Not a DEMO-1B precondition. Should the EMS authority request register (docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md) be sent, and if so, to whom? Hayes wrote it; sending it is not Hayes's act. (27-REVIEW-PACKET.md § P23-5)

- Do not send now -- The register stays written and unsent.
- Send: recipient in Other -- Choose Other and type to whom; it is recorded verbatim. Sending is not an agent's act.

### P23-6A

**Header:** Origin rows

**Question:** Not a DEMO-1B precondition. May any later phase draw on an origin/main row? No v4.0 phase has drawn on one. (27-REVIEW-PACKET.md § P23-6A)

- None may be drawn on -- Later phases draw on no origin/main row.
- Ask per row when needed -- Each row a later phase wants is put to you as its own question.

### P23-6B

**Header:** EMS pin rec

**Question:** Not a DEMO-1B precondition. Should RECORDED_EMS_PIN be retired in favour of one milestone-wide pin record? (27-REVIEW-PACKET.md § P23-6B)

- Keep RECORDED_EMS_PIN -- The pin constant stays as it is.
- Retire for one pin record -- A later phase replaces it with one milestone-wide pin record; nothing changes in v4.0.

### P23-7

**Header:** High risks

**Question:** Not a DEMO-1B precondition. Do you accept the risk acceptances rated high or above that are listed in § P23-7? The list: T-27-67. (27-REVIEW-PACKET.md § P23-7)

- Accept as listed -- The listed acceptances are accepted, as listed.
- Reject as listed -- The listed acceptances are rejected; say why in the notes.

### UNFIXED-DI-25-03b

**Header:** Open 25-03b

**Question:** The certifying run still fails tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree (DI-25-03b), which Phase 27 could not fix within the rules: editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06) How is it handled? (27-REVIEW-PACKET.md § UNFIXED-DI-25-03b)

- Carry open as disclosed -- The failure stays disclosed in the certification and carries into v4.1.
- Authorize a v4.1 fix -- Authorizes planning a fix in v4.1; authorizes no change in v4.0.

## CERT -- Acceptance of the DEMO-1A certification package

This record certifies the DEMO-1A build. It certifies the build, not any target's compliance: no target repository is named, evaluated or authorized by this record. What it certifies is the contracts, the approved supported-control profile, the fixture scenarios, the golden packages, the replay proof, the carried debt register and the enumerated known limitations, all as they stand at the measured commit. Every result this record references was produced from fixtures only, never from a live run (CLAUDE.md SS Scope). No aggregate score, grade or percentage appears anywhere in this record or its generated Markdown view.

**Group counts** (docs/demo1a/DEMO_1A_CERTIFICATION.json § groups):

- contracts: 7 path(s)
- approved_profile: 1 path(s)
- fixture_scenarios: 6 path(s)
- golden_packages: 4 path(s)
- replay_proof: 3 path(s)
- debt_register_sources: 4 path(s)

**Known limitations, enumerated (D27-16):**

- `KL-RESULT-02-UNREACHABLE` -- RESULT-02 requires the schema to reject any evaluated PASS or FAIL that cites zero evidence records. Every control result this milestone's fixture-only runs have ever produced is UNSUPPORTED (see KL-ALL-CONTROLS-UNSUPPORTED-IN-THE-FIXTURE-GOLDEN): no PASS or FAIL outcome has been produced for RESULT-02's rejection to fire against, so the rule is proven only by direct schema negative-control testing, never by a real run's own output. RESULT-02 is structurally unreachable within this milestone's scope.
- `KL-DEMO0-ZERO-OF-EIGHTY` -- DEMO-0 measured 0 of 80 controls demo-eligible against the origin/main reconciliation baseline, recorded as demo_eligible_count: 0.
- `KL-FIXTURE-ONLY` -- Every result this certification references, including the replay proof's own fresh run, was produced from fixture repositories only. No live run, live evidence acquisition, GitHub App use, workflow dispatch, push, merge or binding activation is authorized in this milestone.
- `KL-ALL-CONTROLS-UNSUPPORTED-IN-THE-FIXTURE-GOLDEN` -- In the fixture-repository-run golden package, all 21 controls of the approved profile resolve UNSUPPORTED: per_state_counts.UNSUPPORTED is 21, and every other outcome key is 0.
- `KL-FOUR-CLASSES-WITHOUT-ACQUISITION` -- The approved profile names six evidence-source classes across its 21 controls (repository 15, platform 2, service 1, organizational 1, application 1, EMS 1), but only two classes -- repository and platform -- have an acquisition provider. The other four (service, organizational, application, EMS) resolve UNSUPPORTED unconditionally today, with no acquisition path implemented (ACQUIRE-01).
- `KL-LIVE-REACHABILITY-UNVERIFIED` -- Whether a read-only GitHub API run could actually reach EMS_REPOSITORY_EVIDENCE or EMS_PLATFORM_EVIDENCE in practice is not verified against GitHub's own API documentation or against the EMS-side control definitions, which are out of scope to inspect (assumptions A2/A3).
- `KL-NO-AGGREGATE-SCORE` -- No contract schema declares, and no package may carry, an aggregate score, grade, rating or percentage property; the ban is enforced by schema and by a named negative control.
- `KL-LOCAL-AUTOCRLF-DRIFT` -- DI-25-01's root cause -- when and why this worktree's local core.autocrlf became false, overriding the system-wide true this milestone's tests were written under -- is undetermined from the written record; only the drift itself, and its measured consequence, are recorded.
- `KL-DI-25-04` -- `_usable_records` does not de-duplicate by evidence_record_id; two literal-duplicate records could clear the evidence-minimum count while the citations collapse to one id. Deferred by developer ruling 2026-09-23 after no live path to it was demonstrated.
- `KL-DI-25-05` -- An EVIDENCE_MISSING result can carry non-empty evidence_citations when a bundle mixes usable and unusable records. This is a design question, not a proven defect, and its carry-open is an orchestrator decision under the developer's standing 2026-09-17 ruling, not a developer ruling on this specific item.
- `KL-DI-26-06` -- The two test_demo0_terminal_determinism failures observed in the Phase 26 close run are a pre-existing timeout margin (the build already sat 1.4s under the 180s budget before any Phase 26 commit), not a Phase 26 regression, and are carried open to the test's owner.
- `KL-DI-26-07` -- Platform recorded-response evidence records carry the contracted commit's committer instant as their recorded_at_utc, an orchestrator decision that the developer has since accepted (R26-01, 'Accept commit instant').
- `KL-DI-26-09` -- Several Phase 26 review findings (WR-10, IN-01, IN-03, T-26-110's citation shape, and the caller-controlled registry/ems_repository_root parameters) are carried open by developer ruling R26-04, 'Carry as disclosed'.
- `KL-DI-26-10` -- Three further items R26-04 did not name -- the goldens' pinned-commit/run-clock time coincidence, the T-26-01/T-26-02 citation shape, and 26-12-SUMMARY's missing DI-26-07 note -- are carried open by developer ruling R26-06, 'Carry as disclosed'.
- `KL-UNFIXED-DI-25-03b` -- DI-25-03b is unfixed within the rules: editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06).

**Debt register dispositions:**

- CARRIED_OPEN_BY_RULING: 3
- CARRIED_OPEN_DISCLOSED: 4
- DEVELOPER_ACCEPTED: 1
- FIXED_IN_PHASE_27: 4
- UNFIXED_WITHIN_RULES: 1
- V3_0_ACCEPTED_RESIDUAL: 2

**The certifying full-suite summary line, verbatim:**

    3 failed, 3980 passed, 1 skipped in 4063.47s (1:07:43)

**Timeout rerun:** none recorded -- the certifying run needed no rerun (D27-13).

**The v3.0 comparison, as computed:** v3.0 passed 2481; passed_not_smaller is true; failures_only_the_two_d2_residuals is false; failures outside the two D2 residuals: DI-25-03b.

**The replay proof.** all_reproduce is true. Per-scenario reproduction:

- tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json: reproduces=true, replay_exit_code=0
- tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json: reproduces=true, replay_exit_code=0
- tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json: reproduces=true, replay_exit_code=6

This certifies the build; it certifies no target's compliance, and no aggregate score, grade or numeric rating appears anywhere in it or in this section (Q9, KL-NO-AGGREGATE-SCORE).

## TARGET

The target repository DEMO-1B assesses must meet the D27-06 criteria: outside the EMS/Hayes development and certification baseline (the DEMO-1 charter, `.planning/v4.0-MILESTONE-START-RULINGS.md`); condition 6, a supported technology for the intended demo target class, owned by this gate per Phase 23's O6 ruling ("Accept: Phase 27 owns it"). No agent verifies, looks up, resolves or contacts anything named here.

## SHA

The exact commit DEMO-1B assesses must be a full 40-hex commit SHA of the named target repository. No agent resolves it against any repository.

## OWNER

Evidence of owner approval is whatever the developer holds that shows the target repository's owner agreed to the DEMO-1B run -- an email, a written confirmation, or any other record the developer names. No agent verifies or follows it up.

## PROFILE

Measured from the approved profile (docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json) and the fixture golden (tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json). Per option:

- **Full profile: 21 controls** -- The Phase 23 approved profile, unchanged; excludes none. In the fixture golden all 21 resolve UNSUPPORTED; the four controls with no acquisition seam (EMS-CTRL-030, 052, 062, 075) resolve UNSUPPORTED whatever the transport.
- **Repo + platform: 17** -- Excludes EMS-CTRL-030, 052, 062, 075, which are then outside the run's declared scope and not assessed. demo1a_profile_approval_gate.py's approval chain (_digest_as_ruled) binds the approved profile's controls to the digest Phase 23's M2 ruling carried for R1 (21 controls); a 17- or 15-control document is not itself an approved profile under that gate. Selecting this option scopes which of the already-approved 21 controls' results DEMO-1B's run declares in scope; it does not produce, or require producing, a new approved-profile document.
- **Repository only: 15** -- Excludes EMS-CTRL-022, 030, 042, 052, 062, 075. demo1a_profile_approval_gate.py's approval chain (_digest_as_ruled) binds the approved profile's controls to the digest Phase 23's M2 ruling carried for R1 (21 controls); a 17- or 15-control document is not itself an approved profile under that gate. Selecting this option scopes which of the already-approved 21 controls' results DEMO-1B's run declares in scope; it does not produce, or require producing, a new approved-profile document.

Excluded-control ids by option: Repo + platform excludes EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075; Repository only excludes EMS-CTRL-022, EMS-CTRL-030, EMS-CTRL-042, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075.

## CLASSES

- **All six classes** -- 4 of the six classes have no acquisition seam in this codebase (§ CLASSES).
- **Repository + platform** -- The two classes Phase 24 built a fixture-backed seam for.
- **Repository only** -- The repository class alone.

**Per-class evidence citations (ACQUIRE-01, .planning/REQUIREMENTS.md):**

- EMS_REPOSITORY_EVIDENCE -- acquired via `src/hayes_verify/demo1a_repository_evidence_provider.py`.
- EMS_PLATFORM_EVIDENCE -- acquired via `src/hayes_verify/demo1a_platform_evidence_provider.py`.
- EMS_SERVICE_EVIDENCE, EMS_ORGANIZATIONAL_EVIDENCE, EMS_APPLICATION_EVIDENCE, EMS_EMS_EVIDENCE -- no acquisition seam exists in this codebase for any of these four classes today (ACQUIRE-01 covers only the two classes above).

**Not verified (27-RESEARCH.md § Evidence-class reachability, A2/A3):** whether a read-only GitHub API run could actually reach EMS_REPOSITORY_EVIDENCE or EMS_PLATFORM_EVIDENCE in practice is not verified against GitHub's own API documentation or against the EMS-side control definitions, which are out of scope to inspect. This is disclosed uncertainty, not a claim of reachability.

## AUTHZ

**AGENT DRAFT -- NOT ADOPTED.** Exactly one DEMO-1B run against <TARGET as ruled> at <SHA as ruled>, owner approval evidenced by <OWNER as ruled>, under <PROFILE as ruled> and <CLASSES as ruled>. Read-only GitHub API access to that repository only. One local, non-promoted assessment package under evidence/demo1a_runs/. No push, merge, workflow dispatch, binding activation, evidence promotion or target mutation. Consumed by the first run started under it, whatever its outcome. An expiry is to be set by the developer.

If the target repository, commit SHA and owner approval are not all named NAMED at this gate, an adopted authorization is recorded as incomplete and is not valid until a later ruling binds them (D27-09).

## SCOPE

**AGENT DRAFT -- NOT ADOPTED.** A proposed addition to CLAUDE.md § Scope for v4.1 only. It permits exactly one DEMO-1B run against <TARGET as ruled> at <SHA as ruled>, owner approval evidenced by <OWNER as ruled>, under <PROFILE as ruled> and <CLASSES as ruled>, with the same bounds as § AUTHZ's draft. Everything else § Scope forbids stays forbidden, including any second run.

**CLAUDE.md is not edited in v4.0.** Adopting this draft records the developer's approval of its wording; editing CLAUDE.md itself belongs to v4.1's opening, and only if adopted.

## P23-5

Not a DEMO-1B precondition. The EMS authority request register (docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md) names five requests: EMSREQ-APPLIC-RULES, EMSREQ-SCOPE-EVIDENCE, EMSREQ-CONTROL-VERSION, EMSREQ-CATALOG-STATUS, EMSREQ-CATALOG-LINEAGE. Hayes wrote it; sending it is not Hayes's act.

## P23-6A

Not a DEMO-1B precondition. Two origin/main rows were considered near Phase 23's surface and neither was drawn on (D23-26, 23-REVIEW-PACKET.md § Origin/main rows considered): `schemas/effective_applicability_snapshot.schema.json`, and the onboarding capability inventory's own figures. No v4.0 phase has drawn on any origin/main row.

## P23-6B

Not a DEMO-1B precondition. `RECORDED_EMS_PIN` is defined in `src/hayes_verify/demo0_git_reader.py` as `62a8955dc28d9458cd1167fad314926e057c31fc`.

## P23-7

Not a DEMO-1B precondition. The list: T-27-67.

- `T-27-67` (27-09-PLAN.md, high) -- No executable check can prove that an action outside the repository was not taken. CLAUDE.md § Scope and D27-06 bind the orchestrator, and Task 2 names no step that reads what the developer typed except to record it. Any lookup result would have to enter the repository to matter, and step 6's `git show --name-status --format= HEAD` limits the ruling commit to the record. Because this acceptance is rated high, it is listed in the packet's P23-7 and put to the developer (D27-07)

## UNFIXED-DI-25-03b

The certifying run still fails `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` (DI-25-03b). Reason: editing or moving `.claude/hooks/` is outside every Phase 27 file set (H6) and `guard.py` is the hook that enforces CLAUDE.md here; untracking the hooks changes the repository's governance tooling; admitting a second non-`scripts/` residual would relax an existing test and the developer-ruled accepted residual (`12-LINT-MEASUREMENT.md`, 2026-09-06)

Evidence: `27-02 Task 1 -- DI-25-03 itemised, the v3.0 residual re-confirmed` (.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md).

## What happens after the ruling

**D27-02.** A partial ruling closes only the part ruled on. Unruled items stay NOT YET RULED and carry into v4.1, which cannot open until every one is ruled.

**D27-03.** There are no pre-declared stop rules. What a rejection means for v4.1 is a separate milestone-level question the orchestrator asks later; no gap-closure plan is spawned inside Phase 27 by a rejection.

The derivation from the recorded rulings to each item's disposition is mechanical (`derive_dispositions`, tests/test_demo1a_certification_gate_record.py); it decides nothing, it adds nothing to what was selected, and it never infers approval of an item that was not asked or not ruled.
