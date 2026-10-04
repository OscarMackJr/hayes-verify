# Project Research Summary -- v5.0 DEMO-2+3

**Project:** hayes-verify, milestone v5.0 (Reusable Acquisition and Supported Control Execution)
**Domain:** fail-closed, fixture-only governed repository-assurance engine (brownfield Python)
**Researched:** 2026-10-03
**Synthesized from:** `.planning/research/v5.0/{STACK,FEATURES,ARCHITECTURE,PITFALLS}.md`, `.planning/v5.0-MILESTONE-START-RULINGS.md` (Q1-Q9), `CLAUDE.md`
**Overall confidence:** MEDIUM-HIGH on repo facts, MEDIUM on new-component design, LOW on suite shard timings and on what any control "requires" beyond its catalog name.

**Provenance note (orchestrator).** The gsd-research-synthesizer was told not to write any file; it returned
this text and the orchestrator wrote it verbatim. The orchestrator independently confirmed Fork 1 by
reading `tests/test_aa4_suite_lint.py` (lines 211-233: an `os.walk` that asserts no `conftest.py` outside
`.venv`) and by listing the tree (no `conftest.py` exists).

## Executive Summary

v5.0 is a fixture-only milestone. It makes the approved 21-control profile evaluable end to end on
recorded fixtures. It adds acquisition seams for the four classes v4.1 left without one (service 030,
organizational 052, application 062, EMS 075). It files a W1 request to EMS and leaves applicability
UNRESOLVED. It ends at a blocking human gate holding a prepared run-authorization request. CLAUDE.md §
Scope governs unamended, and no live run, network use or credential use is authorized. All four files
agree on the basic shape. Add no dependency, leave the certified demo1a/demo1b stacks untouched, and
build a third additive layer (`demo2_*` acquisition, `demo3_*` collectors and evaluators) by
pattern-copy rather than import or edit.

The four files also agree on the central fact. The 21 evaluators judge nothing about content today,
because each delegates to an evidence-quality chain. Every live outcome is also capped by W1: all 21
controls refuse at applicability position 4, `EMS_NOT_APPLICABLE_RULE_ABSENT`, before any evaluator
runs. A real run after v5.0 is therefore expected to read 21 UNSUPPORTED unless EMS acts. This is a
pre-registered expectation, not a measurement. "Machine-evaluable" can only mean evaluable on fixtures.
The support count must always be reported as two numbers, "fixture-evaluable" and "live-reachable",
never one.

The files do not agree everywhere. Eight forks were named by the orchestrator, and reading the files
turned up more (listed below). Fork 1 is settled by a repo test. The rest are for the developer, and
this summary deliberately does not smooth them into a consensus. The most important open item is
whether Hayes proposes per-control criteria or the developer rules them. Without a ruled criterion, no
control can reach a defensible PASS or FAIL.

## FORKS AND DISAGREEMENTS (read first; none is resolved by this summary except Fork 1)

### Fork 1 -- Suite split mechanism: RESOLVED by the repo, STACK is wrong on this point
- **STACK** proposes a new root `conftest.py` with `--shard-index` and `--shard-count`, and a
  `tests/shard_weights.json`.
- **ARCHITECTURE** says pytest config is pinned: no `conftest.py`, no `addopts` change, `pyproject.toml`
  byte-identical. It proposes a committed manifest of explicit file lists run as separate commands.
- **Verdict from the repo:** `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`
  (`tests/test_aa4_suite_lint.py`) fails if any `conftest.py` exists under the repo root outside `.venv`.
  `tests/aa4_suite_netblock.py` also states "no `addopts` change, no `conftest.py`". So ARCHITECTURE is
  correct and STACK's mechanism cannot land without editing that pinned test, which would be a ruling,
  not a plan task.
- **Not decided here:** STACK's other ideas (LPT balancing from measured durations, a partition test, a
  `--durations`-derived weights file) do not need `conftest.py`. A plugin loaded with `-p`, like the
  existing `-p tests.aa4_suite_netblock`, is a conceivable alternative host for options, but neither file
  proposes it; it is unvetted against the same lint test and the guard's deny list.
- **Open sub-forks:**
  - Assignment: ARCHITECTURE wants an explicit hand-reviewable manifest and calls hash or alphabet
    assignment an anti-pattern. STACK wants LPT balancing over a durations file with a fallback weight.
  - Granularity: file level in both. PITFALLS also allows node-id prefixes.
  - Shard count: STACK says 3 (about 38 min each); ARCHITECTURE says about 25-40 min per shard. Both are
    unmeasured; PITFALLS says LOW confidence on any partition until timings are measured.
- **Shared by all three:** shards run serially. Concurrent shards are impossible because of the fixed
  in-repo basetemp, the guard hook, and measured `tmp_path` collisions. PITFALLS adds that serial shards
  do not reduce total wall clock (about 1h54m); they only keep each command under the per-command
  ceiling. Cutting actual test cost is a separate lever.

### Fork 2 -- Test-only applicability seam (needs a developer ruling)
- **Question:** may evaluators be exercised on fixtures with applicability supplied, structurally
  unreachable from the live path?
- **FEATURES:** table stakes (without it nothing past position 4 is exercisable), and the riskiest item;
  "fixture applicability that resolves APPLICABLE and is reachable from live" is an anti-feature;
  proposes import-closure and negative-control tests.
- **ARCHITECTURE:** v5.0 "can prove evaluator wiring only under synthetic resolved-applicable fixtures",
  naming the Hayes-declared `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`; adds a test that real-authority
  applicability still gives 21/21 UNSUPPORTED.
- **PITFALLS:** cannot decide it; it determines whether "machine-evaluable end to end" can be shown at
  all. Pitfall 7 warns that a fixture which resolves applicability is exactly how Hayes ends up setting
  an EMS value.
- **Note:** v4.0 W1 recorded that evaluators were never exercised on real inputs through the entry point.
  Without the seam, the milestone's central claim has no evidence.

### Fork 3 -- Source of per-control criteria; outcome when none is ruled
- **FEATURES:** the criterion table is a differentiator: a blocking, per-control or per-group developer
  ruling on Hayes's evidence-design record, "the only honest route to a reachable PASS/FAIL". Without
  it, `EVALUATION_CRITERION_UNDECLARED` stays.
- **ARCHITECTURE:** Hayes writes the proposal record, each row carrying "a criterion or a recorded
  unsupported reason"; a developer checkpoint on proposals is optional.
- **PITFALLS:** Hayes proposals carry a `const` "Hayes proposal" label and no authoritative voice. Some
  thresholds (freshness windows, sample sizes, review counts, tag patterns) are invented until ruled.
- **STACK:** neutral; its design record is declarative and schema-validated.
- **Sub-fork, outcome for a control with no ruled criterion:** UNSUPPORTED (the current
  `EVALUATION_CRITERION_UNDECLARED` fallback) or AUTHORITY_GAP. No file argues for AUTHORITY_GAP; the
  existing six-token `CONTROL_OUTCOMES` and profile `when_authority_absent: UNSUPPORTED` favor
  UNSUPPORTED. For the developer.

### Fork 4 -- Presence-only controls routed to HUMAN_REVIEW_REQUIRED: supported or not?
- **FEATURES:** for the presence-bound controls (011, 014, 017, 033, 039, 042, 079, plus
  definition-limited 015), PASS may be unreachable by design; they route to HUMAN_REVIEW_REQUIRED or
  UNSUPPORTED; "whether they count as supported is for the developer".
- **PITFALLS Pitfall 5** proposes an outcome vocabulary with no PASS (EVIDENCE_PRESENT_UNASSESSED,
  EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_INSUFFICIENT, UNSUPPORTED, HUMAN_REVIEW), pinned by
  equality, with PASS, COMPLIANT and EFFECTIVE rejected by schema.
- **This conflicts with ARCHITECTURE**, which says the six-value `control_result.outcome` enum already
  includes PASS/FAIL and needs no widening; FEATURES builds on PASS / FAIL / HUMAN_REVIEW_REQUIRED /
  UNSUPPORTED. Whether PASS is ever an admissible v5.0 outcome is open.
- **Hidden dependency:** the approved profile carries `human_review_triggers: []` on every control.
  PITFALLS says widening it is a profile change, therefore a developer ruling. FEATURES and ARCHITECTURE
  route to HUMAN_REVIEW without noting that.

### Fork 5 -- D24-06 is pinned: four classes have no seam and no refusal code
- **FEATURES:** the old behavior must change deliberately, with old assertions updated by a ruled
  decision, not silently.
- **ARCHITECTURE** avoids the issue by not editing the demo1a/demo1b orchestrators; it pattern-copies a
  six-class `demo2_evidence_acquisition.py` and leaves the pinned shape and constants alone.
- **Consequence:** under ARCHITECTURE's route D24-06 stays true for demo1a/demo1b and is superseded only
  inside the new layer. Changing D24-06 itself is a ruling.

### Fork 6 -- Transport allowlist growth, and whether the new classes import network modules
- **FEATURES:** allowlist extension is table stakes for nine platform-API-backed controls (009, 010, 012,
  013, 018, 019, 021, 039, 079; 022 in its dependency list). `demo1b_github_transport` admits exactly four
  URL patterns and is bound to RiskMVP; each added endpoint is a new item for a later authorization and
  must be GitHub-docs spot-checked first.
- **ARCHITECTURE:** reuse the demo1b transport unchanged; do not edit demo1b modules (import-closure rows
  pinned); the four new classes have no live transport in v5.0.
- **So the two disagree on whether any allowlist growth is done in v5.0.** If done, it edits a pinned
  module; if not, the run request can name only the four existing patterns.
- **STACK vs PITFALLS on network imports:** STACK says new classes use `urllib` behind the injectable
  transport seam. PITFALLS Pitfall 9 says `test_suite_wide_network_capable_imports_are_confined` fails
  closed for any unsanctioned module importing `urllib`, `http`, `socket`, `subprocess` or `ssl`, and
  that sanctioning a new module is allowlist growth it forbids routing around. Fixture-only acquisition
  needs no network import, so STACK's `urllib` suggestion should not be taken as written.
- **Whichever path is chosen,** the run request must name every endpoint and scope, and which classes a
  live run could reach (none of the four new ones).

### Fork 7 -- Should the closing gate recommend a run at all?
- **FEATURES:** the request must pre-register that a run would very likely reproduce 21 UNSUPPORTED;
  the gate decision is the developer's.
- **ARCHITECTURE:** the request states the expected W1 outcome. **PITFALLS:** the honest headline is the
  derived matrix (fixture-evaluable N of 21, live-supported probably 0, applicability UNRESOLVED).
- **No file says whether to recommend a run when the expectation is 21 UNSUPPORTED.** The packet should
  present options (no-run, or a run with the stated expectation) and the developer rules. An agent may
  prepare a recommendation but may not rule.

### Fork 8 -- EMS-class acquisition: file read or service call
- **STACK:** open. A service call implies a new egress target and a new line in any later run
  authorization; settle at requirements without reading `../ems`.
- **FEATURES:** EMS 075 evidence is a record only EMS can issue; Hayes cannot author a real-looking
  fixture; UNSUPPORTED live; the fixture proves plumbing only. **PITFALLS Pitfall 15:** EMS is the most
  dangerous class to blur.
- **Related disagreement:** for 052 the EMS catalog says ORGANIZATION while the scope registry says EMS
  (`EVIDENCE_AUTHORITY_SOURCES_DISAGREE`). Remapping a class to make a control acquirable is an
  anti-feature. `EMSREQ-SCOPE-EVIDENCE` is the request, not a blocker.

### Additional forks found while synthesizing
- **Fork 9 -- Outcome vocabulary** (the Fork 4 conflict) is the largest; decide before the evaluator
  schema is written.
- **Fork 10 -- Where content lives.** ARCHITECTURE: an `observations` mapping beside the six-field frozen
  evidence record, digest-bound, plus a third sibling package schema. FEATURES: a two-tier "configuration
  observed / effectiveness unassessed" field per result, noting the frozen `control_result` shape may
  refuse extra fields. Build only one.
- **Fork 11 -- Phase decomposition.** PITFALLS makes W1 its own phase; ARCHITECTURE folds the W1 request
  into the design phase; FEATURES puts repository and platform controls first, then the four-class seams.
- **Fork 12 -- Fixture corpus size and realism.** FEATURES counts about 21 x 6 adverse fixtures; PITFALLS
  requires five degraded-input kinds per control plus the Phase 32 real-value rule. For the four new
  classes no live exemplar exists; some controls end "UNSUPPORTED, shape unknown". Fixtures for 030/075
  risk fabricating evidence only the owner or EMS can issue (an anti-feature).
- **Fork 13 -- CTRL-033.** FEATURES: UNSUPPORTED by design unless a narrower claim ("lockfile-pinned
  install observed") is ruled; no such ruling is requested elsewhere.

## Key Findings

### Recommended stack (STACK.md)
Add no dependency; `git diff --quiet -- pyproject.toml` stays green.
- Python >=3.11 (venv 3.12), `./.venv/Scripts/python.exe` only.
- jsonschema 4.26.0 for new artifacts and per-control design records (`additionalProperties: false` plus
  a negative control); PyYAML 6.0.3 (`safe_load` only); pytest 8.4.2; ruff 0.16.3 (touched files only).
- stdlib: `json`, `hashlib`, `base64`, `re`, `NamedTuple`/`Final`/dataclasses, `csv`. Never `hash()` for
  assignment.
- Rejected: pytest-xdist (fixed basetemp shared by workers; concurrency ban; guard hook), pytest-split,
  pytest-shard, markers, any rule DSL/OPA/CEL/jmespath, `responses`, `vcrpy`, pydantic/attrs. Per-control
  rules are plain Python predicates (`bundle -> tuple[str, ...]`, no I/O) with a schema-validated record.
- Caveat: STACK's shard mechanism (root `conftest.py`) is invalid (Fork 1); its other recommendations
  stand.

### Expected features (FEATURES.md)
**Table stakes:** suite-runtime maintenance first (Q6); per-control evidence design record labelled Hayes
proposal; per-control required slots replacing the invented `EVIDENCE_MINIMUM_RECORD_COUNT = 2`;
per-control collectors and content-comparing evaluators; a result vocabulary separating "configuration
observed" from "control operates effectively"; acquisition seams for the four classes plus a named
unavailable-source representation; adverse fixtures per control and class; fixture-supplied
applicability (Fork 2); the two-number support count, computed by script and pre-registered; the W1
request, 21-control and re-pinned (building on `EMSREQ-APPLIC-RULES`); transport allowlist extension
(Fork 6); a closing blocking gate with a prepared run-authorization request.

**Differentiators:** developer-ruled criterion table; two-tier outcome field; pre-registered prediction
table; a sensitivity run with fixture applicability flipped (labelled not-a-prediction); a support matrix
by control x class x source.

**Defer:** CTRL-033 rebuild-and-compare; freshness/threshold semantics until ruled; per-record ETag
provenance; anything needing a live call.

**Anti-features:** artifact presence as effectiveness; invented support counts; Hayes setting EMS values;
remapping a control's evidence class; applicability fixtures reachable from the live path; a contentless
clean bundle reaching PASS; fabricated EMS scan or DR-test records; editing the untracked family modules
and `registry/*_rules.json` (reuse is copy-with-provenance only).

**Realistic expectation (agent inference, to be measured, never written as a target):** config-state
controls with a bounded path: 009, 010, 012, 013, 018, 019, 020, 021, 022. Presence-bound or
definition-limited: 011, 014, 015, 017, 039, 042, 079. Likely UNSUPPORTED live: 033 and the four
new-class controls.

### Architecture approach (ARCHITECTURE.md)
A third additive layer; demo1a and demo1b byte-stable.
- **New:** `docs/demo3/` per-control proposal record and schema; `demo2_evidence_acquisition.py`
  (six-class pattern copy); four class providers; pure observation extractors;
  `demo3_control_collectors.py` (per-control); `demo3_control_evaluators.py` and a criterion table; a
  fixture entry point plus run-request builder; a third sibling package schema; the W1 request file; the
  shard manifest and partition test.
- **Additive-only modification:** `tests/test_demo1a_profile_boundaries.py` routing exemptions.
- **Patterns:** records stay six-field and frozen; observations beside records with digest binding;
  per-control bundles; unresolved applicability routing unchanged; every module gets an import-closure
  and a zero-argument-seam test; tests named `test_demo2_*` and `test_demo3_*`.

### Critical pitfalls (PITFALLS.md)
1. Split suite parts that do not sum to the whole (P1/P2): enumerated partition, coverage test, pre-
   registered counts, node-id multiset comparison; the 9 known failures keep the same ids.
2. Fixtures shaped to fit (P3): measure real value lengths first; five degraded-input kinds per control.
3. Invented support counts (P4): one function, per-control state and reason, sums to 21; do not import
   origin/main's 46/34 or DEMO-0's 0 of 80.
4. Presence as effectiveness (P5) and fail-open evaluators (P6): default UNSUPPORTED/EVIDENCE_MISSING;
   generated degraded-input table; the verifier never settles refusal paths.
5. Hayes setting EMS values (P7), editing certified or pinned files (P8, P11), tripping sweeps and
   routing around them (P9): extend only by adding files; escalate any forced assertion change.
6. The closing gate agent-ruled or read as an authorization (P12): "no run is authorized by this
   record", headline populated by function, gate record bound to the ruling commit.

## Support count: two numbers, never one
- **Fixture-evaluable:** the control reaches PASS, FAIL or HUMAN_REVIEW_REQUIRED given a fixture-supplied
  applicability record (subject to Forks 4/9).
- **Live-reachable under current EMS authority:** expected 0 while W1 stands; a pre-registered
  expectation.
- Both computed by one function over the 21 controls, with a per-control reason code, asserted to sum to
  21. Pre-register before the evaluator wave; compare after. Define both terms in a ruling record before
  any code; never use the bare word "supported".

## Implications for Roadmap
Suggested build order; phases continue from 33.
1. **Suite-runtime maintenance** (Q6). Measure per-file durations with one backgrounded `--durations=0`
   run, build the explicit manifest, add the partition test and its negative control; no `src/` change.
2. **Per-control evidence design (documents and schema) and the W1 request.** Hayes-proposal record with
   a `const` label, cardinality test, real-value measurement script, two defined support terms, baseline
   digest manifest. Holds the developer checkpoint on Forks 2, 3, 4/9, 8 before code.
3. **Contracts: observations channel and sibling package schema** (Fork 10).
4. **Acquisition for the four classes plus the six-class `demo2` orchestrator and fixture corpora.** No
   network import (Fork 6).
5. **Per-control collectors and evaluators for the 21.** Highest risk; degraded-input table, mutation
   disarm/restore per check, full sibling test set, at least two confirmation review rounds.
6. **Fixture end-to-end entry and replay**, with proof that real-authority applicability still yields 21
   UNSUPPORTED.
7. **Closing blocking gate and prepared run-authorization request** (Fork 7); request and Scope-amendment
   draft only; never auto-approved, never agent-ruled.

**Research flags:** phase 1 (timings), phase 3 (observation channel), phase 5 (per-control criteria).

## Do-not-touch list (consolidated)
- Certified code (cited by blob in `DEMO_1A_CERTIFICATION.json`): `demo1a_contracts.py`,
  `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`,
  `demo1a_run_entrypoint.py`.
- Pinned orchestrators: `demo1a_evidence_acquisition.py`, `demo1b_evidence_acquisition.py`; also
  `demo1b_run.py` and its close-marker handling.
- Certification and acceptance records: `docs/demo1a/DEMO_1A_CERTIFICATION.{json,md}`,
  `DEMO_1A_CERTIFYING_MEASUREMENT.json`, `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.*`, `DEMO_1_ACCEPTANCE_*`,
  the sealed v4.1 package, `evidence/demo1a_runs/` (never read into a fixture).
- Ruled files: `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, the target contract schema,
  `schemas/demo1a_*.json`, `schemas/demo1b_live_*.json`, `demo1a_contract_defs.schema.json`. Add sibling
  schemas instead.
- Config and pins: `pyproject.toml`, `.gitignore`, `.gitattributes`, `tests/aa4_suite_netblock.py`
  (reuse as-is), any `conftest.py`, `generated/demo` and `docs/demo`.
- Documents: `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (file the W1 request elsewhere),
  `02-06-SUMMARY.md` § Task 2 -- Checkpoint Status, CLAUDE.md except append-only edits.
- Tests: every existing test function (additive edits only), the E501 carve-out set, the credential
  sweep, the suite-offline allowlist, any pin constant. No assertion may be relaxed.
- Untracked or candidate: `src/hayes_verify/evaluator_families/*`, `registry/*_rules.json`,
  `registry/wave2d_evaluator_registry_v1_8.json` (copy-with-provenance only), the ~250 unrelated Wave 2D
  paths. Do not touch `../ems`.
- Git and tooling: no `git clean`, `reset`, `stash`, `checkout --`, `restore`, `ruff check --fix`, or
  repo-wide ruff; no bare `python`.

## Per-phase pitfalls (quick map)
| Phase | Pitfalls | Executable guard named in the research |
|---|---|---|
| 1 Suite maintenance | 1, 2, 11, 19 | partition coverage/sum test, `ps -W` check between shards, `git diff --quiet -- src schemas contracts` |
| 2 Design and W1 | 3, 4, 5, 7, 8 | `const` "Hayes proposal" label, cardinality test, digest manifest, unresolved-applicability test |
| 3 Contracts | 8, 17 | negative controls on the new schema, additive-only schema diff |
| 4 Acquisition | 3, 9, 10, 15, 16, 18 | wrong-class refusal test, `ACQUISITION_INCOMPLETE` test, `tests/test_demo0_*.py`, credential sweep, suite-offline test |
| 5 Evaluators | 4, 5, 6, 7, 10, 13, 17 | `test_every_evaluator_field_degradation_never_yields_a_positive_state`, vocabulary equality test, derived-matrix sum test, full sibling set |
| 6 Entry and replay | 10, 17 | `test_replaying_new_evaluator_output_twice_is_byte_identical` |
| 7 Gate | 4, 12, 13 | gate packet headline populated by function, `test_gate_packet_never_asserts_a_ruling_the_developer_did_not_make`, `git diff --quiet <baseline> HEAD -- src/hayes_verify/demo1b_run.py` |
| Every phase | 14, 19, 20 | interpreter-binding print of `hayes_verify.__file__`, full porcelain count before and after each executor, explicit `--files` on commits |

## Confidence Assessment
| Area | Confidence | Notes |
|------|------------|-------|
| Stack | MEDIUM-HIGH | No-dependency conclusion solid; xdist collision reasoned, not executed; shard mechanism contradicted by a repo test (Fork 1); guard acceptance of custom flags unchecked |
| Features | MEDIUM | Repo facts HIGH; per-control evidence proposals inferred from catalog names; EMS normative text unreadable |
| Architecture | HIGH on seams and pins, MEDIUM on new design, MEDIUM-LOW on shard timings | |
| Pitfalls | HIGH | Drawn from repo audits, reviews and memory; items marked inferred were not run |

### Gaps to address
- Per-file test durations and walker-test shard ownership are unmeasured.
- Whether the guard allows any custom flag the shard design would use is unchecked.
- Real shapes of service and organizational evidence are unknown; expect some "UNSUPPORTED, shape unknown".
- The full `.gitignore` blob id behind `131669fb` is needed before the closing checklist command.
- GitHub endpoint and permission mappings (from v4.1 research) need a docs spot-check before any allowlisting.
- Whether any test pins the set of modules under `src/hayes_verify` is unverified; run governance and
  `tests/test_demo0_*.py` after the first new module.
- Forks 2-13 await developer rulings; an agent prepares options only (CLAUDE.md § Human checkpoints).

## Sources
- `.planning/research/v5.0/STACK.md`, `FEATURES.md`, `ARCHITECTURE.md`, `PITFALLS.md`.
- `.planning/v5.0-MILESTONE-START-RULINGS.md` (Q1-Q9) and `CLAUDE.md`.
- Fork 1: `tests/test_aa4_suite_lint.py` (`test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`),
  `tests/aa4_suite_netblock.py` (docstring), `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` in
  `tests/test_demo1a_phase27_governance.py`.

---
*Research completed: 2026-10-03. Ready for requirements: yes, with Forks 2-13 routed to developer rulings.*
