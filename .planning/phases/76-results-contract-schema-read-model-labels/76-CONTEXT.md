# Phase 76: Results Contract -- Schema, Read Model & Labels - Context

**Gathered:** 2026-12-07
**Status:** Ready for planning

**Relay path.** The developer ran `/gsd-discuss-phase 76` in the main session. The orchestrator asked every question
through its own `AskUserQuestion`, with no subagent between any question and its answer:
- one area-selection call (multiSelect, all four areas selected);
- four calls of four questions each (`multiSelect` false);
- one closing call.

Every selection was the option marked "(Recommended)", and no free-text notes were given. The verbatim questions,
options and selections are in `76-DISCUSSION-LOG.md`.

These are discuss-phase implementation decisions inside the ruled v7.0 scope. **One exception:** D76-11 to D76-14,
the label wording, are the developer's ruling on research open item 6. The developer chose that ruling form in the
answer recorded as D76-14.

<domain>
## Phase Boundary

Phase 76 turns the Phase 75 ruled semantics table into data the report reads (D5SEM-03). It delivers:
- the canonical results schema, which refuses extra and score-shaped properties (D5SCH-01, D5SCH-02);
- a pure read model over the run records, rows in `manifest.control_ids` order, with every source value carried
  verbatim (D5READ-01, D5READ-02);
- the derived labels: run-level, per-control evidence origin, and supplied placeholder (D5LABEL-01..03);
- governance compliance for the new modules and tests (D5GOV-01).

It first closes all Phase 75 review debt carried to it (CR-01, WR-01..08, IN-01..10).

**Not in this phase:**
- no Markdown renderer, citations, limitations, redaction or determinism of rendered output (Phase 77);
- no read of `C:/temp/v67-run` (store or retained set); Q10 grants that to the Phase 78 render only;
- no edit to any v6.7 record, `run_service_*`, `demo3_*` module, `fixture_statement`, `FIXTURE_LIMITATION` or
  `KNOWN_LIMITATIONS` (P1);
- no run, fetch, network access, push, merge, dispatch, activation or promotion (CLAUDE.md § Scope).

</domain>

<decisions>
## Implementation Decisions

### Phase 75 carried debt
- **D76-01:** A dedicated first plan, 76-01, fixes the debt in the Phase 75 test files before any contract code
  exists. The contract plans depend on it, so the read model consumes a table whose closure gate is sound.
- **D76-02:** Phase 76 closes all the carried debt: CR-01, WR-01..08 and IN-01..10 from
  `.planning/phases/75-disclosure-semantics-gate/75-REVIEW.md`. Nothing is carried twice. Each item gets a named test
  or plant, and a load-bearing plant where the review asks for one, for example CR-01's four-step sequence.
- **D76-03:** Debt fixes stay additive: new plants, new legs, new assertions. If a fix would change what an existing
  assertion asserts, that is a **STOP for the developer**, never an agent pick (Phase 27 precedent). A changed test
  outcome is not allowed unless a 76 plan names it.
- **D76-04:** In the read model, a control whose results cite no evidence record at all is **refused**: the read
  model raises. This is IN-01's case. C7 ruled four origin labels, none fits, and no default is invented. A planted
  control proves that the refusal fires.

### The ruled table as data, and the module home
- **D76-05:** The report-read semantics table and the results schema live in `docs/demo5/`, for example
  `docs/demo5/SEMANTICS_TABLE.json` and `docs/demo5/RESULTS.schema.json`. The planner fixes the names. This follows the
  `docs/demo3/` precedent, where `demo3_support_derivation` reads `PER_CONTROL_DESIGN_RECORD.json`.
- **D76-06:** The data file holds the ruled rows copied from `75-DRAFT-semantics-table.json` at the draft sha that
  sitting 1 ruled. A named test asserts that the file equals `ruled_rows` over the committed sittings, using the
  CR-01-fixed, order-aware version, so a later re-ruling turns it red. **Code never reads `.planning/`.** Only that
  test does.
- **D76-07:** Modules are split by concern and carry the `demo5_` prefix, which is not pinned. Indicatively:
  - `demo5_semantics`: table load and category lookup, refusing unknown tokens with no default branch;
  - `demo5_read_model`: pure rows;
  - `demo5_labels`: the run-level label and the evidence origin.

  The planner fixes the names within D5GOV-01: no pinned prefix, and none of the Phase 15 discovery tokens
  `applicability_state` or `live_evaluat`. Each module has its own import-closure purity test, `assert_pure` pattern:
  no clock, no network, no write.
- **D76-08:** The schema is enforced **in the read model and in tests**. The read model validates its own output
  against `RESULTS.schema.json` and refuses on failure, so it fails closed. The tests carry the planted negative
  controls:
  - an extra property at each object level (D5SCH-01);
  - a planted score, grade, percentage, ratio or coverage property (D5SCH-02).

### The label wording (developer ruling on research open item 6)
- **D76-09:** Derivation is as in P1. The label comes from `manifest.retained_set_sha256` and a match of `run_id` and
  `manifest_sha256` against a consumption record, never from `fixture_statement`. `fixture_statement` and
  `known_limitations` are carried verbatim as record text.
- **D76-10:** The three cases are a, b and c below. A consumption record that is present but does not match counts as
  case b.
- **D76-11:** Case a, `retained_set_sha256` null: **"Fixture run: no material was retained from the target"**.
- **D76-12:** Case b, non-null with no matching consumption record: **"Retained replay, not matched to an authorized
  run"**. The label still renders; it is not refused.
- **D76-13:** Case c, a matching record: **"Authorized run under <authorization>, target <repo>@<sha>"**. Every field
  comes from the consumption record. The word "live" is **not** used, because most v6.7 controls rest on synthetic
  evidence. The per-control origin (C7) carries the rest.
- **D76-14:** These answers are the wording ruling. They were asked by the orchestrator's own `AskUserQuestion` and
  are recorded verbatim in `76-DISCUSSION-LOG.md`, so no separate checkpoint is held. Any later change to the words
  goes back to the developer.

### Measured-shape fixture, origin basis, and the 13/14 count
- **D76-15:** Fixture values come from **in-repo sources only**:
  - the committed `tests/demo3_run_fixtures/clean/` fixture, run through the existing run service into `tmp_path`;
  - values already measured and committed in
    `.planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-OUTCOME.md` and
    `.planning/research/v7.0/RESEARCH.md` §1.2, each one cited.

  Phase 76 reads nothing under `C:/temp/v67-run`. Phase 78 checks the fixture against the real package.
- **D76-16:** ROADMAP Phase 76 SC4's "13 synthetic-only" is read as **14** (Q11, and this answer). The SC4 text is
  corrected by hand, citing Q11 and this discussion. The fixture reproduces the v6.7 split 14 / 2 / 1 / 4:
  - 14 synthetic-only;
  - 2 target-only, 033 and 042, where 033 is UNSUPPORTED by design;
  - 1 mixed, 039;
  - 4 placeholders, 030, 052, 062 and 075.

  Edit ROADMAP with byte care: it has mixed line endings, so compare raw bytes.
- **D76-17:** When the retained set is **not** supplied, the evidence origin is derived from the package's own
  records, by the same rule as the Phase 75 disclosure:
  - the `fixture:synthetic` source prefix;
  - `run_service_retained.WORKFLOW_SLOTS`, imported, not retyped;
  - `supplied[]`.

  When the retained set **is** supplied, the origins must agree with `retained_index`, or the read model refuses. A
  planted disagreement proves the refusal fires.
- **D76-18:** The case-c label tests (the three-case test and the load-bearing leg) use **synthetic** consumption
  records built in `tmp_path`. A separate read-only leg checks the shape of the committed v6.7 consumption record,
  which is in the repo. It gets the name only through `run_service_store.V67_CONSUMPTION_RECORD_NAME`, never as a
  literal, fragmented or not, and never binds `monkeypatch` as a `with` target, so the consumption-record sweeps stay
  green.

### Claude's Discretion
- Exact module, data-file and schema file names, within D76-05 and D76-07.
- Test names, provided every threat row and every requirement cites a named test (CLAUDE.md threat-model rule).
- The plan split after 76-01, for example: table and semantics; schema; read model; labels.
- How the read model accepts its optional inputs: retained set, materialised manifest and index, consumption record.
- Shard placement for each new test file, from measured duration (P4), with `tests/test_suite_shard_partition.py`
  in the verify set. WR-08's stale shard counts are fixed in 76-01.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v7.0-MILESTONE-START-RULINGS.md`: Q1-Q11 verbatim, U1, and picks P1-P4. Q2 and Q10 set the read scope,
  Q7 the labels, Q9 "PASS (criterion matched)" and Q11 the count of 14.
- `.planning/REQUIREMENTS.md`: D5SEM-03, D5SCH-01/02, D5READ-01/02, D5LABEL-01..03 and D5GOV-01.
- `.planning/ROADMAP.md` § Phase 76: goal and the five success criteria. SC4 is corrected per D76-16.
- `.planning/phases/76-results-contract-schema-read-model-labels/76-DISCUSSION-LOG.md`: the verbatim record of the
  label-wording ruling (D76-11..14).
- `CLAUDE.md`: § Threat models, § Human checkpoints, § Environment invariants and § Scope.

### The ruled table and its gate
- `.planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json`: 68 rows and 8 exclusions, X01-X08,
  the source of the data file.
- `.planning/phases/75-disclosure-semantics-gate/75-CHECKPOINT-SEMANTICS-S1.md`: sitting 1 adopted C1-C9, BULK and
  EXCL, with nothing unruled.
- `.planning/phases/75-disclosure-semantics-gate/75-REVIEW.md`: CR-01, WR-01..08 and IN-01..10, the debt for 76-01.
- `tests/test_demo5_semantics_checkpoint.py`: `ruled_rows`, `sitting_problems` and `COMMITTED_SITTINGS`, the site
  of CR-01 and WR-01.
- `tests/test_demo5_semantics_draft.py` and `tests/test_demo5_disclosure_record.py`: the other debt sites.

### Research (agent-written, not binding)
- `.planning/research/v7.0/RESEARCH.md`:
  - §1.1-1.2 vocabulary and measured v6.7 values, a fixture source;
  - §3 live-or-fixture labelling;
  - the requirement sketches READ-01/02, LABEL-01/02, SYN-01 and GOV-01;
  - §8 traps.

### Inputs and protected code
- `src/hayes_verify/run_service_retained.py:59-66`: `WORKFLOW_SLOTS`, `ORIGIN_*` and `RETAINED_SOURCE_PREFIX`.
- `src/hayes_verify/run_service_terminal.py:156-170`: `SYNTHETIC_CONTROLS_LABEL` and `KNOWN_LIMITATIONS`, read-only
  (D5LABEL-03 cross-check).
- `src/hayes_verify/run_service_chain.py:190-195`: the semantics of `retained_set_sha256` (D45-04).
- `src/hayes_verify/run_service_store.py`: `V67_CONSUMPTION_RECORD_NAME` and the consumption-record check at about
  `:911-935`.
- `tests/demo3_run_fixtures/clean/manifest.json`: the committed fixture, with 20 `records[]` and 4 `supplied[]`.
- `docs/demo3/EVALUATOR_OUTPUT.schema.json` and `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json`: the source shapes.
  Never edited.
- `.planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-OUTCOME.md`: measured v6.7
  values, a fixture source. Byte-unchanged.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The Phase 75 disclosure derivation in `tests/test_demo5_disclosure_record.py` (`derive_origins`). It is the origin
  rule D76-17 reuses, and IN-01 is fixed first.
- `assert_pure` and the import-closure purity-test pattern, for example `test_launcher_import_closure_is_allowlisted`.
- `test_every_object_schema_declares_additional_properties_false` and the RESULT-05 score-property-ban pattern, for
  D5SCH-01/02.
- `tests/test_v67_outcome_record.py`: the precedent for a read-only leg over a committed v6.7 record through the
  store constant.

### Established Patterns
- Every constraint has a named negative control, observed firing. Load-bearing legs are in-memory
  (`test_<rule>_is_load_bearing`), never on-disk disarms: the classifier denies those.
- `docs/demo3/` JSON read by code, with tests pinning it to its ruled source.

### Integration Points and traps
- The governance verify set for every plan that adds a module or a test file (D5GOV-01):
  - `tests/test_run_service_pins.py`;
  - the crash-matrix tests;
  - `tests/test_demo0_component_discovery.py`;
  - `tests/test_suite_shard_partition.py`.
- Consumption-record sweeps: no literal record or marker name, and no `with monkeypatch` binding, `sys.modules`
  rebinding, globals rebinding or importlib tricks.
- Line-length gate: run `tests/test_lint_line_length_regression.py` after ruff, and lint only the edited files.
- `.gitignore` is pinned and must never be edited. No `.py` file goes under `.planning/`.
- `tests/test_v67_outcome_record.py` stays out of the verify sets (R75-01b: its store leg reads `C:/temp/v67-run`).
- Byte-pin tests (`output_regen`) pin some test files. Check `64-WOUT-EDITS.json` before editing any existing test.

</code_context>

<specifics>
## Specific Ideas

- The case-c label must cite fields from the consumption record. It never hardcodes `RSA-V67-RISKMVP-42AA362C` or
  the RiskMVP repo or sha.
- A result resting only on synthetic records is never presented as a finding about the target (D5LABEL-02). The read
  model carries the origin on every row so that Phase 77 cannot omit it.

</specifics>

<deferred>
## Deferred Ideas

- The Markdown renderer, citation checker, limitations, redaction and determinism: Phase 77.
- Checking the fixture's measured values against the real v6.7 package, and the real-retained-set cross-check:
  Phase 78 (Q10).
- Any change to `fixture_statement` or `FIXTURE_LIMITATION`: needs a developer ruling (P1), and is not planned.

</deferred>

---

*Phase: 76-results-contract-schema-read-model-labels*
*Context gathered: 2026-12-07*
