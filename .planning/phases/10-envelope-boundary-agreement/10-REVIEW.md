---
phase: 10-envelope-boundary-agreement
reviewed: 2026-09-04T01:58:04Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/portfolio_certification_gate.py
  - src/hayes_verify/portfolio_coverage_matrix.py
  - tests/test_portfolio_certification_gate.py
  - tests/test_portfolio_envelope_boundary_agreement.py
findings:
  critical: 4
  warning: 7
  info: 3
  total: 14
status: issues_found
---

# Phase 10: Code Review Report

**Reviewed:** 2026-09-04T01:58:04Z
**Depth:** standard
**Files Reviewed:** 4
**Status:** issues_found

## Summary

Four files reviewed: two pure boundary-predicate modules and two test files, one of them new
(1,444 lines). The strict union itself is correct — I drove both predicates over the 40-case
degradation grid and over hand-built probes and found no shape-degradation input on which they
disagree, and the AST field-read equality genuinely holds against the real source today.

The defects are not in the union. They are in three places this repository has been bitten before:
(1) an ordering change that silently altered a gate decision the phase's own `10-CONTEXT.md:24`
declares out of scope; (2) three separate structural gates whose in-file prose asserts a stronger
control than the code implements — each proven weaker by execution, not by reading; and (3) the
new test file's headline invariant, which is false for three legal inputs including the current,
real state of all three streams.

**Verification method.** Everything marked *measured* below was produced by running
`./.venv/Scripts/python.exe` against the shipped source. `ruff check` on the four files: clean.
`pytest tests/test_portfolio_envelope_boundary_agreement.py
tests/test_portfolio_certification_gate.py`: 114 passed. Every finding below is therefore a defect
the green suite does not catch — which is the point.

**Deliberate design choices I considered and am not reporting as defects:**

- The gate acquiring two reads (`identity`, `citations`) whose refusals its own decision does not
  otherwise need. Documented at `10-CONTEXT.md:41` as "a mild tension … taken deliberately." Not a
  defect. (The *ordering* of those reads is CR-01; that is a different matter.)
- `BLOCKING_RECORDED_STATUS` keeping `()` for ruby and cpp3 (D10-09). Declined, not deferred, with
  a stated reason, and now driven by 8 parametrised cases plus a positive aa4 arm. Sound.
- `_FIELD_SET_ASYMMETRY_ALLOWLIST`'s single entry `("status_entries[]", "value")`. I checked
  historical-bite #3 specifically: the entry is genuinely asymmetric today, the assertion at
  `:974` fails in **both** directions (new asymmetry *and* an entry that stops being asymmetric),
  and the receiver `status_entries[]` cannot be widened without a visible source edit. Justified.
- Both modules duplicating `_identity_is_the_five_kind_covering` rather than importing it (D10-05).
  The cross-check at `:421-453` drives both implementations over 8 probes, not just the constants.
  This is the correct discharge of historical-bite #7.
- Excluding `cross_stream_assertions` / `reasons` / `primary_reason` / `detail` from the sweep.
  Stated exclusion with a named owner (Phase 11 CONTROL-02). Verified by grep that neither module
  reads them.

---

## Critical Issues

### CR-01: The two new reads were inserted *before* the schema-drift check, changing what the gate decides

**File:** `src/hayes_verify/portfolio_certification_gate.py:280` and `:292` (the new checks),
`:295-297` (check 2), `:222-225` (the docstring's ordering rationale)

**Issue.** The `identity` and `citations` checks were inserted into check 1, i.e. **ahead** of
check 2's `schema_version` drift comparison. The line immediately below them still reads:

```python
# Check 2: schema_version drift, before every other field read.
```

That comment is now false — two field reads precede it. More consequentially, the insertion
changed the gate's reported reason code for a real input class.

**Measured** (`./.venv/Scripts/python.exe`, against the shipped module):

| envelope | pre-Phase-10 code | shipped code |
|---|---|---|
| `schema_version="1.0.9"`, everything else clean | `..._SCHEMA_VERSION_DRIFTED` | `..._SCHEMA_VERSION_DRIFTED` |
| `schema_version="1.0.9"`, `identity` key absent | `..._SCHEMA_VERSION_DRIFTED` | `..._ENVELOPE_MALFORMED` |
| `schema_version="1.0.9"`, `citations=None` | `..._SCHEMA_VERSION_DRIFTED` | `..._ENVELOPE_MALFORMED` |
| `schema_version="1.0.9"`, identity in a hypothetical older shape | `..._SCHEMA_VERSION_DRIFTED` | `..._ENVELOPE_MALFORMED` |

(Rows 2–4 measured directly; row 1's pre-state is definitional from the diff — the two checks did
not exist before `30ff7e517e`.)

This is exactly the case the ordering was designed for. `10-CONTEXT.md:24` states: "**Not in this
phase:** any change to what the gate *decides*." A genuinely drifted envelope — the one input for
which a v1.0.0 producer's `identity` shape most plausibly differs — is now diagnosed as *malformed*
rather than *version-drifted*, losing the specific, actionable code and mis-attributing a producer
version problem to a producer correctness problem.

Nothing in the suite catches this. `test_the_refusal_checks_run_in_the_documented_order`
(`tests/test_portfolio_certification_gate.py:200`) tests only *adjacent* pairs and always builds
from a real envelope with a well-formed `identity`. The 40-case degradation table degrades exactly
one field per case, so drift-plus-identity is structurally outside its grid.

**Fix.** Move both new checks below check 2, restoring the documented invariant, and add the
combination case the table cannot express:

```python
    # Check 2: schema_version drift, before every other field read.
    if envelope.get("schema_version") != ENVELOPE_SCHEMA_VERSION:
        return CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED

    # Checks on identity/citations shape follow the drift check, not precede it.
    if not _identity_is_the_five_kind_covering(envelope.get("identity")):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if not isinstance(envelope.get("citations"), list):
        return CERTIFICATION_ENVELOPE_MALFORMED
```

The matrix needs no change (it returns a bool, so ordering is unobservable there) — but note this
also removes the docstring's second false claim at `:224-225`, that the gate's ordering is
"identical" to the matrix's, which it is not: the matrix checks `schema_version` second
(`portfolio_coverage_matrix.py:155`), the gate checks it seventh.

If the reordering is instead judged correct, then `10-CONTEXT.md:24` and the `# Check 2 … before
every other field read` comment must both be amended, and a test must pin the new precedence —
silence is not an option for a changed decision.

---

### CR-02: The new file's headline agreement invariant is false for three legal inputs, including the real portfolio's state today

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:2-5` (the claim), `:169-173`
(`_predicates_agree`), `:231-251` (the table's coverage), and `10-BOUNDARY-DECISIONS.md:155`
(the same claim repeated in the decision record)

**Issue.** The module docstring states the invariant the whole phase rests on:

> `portfolio_coverage_matrix._envelope_boundary_ok` and
> `portfolio_certification_gate._certification_refusal_for_stream` **must reach the same
> accept/refuse verdict on every envelope field either one reads**

`_predicates_agree` implements exactly that: `bool(matrix_accepted) == (gate_refusal is None)`.
The property does not hold.

**Measured** — driving `_boundary_verdicts` over `_boundary_base_envelope("aa4")` with one legal,
schema-valid value changed:

| envelope | matrix accepted | gate refusal | agree |
|---|---|---|---|
| `read_state = "BLOCKED"` (a member of `READ_STATES`) | `True` | `CERTIFICATION_STREAM_UNREADABLE` | **False** |
| `anchor_status` both booleans `False` (ruby & cpp3's real state) | `True` | `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` | **False** |
| status value `"expired"` (aa4's real state) | `True` | `CERTIFICATION_STREAM_BLOCKED` | **False** |
| clean baseline | `True` | `None` | True |

All three are `read_state` / `anchor_status` / `stream_recorded_state` — fields the table covers,
under values the table never supplies. The 40-case grid degrades fields into *shapes*
(absent/empty/wrong-typed/null/degenerate) and therefore can only ever exercise checks 1 and 2. The
gate's checks 3, 4 and 5 — its decision arms — are invisible to the harness, and every one of them
diverges from the matrix.

The tree already contains the contradiction: `tests/test_portfolio_coverage_matrix.py:44` builds a
full three-column matrix from the three real envelopes, while
`tests/test_portfolio_certification_gate.py:132` asserts the gate refuses all three of those same
envelopes with exactly 3 refusals. The matrix accepts what the gate refuses, today, on real data.

Why this matters beyond wording: an auditor reading a green 40-case "boundary predicates agree"
table will reasonably infer that a successfully-built coverage matrix implies the gate did not
refuse. That inference is false for the entire current portfolio. This is historical-bite #6 —
a prose claim contradicted by its own file — applied to the phase's deliverable rather than to a
comment.

**Fix.** Narrow the claim to the property that actually holds, and make the exclusion executable
rather than implicit:

```python
"""... must reach the same accept/refuse verdict on every *shape* degradation of every envelope
field either one reads. The gate's checks 3-5 (read_state == BLOCKED, blocking recorded status,
non-durable anchor) are *decisions*, not boundary checks: on those the matrix deliberately
accepts and reports while the gate refuses (D9-03, "the matrix reports; the gate decides").
Pinned by ::test_the_boundary_predicates_diverge_only_on_the_gates_three_decision_arms."""
```

and add that test, driving the three rows measured above and asserting the divergence is exactly
those three and no more. As written, the divergence set is unbounded and unmonitored: a fourth
decision arm added to the gate later would enlarge it silently.

`10-BOUNDARY-DECISIONS.md:155`'s "field-for-field" phrasing needs the same correction. Section 3
of that record correctly names the *field-read* asymmetry but is silent on the *verdict* asymmetry,
which is the larger one.

---

### CR-03: The AST field-read gate's scope declaration is unenforced, while its own comment claims the `==` pin enforces it

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:564-568` (the false claim),
`:571-578` (`_BOUNDARY_SURFACE_FUNCTIONS`), `:935-942` (the `==` pin)

**Issue.** The scope comment ends:

> Both constants are pinned by `==` in
> `::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`, **so adding a
> helper to a boundary predicate without adding it here is a visible failure, not a silent
> narrowing of the gate.**

It is not. The `==` pin at `:935-946` compares `_BOUNDARY_SURFACE_FUNCTIONS` against a hand-copied
literal **in the same test file**. It detects an edit to the constant. It cannot detect an edit to
the *module* — which is the direction that matters. Scope is declared manually (`:562-563`
explicitly declines call-graph inference), and nothing checks the declaration for completeness.

**Measured.** Driving `_scan_envelope_field_reads` over a synthetic module where a new module-level
helper is called from the boundary predicate and reads a new envelope field:

```python
def _new_helper(envelope):
    return isinstance(envelope.get("cross_stream_assertions"), list)

def _envelope_boundary_ok(envelope, expected_stream_id):
    if not isinstance(envelope, dict):
        return False
    if not _new_helper(envelope):     # a real, load-bearing boundary check
        return False
    return True
```

with `in_scope_functions = {"_envelope_boundary_ok", "_identity_is_the_five_kind_covering"}`:

```
found: set()          unresolved: []
```

Zero found, and **not** reported as unresolved. In the real modules the existing reads would remain,
so `matrix_found` would still equal `_EXPECTED_MATRIX_FIELD_READS`, `gate_found` would still equal
`_EXPECTED_GATE_FIELD_READS`, the symmetric difference would still equal the allowlist, and the
whole test would stay green while one module gained an envelope field read the other lacks — the
single failure mode this gate exists to catch (`:548-550`: "the structural gate that catches a field
added later and read by one predicate and not the other").

The visitor's `_in_scope()` checks the whole enclosing-function stack, so a helper *nested inside*
the predicate is covered; a module-level helper — the shape both modules actually use for
`_identity_is_the_five_kind_covering` — is not.

**Fix.** Either derive the scope instead of declaring it, or add the completeness check the comment
promises. The cheapest correct version is a call-closure assertion:

```python
def _called_names_within(tree: ast.Module, roots: frozenset[str]) -> frozenset[str]:
    """Every module-level function name transitively called from `roots`."""
    defs = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    seen, stack = set(), list(roots)
    while stack:
        name = stack.pop()
        if name in seen or name not in defs:
            continue
        seen.add(name)
        for sub in ast.walk(defs[name]):
            if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in defs:
                stack.append(sub.func.id)
    return frozenset(seen)

# in the real assertion, per module:
closure = _called_names_within(ast.parse(source_text), _BOUNDARY_SURFACE_FUNCTIONS[path.name])
assert closure <= _BOUNDARY_SURFACE_FUNCTIONS[path.name], (
    f"{path.name}: boundary predicate calls undeclared helper(s) "
    f"{sorted(closure - _BOUNDARY_SURFACE_FUNCTIONS[path.name])} -- declare them or the "
    f"field-read gate silently ignores their reads"
)
```

If call-graph derivation stays declined, then the comment at `:566-568` must be rewritten to say
what is actually true ("the pin catches an edit to this constant; it does **not** catch an
undeclared helper"), per CLAUDE.md § Threat models — a control asserted in prose that no code
enforces must not be written.

---

### CR-04: The decision-record citation gate checks only prefixed names; 3 of 11 citations in the record it gates are unchecked

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:1362-1365` (the regex),
`:1353-1359` (the claim), `:1382-1419` (the test)

**Issue.** The section header states:

> `10-BOUNDARY-DECISIONS.md` (D10-12) names shipped test functions **by their full
> `test_the_envelope_boundary_...` identifier** as the enforcing check for each row … it
> regex-extracts every cited name from the decision record … and asserts **every citation
> resolves**.

The extractor is `re.findall(r"test_the_envelope_boundary_[a-z0-9_]+", document_text)`. Any cited
test whose name lacks that prefix is invisible to it — not reported as unresolved, simply never
extracted. The premise ("names them by their `test_the_envelope_boundary_` identifier") is false of
the very document being gated.

**Measured** against the shipped `10-BOUNDARY-DECISIONS.md`:

```
cited with the gated prefix:  8   (all 8 resolve)
cited WITHOUT the prefix:     3
    test_the_gate_accepts_a_synthetic_fully_clean_stream
    test_the_gate_refuses_the_real_portfolio_as_measured
    test_the_non_refusing_arm_is_reachable_at_all
```

All three live in `tests/test_portfolio_certification_gate.py` and happen to exist today, so there
is no live broken citation. But 27% of the record's enforcing-check citations are outside the
control, and the uncovered class is precisely the one the gate was built for: a test in the *other*
file being renamed or deleted, leaving the decision record naming a gate nobody has. That is the
Phase 1 failure CLAUDE.md § Threat models was written about, reproduced one layer up.

The `_collected_test_function_names` collector also reads only *this* file
(`Path(__file__)`, `:1411`), so it could not resolve a cross-file citation even if the regex
extracted one.

**Fix.** Extract every `test_[a-z0-9_]+` identifier, and resolve against the union of test names in
both files:

```python
_CITATION_SOURCE_FILES: Final[tuple[Path, ...]] = (
    Path(__file__).resolve(),
    _PHASE_9_GATE_TEST_FILE,
)

def _cited_test_names(document_text: str) -> frozenset[str]:
    """Every `test_...` identifier the record names, not only the prefixed ones."""
    return frozenset(re.findall(r"\btest_[a-z0-9_]+", document_text))

collected = frozenset().union(
    *(_collected_test_function_names(p.read_text(encoding="utf-8")) for p in _CITATION_SOURCE_FILES)
)
```

Note the record also mentions bare *module* stems (`test_portfolio_certification_gate`,
`test_portfolio_phase_governance`, `test_portfolio_envelope_boundary_agreement`); the widened regex
must exclude those — resolve them against the test-file surface, or require a `::` prefix in the
record. Add a third non-vacuity leg pinning that a non-prefixed invented citation is reported, or
the widening is itself unproven.

---

## Warnings

### WR-01: The permissive mirror in the Phase 9 gate test was not updated for the strict union, and its docstring now misstates its own divergence

**File:** `tests/test_portfolio_certification_gate.py:456-506` (claim at `:459-461`; the two
missing checks belong at `:476`)

**Issue.** `_permissive_refusal_skipping_the_read_state_check` exists to *measure* that check 3 is
what produces `CERTIFICATION_STREAM_UNREADABLE`, and states:

> Every other check is reproduced unchanged, in the same order, so **the only behavioural
> difference from the real function is the one check this test deliberately removes**.

Phase 10 added two checks to the real function and did not add them here. The claim is false, and
the mirror is now *more* permissive than intended in a direction nobody chose.

**Measured**, on `_clean_envelope("aa4")` with one field degraded:

| envelope | real gate | permissive mirror |
|---|---|---|
| `identity = None` | `CERTIFICATION_ENVELOPE_MALFORMED` | `None` (accepts) |
| `citations = "nope"` | `CERTIFICATION_ENVELOPE_MALFORMED` | `None` (accepts) |

`test_the_unreadable_arm_is_proven_capable_of_firing` still passes because its fixture is built from
a real envelope with a well-formed `identity`, so the divergence is not exercised — but the mirror
is now a duplicate that has silently drifted (historical-bite #7), and nothing cross-checks it. It
also hard-codes `("schema_version", "stream_id", "module", "read_state")` at `:464` rather than
reading `_REQUIRED_ENVELOPE_KEYS`, a second drift channel.

**Fix.** Add the two missing checks after `:475`, replace the hard-coded key tuple with
`gate_module._REQUIRED_ENVELOPE_KEYS`, and — since this mirror has now drifted once — add a test
that drives both functions over the 40-case table and asserts they differ only on
`read_state == "BLOCKED"`.

---

### WR-02: The "single route to CERTIFICATION_STREAM_BLOCKED" detector both false-positives on an inverted guard and misses three alternative return forms

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:1037-1083`
(`_blocked_return_sites`), claim at `:1088-1092`, assertions at `:1116-1124`

**Issue.** The test claims:

> emptiness implies unreachability **for any input**, not for a sampled set, because there is
> **provably no second path** to `CERTIFICATION_STREAM_BLOCKED`.

Two measured holes.

**(a) `_nearest_enclosing_if` cannot distinguish the then-branch from the else-branch.** A return in
the `else` of the `BLOCKING_RECORDED_STATUS` guard — i.e. a *semantically inverted* check that fires
exactly when the status is **not** blocking, which for ruby and cpp3 is always — is reported as
correctly guarded:

```python
if status in BLOCKING_RECORDED_STATUS.get(sid, ()):
    pass
else:
    return CERTIFICATION_STREAM_BLOCKED
```
→ measured `[{'guard_mentions_blocking_recorded_status': True}]`, count 1. Both assertions pass.

**(b) Only a bare `ast.Name` return counts.** Three other routes to the identical value are measured
as **zero** sites:

```python
code = CERTIFICATION_STREAM_BLOCKED; return code   # local alias
return CERTIFICATION_REASON_CODES[3]               # index into the pinned tuple
return "CERTIFICATION_STREAM_BLOCKED"              # the string literal (values equal their names)
```
→ measured `_blocked_return_sites(...) == []`. Adding any of these to the real gate leaves
`len(sites) == 1`, and the test stays green with a genuine second route present. The non-vacuity
control at `:1133-1149` only exercises a second *bare-Name* return, so it proves the detector fires
on the one shape it already handles.

Practical risk is bounded — `::test_..._does_not_fire_for_ruby_or_cpp3_on_any_recorded_status` drives
8 real inputs — which is why this is a Warning rather than a Critical. But the universal claim
("for any input", "provably") is not supported by the mechanism.

**Fix.** Match the value, not the node shape, and record branch membership:

```python
_BLOCKED_RETURN_FORMS = ("CERTIFICATION_STREAM_BLOCKED",)

def _returns_blocked(node: ast.Return) -> bool:
    v = node.value
    if isinstance(v, ast.Name) and v.id in _BLOCKED_RETURN_FORMS:
        return True
    if isinstance(v, ast.Constant) and v.value in _BLOCKED_RETURN_FORMS:
        return True
    return False
```

plus a `"in_then_branch": bool` field derived by testing membership in `if_node.body` rather than
`if_node.orelse`, asserted `True` at `:1121`. Add a fourth non-vacuity leg per new form. If
alias/index returns are to stay out of scope, say so and assert the module contains no `return`
whose value is a Name other than a pinned reason constant.

---

### WR-03: The field-read collector silently drops five read forms while its own comment claims it fails closed

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:662-708`
(`_receiver_name` at `:662-672`, the "fail closed" comment at `:686-691`)

**Issue.** `visit_Call`'s comment reads "Fail closed (D10-06): an f-string, a `.format()` result, a
concatenation, or a variable key is reported, never silently dropped." That is true of the *key*
and false of the *receiver* and of several node shapes entirely.

**Measured** (all with the reading function in scope):

| source | found | unresolved |
|---|---|---|
| `envelope["anchor_status"]["reachable_from_ref"]` | `[('envelope','anchor_status')]` | `[]` |
| `envelope.get("anchor_status").get("reachable_from_ref")` | `[('envelope','anchor_status')]` | `[]` |
| `"cross_stream_assertions" in envelope` | `[]` | `[]` |
| `self.envelope.get("reasons")` | `[]` | `[]` |
| `envelope.pop("reasons")`, `envelope.setdefault("detail", {})` | `[]` | `[]` |

Every one is a silent drop, not an unresolved report. Combined with CR-03, a future field read added
in any of these forms is invisible to the equality gate. `_receiver_name`'s docstring does
acknowledge "`None` for any other receiver shape (out of scope for both real modules today)" — so
the receiver cases are partly disclosed — but the literal `in` test and the nested-subscript inner
key are not, and the "never silently dropped" comment covers none of it.

**Fix.** Route every unhandled shape into `unresolved` rather than returning, so the gate fails
loudly on a form it does not understand:

```python
def visit_Subscript(self, node: ast.Subscript) -> None:
    if self._in_scope():
        if isinstance(node.value, ast.Name):
            ...                                # existing handling
        else:
            self.unresolved.append((ast.dump(node.value)[:40], self._enclosing()))
    self.generic_visit(node)
```

and handle `Compare` with `ops == [ast.In()|ast.NotIn()]`, a string-constant `left`, and a
`Name` comparator, plus `.pop`/`.setdefault`/`.__contains__` alongside `.get`. Extend
`::test_..._collector_fires_on_every_read_form` with one leg per newly-handled form and one
`unresolved` leg per deliberately-unhandled form.

---

### WR-04: Six cross-module line-number citations are stale and now point at docstring prose

**Files:** `src/hayes_verify/portfolio_certification_gate.py:182, 245, 263, 274, 285-286`;
`src/hayes_verify/portfolio_coverage_matrix.py:172-173, 195-196`;
`tests/test_portfolio_certification_gate.py:753, 807`

**Issue.** Phase 10 inserted ~30 lines into the gate and ~35 into the matrix. Cross-citations
written before those insertions — several written *by this phase*, then invalidated by the sibling
edit later in the same phase — now resolve to the wrong lines. **Measured** by resolving each
citation against the shipped source:

| citation | claims to point at | actually lands on |
|---|---|---|
| gate:182 → `portfolio_coverage_matrix.py:113-131` | `_identity_is_the_five_kind_covering` | `CELL_KEYS` + the function's docstring (actual: `:122-140`) |
| gate:245 → `portfolio_coverage_matrix.py:144-145` | the `module` binding check | `_envelope_boundary_ok`'s docstring line 1 (actual: `:159-160`) |
| gate:263, 274 → `portfolio_coverage_matrix.py:148-151` | the identity check | docstring "Enforcing tests:" prose (actual: `:163-164`) |
| gate:285-286 → `portfolio_coverage_matrix.py:150-151` | the citations check | the same docstring prose (actual: `:165-166`) |
| matrix:172-173 → `portfolio_certification_gate.py:225-231` | the status-entry-count check | the docstring's check-ordering paragraph (actual: `:307-316`) |
| matrix:195-196 → `portfolio_certification_gate.py:263-266` | the anchor member-type check | the identity comment block (actual: `:348-351`) |
| cert-test:753 → `portfolio_coverage_matrix.py:146-147` | the `read_state` enum check | docstring prose (actual: `:161-162`) |
| cert-test:807 → `portfolio_coverage_matrix.py:144-145` | the `module` binding check | docstring prose (actual: `:159-160`) |

This repository treats line citations as load-bearing (they are cited 15× from `03-RESEARCH.md`,
and Lane E's append-only rule exists because in-place edits break them). A citation that lands on a
docstring paragraph reads exactly like a citation that lands on the check — the same failure mode
CLAUDE.md § Threat models describes for asserted controls. Note the contrast: this phase built an
executable gate for *test-name* citations (CR-04) and left *line-number* citations with no gate at
all.

**Fix.** Correct all eight to the current lines. Longer term, cite by symbol
(`portfolio_coverage_matrix._envelope_boundary_ok`'s identity check) rather than by line, or extend
the citation-resolution gate of `:1382` to parse `\bportfolio_\w+\.py:(\d+)(?:-(\d+))?` from source
comments and assert the cited range is not entirely inside a string literal.

---

### WR-05: Three stale "does not exist yet" narrations in the new test file, contradicted by the file itself

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:16-18`, `:99-103`, `:341-348`

**Issue.**

1. `:16-18` — "Plan 10-04 adds the check-4 unreachability legs … **That later section does not exist
   yet**; do not expect an `unreachab`-substring test name to collect anything from this plan." The
   section is present at `:1027-1234` in the same file. A reader following the instruction will
   conclude a shipped control is missing.
2. `:99-103` — the local builders are justified because "that file's own equivalent
   identity/citations builders **do not exist yet** — plan 10-02 Task 3 adds them." They exist:
   `_identity_covering` and `_citations` at `tests/test_portfolio_certification_gate.py:76-86`. The
   file already imports `_status_entry` and `_durable_anchor` from that module (`:68`), so the
   stated reason for *not* importing these two no longer applies. The comment additionally
   instructs future maintainers not to de-duplicate, on a premise that has expired.
3. `:341-348` — Test 3's pairing rationale rests on "the **real (pre-10-02) gate** never reads
   `identity`", which stopped being true at commit `30ff7e517e`. I verified both offender legs still
   fire against the shipped modules, so the control is sound; only its explanation is stale.

**Fix.** Rewrite all three in the present tense against the shipped state. For (2), either import
`_identity_covering`/`_citations` alongside the two already imported, or state the real current
reason for keeping local copies.

---

### WR-06: The asymmetry allowlist's per-module keying is decorative, and the expected-set constant duplicates the allowlist instead of deriving from it

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:885-888`, `:911-913`, `:970-972`

**Issue.** `_FIELD_SET_ASYMMETRY_ALLOWLIST` is a `dict[str, frozenset[...]]` keyed by module
filename, which reads as a *directional* allowlist ("this module may read that, the other may not").
The consumer flattens it:

```python
allowlist_union = frozenset().union(*_FIELD_SET_ASYMMETRY_ALLOWLIST.values())
observed_asymmetry = matrix_found ^ gate_found      # symmetric difference: direction erased
```

An entry added under the `portfolio_coverage_matrix.py` key would equally excuse the same pair
appearing only in the **gate**, and vice versa. The structure promises a directional control that
the comparison does not implement.

Separately, `_EXPECTED_GATE_FIELD_READS` at `:911-913` hard-codes `("status_entries[]", "value")`
rather than deriving from the allowlist, so editing the allowlist leaves the expected-set constants
behind — a third copy of the same fact in one file.

**Fix.**

```python
_EXPECTED_GATE_FIELD_READS: Final[frozenset[tuple[str, str]]] = (
    _EXPECTED_MATRIX_FIELD_READS
    | _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_certification_gate.py"]
) - _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_coverage_matrix.py"]

# and make the comparison directional:
assert (gate_found - matrix_found) == _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_certification_gate.py"]
assert (matrix_found - gate_found) == _FIELD_SET_ASYMMETRY_ALLOWLIST["portfolio_coverage_matrix.py"]
```

Then flatten the keys away if direction is genuinely not wanted — but do not keep a structure that
implies a check it does not perform.

---

### WR-07: The fixture-coverage gate is scoped to one file and forbids any deliberately-malformed envelope literal in it

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:489-510` (assertions at `:499-503`
and `:504-510`)

**Issue.** Two coupled problems.

1. **Over-strict.** The gate requires *every* dict literal in
   `tests/test_portfolio_certification_gate.py` carrying a `"schema_version"` key to also carry
   `"identity"` and `"citations"`. Its stated purpose is to keep clean-envelope fixtures repaired —
   but it cannot distinguish a clean fixture from a *deliberately malformed* one. A future negative
   test that writes an envelope literal without `identity` (a legitimate, indeed likely, test for
   the very check Phase 10 added) fails this gate as an "unrepaired fixture." The count pin
   `== 5` compounds it: the correct response to a new negative test is to edit two numbers in an
   unrelated file, which trains maintainers to widen the gate reflexively — historical-bite #3.
2. **Under-scoped.** The gate reads only `_PHASE_9_GATE_TEST_FILE`. The matrix's counterpart file
   `tests/test_portfolio_coverage_matrix.py` is unchecked, and both modules now share the same
   strict-union boundary, so a clean-envelope literal there is exactly as fragile.

**Fix.** Scope by intent rather than by shape — require the keys only on literals that reach a
boundary predicate cleanly, e.g. by restricting the walk to literals inside functions whose name
matches `_clean_*` / `*_clean_*`, or by tagging exempt literals with an explicit
`# boundary-fixture: intentionally-malformed` comment the walker honours. Then widen the file
surface to both portfolio test files.

---

## Info

### IN-01: `_boundary_verdicts`' keyword parameters shadow the module-level `matrix` / `gate` imports

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:156-166`

`from hayes_verify import portfolio_certification_gate as gate` / `... as matrix` (`:80-81`) bind
module-level names that the function's own `matrix=` / `gate=` parameters shadow. Harmless today —
the body uses only the parameters — but any future line inside that function needing
`gate.CERTIFICATION_STREAM_BLOCKED` would silently resolve to the injected predicate. Rename the
parameters to `matrix_predicate` / `gate_predicate`.

### IN-02: A vacuous assertion and three collection-time asserts

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:445`, `:144`, `:262`, `:266`

`assert len(probes) >= 8` at `:445` is over a literal 8-tuple three lines above — it can only fail
if someone edits the tuple *and* forgets the assert, and it is not the property that matters
(coverage of distinct failure modes, not arity). Consider asserting the probe *kinds* instead. The
module-scope asserts at `:144`, `:262`, `:266` are stripped under `python -O`; pytest never runs
`-O`, so this is a note rather than a defect.

### IN-03: Private cross-test-module imports

**File:** `tests/test_portfolio_envelope_boundary_agreement.py:68`

`from test_portfolio_certification_gate import _durable_anchor, _status_entry` reaches across test
modules for underscore-private names and relies on pytest's rootdir `sys.path` insertion (no
`__init__.py`, no package qualifier). It works and is disclosed at `10-BOUNDARY-DECISIONS.md:163`
as a permitted exception. Worth promoting the shared builders to `tests/conftest.py` if a third
consumer appears — and see WR-05(2): the stated reason for importing two builders while duplicating
two others no longer holds.

---

_Reviewed: 2026-09-04T01:58:04Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
_Interpreter: `./.venv/Scripts/python.exe` (T-1-28 honoured). No source file modified; nothing committed._
