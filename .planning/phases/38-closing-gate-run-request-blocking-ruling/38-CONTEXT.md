# Phase 38: Closing Gate -- Run Request & Blocking Ruling - Context

**Gathered:** 2026-10-11
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 38 delivers (ROADMAP § Phase 38; GATE-01, GATE-02):
1. A prepared run-authorization request and a draft CLAUDE.md § Scope amendment. Both name the target,
   every endpoint and evidence class a live run could reach, and the pre-registered live-reachable count.
   Both state that they authorize no run. The draft is not applied to CLAUDE.md.
2. A review packet that carries the Phase 37 figures unchanged and no agent conclusion, with a fidelity
   test against the source records.
3. The blocking GATE-02 checkpoint: the developer's own ruling, asked only by the orchestrator, recorded
   verbatim and committed alone, with a structural test binding any record built from it to that commit.
   If it has not been performed, the record says it has not been performed.

Fixed before this discussion and not re-opened:
- **The ruling is only a decision whether to request a new authorization** (start ruling Q4; ROADMAP).
  No run, no CLAUDE.md edit and no allowlist change follows from any answer in v5.0.
- **GATE-02 is never auto-approved and never answered or recorded by agent text**, whatever
  `workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` say. A partial
  ruling closes only the part ruled on (CLAUDE.md § Human checkpoints).
- **The gate protocol of Phases 27, 34 and 36**: a packet built by code that rules on nothing; a skeleton
  record in which every item reads NOT YET ASKED / NOT YET RULED; the orchestrator alone asks through its
  own AskUserQuestion and writes each answer verbatim; the ruling commit holds only the record (R), with
  the pre-gate freeze commit (K) before it and no tracking write between K and R; a ruling record built by
  code and bound to R.
- **Question shape** (D34-20, D27-09): every item is asked independently and offers `Not ruling now`. An
  `Other` answer is recorded verbatim and the item stays not ruled unless the item is a free-text item.
  Gate options carry no recommendation label (the Phase 34 and 36 packets contain none).
- **Record form**: JSON with a closed schema plus a rendered `.md` under `docs/demo3/`, the committed
  bytes equal to the builder's output, proven by a rebuild test.
- **Phase 37 hand-offs**: the four pinned limitations are carried unchanged; the sha256 of the two goldens
  is cited; the request states that a real acquisition must meet the `source` slot-naming rule.
- Layering is additive. Certified demo1a/demo1b code, schemas and records, the approved profile, both
  pre-registrations, the design and criteria ruling records, `.gitignore`, `pyproject.toml` and any
  `conftest.py` stay byte-unchanged. No dependency, no network-capable import, no allowlist growth.
- Two counts, never the bare word "supported". Hayes never sets or assumes an EMS value (start ruling Q5).
- CLAUDE.md § Scope governs unamended: no live run, no live acquisition, no credential use, no contact
  with or inspection of any target repository.

Out of scope: any live run or transport; applying the draft to CLAUDE.md; transmitting the W1 request;
designing concrete endpoint paths; opening the next milestone; re-sharding the suite.
</domain>

<decisions>
## Implementation Decisions

D38-01..16 come from 16 answers the developer gave at the orchestrator's own AskUserQuestion in the main
session on 2026-10-11 (15 single selections and one multi-select). Every single selection was the option
marked "(Recommended)"; the verbatim selections are in `38-DISCUSSION-LOG.md`. Rationale text restates the
option as offered; it is not the developer's own words. **None of these is a ruling on any GATE-02 item:**
every gate item is asked later, at the checkpoint. Items under "Orchestrator notes" were not asked and are
stated so they can be corrected.

### What the request asks for
- **D38-01 Two candidate runs, chosen at the gate.** The request describes two candidate runs, each with
  its pre-registered outcome:
  - **Run A, as things stand.** Expected: 21 of 21 `EMS_NOT_APPLICABLE_RULE_ABSENT`, live_reachable 0 of
    21, as in v4.1. It would exercise the new path live and evaluate no control.
  - **Run B, conditional on an EMS answer to W1.** Not requestable as a run until EMS publishes
    `not_applicable_rule`.
  The developer picks one, or neither, at GATE-02. No agent pre-decides or recommends between them.
- **D38-02 Run B's outcome is stated as unknown, with the reason.** The request states live_reachable 0 as
  pre-registered, and that the figure after an EMS answer is not known because Hayes may not assume an EMS
  value. The fixture_evaluable 16 is shown separately, labelled as resting on the test-only applicability
  seam, and is never presented as a live prediction or an upper bound.
- **D38-03 Both pre-registrations are cited, with digests.** "The pre-registered live-reachable count"
  names both records: `docs/demo3/EXPECTED_COUNTS.json` (sha256 `ae2c49c0…`) and
  `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` (sha256 `8c42d504…`), each by path and sha256 with its
  figure, with the Phase 37 observed figure beside them. A fidelity test reads all three from the source
  records.
- **D38-04 The loose live_reachable rule is tightened first, bytes unchanged.** An opening plan fixes G3 /
  CR37-W7 (`tests/demo3_fixture_run_comparison_builder.py`: any result without `EVALUATOR_NOT_INVOKED`
  counts as reached, so `APPLICABILITY_RECORD_MALFORMED` would count) RED-first and additively.
  `docs/demo3/FIXTURE_RUN_COMPARISON.json` (and its `.md`) must rebuild to identical bytes; the figure
  stays 0. If the bytes change, or an existing assertion must change, that is a developer stop. The
  request and packet are built only after this plan.

### How the target is named
- **D38-05 The v4.1 tuple, as a proposal.** The request names
  `https://github.com/oscarmackjr-twg/RiskMVP`, copied from committed records only (the CLAUDE.md v4.1
  amendment and the v4.1 consumption record), labelled a proposal the developer confirms or replaces at
  GATE-02. No agent looks up, resolves, contacts or verifies the repository.
- **D38-06 The same SHA, with its staleness stated.** The proposal keeps
  `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, the only SHA with a committed record behind it, and states
  that it was pinned on 2026-09-27 and that no agent has checked whether it is still the commit the
  developer would want. A different 40-hex SHA given at the gate is recorded verbatim and unverified.
- **D38-07 Owner approval is a fresh statement at the gate.** The request says the v4.1 approval was for
  one run, is consumed, and cannot be reused. GATE-02 asks for a new owner-approval statement in the
  developer's own words, recorded verbatim. The draft amendment carries a slot bound mechanically to that
  text; no draft contains words of approval before they are given.
- **D38-08 Full profile, all six classes.** The request proposes the same scope as v4.1 and start ruling
  Q2: the 21-control approved profile under all six evidence classes. The four supplied-artifact classes
  (controls 030, 052, 062, 075) are listed as needing an artifact the developer supplies, with the
  synthetic-placeholder limitation beside them.

### Endpoint and evidence-class enumeration
- **D38-09 Two labelled lists.**
  - **List A, built:** the GET paths the certified transport already allows
    (`src/hayes_verify/demo1b_github_transport.py`: repository, commit, recursive tree, blob, on
    `api.github.com`).
  - **List B, not built:** every further source the 21 design rows name, marked NOT BUILT and needing
    allowlist growth that v5.0 does not do.
- **D38-10 List B gives source codes; paths are not asserted.** It is derived by code from the slot
  `source` values of `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, one entry per source with the controls
  and evidence classes that read it. It states that concrete paths and methods are not yet designed.
  Nothing is written from GitHub documentation. A fidelity test ties the list to the design record.
- **D38-11 The GraphQL source is a named exception.** `GITHUB_GRAPHQL_PULL_REQUESTS` (the issue-linkage
  control) is listed in List B with a named note: it needs a method the transport refuses today
  (`ALLOWED_HTTP_METHODS` is exactly `GET`), and a future amendment would have to say so explicitly. It is
  not folded into "read-only API access". Whether to allow it is not decided in Phase 38 and is not a gate
  item.
- **D38-12 The enumeration lives inside the request record, built by code.** The run request is one JSON
  record under `docs/demo3/` with a closed schema and a rendered `.md`. Its endpoint and class sections are
  built from the design record and the transport's allowlist, and a rebuild test requires the committed
  bytes to equal the builder's output. This closes audit item F11 (no single artifact lists them).

### What GATE-02 asks
- **D38-13 The checkpoint's items.** The core decision (request a new authorization for run A, for run B,
  or for neither) and the owner-approval statement (D38-07), plus all four groups the developer selected:
  - the Scope draft's wording: adopt as drafted, adopt with edits (free text, verbatim), or not adopt now,
    as in Phase 27;
  - target and SHA confirmation: confirm the proposal or give another, verbatim and unverified;
  - W1 transmission: whether, and to whom, `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json` is sent.
    Sending is the developer's act; nothing is sent by an agent. Marked as not a precondition of the run
    decision;
  - the carried open items (D38-14), each marked as not a run precondition.
- **D38-14 Carried open items are asked one item each.** Five separate items, each offering let stand,
  overrule (free text, recorded verbatim) or `Not ruling now`:
  1. the 3600 s re-sharding threshold, exceeded by all three shards and open since Phase 34;
  2. 37-10's reuse of the code `OUTPUT_UNDER_PROTECTED_TREE` for a not-local output;
  3. 37-07's stdout test admitting the one carriage return of a final CRLF on Windows;
  4. the eight Warnings of `37-REVIEW.md` left out of the gap plan and carried as disclosed debt;
  5. the Phase 37 test file repaired at phase close (`5436f413a3`).
  A ruling covers only what its question named.
- **D38-15 The phase and milestone may close with an honest record.** As D27-02 and D27-03: once the gate
  has been reached and each answer is recorded verbatim, Phase 38 closes. Unruled items stay NOT YET RULED
  and carry forward. Declining both runs is recorded and spawns no gap plan. No run and no amendment
  follows from any answer; applying an adopted amendment belongs to a later milestone's opening.
- **D38-16 The packet shows the weaknesses that bear on a live run.** Beyond the four pinned limitations,
  the packet quotes, each from its source record and with no agent assessment:
  - G2 / CR37-W2: the entry assembles a schema-valid document over a refused acquisition run;
  - G5: `demo1a_git_reader.py` honours replace refs; only the Phase 37 launcher binds the authority blob;
  - G7 / CR37-W3: slot ids are admitted case-insensitively by the entry and matched exactly by the
    collector;
  - CR37G-W1: the entry and launcher are Windows-only (developer: carry);
  - the 11 known full-suite failures at `abbba1edb9` (the nine long-known plus two S13).
  The rest of the audit's debt list is not reproduced in the packet.

### Run mode
- **D38-17 Unattended to the gate, with the standing stops (carried from D34-21, D36-17 and D37-17; not
  re-asked).** Planning and execution run without stopping except at:
  - the GATE-02 checkpoint itself, which is blocking;
  - any change to the bytes of `FIXTURE_RUN_COMPARISON.json` under D38-04;
  - any forced change to an existing assertion;
  - any edit to a pinned or certified file;
  - any Critical review finding, which is gap-closed before close.

### Orchestrator notes (not asked; stated so they can be corrected)
- **No live entry exists for the `demo3_*` layer.** The Phase 37 entry wires only fixture providers
  (D37-12), and v5.0 added no network-capable import. Either candidate run would need build work in a
  later milestone before it could start. The request should say so plainly beside both runs.
- **The gate comes to about eleven items**: REQUEST, OWNER, TARGET, SHA, SCOPE, W1 and the five carried
  items. AskUserQuestion takes at most four questions per call and four options per question; the planner
  fixes the call grouping and pins the labels by test, as `OFFERED_OPTIONS` did.
- **The draft amendment's other clauses were not discussed**: which milestone it would apply to, its
  expiry, and who would start a run. The planner may carry the v4.1 amendment's bounds and its "Who starts
  it" clause as labelled carry-overs and leave the expiry "to be set by the developer", as Phase 27's
  draft did. The developer can change any of it through "adopt with edits".
- **Reading the transport allowlist.** A builder that imports `demo1b_github_transport` pulls a
  network-capable module into its closure. The researcher must establish a route that keeps
  `test_suite_wide_network_capable_imports_are_confined` and the D35-15 sweep green, for example reading
  the allowlist from source text or by AST. No sweep is loosened; if no additive route exists, that is a
  developer stop.
- **Cite phase records, not the audit file.** `.planning/v5.0-MILESTONE-AUDIT.md` is untracked. Each D38-16
  item has a committed source (`37-REVIEW.md`, `37-REVIEW-GAP.md`, `37-EXECUTION-RULINGS.md`,
  `37-SUITE-RUN.md`); the packet cites those.

### Claude's Discretion
- File, module, schema, record and test names; the request's record kind and constant spellings; the item
  ids and their order. Builders belong under `tests/` like `tests/demo3_w1_builder.py`, so no new
  `src/hayes_verify` module is needed; if one is added it needs a SEC-23-01 pre-registration and an
  import-closure test.
- Whether the draft amendment is one text with a run slot bound mechanically to the REQUEST ruling, or one
  text per candidate run.
- How the "draft is not applied to CLAUDE.md" check is made, provided it is a named test with a negative
  control and survives unrelated append-only edits to CLAUDE.md.
- How new test time is placed across the three shards in `tests/suite_shards.json`.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — GATE-01, GATE-02; § Future Requirements (a second run, allowlist growth);
  the out-of-scope table
- `.planning/ROADMAP.md` — § Phase 38 (goal, the human-checkpoint paragraph, SC1-3)
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q4 (gate plus run request, no run), Q5 (W1), and the
  orchestrator's scope reading under Q9
- `./CLAUDE.md` — the threat-model rule; § Human checkpoints; Environment invariants; § Scope; § Scope
  amendment — v4.1 (the target tuple, bounds and "Who starts it" clause the proposal copies); § Never
  re-open a genuinely-performed checkpoint

### Gate pattern sources (copy the pattern, never edit)
- `.planning/phases/27-certification-the-closing-review-gate/27-CONTEXT.md` — D27-01..09, the closing-gate
  decisions this phase mirrors
- `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` — § AUTHZ and § SCOPE
  (agent-draft wording, "AGENT DRAFT -- NOT ADOPTED", the three adoption options), § TARGET, § SHA, § OWNER
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` — a performed
  closing-gate record (never re-rule)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-PACKET.md`
  and `34-CHECKPOINT-DESIGN-GATE.md` — the v5.0 packet-by-code and record shape; "How the questions are
  asked"
- `.planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md` and
  `36-CHECKPOINT-CRITERIA-GATE.md` — the 25-item, multi-call checkpoint (never re-rule)
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md` — § Prediction
  and § Command, how a run's expected outcome was stated before the v4.1 run
- `tests/demo3_design_gate.py`, `tests/demo3_criteria_gate.py`, `tests/demo3_ruling_builder.py`,
  `tests/test_demo3_design_gate.py`, `tests/test_demo3_design_ruling_record.py`,
  `tests/test_demo3_criteria_ruling_record.py`, `tests/test_demo3_pregate_refusals.py` — gate, ruling
  record bound to R, and pre-gate refusal tests
- `tests/demo3_w1_builder.py`, `tests/test_demo3_w1_request.py` — a request record built by code, marked
  not transmitted

### Records this phase reads (all byte-unchanged)
- `docs/demo3/FIXTURE_RUN_COMPARISON.json` / `.md` / `.schema.json` — the figures the packet carries: four
  count pairs, `differ_marks`, the four limitations, the mismatch run, the input digests, the commands
- `docs/demo3/EXPECTED_COUNTS.json`, `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` — the two
  pre-registrations (D38-03)
- `docs/demo3/FIXTURE_RUN_PACKAGE.json` (sha256 `94826fc0…fe2a3`),
  `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json` (sha256 `a11b01b2…63bf`) — the goldens cited by digest
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` — slot `source` and `evidence_class` values (List B), the
  defined terms `fixture_evaluable` and `live_reachable`
- `docs/demo3/DESIGN_RULING_RECORD.json`, `docs/demo3/CRITERIA_RULING_RECORD.json` — the rulings the figures
  rest on
- `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json` / `.md` — the untransmitted W1 request (the W1 gate item)
- `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` — every new field cap must cite it by a named test (D34-03)
- `src/hayes_verify/demo1b_github_transport.py` — `ALLOWED_HTTP_METHODS` and the path allowlist (List A);
  certified, never edited
- `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/` and `docs/demo1b/` — the v4.1 run and acceptance
  records behind the proposed target tuple; digest-pinned, read only

### Phase 37 hand-offs and the items the packet quotes
- `.planning/phases/37-fixture-end-to-end-package/37-CONTEXT.md` — D37-13, D37-16 and § Deferred ("Carried
  to Phase 38")
- `.planning/phases/37-fixture-end-to-end-package/37-REVIEW.md` — CR37-W2, CR37-W3, CR37-W7 and the eight
  carried Warnings
- `.planning/phases/37-fixture-end-to-end-package/37-REVIEW-GAP.md` — CR37G-W1, CR37G-W2
- `.planning/phases/37-fixture-end-to-end-package/37-EXECUTION-RULINGS.md` — E4 and § "Orchestrator
  decisions made without a developer instruction" (the four D38-14 items)
- `.planning/phases/37-fixture-end-to-end-package/37-SUITE-RUN.md` — the 11 known failures
- `.planning/phases/37-fixture-end-to-end-package/37-VERIFICATION.md` — the 15 disclosures
- `.planning/v5.0-MILESTONE-AUDIT.md` — untracked; § "Ready for Phase 38" (the three items this discussion
  settled), G2, G3, G5, G7, F11. Read for orientation; cite the phase records above instead

### Research
- `.planning/research/v5.0/SUMMARY.md` — the forks routed to GATE-02; Fork 6 (transport and network)
- `.planning/research/v5.0/PITFALLS.md` — fixtures shaped to fit; replay and pointer pitfalls

### Pins this phase must not break
- `tests/test_demo3_fixture_run_comparison.py` and the goldens tests — the D38-04 fix must leave the
  committed record's bytes unchanged
- `tests/test_demo3_seam_isolation.py`, `tests/test_demo2_layer_confinement.py`,
  `tests/test_demo3_w1_reach.py`, `tests/test_demo3_layer_hygiene.py`, `tests/test_demo3_module_surface.py`
- `tests/suite_shards.json` and its partition test; the line-length carve-out pin; the credential sweep;
  `test_suite_wide_network_capable_imports_are_confined`; the SEC-23-01 outside-glob tripwire; the v4.1
  consumption-record sweep (no `with ... as monkeypatch:` in any test file)
- `tests/test_aa4_run_record_sink.py` (`evidence/` digest-pinned); `tests/test_demo1a_reconciliation.py`
  (`.gitignore`)
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`
</canonical_refs>

<code_context>
## Existing Code Insights

Measured 2026-10-11 at HEAD `bf7050f8b6`.

### Reusable Assets
- `tests/demo3_fixture_run_comparison_builder.py` — builds the comparison record; lines 172-175 hold the
  `invoked` rule D38-04 tightens.
- `tests/demo3_design_gate.py`, `tests/demo3_criteria_gate.py`, `tests/demo3_ruling_builder.py` — the
  packet, skeleton record and ruling-record builders of the two earlier v5.0 gates.
- `tests/demo3_w1_builder.py` — a `docs/demo3/` request record with a closed schema and a const
  not-transmitted statement; the nearest analog for the run request.
- `tests/demo3_schema_checks.py` — closed-schema and cap helpers.
- `src/hayes_verify/demo1a_checkpoint_ancestry.py`, `src/hayes_verify/demo1a_profile_ancestry.py` — the
  K-before-R ancestry machinery (the guard denies `git merge-base`; ancestry is checked with
  `git rev-list HEAD | grep -cx <K>`).

### Established Patterns
- Records, schemas and packets are built by code; a committed file must equal its builder's output. A `.md`
  view comes from one renderer with a view check.
- Every check has a driving test and a load-bearing disarm and restore leg. A moved module or an
  ImportError is not a RED. Schema-weakening REDs are done in memory (R36-E7).
- Every `mitigate` threat row names its enforcing test or command; a human checkpoint is a valid mitigation
  only when performed by the human.
- Tracking is written by hand: the guard denies the `state.*` and `roadmap.*` helpers. Long pytest runs go
  to the background, pass/fail is read from pytest's own summary line, the full suite runs as three serial
  shards, and no `--basetemp` sits inside the repository.

### Measured facts the request will carry
- Slot sources in the design record: `GITHUB_REST_BRANCH_PROTECTION` (4 slots),
  `GITHUB_REST_REPOSITORY_METADATA` (3), `GITHUB_REST_VULNERABILITY_ALERTS` (2), and one each of
  `GITHUB_REST_RULESETS`, `GITHUB_REST_COMMUNITY_PROFILE`, `GITHUB_REST_DEPENDENCY_GRAPH_SBOM`,
  `GITHUB_REST_ENVIRONMENTS`, `GITHUB_REST_LICENSE` and `GITHUB_GRAPHQL_PULL_REQUESTS`;
  `REPOSITORY_BLOB_AT_PINNED_SHA` (5); `SUPPLIED_DIGEST_BOUND_ARTIFACT` (4, one per supplied class, shape
  basis `NO_REAL_EXEMPLAR`).
- Evidence classes across the 21 rows: repository 15, platform 2, service 1, organizational 1,
  application 1, EMS 1.
- Comparison record: fixture_evaluable 16 observed against 0 (Phase 34, DIFFER) and 16 (post-criteria,
  AGREE); live_reachable 0 observed against 0 and 0; `differ_marks` 18 against Phase 34 and 0 against
  post-criteria; limitation codes `REAL_REPLY_SHAPES_UNVERIFIED_079_013`,
  `SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075`, `FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM`,
  `CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042`.
- The planner and executor must re-measure these from the committed records; they are given here as the
  orchestrator's pre-registration, not as targets.

### Integration Points
- New: the run request record with its schema and `.md`, the draft Scope amendment, the review packet, the
  skeleton checkpoint record, the ruling record bound to R, and `tests/test_demo3_*` modules assigned in
  `tests/suite_shards.json`. One edit to an existing tests-side builder (D38-04).
- After the gate: REQUIREMENTS GATE-01 and GATE-02 ticked by hand with derivations before the verifier;
  the milestone close follows by hand, as in v2.1 to v4.1.
</code_context>

<specifics>
## Specific Ideas

- The packet opens as the earlier packets do: prepared by an agent, it rules on nothing. It lists what is
  already ruled and not asked again (start rulings Q1-Q10, DESIGN-03 at R `01bd6f1720`, D36-01 at R
  `268fca792c`, the v4.1 consumption).
- Run A and run B are set side by side with the same fields, so neither reads as the default.
- Every figure in the packet is copied by code from its source record and compared by the fidelity test;
  no figure is typed by hand.
- The draft amendment carries the heading "AGENT DRAFT -- NOT ADOPTED", as Phase 27's did.
</specifics>

<deferred>
## Deferred Ideas

- **Concrete endpoint paths and methods** for the List B sources, and the transport allowlist growth they
  need — a later milestone, with a run (REQUIREMENTS § Future Requirements).
- **Whether a future run may use the GraphQL read (POST)** — flagged in the request (D38-11); decided when
  an amendment is drafted for a run that would use it.
- **A live entry for the `demo3_*` layer** — needed by either candidate run; a later milestone.
- **The unenforced cross-phase guarantees not shown in the packet** (G4 the hand-kept test-only list, G6
  the hard-coded DESIGN-03 fork values, I2, I4, F10, F12) stay disclosed debt in the audit.
- **Fixing G2, G5 and G7** — shown to the developer in the packet (D38-16), not fixed in Phase 38.
- **Applying an adopted amendment to CLAUDE.md** — the next milestone's opening, append-only.
</deferred>

---

*Phase: 38-closing-gate-run-request-blocking-ruling*
*Context gathered: 2026-10-11*
