---
phase: 10-envelope-boundary-agreement
reviewed: 2026-09-04T17:11:56Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/portfolio_certification_gate.py
  - src/hayes_verify/portfolio_coverage_matrix.py
  - tests/test_portfolio_certification_gate.py
  - tests/test_portfolio_envelope_boundary_agreement.py
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
---

# Phase 10: Gap-Closure Code Review Report (Round 2)

**Reviewed:** 2026-09-04T17:11:56Z
**Depth:** standard
**Files Reviewed:** 4
**Status:** issues_found

## Summary

This is round 2, scoped to `git diff 10a2cecc26..HEAD` over the four files above — eleven commits
(plans 10-06 through 10-10) written to close nine of round 1's fourteen findings: CR-03, CR-04, and
WR-01 through WR-07. (CR-01 and CR-02 were fixed earlier, in commits `b14eab76c9` and `07e30d63c4`,
both ancestors of `10a2cecc26`; they are out of scope for this round and I did not re-review them
beyond confirming the fix is still present and unreverted.)

**Verification method.** `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py tests/test_portfolio_certification_gate.py`:
125 passed. `ruff check` on the four files: clean. For each of the nine claimed closures I drove the
actual mechanism (the AST visitors, the closure derivations, the citation extractors) directly
against synthetic and real inputs with `./.venv/Scripts/python.exe`, rather than trusting the new
tests' own green result — a test that asserts a fixed property is not evidence the underlying
mechanism generalises past the cases it happens to enumerate, which is exactly what round 1 found
wrong with the pre-fix code.

**Result: eight of the nine closures hold as claimed.** CR-03 (call-closure-derived boundary-surface
scope), CR-04 (cross-file, unprefixed citation resolution), WR-01 (permissive-mirror drift), WR-02
(single-route-to-`CERTIFICATION_STREAM_BLOCKED` detector), WR-04 (line-citation ban + symbol
resolution), WR-05 (stale narrations), WR-06 (directional asymmetry allowlist), and WR-07
(fixture-coverage gate, rescoped and widened) all measure correctly: I drove each fix's own
non-vacuity legs, then drove the mechanism myself over inputs the shipped tests do not enumerate,
and found no divergence from the claimed behaviour.

**WR-03 is only partially closed.** Round 1 measured five silent-drop read forms; the fix (widening
`_ENVELOPE_READ_METHODS` to `.pop`/`.setdefault`, routing a literal-`in`-membership test and a
nested-subscript receiver into `found`/`unresolved`) closes three of the five. The remaining two —
a `.get()`/`.pop()`/`.setdefault()` call whose receiver is itself a call (`envelope.get("a").get("b")`)
or an attribute (`self.envelope.get("a")`) — are still silently dropped from **both** `found` and
`unresolved`, which I confirmed by driving `_scan_envelope_field_reads` directly (see GC-WR-01). This
is no longer a false claim in the visitor's own docstring (which now says "nothing claimed beyond
[these three categories]"), but the section-level comment introducing the whole AST gate still
asserts it "catches a field added later and read by one predicate and not the other" without that
carve-out, and the gap is exactly the failure mode the gate exists to catch, for these two shapes.

## Warnings

### GC-WR-01: WR-03's field-read collector still silently drops two of the five originally-measured forms; the section header overclaims for them

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:1139-1152` (`_receiver_name`),
`:1154-1172` (`visit_Call`), `:911-915` (the section's own claim)

**Issue.** `_receiver_name` renders a `.get()`/`.pop()`/`.setdefault()` call's receiver only when it
is a bare `ast.Name` or a `Subscript` on a bare `ast.Name`; for any other receiver shape it returns
`None`, and `visit_Call` then adds nothing to either `found` or `unresolved` — the read vanishes with
no report at all. Two of round 1's five measured silent-drop rows are exactly this shape:

**Measured** (`./.venv/Scripts/python.exe`, driving `_scan_envelope_field_reads` directly):

| source | found | unresolved |
|---|---|---|
| `envelope.get("anchor_status").get("reachable_from_ref")` | `{('envelope','anchor_status')}` | `[]` |
| `envelope.get("anchor_status", {}).get("reachable_from_ref")` | `{('envelope','anchor_status')}` | `[]` |
| `self.envelope.get("reasons")` | `set()` | `[]` |

In each case the *outer* read (`reachable_from_ref`, `reasons`) is neither collected nor flagged as
unresolved — an outcome the class's own docstring at `:1082-1103` now correctly scopes ("nothing
claimed beyond them," and category 2's enumeration lists only "a subscript receiver that is not a
bare name," not a call- or attribute-shaped receiver), so this is disclosed rather than falsely
promised at the point where the gap actually lives. But the section comment that introduces the
whole mechanism, one screen above, still states without qualification that this is "the structural
gate that catches a field added later and read by one predicate and not the other, which the
degradation table above cannot." For a field read added via either of these two receiver shapes,
that claim is false: CR-03's call-closure gate would still see the *function* as in scope, but the
field-read visitor beneath it would drop the read silently, and the equality assertion
(`test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`) would stay green with
one module's boundary surface having silently grown past the other's — precisely the failure mode
this whole apparatus exists to prevent.

Not currently exploitable: I confirmed by grep that neither production module contains a chained
`.get(...).get(...)` or an attribute-prefixed `.get()` call today, so the real-surface assertion is
sound against the shipped source. This is a residual gap in the mechanism's completeness, not a live
divergence.

**Fix.** Either widen `_receiver_name` to render a `Call`-receiver and an `Attribute`-receiver into
`unresolved` (mirroring `visit_Subscript`'s existing else-branch for a non-bare-name subscript
receiver), so the two forms fail loudly instead of silently:

```python
def visit_Call(self, node: ast.Call) -> None:
    if (
        self._in_scope()
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in _ENVELOPE_READ_METHODS
        and 1 <= len(node.args) <= 2
    ):
        receiver = self._receiver_name(node.func.value)
        if receiver is not None:
            ...
        else:
            # A Call- or Attribute-shaped receiver: category 2, not a silent drop.
            self.unresolved.append((ast.dump(node.func.value)[:40], self._enclosing()))
    self.generic_visit(node)
```

or, if the two forms are to stay genuinely out of scope, narrow the section-header comment at
`:911-915` to name the exclusion explicitly (the same discipline `_receiver_name`'s own docstring
already applies) rather than leaving an unqualified completeness claim one screen above the function
that actually carries the caveat. Add one non-vacuity leg per newly-handled form, paralleling
`test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_rather_than_dropping_it`'s
existing nested-subscript leg.

## Info

### GC-IN-01: The citation-source comment's "12 measured citations, 9 in this file" is stale by one

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:2381-2384`

Driving `_cited_test_names`/`_test_module_stems` against the shipped `10-BOUNDARY-DECISIONS.md`
today yields 13 distinct cited names (10 in this file, 3 in
`test_portfolio_certification_gate.py`), not the "12 (9 + 3)" the comment states. Not a defect in
the enforcing test — `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist` floors
the count at `>= 12` rather than pinning it by equality, so the drift doesn't make the gate pass
vacuously — but the comment is a specific, falsifiable count that no longer matches, the same class
of staleness WR-04 closed for line numbers. Update to 13/10/3, or drop the specific breakdown in
favour of "resolves entirely within them" alone.

### GC-IN-02: A vacuous post-condition assertion in the CR-04 test

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:2480-2482`

```python
assert stems & cited == frozenset(), (
    f"a module stem was not correctly excluded from the cited set: {stems & cited}"
)
```

`cited` is the return value of `_cited_test_names(document_text, stems)`, whose own body is
`raw - module_stems` — so `stems & cited` is empty by construction for any input, independent of
whether the subtraction logic is correct. This assertion cannot fail as written; it restates the
subtraction rather than checking it against an independent expectation. It's harmless (the real
coverage of the stem-exclusion behaviour comes from `test_the_envelope_boundary_cited_module_symbols_all_resolve`'s
sibling gate and non-vacuity leg 4 of the CR-04 test, both of which do drive real stem-vs-function
disambiguation), so this is a note rather than a defect — but a reader could mistake it for a live
check. Consider removing it or replacing it with a leg that drives `_cited_test_names` on raw input
before subtraction.

---

_Reviewed: 2026-09-04T17:11:56Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
_Interpreter: `./.venv/Scripts/python.exe` (T-1-28 honoured). No source file modified; nothing committed._
_Scope: `git diff 10a2cecc26..HEAD` over the four files listed above, assessing whether CR-03, CR-04,
WR-01..WR-07 (round 1, `10-REVIEW.md`) actually hold in the shipped code. CR-01 and CR-02 were fixed
in ancestor commits `b14eab76c9`/`07e30d63c4` and are out of this round's scope._
