# Requirements: Hayes Verify — DEMO-2+3 Reusable Acquisition and Supported Control Execution

**Defined:** 2026-10-03
**Milestone:** v5.0 DEMO-2+3 — Reusable Acquisition and Supported Control Execution
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v4.1 requirements are archived at `.planning/milestones/v4.1-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v5.0 start rulings Q1-Q9, `.planning/v5.0-MILESTONE-START-RULINGS.md` (78af255e27) | **Binding.** AA4/Bluto recovery out (Q1); the approved 21-control profile (Q2); service, organizational, application and EMS classes (Q3); end at a gate with a run request, no run (Q4); W1 as a request to EMS, applicability left UNRESOLVED (Q5); a suite-runtime phase first (Q6); research first (Q8) |
| `.planning/research/v5.0/SUMMARY.md` and its four research files (29071660fa) | Design input only. Forks it names are either decided below by the orchestrator (design questions, standing instruction) or routed to a developer checkpoint (DESIGN-03, GATE-02) |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, push, merge, dispatch, activation or promotion in any phase |
| The Phase 23 approved profile `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` | **Binding, not re-opened.** The 21 control ids and their evidence classes |

**Requirements scoping.** Derived by the orchestrator from the start rulings under the developer's
in-session instruction "keep going, run unattended to the roadmap"; not re-asked category by category.
The list is presented to the developer with the roadmap for approval.

**Design decisions taken by the orchestrator (not developer rulings; stated so they can be corrected):**
- **Suite split (research Fork 1):** a committed manifest of explicit test-file lists run as serial shard
  commands; no `conftest.py`, no `pyproject.toml` change (`tests/test_aa4_suite_lint.py` pins both).
- **Layering (Forks 5, 10):** new `demo2_*` acquisition and `demo3_*` collector/evaluator modules by
  pattern-copy; demo1a and demo1b code, schemas and records stay byte-stable; where content lives is
  designed in its own phase before any provider or evaluator.
- **Transport and network (Fork 6):** no allowlist growth and no network-capable import in v5.0; any
  endpoint a future run would need is only named in the run request.
- **Decomposition (Fork 11):** the W1 request rides with the design phase.
- **Fixture realism (Fork 12):** degraded-input fixtures for every control; a control whose real
  evidence shape is unknown is recorded UNSUPPORTED with that reason, never given an invented shape.

## v5.0 Requirements

### Suite runtime — start ruling Q6

- [x] **SUITE-01**: The governed full suite runs as serial shards defined by one committed manifest of
      explicit test-file lists, each shard a separate `./.venv/Scripts/python.exe -m pytest -p
      tests.aa4_suite_netblock` command that finishes inside the 2-hour in-session limit with measured
      headroom, with no pytest configuration change.
- [x] **SUITE-02**: A named test proves the manifest partitions the suite: shards are disjoint, their union
      is every `tests/test_*.py` file, nothing is unassigned, per-shard collected counts sum to the
      unsharded count, and a planted negative control makes it fail.
- [x] **SUITE-03**: The sharded run reproduces the unsharded baseline once, measured both ways: the same
      passed count and the same nine known-failure node ids.

### Per-control evidence design — start rulings Q2, Q5

- [x] **DESIGN-01**: A per-control evidence-design record holds exactly the 21 approved-profile controls
      (read from the profile), each row labelled a Hayes proposal by a schema constant, naming its
      evidence class, required evidence slots, the observation it would read, and either a proposed
      criterion or a recorded unsupported reason.
- [x] **DESIGN-02**: "Fixture-evaluable" and "live-reachable" are defined before any evaluator code, and one
      function derives every control's state and reason from the rows; the counts sum to 21 and the
      expected counts are pre-registered before the evaluator phase.
- [x] **DESIGN-03**: A blocking developer checkpoint, asked only through the orchestrator's own
      AskUserQuestion and recorded verbatim, rules the open design forks before any evaluator code:
      whether a test-only applicability seam is admitted; whether criteria are developer-ruled or
      Hayes-proposed and what a control with no ruled criterion emits; the admissible outcome vocabulary
      and whether presence-only controls count; how EMS-class evidence is acquired; and CTRL-033.
- [x] **DESIGN-04**: Real value shapes are measured from committed sources before any schema caps a field,
      and every cap is pinned against the measured values (the Phase 32 31-character lesson).

### W1 — start ruling Q5

- [x] **W1-01**: A W1 request to EMS governance for `not_applicable_rule`, covering the 21 controls, bound
      to the v4.1 measurement and filed in a new file marked not transmitted; transmitting it is the
      developer's act, and Hayes states no answer.
- [x] **W1-02**: A named test proves that under real EMS authority every one of the 21 controls still
      refuses at applicability (`EMS_NOT_APPLICABLE_RULE_ABSENT`), and that no Hayes code or fixture on the
      live path supplies an EMS value.

### Acquisition for the four classes — start ruling Q3

- [x] **ACQ-01**: Service-class evidence (CTRL-030) is acquired through a typed seam that ingests a
      supplied, digest-bound artifact with provenance, proven on recorded fixtures only.
- [x] **ACQ-02**: Organizational-class evidence (CTRL-052) is acquired the same way, with the catalog/scope
      evidence-authority disagreement disclosed rather than resolved by remapping the class.
- [x] **ACQ-03**: Application-class evidence (CTRL-062) is acquired the same way.
- [x] **ACQ-04**: EMS-class evidence (CTRL-075) is acquired in the form DESIGN-03 rules, with no fabricated
      EMS-issued record in any fixture.
- [x] **ACQ-05**: A six-class orchestrator in the new layer represents an unavailable source and an
      incomplete acquisition distinctly from missing evidence, refuses evidence stamped with the wrong
      class, imports no network-capable module, and leaves the demo1a and demo1b orchestrators byte-stable.

### Supported control execution — start ruling Q2

- [x] **EVAL-01**: Each of the 21 controls has a per-control collector and an evaluator that compares
      observed content against its criterion as DESIGN-03 rules, or emits its recorded unsupported reason;
      no outcome is derived from artifact presence alone unless a ruling admits it.
- [x] **EVAL-02**: A named degraded-input test shows that for every control, missing, malformed,
      conflicting, insufficient, unsupported and tampered inputs never yield a positive outcome.
- [x] **EVAL-03**: If DESIGN-03 admits a test-only applicability seam, an import-closure test with a
      negative control proves it is structurally unreachable from the live path.
- [x] **EVAL-04**: A fixture end-to-end entry runs all 21 controls through acquisition, collectors and
      evaluators into a package valid under a new sibling package schema, replays byte-identically, and
      its derived support matrix is compared with the pre-registered counts, a difference being reported.

### Closing gate — start ruling Q4

- [x] **GATE-01**: A prepared run-authorization request and a draft Scope amendment name the target, every
      endpoint and evidence class a live run could reach, and the pre-registered expected outcome
      (live-reachable count), and state that no run is authorized by them.
- [x] **GATE-02**: A blocking human checkpoint, never auto-approved and never answered by agent text, records
      the developer's ruling on the request verbatim, committed alone, with a structural test binding any
      record built from it to its ruling commit.

### Tech debt closure — v5.0 milestone audit (added 2026-10-12, Phase 39)

Set in `/gsd-discuss-phase 39` from the developer's selections (`39-CONTEXT.md`, `39-DISCUSSION-LOG.md`).
Fixtures only. The GATE-02 ruling record at `d667f67bda` is not re-opened.

- [x] **TD-01**: A disposition record lists every item of the committed v5.0 milestone audit's
      `tech_debt` block exactly once, as closed (naming its enforcing check), ruled (citing the ruling's
      file and commit) or NOT YET RULED; a named test proves the coverage and that every cited ruling
      matches its source bytes.
- [x] **TD-02**: The enforcement gaps selected for a fix (G4, G5, I4, CR38R3-W1, CR38R3-W2, CR38-W3, the
      CLAUDE.md citation, and the two 37-SECURITY rows) are each closed by a named test with a negative
      control, with no change to the bytes of a certified, pinned or bound file.
- [x] **TD-03**: A committed suite measurement record holds the Phase 39 close run's per-shard collected
      counts and seconds, bound to its commit; a named test asserts each shard is inside the 2-hour
      in-session limit and pins the manifest's untracked files.
- [x] **TD-04**: A blocking human checkpoint, never auto-approved and never answered by agent text,
      records the developer's acceptance of the remaining items verbatim, one question per group with
      every id named, committed alone.
- [x] **TD-05**: The audit file and `35-UAT.md` enter history unchanged, the shipped records of Phases 33
      to 38 are superseded and never edited, the CR38R3-W3 hand-off is written, and the milestone audit
      is re-run after the close run.

## Future Requirements

- **A second live run** — only under a new CLAUDE.md Scope amendment, if GATE-02 requests one.
- **Transport allowlist growth** for the platform endpoints the per-control design names — with a run.
- **AA4/Bluto runtime recovery** — under its own approved scope (start ruling Q1).
- **Criterion thresholds** (freshness windows, sample sizes, review counts) not ruled at DESIGN-03.
- **CTRL-033 rebuild-and-compare**, unless DESIGN-03 rules a narrower claim.
- **DEMO-4..9** and the **D9 Request Package** — still deferred.

## Out of Scope

| Excluded | Why |
|---|---|
| Any live run, live acquisition, push, merge, dispatch, activation or promotion | CLAUDE.md § Scope, unamended (start ruling Q4) |
| AA4/Bluto runtime recovery | Start ruling Q1 |
| Hayes setting any EMS value (applicability rules, classification, evidence class, thresholds) | Hayes files requests, never values (start ruling Q5) |
| Editing certified, digest-pinned or ruled files (demo1a/demo1b code, schemas and records, the approved profile, `.gitignore`, `pyproject.toml`, any `conftest.py`) | Extend by adding files; a forced change is a developer ruling |
| Adding a dependency | Research found none needed; `pyproject.toml` is byte-pinned |
| Treating artifact presence as effectiveness, or an aggregate score | DEMO-3 exit criterion; anti-feature in the research |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| SUITE-01 | Phase 33 | Complete |
| SUITE-02 | Phase 33 | Complete |
| SUITE-03 | Phase 33 | Complete |
| DESIGN-01 | Phase 34 | Complete |
| DESIGN-02 | Phase 34 | Complete |
| DESIGN-03 | Phase 34 | Complete |
| DESIGN-04 | Phase 34 | Complete |
| W1-01 | Phase 34 | Complete |
| W1-02 | Phase 34 | Complete |
| ACQ-01 | Phase 35 | Complete |
| ACQ-02 | Phase 35 | Complete |
| ACQ-03 | Phase 35 | Complete |
| ACQ-04 | Phase 35 | Complete |
| ACQ-05 | Phase 35 | Complete |
| EVAL-01 | Phase 36 | Complete |
| EVAL-02 | Phase 36 | Complete |
| EVAL-03 | Phase 36 | Complete |
| EVAL-04 | Phase 37 | Complete |
| GATE-01 | Phase 38 | Complete |
| GATE-02 | Phase 38 | Complete |
| TD-01 | Phase 39 | Complete |
| TD-02 | Phase 39 | Complete |
| TD-03 | Phase 39 | Complete |
| TD-04 | Phase 39 | Complete |
| TD-05 | Phase 39 | Complete |

**Coverage:** 25/25 mapped, each to exactly one phase (33: 3, 34: 6, 35: 5, 36: 3, 37: 1, 38: 2, 39: 5).
