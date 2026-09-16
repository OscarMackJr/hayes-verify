# Requirements: Hayes Verify — DEMO-1A External Repository Assessment MVP: Build & Certification

**Defined:** 2026-09-15
**Milestone:** v4.0 DEMO-1A — External Repository Assessment MVP: Build & Certification
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Where these come from

| Source | What is drawn from it |
|---|---|
| The developer's DEMO-1 charter, verbatim in `.planning/v4.0-MILESTONE-START-RULINGS.md` | **Governing.** The transaction, the package contents, the exclusions, and the acceptance criterion (met only in DEMO-1B) |
| Start rulings Q1-Q14 in the same file | **Binding.** Among them: two authority domains, target named at a human gate, "bounded set, EMS asks", contracts first, v4.0 = 1A, read-only reconciliation of `origin/main`, DEMO-0's disclosed scope limit, the four result rules, replay semantics, package storage, the EMS pin procedure |
| `.planning/research/SUMMARY.md` and its four research files | Reuse patterns, pitfalls and reference formats. Their orchestrator corrections supersede the research files where noted |
| DEMO-0's accepted record (`generated/demo/`, v3.0) | The measured starting point: 0 of 80 controls demo-eligible. A cross-check, never EMS authority |
| `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` | **Non-normative planning context only**, by its own Part 04. It authorizes nothing, and no target name in it is authorized |

**Authority domain.** Every requirement below is satisfied **on fixtures only**. v4.0 performs no live GitHub
acquisition, no external assessment and no live assessment persistence, and it names, contacts and authorizes no
target. CLAUDE.md § Scope applies unchanged. The milestone ends at the human review gate that alone can open
DEMO-1B (v4.1).

**The organising principle.** DEMO-1A is a transaction whose most likely failure is not a crash. It is a
success-shaped answer over missing inputs: a PASS with no evidence, a run over zero resolved controls reported as
complete, fixture evidence mistaken for live evidence, or a candidate record treated as authority. Several
requirements below therefore require **the check that would fire if the answer were unearned**, not just the
answer.

## v4.0 Requirements

### Read-Only Reconciliation of origin/main — start rulings Q7, Q8

- [ ] **RECON-01**: A written reconciliation classifies every charter-relevant `origin/main` (`ee9aa25545`)
      artifact as reuse, adapt, reference-only, not-relevant or blocked-pending-authority, citing the commit,
      path and blob it read. The artifacts are: the WS1-WS10 onboarding modules, their tests and schemas, the
      evaluator registry and families, `aa4_live_evaluator.py`, and the AA4 authority records.
      *Amended 2026-09-15 (Phase 20 discuss-phase, D20-05 and D20-06): five states, not four.
      `blocked-pending-authority` is derived, never judged, and overrides reuse and adapt.*
- [ ] **RECON-02**: A named check proves the reconciliation read committed objects only. No merge, checkout,
      fetch, cherry-pick or push occurred, and this branch's history contains no `origin/main`-only commit.
- [ ] **RECON-03**: Anything adopted from `origin/main` lands as new files on this branch, carrying source
      provenance (commit, path, blob) and its own test. `origin/main`'s 46/34 capability figures, measured against
      the `CANDIDATE_FROZEN` v1.10 registry, are recorded as non-authoritative, beside DEMO-0's 0 of 80 and never
      as a correction of it.
- [ ] **RECON-04**: The reconciliation record discloses DEMO-0's single-branch scope limitation. A check proves
      every committed DEMO-0 artifact under `generated/demo/` and `docs/demo/` is byte-unchanged.

### Contracts and the Contracts Review Gate — start rulings Q4, Q12

- [ ] **CONTRACT-01**: A target-contract schema binds repository identity to an exact 40-hex commit SHA and
      rejects branch names, tags and short SHAs. Each structural constraint has a negative control observed
      firing.
- [ ] **CONTRACT-02**: A versioned supported-control profile schema carries the EMS commit pin, the exact control
      IDs and versions, per-control evidence-source classes and collector/evaluator binding, expected
      unsupported and human-review behaviour, and a dated human approval record. A profile without an approval
      record cannot be consumed.
- [ ] **CONTRACT-03**: An assessment-package schema carries the run manifest, target and authority bindings,
      evidence records, per-control results with rationale, provenance, unresolved and human-review conditions,
      and known limitations. The package's run identity is distinct from its target identity.
- [ ] **CONTRACT-04**: A contracts decision record proposes each of the following and silently defaults none:
      the EMS commit pin (re-measured `../ems` HEAD, branch, tag and dirty count); the fixture source marker; the
      volatile-field allowlist; the golden and ignored package locations with their sweep coverage; and whether
      any frozen Wave 2D `contracts/` bundle is referenced.
- [ ] **CONTRACT-05**: A blocking human checkpoint puts the three contracts and the decision record to the
      developer. No implementation phase begins until the developer's ruling is recorded verbatim. The
      checkpoint is never auto-approved and never satisfied by agent-authored text.

### Result Rules — start ruling Q9

- [ ] **RESULT-01**: The per-control outcome vocabulary is a closed enum that keeps evaluated PASS, evaluated
      FAIL, `UNSUPPORTED`, `HUMAN_REVIEW` and an authority-gap outcome distinct, with no default branch. It is
      enforced by schema and by a named negative control.
- [ ] **RESULT-02**: The schema rejects any evaluated PASS or FAIL that cites zero evidence records, proven by a
      named negative control.
- [ ] **RESULT-03**: A run in which no control resolves carries a distinct terminal status that is never
      success-shaped, proven by a named test.
- [ ] **RESULT-04**: Missing or conflicting evidence authority yields its own per-control outcome, distinct from
      FAIL, `UNSUPPORTED` and `HUMAN_REVIEW`.
- [ ] **RESULT-05**: The package carries per-state counts only. The schema admits no aggregate score, grade or
      percentage field, proven by a named negative control.

### EMS Classification and Applicability

- [ ] **APPLIC-01**: Repository classification and effective applicability for a declared fixture target are
      resolved from the committed objects of the developer-confirmed EMS commit only. Candidate and working-tree
      EMS files are never admitted as authority, enforced through AUTH-02's source classifier rather than a
      reimplementation.
- [ ] **APPLIC-02**: Unknown or unresolvable classification or applicability stays unresolved. A named test
      proves it never falls through to `NOT_APPLICABLE` or to supported.
- [ ] **APPLIC-03**: Every resolved applicability cites the EMS rule sources it was derived from.

### Supported-Control Profile — start ruling Q3

- [ ] **PROFILE-01**: The ten DEMO-0 eligibility conditions are re-derived per control against the
      developer-confirmed EMS pin, producing a per-control condition map. DEMO-0's matrix is used as a
      cross-check and never as authority.
- [ ] **PROFILE-02**: A bounded candidate profile is proposed, naming the failing conditions of every excluded
      control, and put to the developer at a human checkpoint. Only a developer-approved profile is consumed.
- [ ] **PROFILE-03**: Every EMS-side authority gap blocking a candidate control is written as a request to EMS
      governance, naming the control, the condition, the missing authority and the evidence. A named check proves
      Hayes writes nothing to `../ems`.
- [ ] **PROFILE-04**: A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or
      `HUMAN_REVIEW` in every run; it is never inferred.

### Target Resolution

- [ ] **TARGET-01**: A read-only target resolver verifies at read time that a fixture repository's declared
      identity resolves to exactly the contracted SHA. A moved ref, short SHA, substituted repository or missing
      object is a governed stop.
- [ ] **TARGET-02**: The resolver uses its own verb allowlist. A named check proves the three existing pinned
      allowlists (`aa4_git_object_provider.py`, `stream_git_object_provider.py`, `demo0_git_reader.py`) are
      byte-unchanged.

### Fixture Acquisition

- [ ] **ACQUIRE-01**: Repository evidence is acquired read-only from fixture repositories at the contracted SHA,
      for exactly the evidence-source classes the approved profile names.
- [ ] **ACQUIRE-02**: Platform evidence comes only from authored, recorded fixture responses, behind a
      transport-agnostic provider seam that a live implementation can later satisfy without changing
      orchestration or evaluators. An import-closure check and the network block prove no network call is
      possible.
- [ ] **ACQUIRE-03**: Every evidence record carries provenance (source, method, time, digest) with the fixture
      source marker. Digests are recomputed rather than trusted, and a package containing unmarked evidence is
      refused.
- [ ] **ACQUIRE-04**: Recorded fixtures contain no credential or token material. A named test proves the
      credential sweep covers every new fixture directory.

### Collectors and Evaluators

- [ ] **EVALUATE-01**: Collectors and evaluators run deterministically over the approved profile's controls,
      consuming evidence only through the provider seam.
- [ ] **EVALUATE-02**: Missing, unsupported, conflicting and insufficient evidence each yield their own governed
      outcome. Each is proven by a fixture observed RED against the defect before its test is trusted, and none
      raises uncaught.
- [ ] **EVALUATE-03**: Every per-control result carries machine-readable rationale citing the evidence record IDs
      and eligibility conditions behind it.

### Assessment Package — start rulings Q10, Q11

- [ ] **PACKAGE-01**: The package writer seals a schema-valid package atomically under a confined root. Named
      tests prove it refuses path traversal, a case-variant junction escape (closing the GC-WR-01 pattern for the
      new writer) and a symlink cycle.
- [ ] **PACKAGE-02**: Fixture-run packages are written under the gitignored `evidence/demo1a_runs/` root. One
      golden package per fixture scenario is committed under a non-ignored fixtures path, and a named test proves
      the credential sweep covers that golden directory.
- [ ] **PACKAGE-03**: Two runs over unchanged fixtures produce byte-identical canonical JSON except fields on an
      exactly pinned, non-vacuous volatile allowlist. The named test includes an unsorted-order RED leg.

### Orchestration Entry Point

- [ ] **ENTRY-01**: One stable orchestration entry point runs the transaction from target contract through
      sealed package and emits machine-readable JSON. A check proves `src/hayes_verify/cli.py` and
      `src/hayes_verify/orchestration.py` are byte-unchanged.
- [ ] **ENTRY-02**: The entry point replays a sealed package's manifest and reproduces its results under
      PACKAGE-03's rule.

### Certification and the Closing Review Gate — start rulings Q1, Q2, Q5

- [ ] **CERTIFY-01**: A DEMO-1A certification package records the verified build: the contracts, the approved
      profile, the fixture scenarios, the golden packages, the replay proof, the carried debt and the known
      limitations.
- [ ] **CERTIFY-02**: A review-gate packet names every decision needed to open DEMO-1B: target repository, exact
      commit SHA, owner approval, exact supported-control profile, evidence-source classes, single-use
      authorization, and any CLAUDE.md amendment. Agents prepare the packet, and the gate is recorded as reached
      and not performed until the developer rules.
- [ ] **CERTIFY-03**: A full-suite measurement shows the suite no smaller and no less green than the v3.0 close
      (19-13 run 2: 2481 passed, with only the two D2 accepted-residual failures). A written record confirms no
      existing test was relaxed or deleted, no DEMO-0 artifact changed, and `pyproject.toml` is byte-unchanged.

## Future Requirements

### DEMO-1B One-Run Acceptance (v4.1) — not opened

Opened only after the v4.0 review gate, where the developer names the target and issues a single-use
authorization. Bounds from start ruling Q1:

- **Live read-only acquisition** against the exact developer-named repository, commit SHA, supported-control
  profile and evidence-source classes, with read-only GitHub API access.
- **A local, non-promoted assessment package** for that single run.
- **Single-use authorization**, consumed once.
- **DEMO-1 acceptance certification**: the developer's ruling that the run package meets the charter's
  acceptance criterion. It is not a compliance conclusion about the target.

### DEMO-2..9 — deferred

Runtime recovery and reusable acquisition, generalized run service, results and reporting contract, review
console, human review and disposition, independent external pilot, and release baseline. All deferred.

### D9 Request Package — still deferred

- **D9-01..03**: unmoved. Its four prerequisites remain outside this repository's power.

## Out of Scope

Every v1.0, v2.0, v2.1 and v3.0 exclusion carries forward unchanged. These are the ones this milestone makes newly
tempting to cross:

| Exclusion | Reason |
|---|---|
| UI implementation | Charter exclusion |
| Evidence promotion, including carrying fixture evidence into DEMO-1B | Charter exclusion; fixture evidence has no live provenance chain |
| Target-repository mutation | Charter exclusion |
| Unsupported-control inference | Charter exclusion; also forbidden by the core value |
| Compliance certification, and any aggregate score or grade | Charter exclusion; Q9's no-aggregate-score rule makes it structural |
| Live GitHub acquisition, external assessment, or live assessment persistence in any v4.0 phase | CLAUDE.md § Scope, and start rulings Q1 and Q5; this is DEMO-1B's domain |
| Naming, contacting, evaluating or authorizing a target | Start ruling Q2: the developer names it at the review gate. DiagramTelerikBlazor, Telerik, PBCONNECT, Hometown and Bluto stay unauthorized |
| Merging, checking out, fetching or cherry-picking `origin/main` | Start ruling Q7; CLAUDE.md § Scope |
| Changing EMS authority, or writing anything to `../ems` | `AUTHORITY.md`; start ruling Q3 (gaps are requests) |
| Modifying DEMO-0 artifacts, frozen AA4 modules, verified `demo0_*` modules, or untracked Wave 2D files | Accepted and verified records; protected worktree (T-1-11) |
| Reusing `AA4-BLUTO-ONE-RUN-002` or any prior authorization | Expired, unused and non-transferable |
| Push, merge, workflow dispatch, or binding activation | Standing scope constraint |
| Repo-wide lint or format | Protected worktree: lint only the files a task edits |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| RECON-01 | Phase 20 | Pending |
| RECON-02 | Phase 20 | Pending |
| RECON-03 | Phase 20 | Pending |
| RECON-04 | Phase 20 | Pending |
| CONTRACT-01 | Phase 21 | Pending |
| CONTRACT-02 | Phase 21 | Pending |
| CONTRACT-03 | Phase 21 | Pending |
| CONTRACT-04 | Phase 21 | Pending |
| CONTRACT-05 | Phase 21 | Pending |
| RESULT-01 | Phase 21 | Pending |
| RESULT-02 | Phase 21 | Pending |
| RESULT-03 | Phase 21 | Pending |
| RESULT-04 | Phase 21 | Pending |
| RESULT-05 | Phase 21 | Pending |
| APPLIC-01 | Phase 22 | Pending |
| APPLIC-02 | Phase 22 | Pending |
| APPLIC-03 | Phase 22 | Pending |
| PROFILE-01 | Phase 23 | Pending |
| PROFILE-02 | Phase 23 | Pending |
| PROFILE-03 | Phase 23 | Pending |
| PROFILE-04 | Phase 23 | Pending |
| TARGET-01 | Phase 24 | Pending |
| TARGET-02 | Phase 24 | Pending |
| ACQUIRE-01 | Phase 24 | Pending |
| ACQUIRE-02 | Phase 24 | Pending |
| ACQUIRE-03 | Phase 24 | Pending |
| ACQUIRE-04 | Phase 24 | Pending |
| EVALUATE-01 | Phase 25 | Pending |
| EVALUATE-02 | Phase 25 | Pending |
| EVALUATE-03 | Phase 25 | Pending |
| PACKAGE-01 | Phase 26 | Pending |
| PACKAGE-02 | Phase 26 | Pending |
| PACKAGE-03 | Phase 26 | Pending |
| ENTRY-01 | Phase 26 | Pending |
| ENTRY-02 | Phase 26 | Pending |
| CERTIFY-01 | Phase 27 | Pending |
| CERTIFY-02 | Phase 27 | Pending |
| CERTIFY-03 | Phase 27 | Pending |

**Coverage:**
- v4.0 requirements: 38 total
- Mapped to phases: 38
- Unmapped: 0

---
*Requirements defined: 2026-09-15*
*Last updated: 2026-09-15 after initial definition; the developer confirmed the list without adjustment ("Yes, write them"; "No, it's covered")*
