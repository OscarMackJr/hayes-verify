# Phase 37: Fixture End-to-End Package - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-08
**Phase:** 37-fixture-end-to-end-package
**Areas discussed:** Seam vs the package, Package contents + debt, Replay rule + location, Comparison + differences

Every question below was asked by the orchestrator's own AskUserQuestion in the main session. The
selection is quoted exactly as returned. No free-text notes were given. These are discussion selections
about how Phase 37 is built; none of them is a checkpoint ruling.

Area selection: "Seam vs the package, Package contents + debt, Replay rule + location, Comparison + differences" (all four offered).

---

## Seam vs the package

**Q1. The sealed package refuses seam-stamped results, so it shows 21 refusals at applicability. How should the fixture-evaluable figure (expected 16 of 21) be measured end to end?**

| Option | Description | Selected |
|--------|-------------|----------|
| Two runs, one package (Recommended) | The same entry runs twice over the same fixture. The real-authority run is sealed as the package. The seam run, driven only from tests/, produces a separate artifact under its own schema, marked test-only and never called a package. Both feed the comparison. | ✓ |
| Package only, seam in tests | Only the real-authority run produces an artifact. The seam-regime outcomes are computed and asserted inside the tests and written into the comparison record as figures, with no seam-run artifact of their own. | |
| Real authority only | The entry never runs under the seam. The record reports live-reachable 0/21 as measured and states that fixture-evaluable 16/21 was not measured end to end in this phase. This is the narrowest reading and leaves the 16 unobserved. | |

**User's choice:** "Two runs, one package (Recommended)"

**Q2. The seam run needs the tests-only applicability supplier, which src must never import (EVAL-03). Where does the entry live so both runs use the same code?**

| Option | Description | Selected |
|--------|-------------|----------|
| src entry, applicability injected (Recommended) | A new demo3 entry module in src takes applicability records as an argument. The live path passes real EMS authority; only tests pass seam records. The EVAL-03 import-closure sweep is extended to the new module, and the seam run exists only when a test supplies it. | ✓ |
| Entry under tests/ only | The whole end-to-end driver is a tests/ helper that composes the src acquisition, collectors and evaluators. No new src module, no SEC-23-01 row, but there is no shipped entry and Phase 38 has no src entry to name in the run request. | |
| You decide | Planner chooses, provided src never reaches the seam and one code path serves both runs. | |

**User's choice:** "src entry, applicability injected (Recommended)"

**Q3. How must the seam-run artifact be kept from ever passing as a package?**

| Option | Description | Selected |
|--------|-------------|----------|
| Separate schema, both refuse the other (Recommended) | The seam artifact has its own closed schema with a const record kind (for example a fixture seam run), a const test-only statement, and every result required to carry TEST_ONLY_SEAM. The package schema requires EMS_AUTHORITY or null. Named tests show each schema rejects the other's document, with a negative control each way. | ✓ |
| One schema, two variants | A single schema file with a live variant and a fixture variant, as EVALUATOR_OUTPUT.schema.json does. Fewer files, but 'validates under the package schema' then depends on which variant was checked. | |
| You decide | Planner chooses, provided a seam-stamped result cannot validate as a package and a named test proves it. | |

**User's choice:** "Separate schema, both refuse the other (Recommended)"

**Q4. On a clean fixture the seam run is expected to read 10 PASS, 6 HUMAN_REVIEW_REQUIRED and 5 UNSUPPORTED, with no FAIL anywhere. Should the end-to-end entry also be run on a fixture that does not fit?**

| Option | Description | Selected |
|--------|-------------|----------|
| Clean plus one mismatch fixture (Recommended) | The compared run uses the clean fixture. A second recorded fixture with well-formed but non-conforming content is run through the same entry under the seam to show FAIL is reachable end to end; it is reported beside the comparison and does not enter the counts. | ✓ |
| Clean fixture only | One fixture, one comparison. FAIL and the degraded kinds stay proven per control by the Phase 36 matrix and are not repeated end to end. | |
| Clean, mismatch and degraded | Also run one degraded fixture per kind through the entry. Most thorough, repeats the Phase 36 matrix at package level, and adds the most suite time to shards already over the 3600 s threshold. | |

**User's choice:** "Clean plus one mismatch fixture (Recommended)"

Continue check: "Next area"

---

## Package contents + debt

**Q1. What does the package persist for each control?**

| Option | Description | Selected |
|--------|-------------|----------|
| Results plus evidence references (Recommended) | Per control: the evaluator result (outcome, reason, applicability source, mismatch detail) and the ids and digests of the evidence records it cites. Collector bundles and raw observations are not persisted, so control 014's out-of-sample values and the opaque supplied-artifact bytes never enter the package. | ✓ |
| Results plus full bundles | Also persist each collector bundle and its observed values. The package is self-explaining, but out-of-sample and non-conforming values that reach no outcome are sealed into it and need their own caps and sweeps. | |
| Results plus per-class status map | Results and evidence references, plus the six-class acquisition status map, so unavailable, incomplete and missing stay visible in the package. No bundles and no observed values. | |

**User's choice:** "Results plus evidence references (Recommended)"

**Q2. Phase 36 left an input contract: a repository or platform record binds to a slot only if its `source` names exactly one design slot (T-36-115, accepted). How does the entry meet it?**

| Option | Description | Selected |
|--------|-------------|----------|
| Entry checks it and refuses (Recommended) | Before collection the entry verifies every repository and platform record's source names exactly one design slot, and refuses the run with a named code otherwise. A named test with a disarm and restore leg proves the check fires. The contract becomes enforced instead of assumed. | ✓ |
| Fixtures conform, risk stays accepted | The end-to-end fixtures write conforming sources, as the Phase 36 fixtures already do. No new check; T-36-115 stays an accepted row and is restated in this phase's threat model. | |
| Carry it to Phase 38 | State in the run request that a real acquisition must meet the naming rule, and add nothing here. | |

**User's choice:** "Entry checks it and refuses (Recommended)"

**Q3. The Phase 36 close review carried four warnings (CR36-W1..W4) on the ruling-record builder, two schemas and the hygiene sweeps, to be closed 'before Phase 37 consumes these builders'. What happens to them here?**

| Option | Description | Selected |
|--------|-------------|----------|
| Close all four first (Recommended) | An opening plan in Phase 37 fixes CR36-W1..W4 RED-first, additively, before the entry reads the criteria record or the post-criteria counts. The committed records at R and their digests stay byte-unchanged; any forced change to an existing assertion is a stop. | ✓ |
| Close only what Phase 37 touches | Close W3 (the post-criteria counts schema, which the comparison reads) and W4 (hygiene sweep coverage, which new files must join). W1 and W2 concern the ruling-record builder, which Phase 37 reads but does not rebuild; they stay carried. | |
| Keep carrying all four | Phase 37 reads only the committed records, whose correctness the reviewer re-derived. The four stay disclosed debt for the milestone audit. | |

**User's choice:** "Close all four first (Recommended)"

**Q4. What must the package say about itself and its inputs?**

| Option | Description | Selected |
|--------|-------------|----------|
| Full input bindings plus fixture statement (Recommended) | Closed fields binding the package to the sha256 of the design record, the criteria ruling record, both ruling commits (R 01bd6f17 and R 268fca79), the EMS pin and the fixture corpus digest; plus a const statement that it is a fixture run, not a live assessment, with no aggregate score and no compliance claim. A named test recomputes every digest. | ✓ |
| Minimal: fixture digest and statement | Bind only the fixture input digest and carry the const fixture-run statement. Ruling and design bindings live in the comparison record instead. | |
| You decide | Planner chooses the binding set, provided the package cannot be read as a live or compliance result. | |

**User's choice:** "Full input bindings plus fixture statement (Recommended)"

Continue check: "Next area"

---

## Replay rule + location

**Q1. SC2 says a second run reproduces the package 'byte for byte'. demo1a's rule strips three volatile pointers (clock and run-root fields) before comparing. Which rule does the new package follow?**

| Option | Description | Selected |
|--------|-------------|----------|
| Literal bytes, no volatile fields (Recommended) | The package has no wall-clock or run-root field: any instant comes from the fixture, and the output path is not recorded inside it. Two runs into different directories produce identical file bytes and identical sha256, with no strip step and no allowlist to maintain. | ✓ |
| Injected clock, literal bytes | The package keeps a run instant, supplied by an injected clock. The replay test injects the same instant twice and compares raw bytes. A different instant would give different bytes, so identity holds only for equal clocks. | |
| demo1a's strip rule | Keep volatile fields and compare after stripping a pinned pointer set, as PACKAGE-03 does. Consistent with demo1a, but not literally byte for byte, and the research warns against growing the volatile set. | |

**User's choice:** "Literal bytes, no volatile fields (Recommended)"

**Q2. What counts as 'a second run' for the replay test?**

| Option | Description | Selected |
|--------|-------------|----------|
| Fresh process, same inputs (Recommended) | The entry is run again in a separate interpreter process from the same fixture inputs into a different directory, and the two files are compared by raw bytes. This catches ordering that depends on hash seed or process state, which an in-process second call cannot. The seam artifact gets the same test. | ✓ |
| Second in-process call | The entry is called twice in one test process into two directories and the files are compared by raw bytes. Faster; blind to per-process nondeterminism. | |
| Replay from the sealed package | As demo1a's replay_sealed_package: read the sealed package back, re-derive it from its own recorded inputs and compare. Needs the package to carry enough to be re-run, which conflicts with persisting results and references only. | |

**User's choice:** "Fresh process, same inputs (Recommended)"

**Q3. Where does the package live after the run? (`evidence/` is digest-pinned and `generated/` is ignored, so neither can hold it.)**

| Option | Description | Selected |
|--------|-------------|----------|
| Committed golden, rebuilt by test (Recommended) | The package and the seam artifact are committed as new files under docs/demo3/. A named test runs the entry into tmp_path and requires the fresh bytes to equal the committed bytes, so the committed copy can never drift from the code. Phase 38 cites their sha256. | ✓ |
| tmp_path only, digest recorded | Nothing is committed but the comparison record, which states the package's sha256. Phase 38 cites that digest; a reader must re-run the entry to see the package itself. | |
| Committed under tests/fixtures | Committed as a golden beside the fixture corpus instead of under docs/demo3/. Same rebuild test; treats it as a test asset, not a published record. | |

**User's choice:** "Committed golden, rebuilt by test (Recommended)"

**Q4. How is the entry started, and where may it write?**

| Option | Description | Selected |
|--------|-------------|----------|
| Module command, confined output (Recommended) | A `./.venv/Scripts/python.exe -m ...` command that takes a fixture directory and an output directory, wires only fixture providers, and refuses to write under `evidence/`, `generated/` or outside the given root. The committed record can name the exact command that produced the golden. Real EMS authority is the only applicability it can supply. | ✓ |
| Function only, no command | The entry is a callable used by tests and by the golden builder under tests/. No command-line surface exists, so there is nothing a later session could run by mistake; the record names the test instead of a command. | |
| You decide | Planner chooses, provided no live provider can be wired and nothing is written under `evidence/`. | |

**User's choice:** "Module command, confined output (Recommended)"

Continue check: "Next area"

---

## Comparison + differences

**Q1. How is the support matrix derived from the two runs?**

| Option | Description | Selected |
|--------|-------------|----------|
| From the sealed outputs, by code (Recommended) | A pure function reads the committed package and seam artifact. Live-reachable counts a control whose package result got past applicability under EMS authority. Fixture-evaluable counts a control whose seam result reached PASS, FAIL or HUMAN_REVIEW_REQUIRED on the clean fixture. Each control gets a state and a reason code taken from its own result; nothing is re-derived from the design rows. | ✓ |
| Re-run the Phase 34 derivation | Call demo3_support_derivation again with the same inputs and compare its output with the pre-registration. Simple, but it compares the derivation with itself and never looks at what the evaluators actually emitted. | |
| Both, cross-checked | Derive from the sealed outputs and also re-run the Phase 34 derivation, then report three columns per control: pre-registered, re-derived and observed. Most informative; one more figure set to keep consistent. | |

**User's choice:** "From the sealed outputs, by code (Recommended)"

**Q2. If the observed matrix differs from a pre-registered figure (a count, or any one control's state or reason), what happens?**

| Option | Description | Selected |
|--------|-------------|----------|
| Stop and bring it to you (Recommended) | Execution halts at the first difference from the post-criteria pre-registration. The orchestrator reports the observed and expected values and asks you whether to record it as found or investigate a defect. Nothing is adjusted to make the figures agree, and neither pre-registration is edited. The known, expected difference from the Phase 34 record (0 to 16) is reported without stopping. | ✓ |
| Record it and close | Any difference is written into the comparison record as found and the phase closes. No stop; you read the difference in the close report. | |
| Stop on counts only | Stop only if a count differs. A per-control reason-code difference with equal counts is recorded without stopping. | |

**User's choice:** "Stop and bring it to you (Recommended)"

**Q3. What form does the committed comparison record take?**

| Option | Description | Selected |
|--------|-------------|----------|
| JSON, closed schema, rendered .md (Recommended) | Built by code under docs/demo3/, as the Phase 34 and 36 records are: per control the pre-registered and observed state and reason for both counts and an AGREE or DIFFER mark, the four count pairs, the digests of both pre-registrations, the package and the seam artifact, and a const statement that it is a measurement on fixtures with no aggregate score and no compliance claim. A sweep test refuses score and compliance wording. | ✓ |
| JSON and schema only | The same record without a rendered .md view. Phase 38's packet would render what it needs. | |
| Markdown record only | A written .md record with the figures, checked by a fidelity test against the sealed outputs. No machine-readable record for Phase 38 to bind to. | |

**User's choice:** "JSON, closed schema, rendered .md (Recommended)"

**Q4. Phase 36 carried an unverified question: whether real replies carry `files.security` (control 079) and `conditions` on the rulesets list (control 013). Fixtures cannot answer it. Where does it go?**

| Option | Description | Selected |
|--------|-------------|----------|
| Disclosed in the record, closed list (Recommended) | The comparison record carries a closed list of limitation codes: the fixture figures say nothing about real reply shapes for 079 and 013; fixtures are synthetic placeholders for 030, 052, 062 and 075; fixture-evaluable depends on the test-only seam. A named test pins the list, so Phase 38's packet carries them unchanged. | ✓ |
| Only in the phase summary | Keep the comparison record to figures. The open question is restated in the phase summary and STATE.md for Phase 38 to pick up. | |
| You decide | Planner chooses where the limitation is recorded, provided it reaches Phase 38. | |

**User's choice:** "Disclosed in the record, closed list (Recommended)"

Continue check: "Next area"

---

## Wrap-up

**Question:** We've discussed Seam vs the package, Package contents + debt, Replay rule + location, and Comparison + differences. Which gray areas remain unclear?

Options offered, in order: "I'm ready for context"; "Explore more gray areas"

**User's choice:** "I'm ready for context"

Before this question the orchestrator named two items it had not asked about: how the module command
obtains real EMS applicability when the D35-15 sweep forbids `subprocess` in every `demo3_*` import
closure, and the three suite shards already being over the 3600 s re-sharding threshold. The developer
chose to proceed. Neither item was ruled; CONTEXT.md records the first as a research flag with a
developer stop if no additive route exists, and the second as open with the developer.

## Claude's Discretion

- File, module, schema, record, golden and test names; fixture layout; constant spellings.
- Whether sealing imports the certified demo1a writer or uses a copied writer in the new layer.
- The matrix reason-code rule where a result has more than one candidate code.
- Placement of new test time across the three shards.
- Run mode (D37-17) was carried forward from D35-16 and D36-17 and was not re-asked.

## Deferred Ideas

- Phase 38's run request should state the `source` slot-naming rule for a real acquisition and carry the
  limitation list unchanged.
- The 3600 s re-sharding threshold stays open with the developer.
- Phase 36 Info findings and accepted residual T-36-182 stay disclosed debt.
