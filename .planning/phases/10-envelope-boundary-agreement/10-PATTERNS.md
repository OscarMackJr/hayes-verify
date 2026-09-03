# Phase 10: Envelope Boundary Agreement - Pattern Map

**Mapped:** 2026-09-03
**Files analyzed:** 5 (2 created, 3 modified)
**Analogs found:** 5 / 5

**Correction note (per orchestrator instruction):** this map follows RESEARCH.md's re-verified line
citations, not CONTEXT.md's. Two material corrections are carried through below:
1. The AST-visitor precedent for D10-06 is `_PortfolioArithmeticVisitor` at
   `tests/test_portfolio_phase_governance.py:761-808` (not `_ArithmeticVisitor`, which lives in
   `tests/test_stream_phase_governance.py:798` and is a different phase's file).
2. The `presence_by_label[label]` KeyError CONTEXT.md's D10-01 cites is at
   `src/hayes_verify/portfolio_coverage_matrix.py:171`, not `:170`.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_portfolio_envelope_boundary_agreement.py` | test | batch (parametrized table) + transform (AST gate) | Four analogs, one per sub-machinery — see below | role-match (composite, no single file covers all four kinds) |
| `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` | config/decision-record (non-code artifact) | n/a | `.planning/phases/09-.../09-REVIEW.md` § Remediation Status (table shape) + `09-CERTIFICATION-RECOMMENDATION.md` (artifact convention) | role-match |
| `src/hayes_verify/portfolio_coverage_matrix.py` (`_envelope_boundary_ok`, `_build_column`) | service (pure decision module) | transform (ordered-refusal predicate over untrusted dict) | itself — sibling function `_certification_refusal_for_stream` is the cross-check pattern; the file's own existing checks are the insertion-point template | exact (editing an existing ordered-refusal function in place) |
| `src/hayes_verify/portfolio_certification_gate.py` (`_certification_refusal_for_stream`) | service (pure decision module) | transform (ordered-refusal predicate over untrusted dict) | itself, following the shape of its own checks 1-5 | exact |
| `tests/test_portfolio_certification_gate.py` (`_clean_envelope` + 2 inline literals) | test (fixture builder) | CRUD-adjacent (fixture construction) | itself — repair in place, extending an existing dict literal | exact |

## Pattern Assignments

### `src/hayes_verify/portfolio_coverage_matrix.py` (service, transform) — D10-01's matrix-side checks

**Analog:** the function's own current body, `_envelope_boundary_ok` (lines 134-154), plus the
sibling gate's stricter equivalents at `portfolio_certification_gate.py:230` and `:263-266` as the
source of the two new checks' *logic* (D10-01 says the matrix gains the gate's stricter checks).

**Module docstring / purity note** (lines 1-19, for context only — do not copy verbatim, this is the
module's own self-description that D10-08 says should be *updated*, not left stale):
```python
# Source: src/hayes_verify/portfolio_coverage_matrix.py:1-19 (verified 2026-09-03)
"""CERT-01's reporting artifact: a pure, capability-free module turning the three shipped
portfolio envelopes into one stream-indexed coverage matrix (D9-01/D9-02/D9-03).
...
This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_portfolio_purity.py::test_portfolio_coverage_matrix_import_closure_is_allowlisted`,
...
```
D10-08's move (already modeled once in the sibling file, see below) is: cite the enforcing test
name, never re-enumerate the checks in prose. Do the same here for the two new checks.

**Imports** (lines 62-64):
```python
# Source: src/hayes_verify/portfolio_coverage_matrix.py:62-64
from __future__ import annotations

from typing import Any, Final
```
No new import is needed for D10-01's two new checks — both new checks are plain `isinstance`/`len`
comparisons, matching the file's existing `{__future__, typing}` closure exactly.

**The ordered-refusal idiom to insert into** (full current body, lines 134-154):
```python
# Source: src/hayes_verify/portfolio_coverage_matrix.py:134-154 (verified 2026-09-03)
def _envelope_boundary_ok(envelope: Any, expected_stream_id: str) -> bool:
    """The ordered refusal checks documented in the module docstring, applied to one envelope.
    Never raises: every read below is guarded by the check immediately before it, mirroring
    `stream_identity_authority.derive_authority_stream`'s own `isinstance`-guard-first shape."""
    if not isinstance(envelope, dict):
        return False
    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return False
    if envelope.get("stream_id") != expected_stream_id:
        return False
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return False
    if envelope.get("read_state") not in READ_STATES:
        return False
    if not _identity_is_the_five_kind_covering(envelope.get("identity")):
        return False
    if not isinstance(envelope.get("citations"), list):
        return False
    if not isinstance(envelope.get("stream_recorded_state"), list):
        return False
    return isinstance(envelope.get("anchor_status"), dict)
```

**Insertion point for D10-01's two new checks:** the current final two lines (`stream_recorded_state`
list check and the bare `anchor_status` dict-type `return`) are exactly where the new,
*stricter* checks replace/extend the weak ones — mirroring the gate's own check ordering (recorded
state/status-count before anchor durability). The gate's equivalents to copy the *logic* from:

```python
# Source: src/hayes_verify/portfolio_certification_gate.py:225-231 (exactly-one-status-entry check
# the matrix currently only checks "is a list" for, at :152)
status_entries = [
    entry
    for entry in stream_recorded_state
    if isinstance(entry, dict) and entry.get("field_path") == RECORDED_STATUS_FIELD_PATH
]
if len(status_entries) != 1:
    return CERTIFICATION_ENVELOPE_MALFORMED
```
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:263-266 (anchor_status member-type
# check the matrix currently only checks "is a dict" for, at :154, then silently coerces at :192-193)
reachable_from_ref = anchor_status.get("reachable_from_ref")
is_ancestor_of_head = anchor_status.get("is_ancestor_of_head")
if not isinstance(reachable_from_ref, bool) or not isinstance(is_ancestor_of_head, bool):
    return CERTIFICATION_ENVELOPE_MALFORMED
```
Translate `return CERTIFICATION_ENVELOPE_MALFORMED` to `return False` for the matrix's boolean
predicate — the matrix's whole function returns `bool`, never a reason code (D9-03: "the matrix
reports; the gate decides").

**Note (research-verified drift):** the `presence_by_label[label]` KeyError this decision references
(the reason "narrow to the intersection" was rejected in D10-01) is at **`_build_column:171`**, not
`:170` as CONTEXT.md states — `:170` builds `presence_by_label`; `:171`'s comprehension is what
subscripts it and raises. Cite `:171` in the plan, not `:170`.

```python
# Source: src/hayes_verify/portfolio_coverage_matrix.py:170-171 (verified 2026-09-03)
presence_by_label = {entry["label"]: entry["presence"] for entry in envelope["identity"]}
identity_presence_value = {label: presence_by_label[label] for label in IDENTITY_LABELS}
```

---

### `src/hayes_verify/portfolio_certification_gate.py` (service, transform) — D10-02's gate-side checks

**Analog:** the function's own current body, `_certification_refusal_for_stream` (lines 160-270),
extending check 1 exactly where its existing shape-checks already live, per D10-02 ("folded into
check 1").

**Constants block** (lines 118-157, showing `BLOCKING_RECORDED_STATUS`, the reason-code constants,
and `_REQUIRED_ENVELOPE_KEYS` — the frozenset D10-06's AST collector must specifically special-case,
per RESEARCH.md's "D10-06 mechanics" point 3):
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:118-157 (verified 2026-09-03)
BLOCKING_RECORDED_STATUS: Final[dict[str, tuple[str, ...]]] = {
    "aa4": ("expired",),
    "ruby": (),
    "cpp3": (),
}

CERTIFICATION_OUTCOMES: Final[frozenset[str]] = frozenset({"BLOCKED", "RECOMMENDATION_PREPARED"})

CERTIFICATION_ENVELOPE_MALFORMED: Final[str] = "CERTIFICATION_ENVELOPE_MALFORMED"
CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED: Final[str] = (
    "CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED"
)
CERTIFICATION_STREAM_UNREADABLE: Final[str] = "CERTIFICATION_STREAM_UNREADABLE"
CERTIFICATION_STREAM_BLOCKED: Final[str] = "CERTIFICATION_STREAM_BLOCKED"
CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE: Final[str] = "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"

CERTIFICATION_REASON_CODES: Final[tuple[str, ...]] = (
    CERTIFICATION_ENVELOPE_MALFORMED,
    CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED,
    CERTIFICATION_STREAM_UNREADABLE,
    CERTIFICATION_STREAM_BLOCKED,
    CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE,
)

_REQUIRED_ENVELOPE_KEYS: Final[frozenset[str]] = frozenset(
    {"schema_version", "stream_id", "module", "read_state"}
)
```

**The ordered-refusal idiom, check 1 (the fold point D10-02 names)** (lines 179-208):
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:179-208 (verified 2026-09-03)
    # Check 1: envelope malformed.
    if not isinstance(envelope, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if any(key not in envelope for key in _REQUIRED_ENVELOPE_KEYS):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if envelope.get("stream_id") != expected_stream_id:
        return CERTIFICATION_ENVELOPE_MALFORMED
    # [comment naming the enforcing tests -- the D10-08 docstring/comment model, see below]
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return CERTIFICATION_ENVELOPE_MALFORMED
    # [comment naming the enforcing tests]
    if envelope.get("read_state") not in READ_STATES:
        return CERTIFICATION_ENVELOPE_MALFORMED

    # Check 2: schema_version drift, before every other field read.
    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED
```
**Insertion point for D10-02's two new checks (`identity` five-kind-covering, `citations` is-a-list):**
inside check 1, alongside the `module`/`read_state` checks above, each followed by a comment in the
same "name the enforcing checks" shape (see D10-08 model below) rather than restated in the module
docstring. The matrix's own existing check is the logic to copy:
```python
# Source: src/hayes_verify/portfolio_coverage_matrix.py:148-151 (the checks the gate is missing)
if not _identity_is_the_five_kind_covering(envelope.get("identity")):
    return False
if not isinstance(envelope.get("citations"), list):
    return False
```
Translate `return False` to `return CERTIFICATION_ENVELOPE_MALFORMED` (D10-02's pinned reason code —
no sixth code). `_identity_is_the_five_kind_covering` itself cannot be imported (breaks the
`{__future__, typing}` exact-closure pin per D10-05) — it must be duplicated into this module, the
same discipline `ENVELOPE_SCHEMA_VERSION`/`STREAM_IDS`/`MODULE_NAME_BY_STREAM`/`READ_STATES` already
follow (see "Duplicate-then-cross-check" under Shared Patterns below).

**D10-08's docstring/comment model — already shipped once in this file, copy this shape exactly**
(lines 186-197, the comment already covering the `module` check):
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:186-197 (verified 2026-09-03)
    # The envelope's own declared producer must be the module MODULE_NAME_BY_STREAM names for the
    # stream being evaluated. Without this the gate's only identity binding was the `stream_id`
    # comparison above, so an envelope declaring one stream's id while carrying another's `module`
    # was evaluated as -- and had its refusal attributed to -- the stream it merely claimed to be
    # (09-REVIEW.md CR-03). This is the read that makes MODULE_NAME_BY_STREAM a control rather than
    # a documented, cross-checked table nothing consults; it is the same check the sibling module
    # applies at portfolio_coverage_matrix.py:144-145, using the same table. Enforcing checks:
    # tests/test_portfolio_certification_gate.py::
    # test_an_envelope_declaring_one_streams_id_and_anothers_module_is_refused (real data),
    # ::test_a_module_that_is_not_the_expected_streams_own_is_refused (five values),
    # ::test_an_envelope_missing_the_module_field_entirely_is_refused, and
    # ::test_each_streams_own_module_name_still_passes_the_binding_check as boundary control.
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return CERTIFICATION_ENVELOPE_MALFORMED
```
The comment names: (1) why the check exists, (2) the prior finding it repairs (cite pattern), (3)
the sibling module's parallel check with a line citation, (4) every enforcing test by name. D10-02's
new checks should each carry the same four-part comment, citing whichever new test names the plan
gives the agreement table / boundary-control tests for `identity` and `citations`.

**The narrower "cite the enforcing test, not the check" comment model** (D10-08's own second example,
lines 236-248 — this is the passage CONTEXT.md's D10-08 explicitly calls "already made this move and
is the model"):
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:236-248 (verified 2026-09-03)
    # Check 5: anchor durability (the B.1 definition of "incomplete" -- read_state RESOLVED, own
    # recorded status not blocking, and the pinned commit reachable from no ref and an ancestor of
    # nothing).
    #
    # B.1's first conjunct (09-04-PLAN.md:107-110's `read_state == "RESOLVED"`) is not restated here
    # because it is already enforced, jointly and exhaustively, by two earlier checks: check 1
    # refuses any token outside READ_STATES, and check 3 returns on the only other member. Control
    # reaches this line only when read_state is exactly "RESOLVED", so a restatement would be a
    # branch no input can drive and no test could cover -- see 09-REVIEW.md CR-01, whose suggested
    # restatement this comment discharges by naming the enforcing checks instead (CLAUDE.md
    # § Threat models: name the executable check, never assert the control in prose). The two checks
    # are driven by ::test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated and
    # ::test_both_enum_members_of_read_state_still_reach_their_own_outcome respectively.
```

---

### `tests/test_portfolio_envelope_boundary_agreement.py` (new, D10-07)

Four distinct machinery kinds; each has its own closest in-tree analog.

#### (a) The 8×5 parametrized degradation table (D10-03/D10-04)

**Analog:** `test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated` and
`test_a_module_that_is_not_the_expected_streams_own_is_refused`
(`tests/test_portfolio_certification_gate.py:710-736`, `:798-818`), plus
`test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable` (`:662-691`) for
the dict-shaped-field variant. All three show this repo's parametrize idiom: single mutation per
case, one assertion per case, a `case` id string in the tuple's first position (so pytest's own
`-k`/failure output identifies exactly which case broke).

```python
# Source: tests/test_portfolio_certification_gate.py:662-691 (verified 2026-09-03)
@pytest.mark.parametrize(
    ("case", "degraded_anchor"),
    [
        ("both_members_absent", {}),
        ("reachable_absent", {"is_ancestor_of_head": False}),
        ("is_ancestor_absent", {"reachable_from_ref": False}),
        ("both_members_none", {"reachable_from_ref": None, "is_ancestor_of_head": None}),
        ("both_members_int_zero", {"reachable_from_ref": 0, "is_ancestor_of_head": 0}),
        ("both_members_strings", {"reachable_from_ref": "false", "is_ancestor_of_head": "false"}),
    ],
)
def test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable(
    case, degraded_anchor
):
    """[docstring naming the prior finding this repairs and its enforcing test]"""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4", anchor=degraded_anchor)
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"an anchor whose durability cannot be determined ({case}) must be refused as malformed, "
        f"never read as durable"
    )
```
```python
# Source: tests/test_portfolio_certification_gate.py:710-736 (verified 2026-09-03)
@pytest.mark.parametrize(
    ("case", "read_state"),
    [
        ("case_drifted", "blocked"),
        ("unrecognised_token", "UNKNOWN"),
        ("empty_string", ""),
        ("null", None),
        ("non_string", 42),
    ],
)
def test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated(case, read_state):
    """[docstring]"""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4")
    envelope["read_state"] = read_state
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"a read_state outside the schema enum ({case}) must be refused as malformed, never "
        f"evaluated as if the stream had been read successfully"
    )
```
```python
# Source: tests/test_portfolio_certification_gate.py:798-818 (verified 2026-09-03)
@pytest.mark.parametrize(
    ("case", "module_value"),
    [
        ("another_streams_module", "stream_adapter_ruby"),
        ("unrecognised_module", "stream_adapter_synthetic"),
        ("empty_string", ""),
        ("null", None),
        ("non_string", 42),
    ],
)
def test_a_module_that_is_not_the_expected_streams_own_is_refused(case, module_value):
    """[docstring]"""
    from hayes_verify.portfolio_certification_gate import _certification_refusal_for_stream

    envelope = _clean_envelope("aa4")
    envelope["module"] = module_value
    assert _certification_refusal_for_stream(envelope, "aa4") == CERTIFICATION_ENVELOPE_MALFORMED, (
        f"a module that is not aa4's own ({case}) must be refused as malformed, never evaluated "
        f"as if it were aa4's"
    )
```
**For D10-05's agreement table specifically:** the new test's parametrize will need one more
dimension than any of the three above (field × mutation-kind, driving *both* predicates and
comparing verdicts, not driving one predicate against one fixed expected code) — the `case` id
convention and single-mutation-per-case discipline carry over directly; the assertion body changes
from "== one reason code" to "the matrix's bool and the gate's None-or-code agree" per D10-05's own
text ("the agreement *is* the test").

#### (b) The AST field-set gate (D10-06)

**Analog:** `_PortfolioArithmeticVisitor` and its driving/reporting functions
(`tests/test_portfolio_phase_governance.py:761-909`) — **not** `_ArithmeticVisitor` (that name is in
`tests/test_stream_phase_governance.py:798`, a different phase's file; see the correction note at
the top of this document).

```python
# Source: tests/test_portfolio_phase_governance.py:761-822 (verified 2026-09-03)
class _PortfolioArithmeticVisitor(ast.NodeVisitor):
    """Walks a module's AST collecting every arithmetic `BinOp`, every arithmetic `AugAssign`, and
    every call whose callee is one of `_FORBIDDEN_PORTFOLIO_CALLEES` ... Each finding is recorded
    as `(enclosing_function_name, kind, operator_or_callee_name)`, tracked with the same
    name-stack-pushed-in-`visit_FunctionDef` shape `_ArithmeticVisitor` uses."""

    def __init__(self) -> None:
        self.found: list[tuple[str, str, str]] = []
        self._function_stack: list[str] = [_PORTFOLIO_ARITHMETIC_MODULE_SCOPE]

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, _PORTFOLIO_ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "BinOp", type(node.op).__name__))
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        if isinstance(node.op, _PORTFOLIO_ARITHMETIC_OPS):
            self.found.append((self._enclosing(), "AugAssign", type(node.op).__name__))
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        callee_name: str | None = None
        if isinstance(node.func, ast.Name) and node.func.id in _FORBIDDEN_PORTFOLIO_CALLEES:
            callee_name = node.func.id
        elif (
            isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "statistics"
        ):
            callee_name = f"statistics.{node.func.attr}"
        if callee_name is not None:
            self.found.append((self._enclosing(), "Call", callee_name))
        self.generic_visit(node)


def _scan_portfolio_arithmetic(source_text: str) -> dict[tuple[str, str], int]:
    """Parse `source_text` and return every finding as a `(enclosing_function_name,
    operator_or_callee_name)` -> occurrence-count mapping for this one source string."""
    visitor = _PortfolioArithmeticVisitor()
    visitor.visit(ast.parse(source_text))
    findings: dict[tuple[str, str], int] = {}
    for enclosing, _kind, name in visitor.found:
        key = (enclosing, name)
        findings[key] = findings.get(key, 0) + 1
    return findings
```
```python
# Source: tests/test_portfolio_phase_governance.py:444-457 (verified 2026-09-03) -- the
# file-surface derivation D10-06's collector reuses (may reuse this exact function -- Phase 10
# is permitted to *read* Phase 9's governance file, just not add new tests to it, per D10-07)
def _portfolio_module_files() -> tuple[Path, ...]:
    files = tuple(sorted(REPO_ROOT.joinpath("src", "hayes_verify").glob("portfolio_*.py")))
    assert files, "portfolio module surface derivation found nothing -- vacuous derivation"
    return files
```
```python
# Source: tests/test_portfolio_phase_governance.py:895-909 (verified 2026-09-03) -- the
# diff-style equality-assertion reporting idiom D10-06's field-set-equality assertion should copy
assert findings == _ARITHMETIC_EXEMPTIONS, (
    f"arithmetic findings drifted from the pinned exemption map. "
    f"Newly found or widened: "
    f"{ {k: v for k, v in findings.items() if _ARITHMETIC_EXEMPTIONS.get(k) != v} }; "
    f"missing (pinned but not found): "
    f"{ {k: v for k, v in _ARITHMETIC_EXEMPTIONS.items() if findings.get(k) != v} }"
)
```
**D10-06's real obligation, not visible in the copy target itself** (from RESEARCH.md's "D10-06
mechanics", enumerated by direct re-read of both modules — the collector must handle 6 distinct
read-forms, not just `envelope.get("x")`):
1. `envelope.get("field_name")` — dominant form.
2. `envelope.get("field_name", default)` on a **nested local**, e.g. `anchor_status.get(...)`
   (matrix `:192`) — receiver is not literally `envelope`.
3. `key not in envelope` membership test against the `_REQUIRED_ENVELOPE_KEYS` frozenset constant
   (gate `:182`) — no `.get()`/subscript at the read site at all; the collector must separately walk
   the frozenset literal or it silently under-counts 4 fields.
4. `.get(...)` result assigned to a destructured local (gate `:263-264`, `reachable_from_ref =
   anchor_status.get("reachable_from_ref")`) — capture at the call site, no data-flow tracking needed.
5. No comprehension-based reads exist today.
6. `envelope["field_name"]` direct subscript, including inside helper functions whose own parameter
   is *not* named `envelope` (`_identity_is_the_five_kind_covering`'s parameter is `identity`,
   matrix `:123`).
**Scope decision required before writing the collector** (RESEARCH.md Open Question 1, not resolved
by CONTEXT.md): whole-module walk (matches `_PortfolioArithmeticVisitor`'s own precedent) vs.
two-boundary-predicate-only walk (matches the phase's domain statement literally). If whole-module,
`_build_column`'s additional reads inflate the matrix's field set and need an allowlist; if
predicate-only, they don't arise. State the choice in `10-BOUNDARY-DECISIONS.md` or the new file's
own docstring, per D10-08's "cite the enforcing test/decision, not prose" discipline.

#### (c) Check-4 unreachability legs (D10-09/D10-10/D10-11)

**Analog for the structural claim itself:** already verified sound by RESEARCH.md via direct grep —
`CERTIFICATION_STREAM_BLOCKED` has exactly one `return` site, gated by exactly one `if`:
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:233-234 (verified 2026-09-03)
    if recorded_status_value in BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()):
        return CERTIFICATION_STREAM_BLOCKED
```
**Analog for the driven leg:** `test_the_gate_refuses_a_synthetic_aa4_recorded_expired`-style tests
already in `tests/test_portfolio_certification_gate.py` around lines 220-231 (the `envelope_4_5`
pattern: take a clean envelope, mutate `stream_recorded_state`'s `status` entry to `"expired"`,
assert `CERTIFICATION_STREAM_BLOCKED`). Reuse `_clean_envelope`/`_status_entry` the same way.

**Analog for D10-11 leg (b), the file-surface-derivation pin:**
```python
# Source: tests/test_portfolio_phase_governance.py:444-457 (verified 2026-09-03)
def _portfolio_module_files() -> tuple[Path, ...]:
    files = tuple(sorted(REPO_ROOT.joinpath("src", "hayes_verify").glob("portfolio_*.py")))
    assert files, "portfolio module surface derivation found nothing -- vacuous derivation"
    return files


def _portfolio_schema_files() -> tuple[Path, ...]:
    files = tuple(sorted(REPO_ROOT.joinpath("schemas").glob("portfolio_*.json")))
    assert files, "portfolio schema surface derivation found nothing -- vacuous derivation"
    return files
```
D10-11 leg (b) must pin: the exact glob patterns and roots, a non-empty assertion (already present
above), and — the part that actually catches narrowing per RESEARCH.md — an **exact expected
filename set** asserted by `==`, not a bare `len() > 0`/`>= 1` check. Compare the function's own
return against an independently-derived second glob call (an independent oracle), not just re-call
the same function and trivially agree with itself.

#### (d) Non-vacuity controls, paired positive/negative (D10-13/D10-14)

**Four in-tree analogs, all showing the same shape** — a synthetic offender built in the test body
(never on disk, never from a file under `src/`), proven to trip the detector, paired with a clean
control proven *not* to trip it:

```python
# Source: tests/test_portfolio_phase_governance.py:415-441 (verified 2026-09-03)
def test_the_verdict_token_detector_can_actually_fire() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule), run before any real surface is
    scanned. Builds a synthetic offender string in this test body containing all four assembled
    tokens, proving the detector fires against it, and a control string containing none, proving it
    does not fire vacuously."""
    tokens = _assembled_verdict_tokens()
    synthetic_offender = (
        f"synthetic control sentence: the first check reported {tokens[0]}, the second reported "
        f"{tokens[1]}, a reviewer marked it {tokens[2]}, and the record now reads {tokens[3]}."
    )
    assert _contains_a_verdict_token(synthetic_offender), (
        "non-vacuity control failed: the detector did not fire against a synthetic string built "
        "to contain every one of the four assembled verdict tokens"
    )

    synthetic_control = "this synthetic control sentence contains none of the scanned tokens."
    assert not _contains_a_verdict_token(synthetic_control), (
        "non-vacuity control failed: the detector fired against a synthetic string built to "
        "contain none of the four assembled verdict tokens"
    )
```
```python
# Source: tests/test_portfolio_phase_governance.py:509-519 (verified 2026-09-03)
def test_the_matrix_key_walker_finds_a_planted_key() -> None:
    """Sweep 3's own mandatory non-vacuity control. Runs `_walk_dict_keys` over a synthetic nested
    dict built here, in the test body, whose deep key is an assembled verdict token, and asserts the
    walker surfaces it. A key walker that silently fails to recurse would make sweep 3 pass over
    anything."""
    token = _assembled_verdict_tokens()[0]
    planted = {"streams": {"aa4": {"cells": {f"synthetic_{token}_key": {"value": 1}}}}}
    keys = _walk_dict_keys(planted)
    planted_keys = [key for key in keys if token in key]
    assert planted_keys, "the key walker failed to surface a deeply nested planted key"
```
```python
# Source: tests/test_portfolio_phase_governance.py:825-867 (verified 2026-09-03, positive+negative legs)
def test_the_arithmetic_visitor_fires_on_synthetic_offenders() -> None:
    """T-9-b's mandatory non-vacuity control. Every offender below is a source string built in this
    test body; none is read from any file under `src/`."""
    def _findings(source: str) -> dict[tuple[str, str], int]:
        return _scan_portfolio_arithmetic(source)

    addition_findings = _findings(
        "def build_column():\n"
        "    computed = aa4_cell_value + ruby_cell_value\n"
        "    return computed\n"
    )
    assert addition_findings.get(("build_column", "Add"), 0) == 1
    # ... three more offender legs (AugAssign, forbidden builtin, statistics.* attribute) ...

    # Control: a clean synthetic source containing only a len() call must report nothing.
    clean_findings = _findings("def build_column():\n    return len(stream_cell_values)\n")
    assert clean_findings == {}, f"len() must never be reported as an offender: {clean_findings}"
```
```python
# Source: tests/test_portfolio_purity.py:210-227 (verified 2026-09-03)
def test_the_writer_detector_fires_on_a_synthetic_writer():
    """The mandatory non-vacuity control (CLAUDE.md's threat-model rule): an empty-set assertion
    over a broken scanner passes exactly as loudly as over a genuinely writer-free module, so the
    same scanner is first driven against a synthetic source string built here, in the test body,
    containing a genuine write call and a genuine subprocess call, before it is trusted to assert an
    absence over the real Phase 9 source surface."""
    synthetic_source = (
        "import subprocess\n"
        "\n"
        "def write_report(path):\n"
        "    handle = open(path, 'w')\n"
        "    handle.write('synthetic')\n"
        "    subprocess.run(['echo', 'synthetic'])\n"
    )
    found = _scan_write_capable_calls(synthetic_source)
    assert "open" in found, found
    assert "write" in found, found
    assert "subprocess.run" in found, found
```
**Apply this shape to Phase 10's three new sweeps** (the degradation table's own agreement-detector,
the AST field-set gate, and the check-4-unreachability sweep): each needs (1) an in-body synthetic
offender, (2) proof it fires, (3) an in-body clean control, (4) proof it does *not* fire on the
control. D10-14 additionally requires, for the degradation sweep specifically, a **relaxed copy of
each predicate defined inside the test** (not the real function) as the offender the agreement
harness is proven to catch disagreeing — the real predicates are never mutated on disk or in memory.

---

### `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` (D10-12)

**Analog for table shape** — one row per divergence, disposition, and enforcing check(s) by name:
```markdown
# Source: .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-REVIEW.md:51-55
| Finding | Disposition | Commit | Enforcing checks added |
|---|---|---|---|
| CR-02 — anchor durability read via `is False` | Fixed | `5e60ddf61d` | `::test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable` (6 shapes), `::test_the_anchor_durability_branch_still_decides_both_well_formed_cases` |
| CR-01 — `read_state` never checked against its enum | Fixed | `9a07ef8ac2` | `::test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated` (5 values), `::test_both_enum_members_of_read_state_still_reach_their_own_outcome`, `::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema` |
```
D10-12's table needs the same four columns in substance: divergence, direction chosen, why, and the
enforcing test(s) by name (the CLAUDE.md § Threat models rule applies here too — no `mitigate`-shaped
row without a named check).

**Analog for artifact convention** (standalone, addressable, survives plan archival — the property
D10-12 cites `09-CERTIFICATION-RECOMMENDATION.md` for): that document is a *different* genre (an
agent-prepared recommendation awaiting a human ruling, with a prominent "NO RULING IS RECORDED"
banner and a "What I did not do" closing section) — D10-12's document is a plain decision record of
choices *already made* in `10-CONTEXT.md`, so only the placement/addressability convention transfers,
not the ruling-pending banner or the "what I did not do" section. Do not copy those two sections into
`10-BOUNDARY-DECISIONS.md` — they belong to a different kind of document (a pending-ruling
recommendation) than what D10-12 asks for (a closed decision record).

---

### `tests/test_portfolio_certification_gate.py` (D10-16 fixture repair — 3 sites, not 1)

**Site 1 — `_clean_envelope`** (lines 643-659), the repair target:
```python
# Source: tests/test_portfolio_certification_gate.py:643-659 (verified 2026-09-03)
def _clean_envelope(stream_id: str, *, anchor: dict | None = None) -> dict:
    """A synthetic envelope carrying exactly the fields `_certification_refusal_for_stream` reads,
    every one of them well-formed, so that a single deliberately degraded field is the only thing a
    test built on it can be measuring. ..."""
    return {
        "schema_version": ENVELOPE_SCHEMA_VERSION,
        "stream_id": stream_id,
        "module": MODULE_NAME_BY_STREAM[stream_id],
        "read_state": "RESOLVED",
        "stream_recorded_state": [
            _status_entry(declared_by=MODULE_NAME_BY_STREAM[stream_id], value="active")
        ],
        "anchor_status": _durable_anchor() if anchor is None else anchor,
    }
    # D10-16: add well-formed `identity` (5-kind-covering list) and `citations` ([] is
    # sufficient -- matrix's own check is only isinstance(..., list)) here.
```

**Sites 2 and 3 — the two inline literals RESEARCH.md found that D10-16's own text does not name**
(both build a clean envelope without calling `_clean_envelope` at all, both missing
`identity`/`citations`, both asserting no-refusal):
```python
# Source: tests/test_portfolio_certification_gate.py:241-248
# (test_the_gate_accepts_a_synthetic_fully_clean_stream, assertion at line 249)
clean_envelope = {
    "schema_version": ENVELOPE_SCHEMA_VERSION,
    "stream_id": "aa4",
    "module": MODULE_NAME_BY_STREAM["aa4"],
    "read_state": "RESOLVED",
    "stream_recorded_state": [_status_entry(declared_by="stream_adapter_aa4", value="active")],
    "anchor_status": _durable_anchor(),
    # missing: "identity", "citations" -- add both
}
```
```python
# Source: tests/test_portfolio_certification_gate.py:535-558
# (test_the_non_refusing_arm_is_reachable_at_all -- THREE literals: clean_aa4, clean_ruby,
# clean_cpp3, assertions at lines 561-562)
clean_aa4 = {
    "schema_version": ENVELOPE_SCHEMA_VERSION,
    "stream_id": "aa4",
    "module": MODULE_NAME_BY_STREAM["aa4"],
    "read_state": "RESOLVED",
    "stream_recorded_state": [_status_entry(declared_by="stream_adapter_aa4", value="active")],
    "anchor_status": _durable_anchor(),
    # missing: "identity", "citations" -- add both, ×3 (clean_aa4, clean_ruby, clean_cpp3)
}
```
**Supporting helpers already in the file, reusable for building the well-formed replacement values**
(lines 70-93):
```python
# Source: tests/test_portfolio_certification_gate.py:70-93 (verified 2026-09-03)
def _status_entry(*, declared_by: str, value: object) -> dict:
    return {"declared_by": declared_by, "field_path": RECORDED_STATUS_FIELD_PATH, "value": value}


def _durable_anchor() -> dict:
    return {
        "commit": "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b",
        "reachable_from_ref": True,
        "containing_refs": ["refs/tags/v1.0.1"],
        "is_ancestor_of_head": True,
        "anchoring_worktree": None,
        "anchoring_worktree_measured_utc": None,
    }
```
No equivalent `_identity_covering()` / `_citations()` helper exists yet — D10-16's task should add
one (or two), matching the schema's `identity_covering_the_five_kinds` and `citation` `$defs`
(`schemas/stream_portfolio_envelope.schema.json:112-144`, `:178-205`), so all three repair sites can
share it rather than each hand-writing a 5-entry identity list.

**Blast radius, already fully enumerated (RESEARCH.md, re-verified against all 8 `_clean_envelope(`
call sites by grep):** only 2 of `_clean_envelope`'s 8 callers assert no-refusal and are genuinely
repaired by the fixture edit (lines 701, 746); the other 6 assert a specific non-MALFORMED refusal
and are unaffected as long as the new `identity`/`citations` values are themselves well-formed.
`tests/test_portfolio_coverage_matrix.py` was read in full and builds no synthetic/literal envelopes
at all (only `read_all_streams()` fixture data and `copy.deepcopy()` of real envelopes) — **no
second file is at risk.**

## Shared Patterns

### The ordered-refusal, `isinstance`-guard-first idiom

**Source:** both `_envelope_boundary_ok` (`portfolio_coverage_matrix.py:134-154`) and
`_certification_refusal_for_stream` (`portfolio_certification_gate.py:160-270`) — each function's own
docstring states it explicitly and cross-cites the other:
```python
# Source: src/hayes_verify/portfolio_certification_gate.py:161-165
"""The five ordered checks from the module docstring, applied to one envelope. Returns a
refusal code, or `None` when the stream does not refuse. Never raises: every read below is
guarded by the check immediately before it, mirroring `portfolio_coverage_matrix.
_envelope_boundary_ok`'s and `stream_identity_authority.derive_authority_stream`'s own
`isinstance`-guard-first shape.
```
**Apply to:** every new check in both modules (D10-01, D10-02) and every mutation the new test file's
degradation table drives — a case must degrade exactly one field and let the ordered guards decide
what happens next; never construct an envelope shape neither function's own guard sequence could
produce from real input.

### Duplicate-then-cross-check (never a shared import)

**Source:** both modules already duplicate `ENVELOPE_SCHEMA_VERSION`, `STREAM_IDS`,
`MODULE_NAME_BY_STREAM`, `READ_STATES` rather than importing a shared module, because
`import_closure`'s own top-name derivation (`tests/test_aa4_launcher_purity.py:121`,
`top = target.split(".")[0]`) would add `"hayes_verify"` to both exact-closure pins in
`tests/test_portfolio_purity.py:59-69` and `:104-115`, failing them immediately.
**Apply to:** `_identity_is_the_five_kind_covering`, which D10-01 requires the gate to also apply —
it must be duplicated into `portfolio_certification_gate.py`, never imported from the matrix module,
per D10-05's own rejected-alternative rationale (confirmed sound by RESEARCH.md's direct re-read of
both purity-pin tests).

### D9-08's fragment-assembly discipline for verdict-adjacent tokens

**Source:** `tests/test_portfolio_phase_governance.py:391-406` (`_VERDICT_TOKEN_*_FRAGMENTS`,
`_assembled_verdict_tokens`).
**Apply to:** **not required** in the new file. RESEARCH.md confirms D9-05's verdict-token sweep
globs only `src/hayes_verify/portfolio_*.py` and `schemas/portfolio_*.json` — it never reaches
`tests/`. The new file may spell `CERTIFIED` (ruby's real recorded-status token, needed per the
phase's own "specifics" section for the degradation table) as a plain literal. Do not import or
reproduce the fragment-assembly scheme here; doing so would be solving a problem this file does not
have.

### Non-vacuity pairing (positive offender + negative control, every sweep)

**Source:** the four analogs excerpted under "(d) Non-vacuity controls" above.
**Apply to:** all three of Phase 10's new sweeps (agreement-table disagreement detector, AST
field-set equality gate, check-4-unreachability structural+driven legs) per D10-13/D10-14.

## No Analog Found

None. Every file in the phase surface has at least a role-match analog; the AST field-set collector
(D10-06) is genuinely new *logic* but has a structural precedent (`_PortfolioArithmeticVisitor`) for
its visitor shape, file-surface derivation, and reporting idiom — it is not unprecedented machinery,
only a new field-read enumeration.

## Schema edits — explicitly none

D10-15 requires all three portfolio schemas stay byte-identical. This pattern map confirms no excerpt
above requires a schema change: the matrix's new checks tighten an existing predicate without
changing what it emits (still two anchor booleans, same `recorded_state` cell shape); the gate's new
checks reuse the existing five-code enum (D10-02, no sixth code). **No schema edit is forced by
anything found during pattern mapping.** If planning finds otherwise, per D10-15 it must stop and
report rather than proceed.

## Metadata

**Analog search scope:** `src/hayes_verify/portfolio_coverage_matrix.py`,
`src/hayes_verify/portfolio_certification_gate.py`, `tests/test_portfolio_certification_gate.py`,
`tests/test_portfolio_coverage_matrix.py`, `tests/test_portfolio_phase_governance.py`,
`tests/test_portfolio_purity.py`, `tests/test_aa4_launcher_purity.py` (referenced, not copied from),
`.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-REVIEW.md`,
`.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CERTIFICATION-RECOMMENDATION.md`
**Files scanned:** 9
**Pattern extraction date:** 2026-09-03
