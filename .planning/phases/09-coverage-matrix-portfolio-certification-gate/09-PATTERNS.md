# Phase 9: Coverage Matrix & Portfolio Certification Gate - Pattern Map

**Mapped:** 2026-09-02
**Files analyzed:** 9 (indicative; planner owns final naming per CONTEXT.md § Claude's Discretion)
**Analogs found:** 9 / 9

## Correction carried from RESEARCH.md (verified independently in this pass)

CONTEXT.md § Canonical References cites `tests/aa4_suite_coverage_analyser.py` +
`tests/test_aa4_suite_coverage.py` as "the `PORT_`-scoped reason-code coverage gate" for D9-12. This
is wrong and **must not be used**. Verified directly:

```python
# Source: tests/aa4_suite_coverage_analyser.py:115-120 [VERIFIED: codebase]
MODULE_REASON_PREFIXES: dict[str, str] = {
    "aa4_github_app_launcher": "LAUNCH_",
    "aa4_live_runtime": "RUNTIME_",
    "aa4_real_evidence": "EVIDENCE_",
    "aa4_run_orchestration": "ORCH_",
}
```

No `PORT_` entry exists anywhere in this dict, and this analyser's `MODULE_ENTRY_POINTS` /
connectedness machinery was purpose-built for the four v1.0 AA4 modules. It does not reach `PORT_`
codes at all today — it is architecturally the wrong file, not merely a file to be careful widening.

**The real `PORT_`-scoped coverage/namespace gate** — the one D9-12 says Phase 9 must copy-and-scope
(never widen) — is `tests/test_stream_phase_governance.py`'s `_declared_port_codes` /
`_PortCodePolarityVisitor` / `_scan_port_code_polarity` / `_phase_test_surface` /
`test_every_declared_port_reason_code_is_driven_by_a_positive_assertion` /
`test_no_adapter_declares_another_streams_reason_code`, scoped to `tests/test_stream_*.py`. Full
excerpts below under **Shared Patterns → PORT_-scoped coverage/namespace gate**.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| coverage-matrix module (e.g. `src/hayes_verify/portfolio_coverage_matrix.py`) | pure decision module | transform (3 envelopes in, matrix dict out) | `src/hayes_verify/stream_identity_authority.py` | exact |
| `schemas/portfolio_coverage_matrix.schema.json` | JSON Schema | request-response (validation) | `schemas/stream_portfolio_envelope.schema.json` | exact |
| certification-gate module (e.g. `src/hayes_verify/portfolio_certification_gate.py`) | pure decision module | transform (3 envelopes in, refusal-only verdict out) | `src/hayes_verify/stream_identity_authority.py` | exact |
| certification gate's own schema | JSON Schema | request-response (validation) | `schemas/stream_portfolio_envelope.schema.json` | exact |
| `tests/test_portfolio_coverage_matrix.py` (module tests + AST/token gates) | test + AST/token gates | batch (static analysis) | `tests/test_stream_phase_governance.py` (`_ArithmeticVisitor`, `_TranscriptionValueVisitor`, `_PortCodePolarityVisitor`) | exact |
| `tests/test_portfolio_certification_gate.py` (module tests + disjointness gate) | test + disjointness gate | batch | `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams` + `tests/test_stream_phase_governance.py` | exact |
| `tests/test_portfolio_certification_record.py` (four-state governance gate) | test, governance-record gate | batch (reads `.planning/` as text) | `tests/test_d8_closure_checkpoint_d4_15.py` | exact |
| certification recommendation document (`RECOMMENDATION ONLY`, e.g. `09-CERTIFICATION-RECOMMENDATION.md`) | governance record | file-I/O (written once, read by gate + human) | `.planning/phases/06-d8-gate-closure/06-SIGNOFF-RECOMMENDATION.md` | exact |
| certification record carrying `RULING NOT PERFORMED` (checkpoint SUMMARY section) | governance record | file-I/O | Phase 6's `06-07-SUMMARY.md` § the D4-15 heading (record shape), policed by `tests/test_d8_closure_checkpoint_d4_15.py` | exact |
| purity test coverage for both new modules (may fold into the two test files above) | test (structural/purity) | batch | `tests/test_stream_adapters_purity.py` | exact |

## Pattern Assignments

### Coverage-matrix module and certification-gate module (pure decision modules)

**Analog:** `src/hayes_verify/stream_identity_authority.py` (272 lines, full read) — CONTEXT.md
names this as the precedent for **both** new modules, and it earns that: it is the only shipped
module in this tree that is (a) pure, (b) consumes envelopes as plain arguments, (c) emits no
envelope of its own, and (d) carries un-prefixed reason constants for exactly the same structural
reason D9-12 gives.

**Module docstring shape to copy** (lines 1-39) — five things every Phase 9 module docstring needs:
purpose in one paragraph naming the requirement it discharges; the exact-closure claim plus a named
citation to both the `assert_pure`-subset test AND the exact-set pin (the WR-03 lesson: a docstring
claiming "exactly" with only a subset check enforcing it is exactly the unenforced-claim pattern
CLAUDE.md forbids); a stated "no seam" rule (D8-13; neither Phase 9 module touches git, disk, or the
clock); a `**Which side of D-05 this module sits on**` subsection (copy verbatim shape, retarget to
the certification gate's own malformed-envelope classification per RESEARCH.md § B.2); and a closing
paragraph stating what the module does *not* form a view about (for Phase 9: the matrix and the gate
both stay inside D7-12/D7-13 — they reference, they never adjudicate a stream's own record).

```python
# Source: src/hayes_verify/stream_identity_authority.py:1-39 [VERIFIED: codebase]
"""The IDENT-03 authority predicate: a pure, capability-free module giving the milestone's hard
boundary a callable form (D8-10).
...
This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_identity_authority_import_closure_is_allowlisted`,
created by plan 08-06 Task 2. `assert_pure` checks a **subset** relation (`tops <= ALLOWED_IMPORTS`)
and so is the weaker half of the word "exactly" above; the exact-set pin is
`::test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules`, added by
08-REVIEW.md WR-03 because the sentence you are reading cited the stronger claim while only the
weaker one was enforced.

Per D8-13, this module declares no seam at all, because it needs none: it is testable without git,
a provider, or the object store. Its two public functions take the claim and/or the envelope as
plain arguments; no `Protocol` is declared here.

**Which side of D-05 this module sits on.** `stream_portfolio_reader.PortfolioStreamSetError`'s own
docstring names the deliberate exception to D-05's classify-never-raise rule: "a structural
programming error at a capability boundary, not a governance condition." A claim citing the wrong
stream's authority is the opposite case -- it is about data ... so it is a governance condition, and
this module classifies. Neither `derive_authority_stream` nor `evaluate_claim` ever raises for a
malformed or contaminating input; each returns a typed, inspectable result instead. ...

This module forms no view about whether any assertion is true. It decides whose authority a claim
rests on, never whether the claim is correct -- reference integrity, not result adjudication
(D7-12, D7-13), applied here to authority binding rather than to citation hashes.
"""
```

**Un-prefixed reason constants — the exact D9-12 precedent** (lines 66-76):

```python
# Source: src/hayes_verify/stream_identity_authority.py:66-76 [VERIFIED: codebase]
# The four refusal reasons. None is `PORT_`-prefixed: these are not stream reason codes, they never
# appear in an envelope, and a `PORT_`-prefixed constant in a `stream_`-stemmed file would fall
# inside the reach of this phase's reason-code coverage and namespace gates, which this module must
# not join -- it is not a stream adapter and emits no envelope.
CLAIM_AUTHORITY_STREAM_UNKNOWN: Final[str] = "CLAIM_AUTHORITY_STREAM_UNKNOWN"
CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE: Final[str] = "CLAIM_ENVELOPE_AUTHORITY_UNDERIVABLE"
CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED: Final[str] = (
    "CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED"
)
CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION: Final[str] = "CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION"
```

Both Phase 9 modules should follow this exact naming shape: an un-prefixed constant family (the
matrix module needs none if D9-03/D9-05 hold — it emits only measured-equality-pinned enum values,
no reason codes; the certification gate needs D9-10's three refusal reason codes plus, per
RESEARCH.md § B.2/B.3, likely a fourth malformed/schema-version-drift code), each `Final[str]`
whose value equals its own name (the D-16 discipline `test_no_adapter_declares_another_streams_
reason_code` checks with `getattr(module, code) == code`).

**Duplicate-then-cross-check discipline for `STREAM_IDS`/prefix tables** (lines 44-64):

```python
# Source: src/hayes_verify/stream_identity_authority.py:44-64 [VERIFIED: codebase]
STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")

# Duplicated here rather than imported from the three adapters, because importing any adapter (or
# the reader) would break this module's own import closure of exactly `{__future__, typing}`.
# `test_the_stream_tables_match_the_adapters` ... cross-checks all three of these tables against
# the adapters' own constants -- the same duplicate-then-cross-check discipline `PINNED_COMMIT` and
# `ARTIFACT_PATHS` already carry on every stream adapter.
MODULE_NAME_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "stream_adapter_aa4",
    "ruby": "stream_adapter_ruby",
    "cpp3": "stream_adapter_cpp3",
}

REASON_PREFIX_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "PORT_AA4_",
    "ruby": "PORT_RB_",
    "cpp3": "PORT_CPP3_",
}
```

RESEARCH.md's Pattern 2 flags a genuine fork here (Assumption A3): a Phase 9 module could instead
*import* `stream_adapter_{aa4,ruby,cpp3}` directly (as `stream_portfolio_reader` does) rather than
duplicating these tables — both are closure-safe, but they are different architectural choices, and
the planner must pick one explicitly rather than drift into it, then write the matching exact-set
closure test (see Purity below).

**Classify, never raise — CR-03's fix, the shape to copy for the malformed-envelope path**
(D9's open question B.2):

```python
# Source: src/hayes_verify/stream_identity_authority.py:139-140 and 208-210 [VERIFIED: codebase]
def derive_authority_stream(envelope: dict) -> str | None:
    if not isinstance(envelope, dict):
        return None
    ...
def evaluate_claim(claim: Claim) -> Verdict:
    ...
    sourced_envelope = (
        claim.sourced_envelope if isinstance(claim.sourced_envelope, dict) else {}
    )
```

Both Phase 9 modules' entry points should follow this exact untrusted-input shape: `isinstance`
guard first, refuse-with-typed-result (never raise) on failure, and a named enforcing test —
`tests/test_stream_identity_authority.py::test_a_malformed_envelope_is_refused_rather_than_raising`
is the test-name pattern to copy (`test_a_malformed_envelope_is_refused_rather_than_raising` for the
certification gate, per RESEARCH.md's own naming recommendation).

**`Claim`/`Verdict` `NamedTuple` shapes** (lines 78-115) — the typed-triple / typed-result idiom to
mirror for the certification gate's own inputs/outputs (an outcome `NamedTuple` or similar carrying
the refusal-only enum member, the reason code, and a `detail` dict of what drove it — mirroring
`Verdict.upheld` / `Verdict.reason` / `Verdict.detail`).

**`derive_authority_stream`'s fail-closed three-signal derivation** (lines 117-190) — the shape any
D9-11 disjointness/authority check inside the certification gate should follow if it needs to derive
which stream an input belongs to: multiple independent signals, `None`/refusal on any disagreement,
never on agreement-by-default.

**`evaluate_claim`'s ordered-refusal shape** (lines 193-272) — checks run in a fixed, justified
order, each returning at first refusal with a distinct named reason; the ordering rationale itself is
documented in-line ("Check 3 is deliberately ordered before check 4 ... a verdict that names the
generic divergence when the specific substitution is present would be a less useful record"). D9-10's
three CERT-02 refusal conditions should be checked in a similarly fixed, documented order inside the
certification gate.

**`evaluate_claim`/`derive_authority_stream` are what D8-10 built for Phase 9 to *consume*, not
reimplement** — if the certification gate's own logic needs an authority-substitution check, call
`stream_identity_authority.evaluate_claim` / `derive_authority_stream` directly rather than
rederiving the same three-signal agreement rule. Importing this sibling module is closure-safe (it is
itself pinned to `{__future__, typing}`), but changes what the certification gate's own `import_
closure` walks into — see Purity below for the corresponding exact-set-pin nuance.

---

### `schemas/portfolio_coverage_matrix.schema.json` and the certification gate's own schema

**Analog:** `schemas/stream_portfolio_envelope.schema.json` (308 lines, full read) — the schema shape
every schema in this repo already follows, and the one CONTEXT.md names directly.

**Root shape to copy** (lines 1-22): `additionalProperties: false` at the root, an explicit
`required` array naming every top-level key, `$schema`/`$id`/`title`/`description` at the top with a
substantive `description` recording the schema's own compatibility statement (the model: state what
changed, cite the producing code path, state what a consumer may therefore assume).

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/stream_portfolio_envelope.schema.json",
  "title": "Stream portfolio envelope",
  "description": "...",
  "type": "object",
  "additionalProperties": false,
  "required": [ "schema_version", "module", "stream_id", ... ],
  "properties": { "schema_version": { "const": "1.1.0" }, "stream_id": { "enum": ["aa4","ruby","cpp3"] }, ... }
}
```

**Measured-equality enum pin, D9-05's positive leg, verbatim shape** (`schema_version`, `stream_id`,
`read_state`, `presence` at lines 23-26, 262-263) — every cell/outcome value the matrix or gate
schema pins must use `const` (single value) or `enum` (small closed set), never a permissive `type:
string`. D9-05 requires these enum sets to be asserted with `==` in the *test* layer too (see Shared
Patterns below), not just declared in the schema.

**`$defs` + `contains`/`minContains`/`maxContains` discipline** (lines 111-144,
`identity_covering_the_five_kinds`):

```json
"identity_covering_the_five_kinds": {
  "type": "array",
  "minItems": 5,
  "maxItems": 5,
  "allOf": [
    { "contains": { "type": "object", "required": ["label"], "properties": { "label": { "const": "target" } } },
      "minContains": 1, "maxContains": 1 },
    ... four more, one per identity kind ...
  ]
}
```

This is the shape to copy if either new schema needs to assert "exactly one of each labelled kind"
over an array — e.g. if the matrix's per-stream cell structure mirrors the envelope's five-kind
identity array. Every `contains` arm here exists *because* a weaker `minItems`/`maxItems`-only
version (CR-04) admitted a duplicated-and-dropped-kind shape that validated cleanly — the negative
control for any such arm the planner writes must be a fixture proving the weaker shape would have
passed.

**`allOf`/`if`/`then` state-to-reason coupling** (lines 56-110) — the shape to copy if either new
schema needs to couple one field's value to another's shape (e.g. the certification gate's schema
coupling `outcome: BLOCKED` to a required, non-null `reason` field, or D9-09's fixture-only-arm
condition to a required disclosure field).

**Every `$defs` sub-object description names its own negative control by test name** (e.g. lines 79,
113, 269) — this is the CLAUDE.md discipline applied inside a schema file: a schema `description`
asserting a constraint is checked cites the exact test that proves rejection fires. Both new Phase 9
schemas should do the same for every `additionalProperties: false` and every enum pin.

---

### `tests/test_portfolio_coverage_matrix.py` — module tests + D9-05's AST/token gates

**Analog 1 (structure/AST-gate shape):** `tests/test_stream_phase_governance.py` (1102 lines; read
extensively — module docstring lines 1-70, `_ArithmeticVisitor`/`_TranscriptionValueVisitor` at
lines 798-895, exemption map at 1019-1043).

**Module docstring's justification for a phase-scoped copy, not a widened prior gate** (lines 1-10):

```python
# Source: tests/test_stream_phase_governance.py:1-10 [VERIFIED: codebase]
"""Phase 7's own governance surface -- the phase-scoped analog of Phase 5's suite-wide sweeps.

**Why this file exists.** `tests/test_aa4_suite_offline.py::_is_aa4_suite_member` (and the other
three Phase-5 sweeps it shares its derivation shape with) scope to filenames starting with `aa4_`
or `test_aa4_`. Phase 7's own files are deliberately named with a `stream_` stem instead (per
06-CONTEXT.md's "copy and scope to the phase, do not widen a prior phase's gate" convention...),
which means none of those four sweeps reaches this phase's surface at all -- no existing gate
confines it. Copying the sweep's *mechanism* and scoping it to this phase's own `stream_*` surface,
rather than widening Phase 5's already-closed gate, is this repository's standing convention...
"""
```

Phase 9's own test files are named `test_portfolio_*` (or similar, per the planner's discretion) —
the same reasoning applies again one layer down: no existing gate's glob reaches a `portfolio_*`
stem, so Phase 9 must copy-and-scope its own AST gate rather than assume any existing sweep applies.

**The `_ArithmeticVisitor` shape for D9-02/T-9-b's anti-AVERAGED gate** (lines 798-850, full class) —
copy this class verbatim in structure, walking `BinOp`/`AugAssign`/forbidden-callee `Call` nodes,
tracking an enclosing-function-name stack, recording `(enclosing_function, kind, operator_or_callee)`
tuples. Pair with an equality-pinned exemption map (`_ARITHMETIC_EXEMPTIONS`, lines 1019-1043) —
empty `{}` is the expected value if the matrix module contains no legitimate arithmetic, and the test
must still assert `findings == _ARITHMETIC_EXEMPTIONS` by equality so a first offender is caught
immediately rather than silently exempted.

**The `_TranscriptionValueVisitor` shape for a "cells are carried, not computed" gate** (lines
852-895, full class) — if the matrix's per-cell shape is a dict literal with recognizable keys (as
the envelope's `stream_recorded_state`/`identity` entries are, keyed on `declared_by`/`field_path`),
this exact visitor shape (walk `ast.Dict` literals, find the `"value"`-keyed pair, assert it is a
bare `ast.Name` or explicit `None` constant) is the precedent to copy and retarget at the matrix's own
cell-construction shape.

**Non-vacuity control, mandatory, built from a synthetic string at call time** (lines 898-916 excerpt
above under `test_the_arithmetic_visitor_fires_on_synthetic_offenders`) — every AST visitor above
must be proven to fire against a synthetic in-test source string *before* it is trusted against real
Phase 9 source, per CLAUDE.md's threat-model rule.

**Analog 2 (D9-05's absence sweep for portfolio-verdict vocabulary):** the assembled-fragment
non-vacuity shape at `tests/test_stream_phase_governance.py:670-751` — see Shared Patterns below
(shared with the certification-record anti-fabrication leg).

---

### `tests/test_portfolio_certification_gate.py` — module tests + D9-11's disjointness gate

**Analog 1 (the shipped three-way disjointness test to extend to a fourth vocabulary):**
`tests/test_stream_portfolio_reader.py:210-223`, full function, already excerpted above under
Shared Patterns → PORT_ vocabulary disjointness. D9-11 requires the certification gate's own reason
set added as a fourth set, asserted disjoint from the union of the other three **in both
directions**.

**Analog 2 (D9-09's fixture-only-arm three-part shape):**
`tests/test_stream_identity_authority.py:4-34` (per RESEARCH.md Pitfall 4's citation — read this
section directly before writing D9-09's control; the three parts are: (1) written ruling in the
module's own docstring naming the arm as fixture-only; (2) a non-vacuity test proving the fixture
arm can fire; (3) a test asserting the real condition — AA4 recorded `BLOCKED` — holds *today*, so
the day it changes the gate turns red). Part 3 is the one RESEARCH.md flags as most likely to be
skipped ("it feels redundant with part 1 — it is not").

**Analog 3 (D9-10's per-condition dedicated driving tests + the `PORT_` coverage-gate shape to
copy-and-scope):** see Shared Patterns → PORT_-scoped coverage/namespace gate, below — same
mechanism, retargeted to Phase 9's own non-`PORT_` prefix.

---

### `tests/test_portfolio_certification_record.py` — the four-state governance-record gate

**Analog:** `tests/test_d8_closure_checkpoint_d4_15.py` (581 lines, full read) — "the four-state gate
D9-13 copies," per CONTEXT.md, in its most-corrected form (Phase 6's, carrying Phase 4's CR-06 fix
and 06-06/06-REVIEW's CR-01/CR-02/CR-03 fixes). This is a governance-record gate: it imports no
`hayes_verify.*` module and reads only `.planning/` documents as text (line 40-41 of its own
docstring makes this explicit — Phase 9's copy should state the same).

**The module docstring's own history, to copy and re-date for Phase 9** (lines 1-42) — records
Phase 1's fabrication, Phase 2's structural rebuild (two permissible SUMMARY states),
Phase 3/D3-29's continuous form plus the explicit fourth `DEFECT` state, and Phase 4's CR-06
loop-skip fix. Phase 9's copy must restate this lineage and add its own scoping sentence naming
Phase 9's own checkpoint heading/judgement, exactly as this file's closing paragraphs do for D4-15
vs. the separate D5-13 file.

**The four marker/heading constants to scope to Phase 9** (lines 54-61):

```python
# Source: tests/test_d8_closure_checkpoint_d4_15.py:51-61 [VERIFIED: codebase]
REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "06-d8-gate-closure"

CHECKPOINT_TASK_MARKER = "checkpoint:human-verify"
RULING_HEADING = (
    "## Checkpoint — D4-15 re-presentation at GATE-02 (blocking human ruling on the Phase 4 write "
    "capability and the PASS-capable aggregation)"
)
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"
```

Phase 9's copy needs `PHASE_DIR` retargeted to
`.planning/phases/09-coverage-matrix-portfolio-certification-gate`, and `RULING_HEADING` retargeted
to Phase 9's own checkpoint heading text (D9-14's single, strictly-scoped question). The four marker
literals stay identical — they are the repository-wide convention, not phase-specific.

**`_ruling_section`'s CR-01 bounded-slice fix — copy verbatim, this is the load-bearing correction**
(lines 112-139): bounds the ruling section at the *next* `## ` heading rather than slicing to
end-of-file. Without this, a sibling judgement's verbatim response or a later `## Verification`
section can leak into this judgement's own classification. Phase 9 likely has only one checkpoint
judgement (D9-16 explicitly does not re-open D4-15/D5-13/D7-02), but the bounding is still required
protection against a future `## ` section in the same SUMMARY.

**`_marker_line_present`'s CR-02 fix — "own line, not substring"** (lines 142-159): `VERBATIM_MARKER`
must open a line of its own, never merely appear as a substring inside prose *about* the marker.

**`_has_nonempty_line_after`'s CR-03 fix — bounded to the marker's own paragraph** (lines 162-184):
stops scanning at the next Markdown heading, so an unrelated later section's non-blank line can never
satisfy "the developer wrote something after the marker."

**`_summary_state`'s four-state classifier — copy verbatim in structure** (lines 187-213): `RULED` /
`"NOT PERFORMED"` / `"PARTIAL"` / `"DEFECT"`, with `DEFECT` covering every combination that is
neither a genuine ruling nor a genuine decline (heading absent; heading present but no marker
follows; both markers without `PARTIAL_MARKER`; a marker present with no non-empty line following
it).

**CR-06's loop-skip fix — the exact structure to copy, mandatory** (lines 314-397, especially
322-351 and 393-397):

```python
# Source: tests/test_d8_closure_checkpoint_d4_15.py:332-351, 393-397 [VERIFIED: codebase]
unexecuted: list[str] = []
defects: list[str] = []
for plan_path in _checkpoint_plans():
    summary_path = plan_path.with_name(plan_path.name.replace("-PLAN.md", "-SUMMARY.md"))
    if not summary_path.is_file():
        unexecuted.append(summary_path.name)
        continue
    text = summary_path.read_text(encoding="utf-8")
    if _summary_state(text) == "DEFECT":
        missing = []
        if VERBATIM_MARKER not in text:
            missing.append(VERBATIM_MARKER)
        if NOT_PERFORMED_MARKER not in text:
            missing.append(NOT_PERFORMED_MARKER)
        defects.append(f"{summary_path.name} (missing/malformed marker(s): {missing})")
assert defects == [], (...)

# ... seven non-vacuity controls run unconditionally here ...

# Only now -- after every plan has been classified and every non-vacuity control has run --
# does an absent SUMMARY produce a skip (CR-06). Last, never first.
if unexecuted:
    pytest.skip(f"unexecuted checkpoint plan(s), no SUMMARY yet: {unexecuted}")
```

The rule this encodes: **never call `pytest.skip` inside the `for` loop.** Collect `unexecuted` into
a list, assert every `DEFECT` unconditionally across the *whole* loop, run every non-vacuity control
unconditionally after the loop, and only then — last, never first — skip if anything was unexecuted.
`test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary` (lines 252-308) is
the regression test proving this fix; Phase 9's copy should carry an equivalent regression test
against its own retargeted constants.

**Seven non-vacuity controls, one per state plus the four DEFECT sub-shapes** (lines 353-391) — copy
this control block's structure; it is what makes the four-state classification a *proven* classifier
rather than an assumed one.

**Non-vacuity for the whole module — "at least one checkpoint plan exists"**
(`test_phase_contains_at_least_one_checkpoint_plan`, lines 235-246) — without this, a deleted
checkpoint task would make the main gate pass vacuously by iterating nothing.

**The anti-fabrication sweep over `_APPROVAL_ASSERTION_WORDS`** (lines 63-93, 403-496) — a second,
independent leg from the four-state classifier, sweeping every `*-SUMMARY.md` in the phase directory
for an approval asserted in prose *without* the verbatim marker. Copy the eleven-word list and its
WR-06 rationale (documented in-line: why `rul` alone is excluded — it matches the genuine decline
phrasing "rather than rule on the substance"). `test_the_approval_needles_each_fire` (lines 446-496)
is the proof-not-assertion control every needle must pass, in both directions (fires with no marker,
does not fire with the marker present).

---

### Certification recommendation document (`RECOMMENDATION ONLY`)

**Analog:** `.planning/phases/06-d8-gate-closure/06-SIGNOFF-RECOMMENDATION.md` (165 lines, full
read) — "the form D9-14's prepared recommendation takes," per CONTEXT.md, and RESEARCH.md's
Assumptions Log/Architecture Diagram both cite its six-section shape directly.

**Section skeleton to copy (six sections, in this order):**

```markdown
# Phase 6 — prepared sign-off — **RECOMMENDATION ONLY**

> ## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT
>
> This is an agent-prepared recommendation, authored <DATE>. Per `CLAUDE.md` § Human
> checkpoints, an agent **may prepare a recommendation; it may not rule, and it may not record a
> ruling that was not given.** ...
> The decision belongs to the plan author or the developer. If it is not made, the correct record is
> that it has not been made.

---

## 1. What is actually true today, re-measured rather than restated
[table of re-measured facts, each with a measured command + result, never restated from a prior doc]

## 2. [phase-specific framing section — Phase 6's names "the two unticked boxes"]

## 3. What still is not true, and I recommend fixing before the flip / ruling
[named findings, each traceable to a source]

## 4. Recommendation
**[one-line directive]**
[numbered concrete steps]
**Why [the recommended action].** ...
**Why not [the recommended action], unconditionally.** ...

## 5. Proposed replacement text for § Sign-Off / § Certification
**Adopt only if you rule. [Action] is the ruling.**
```markdown
[the exact replacement block the developer may paste in verbatim, adopt, amend, or decline]
```

## 6. What I did not do
[explicit negative list: no box ticked, no field written, no ruling recorded — closes with the
document's own honesty check]
```

**§ 1's re-measured-not-restated discipline** (lines 15-27) is the single most load-bearing pattern:
every fact is re-measured under `./.venv/Scripts/python.exe` at authoring time, with the interpreter
binding preflighted, never quoted from an older document. Phase 9's recommendation must re-measure
its own facts the same way (current pytest count, current AA4 `BLOCKED` state, current worktree
baseline) rather than restating figures from CONTEXT.md/RESEARCH.md.

**§ 6's "what I did not do" closing list** (lines 160-165) is the anti-fabrication half made
explicit in prose, mirroring the anti-fabrication *code* gate: "I did not tick a box, set `status:`,
edit § Sign-Off, or modify any row cell." Phase 9's document should close the same way, naming
exactly what code-tier or governance-tier action it deliberately withheld.

---

### Certification record carrying `RULING NOT PERFORMED` (the checkpoint SUMMARY's own section)

**Analog:** Phase 6's `06-07-SUMMARY.md` § the D4-15 heading — the *shipped instance* of the record
shape `test_d8_closure_checkpoint_d4_15.py` polices (not separately excerpted above; the test file's
own docstring and `test_the_real_phase_six_summary_records_no_ruling_on_this_judgement`, lines
559-581, describe its exact content: `RULING_HEADING` followed by `NOT_PERFORMED_MARKER` and a
reason, nothing else in the section). D9-13 requires the identical shape: the literal
`RULING NOT PERFORMED` marker under Phase 9's own distinct heading, with a non-empty reason line
following it and no `DEVELOPER RESPONSE (VERBATIM):` marker unless a genuine response was given.

---

### Purity test coverage for both new modules

**Analog:** `tests/test_stream_adapters_purity.py` (192 lines, full read) — "the shape of applying
`assert_pure` to a module," and the exact-set pin WR-03 added.

**The exact verbatim import — D9-04 requires importing, never copying** (line 39):

```python
# Source: tests/test_stream_adapters_purity.py:39 [VERIFIED: codebase]
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure
```

Every Phase 9 purity test file must carry this exact import line.

**`assert_pure`'s own definition, for reference (never reimplement)**
(`tests/test_aa4_launcher_purity.py:144-151`):

```python
# Source: tests/test_aa4_launcher_purity.py:144-151 [VERIFIED: codebase]
def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```

Note `assert_pure` checks only a **subset** relation (`tops <= ALLOWED_IMPORTS`). A docstring
claiming the closure is "exactly" `{__future__, typing}` needs the second, exact-set assertion below
too, or it repeats the WR-03 gap.

**The `test_the_helpers_are_imported_not_copied` guard** (lines 57-72) — an assembled-fragment
check (`def_keyword + helper_name not in source`) proving the purity test file imports `assert_pure`
and `import_closure` rather than pasting local copies. Phase 9's purity test file(s) should carry an
equivalent guard, or rely on this same test if it is extended to also check Phase 9's file(s)
(planner's call — copying the guard into Phase 9's own file is the safer, non-widening default).

**Per-module named closure test, one function per module (not parametrized)** (lines 78-105) — the
exact-set closure pin pattern to copy twice, once per new Phase 9 module:

```python
# Source: tests/test_stream_adapters_purity.py:96-105, 120-138 (composited) [VERIFIED: codebase]
def test_stream_identity_authority_import_closure_is_allowlisted():
    """... proved by `assert_pure` imported verbatim (D8-13)."""
    assert_pure(
        SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority"
    )

def test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules():
    """08-REVIEW.md WR-03's enforcing check. ... The exact-set pin lived only in [a shared
    parametrized test], whose ADAPTERS tuple was not extended when the new pure module was added,
    so the module got the weaker check while its docstring cited the stronger claim.
    """
    tops, dynamic = import_closure(
        SRC / "stream_identity_authority.py", "hayes_verify.stream_identity_authority"
    )
    assert tops == frozenset({"__future__", "typing"}), sorted(tops)
    assert dynamic == [], dynamic
```

Both Phase 9 modules need this **pair** of tests each (subset via `assert_pure`, plus the exact-set
pin via direct `import_closure` comparison) — not one or the other. If a Phase 9 module imports
`stream_identity_authority` as a first-party sibling (RESEARCH.md Assumption A3), the exact-set pin
still holds (`{__future__, typing}`) because that sibling is itself pinned to the same set — but the
docstring's "exactly" claim and this test's own comment should say so explicitly, rather than
silently relying on transitivity.

**The mandatory non-vacuity control for the purity gate itself**
(`test_the_purity_gate_rejects_the_reader`, lines 184-192) — `assert_pure` must be shown to reject
something genuinely impure. If Phase 9 writes any impure helper/script at all (RESEARCH.md's
Anti-Patterns section says it should not need one), an equivalent non-vacuity control is required;
if Phase 9 has no impure module of its own, this control can cite the existing reader/provider
non-vacuity proof already shipped rather than duplicating it.

## Shared Patterns

### PORT_-scoped coverage/namespace gate — copy-and-scope, never widen (D9-12)

**Source:** `tests/test_stream_phase_governance.py:297-459` (full read)
**Apply to:** `tests/test_portfolio_certification_gate.py`'s own coverage assertion over its
non-`PORT_` reason namespace, and its bidirectional disjointness test (D9-11).

**Do NOT use `tests/aa4_suite_coverage_analyser.py`** — confirmed independently in this pass (see
correction note at top of this document) to have zero `PORT_` awareness; it is scoped to
`LAUNCH_`/`RUNTIME_`/`EVIDENCE_`/`ORCH_` only.

```python
# Source: tests/test_stream_phase_governance.py:297-304 [VERIFIED: codebase]
def _declared_port_codes() -> frozenset[str]:
    """The union of the three adapters' own `PRIMARY_REASON_PRECEDENCE` tuples -- never a
    hand-written list."""
    codes: set[str] = set()
    for module in _ADAPTER_MODULES:
        codes |= set(module.PRIMARY_REASON_PRECEDENCE)
    return frozenset(codes)
```

```python
# Source: tests/test_stream_phase_governance.py:327-373 [VERIFIED: codebase]
class _PortCodePolarityVisitor(ast.NodeVisitor):
    """Walks a module's AST recording, for every `PORT_`-prefixed name referenced inside an
    `ast.Compare` node, whether that occurrence's comparison is positive (Eq/In, outside any Not)
    or negative (NotEq/NotIn, or inside a Not). Reproduces, in miniature and scoped to this phase,
    the polarity rule the suite-wide analyser applies; deliberately does not reproduce that
    analyser's entry-point-driving / connectedness rule (CR-01/CR-G01) -- this gate's own scope is
    narrower."""
    # ... (see full read for visit_UnaryOp / visit_Compare bodies) ...

def _scan_port_code_polarity(source_text: str) -> tuple[frozenset[str], frozenset[str]]:
    tree = ast.parse(source_text)
    visitor = _PortCodePolarityVisitor()
    visitor.visit(tree)
    return frozenset(visitor.positive), frozenset(visitor.negative)
```

```python
# Source: tests/test_stream_phase_governance.py:376-427 [VERIFIED: codebase]
def _phase_test_surface() -> tuple[Path, ...]:
    """Every `tests/test_stream_*.py` file, sorted, derived from the tree rather than a
    hand-written enumeration."""
    tests_dir = REPO_ROOT / "tests"
    discovered = [
        path for path in sorted(tests_dir.glob("test_stream_*.py"))
        if path.is_file() and not any(part in _IGNORED_DIRS for part in path.parts)
    ]
    assert discovered, "phase test surface derivation found nothing -- vacuous derivation"
    return tuple(discovered)

def test_every_declared_port_reason_code_is_driven_by_a_positive_assertion():
    """A code named only under a negated assertion has not been driven; it has been mentioned."""
    declared = _declared_port_codes()
    assert declared, "... vacuous gate"
    assert len(declared) == 28, (...)  # exact count pin, per-repo measured value

    # Mandatory non-vacuity control: synthetic positive/negative sources, never the real surface.
    positive_source = "assert result == PORT_SYNTHETIC_CONTROL\n"
    negative_source = "assert result != PORT_SYNTHETIC_CONTROL\n"
    ...

    all_positive, all_negative = set(), set()
    for path in _phase_test_surface():
        positive, negative = _scan_port_code_polarity(path.read_text(encoding="utf-8"))
        all_positive |= positive
        all_negative |= negative

    undriven = sorted(declared - all_positive)
    assert not undriven, (...)
    negative_only = sorted((all_negative - all_positive) & declared)
    assert negative_only == [], (...)
```

**Retarget for Phase 9:** replace `_declared_port_codes`'s adapter-derived union with a
Phase-9-owned constant set (the certification gate's own reason codes); replace `_phase_test_surface`'s
`test_stream_*.py` glob with a `test_portfolio_*.py` glob (or whatever stem the planner picks);
keep the positive/negative synthetic non-vacuity control identical in shape. This directly
implements D9-12's "Phase 9 owning its own coverage assertion... a code named only under a negated
assert counts as `negative_only`, never covered."

### Vocabulary disjointness (D9-11), the shipped three-way test extended to a fourth vocabulary

**Source:** `tests/test_stream_portfolio_reader.py:210-223`, full function
**Apply to:** `tests/test_portfolio_certification_gate.py`'s bidirectional disjointness test.

```python
# Source: tests/test_stream_portfolio_reader.py:210-223 [VERIFIED: codebase]
def test_the_reason_vocabularies_do_not_overlap_across_streams():
    """D7-07's namespace separation: a Ruby code appearing in an AA4 envelope becomes detectable
    by pattern rather than by inspection."""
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

D9-11's extension adds the certification gate's own reason set as a fourth, and must be
**bidirectional**: no certification code appears in any adapter's `PRIMARY_REASON_PRECEDENCE` (the
shape above already proves this direction once the fourth set is added to the pairwise checks), and
— the direction the shipped test does not currently need, because it only ever compared three
`PORT_`-prefixed sets — no adapter code is a member of the certification gate's own outcome/reason
enum (asserted the same way, `isdisjoint`, plus the certification set's own non-`PORT_`-prefix
assertion in place of a `startswith("PORT_...")` line).

### Anti-fabrication token gate with mandatory assembled-fragment non-vacuity control (D9-08, T-7-18)

**Source:** `tests/test_stream_phase_governance.py:670-751`, full section
**Apply to:** D9-05's absence sweep for portfolio-verdict vocabulary (`PASS`, `FAIL`, `APPROVED`,
`CERTIFIED`), and D9-15's anti-fabrication leg over the certification record.

```python
# Source: tests/test_stream_phase_governance.py:677-696 [VERIFIED: codebase]
_APPROVAL_WORD_FRAGMENTS: tuple[str, ...] = ("appro", "v", "ed")
_DECLINE_WORD_FRAGMENTS: tuple[str, ...] = ("decl", "in", "ed")
_RULED_WORD_FRAGMENTS: tuple[str, ...] = ("rul", "ed")
_VERBATIM_HEADING_FRAGMENTS: tuple[str, ...] = ("DEVELOPER RESPONSE (", "VERBATIM", ")")
_NOT_PERFORMED_MARKER_FRAGMENTS: tuple[str, ...] = ("RULING", " NOT ", "PERFORMED")

def _assembled_ruling_marker_tokens() -> tuple[str, ...]:
    """Join each fragment tuple above at call time, returning the five tokens a genuine ruling
    record would carry ... None of the five appears contiguously anywhere else in this module's
    own source."""
    return (
        "".join(_APPROVAL_WORD_FRAGMENTS),
        "".join(_DECLINE_WORD_FRAGMENTS),
        "".join(_RULED_WORD_FRAGMENTS),
        "".join(_VERBATIM_HEADING_FRAGMENTS),
        "".join(_NOT_PERFORMED_MARKER_FRAGMENTS),
    )
```

```python
# Source: tests/test_stream_phase_governance.py:712-751 [VERIFIED: codebase]
def test_the_anchor_recommendation_records_no_ruling():
    """... Mandatory non-vacuity control (CLAUDE.md's threat-model rule): the same detector is first
    driven against a synthetic string built here, in the test body, containing every one of the
    five assembled tokens -- proving the detector can actually fire -- before it is trusted to
    assert an absence in the real document. An absence gate whose detector was never shown to work
    is a gate that cannot fail."""
    tokens = _assembled_ruling_marker_tokens()
    assert len(tokens) == 5, (...)

    synthetic_offender = (
        "This synthetic control sentence exists only to prove the detector fires. It states the "
        f"outcome was {tokens[0]} by the reviewer, ..."
    )
    for token in tokens:
        assert token in synthetic_offender, (...)
    assert _contains_a_ruling_marker(synthetic_offender), (...)

    assert _ANCHOR_RECOMMENDATION_PATH.is_file(), (...)
    real_text = _ANCHOR_RECOMMENDATION_PATH.read_text(encoding="utf-8")
    assert not _contains_a_ruling_marker(real_text), (...)
```

**Retarget for D9-05:** build the fragment tuples from `PASS`, `FAIL`, `APPROVED`, `CERTIFIED` split
across module-level constants (each split so no fragment alone is a contiguous match, and the joined
string never appears contiguously in the gate's own source), scan Phase 9's own module source +
schema + matrix structural keys/labels (never transcribed cell values, per D9-07), and run the
identical synthetic-offender-first-then-real-surface non-vacuity ordering.

**Retarget for D9-15's certification-record leg:** apply the identical five-token detector (or a
subset scoped to the record's own vocabulary) to the certification recommendation document and the
`RULING NOT PERFORMED` record, exactly as `test_the_anchor_recommendation_records_no_ruling` applies
it to `06-*-ANCHOR-RECOMMENDATION.md`'s analog.

### Measured equality, never containment — the discipline every enum/allowlist/exemption pin follows

**Sources:**
```python
# Source: tests/test_stream_mutation_proof.py:438 [VERIFIED: codebase, cited in RESEARCH.md]
assert ALLOWED_GIT_VERBS == measured_allowlist, (
    f"ALLOWED_GIT_VERBS drifted from its measured value: {sorted(ALLOWED_GIT_VERBS)}"
)
```
```python
# Source: tests/test_stream_phase_governance.py:1066-1071 [VERIFIED: codebase]
assert findings == _ARITHMETIC_EXEMPTIONS, (
    f"arithmetic findings drifted from the pinned exemption map. "
    f"Newly found or widened: "
    f"{ {k: v for k, v in findings.items() if _ARITHMETIC_EXEMPTIONS.get(k) != v} }; "
    f"missing (pinned but not found): "
    f"{ {k: v for k, v in _ARITHMETIC_EXEMPTIONS.items() if findings.get(k) != v} }"
)
```
**Apply to:** D9-05's positive schema-enum leg (`enum` sets asserted with `==`), D9-06's outcome
enum (`{BLOCKED, RECOMMENDATION_PREPARED}` asserted `==`, never `in`), D9-12's declared-code-count
pin, D9-15's zero-writer assertion. Every one of these must use `==` against a pinned set/dict/int,
never `in`/subset/containment, so a new member added anywhere is caught rather than silently
absorbed.

### Purity import — verbatim, never copied

**Source:** `tests/test_aa4_launcher_purity.py:1-33` (module docstring), `:144-151` (`assert_pure`),
`tests/test_stream_adapters_purity.py:39` (the import line)
**Apply to:** every new Phase 9 purity test.

```python
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure
```

`ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` (`tests/test_aa4_launcher_purity.py:50`).

### D5-16 name-marker collision surface — check before naming any new file

**Source:** `tests/test_aa4_suite_lint.py:673-686` (the eleven markers, `assert len(...) == 11`),
`tests/aa4_suite_structural_map.py:33-38` (the two fixture-directory prefixes, restated and
cross-checked)

```python
# Source: tests/test_aa4_suite_lint.py:673-686 [VERIFIED: codebase]
_PRIOR_PHASE_NAME_MARKERS: tuple[str, ...] = (
    "aa4_ctrl039",
    "aa4_live_runtime",
    "aa4_git_object_provider",
    "aa4_governed_result",
    "aa4_real_evidence",
    "aa4_fixture_evidence",
    "aa4_evidence_contract",
    "aa4_one_run_authorization",
    "aa4_run_orchestration",
    "aa4_run_record_sink",
    "aa4_sealed_run_record",
)
assert len(_PRIOR_PHASE_NAME_MARKERS) == 11
```

Two fixture-directory prefixes: `tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`.

**Apply to:** every new file name this phase introduces (both new `src/hayes_verify/*.py` modules,
both new `schemas/*.json`, all new `tests/test_portfolio_*.py` files, the new
`.planning/phases/09-.../09-CERTIFICATION-RECOMMENDATION.md`-shaped document). None of the
`portfolio_*`/`test_portfolio_*` names under consideration contains any of the eleven substrings
above, and none of Phase 9's file paths falls under either fixture-directory prefix — verified
directly by inspection of the planned name list in CONTEXT.md/RESEARCH.md. RESEARCH.md's own note
stands: the marker-scanning gate globs only `tests/test_aa4_*.py`, so `test_portfolio_*.py` falls
outside that glob today regardless — but avoid the eleven substrings anywhere in a new file name as
a matter of discipline in case that glob is ever widened.

## No Analog Found

None. Every file this phase creates has a strong, CONTEXT.md-cited, independently-verified analog
in the shipped Phase 1-8 surface. This is consistent with RESEARCH.md's own "Don't Hand-Roll"
finding: "every one of Phase 9's hard problems ... already has a shipped, hardened solution
somewhere in Phases 1-8. The actual engineering work in this phase is composition and scoping, not
new algorithms."

## Metadata

**Analog search scope:** `src/hayes_verify/` (stream_identity_authority.py,
stream_portfolio_reader.py, stream_adapter_{aa4,ruby,cpp3}.py — grepped for
`PRIMARY_REASON_PRECEDENCE`), `schemas/` (stream_portfolio_envelope.schema.json), `tests/`
(test_aa4_launcher_purity.py, test_stream_adapters_purity.py, test_stream_portfolio_reader.py,
test_stream_phase_governance.py, test_d8_closure_checkpoint_d4_15.py, aa4_suite_structural_map.py,
test_aa4_suite_lint.py, aa4_suite_coverage_analyser.py, test_aa4_suite_offline.py,
test_aa4_suite_credential_sweep.py), `.planning/phases/06-d8-gate-closure/`
(06-SIGNOFF-RECOMMENDATION.md)

**Files scanned/read directly (full or targeted, non-overlapping):** 15 source/test/schema files
plus both upstream governance documents (09-CONTEXT.md, 09-RESEARCH.md, both full)

**Pattern extraction date:** 2026-09-02

**Environment invariants observed while mapping:** all directory/file reads used absolute paths; no
Python was invoked (read-only static analysis only, per task scope); no source, test, schema, or
planning file was modified — only this PATTERNS.md was written.
