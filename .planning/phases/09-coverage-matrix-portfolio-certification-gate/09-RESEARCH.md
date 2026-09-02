# Phase 9: Coverage Matrix & Portfolio Certification Gate - Research

**Researched:** 2026-09-02
**Domain:** Governance/verification layer over a read-only Python portfolio-federation codebase
(pure-module + JSON-Schema + pytest-gate pattern, no live I/O)
**Confidence:** HIGH — every claim below is either read directly from shipped source (`[VERIFIED:
codebase]`) or cited from `.planning/` governance records (`[CITED: <path>]`). No package
installation occurs in this phase, so the Package Legitimacy Gate is not applicable (see note under
§ Package Legitimacy Audit).

<user_constraints>
## User Constraints (from CONTEXT.md)

**Source:** `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md`,
gathered 2026-09-02. All sixteen decisions below are **locked** — this research does not evaluate,
re-open, or propose alternatives to any of them.

### Locked Decisions

**The coverage matrix (CERT-01)**

- **D9-01: A cell measures the envelope dimensions the layer already reads — nothing recomputed.**
  Each cell is derived from the shipped portfolio envelope: `identity` (the five kinds × the three
  presence states `DECLARED` / `DECLARED_NULL` / `NOT_DECLARED`), citations resolved vs pinned,
  `stream_recorded_state` entries present vs absent, `anchor_status`, and `read_state`. The matrix
  transcribes what Phases 7–8 already prove byte-faithful; it re-derives nothing. Reporting
  coverage of each stream's own governance content, or v2.0 requirement coverage per stream, was
  rejected (result adjudication / duplicates REQUIREMENTS.md's own traceability table).

- **D9-02: Anti-fusion is stream-indexed cells plus a matrix-layer provenance and
  vocabulary-disjointness gate.** Every cell is keyed by `stream_id` and carries its own
  `declared_by` provenance. A gate asserts that no cell's value derives from more than one stream,
  and that the three streams' vocabularies stay disjoint *inside the matrix*. This is D8-06's
  provenance binding and D8-08's COLLAPSED vocabulary-disjointness assertion re-applied one layer
  up. Rendering from the 3-tuple at report time with no persisted aggregate was rejected (a report
  with no persisted shape gives Phase 9's own gates nothing to assert over). Schema enforcement
  alone was rejected (a schema constrains shape, not derivation).

- **D9-03: The matrix carries no portfolio-level row or column at all.** Three stream-indexed
  columns and nothing that spans them. Criterion 1's "asserts no portfolio-level PASS" becomes
  trivially checkable: there is no portfolio-level anything in the matrix to inspect. Any set-level
  statement lives exclusively in CERT-02's gate object. A counts-only summary and a summary naming
  the gate outcome were both rejected.

- **D9-04: The matrix ships as a pure module plus its own JSON Schema.** A new pure module —
  transitive import closure exactly `{__future__, typing}`, held by `assert_pure` **imported
  verbatim** from `tests/test_aa4_launcher_purity.py` — takes the three envelopes as plain arguments
  and returns a matrix dict, validated by a new `schemas/portfolio_coverage_matrix.schema.json` with
  `additionalProperties: false` at the root. Adding a `coverage` block to the existing envelope
  schema (bumping to 1.2.0), and a written-document-only approach, were both rejected.

**The no-PASS prohibition made executable (CERT-01)**

- **D9-05: Two legs — a positive vocabulary pin and an absence sweep — because they fail
  differently.** Positive: the matrix schema pins each cell's permitted values by measured equality
  (`enum` sets asserted with `==`, never `in`/containment). Absence: a token/AST gate sweeps the
  Phase 9 surface for portfolio-verdict vocabulary (`PASS`, `FAIL`, `APPROVED`, `CERTIFIED`, and the
  assembled ruling markers 07-10 already pins), carrying a mandatory non-vacuity control. Schema
  pin alone and absence alone were each rejected as insufficient on their own.

- **D9-06: The certification gate's outcome vocabulary is refusal-only — no affirmative value
  exists.** The enum is of the shape `{BLOCKED, RECOMMENDATION_PREPARED}`. Even with all three
  streams RESOLVED, the best value the gate can hold is "a recommendation is prepared; no ruling has
  been performed." A PASS-capable outcome guarded by a non-null human-ruling field was rejected —
  that object is the exact subject of D4-15's scope judgement, terminally declined at Phase 6's
  GATE-02 on 2026-08-31. A three-valued `BLOCKED / INCOMPLETE / READY_FOR_RULING` enum was also
  rejected. **Note:** the three refusal *conditions* are still distinguished (D9-08 is
  self-referential here — see D9-10); it is the outcome enum that stays two-valued.

- **D9-07: The no-verdict sweep covers code, schema, and matrix keys/labels — never transcribed
  values.** RB6G18's own record says `result: PASS` and `status: CERTIFIED`, carried verbatim under
  D7-11. Transcribed cell values are out of scope by construction, because they are already
  protected by three shipped mechanisms (stream-indexed with `declared_by`, provenance-bound,
  byte-comparable by IDENT-01's independent re-read). Sweeping values with a measured exemption map,
  and sweeping everything with no exemptions, were both rejected.

- **D9-08: The absence gate's non-vacuity offender is built in-test from fragments assembled at
  call time.** The control concatenates module-level fragments into a verdict-bearing source string
  at call time and asserts the sweep fires on it — T-7-18's shipped answer to the gate-sweeps-its-
  own-file problem. A `tmp_path` scratch copy was rejected (`pyproject.toml` pins a fixed
  `--basetemp`, so concurrent pytest runs collide). Neutralise-and-restore in place was rejected
  (mutates a tracked path in the protected worktree, T-1-11).

**Fail-closed behaviour with a permanently-blocked stream (CERT-02)**

- **D9-09: The permanently-blocked arm is accepted and disclosed in writing, with a
  turns-red-on-change control.** Three parts: (1) a written ruling in the module's own docstring
  naming the non-blocked arm as fixture-only and stating why; (2) a non-vacuity test proving the
  fixture arm is capable of firing; (3) a test asserting AA4's recorded state is `BLOCKED` today, so
  the day that changes, the gate turns red. Follows 08-06's shipped and verified shape exactly.
  Narrowing the gate's blocked condition to "unreadable" only (making the non-blocked arm live) was
  rejected — CERT-02's own words are "incomplete, unreadable, **or blocked**."

- **D9-10: One reason code per CERT-02 condition, each with its own dedicated driving test.** Three
  distinct codes for incomplete, unreadable, and blocked. A single refusal code with a detail field
  naming the offending streams was rejected (the three conditions would differ only by a payload
  value). No differentiation at all was rejected.

- **D9-11: Distinctness is proven by its own module, its own reason namespace, and a bidirectional
  disjointness test.** A test asserts disjointness in both directions: no certification code appears
  in any stream's `PRIMARY_REASON_PRECEDENCE`, and no stream code can be a certification outcome —
  extending `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_
  across_streams` to a fourth vocabulary. Purity-as-distinctness alone, and separate-schema-alone,
  were both rejected as insufficient.

- **D9-12: Certification codes carry a non-`PORT_` prefix, with Phase 9 owning its own coverage
  assertion.** Follows `stream_identity_authority.py`'s shipped precedent verbatim (its four
  `CLAIM_*` constants are deliberately un-prefixed). Phase 9 owns a coverage assertion over its own
  namespace: every certification code needs a dedicated driving test, and a code named only under a
  negated assert counts as `negative_only`, never covered. Prefer reusing
  `tests/aa4_suite_coverage_analyser.py` parameterised on prefix if clean; otherwise copy-and-scope
  per 06-CONTEXT's convention. **Do not widen the shipped `PORT_` gate** to cover a non-adapter
  module. Spelling the codes in whichever stream's namespace caused the refusal was rejected.

**The certification record and the ruling checkpoint (CERT-03)**

- **D9-13: The record is v1.0's shipped `RULING NOT PERFORMED` form, copied and scoped to Phase 9.**
  A markdown record carrying the literal `RULING NOT PERFORMED` marker under its own distinct
  heading, policed by a four-state gate copied and scoped from
  `tests/test_d8_closure_checkpoint_d4_15.py`: a verbatim developer response, `RULING NOT PERFORMED`
  with a reason, `PARTIAL RULING`, or an explicit `DEFECT` for a record carrying neither. D3-29 made
  that check continuous. **Carry Phase 4's CR-06 loop-skip fix.** A JSON record with a `ruling`
  field, and a prose-plus-machine-mirror approach, were both rejected.

- **D9-14: Phase 9 presents a real blocking human checkpoint.** A task carrying
  `type="checkpoint:human-verify" gate="blocking"` with `autonomous: false` in the plan frontmatter,
  presenting a prepared, non-binding recommendation in `06-SIGNOFF-RECOMMENDATION.md`'s form: a
  `RECOMMENDATION ONLY` header, facts re-measured rather than restated, and proposed replacement
  text the developer may adopt, amend, or decline. Whatever the developer says — including "Decline
  to rule now" — is recorded verbatim, with nothing inferred and no ruling authored. Shipping
  `RULING NOT PERFORMED` from the start with no checkpoint task was rejected, as was a checkpoint
  made conditional on the gate not refusing.

- **D9-15: Criterion 4 is proven by three legs that fail differently.** Capability leg — the
  certification module is pure, closure exactly `{__future__, typing}` under `assert_pure`, and no
  writer exists anywhere in the Phase 9 surface (`aa4_run_record_sink.py` remains the layer's only
  sink; Phase 9 does not touch it). Anti-fabrication leg — 07-10's token gate over the certification
  record, with D9-08's mandatory non-vacuity control. Four-state record gate — D9-13's copy.
  Capability alone, and the four-state gate alone, were each rejected as insufficient on their own.

- **D9-16: One new, strictly-scoped question; D4-15, D5-13 and D7-02 stay closed and are named as
  closed.** The checkpoint asks only about portfolio certification. The recommendation document
  names all three prior judgements as terminally declined under D3-29/D4-15 completion semantics
  and does not re-present, re-rule, or re-open any of them — `CLAUDE.md` § Never re-open a
  genuinely-performed checkpoint is binding here. It also records why D4-15 is not re-raised even
  though Phase 9 builds an aggregate: D9-06 makes the gate refusal-only, so Phase 9 builds no
  PASS-capable aggregation and D4-15's subject does not recur.

### Claude's Discretion

The user selected the recommended option in all sixteen questions across all four discussed areas;
no decision was left to Claude's judgement. Downstream agents retain normal latitude on
implementation shape — module and file names, the matrix's key structure, the exact spelling of the
two outcome enum members and the three refusal codes, test function names, and plan/wave
decomposition — subject to the constraints in CONTEXT.md's `<code_context>`, notably the D5-16
name-marker collision rule, the no-`conftest.py` convention, the credential-sweep rule about
synthetic controls, and D9-12's coverage requirement that every certification code have a dedicated
driving test.

Three questions were raised during discussion and deliberately left as planner-level calls (this
research answers all three with evidence in § Open Questions B.1–B.3 below, but the final choice
and its recording remain the planner's / plan-author's responsibility, not a locked decision):

1. What "incomplete" means precisely, given D7-12/D7-13 forbids judging a stream's own record.
2. Whether the certification gate raises or classifies under D-05 for a malformed envelope.
3. Whether the matrix pins envelope `schema_version` `1.1.0` and fails closed on drift (carried
   forward unresolved from 08-CONTEXT).

### Deferred Ideas (OUT OF SCOPE)

- **Phase 7's three post-review Warnings** (`07-VERIFICATION.md:160-164`) — still recorded Phase 7
  debt, not folded into Phase 9: (1) fail-open citation classification shared by the Ruby and CPP3
  adapters when `resolution_state` is unrecognised or missing; (2) case-sensitive string-equality
  hash comparison in the Ruby adapter; (3) the manifest's per-citation `object_type` cross-checked
  only by a pytest fixture rather than by the running composition root.
- **08-REVIEW.md's four Info-level findings (IN-01..04)** — correctly left out of Phase 8's fix
  scope and not adopted here.
- **Creating local anchor tags for the Ruby and C++ commits** — D7-02's prepared recommendation,
  presented at 07-10's blocking checkpoint on 2026-09-02 and **declined** ("Decline to rule now").
  Terminal, not pending. Phase 9 does not re-present, re-rule, or re-open it.
- **D4-15 (the write capability and the PASS-capable aggregation) and D5-13 (reason-vocabulary
  completeness)** — both re-presented at Phase 6's GATE-02 on 2026-08-31 and separately declined.
  Terminal. D9-16 names them as closed in Phase 9's recommendation document and does not
  re-present them.
- **A counts-only summary row on the coverage matrix** — considered under D9-03 and rejected, but a
  defensible shape if a future consumer genuinely needs set-level counts. Would need its own
  policing gate (integers and stream-id lists only; no verdict vocabulary, no boolean, no ratio).
- **Sweeping transcribed values for verdict vocabulary with a measured exemption map** — considered
  under D9-07 and rejected as strictly stronger but higher-maintenance.
- **The milestone-level discharge of anchors PORT-01..04** — belongs to `/gsd:complete-milestone`,
  not to a phase plan.
- **D9-01..03, the one-run request package** (note the id collision with this phase's own decision
  numbering — these are the milestone-level `.planning/REQUIREMENTS.md` § Future Requirements
  items, not Phase 9's discussion decisions above) — still deferred behind v2.0.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CERT-01 | A technical coverage matrix reports per-stream coverage without asserting a portfolio-level PASS | § Architecture Patterns (Pattern 1, matrix module shape), § Code Examples (measured-equality enum pin, assembled-fragment absence sweep), § Don't Hand-Roll (vocabulary-disjointness extension), § Threat-Model Raw Material T-9-a/T-9-b/T-9-c |
| CERT-02 | The portfolio certification gate is distinct from every stream's own gate and fails closed when any stream is incomplete, unreadable, or blocked | § Open Questions B.1 (precise "incomplete" definition, with a live non-vacuous test target), B.2 (classify-never-raise for malformed envelopes, CR-03 precedent), § Common Pitfalls Pitfall 1 (the correct `PORT_` gate to copy-and-scope for D9-12), § Threat-Model Raw Material T-9-d/T-9-h/T-9-j |
| CERT-03 | Portfolio certification is a human ruling; the layer prepares a recommendation and never records one; where no ruling has been given, the record says so | § Architecture Patterns (checkpoint flow in the System Architecture Diagram), § Don't Hand-Roll (four-state gate + CR-06 fix), § Common Pitfalls Pitfall 3 (loop-skip) and Pitfall 4 (turns-red-on-change control), § Code Examples (assembled ruling-marker detector), § Threat-Model Raw Material T-9-e/T-9-f/T-9-g |
</phase_requirements>

## Summary

Phase 9 adds two new pure Python modules, at least one new JSON Schema, a family of pytest gates,
one markdown certification record, and one blocking human checkpoint — all consuming the
already-shipped Phase 7/8 surface (`stream_portfolio_reader.read_all_streams`,
`stream_identity_authority.evaluate_claim`/`derive_authority_stream`, the three adapters'
`PRIMARY_REASON_PRECEDENCE`, and `stream_portfolio_envelope.schema.json` v1.1.0). Nothing in Phase
9 re-derives, re-runs, or writes into any stream's record; the matrix module and the certification
module both take the 3-tuple `read_all_streams()` already returns as plain arguments.

The single most important structural fact this research surfaces: **there are two different,
non-interchangeable coverage/namespace gates already in the tree**, and CONTEXT.md's canonical
references conflate them. `tests/aa4_suite_coverage_analyser.py` (imported by
`tests/test_aa4_suite_coverage.py`) is scoped to the four **v1.0 AA4** modules'
`LAUNCH_`/`RUNTIME_`/`EVIDENCE_`/`ORCH_` vocabularies via its own `MODULE_REASON_PREFIXES` dict —
it has **no `PORT_` awareness at all**. The actual `PORT_`-scoped coverage-and-namespace gate that
D9-12 must not widen lives in `tests/test_stream_phase_governance.py`
(`_declared_port_codes`/`_PortCodePolarityVisitor`/`test_every_declared_port_reason_code_is_driven_
by_a_positive_assertion`/`test_no_adapter_declares_another_streams_reason_code`), scoped to
`tests/test_stream_*.py`. This is the one the planner must copy-and-scope, not the suite-wide
analyser CONTEXT.md's canonical-references section names alongside it.

Every other CONTEXT.md canonical reference was verified accurate: `assert_pure`'s exact import
path, the four `CLAIM_*` constants and D-05 classification stance, the envelope schema's twelve
required properties and five-identity-kind `$defs` block, the three adapters'
`PRIMARY_REASON_PRECEDENCE` tuples (28 codes total: 6 AA4 + 12 Ruby + 10 CPP3), the D5-16 eleven
name markers and two fixture-directory prefixes, the four-state checkpoint gate's exact structure
including the CR-06 loop-skip fix, and 06-SIGNOFF-RECOMMENDATION.md's six-section shape.

**Primary recommendation:** Build the matrix module and the certification gate as two independent
pure modules (closure exactly `{__future__, typing}`, both `assert_pure`-subset AND exact-set
pinned per WR-03's precedent), each with its own JSON Schema and its own non-`PORT_` reason
namespace copy-and-scoped from `tests/test_stream_phase_governance.py`'s existing `PORT_` gate
shape (not from `aa4_suite_coverage_analyser.py`, which is architecturally unrelated). Define
"incomplete" as a `read_state`/`stream_recorded_state`-derived, non-adjudicating structural
condition (see § B.1). Classify — never raise — a malformed envelope at the certification gate,
following `stream_identity_authority`'s CR-03-corrected precedent exactly. Pin `schema_version ==
"1.1.0"` by measured equality at the matrix module's own boundary, mirroring the adapters'
duplicate-then-cross-check `SCHEMA_VERSION` constant discipline, with a dedicated drift test.

## Architectural Responsibility Map

This is a single-tier, offline Python governance library — there is no browser, SSR, API-server, or
database tier. The relevant "tiers" are this codebase's own established layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Reading the three stream envelopes | Composition root (`stream_portfolio_reader.read_all_streams`) | — | Already shipped (Phase 7); Phase 9 consumes its 3-tuple return, never calls git or the manifest itself |
| Deriving per-stream coverage cells | New pure module (matrix) | JSON Schema (`portfolio_coverage_matrix.schema.json`) | D9-04: pure decision module + schema is this codebase's established shape (D7-09/D8-13) |
| Anti-fusion / vocabulary-disjointness assertion | pytest gate (test-tier) | Matrix module's own provenance field (`declared_by` per cell) | D9-02: gate enforces at test time; the module only carries the provenance data the gate reads |
| Portfolio certification decision | New pure module (certification gate) | JSON Schema (its own, separate from the matrix's) | D9-06/D9-11: distinct module, distinct schema, distinct reason namespace — CERT-02's word "distinct" is architectural, not cosmetic |
| Authority-substitution check inside the certification gate | `stream_identity_authority.evaluate_claim` (already shipped) | — | D8-10: Phase 9 consumes the predicate, never reimplements it |
| Human ruling capture | Markdown record + `checkpoint:human-verify` task (plan-tier, not code-tier) | Four-state pytest gate copied from `test_d8_closure_checkpoint_d4_15.py` | D9-13/D9-14: the record is a governance artifact; the gate is the only code-tier thing that inspects it |
| Anti-fabrication (no ruling written by an agent) | pytest gate (test-tier), assembled-fragment detector | Module capability leg (`assert_pure`, no writer anywhere in Phase 9 surface) | D9-15: three legs, none of them the module's runtime behavior itself, since the module never runs live |

## Standard Stack

This phase adds **no new third-party dependency**. It is pure-stdlib Python (`__future__`,
`typing`) plus the existing `jsonschema` test dependency already used to validate
`stream_portfolio_envelope.schema.json` (`[VERIFIED: codebase]` — no `import jsonschema` appears in
`src/hayes_verify/`; schema validation happens only in `tests/test_stream_portfolio_envelope_schema.
py` and its siblings). No `pip install` / `npm install` step exists for this phase.

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`__future__`, `typing`) | 3.x (repo-pinned via `.venv`) | The only imports Phase 9's two new pure modules may carry | D9-04/D9-15 require closure exactly `{__future__, typing}`, held by the same `assert_pure` every prior pure module in this repo uses |
| `pytest` | repo-pinned (see `pyproject.toml`) | Test runner for all new gates | Already the only test runner in this repository; no alternative considered |
| `jsonschema` (via `pyproject.toml`, test-only) | repo-pinned | Validates the two new schemas | Already used by every prior schema (`stream_portfolio_envelope.schema.json`, `aa4_governed_result.schema.json`, etc.) |

### Supporting

None. No new supporting library is warranted — the entire phase is pure data transformation over
already-validated dicts, plus AST-based test-tier gates that reuse patterns already proven in this
tree (`ast` stdlib module only).

### Alternatives Considered

Not applicable — CONTEXT.md's sixteen locked decisions already settled shape (pure module + own
schema, D9-04; own reason namespace, D9-12), and no external library exists in this ecosystem for
"produce a governed, fail-closed portfolio certification refusal enum" — this is bespoke governance
logic, not a general-purpose problem with an ecosystem-standard library.

**Installation:** none required.

**Version verification:** not applicable — no package is installed by this phase.

## Package Legitimacy Audit

**Not applicable.** Phase 9 installs no external package (no `pip install`, no `npm install`, no new
entry in `pyproject.toml`'s dependency list). `CLAUDE.md`'s D-01 pin (`git diff --quiet --
pyproject.toml src/hayes_verify/contracts.py` exits 0) must continue to hold after this phase, which
this fact makes trivial to verify: no task in this phase should touch either file. The
slopcheck/registry-verification protocol is skipped per its own "no external packages" exemption.

## Architecture Patterns

### System Architecture Diagram

```
schemas/stream_manifest.json ─┐
                               ▼
              stream_portfolio_reader.read_all_streams()
                (Phase 7, already shipped — impure composition root)
                               │
                 returns a 3-tuple, STREAM_IDS order
                 (aa4_envelope, ruby_envelope, cpp3_envelope)
                               │
              ┌────────────────┴────────────────┐
              ▼                                  ▼
   NEW: coverage matrix module          NEW: certification gate module
   (pure; takes 3 envelopes as args)    (pure; takes 3 envelopes as args)
   D9-01: derives cells from            D9-06: refusal-only enum
     identity / citations /               {BLOCKED, RECOMMENDATION_PREPARED}
     stream_recorded_state /             D9-09: consults AA4's own
     anchor_status / read_state            recorded BLOCKED state
     — nothing recomputed               D9-10: one reason code per
   D9-02: stream-indexed cells,           refusal condition (incomplete /
     each carrying declared_by            unreadable / blocked)
   D9-03: NO portfolio-level row        D9-11: may internally call
     or column at all                     stream_identity_authority.
              │                            evaluate_claim (already shipped,
              ▼                            Phase 8) — never reimplements it
   validated by NEW                                │
   schemas/portfolio_coverage_                     ▼
   matrix.schema.json                    validated by NEW
   (additionalProperties: false          schemas/portfolio_certification_
    at root; enum sets pinned            gate.schema.json (or similar name)
    by == equality, D9-05)               (its own refusal-only enum,
                                          D9-06/D9-11)
              │                                    │
              └────────────────┬───────────────────┘
                                ▼
              CERT-03: prepared, non-binding recommendation
              document, 06-SIGNOFF-RECOMMENDATION.md's form
              (RECOMMENDATION ONLY header, re-measured facts,
               proposed replacement text, "what I did not do")
                                │
                                ▼
              checkpoint:human-verify task, gate="blocking",
              autonomous: false (D9-14)
                                │
                    ┌───────────┴────────────┐
                    ▼                         ▼
        developer responds verbatim   developer declines
        ("DEVELOPER RESPONSE          ("RULING NOT PERFORMED"
         (VERBATIM):" + text)          + reason)
                    │                         │
                    └───────────┬─────────────┘
                                 ▼
              markdown certification record, policed by the
              four-state gate (RULED / NOT PERFORMED / PARTIAL /
              DEFECT), copied-and-scoped from
              tests/test_d8_closure_checkpoint_d4_15.py (D9-13)
```

A reader can trace the primary use case (three envelopes in, a coverage report and a refusal-only
certification outcome out, ending at a human-or-nothing ruling) end to end by following the arrows
above.

### Recommended Project Structure

```
src/hayes_verify/
├── portfolio_coverage_matrix.py       # NEW — D9-01..D9-04, pure
├── portfolio_certification_gate.py    # NEW — D9-06..D9-12, pure
schemas/
├── portfolio_coverage_matrix.schema.json      # NEW
├── portfolio_certification_gate.schema.json   # NEW (name is planner's discretion, D-non-locked)
tests/
├── test_portfolio_coverage_matrix.py           # NEW — D9-01..D9-05 gates
├── test_portfolio_certification_gate.py        # NEW — D9-06..D9-12 gates
├── test_portfolio_coverage_matrix_purity.py    # or fold into the above — assert_pure + exact-set pin
├── test_portfolio_certification_gate_purity.py # ditto
├── test_portfolio_certification_record.py      # NEW — D9-13/D9-15's four-state + anti-fabrication gates
.planning/phases/09-coverage-matrix-portfolio-certification-gate/
├── 09-CERTIFICATION-RECOMMENDATION.md  # NEW — D9-14's prepared, non-binding recommendation
```

Module/file names above are illustrative — CONTEXT.md's `<decisions>` § Claude's Discretion
explicitly leaves module and file names, matrix key structure, enum member spellings, and test
function names to the planner. Do **not** name any file with an `aa4_` prefix or any of the eleven
D5-16 markers (§ Common Pitfalls / § Threat-Model Raw Material T-9-i below) or the two
fixture-directory prefixes — those are the collision surface, not a naming suggestion.

### Pattern 1: Pure module consuming plain-dict arguments (D7-09/D8-13's shape)

**What:** A module whose public functions take already-built dicts/tuples as arguments and return a
plain dict or a typed `NamedTuple` — no `Protocol` seam is declared when none is needed (only
`stream_portfolio_reader` needs a seam, because it alone touches git/disk).

**When to use:** Any Phase 9 module — both new modules take the 3-tuple from `read_all_streams()`
as arguments; neither reads the manifest, neither imports the provider or the adapters' impure
paths.

**Example (the exact shipped precedent, verbatim):**
```python
# Source: src/hayes_verify/stream_identity_authority.py:117-190 [VERIFIED: codebase]
def derive_authority_stream(envelope: dict) -> str | None:
    if not isinstance(envelope, dict):
        return None
    signal_one = envelope.get("stream_id")
    if signal_one not in STREAM_IDS:
        return None
    ...
    return signal_one
```
Note the untrusted-input handling at the top: `envelope` may be anything, and the function returns
`None` (never raises) for a non-dict. This is the CR-03-corrected shape — see § B.2 below.

### Pattern 2: Duplicate-then-cross-check for shared constants

**What:** A constant that logically belongs to another module (e.g. `STREAM_IDS`,
`REASON_PREFIX_BY_STREAM`) is re-declared locally in a pure module that cannot import the owning
module (doing so would break its import-closure pin), with a dedicated test cross-checking the two
copies agree.

**When to use:** Both new Phase 9 modules will likely need `STREAM_IDS` and each stream's reason
prefix (to build the vocabulary-disjointness check, D9-02/D9-11). They cannot import
`stream_portfolio_reader` (impure) or the three adapters (importing them is fine per D8-09's own
precedent — `stream_portfolio_reader.py:9` imports the adapters' `ARTIFACT_PATHS` and
`PRIMARY_REASON_PRECEDENCE` and this is judged "importing pure siblings, not gaining new
capability" — but doing so from a genuinely pure module needs its own closure check, since
importing three more first-party modules changes what `import_closure` walks into).

**Example:**
```python
# Source: src/hayes_verify/stream_identity_authority.py:44-64 [VERIFIED: codebase]
# Duplicated here rather than imported from the three adapters, because importing any adapter (or
# the reader) would break this module's own import closure of exactly {__future__, typing}.
# `test_the_stream_tables_match_the_adapters` ... cross-checks all three of these tables against
# the adapters' own constants
STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")
MODULE_NAME_BY_STREAM: Final[dict[str, str]] = {...}
REASON_PREFIX_BY_STREAM: Final[dict[str, str]] = {...}
```
**Important scoping note:** if Phase 9's certification module chooses to *import*
`stream_adapter_{aa4,ruby,cpp3}` directly (as `stream_portfolio_reader` does) rather than
duplicating their tables, it gains those three modules' import closures too — all three adapters
are already pinned to `{__future__, typing}` (`test_each_adapter_closure_is_exactly_the_two_
allowed_modules`), so this stays closure-safe, but it is a **different** architectural choice than
`stream_identity_authority`'s duplicate-then-cross-check, and the planner should pick one
explicitly rather than drift into it.

### Pattern 3: Measured-equality pins, never containment

**What:** Every enum/allowlist/exemption-map assertion in this codebase uses `==`, never `in` or a
subset check, so a new member added anywhere is caught rather than silently absorbed.

**Example (the exact shipped precedent):**
```python
# Source: tests/test_stream_mutation_proof.py:438 [VERIFIED: codebase]
assert ALLOWED_GIT_VERBS == measured_allowlist, (
    f"ALLOWED_GIT_VERBS drifted from its measured value: {sorted(ALLOWED_GIT_VERBS)}"
)
```
```python
# Source: tests/test_stream_phase_governance.py:1066 [VERIFIED: codebase]
assert findings == _ARITHMETIC_EXEMPTIONS, (...)
```
D9-05's positive leg ("enum sets asserted with `==`, never with `in` or containment") is this exact
pattern applied to the matrix schema's own enum members.

### Anti-Patterns to Avoid

- **Widening `tests/aa4_suite_coverage_analyser.py`'s `MODULE_REASON_PREFIXES`/`MODULE_ENTRY_
  POINTS` to add a `PORT_` or Phase-9 entry.** This analyser's entry-point-driving/connectedness
  machinery (`MODULE_ENTRY_POINTS`, one-level helper indirection, walrus/for/with binding forms) was
  purpose-built for the four v1.0 AA4 modules and has never been applied to a `PORT_` code. It is
  architecturally the wrong gate for D9-12 regardless of the "do not widen" instruction — it does
  not even reach `PORT_` codes today. Do not touch it.
- **Reproducing `stream_portfolio_reader.py`'s impure seam pattern (`Protocol` + zero-arg callable)
  in a Phase 9 module that needs no seam.** Both new modules take plain dicts; neither calls git,
  disk, or the clock. A `Protocol` here would be D-04 machinery applied to a module that has nothing
  to inject.
- **Letting the certification gate call `read_all_streams()` itself.** REQUIREMENTS.md § Out of
  Scope forbids "reaching outside this repository for stream evidence," and D9-04/CONTEXT.md both
  fix the seam: both new modules take the three envelopes as **plain arguments**. Any call to
  `read_all_streams()` belongs only in the test files that build the argument to pass in, and in
  whatever thin script or `__main__`-style entry a later human might use to run the layer — not
  inside the certification gate's own function signature.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Import-closure purity proof | A second `assert_pure`/`import_closure` reimplementation | `from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure` (verbatim import, exactly as `tests/test_stream_adapters_purity.py:39` already does) | D9-04/D9-15/ROADMAP criterion 4 all name this exact import path; a pasted copy forks the gate from the one instance proved non-vacuous against eight fixtures, and `test_the_helpers_are_imported_not_copied`-shaped gates exist elsewhere in this tree specifically to catch a copy |
| Authority-substitution check | A reimplementation of "does this claim rest on the wrong stream's authority" | `stream_identity_authority.evaluate_claim`/`derive_authority_stream` (already shipped, D8-10 built explicitly for Phase 9 to consume) | Re-deriving this logic risks silently drifting from the already-tested D8-11 fail-closed rules (three-signal agreement, fail-closed on disagreement) |
| Vocabulary-disjointness assertion | A new from-scratch pairwise-disjoint check | Extend `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams` to a fourth vocabulary (D9-11) | Already shipped and passing for three streams; the mechanism proving distinctness is one the layer already runs |
| Checkpoint four-state classification | A bespoke ruling-state parser | Copy-and-scope `tests/test_d8_closure_checkpoint_d4_15.py`'s `_summary_state`/`_ruling_section`/`_marker_line_present`/`_has_nonempty_line_after` functions, carrying the CR-01/CR-02/CR-03/CR-06 fixes forward (D9-13) | Four prior phases (4, 5, 6, 7) already shipped and hardened this exact machine; the fixes it carries (CR-06's loop-skip especially) are non-obvious and easy to reintroduce by writing fresh |
| Non-vacuity offender for a self-scanning gate | A `tmp_path` scratch file, or in-place mutation of the real module | In-test assembled-fragment string, built from module-level fragment tuples joined at call time (D9-08, T-7-18's shipped answer — see `tests/test_stream_phase_governance.py:670-696`) | `pyproject.toml` pins a fixed `--basetemp`, so two concurrent pytest runs collide on `tmp_path` (measured hazard, see CLAUDE.md); in-place mutation of a tracked path collides with the 7-modified/248-untracked protected-worktree baseline |

**Key insight:** every one of Phase 9's hard problems (purity proof, authority check, disjointness,
ruling-state classification, self-scanning non-vacuity) already has a shipped, hardened solution
somewhere in Phases 1–8. The actual engineering work in this phase is composition and scoping, not
new algorithms.

## Runtime State Inventory

Not applicable. Phase 9 is a greenfield addition (two new modules, new schemas, new tests, one new
markdown record) with no rename, refactor, or migration of any existing name, key, or identifier.

## Common Pitfalls

### Pitfall 1: Citing `aa4_suite_coverage_analyser.py` as "the PORT_ gate"

**What goes wrong:** A planner reads CONTEXT.md's canonical-references line — "`tests/aa4_suite_
coverage_analyser.py` + `tests/test_aa4_suite_coverage.py` — the `PORT_`-scoped reason-code
coverage gate" — and writes a task to parameterise or extend that specific module.

**Why it happens:** The two coverage-gate files sit right next to each other conceptually
(`aa4_suite_*` vs `test_stream_*`) and CONTEXT.md's own wording names the wrong one as the `PORT_`
gate.

**How to avoid:** `aa4_suite_coverage_analyser.py`'s `MODULE_REASON_PREFIXES` dict is `{
"aa4_github_app_launcher": "LAUNCH_", "aa4_live_runtime": "RUNTIME_", "aa4_real_evidence":
"EVIDENCE_", "aa4_run_orchestration": "ORCH_" }` — verified by direct read, no `PORT_` entry
exists. The real `PORT_` gate is `tests/test_stream_phase_governance.py`'s `_declared_port_codes`
(derives 28 codes from the three adapters' `PRIMARY_REASON_PRECEDENCE`) plus
`_PortCodePolarityVisitor`/`_scan_port_code_polarity`, scanning `tests/test_stream_*.py` via
`_phase_test_surface()`. Copy-and-scope **that** shape for Phase 9's own non-`PORT_` namespace.

**Warning signs:** A task action that says "add an entry to `MODULE_REASON_PREFIXES`" or "extend
`MODULE_ENTRY_POINTS`" — both names belong to the wrong file.

### Pitfall 2: Believing the schema enforces `schema_version` drift protection at runtime

**What goes wrong:** Assuming that because `stream_portfolio_envelope.schema.json` pins
`"schema_version": { "const": "1.1.0" }`, an envelope with a drifted version can never reach the
matrix module.

**Why it happens:** The schema constraint is real, but nothing in `stream_portfolio_reader.py` or
either adapter validates an envelope against the schema at build time — schema validation happens
only in test files (`tests/test_stream_portfolio_envelope_schema.py` and siblings). The adapters'
own `SCHEMA_VERSION` constant (`stream_adapter_aa4.py:50`, etc.) is a Python string literal, not a
runtime-enforced pin. If the matrix module is ever handed an envelope built by a modified adapter
that no longer sets `SCHEMA_VERSION = "1.1.0"`, nothing upstream of the matrix module stops it.

**How to avoid:** § B.3 below — pin `schema_version == "1.1.0"` by measured equality inside the
matrix (and/or certification) module's own boundary check, with a dedicated regression test that
constructs a fixture envelope carrying a different version string and asserts the module refuses
it (classify, per D-05 — see § B.2).

**Warning signs:** A plan that asserts "criterion 1/2 is safe because the schema pins the version"
with no test constructing a divergent-version fixture and observing a red/refused result.

### Pitfall 3: `pytest.skip` inside a `for` loop in the checkpoint gate

**What goes wrong:** A four-state checkpoint gate written fresh (rather than copied) calls
`pytest.skip(...)` the moment it finds the first checkpoint plan with no sibling SUMMARY, inside a
`for` loop over multiple checkpoint plans — aborting the entire test and silently suppressing every
later plan's DEFECT check plus every non-vacuity control after it.

**Why it happens:** `pytest.skip` raises `Skipped`, which propagates out of the enclosing function
exactly like any other exception — it does not "continue the loop," it exits the function
immediately. This is Phase 4's CR-06 defect, independently rediscovered if the gate is written from
scratch instead of copied.

**How to avoid:** Copy `tests/test_d8_closure_checkpoint_d4_15.py`'s exact structure: collect
`unexecuted` plans into a list across the whole loop, assert every DEFECT found (loop never breaks
early), run every non-vacuity control unconditionally, and only call `pytest.skip` **once, after**
the loop and all controls, if `unexecuted` is non-empty.

**Warning signs:** A `pytest.skip` call sitting inside a `for plan in ...:` block anywhere in the
new checkpoint gate.

### Pitfall 4: Treating "fixture-only arm" as license to skip the turns-red-on-change control

**What goes wrong:** Building D9-09's accepted permanently-blocked arm as pure prose in the module
docstring, with no test asserting AA4's recorded state is `BLOCKED` today.

**Why it happens:** The prose alone reads like a complete, honest disclosure — and it would satisfy
a human reader. It does not satisfy CLAUDE.md's rule that a mitigation must name an enforcing check.

**How to avoid:** Follow `tests/test_stream_identity_authority.py:4-34`'s exact three-part shape:
(1) the written ruling in the docstring, (2) a non-vacuity test proving the fixture arm can fire
(observed against a deliberately permissive test-local variant), (3) a test asserting the real
condition (AA4 `BLOCKED`) holds today, so the day it changes, the gate turns red. Part 3 is the one
most likely to be skipped because it feels redundant with part 1 — it is not; it is what makes the
disclosure a monitored fact rather than static prose (08-VERIFICATION.md's own words for this exact
pattern).

**Warning signs:** A plan task whose acceptance criteria mention "documented in the docstring" but
name no test asserting the live BLOCKED condition.

## Code Examples

### Importing `assert_pure` verbatim (never copy)

```python
# Source: tests/test_stream_adapters_purity.py:39 [VERIFIED: codebase]
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure
```
Phase 9's purity test file(s) should import identically. `tests/` carries no `__init__.py` and
`pyproject.toml` sets no explicit import mode, so pytest's default prepend-import resolves this
cross-file import without incident — the mechanism every purity gate in this repo already uses.

### The exact-set closure pin (not just the subset check)

```python
# Source: tests/test_stream_adapters_purity.py:120-138 [VERIFIED: codebase]
def test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules():
    tops, dynamic = import_closure(
        SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority"
    )
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == [], dynamic
```
`assert_pure` alone only proves a **subset** relation (`tops <= ALLOWED_IMPORTS`). Any Phase 9
module docstring that claims "exactly `{__future__, typing}}`" needs this second, exact-set
assertion too — this is exactly the gap 08-REVIEW.md's WR-03 found and fixed.

### D9-11's disjointness test, the shape to extend

```python
# Source: tests/test_stream_portfolio_reader.py:210-223 [VERIFIED: codebase]
def test_the_reason_vocabularies_do_not_overlap_across_streams():
    aa4_codes = set(aa4_module.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = set(ruby_module.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = set(cpp3_module.PRIMARY_REASON_PRECEDENCE)
    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)
    assert all(code.startswith("PORT_AA4_") for code in aa4_codes)
    assert all(code.startswith("PORT_RB_") for code in ruby_codes)
    assert all(code.startswith("PORT_CPP3_") for code in cpp3_codes)
```
D9-11's bidirectional fourth-vocabulary extension adds the certification gate's own reason set and
asserts it is disjoint from the union of the three above, in both directions (no certification code
in any adapter's `PRIMARY_REASON_PRECEDENCE`; no adapter code in the certification gate's own enum).

### D9-08's assembled-fragment non-vacuity offender, the shape to copy

```python
# Source: tests/test_stream_phase_governance.py:677-709 [VERIFIED: codebase]
_APPROVAL_WORD_FRAGMENTS: tuple[str, ...] = ("appro", "v", "ed")
_DECLINE_WORD_FRAGMENTS: tuple[str, ...] = ("decl", "in", "ed")
_RULED_WORD_FRAGMENTS: tuple[str, ...] = ("rul", "ed")
_VERBATIM_HEADING_FRAGMENTS: tuple[str, ...] = ("DEVELOPER RESPONSE (", "VERBATIM", ")")
_NOT_PERFORMED_MARKER_FRAGMENTS: tuple[str, ...] = ("RULING", " NOT ", "PERFORMED")

def _assembled_ruling_marker_tokens() -> tuple[str, ...]:
    return (
        "".join(_APPROVAL_WORD_FRAGMENTS),
        "".join(_DECLINE_WORD_FRAGMENTS),
        "".join(_RULED_WORD_FRAGMENTS),
        "".join(_VERBATIM_HEADING_FRAGMENTS),
        "".join(_NOT_PERFORMED_MARKER_FRAGMENTS),
    )
```
Fragments are joined **at call time**, so the gate's own file never contains a contiguous match for
what it scans for. D9-05's absence sweep for portfolio-verdict vocabulary (`PASS`, `FAIL`,
`APPROVED`, `CERTIFIED`) should use the identical fragment-assembly shape for the same reason: the
gate's own source and test file legitimately discuss those words in prose.

### CR-03's fix — classify, never raise, for untrusted envelope input

```python
# Source: src/hayes_verify/stream_identity_authority.py:139-140 [VERIFIED: codebase]
def derive_authority_stream(envelope: dict) -> str | None:
    if not isinstance(envelope, dict):
        return None
    ...
```
```python
# Source: src/hayes_verify/stream_identity_authority.py:208-210 [VERIFIED: codebase]
def evaluate_claim(claim: Claim) -> Verdict:
    ...
    sourced_envelope = (
        claim.sourced_envelope if isinstance(claim.sourced_envelope, dict) else {}
    )
```
Pre-fix (08-REVIEW.md CR-03), `envelope` was the module's one unguarded input and every non-dict
envelope propagated an `AttributeError` out of `evaluate_claim` — directly contradicting the
docstring's claim that the module never raises. The fix returns `None` / an empty dict and lets the
downstream refusal logic classify the malformation as `CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE`. See §
B.2 for why the certification gate should follow this same corrected shape.

## State of the Art

Not meaningfully applicable — this is a bespoke internal governance codebase, not a domain with an
external "state of the art" to track. The relevant history is internal: each phase (1 through 8)
progressively hardened the same handful of gate patterns (purity, disjointness, non-vacuity,
checkpoint-state classification), and Phase 9 is the point where all of them compose at once for
the first time.

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| Coverage gate credits a code merely *named* in an assertion | Coverage gate requires a *positively-polarized, connected* reference (never negated, never disconnected from the driving call) | D5-02/D5-03/CR-01/CR-G01, Phase 5 | The simpler `PORT_` gate in `test_stream_phase_governance.py` deliberately does **not** reproduce the full connectedness machinery — it only checks positive-vs-negative polarity, "per 07-09-PLAN.md Task 2" scoping. Phase 9's copy-and-scope should match this simpler shape, not the suite-wide analyser's stronger one, unless a specific gap is found |
| `assert_pure` alone as the purity proof | `assert_pure` (subset) + a dedicated exact-set `import_closure` pin | 08-REVIEW.md WR-03 | Any Phase 9 module docstring claiming "exactly" needs both assertions |
| `_ruling_section` sliced to end-of-file | `_ruling_section` bounded at the next `## ` heading | 06-D8 closure, CR-01 | Copy the bounded version — an unbounded slice lets a sibling judgement's ruling contaminate this one |

**Deprecated/outdated:** none within this repository's own history is still in use anywhere —
every prior-phase fix (CR-01 through CR-06, WR-01 through WR-10 etc.) has already landed in the
files Phase 9 will copy from.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The certification gate's schema should be a **separate** file from the matrix's schema (not stated explicitly by any D9-NN decision, inferred from D9-04 "the matrix... with a new schema" + D9-11 "own module... own reason namespace... own artifact") | § Recommended Project Structure | Low — if wrong, the planner can still satisfy every locked decision with one shared schema carrying a discriminated union, but this would blur the "two artifacts" framing D9-03's specifics section states as load-bearing ("the matrix reports; the gate decides... two artifacts") |
| A2 | Neither new module needs a `Protocol`-based seam (no impure boundary) | § Architecture Patterns, Pattern 1 | Low — confirmed by D9-04's own text ("takes the three envelopes as plain arguments") and by both `stream_identity_authority.py`'s precedent (D8-13: "this module declares no seam at all, because it needs none") |
| A3 | The certification gate module may internally import `stream_identity_authority` for its `evaluate_claim` predicate without breaking its own `{__future__, typing}` exact-set closure claim, provided the docstring's "exactly" claim is scoped correctly (i.e., either the module does NOT claim "exactly `{__future__, typing}}`" if it imports a first-party sibling, or it accepts that its own closure now legitimately includes `hayes_verify.stream_identity_authority`, which is itself pinned to `{__future__, typing}}`, so the transitive closure is still exactly that set) | § Pattern 2 | Medium — this is a genuine design fork the planner must resolve explicitly; getting it wrong produces a docstring claim (`assert_pure`-subset only) that a WR-03-style review would flag as understating the actual guarantee, or an over-claim that a fresh exact-set test would catch red immediately (fail-safe either way, but wastes a plan cycle) |

## Open Questions

> **RESOLVED 2026-09-02 — all three settled in the plans, not here.** By design these were left to
> the planner (09-CONTEXT.md § Specific Ideas); the recommendations below are reasoned from shipped
> precedent but were not themselves binding. Where the plan differs from the recommendation, **the
> plan governs.**
>
> | Q | Decision as shipped in the plans | Deciding test | Recorded in |
> |---|---|---|---|
> | B.1 | *Incomplete* = `read_state == "RESOLVED"` **and** `anchor_status.reachable_from_ref is False` **and** `is_ancestor_of_head is False`. Re-measured through the bound interpreter rather than taken from B.1 below: AA4 is `reachable True / ancestor True` (the `v1.0.1` tag), Ruby and CPP3 are `False / False` with empty `containing_refs` — so this leg has two live positive inputs and one live negative, the only CERT-02 leg that is not fixture-only | `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable`, plus `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` so repairing D7-02 turns it red | `09-04-PLAN.md` § planner_decisions |
> | B.2 | **Classify, never raise** — for both new modules | `test_a_malformed_envelope_is_refused_rather_than_raising` | `09-02` and `09-04` § planner_decisions |
> | B.3 | **Pin `schema_version == "1.1.0"`** by measured equality at each module's own boundary, with its own distinct refusal code on the gate | `test_the_matrix_refuses_a_schema_version_that_has_drifted_from_1_1_0` and the gate equivalent | `09-02` and `09-04` § planner_decisions |
>
> A fourth question, RESEARCH.md's own Assumption A3, was also settled explicitly:
> **duplicate-then-cross-check, not sibling import**, so each module's `{__future__, typing}`
> exact-set claim is literally true rather than true by transitivity — the WR-03 weakness. D8-10's
> authority predicate is still consumed rather than reimplemented, at the test tier (`09-05` Task 2).

### B.1 — What "incomplete" means, precisely (CERT-02's first refusal condition, D9-10's first code)

**What we know:** The envelope schema (`stream_portfolio_envelope.schema.json`) gives exactly two
typed state fields per D7-08's deliberate two-field split: `read_state` (`RESOLVED`/`BLOCKED`,
whether the *layer* could read the stream) and `stream_recorded_state` (an array of
`declared_by`/`field_path`/`value` entries, what the *stream itself* recorded — never judged for
sufficiency, per D7-12/D7-13). A `RESOLVED` envelope's schema `allOf` requires `stream_recorded_
state` to have `minItems: 1` and `identity` to satisfy `identity_covering_the_five_kinds` (exactly
one entry per of the five labels, each entry's `presence` independently `DECLARED`/`DECLARED_NULL`/
`NOT_DECLARED` — `NOT_DECLARED` is a **legitimate, schema-valid** presence state, not a defect).
CONTEXT.md's own specifics section already rules out "does not declare all five identity kinds" as
the definition, because that would adjudicate a stream's own record (forbidden by D7-12/D7-13, the
same boundary D9-01 stays inside for the matrix).

**What's unclear:** CERT-02's text names three refusal conditions — "incomplete, unreadable, or
blocked" — and *unreadable* and *blocked* both have clean, schema-visible homes (`read_state ==
"BLOCKED"` combined with, respectively, a reason whose namespace signals a read failure vs. AA4's
own recorded operational state). "Incomplete" has no equally obvious single schema field.

**Recommendation:** Define *incomplete* as a **structural** condition over the envelope shape
itself — never over the stream's own recorded content — using the one thing the schema requires but
does not itself enforce end-to-end at every consumer: **citation resolution**. Every envelope's
`citations` array entries carry a `resolution_state` (`RESOLVED`/`NOT_FOUND`/`AMBIGUOUS`/
`MALFORMED`) — REF-01 already requires "an unresolvable citation fails the gate rather than being
skipped or silently dropped," but that requirement is enforced at the **adapter** build time (a
citation that fails to resolve produces a `BLOCKED` envelope with its own `PORT_*_CITATION_
UNRESOLVED`/`_AMBIGUOUS` reason code — confirmed present in all three adapters'
`PRIMARY_REASON_PRECEDENCE`, e.g. `PORT_RB_CITATION_UNRESOLVED`, `PORT_RB_CITATION_AMBIGUOUS`,
`PORT_CPP3_CITATION_UNRESOLVED`, `PORT_CPP3_CITATION_AMBIGUOUS`). This means a `RESOLVED` envelope's
citations are, by construction, already all `RESOLVED` — so citation-resolution-based "incomplete"
would be **vacuous** on a `RESOLVED` envelope (it can never fire), which fails CLAUDE.md's
non-vacuity requirement outright.

The one field that is genuinely a *layer-observable*, non-adjudicating structural fact, distinct
from both "unreadable" (`read_state == BLOCKED`) and the stream's own record sufficiency, is
**`anchor_status`**: a `RESOLVED` envelope's pinned commit may still be `reachable_from_ref: false`
and `is_ancestor_of_head: false` (exactly AA4's own D7-02-declined exposure for Ruby and CPP3 — the
sibling worktree `C:/temp/hayes-rb0-benchmark` is the only thing keeping those two commits
gc-reachable, per STATE.md § Blockers/Concerns). A stream whose evidence chain the layer *did*
manage to read, but whose pinned commit is not durably anchored by any ref this repository itself
holds, is a materially different fact from "the stream failed to read" — it is "the read succeeded,
but the evidence base it succeeded against is not structurally durable," which is precisely the
D7-02 exposure this milestone has already measured and disclosed for two of three streams. Defining
*incomplete* as `read_state == "RESOLVED"` **and** (`anchor_status.reachable_from_ref is False` and
`anchor_status.is_ancestor_of_head is False`) is: (a) checkable directly from fields the envelope
already carries, (b) non-adjudicating (it says nothing about the stream's own recorded content), (c)
distinguishable from *unreadable* (`read_state == "BLOCKED"`, a disjoint condition) and from
*blocked* (AA4's own recorded operational state, D9-09's separate condition), and (d) **not
vacuous today** — it is live-firing right now for Ruby and CPP3 (both currently unreachable from any
ref, per STATE.md), giving CERT-02's *incomplete* leg a genuine, currently-true positive case to
test against, unlike the *blocked* leg (fixture-only, D9-09) or arguably *unreadable* (all three
streams read cleanly today, so that leg is also presently fixture-only).

**Name the test:** `test_the_certification_gate_refuses_as_incomplete_when_an_anchor_is_not_
durable` (or similar), driven against the **real** Ruby and CPP3 envelopes (not a fixture) —
because this is the one condition among the three that has a live, non-fixture positive input
today, it should be the one D9-09-style "the non-blocked arm is fixture-only" caveat does **not**
need to apply to.

### B.2 — Raise or classify, under D-05, for a malformed envelope at the certification gate

**What we know:** `stream_portfolio_reader.PortfolioStreamSetError`/`PortfolioStreamProvenanceError`
are the deliberate exceptions to D-05's classify-never-raise rule: "a structural programming error
at a capability boundary, not a governance condition." `stream_identity_authority`'s own docstring
draws the opposite line explicitly: "A claim citing the wrong stream's authority is the opposite
case — it is about data... so it is a governance condition, and this module classifies." **CR-03**
(`08-REVIEW.md:187-196`, `[VERIFIED: codebase + governance record]`) is the measured cautionary
tale: pre-fix, the module's docstring *claimed* it never raises while `evaluate_claim` actually
propagated a bare `AttributeError` for any non-dict `sourced_envelope` — the exact CLAUDE.md
anti-pattern of an asserted-but-unenforced control. The fix (verified present at lines 139-140 and
208-210 today) makes both functions genuinely never raise: a non-dict `envelope`/`sourced_envelope`
returns `None`/refuses with a named reason instead of propagating a Python exception.

**What's unclear:** CONTEXT.md frames this as still open for the *certification gate specifically*
(distinct from `stream_identity_authority`, which is already settled and shipped).

**Recommendation:** **Classify — never raise.** The certification gate's own three envelope
arguments are, structurally, the exact same kind of input `stream_identity_authority.evaluate_claim`
already classifies: data arriving from outside the module's own capability boundary (built by
adapters this gate does not control), not a programming defect in the gate's own code. A malformed
envelope reaching the certification gate is a governance condition — "this stream's evidence, as
received, cannot support a certification decision" — exactly analogous to `CLAIM_ENVELOPE_
AUTHORITY_UNDERIVABLE`. This is also the only choice consistent with D9-06's refusal-only enum: a
raised exception is not a member of `{BLOCKED, RECOMMENDATION_PREPARED}`, so if the gate ever
raised, ROADMAP criterion 4 ("a test proves the layer cannot write a ruling") would have nothing to
say about the exception path, and a caller catching a bare exception has no refusal record to cite
(the identical concern `stream_identity_authority`'s own docstring raises: "a Phase 9 certification
gate that receives an `AttributeError` instead of a `Verdict` has no refusal record to cite" —
CONTEXT.md's canonical references already quote this sentence as the precedent to follow).

**Name the test:** `test_a_malformed_envelope_is_refused_rather_than_raising` — copy the name
pattern directly from `tests/test_stream_identity_authority.py`'s own test of the same name, driven
against a parametrized set of non-mapping and structurally malformed envelope arguments to the
certification gate's own entry point, asserting a typed refusal (with one of D9-10's three reason
codes, or a fourth "malformed input" code if the planner decides malformation is not one of the
three CERT-02 conditions but its own structural refusal) rather than a propagated Python exception.

### B.3 — Whether the matrix pins envelope `schema_version` at `1.1.0` and fails closed on drift

**What we know:** Every adapter carries its own module-level `SCHEMA_VERSION: Final[str] = "1.1.0"`
constant (`stream_adapter_aa4.py:50`, and equivalently in `_ruby.py`/`_cpp3.py`), written into the
envelope at both of its return sites. The schema itself pins `"schema_version": { "const": "1.1.0"
}` at the root. **Neither of these is a runtime-enforced check inside `stream_portfolio_reader.py`
or the matrix/gate modules** — no `import jsonschema` exists anywhere in `src/hayes_verify/`
(confirmed by direct search), so an envelope is only ever validated against its schema inside test
files. If the matrix or certification module is ever handed an envelope from a future adapter
revision that drifted `SCHEMA_VERSION` without a corresponding schema bump (or vice versa), nothing
between the adapter and Phase 9's modules would catch it before Phase 9 built a cell or a refusal
from stale field assumptions.

**What's unclear:** Whether that gap is Phase 9's problem to close, versus already adequately
covered by the existing schema-validation test suite for the envelope itself.

**Recommendation:** **Yes — pin it, following D6-02's "derive what is derivable, pin what can
drift, make the divergence fail."** This is not redundant with the schema's own `const`: the schema
constraint only fires when something explicitly validates an envelope against
`stream_portfolio_envelope.schema.json`, and Phase 9's two new modules do not do that (per D9-04,
they take plain-dict arguments and are pure — no `jsonschema` import, no schema-loading capability).
Add a measured-equality check — `envelope["schema_version"] == "1.1.0"` — as part of each module's
own malformed-envelope classification path (§ B.2's refusal), mirroring the adapters' own
duplicate-then-cross-check discipline (the same pattern `_REASON_PREFIX_BY_STREAM` and `PINNED_
COMMIT` already use). This makes drift a governed refusal (via § B.2's classify path) rather than a
module silently reading stale/renamed fields from a differently-shaped future envelope.

**Name the test:** `test_the_matrix_refuses_a_schema_version_that_has_drifted_from_1_1_0` (and the
certification-gate equivalent), constructing a fixture envelope identical to a real one except for
`schema_version: "1.2.0"` (or any non-"1.1.0" value) and asserting the module refuses/classifies
rather than silently deriving a cell from fields that may no longer mean what the pinned version
assumed.

## Environment Availability

Skipped — Phase 9 has no external dependency beyond the Python interpreter and pytest already
present in `.venv`, both already verified working by every prior phase's own test runs in this
repository. `git` is used transitively only through `stream_portfolio_reader`/the provider, which
Phase 9 does not touch or extend.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (repo-pinned via `pyproject.toml`) |
| Config file | `pyproject.toml` — pins `--basetemp=.pytest-temp` (fixed path; do not run two pytest sessions concurrently in this tree) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_<new_file>.py -q` (never bare `python`, per CLAUDE.md T-1-28) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` — **do not run during this research or during planning**; ~8 minutes, last measured green at **1048 passed, 0 failed** (`08-VERIFICATION.md:30`, measured 2026-09-01) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CERT-01 (matrix reports per-stream coverage, no portfolio-level PASS) | Matrix cells derive correctly from the three envelopes' `identity`/`citations`/`stream_recorded_state`/`anchor_status`/`read_state`; schema `additionalProperties: false`; no summary row/column exists at all | unit + schema | `pytest tests/test_portfolio_coverage_matrix.py -x` (new) | ❌ Wave 0 |
| CERT-01 (no-PASS prohibition, D9-05) | Positive vocabulary pin (enum `==`) + absence sweep with mandatory non-vacuity control | unit (AST-based) | `pytest tests/test_portfolio_coverage_matrix.py -k no_verdict -x` (new) | ❌ Wave 0 |
| CERT-02 (distinct, fail-closed gate) | Own module, own reason namespace, bidirectional disjointness against the three adapters' `PRIMARY_REASON_PRECEDENCE` | unit | `pytest tests/test_portfolio_certification_gate.py -k disjoint -x` (new) | ❌ Wave 0 |
| CERT-02 (three refusal conditions, D9-10) | One dedicated driving test per code: incomplete (live, § B.1), unreadable (fixture-only today), blocked (fixture-only + turns-red-on-change, D9-09) | unit, three separate tests | `pytest tests/test_portfolio_certification_gate.py -k refusal -x` (new) | ❌ Wave 0 |
| CERT-03 (RULING NOT PERFORMED form) | Four-state gate (RULED/NOT PERFORMED/PARTIAL/DEFECT), copied-and-scoped from `test_d8_closure_checkpoint_d4_15.py`, running continuously on every pytest invocation (D3-29) | unit (governance-record gate, reads `.planning/` as text) | `pytest tests/test_portfolio_certification_record.py -x` (new) | ❌ Wave 0 |
| CERT-03 (layer cannot write a ruling) | Three legs: capability (`assert_pure`, no writer in Phase 9 surface), anti-fabrication (assembled-fragment sweep with non-vacuity control), four-state record gate | unit, three separate tests | `pytest tests/test_portfolio_certification_gate_purity.py tests/test_portfolio_certification_record.py -x` (new) | ❌ Wave 0 |

### Sampling Rate

- **Per task commit:** run only the new/edited test file(s) with `-x` (fail-fast), never the full
  suite — matches every prior phase's own discipline in this tree.
- **Per wave merge:** run the full suite once (`./.venv/Scripts/python.exe -m pytest -q`, ~8
  minutes), re-measuring the pass count rather than quoting 1048 — this repository's own stated
  discipline ("a regression is never absorbed," CONTEXT.md `<code_context>` § Integration Points).
- **Phase gate:** full suite green, plus the D4-15-shaped checkpoint gate reporting a
  machine-classifiable state (RULED or NOT PERFORMED — never DEFECT) before `/gsd:verify-work`.

### Wave 0 Gaps

- [ ] `tests/test_portfolio_coverage_matrix.py` — covers CERT-01, D9-01..D9-05
- [ ] `tests/test_portfolio_certification_gate.py` — covers CERT-02, D9-06..D9-12
- [ ] `tests/test_portfolio_certification_record.py` — covers CERT-03, D9-13, D9-15 (record + anti-fabrication legs)
- [ ] Purity test coverage for both new modules (either folded into the files above or split out) — covers D9-04/D9-15's capability leg, D9-15
- [ ] `schemas/portfolio_coverage_matrix.schema.json` and its schema-validation test file — Wave 0
- [ ] `schemas/<certification gate schema>.json` and its schema-validation test file — Wave 0
- [ ] `.planning/phases/09-.../09-CERTIFICATION-RECOMMENDATION.md` (or similarly named) — the D9-14
      prepared recommendation document, needed before the blocking checkpoint task can present it
- [ ] No framework install needed — pytest and jsonschema are both already present in `.venv`

## Security Domain

`security_enforcement` is absent from `.planning/config.json`, so treated as enabled per the
template's default. This phase, however, has essentially no attack surface in the conventional
ASVS sense: it is an offline, read-only, pure-Python governance library over already-committed Git
objects, with no network I/O, no authentication, no session, no user input from an untrusted
network boundary, and no cryptography of its own (all hashing this milestone performs is already
shipped in Phase 7/8's provider and mutation-proof modules, untouched by Phase 9).

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | No auth surface anywhere in this phase |
| V3 Session Management | no | No session concept exists in this codebase |
| V4 Access Control | no | Single-operator, single-repository, offline tool; no multi-tenant access boundary |
| V5 Input Validation | yes | JSON Schema with `additionalProperties: false` at root for both new schemas (the shipped pattern every schema in this repo already uses); § B.2's classify-not-raise handling of malformed envelope arguments is this phase's input-validation boundary |
| V6 Cryptography | no | Phase 9 performs no hashing/signing of its own — it consumes envelopes whose `blob_sha256_by_artifact`/citation hashes were already computed by Phase 7's shipped provider |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A future consumer fuses three individually-correct envelopes into one portfolio verdict | Tampering / Elevation of Privilege (of a claim's apparent authority) | D9-02's stream-indexed cells + provenance gate + D9-11's bidirectional disjointness test — see § Threat-Model Raw Material below for the named enforcing checks |
| An agent fabricates a certification ruling in prose | Repudiation (a false governance record that cannot be traced to a real human act) | D9-08's assembled-fragment anti-fabrication sweep, D9-15's three-leg proof |
| A prior phase's gate is silently widened to cover Phase 9's new namespace, masking a real gap in Phase 9's own coverage | Tampering (of an existing, already-verified control's scope) | D9-12: copy-and-scope, never widen; § Common Pitfalls Pitfall 1's finding that the correct gate to copy is `test_stream_phase_governance.py`'s `PORT_` gate, not `aa4_suite_coverage_analyser.py` |
| A new Phase 9 file name collides with a D5-16 name marker or fixture-directory prefix, silently breaking a prior phase's own file-surface gate | Tampering (of a prior, already-verified phase's test surface) | The eleven markers/two prefixes below, checked before naming any new file |
| Interpreter binding drift (bare `python` silently analysing the wrong repository) | Tampering (of which codebase is actually being read) | T-1-28, `./.venv/Scripts/python.exe` always; `tests/test_d8_closure_interpreter_binding.py`'s existing gate |
| Protected-worktree mutation (accidental `git clean`/`reset`/`stash`/`checkout --`, or repo-wide `ruff --fix`) | Tampering (of unrelated Wave 2D work already in the tree) | T-1-11, CLAUDE.md's explicit prohibition; lint only files the task edits |

**The D5-16 collision surface, named explicitly (`[VERIFIED: codebase]`, `tests/test_aa4_suite_
lint.py:673-686`).** Eleven prior-phase name markers: `aa4_ctrl039`, `aa4_live_runtime`,
`aa4_git_object_provider`, `aa4_governed_result`, `aa4_real_evidence`, `aa4_fixture_evidence`,
`aa4_evidence_contract`, `aa4_one_run_authorization`, `aa4_run_orchestration`, `aa4_run_record_
sink`, `aa4_sealed_run_record`. Two fixture-directory prefixes (`tests/aa4_suite_structural_map.py:
33-34`): `tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`. None of Phase 9's
recommended file names (§ Recommended Project Structure) contains any of these substrings, and the
marker-scanning gate itself (`tests/test_aa4_suite_lint.py::_derive_prior_phase_test_surface`) only
globs `tests/test_aa4_*.py`, so Phase 9's `test_portfolio_*.py` files fall outside that glob
entirely — lower collision risk than a file literally named `test_aa4_*`, but the planner should
still avoid the eleven substrings anywhere in a new file name as a matter of discipline, since a
future widening of that glob (not proposed here, just a risk to note) would otherwise silently
resurface the hazard.

## Threat-Model Raw Material

The following table lists every concrete threat this phase's own shape carries, each paired with a
named enforcing check that either already exists in the tree today or that a Phase 9 task must
create. Per CLAUDE.md, no `mitigate` row may cite a mechanism without a name; every row below is
built to be pasted directly into the plan's own `<threat_model>` STRIDE register.

| # | Threat | STRIDE | Named enforcing check (existing or to-be-created) |
|---|--------|--------|------------------------------------------------------|
| T-9-a | The matrix collapses three streams' asymmetric records into a uniform grid, hiding the genuine asymmetry (AA4 blocked, Ruby/CPP3 certified; differing artifact/citation counts) | Tampering | D9-01's three-state presence values + D9-02's stream-indexed cells: a new test asserting the matrix's per-stream cell for a `NOT_DECLARED` identity kind is distinguishable from a `DECLARED_NULL` one, and that no cell key ever spans more than one `stream_id` (structural — parametrised over the schema's own `identity_covering_the_five_kinds` presence enum) |
| T-9-b | The matrix or gate computes a value by averaging/merging cross-stream data (the AVERAGED shape D8-08 needed an AST gate for) | Tampering | A copy-and-scope of `_ArithmeticVisitor` (`tests/test_stream_phase_governance.py:798`) scoped to Phase 9's two new modules, with its own `_ARITHMETIC_EXEMPTIONS`-shaped equality-pinned exception map (empty if no legitimate arithmetic exists) — new test `test_no_pure_portfolio_module_derives_a_value_by_arithmetic` |
| T-9-c | A portfolio-verdict token (`PASS`, `FAIL`, `APPROVED`, `CERTIFIED`) enters the matrix's code, schema, or structural keys/labels | Tampering | D9-05's absence sweep, assembled-fragment shape (T-9-c's own non-vacuity control mandatory) — new test e.g. `test_no_portfolio_verdict_vocabulary_in_the_matrix_surface` |
| T-9-d | The certification gate ever holds an affirmative verdict value | Elevation of Privilege (an agent-observable state claiming more authority than given) | D9-06: the outcome enum is structurally two-valued `{BLOCKED, RECOMMENDATION_PREPARED}` — new test asserting the enum's pinned member set by `==`, e.g. `test_the_certification_outcome_enum_admits_no_affirmative_value` |
| T-9-e | An agent fabricates a ruling in the certification record's prose | Repudiation | D9-08/D9-15: assembled-fragment anti-fabrication sweep over the record, mandatory non-vacuity — copy `test_the_anchor_recommendation_records_no_ruling`'s shape (`tests/test_stream_phase_governance.py:712`) to a new `test_the_certification_record_contains_no_agent_authored_ruling` |
| T-9-f | The certification record sits in a state other than the two permissible ones (RULED / NOT PERFORMED), undetected between reporting runs | Repudiation | D9-13: copy-and-scope `test_every_d4_15_checkpoint_summary_is_in_a_permissible_state`'s exact shape (four-state classification, CR-06 loop-skip fix carried forward, seven non-vacuity controls) to a new phase-scoped test |
| T-9-g | The certification gate writes anything anywhere (a hidden writer capability) | Elevation of Privilege | D9-15's capability leg: `assert_pure` + exact-set closure pin on both new modules; a new test enumerating every writer in the Phase 9 surface and asserting it is empty, mirroring `test_sink_module_is_the_only_writer_in_phase_four`'s shape but asserting zero writers rather than one named one |
| T-9-h | Phase 9's own coverage/namespace gate is accidentally satisfied by widening a prior-phase gate (`aa4_suite_coverage_analyser.py` or `test_stream_phase_governance.py`'s `PORT_` gate) instead of being copy-and-scoped | Tampering (of a prior phase's already-verified scope) | § Common Pitfalls Pitfall 1's finding + a new test re-confirming the prior gate's own declared-code count is unchanged after Phase 9 lands, e.g. re-run `test_every_declared_port_reason_code_is_driven_by_a_positive_assertion`'s `len(declared) == 28` assertion and confirm it is still 28, not 28+N |
| T-9-i | A new Phase 9 file name collides with one of the eleven D5-16 name markers or the two fixture-directory prefixes, silently breaking a prior phase's file-surface derivation | Tampering (of a prior phase's test surface) | The eleven markers + two prefixes enumerated in § Security Domain above, checked by hand before naming, plus re-running `tests/test_aa4_suite_lint.py::test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads` and `tests/aa4_suite_structural_map.py`'s golden-comparison test after Phase 9 lands, to confirm neither drifted |
| T-9-j | The certification gate raises an uncaught exception on a malformed envelope, leaving no refusal record (the CR-03 shape, unfixed) | Denial of Service (of the gate's own governance function) | § B.2's recommendation: `test_a_malformed_envelope_is_refused_rather_than_raising`, parametrized over non-mapping and structurally malformed envelope arguments |
| T-9-k | `schema_version` drift between an adapter and the schema is invisible to Phase 9's modules, which derive cells/refusals from fields whose meaning may have changed | Tampering (of the meaning of consumed data) | § B.3's recommendation: `test_the_matrix_refuses_a_schema_version_that_has_drifted_from_1_1_0` (and the gate equivalent) |
| T-9-l | Bare `python` analyses the wrong repository during Phase 9 execution (sibling worktree `hayes-aa4-runtime-promotion` shadows `hayes_verify`) | Tampering (of which codebase is being read/written) | Existing `tests/test_d8_closure_interpreter_binding.py` gate (unwidened, no Phase 9 action needed unless a new Phase 9 script invokes Python — if so, extend per T-1-28's own pattern) |
| T-9-m | A test or fixture accidentally mutates the protected worktree (7 modified tracked / 248 untracked Wave 2D paths) | Tampering (of unrelated in-flight work) | `accept` disposition — no new mechanism needed; D9-08 already avoids `tmp_path` and in-place mutation for exactly this reason. Rationale: every Phase 9 module is pure and every gate is read-only or scratch-repo-scoped (mirroring `tests/test_stream_mutation_proof.py`'s own confinement discipline, "every mutation this file performs is confined to a scratch repository under `tmp_path`, and nowhere else") |

## Sources

### Primary (HIGH confidence — direct file reads, `[VERIFIED: codebase]`)
- `src/hayes_verify/stream_portfolio_reader.py` (full read) — `STREAM_IDS`, `read_all_streams`,
  `PortfolioStreamSetError`, `PortfolioStreamProvenanceError`, `_verify_envelope_provenance`,
  `_REASON_PREFIX_BY_STREAM`, module docstring's raise-vs-classify rule
- `src/hayes_verify/stream_identity_authority.py` (full read) — `CLAIM_*` constants, `Claim`,
  `Verdict`, `derive_authority_stream`, `evaluate_claim`, § "Which side of D-05 this module sits on"
- `schemas/stream_portfolio_envelope.schema.json` (full read) — schema_version, twelve required
  properties, `$defs.identity_covering_the_five_kinds`, `identity`/`citations`/`stream_recorded_
  state`/`anchor_status`/`read_state` shapes
- `src/hayes_verify/stream_adapter_{aa4,ruby,cpp3}.py` (grepped `PRIMARY_REASON_PRECEDENCE`) — 6 AA4
  + 12 Ruby + 10 CPP3 = 28 codes, verified against `test_stream_phase_governance.py`'s own count
- `tests/test_aa4_launcher_purity.py` (full read) — `ALLOWED_IMPORTS`, `import_closure`, `assert_pure`
- `tests/test_stream_adapters_purity.py` (read) — verbatim-import pattern, exact-set closure pin
  (`test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules`)
- `tests/test_stream_portfolio_reader.py:210-223` — `test_the_reason_vocabularies_do_not_overlap_
  across_streams`
- `tests/test_stream_phase_governance.py` (read extensively) — the real `PORT_` coverage/disjointness
  gate (`_declared_port_codes`, `_PortCodePolarityVisitor`, `_phase_test_surface`), the anti-fabrication
  five-token assembled detector, `_ArithmeticVisitor`/`_TranscriptionValueVisitor`,
  `_ARITHMETIC_EXEMPTIONS`
- `tests/aa4_suite_coverage_analyser.py` (full read) — confirmed `MODULE_REASON_PREFIXES` has no
  `PORT_` entry; scoped to the four v1.0 AA4 modules only
- `tests/test_stream_mutation_proof.py` (grepped) — 18-object enumeration, `ALLOWED_GIT_VERBS`
  measured-equality discipline, scratch-repo confinement discipline
- `tests/test_d8_closure_checkpoint_d4_15.py` (full read) — the four-state gate, CR-01/CR-02/CR-03/
  CR-06 fixes, `_summary_state`/`_ruling_section`/`_marker_line_present`/`_has_nonempty_line_after`
- `tests/aa4_suite_structural_map.py` (full read) — the D5-16 collision-clearance discipline and
  the pointer to the actual eleven-marker source
- `tests/test_aa4_suite_lint.py:670-759` — `_PRIOR_PHASE_NAME_MARKERS` (the actual eleven markers,
  confirmed `len == 11`), `_EXTENDED_PIN_PATHS`
- `tests/test_aa4_suite_offline.py` (grepped) — `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` (confirmed
  Phase 7/8's provider module is the two-entry mapping's only stream-layer member; no Phase 9 entry
  needed since both new modules are pure)
- `tests/test_aa4_suite_credential_sweep.py` (grepped) — `_PINNED_EXCLUDED_FILES`, five entries, all
  carrying the known synthetic PEM control; none is a Phase 7/8/9 stream file
- `tests/test_stream_identity_authority.py:1-75` — the fixture-only ruling's exact shipped shape
  (D9-09's precedent)
- `.planning/phases/06-d8-gate-closure/06-SIGNOFF-RECOMMENDATION.md` (full read) — the six-section
  shape D9-14 copies
- `.planning/phases/08-identity-preservation-non-substitution/08-VERIFICATION.md` (grepped) —
  § Known, Explicitly-Accepted Limitation (D8-06's stated CERT-01 mandate, D9-09's precedent), the
  1048-passed measurement
- `.planning/phases/08-identity-preservation-non-substitution/08-REVIEW.md:187-196` — CR-03's exact
  text
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md`, `.planning/STATE.md` — requirement text,
  success criteria, Standing Scope Constraint, D7-02 exposure record
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md` and
  `09-DISCUSSION-LOG.md` (both full read) — the sixteen locked decisions and their rejected
  alternatives

### Secondary (MEDIUM confidence)
- None — every claim in this document was verifiable by direct file read within this repository;
  no external web source was needed or consulted, since this is an internal, closed-codebase
  research task.

### Tertiary (LOW confidence)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency; confirmed by direct `pyproject.toml`/import inspection
- Architecture: HIGH — every pattern cited is read directly from shipped, currently-passing source
- Pitfalls: HIGH — Pitfall 1 (wrong coverage gate) and Pitfall 3 (CR-06 loop-skip) are both
  independently re-derivable from direct file reads, not inference
- Open questions (§ B.1-B.3): MEDIUM — these are genuine planner-level judgement calls per
  CONTEXT.md's own framing; the recommendations above are reasoned from shipped precedent but are
  not themselves locked decisions, and the planner should record the final choice explicitly in the
  plan (not silently adopt this document's recommendation without restating it)

**Research date:** 2026-09-02
**Valid until:** Effectively the life of this phase (this is an internal, closed-codebase research
task over code that will not change except by this phase's own plans — no external drift risk).
Re-verify the file-surface/marker facts in § Security Domain only if a plan lands between this
research and execution that adds new files under `tests/` or `schemas/`.
