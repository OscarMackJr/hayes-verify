# Phase 11: Controls That Actually Enforce - Pattern Map

**Mapped:** 2026-09-04
**Files analyzed:** 8 (2 new, 6 modified — including the two Phase 9 doc edits)
**Analogs found:** 8 / 8

All citations below were re-verified directly against the live tree in this pass (not merely
copied from 11-RESEARCH.md), except where explicitly marked "per RESEARCH.md, not independently
re-read." Two corrections to RESEARCH.md are noted where the live tree disagreed or added
information RESEARCH.md did not surface (see `## Corrections and Additions to RESEARCH.md`).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_portfolio_enforced_claim_gate.py` (new, D11-12) | test / static-analysis gate | batch (AST sweep over a derived file surface) | `tests/test_portfolio_envelope_boundary_agreement.py` (10-06/10-08 machinery) + `tests/test_portfolio_phase_governance.py` (synthetic-offender idiom, module surface glob) | exact — same repo, same "gate imports proven helpers, writes its own non-vacuity legs" shape |
| New absence-pin test for D11-08 (CONTROL-02; file TBD, `stream_`-stem home recommended) | test / static-analysis gate | batch (import-target sweep) | `tests/test_stream_phase_governance.py:141-161` `test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` | exact — identical shape: "who imports X," not "what does X import" |
| New D11-02 two-derivation-pin + mutation-control tests (CONTROL-01; home in `tests/test_stream_portfolio_reader.py` and/or `tests/test_stream_identity_authority.py`) | test / cross-check | transform (derive two values, pin `==`) + batch (non-vacuity via synthetic mutation) | 10-06's derive-then-pin pattern (`_called_names_within` pinned against `_BOUNDARY_SURFACE_FUNCTIONS`) and `tests/test_portfolio_phase_governance.py:294` synthetic-offender idiom | role-match — 10-06 pins a call-graph closure, not a string prefix, but the "independent derivation pinned `==`" shape is identical |
| A Phase 11 decision record (D11-07's disclosure home) | doc / decision-record | file-I/O (markdown, no code) | `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` § Section 6 | exact — CONTEXT.md names this precedent explicitly |
| `src/hayes_verify/stream_portfolio_reader.py:128-132` (comment only) | utility (module-level constant table) | CRUD (dict literal, read at `:198`) | same file's own `:134-136` comment for `_ARTIFACT_PATHS_BY_STREAM` (a correctly-worded neighbor in the same module) | exact — same file, same shape, correctly-worded sibling |
| `src/hayes_verify/stream_identity_authority.py` (module docstring only) | utility (module docstring) | n/a (prose) | the same file's own docstring, paragraph 2 (`:10-17`), which already names its enforcing tests by `module::test_name` | exact — the new paragraph should match the file's own existing citation style |
| `tests/test_stream_portfolio_reader.py:210-223` (modify: literals → derived prefixes) | test | transform | none needed — this is the file being edited; D11-02's new derivation helper is the analog for what replaces the literals | n/a (in-place edit) |
| `tests/test_stream_identity_authority.py:159-181` (modify: `startswith` → `==`) | test | transform | 10-08/10-06's "assert equality, not containment" convention, stated explicitly at `test_stream_phase_governance.py:142-143` ("Equality against the pinned mapping, never containment — a containment check would let a third file quietly acquire the capability") | exact — this repo already states the equality-over-containment rule elsewhere |
| `.planning/phases/09-.../09-CONTEXT.md:391-394`, `09-02-PLAN.md:110-118` (prose only) | doc | n/a | `10-BOUNDARY-DECISIONS.md` § Section 6 (the precedent for editing and disclosing a Phase 9 passage) | exact |

---

## Pattern Assignments

### `tests/test_portfolio_enforced_claim_gate.py` (new — CONTROL-03's entire gate)

**Verified name-collision check (D11-12's own prerequisite).** `_PRIOR_PHASE_NAME_MARKERS`
(`tests/test_aa4_suite_lint.py:673-685`) is an 11-tuple, every entry `aa4_*`-prefixed
(`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result`,
`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization`,
`aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`). `"enforced_claim_gate"`
matches none of them — the name in D11-12's own example clears
`test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`
(`tests/test_portfolio_phase_governance.py:268-291`), confirmed `[VERIFIED]` by direct substring
check against the live 11-tuple.

**Imports pattern — what to import vs. re-derive.**

Cross-file `from test_X import name` (bare module name, not a package path) is a proven, repeated
convention in this repo — 11+ confirmed instances. The two working examples closest to what the new
gate needs:

```python
# tests/test_portfolio_envelope_boundary_agreement.py:76-92 (verified live)
from test_portfolio_certification_gate import (
    _citations, _durable_anchor, _identity_covering,
    _permissive_refusal_skipping_the_read_state_check, _status_entry,
)
from test_portfolio_phase_governance import (
    _VERDICT_TOKEN_FOUR_FRAGMENTS, ..., _portfolio_module_files, _portfolio_schema_files,
)
```

```python
# tests/test_stream_phase_governance.py:70-75 (verified live)
from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES, _import_targets
from test_d8_closure_interpreter_binding import (
    Invocation,
    _bare_python_invocations,
    _python_invocations,
)
```

The new gate should do the same for the machinery D11-10 names:

```python
from test_portfolio_envelope_boundary_agreement import (
    _called_names_within,          # 10-06 call-graph closure, :989-1015
    _test_module_stems,            # 10-08 resolver, :2387-2395
    _cited_test_names,             # 10-08 resolver, :2398-2404
    _collected_test_function_names,  # 10-08 resolver, :2407-2418
)
```

**The copy-ban's exact scope, verified.** `tests/test_portfolio_purity.py:39-50`
(`test_the_purity_helpers_are_imported_not_copied`) is a **self-check of that one file's own
source** — it does `Path(__file__).read_text(encoding="utf-8")` (line 45) and asserts neither
`def assert_pure` nor `def import_closure` appears in **its own** text. It does not sweep any other
file. Confirmed by direct read: the docstring at `test_portfolio_purity.py:1-12` says so explicitly
("`assert_pure` and `import_closure` are **imported**... never reimplemented here"), and the
assertion body only ever reads `Path(__file__)`. **This ban cannot reach a new
`test_portfolio_enforced_claim_gate.py` file at all** — it has no glob, no sweep, nothing beyond
its own `__file__`. It also only bans two specific names (`assert_pure`, `import_closure`), never
`_called_names_within` or the 10-08 resolver trio. **Conclusion for the planner:** the new gate is
free to import `_called_names_within` / `_test_module_stems` / `_cited_test_names` /
`_collected_test_function_names` bare from `test_portfolio_envelope_boundary_agreement` with zero
risk of tripping any existing copy-ban.

**How copy-and-scope-never-widen and import-don't-copy coexist.** These are not in tension; they
apply to two different things:
- **What gets imported (never re-derived):** generic analysis primitives with no phase-specific
  knowledge baked in — `_called_names_within` (any def-table/root-set), the 10-08 resolver trio
  (any document text/module-stem set), `_import_targets` (any source text). These have no
  phase-specific constant baked in and importing them costs nothing while re-deriving them would
  fork two AST walkers that must now be kept in sync by hand.
- **What gets re-derived (never widened onto a closed prior phase's own gate):** the *scoped
  surface* and the *own test file*. `_CITATION_SOURCE_FILES`
  (`test_portfolio_envelope_boundary_agreement.py:2377-2380`) is explicitly "not generically
  reusable — it names two specific files chosen because that is where [Phase 10's] citations
  happened to resolve." The new gate must build its **own** equivalent tuple/derivation naming
  wherever *its own* markers should resolve — almost certainly the eight swept modules' own test
  files plus the gate file itself — never extend Phase 10's `_CITATION_SOURCE_FILES` in place. Same
  discipline for the eight-module discovery glob (D11-14): a fresh `Path.glob` call in the new file,
  not an import of `_portfolio_module_files()` (which globs only `portfolio_*.py`, not the
  `stream_*.py` half of D11-11's surface).

**Idiom 1 — synthetic-offender, two full examples (D11-13).**

`tests/test_portfolio_phase_governance.py:294-305`:
```python
def test_the_name_marker_detector_fires_on_a_synthetic_colliding_name() -> None:
    """Mandatory non-vacuity control (CLAUDE.md's threat-model rule): drives the same
    substring-collision predicate against a synthetic path name built here, in the test body, from
    one of the eleven real markers -- proving the detector can actually fire -- before it is
    trusted to assert an absence over Phase 9's real file surface."""
    marker = _PRIOR_PHASE_NAME_MARKERS[0]
    synthetic_name = f"portfolio_{marker}_synthetic.py"

    firing_markers = [m for m in _PRIOR_PHASE_NAME_MARKERS if m in synthetic_name]
    assert firing_markers == [marker], (
        f"the synthetic colliding name did not fire the detector as expected: {firing_markers}"
    )
```

`tests/test_portfolio_phase_governance.py:509-518`:
```python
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

Also present, same shape, confirmed live at `:695-728`
(`test_the_span_detector_fires_on_a_synthetic_portfolio_row`, builds a synthetic matrix dict inline)
and `:825-...` (`test_the_arithmetic_visitor_fires_on_synthetic_offenders`, builds synthetic
*source strings* — the closest of the four to D11-13's own "in-test Python source string parsed by
the gate's own analyser" idiom):

```python
# tests/test_portfolio_phase_governance.py:837-843
addition_findings = _findings(
    "def build_column():\n"
    "    computed = aa4_cell_value + ruby_cell_value\n"
    "    return computed\n"
)
assert addition_findings.get(("build_column", "Add"), 0) == 1
```

**All four share one structural placement: the non-vacuity leg is its own separate `test_` function,
immediately following the positive/real-surface test it validates**, never inlined inside the real
sweep. `test_the_name_marker_detector_fires_on_a_synthetic_colliding_name` (294) follows
`test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` (268); `test_the_matrix_key_walker_
finds_a_planted_key` (509) follows `test_no_matrix_structural_key_carries_a_verdict_token` (487);
`test_the_span_detector_fires_on_a_synthetic_portfolio_row` (695) follows the real-surface span
test immediately above it; `test_the_arithmetic_visitor_fires_on_synthetic_offenders` (825)
precedes the real-surface sweep it backs (the one documented exception — read its own docstring at
826-829: "the visitor must be proven capable of firing **before** the real-surface gate below ever
trusts it"). **The house rule, not the ordering, is invariant: adjacent, one test each, and the
docstring states which direction the trust flows.**

**Idiom 2 — derived-oracle-pinned-`==`, and the rejected floor-plus-superset variant (D11-14).**

The house pattern (10-06 general shape — independently derive, pin `==`):
```python
# tests/test_portfolio_envelope_boundary_agreement.py:989-1015 (verified live)
def _called_names_within(tree: ast.Module, roots: frozenset[str]) -> frozenset[str]:
    """Build the module-level function/async-function def table from `tree.body`, then walk the
    transitive closure of names reachable from `roots`, following an `ast.Call` only when
    `node.func` is an `ast.Name` whose `id` is itself in the def table. Returns the visited-name
    frozenset (including the roots). This is the independent derivation
    `_BOUNDARY_SURFACE_FUNCTIONS` is pinned against -- it never reads that constant."""
    def_table: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {
        stmt.name: stmt
        for stmt in tree.body
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    visited: set[str] = set()
    frontier: list[str] = [name for name in roots if name in def_table]
    while frontier:
        name = frontier.pop()
        if name in visited:
            continue
        visited.add(name)
        for node in ast.walk(def_table[name]):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in def_table
                and node.func.id not in visited
            ):
                frontier.append(node.func.id)
    return frozenset(visited)
```

For D11-14's own discovery pin, the model is 10-08's four-leg non-vacuity harness applied to a
`Path.glob`-derived set instead of a citation set — same shape as
`_portfolio_module_files()`/`_portfolio_schema_files()`
(`tests/test_portfolio_phase_governance.py:444-457`, verified live):
```python
def _portfolio_module_files() -> tuple[Path, ...]:
    """Every `src/hayes_verify/portfolio_*.py` module, derived from the tree rather than a
    hand-written enumeration."""
    files = tuple(sorted(REPO_ROOT.joinpath("src", "hayes_verify").glob("portfolio_*.py")))
    assert files, "portfolio module surface derivation found nothing -- vacuous derivation"
    return files
```
D11-14's own version must glob **both** `portfolio_*.py` and `stream_*.py` (D11-11's eight-module
surface spans both stems; `_portfolio_module_files()` alone only reaches four of the eight) and
assert the resulting set `==` a hand-declared 8-name frozenset, with a non-vacuity leg proving a
deliberately narrowed in-test copy is caught (10-08 leg 1/3 shape — mutate a copy, not the
filesystem).

**Rejected floor-plus-superset variant, for contrast (D11-14 explicitly rejects this shape):**
```python
# tests/test_portfolio_envelope_boundary_agreement.py:791-802 (cited, function signature)
def test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files() -> (
    None
):
```
This floors a count at 5 (not `==`) and separately asserts the *set* of enclosing function names is
a **superset** of three named repair sites. It "survives a legitimate ninth module but a narrowing
that still leaves the eight present goes unnoticed" — exactly why D11-14 rejects it for discovery,
even though it remains the right shape for a genuinely open-ended surface (10-09's own use case).

**Idiom 3 — call-graph closure, exact signature (already quoted above under Idiom 2).** Recursion
bound: a `visited: set[str]` guard plus a `frontier: list[str]` worklist; a name already visited is
never re-queued, so termination is bounded by `len(def_table)` with no explicit depth limit needed.
Return type: `frozenset[str]`, roots included. **Limitation directly relevant to D11-10's own
name-reference walk:** it only follows `ast.Call` nodes whose `func` is a bare `ast.Name` present
in the *same module's* top-level def table — it does not follow `ast.Attribute` calls
(`self.foo()`, `module.foo()`) and does not descend into nested/class-method defs. D11-10's
constant-*reference* walk needs a different visitor shape re-purposing this closure's "roots and
worklist" skeleton, not this exact predicate (swap "is `node.func.id` in the def table" for "does
any `ast.Name`/`ast.Attribute` reference the constant's name inside the closure's function
bodies").

**Idiom 4 — cross-file citation resolution, all four helpers and all four non-vacuity legs, verified
live at `tests/test_portfolio_envelope_boundary_agreement.py:2377-2554`:**
```python
def _test_module_stems() -> frozenset[str]:
    """... derives from the tree rather than hand-written ..."""
    stems = frozenset(p.stem for p in _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("tests").glob("test_*.py"))
    assert stems, "test module stem derivation found nothing -- vacuous derivation"
    return stems


def _cited_test_names(document_text: str, module_stems: frozenset[str]) -> frozenset[str]:
    """Every `test_[a-z0-9_]+` identifier named in `document_text` ... minus `module_stems`."""
    raw = frozenset(re.findall(r"\btest_[a-z0-9_]+", document_text))
    return raw - module_stems


def _collected_test_function_names(source_text: str) -> frozenset[str]:
    """Every top-level `def test_...`/`async def test_...` name in `source_text`, found by
    parsing the AST rather than by grepping for the substring `def test_`."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
            names.add(node.name)
    return frozenset(names)
```
The four non-vacuity legs, at `:2501-2553` (exact line ranges confirmed live):
1. **2501-2511** — invented, *prefixed* name → must be reported unresolved.
2. **2513-2523** — real, shipped, prefixed name → must **not** be reported unresolved.
3. **2525-2538** — invented **unprefixed** name → must still be extracted and reported unresolved
   (proves the `\btest_` widening beyond a prefixed-only regex is real).
4. **2540-2553** — a document naming both a real cross-file function and the module stem it lives
   in → the function name is kept, the module stem is dropped (proves the stem exclusion
   discriminates).

D11-10 needs **two additional legs beyond these four**, in the name-reference-walk direction (not
the resolution direction): (a) a marker naming a real, resolved test that does not reference the
constant must be caught — the ready-made real-world fixture for this is
`test_the_reason_vocabularies_do_not_overlap_across_streams` itself (WARNING-1's own regression
case, quoted in full below); (b) a marker naming a real test that does reference the constant
(directly or via a called helper, exercising the call-graph closure) must pass.

**Idiom 5 — import-closure/purity assertion (D11-08's absence pin — not `assert_pure`, the
right-shaped precedent).**
```python
# tests/test_aa4_suite_offline.py:459-471 (verified live)
def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string, plus WR-05's
    dynamic-import closure ... For `import a.b` this returns {"a.b"}. For `from a.b import c` this
    returns {"a.b", "a.b.c"} ...
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
```
Used, with its own non-vacuity leg, at `tests/test_stream_phase_governance.py:141-161` (verified
live):
```python
def test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module():
    """T-7-20's enforcing check. Equality against the pinned mapping, never containment -- a
    containment check would let a third file quietly acquire the capability."""
    assert "subprocess" in _import_targets("import subprocess\n")

    discovered = _derive_phase_seven_surface()
    offenders: dict[str, frozenset[str]] = {}
    for entry in sorted(discovered):
        source_text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        targets = _import_targets(source_text)
        found = frozenset(targets) & _NETWORK_CAPABLE_MODULES
        if found:
            offenders[entry] = found

    assert offenders == _PHASE_SANCTIONED_IMPORTS, (
        f"phase-seven network-capable-import offenders drifted from the pinned map. ..."
    )
```
`assert_pure`/`import_closure` (imported from `test_aa4_launcher_purity`, banned from copying at
`test_portfolio_purity.py:39-50`) check a module's own **forward** closure — the wrong direction for
"does anything else import X?" `_import_targets` + a derived file surface is the correct-direction,
already-proven pattern; D11-08's absence pin should import `_import_targets` bare from
`test_aa4_suite_offline` and sweep every `src/hayes_verify/*.py` file except
`stream_identity_authority.py` itself, asserting `"hayes_verify.stream_identity_authority"` never
appears as (or as a dotted prefix of) any returned target.

**Marker precedent — the model for `# enforced-by:` (verified live, `test_portfolio_envelope_
boundary_agreement.py:736, 781-788`):**
```python
_BOUNDARY_FIXTURE_EXEMPTION_MARKER: Final[str] = "# boundary-fixture: intentionally-malformed"

def _literal_is_exempt(node: ast.Dict, source_lines: list[str]) -> bool:
    """`True` when `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` appears on the literal's own `lineno`
    source line (1-indexed) or on the line immediately above it."""
    own_index = node.lineno - 1
    candidate_indices = (
        index for index in (own_index - 1, own_index) if 0 <= index < len(source_lines)
    )
    return any(_BOUNDARY_FIXTURE_EXEMPTION_MARKER in source_lines[index] for index in candidate_indices)
```
Called as `source_lines = source_text.splitlines()` then `_literal_is_exempt(node, source_lines)` —
a **plain substring match on raw text lines located by the AST node's own `.lineno`**, not
`tokenize`. This is the closest shipped precedent for D11-09's marker: substring-match on the
constant's own source line or the line(s) immediately adjacent, keyed off the `ast.AnnAssign`/
`ast.Assign` node's `.lineno`. D11-09's marker needs to scan a **multi-line contiguous comment
block**, not just one adjacent line (claim comments in this codebase routinely span 5-9 lines,
confirmed by the retrofit blast-radius inventory in 11-RESEARCH.md's Part C) — this is a
**widening** of `_literal_is_exempt`'s one-line-above shape, not a verbatim reuse.

### Regression case the gate must catch — WARNING-1 (verified live, full function body)

```python
# tests/test_stream_portfolio_reader.py:210-223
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
Confirmed: never references `_REASON_PREFIX_BY_STREAM` by name, by attribute, or transitively (it
calls no helpers, so `_called_names_within`'s closure over it is just itself). An
existence/resolution-only marker resolver would mark this test's citation fully satisfied. Only a
name-reference walk over its own AST body (and anything it calls) catches this — this is the test
case the new gate's non-vacuity legs must include as a **real historical fixture**, not merely a
synthetic string.

---

### CONTROL-01 test edits — `tests/test_stream_portfolio_reader.py:210-223` and `tests/test_stream_identity_authority.py:159-181`

**`tests/test_stream_identity_authority.py:159-181`** (verified live, full function):
```python
def test_the_stream_tables_match_the_adapters():
    """The module's three duplicated tables (`STREAM_IDS`, `MODULE_NAME_BY_STREAM`,
    `REASON_PREFIX_BY_STREAM`) equal the three adapters' own constants by equality -- the same
    duplicate-then-cross-check discipline `PINNED_COMMIT`/`ARTIFACT_PATHS` already carry."""
    adapters = {
        stream_adapter_aa4.STREAM_ID: stream_adapter_aa4,
        stream_adapter_ruby.STREAM_ID: stream_adapter_ruby,
        stream_adapter_cpp3.STREAM_ID: stream_adapter_cpp3,
    }
    assert set(STREAM_IDS) == set(adapters)
    assert MODULE_NAME_BY_STREAM == {
        stream_id: adapter.MODULE_NAME for stream_id, adapter in adapters.items()
    }

    for stream_id, adapter in adapters.items():
        own_prefix = REASON_PREFIX_BY_STREAM[stream_id]
        assert all(code.startswith(own_prefix) for code in adapter.PRIMARY_REASON_PRECEDENCE)
        for other_stream_id, other_prefix in REASON_PREFIX_BY_STREAM.items():
            if other_stream_id == stream_id:
                continue
            assert not any(
                code.startswith(other_prefix) for code in adapter.PRIMARY_REASON_PRECEDENCE
            )
```
D11-03 leg 3 strengthens the `startswith` legs (lines 174-181, the `for stream_id, adapter in
adapters.items(): ...` block) to equality against D11-02's derived-and-pinned prefix. The already-
existing equality legs immediately above (`assert set(STREAM_IDS) == set(adapters)`,
`assert MODULE_NAME_BY_STREAM == {...}`) are the in-file model for "equality, not containment" —
D11-03's strengthening makes the third table match the discipline the first two already use in the
same function.

**`tests/test_stream_portfolio_reader.py:221-223`** (verified live, the three literals in
question, full function quoted above under "Regression case"). D11-03 leg 2 re-points these three
`code.startswith("PORT_AA4_")` / `"PORT_RB_"` / `"PORT_CPP3_"` literals at D11-02's derived
prefixes, and — separately, per D11-10 — this same test becomes the historical negative-leg fixture
for the new gate.

**Production comment being corrected — `src/hayes_verify/stream_portfolio_reader.py:123-132`**
(verified live):
```python
# D7-07's reason-code namespace prefixes, one per stream. Disjointness and totality (every code in
# every stream's PRIMARY_REASON_PRECEDENCE starts with exactly its own prefix) is asserted and
# shipped as tests/test_stream_portfolio_reader.py::
# test_the_reason_vocabularies_do_not_overlap_across_streams -- this module reuses that already-
# proven prefix table rather than building a second one.
_REASON_PREFIX_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "PORT_AA4_",
    "ruby": "PORT_RB_",
    "cpp3": "PORT_CPP3_",
}
```
This is WARNING-1 itself, and its own text is a worked example of the defect this phase exists to
close: a `module::test_name` citation (the exact CLAUDE.md-compliant shape) to a test that, when
read (above), never touches this dict. D11-04's discretion — cite by symbol, not line — is already
this comment's own style (it cites `test_the_reason_vocabularies_do_not_overlap_across_streams` by
name, no line number), so the corrected comment should keep that citation style and change only
*what* it claims: name the new D11-02 derivation test(s) instead, and word the claim so it survives
CONTROL-03's own claim-phrase-plus-marker convention (i.e., carry a `# enforced-by:` marker once
D11-09 lands, or be worded to need none).

**Correctly-worded sibling in the same file, for contrast** — `stream_portfolio_reader.py:134-141`:
```python
# stream_id -> that stream's own adapter's ARTIFACT_PATHS, read directly from each pure adapter
# module rather than duplicated as a fourth literal copy here. An identity entry's declared_by must
# be a member of its own stream's set, never another stream's.
_ARTIFACT_PATHS_BY_STREAM: Final[dict[str, tuple[str, ...]]] = {
    "aa4": stream_adapter_aa4.ARTIFACT_PATHS,
    "ruby": stream_adapter_ruby.ARTIFACT_PATHS,
    "cpp3": stream_adapter_cpp3.ARTIFACT_PATHS,
}
```
This one is a live dict comprehension over each adapter's own constant (genuinely not a duplicate);
`_REASON_PREFIX_BY_STREAM` is, by contrast, three hand-typed literal strings that happen to equal
each adapter's derivable prefix today. D11-01's chosen fix (derive from
`PRIMARY_REASON_PRECEDENCE`, not read a fourth `REASON_PREFIX` constant) does not make
`_REASON_PREFIX_BY_STREAM` into a live read like its neighbor — it stays a literal dict, now backed
by a passing derivation-equality test rather than an unread citation.

---

### `src/hayes_verify/stream_identity_authority.py` module docstring (CONTROL-02's canonical home, D11-06)

**Existing citation style to match**, verified live at `:10-17`:
```python
This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_identity_authority_import_closure_is_allowlisted`,
created by plan 08-06 Task 2. `assert_pure` checks a **subset** relation (`tops <= ALLOWED_IMPORTS`)
and so is the weaker half of the word "exactly" above; the exact-set pin is
`::test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules`, added by
08-REVIEW.md WR-03 because the sentence you are reading cited the stronger claim while only the
weaker one was enforced.
```
This paragraph is the module's own worked example of citing `module::test_name` for a claim, plus
naming the *weaker* mechanism explicitly rather than overclaiming — exactly the shape D11-05's
"name the protection that does run" and D11-08's "name the absence-asserting test" both need. The
new CONTROL-02 paragraph should follow this citation grammar: name `_verify_envelope_provenance`'s
two legs and the certification gate's own checks (the production protections that do run), then
name the new absence-pinning test by `module::test_name`.

---

### Phase 11 decision record (D11-07's disclosure home)

**Analog:** `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` § Section 6
(`:184-263`, read in full). Structural shape to copy:
1. A `## Section N — The D<phase>-<decision> disclosure` heading naming the decision that
   authorizes the edit.
2. State which prior-phase file(s) were touched and under what explicit exception (Phase 10: "a
   fixture-builder repair, not a gate change"; Phase 11 equivalent, per D11-07: reconciling a
   contradiction between two Phase 9 passages, not a scope change).
3. Enumerate every touched site by name/line, with a **before/after** or at least a "what changed"
   statement per site.
4. State the no-collateral-change proof and *how it was checked* — Phase 10 used
   `git diff -U0 -- <file> | grep -E "^[+-][[:space:]]*assert"` printing nothing. Phase 11's
   equivalent for a prose-only edit would be the same idea applied to the two `.md` files (no code
   assertion changed) — name the actual check, per CLAUDE.md's own rule.
5. Close with "Enforced going forward, not merely remembered" naming the new test that pins the
   corrected claim (D11-07/D11-08's own new absence-pin test) — mirrors Section 6's closing pattern
   exactly ("The docstring no longer asserts the one-difference claim itself; it cites the test that
   enforces it").
6. Trailer: `*Phase: 11-controls-that-actually-enforce*` / `*Written: <date>, as part of plan
   11-0N*`.

---

## Shared Patterns

### Equality over containment
**Source:** `tests/test_stream_phase_governance.py:142-143` (comment) and the already-passing
`STREAM_IDS`/`MODULE_NAME_BY_STREAM` legs inside `test_the_stream_tables_match_the_adapters`
(`tests/test_stream_identity_authority.py:168-171`).
**Apply to:** D11-02's prefix pin, D11-03's leg-3 strengthening, D11-14's discovered-set pin — every
new equality assertion in this phase should be `==`, never `startswith`/subset, per this repo's own
stated rule: "Equality against the pinned mapping, never containment — a containment check would
let a third file quietly acquire the capability."

### Derive-from-tree, assert-non-empty
**Source:** `tests/test_portfolio_phase_governance.py:444-449` (`_portfolio_module_files`) and
`tests/test_portfolio_envelope_boundary_agreement.py:2387-2395` (`_test_module_stems`).
**Apply to:** D11-14's eight-module discovery, and any file-surface derivation the new gate needs.
Shape: `Path.glob(...)`, `tuple(sorted(...))`, `assert files, "<surface name> derivation found
nothing -- vacuous derivation"`.

### Non-vacuity leg is a separate, adjacent `test_` function
**Source:** all four `test_portfolio_phase_governance.py` synthetic-offender instances (294, 509,
695, 825).
**Apply to:** every new gate component in this phase — D11-02's mutation control, D11-08's
synthetic-importer leg, D11-10's two new legs, D11-13's synthetic false-claim offender, D11-14's
discovery non-vacuity leg. Never inline a negative-control assertion inside the positive test.

### Cross-file test-helper import, never a re-derivation of generic AST machinery
**Source:** 11+ confirmed instances repo-wide (see list above); the two closest are
`test_portfolio_envelope_boundary_agreement.py:76-92` and `test_stream_phase_governance.py:70-75`.
**Apply to:** `_called_names_within`, `_test_module_stems`, `_cited_test_names`,
`_collected_test_function_names`, `_import_targets` — import all five bare, by name, from the
modules that already ship them. Do not copy their bodies.

### `module::test_name` citation, no line numbers
**Source:** `src/hayes_verify/stream_identity_authority.py:12,15-16` and the corrected form D11-04
follows from 10-10's precedent.
**Apply to:** every corrected/new comment or docstring claim this phase writes (CONTROL-01's fixed
comment, CONTROL-02's new docstring paragraph, any D11-09 retrofit rewording).

---

## Copy vs. Import vs. Re-derive — Summary Table

| Thing | Copy? | Import bare? | Re-derive fresh? |
|---|---|---|---|
| `_called_names_within` | No | **Yes**, from `test_portfolio_envelope_boundary_agreement` | — |
| `_test_module_stems` / `_cited_test_names` / `_collected_test_function_names` | No | **Yes**, same module | — |
| `_import_targets` | No | **Yes**, from `test_aa4_suite_offline` | — |
| `assert_pure` / `import_closure` | **Forbidden** (`test_portfolio_purity.py:39-50`, self-scoped but stated as policy) | Only if the gate needs a forward-closure check (it doesn't, per D11-05/D11-08) | — |
| `_CITATION_SOURCE_FILES` (10-08's own tuple) | No | No — it is scope-specific to Phase 10's own citations | **Yes** — build the gate's own tuple naming its own resolution surface |
| Eight-module discovery glob | No | No — `_portfolio_module_files()` only reaches 4 of 8 | **Yes** — fresh `Path.glob` over both `portfolio_*.py` and `stream_*.py` |
| `# enforced-by:` marker detection | No prior marker code does exactly this | Model the *shape* of `_literal_is_exempt`, but it is one-line/adjacent-line only | **Yes** — write a new multi-line contiguous comment-block scanner (see AST/tokenize findings, below) |

---

## AST-Walking and Comment-Reading Idiom (as requested)

**Module-level constant discovery.** Every existing example in this repo walks `tree.body` (never
`ast.walk` for this specific purpose, to stay at module scope) checking
`isinstance(stmt, (ast.Assign, ast.AnnAssign))` — e.g. RESEARCH.md's own retrofit-blast-radius
method description (`## Retrofit Blast Radius (Part C)`), and the general pattern every
`_portfolio_module_files()`-style helper uses for *files*, extended one level to *statements* inside
a file. No shipped test currently does this generically and reusably as an importable helper — the
12-hit retrofit inventory in 11-RESEARCH.md was produced by an ad-hoc, throwaway
`./.venv/Scripts/python.exe -c "..."` script (see RESEARCH.md `## Sources`), not by any function
living in `tests/`. **This means D11-09's constant-plus-comment discovery is new code, not an
import.**

**Does anything already read comments?** Yes, one thing, but it is not the closest shape:
`tests/test_aa4_suite_lint.py:352-363` (verified live) reads comments via Python's own tokenizer:
```python
def _noqa_codes_in_comment_tokens(source_text: str) -> set[str]:
    """Return every rule code named by a suppression directive found in `source_text`'s own
    **comment tokens**, via Python's own tokenizer -- not in raw text (WR-G07)..."""
    codes: set[str] = set()
    for token in tokenize.generate_tokens(io.StringIO(source_text).readline):
        if token.type == tokenize.COMMENT:
            codes.update(_noqa_codes_in_source(token.string))
    return codes
```
This is a real, shipped, `tokenize`-based comment reader — it exists in this codebase. But its
question is "does any comment anywhere in this file contain a suppression code," not "is *this*
comment the one immediately preceding *this* constant" — it discards line position entirely.

The **closer-shaped** precedent, used for exactly the "marker on the line at/adjacent to a specific
AST node" problem D11-09 has, is `_literal_is_exempt`
(`tests/test_portfolio_envelope_boundary_agreement.py:781-788`, quoted in full above): it does
**not** use `tokenize`. It uses `source_text.splitlines()` (plain string split) and correlates via
the AST node's own `.lineno`, checking the node's own source line and the one line immediately
above for a marker substring.

**What the planner should build, concretely:** neither existing helper is a direct fit as-is.
`_literal_is_exempt`'s node-to-nearby-raw-line correlation is the right *mechanism* (`ast` alone
never sees comments — Python's AST simply drops them — so pairing `ast.Assign`/`ast.AnnAssign`
`.lineno` with `source_text.splitlines()` is necessary), but it must be **widened from "one line
above" to "a contiguous comment block above"**, since this codebase's real claim comments span 5-9
lines (11-RESEARCH.md, `## Retrofit Blast Radius`, confirmed by the read of
`stream_portfolio_reader.py:123-132` above — a 5-line comment). The shape: walk upward from
`node.lineno - 2` while each line, stripped, starts with `#`, collect the contiguous run, then
search that joined block for the `# enforced-by:` marker and, separately, for the claim-phrase
regex. **State this explicitly to the planner: this contiguous-comment-block extraction is a
genuinely new capability for this codebase — no existing test does it — built from two proven,
separately-shipped ingredients (`ast.Assign`/`ast.AnnAssign` node discovery, and
`_literal_is_exempt`'s node-to-raw-line correlation), not copied wholesale from either.**

`tokenize` remains available and precedented in this repo (`test_aa4_suite_lint.py`) if the planner
prefers a token-stream approach over line-splitting — both are legitimate, shipped idioms here — but
line-splitting keyed off `.lineno` is the one that already solves the "attached to *this specific*
node" half of the problem, which `tokenize.COMMENT` alone does not.

---

## Corrections and Additions to RESEARCH.md

1. **RESEARCH.md never mentions `tokenize`.** It is real, shipped, and used for exactly
   "read comments in source text" (`test_aa4_suite_lint.py:352-363`,
   `_noqa_codes_in_comment_tokens`). It answers a different question (any comment anywhere) than
   D11-09 needs (the comment attached to one specific node), so it does not change the "new
   capability" conclusion, but the planner should know it exists rather than treat comment-reading
   as wholly unprecedented in this codebase.
2. **`test_portfolio_purity.py:40-50`'s copy-ban** — RESEARCH.md says "off by one line" (function at
   39-50, cited as 40-50). Re-verified: `def test_the_purity_helpers_are_imported_not_copied():` is
   at line 39. RESEARCH.md's correction stands; confirmed independently.
3. All other citations pulled into this document (10-06/10-08 line ranges, the four synthetic-
   offender line numbers, the two Phase 9 passages, `stream_identity_authority.py`'s docstring
   citation style, `_import_targets`' signature) were independently re-read against the live tree in
   this pass and matched RESEARCH.md exactly.

## Metadata

**Analog search scope:** `tests/test_portfolio_envelope_boundary_agreement.py`,
`tests/test_portfolio_phase_governance.py`, `tests/test_portfolio_purity.py`,
`tests/test_stream_phase_governance.py`, `tests/test_aa4_suite_offline.py`,
`tests/test_aa4_suite_lint.py`, `tests/test_stream_portfolio_reader.py`,
`tests/test_stream_identity_authority.py`, `src/hayes_verify/stream_portfolio_reader.py`,
`src/hayes_verify/stream_identity_authority.py`, `src/hayes_verify/stream_adapter_aa4.py`,
`.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md`,
`.planning/phases/09-coverage-matrix-portfolio-certification-gate/{09-CONTEXT.md,09-02-PLAN.md}`.
**Files scanned (direct read, this pass):** 14.
**Pattern extraction date:** 2026-09-04.
