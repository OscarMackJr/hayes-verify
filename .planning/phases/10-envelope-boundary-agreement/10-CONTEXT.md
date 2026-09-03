# Phase 10: Envelope Boundary Agreement - Context

**Gathered:** 2026-09-03
**Status:** Ready for planning

<domain>
## Phase Boundary

`portfolio_coverage_matrix._envelope_boundary_ok` and
`portfolio_certification_gate._certification_refusal_for_stream` must reach the **same** accept/refuse
verdict on every envelope field either one reads, and that agreement must be enforced by a test rather
than asserted in prose. Closes v2.0 audit **GAP-1** and verifier **W-2**; discharges **BOUNDARY-01**,
**BOUNDARY-02**, **BOUNDARY-03**.

The disagreement runs in **both** directions today — measured, not inferred:

| Field | Matrix `_envelope_boundary_ok` | Gate `_certification_refusal_for_stream` | Stricter |
|---|---|---|---|
| `identity` five-kind covering | refuses (`portfolio_coverage_matrix.py:148`) | never read | matrix |
| `citations` is a list | refuses (`portfolio_coverage_matrix.py:150`) | never read | matrix |
| `anchor_status` member types | coerces via `bool(…, False)` (`:192-193`) | refuses MALFORMED (`portfolio_certification_gate.py:265`) | **gate** |
| exactly one `status` entry | only "is a list" (`:152`) | refuses MALFORMED (`portfolio_certification_gate.py:230`) | **gate** |

**Not in this phase:** any change to what the gate *decides* (B.1's read-state / recorded-status /
anchor-durability scope is unchanged), any live run or execution capability, any repair of the D7-02
anchor exposure, any re-presentation of a terminally-declined judgement, and any work on
`cross_stream_assertions` — that field belongs to Phase 11's CONTROL-02.

</domain>

<decisions>
## Implementation Decisions

### Divergence direction (BOUNDARY-01)

- **D10-01: Strict union.** Every field either module reads is checked by **both**. The gate gains
  `identity` five-kind-covering and `citations`-is-a-list checks; the matrix gains `anchor_status`
  member-type and exactly-one-`status`-entry checks. This satisfies BOUNDARY-01 literally ("a refusal
  from both or acceptance by both") and keeps each module independently callable, which is how both
  are tested. The accepted cost: the gate now reads two fields its own B.1 decision never consumes —
  a mild tension with "the gate decides only what it needs," taken deliberately.
  - *Rejected — narrow to the intersection:* the matrix cannot simply drop its `identity` check.
    `_build_column:170` does `presence_by_label[label] for label in IDENTITY_LABELS`, which raises
    `KeyError` on a short identity list, so relaxing there means emitting a degraded cell and editing
    `portfolio_coverage_matrix.schema.json`.
  - *Rejected — hoist to `read_all_streams`:* would not satisfy BOUNDARY-01 on the direct-call path
    both modules are tested through, and widens Phase 11's surface.

- **D10-02: The gate's new checks refuse with the existing `CERTIFICATION_ENVELOPE_MALFORMED`,**
  folded into check 1 where the shape checks already live. No sixth reason code. This keeps D9-10's
  pinned five-code vocabulary, leaves `schemas/portfolio_certification_outcome.schema.json`'s enum and
  `OUTCOME_SCHEMA_VERSION` untouched, and preserves the premise of
  `test_portfolio_certification_outcome_schema.py::test_a_refusal_code_outside_the_five_is_rejected`.
  It is exactly how CR-01, CR-02 and CR-03 were all fixed on 2026-09-03.

- **D10-03: The degradation sweep covers the 8 fields the two modules read** — `schema_version`,
  `module`, `stream_id`, `read_state`, `stream_recorded_state`, `anchor_status`, `citations`,
  `identity`. The envelope schema requires 12; the remaining four (`cross_stream_assertions`,
  `reasons`, `primary_reason`, `detail`) are **named and excluded in writing**, so the exclusion is a
  stated choice. `cross_stream_assertions` in particular is GAP-2's "nothing reads this field" and is
  Phase 11 CONTROL-02's decision to make, not Phase 10's.

- **D10-04: Five mutation kinds per field** — absent, empty, wrong-typed, `None`, whitespace-only. The
  first three are what ROADMAP criterion 1 and BOUNDARY-01 name; the last two are a deliberate
  superset targeting the D-11 conflation shape this repository has now found three times (06-REVIEW
  WR-01: `enforcing_evidence`/`confirmed` accepted whitespace-only under a schema `minLength: 1`
  believed to guard).

### Where the boundary definition lives

- **D10-05: Duplicate + cross-check test.** Each module keeps its own private predicate; a new test
  drives **both** through one parametrized degradation table and asserts they agree case-for-case. The
  agreement *is* the test rather than an assertion about structure. Both modules' exact
  `{__future__, typing}` closure pins
  (`tests/test_portfolio_purity.py::…_closure_is_exactly_the_two_allowed_modules`) stay untouched.
  - *Rejected — a shared `portfolio_envelope_boundary.py` both import:* `import_closure` captures
    `target.split(".")[0]`, so importing it adds `"hayes_verify"` to both closures and forces both
    exact-set pins to be relaxed. That trades a proven purity property for a proven no-drift property;
    `PROJECT.md` § Key Decisions already flags the exact-closure decision ⚠️ Revisit for having cost
    IDENT-03 its production caller, and Phase 10 is not the place to reopen it.
  - *Rejected — test-tier table only:* proves nothing about a field added later, which is the exact
    shape of the defect this phase exists to close.

- **D10-06: Ship an AST field-set gate.** A test walks each module's AST, collects every envelope
  field key it reads (`envelope.get("x")` / `envelope["x"]`), and asserts the two key sets are
  **equal**, with any deliberate asymmetry on an explicit, commented allowlist. This is what catches a
  *future* field read by one module and not the other — the table alone only proves agreement for
  cases someone wrote down. Precedent is in-tree: 09-03's
  `test_no_portfolio_module_derives_a_value_by_arithmetic` is already an AST gate over these same two
  modules, and `_ArithmeticVisitor` in `tests/test_portfolio_phase_governance.py` is the shape to
  copy. Not deferred to Phase 11 — CONTROL-03's scope is module-level *constants* documented as
  cross-checked, not envelope field reads, so this would otherwise fall between the two phases.

- **D10-07: One new test file** — `tests/test_portfolio_envelope_boundary_agreement.py` — holding the
  agreement table, the 8×5 degradation sweep, the AST field-set gate, and the non-vacuity controls. No
  *new* tests are added to Phase 9's files, so Phase 10's test surface is one addressable file and the
  phase-surface isolation check stays clean. (See D10-14 for the one disclosed exception.)

- **D10-08: Module docstrings are rewritten to cite enforcing test names,** not to re-enumerate the
  ordered checks. Both modules currently carry long prose lists of their own checks; adding checks
  makes that prose stale, which is exactly the failure mode W5, WARNING-1 and GAP-2 all are. Per
  `CLAUDE.md` § Threat models — name the executable check, never restate the control in prose. The
  comment at `portfolio_certification_gate.py:244-248` already made this move and is the model.

### Check-4 arm (BOUNDARY-02)

- **D10-09: Enforce the unreachability; do not make check 4 reachable.** `BLOCKING_RECORDED_STATUS`
  keeps `()` for ruby and cpp3. Measured constraint: D9-05's sweep scans
  `src/hayes_verify/portfolio_*.py` as **raw text with no docstring exclusion**, plus
  `schemas/portfolio_*.json`, for `PASS`/`FAIL`/`APPROVED`/`CERTIFIED` as case-sensitive contiguous
  substrings; ruby's real recorded status token is `CERTIFIED`. BOUNDARY-02 forbids weakening that
  sweep, and both "reachable" routes weaken it in substance:
  - *Rejected — assembled fragments in production source:* imports D9-08's technique, invented for a
    *test's* self-inclusion problem, into production source in order to carry the very token the sweep
    exists to keep out. Defeats the sweep rather than satisfying it.
  - *Rejected — relocate the table outside the swept surface:* moves the gate's own pinned judgement
    out of the gate, and escaping a sweep by relocation is the weaker cousin of the above.

- **D10-10: Unreachability is proven by two legs.**
  - **Structural leg** — assert both tuples are empty **and** that the only path to
    `CERTIFICATION_STREAM_BLOCKED` reads `BLOCKING_RECORDED_STATUS.get(expected_stream_id, ())`, so
    emptiness implies unreachability *for any input*, not for a sampled set.
  - **Driven leg** — its non-vacuity companion: the same harness against aa4 with `"expired"` **does**
    produce the refusal. A structural assertion with no driven companion is precisely the shape W-2
    already calls inadequate ("two `==` pins and a comment").

- **D10-11: The "sweep not weakened" regression test pins three things,** not one: (a) D9-05's four
  fragment tuples by `==`; (b) the sweep's **file-surface derivation** — which files it scans, and
  that the glob is non-empty; (c) a synthetic offender proving the sweep still fires. Leg (b) is the
  new one and is the point: a sweep is weakened as easily by narrowing its scope as by editing its
  tokens, and only (b) catches that.

- **D10-12: The chosen direction for each divergence is recorded in a dedicated phase document,**
  `10-BOUNDARY-DECISIONS.md` — one table, one row per divergence, each naming the direction chosen,
  why, and the enforcing test. BOUNDARY-01 requires "the choice stated" and criterion 1 requires it
  "written down"; a single addressable artifact serves that the way
  `09-CERTIFICATION-RECOMMENDATION.md` and v1.0's recommendation documents do, and survives plan
  archival in a way a passage inside one PLAN.md does not.

### Non-vacuity (BOUNDARY-03)

- **D10-13: A shipped synthetic-offender gate is criterion 3's evidence,** with the pre-fix RED
  observation recorded alongside it. The gate stays collected on every pytest run, so it survives a
  future refactor that quietly hollows the sweep — the D9-05 / 07-10 shape Phase 9's verification
  singled out as "real and enforced, not decorative." The pre-fix RED observation still happens during
  execution as ordinary discipline (`PROJECT.md` § Key Decisions: "a regression test must be observed
  failing against the pre-fix defect," validated in Phase 3 where 03-06 caught one of its own tests
  being vacuous exactly this way) and is recorded verbatim in the SUMMARY as supporting evidence — but
  it is not itself what discharges the criterion.

- **D10-14: Offenders are built in memory,** never on disk and never by mutating the real modules.
  For the AST gate: a deliberately-asymmetric module source as a string, run through `ast.parse` and
  the visitor — no file, no import. For the degradation sweep: a relaxed copy of each predicate
  defined inside the test, with the agreement harness asserting it flags the pair as disagreeing. This
  is how Phase 9's four absence gates were driven ("in-process rather than trusted").
  - *Rejected — `tmp_path` offender files:* `pyproject.toml` pins `--basetemp=.pytest-temp`, and two
    pytest runs in one tree delete each other's live `tmp_path`. A known hazard in this worktree.
  - *Rejected — neutralise-and-restore:* strongest fidelity (Phase 3's 03-07 used nine such
    demonstrations), but it mutates tracked source mid-run in a worktree the project rules require
    stay protected (T-1-11).

- **D10-15: No schema edits.** Phase 10's file surface is exactly: the two modules, one new test file,
  one decision document, plus the one disclosed fixture repair in D10-16. All three portfolio schemas
  stay byte-identical — no `schema_version` bumps, no negative-control rewrites. The strict-union
  tightening forces none: the matrix still emits two anchor booleans and the same `recorded_state`
  cell shape. **If planning discovers a schema edit is genuinely forced, it stops and says so rather
  than proceeding.**

### Phase 9 ripple and acceptance criteria

- **D10-16: `_clean_envelope` is repaired in place** at
  `tests/test_portfolio_certification_gate.py:643-659`. Measured: that helper builds "exactly the
  fields `_certification_refusal_for_stream` reads" — no `identity`, no `citations` — so once the gate
  checks them, every test built on it that expects no-refusal breaks. It is a **fixture builder, not a
  gate**; extending it widens no Phase 9 assertion, and the copy-and-scope rule targets gates. One
  function edit repairs every dependent test. **The edit is named explicitly in the SUMMARY as a
  Phase 9 file touched, with the reason** — a disclosed exception to D10-07, never a silent one.
  - *Rejected — hoist the fixture helpers into a shared test module:* larger diff across a verified
    Phase 9 file plus a new import surface.
  - *Rejected — update each dependent test to expect MALFORMED:* converts a set of passing boundary
    controls into refusal assertions, losing the coverage they exist to provide.

- **D10-17: Every `-k` count in a plan's acceptance criteria is obtained by running the selection at
  plan-write time and pasting the collected number** — never derived by counting test definitions.
  Selectors are additionally chosen to be non-substrings of unrelated test names, which is what
  produced both of W-3's over-collections (09-05 Task 2 states 2, collects 3; 09-07 Task 1 states 4,
  collects 5). The `-k` idiom is kept — Phase 13's GOV-02 corrects those counts rather than replacing
  the idiom.

### Claude's Discretion

None. Every question put in this discussion was answered with an explicit selection; no area was
returned as "you decide." Planning still owns the ordinary implementation choices these decisions do
not reach — plan decomposition, task ordering, the exact allowlist syntax for D10-06's AST gate, and
the internal structure of the degradation table.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### The findings this phase discharges
- `.planning/REQUIREMENTS.md` § Envelope Boundary Agreement — BOUNDARY-01, BOUNDARY-02, BOUNDARY-03,
  and § Out of Scope, which names the boundaries this milestone's shape makes newly tempting to cross
- `.planning/ROADMAP.md` § Phase 10 — the goal and the three success criteria, plus § Standing Scope
  Constraint and § Standing Operational Hazard
- `.planning/milestones/v2.0-MILESTONE-AUDIT.md` § GAP-1 (`:143-176`) — the four-row divergence table
  this phase closes, **and its correction to the checker's evidence**: corrupting `identity` or
  `citations` on AA4 does *not* yield `RECOMMENDATION_PREPARED`; against the real portfolio those
  mutations leave the outcome `BLOCKED` with 3 refusals. The asymmetry is observable only on a
  synthetic stream that would otherwise be clean. This is a latent design-scope asymmetry, not a live
  fail-open — plans must not overstate it
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-VERIFICATION.md` — verifier
  **W-2** (frontmatter `:25-35`, body `:312-314`): the measured fact that with a synthetically durable
  anchor, ruby returns no refusal for `CERTIFIED` / `BLOCKED` / `FAILED` / `expired` alike
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-REVIEW.md` § Remediation Status
  — the CR-01 / CR-02 / CR-03 shape D10-01 and D10-02 mirror
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md` Finding 1 — why
  "never raises" and "fails closed" are different properties, and the carried-forward clause

### The code surface this phase edits
- `src/hayes_verify/portfolio_coverage_matrix.py` — `_envelope_boundary_ok` (`:134-154`),
  `_identity_is_the_five_kind_covering` (`:113-131`), `_build_column` (`:157-205`, note the
  `presence_by_label` KeyError at `:170` that D10-01 turns on)
- `src/hayes_verify/portfolio_certification_gate.py` — `_certification_refusal_for_stream`
  (`:160-270`), `BLOCKING_RECORDED_STATUS` (`:118-122`), `_REQUIRED_ENVELOPE_KEYS` (`:155-157`)
- `tests/test_portfolio_certification_gate.py:643-659` — `_clean_envelope`, the fixture D10-16 repairs

### The schemas (read, never edited — D10-15)
- `schemas/stream_portfolio_envelope.schema.json` — the 12 required top-level fields; D10-03's 8-vs-4
  split is derived from this file's `required` array (`:8-21`)
- `schemas/portfolio_certification_outcome.schema.json` — the five-member reason-code enum
  (`:53-61`) D10-02 keeps intact, and its negative controls
- `schemas/portfolio_coverage_matrix.schema.json`

### The test machinery this phase copies
- `tests/test_portfolio_phase_governance.py` — D9-05's verdict-token sweep (`:374-485`): the four
  fragment tuples (`:391-394`), `_assembled_verdict_tokens`, the two file-surface derivations, and the
  arithmetic AST gate whose `_ArithmeticVisitor` shape D10-06 copies
- `tests/test_portfolio_purity.py` — the two closure pins per module that D10-05 preserves untouched
- `tests/test_portfolio_coverage_matrix.py` — `test_a_malformed_envelope_is_refused_rather_than_raising`
  and `test_the_matrix_tables_match_the_adapters`

### Governing project rules
- `CLAUDE.md` — § Threat models (a `mitigate` row must name its enforcing check), § Environment
  invariants (**always `./.venv/Scripts/python.exe`, never bare `python`** — T-1-28, measured; and the
  protected-worktree rule T-1-11: no `git clean`/`reset`/`stash`/`checkout --`, no `ruff check --fix`,
  no repo-wide `ruff check src tests`), § Critical anti-patterns
- `.planning/PROJECT.md` § Key Decisions — in particular the two rows marked ⚠️ Revisit ("the matrix
  reports; the gate decides" and the exact `{__future__, typing}` closure), and the row "'Never
  raises' and 'fails closed' are different properties"
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md` — D9-01 through
  D9-16, especially D9-03 (reporter/decider split), D9-05 (the verdict sweep), D9-07 (transcribed
  values exempt from the sweep), D9-08 (assembled-fragment shape), D9-10 (five reason codes), D9-12
  (namespace), and the copy-and-scope convention it inherits from `06-CONTEXT.md`

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **`_ArithmeticVisitor` / `_TranscriptionValueVisitor`** (`tests/test_portfolio_phase_governance.py`)
  — the AST-visitor shape D10-06's field-set gate copies. Already walks these same two modules.
- **`_assembled_verdict_tokens` and its file-surface derivations** (same file, `:374-485`) — the
  three-leg pin D10-11 builds on; legs (a) and (c) partly exist, leg (b) is new.
- **`_clean_envelope` / `_status_entry` / `_durable_anchor`** (`tests/test_portfolio_certification_gate.py`)
  — the synthetic-envelope builders the new agreement table will build on, after D10-16's repair.
- **`assert_pure` / `import_closure` / `ALLOWED_IMPORTS`** (`tests/test_aa4_launcher_purity.py`) —
  **imported verbatim, never copied.** Both purity pins must still pass unchanged after this phase.

### Established Patterns
- **Duplicate-then-cross-check.** `ENVELOPE_SCHEMA_VERSION`, `STREAM_IDS`, `MODULE_NAME_BY_STREAM` and
  `READ_STATES` are all duplicated across the two modules and cross-checked by a named test, because
  the closure pin forbids importing. D10-05 is a third, deliberate instance of the same discipline —
  and it is the same class Phase 11's CONTROL-01 exists to make genuinely enforced. Whatever Phase 10
  ships here should not be the kind of "cross-check" WARNING-1 found.
- **Pair every absence sweep with a named non-vacuity control** (D9-08, 07-10's five-token gate).
  D10-13 and D10-14 are that rule applied to this phase's three new sweeps.
- **Copy and scope; never widen a prior phase's gate** (`06-CONTEXT.md`). D10-07 honours it for tests;
  D10-16 is the single disclosed exception, and it touches a fixture builder rather than a gate.
- **Ordered refusal with an `isinstance`-guard first**, never raising, mirroring
  `stream_identity_authority.derive_authority_stream`. Both new check sets must keep this shape.

### Integration Points
- Neither module has a seam: both take the three envelopes as plain arguments and neither calls
  `stream_portfolio_reader.read_all_streams`. Composition happens once, at the test tier. Phase 10
  does not change this.
- `stream_portfolio_reader._verify_envelope_provenance` runs *before* either module sees data in the
  real composition. It is **Phase 11's** surface (CONTROL-01) — Phase 10 does not edit it.

</code_context>

<specifics>
## Specific Ideas

- The audit's own recommendation is the phase's shape: "a follow-up pass mirroring the CR-01/02/03
  shape." Plans should read that remediation and mirror it rather than inventing a new form.
- Ruby's real recorded status token is `CERTIFIED`, and that single fact is why
  `BLOCKING_RECORDED_STATUS["ruby"]` is `()`. Any plan proposing to populate it has not read W-2.
- The 8×5 degradation table across two modules is 80 driven cases. Plans should expect the
  parametrization to be the bulk of the new test file, and should state its `-k` counts per D10-17.

</specifics>

<deferred>
## Deferred Ideas

- **A shared `portfolio_envelope_boundary.py` module both decision modules import.** Rejected here
  (D10-05) because it breaks both exact-closure pins. It remains the structurally strongest answer to
  drift, and `PROJECT.md` already flags the exact-closure decision ⚠️ Revisit. If that decision is
  ever revisited — most plausibly alongside Phase 11's CONTROL-02, which is the other requirement the
  same pin constrains — this is the change to make. Not Phase 10's to open.
- **`cross_stream_assertions`, `reasons`, `primary_reason`, `detail`** — the four required envelope
  fields neither module reads, excluded from D10-03's sweep. `cross_stream_assertions` specifically is
  GAP-2's field and belongs to **Phase 11's CONTROL-02**.
- **Making check 4 genuinely reachable for ruby and cpp3.** Not deferred to a later phase — it is
  *declined*, for the reasons in D10-09. Recorded here so a future reader sees it was considered.

</deferred>

---

*Phase: 10-Envelope Boundary Agreement*
*Context gathered: 2026-09-03*
