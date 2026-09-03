# Phase 10: Envelope Boundary Agreement - Research

**Researched:** 2026-09-03
**Domain:** Cross-module invariant enforcement (two independent boundary predicates over the same
untrusted input) via AST-based governance gates, in a zero-runtime, test-tier-only Python codebase.
**Confidence:** HIGH — every claim below is either read directly from the current tree (line numbers
verified against the actual files, not copied from CONTEXT.md) or drawn from CLAUDE.md/CONTEXT.md as a
locked decision. Two claims in CONTEXT.md do not survive verification; both are called out explicitly
below rather than silently corrected.

## Summary

Phase 10 is fully decided (D10-01..D10-17) before this research began — CONTEXT.md is unusually
complete and this document does not revisit any of those seventeen decisions. What it adds is the
measured mechanics the planner needs to turn each decision into concrete tasks: exact current line
ranges (several have drifted by 1 line from CONTEXT.md's citations, and two of CONTEXT.md's tool-name
citations point at the wrong file), a field-by-field table of what each predicate reads today, a
verified-sound structural claim for D10-10's leg (a), and — the single highest-value finding — two
additional call sites in `tests/test_portfolio_certification_gate.py` that build clean synthetic
envelopes *without* going through `_clean_envelope` and will break the same way `_clean_envelope`'s
callers break, once the gate gains `identity`/`citations` checks. D10-16 names only `_clean_envelope`
as the disclosed fixture repair; two more literal-dict builders in the same file need the same
identity/citations fields added or they silently start failing under the new checks. This is exactly
the "missed second file" class research priority 4 asked about, discovered one level deeper than
expected: not a second *file*, but two more inline envelope literals inside the one named file.

**Primary recommendation:** Follow D10-01 through D10-17 exactly as written. Before writing Task
acceptance criteria, (1) re-derive every `read_first` line citation against the ACTUAL ranges given
below — several are off by one line; (2) extend the repair scope of D10-16 to cover
`test_the_gate_accepts_a_synthetic_fully_clean_stream` (`:234-249`) and
`test_the_non_refusing_arm_is_reachable_at_all` (`:524-562`) in addition to `_clean_envelope`
(`:643-659`) — all three build literal envelopes lacking `identity`/`citations` and expect no-refusal
or a specific non-MALFORMED refusal; (3) when copying D10-06's AST-visitor shape, copy from
`_PortfolioArithmeticVisitor` in `tests/test_portfolio_phase_governance.py:761-808`, not from a class
literally named `_ArithmeticVisitor` — that name lives in a different file
(`tests/test_stream_phase_governance.py:798`) and is Phase 7/8's, not Phase 9's, copy-and-scope
precedent.

## Architectural Responsibility Map

Both modules already sit at the same tier; this phase does not move any capability across a tier
boundary, so the map below is a confirmation, not a design choice.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Envelope boundary/shape validation (matrix side) | Pure decision module (`portfolio_coverage_matrix.py`) | — | No I/O, no seam, tested by direct call — stays exactly where D9-01/D9-02 put it |
| Envelope boundary/shape validation (gate side) | Pure decision module (`portfolio_certification_gate.py`) | — | Same tier as above; D9-03's "reporter/decider" split is a split of *purpose*, not of *tier* — both are pure functions over plain dict arguments |
| Field-set agreement enforcement (new) | Test tier (`tests/test_portfolio_envelope_boundary_agreement.py`) | — | D10-05 requires the agreement to be *proven by a test*, never by a shared production import (which would break both exact-closure pins) |
| Envelope production (reference only, not edited) | Stream adapters (`stream_adapter_{aa4,ruby,cpp3}.py`) | — | Out of scope; both decision modules receive envelopes as plain arguments and never call the reader |
| Composition (reference only, not edited) | Test tier (`tests/test_portfolio_*.py` module-scoped `envelopes` fixtures) | — | Confirmed: neither module calls `stream_portfolio_reader.read_all_streams`; composition happens once, at the test tier, exactly as CONTEXT.md's Integration Points section states |

## Line-Citation Verification (read against the current tree, 2026-09-03)

Every citation below was independently re-read, not copied from CONTEXT.md. Format: **CONTEXT.md
citation → actual range/line → verdict.**

### `src/hayes_verify/portfolio_coverage_matrix.py`
| Citation | CONTEXT.md says | Actual | Verdict |
|---|---|---|---|
| `_envelope_boundary_ok` | `:134-154` | `def` at 134, body ends at 154 (`return isinstance(...)`) | **MATCH** |
| identity refusal | `:148` | line 148: `if not _identity_is_the_five_kind_covering(envelope.get("identity")):` | **MATCH** |
| citations-is-a-list refusal | `:150` | line 150: `if not isinstance(envelope.get("citations"), list):` | **MATCH** |
| "status is a list" check (weak leg of `stream_recorded_state`) | `:152` | line 152: `if not isinstance(envelope.get("stream_recorded_state"), list):` | **MATCH** |
| `_identity_is_the_five_kind_covering` | `:113-131` | `def` at 113, `return` at 131 | **MATCH** |
| `_build_column` | `:157-205` | `def` at 157, closing `}` at 205 | **MATCH** |
| `presence_by_label[label]` KeyError | `:170` | Line 170 is `presence_by_label = {entry["label"]: entry["presence"] for entry in envelope["identity"]}` (the dict is *built* here, tolerating any labels present). The comprehension that actually raises `KeyError` on a short/incomplete identity list — `{label: presence_by_label[label] for label in IDENTITY_LABELS}` — is on **line 171**. | **DRIFT — cite `:171`, not `:170`.** One-line offset; both lines are inside the same two-line block so a reader given `:170` will still find the right neighborhood, but the exact subscript expression is on 171. |
| `bool(anchor_status.get(..., False))` coercion | `:192-193` | lines 192-193: `"reachable_from_ref": bool(anchor_status.get("reachable_from_ref", False))`, `"is_ancestor_of_head": bool(...)` | **MATCH** |

### `src/hayes_verify/portfolio_certification_gate.py`
| Citation | CONTEXT.md says | Actual | Verdict |
|---|---|---|---|
| `_certification_refusal_for_stream` | `:160-270` | `def` at 160, `return None` at 270 | **MATCH** |
| `BLOCKING_RECORDED_STATUS` | `:118-122` | dict literal spans 118-122 | **MATCH** |
| `_REQUIRED_ENVELOPE_KEYS` | `:155-157` | frozenset literal spans 155-157 | **MATCH** |
| anchor_status MALFORMED refusal | `:265` | Line 265 is the `isinstance` guard (`if not isinstance(reachable_from_ref, bool) or not isinstance(is_ancestor_of_head, bool):`); the `return CERTIFICATION_ENVELOPE_MALFORMED` it guards is line 266. | **CLOSE — the check condition is genuinely at 265; the return statement is 266.** Usable as-is if the planner means "the check", ambiguous if they mean "the refusal statement." |
| exactly-one-status-entry refusal | `:230` | line 230: `if len(status_entries) != 1:` | **MATCH** |
| comment model at `:244-248` | — | The comment block explaining why B.1's `read_state == "RESOLVED"` conjunct is not restated actually spans **236-248** (opens at 236 `# Check 5: anchor durability...`, the specific "name the enforcing checks instead" passage is 244-248). | **MATCH for the cited sub-range; note the comment's full extent is wider (236-248) if the planner wants to quote the whole rationale.** |

### Test files
| Citation | CONTEXT.md says | Actual | Verdict |
|---|---|---|---|
| `_clean_envelope` | `tests/test_portfolio_certification_gate.py:643-659` | `def _clean_envelope` at 643, closing `}` at 659 | **MATCH** |
| D9-05 verdict-token sweep | `tests/test_portfolio_phase_governance.py:374-485` | Section header comment at 374, `test_the_matrix_key_walker_finds_a_planted_key` ends at 518-519 (not 485) | **PARTIAL — the four fragment tuples and `_assembled_verdict_tokens` (both cited precisely below) are correctly inside 374-485; the section actually continues to ~519 with the third sweep and its non-vacuity control. `:374-485` undershoots by ~34 lines if the planner wants the whole Task-1 section.** |
| four fragment tuples | `:391-394` | lines 391-394: `_VERDICT_TOKEN_ONE_FRAGMENTS` through `_VERDICT_TOKEN_FOUR_FRAGMENTS` | **MATCH** |
| `_assembled_verdict_tokens` | (unspecified line) | def at 397, body ends 406 | for reference |
| `_ArithmeticVisitor` "in `tests/test_portfolio_phase_governance.py`" | code_context section names this file | **WRONG FILE.** No class named `_ArithmeticVisitor` exists in `test_portfolio_phase_governance.py`. The class that walks the two Phase-9 portfolio modules and is this file's actual copy-target shape is **`_PortfolioArithmeticVisitor`**, defined at lines **761-808** of `test_portfolio_phase_governance.py` (with its own driving parse helper `_scan_portfolio_arithmetic` at 811-822 and non-vacuity control `test_the_arithmetic_visitor_fires_on_synthetic_offenders` at 825-867). The genuine `_ArithmeticVisitor` class lives in **`tests/test_stream_phase_governance.py:798`**, and is Phase 7/8's stream-scoped original that `_PortfolioArithmeticVisitor`'s own in-file comment (line 733-737) says is deliberately *copied, never imported*, into the Phase-9 file — exactly the copy-and-scope discipline D10-06 invokes. | **DRIFT, material.** See "D10-06 mechanics" below for what this means for the planner. |
| `_TranscriptionValueVisitor` "in `tests/test_portfolio_phase_governance.py`" | code_context section names this file | **WRONG FILE, and no Phase-9-scoped analog exists yet.** `_TranscriptionValueVisitor` is defined at `tests/test_stream_phase_governance.py:852`, and is used only there (imports/usages at lines 787, 852, 910, 1079, 1094 of that file). `test_portfolio_phase_governance.py` has no visitor of this shape — the closest Phase-9-scoped AST visitor besides `_PortfolioArithmeticVisitor` is `_CertificationCodePolarityVisitor` (lines 1043-1086), which walks `Compare` nodes for `CERTIFICATION_`-prefixed name polarity, not for field-read collection. | **DRIFT, material — there is no field-set-collector precedent to copy from at all; D10-06's gate is genuinely new code, not an adaptation of an existing portfolio-scoped visitor.** See below. |

### Schemas
| Citation | Actual | Verdict |
|---|---|---|
| `schemas/stream_portfolio_envelope.schema.json` 12 required fields | `:8-21` — `required` array literally spans lines 8-21 | **MATCH** |
| `schemas/portfolio_certification_outcome.schema.json` five-code enum | `:53-61` — `"code": {` opens at 53, the `enum` array is lines 54-60, the property's closing `}` is 61 | **MATCH (as a citation to the whole `code` property block)** |

## Field-by-Field Read Table (D10-01's raw material)

The 8 fields D10-03 names, what each predicate does with each today, verified by direct read of both
modules' current source (not from CONTEXT.md's summary table, which is correct but this expands it):

| Field | Matrix `_envelope_boundary_ok` (today) | Gate `_certification_refusal_for_stream` (today) | Gap this phase closes |
|---|---|---|---|
| `schema_version` | `!= ENVELOPE_SCHEMA_VERSION` → refuse (:140) | `!= ENVELOPE_SCHEMA_VERSION` → `CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED` (check 2, :211-212) | None — both already check, both refuse |
| `stream_id` | `!= expected_stream_id` → refuse (:142) | `!= expected_stream_id` → `CERTIFICATION_ENVELOPE_MALFORMED` (check 1, :184-185) | None |
| `module` | `!= MODULE_NAME_BY_STREAM.get(expected_stream_id)` → refuse (:144) | same comparison → `CERTIFICATION_ENVELOPE_MALFORMED` (check 1, :198-199) | None |
| `read_state` | `not in READ_STATES` → refuse (:146) | `not in READ_STATES` → `CERTIFICATION_ENVELOPE_MALFORMED` (check 1, :207-208); `== "BLOCKED"` → `CERTIFICATION_STREAM_UNREADABLE` (check 3, :215-216) | None on the enum leg; gate additionally *interprets* the value (matrix does not) — out of scope, B.1 semantics unchanged |
| `identity` | `_identity_is_the_five_kind_covering(...)` — full 5-kind-covering check (:148, helper :113-131) | **never read** | **D10-01: gate gains this check, folded per D10-02 into its check-1 shape-refusal, coded `CERTIFICATION_ENVELOPE_MALFORMED`** |
| `citations` | `isinstance(..., list)` only (:150) | **never read** | **D10-01: gate gains an `isinstance(..., list)` check, same fold, same code** |
| `stream_recorded_state` | `isinstance(..., list)` only (:152) | `isinstance(..., list)` guard (:223-224) **then** filters to `field_path == "status"` entries and requires `len(status_entries) == 1` (:225-231) — **strictly stricter** | **D10-01: matrix gains the exactly-one-status-entry check** (the entry-count divergence CONTEXT.md's intro table calls "stricter: gate") |
| `anchor_status` | `isinstance(..., dict)` only (:154); member values coerced via `bool(anchor_status.get(key, False))` — **never refuses, silently treats absent/non-bool as `False`** (:190-194) | `isinstance(..., dict)` guard (:250-251) **then** requires both members to be `isinstance(..., bool)` or refuses `CERTIFICATION_ENVELOPE_MALFORMED` (:263-266) — **strictly stricter** | **D10-01: matrix gains the member-type check** (the anchor_status divergence CONTEXT.md's intro table calls "stricter: gate") |

Two fields the gate reads that the matrix does not touch at all today, and that stay outside this
phase (already excluded by D10-03 as "the remaining four... named and excluded in writing" — these two
are the ones actually driving check logic, distinct from the four wholly-unread fields
`cross_stream_assertions`/`reasons`/`primary_reason`/`detail`):
- none — `read_state`, `stream_recorded_state`, and `anchor_status` are all in the 8-field sweep above;
  there is no gate-only field outside the 8. The four excluded fields are genuinely unread by *either*
  module, confirmed by grep (`envelope.get("cross_stream_assertions")`,
  `envelope.get("reasons")`, `envelope.get("primary_reason")`, `envelope.get("detail")` — zero hits in
  either module's source).

**"Wrong-typed" degradation targets, read from the envelope schema's own `$defs`, for building the
mutation table:**
- `identity`: schema type is `array` of `identity_entry` objects with `label`/`presence` keys
  (`$defs/identity_covering_the_five_kinds`, schema lines 112-144). Wrong-typed mutations: a dict, a
  string, a 4-entry list, a list with a duplicated label, a list whose `presence` values are outside
  `{DECLARED, DECLARED_NULL, NOT_DECLARED}`.
- `citations`: schema type is `array` of `citation` objects (lines 178-205, 9 required fields per
  entry). Wrong-typed mutations for the *field itself* (not per-citation, since neither module
  descends into citation entries beyond `resolution_state`/`match_count` reads in `_build_column`,
  which is out of `_envelope_boundary_ok`'s own scope): a dict, a string, an integer.
- `anchor_status` members: schema types `reachable_from_ref: boolean`, `is_ancestor_of_head: boolean`
  (lines 155-177). Wrong-typed mutations: `None`, `0`/`1` (int), `"true"`/`"false"` (string) — this
  exact set is already the parametrization `test_an_anchor_whose_durability_cannot_be_determined_...`
  uses today (`tests/test_portfolio_certification_gate.py:662-671`), reusable as a direct source for
  D10-04's degradation kinds on this field.
- `stream_recorded_state` entry count: not a type mutation but a cardinality one — zero entries, two
  entries (one legitimate `status` plus a synthetic second), matching
  `test_a_malformed_envelope_is_refused_rather_than_raising`'s existing `zero_status_entries` /
  `two_status_entries` cases (`tests/test_portfolio_certification_gate.py:155-168`).

## Standard Stack

No new dependency. This phase adds one Python stdlib `ast`-based test module; no `pip install`, no
`npm install`, nothing to run through the Package Legitimacy Gate. `ast`, `copy`, `json`, `pathlib`,
and `pytest` are already imported throughout `tests/` and are stdlib/already-a-dev-dependency.

## Package Legitimacy Audit

**Not applicable.** This phase installs no packages. Skipped per the Package Legitimacy Gate's own
scope condition ("every phase that installs external packages").

## Architecture Patterns

### System flow (test-tier composition, unchanged by this phase)

```
                    ┌─────────────────────────────┐
  stream adapters ─▶│  read_all_streams()          │  (test-tier fixture only;
  (aa4/ruby/cpp3)    │  stream_portfolio_reader.py  │   neither module under test
                    └──────────────┬───────────────┘   calls this in production)
                                   │  3 plain dict envelopes
                    ┌──────────────┴───────────────┐
                    │                               │
                    ▼                               ▼
        portfolio_coverage_matrix.py    portfolio_certification_gate.py
        _envelope_boundary_ok()         _certification_refusal_for_stream()
        (per-envelope refuse/accept)    (per-envelope refusal code or None)
                    │                               │
                    ▼                               ▼
          build_coverage_matrix()        evaluate_portfolio_certification()
          (reports; never decides)       (decides; never re-derives)
                    │                               │
                    └───────────┬───────────────────┘
                                 ▼
              NEW: tests/test_portfolio_envelope_boundary_agreement.py
              - agreement table: drives BOTH predicates over the same
                degraded envelope, asserts same accept/refuse verdict
              - AST field-set gate: walks both modules' source, asserts
                the set of envelope keys each reads is equal
              - non-vacuity controls for both of the above
```

### Recommended new-file structure (D10-07's one file)

```
tests/test_portfolio_envelope_boundary_agreement.py
├── module docstring — cites 10-BOUNDARY-DECISIONS.md (D10-12), states scope exclusions (D10-03)
├── shared envelope-degradation helpers (in-memory only, D10-14 — no tmp_path, no disk)
│   ├── _clean_envelope_for_agreement() -- or reuse test_portfolio_certification_gate._clean_envelope
│   │   pattern locally (D10-05: no shared production import)
│   └── per-field degradation builders (absent / empty / wrong-typed / None / whitespace-only)
├── Section 1 — the 8×5 agreement table (parametrized, ~80 cases, D10-03/D10-04)
│   calls _envelope_boundary_ok(...) and _certification_refusal_for_stream(...) directly
├── Section 2 — the AST field-set gate (D10-06)
│   ├── a field-read-collecting AST visitor (new — see "D10-06 mechanics" below)
│   ├── non-vacuity control: asymmetric in-memory synthetic module source (D10-14)
│   └── the real-surface assertion: both modules' key sets are equal, with an explicit allowlist
├── Section 3 — check-4 unreachability (D10-09/D10-10/D10-11)
│   ├── structural leg: BLOCKING_RECORDED_STATUS["ruby"] == () and ["cpp3"] == (), plus the
│   │   single-route assertion (verified sound below)
│   ├── driven leg: aa4 with a synthetic "expired" status DOES produce CERTIFICATION_STREAM_BLOCKED
│   └── D10-11's three-legged sweep-not-weakened regression test
└── Section 4 — non-vacuity for the degradation sweep itself (D10-13)
    ├── synthetic offender / pre-fix replay, RED-before-GREEN recorded in SUMMARY
```

### D10-06 AST-gate mechanics — the exact shape to copy, and its real obligations

**Copy target:** `_PortfolioArithmeticVisitor` (`tests/test_portfolio_phase_governance.py:761-808`),
**not** a class named `_ArithmeticVisitor` in that file (no such class exists there — see Line-Citation
Verification above). The shape:

```python
# Source: tests/test_portfolio_phase_governance.py:761-822 (verified 2026-09-03)
class _PortfolioArithmeticVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.found: list[tuple[str, str, str]] = []
        self._function_stack: list[str] = ["<module>"]

    def _enclosing(self) -> str:
        return self._function_stack[-1]

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._function_stack.append(node.name)
        self.generic_visit(node)
        self._function_stack.pop()

    def visit_AsyncFunctionDef(self, node) -> None:   # symmetric with visit_FunctionDef
        ...

    def visit_Call(self, node: ast.Call) -> None:      # the shape D10-06's collector needs
        ...
        self.generic_visit(node)

def _scan_portfolio_arithmetic(source_text: str) -> dict:
    visitor = _PortfolioArithmeticVisitor()
    visitor.visit(ast.parse(source_text))
    ...

def _portfolio_arithmetic_surface() -> tuple[Path, ...]:
    return _portfolio_module_files()   # glob-derived, non-empty-asserted
```

Module source is located via `path.read_text(encoding="utf-8")` on each file the glob
`_portfolio_module_files()` (or its own local copy — D10-06's collector may reuse this exact function,
since it is Phase 9's own governance file and Phase 10 is permitted to *read* it, just not to add new
tests to it per D10-07) returns; `ast.parse(source_text)` is called on the raw text; the visitor is
instantiated and `.visit()`-ed once per file; findings are aggregated into a dict keyed for equality
assertion. Failures are reported as a diff-style dict comprehension showing exactly what's
newly-found vs. missing (see `test_no_portfolio_module_derives_a_value_by_arithmetic`,
lines 889-909, for the reporting idiom to copy).

**What a field-set collector for THESE two modules must actually handle — enumerated from the real
source, not guessed:**

Both modules read envelope fields exclusively via one of these forms (confirmed by re-reading every
line of both files):

1. `envelope.get("field_name")` — the dominant form. Examples: `envelope.get("schema_version")`
   (matrix :140, gate via `_REQUIRED_ENVELOPE_KEYS` membership + `envelope.get("stream_id")` :184),
   `envelope.get("identity")` (matrix :148), `envelope.get("citations")` (matrix :150),
   `envelope.get("stream_recorded_state")` (matrix :152, gate :222), `envelope.get("anchor_status")`
   (matrix :190, gate :249).
2. `envelope.get("field_name", default)` — two-argument form with a literal default. Example:
   `anchor_status.get("reachable_from_ref", False)` (matrix :192) — note this is a nested read on the
   **anchor_status sub-dict**, not on `envelope` directly; a naive collector that only matches
   `envelope.get(...)` (hard-coded receiver name) will miss this because the receiver is `anchor_status`,
   a local variable, not the literal identifier `envelope`.
3. `key not in envelope` — membership test, not a `.get()` call at all. `_REQUIRED_ENVELOPE_KEYS`
   (gate :182: `if any(key not in envelope for key in _REQUIRED_ENVELOPE_KEYS)`) reads
   `schema_version`, `stream_id`, `module`, `read_state` this way — **a collector that only visits
   `ast.Call` nodes for `.get(...)` or `ast.Subscript` for `envelope["x"]` will silently miss this
   entire check's four fields**, because the field names here are string literals inside a
   **frozenset constant** (`_REQUIRED_ENVELOPE_KEYS`), consumed by a `Compare`/`in` node, not a
   direct string literal at the read site. The collector's real obligation: either special-case
   `_REQUIRED_ENVELOPE_KEYS`'s own definition (walk the frozenset literal separately) or accept that
   an AST walk over `_certification_refusal_for_stream` alone will under-count by 4 fields unless it
   also walks the module-level constant.
4. `.get(...)` on a **destructured local variable**, not the parameter name. Gate lines 263-264:
   `reachable_from_ref = anchor_status.get("reachable_from_ref")` then `isinstance(reachable_from_ref,
   bool)` at 265 — the field name appears once, at assignment, then is referenced by the local name
   thereafter. A collector must capture the field name at the `.get()` call site regardless of what
   happens to the result afterward; it does not need to track data flow past that point (neither
   module re-reads a field by any other alias later).
5. No comprehension-based field reads exist in either module today (`_build_column`'s comprehensions
   iterate over `envelope["identity"]`/`envelope["citations"]`/`envelope["stream_recorded_state"]`
   as already-extracted local variables, e.g. `for entry in envelope["identity"]` at :123 inside
   `_identity_is_the_five_kind_covering` — this is itself a **subscript form** `envelope["identity"]`,
   not `.get()`, confirming form 6 below matters).
6. `envelope["field_name"]` — direct subscript, used in `_build_column` (matrix :165, :170-171, :173,
   :181, :190) and inside `_identity_is_the_five_kind_covering` (matrix :123, on the `identity`
   parameter, not literally named `envelope` — **this function's own parameter is named `identity`**,
   confirming again that a collector keyed to the literal receiver name `envelope` will miss reads
   inside helper functions called with a differently-named parameter). **This matters directly for
   D10-06's scope decision:** `_build_column` is *not* part of `_envelope_boundary_ok`, and D10-06's
   own text says the gate is "an AST field-set gate" over "each module" — if the collector's real
   target is only `_envelope_boundary_ok`/`_certification_refusal_for_stream` (the two boundary
   predicates named in the phase's domain statement) rather than the whole module, `_build_column`'s
   reads are out of scope by design and this is a non-issue; if the collector walks the *whole
   module* (as `_PortfolioArithmeticVisitor` does, over the whole file), `_build_column`'s additional
   reads of `identity`/`citations`/`stream_recorded_state`/`anchor_status` will inflate the matrix's
   found-field set beyond what `_envelope_boundary_ok` alone reads, and the equality assertion needs
   to compare the right subset. **The planner must pick one scope explicitly and state it in
   10-BOUNDARY-DECISIONS.md or the new test file's own docstring** — this is exactly the kind of
   "Claude's discretion... the exact allowlist syntax for D10-06's AST gate" CONTEXT.md leaves open,
   but the *scope* choice (whole-module vs. one-function) is a prerequisite to writing the allowlist
   at all and is not itself named in CONTEXT.md.
7. **A read form that would defeat a naive collector, present nowhere today but worth naming for the
   collector's own non-vacuity control:** an f-string or `.format()`-interpolated key
   (`envelope.get(f"{prefix}_id")`), or a key built by string concatenation. Neither module does this
   today (confirmed: no f-string or `+`-concatenated string appears as a `.get()`/subscript argument
   in either file), so the collector does not need to solve it, but the non-vacuity control (D10-14)
   should include one intentionally-unresolvable synthetic case among its offenders to prove the
   collector's ast.Constant-only matching degrades safely (flags "cannot statically determine" rather
   than silently reporting zero fields) rather than being asserted never to occur.

### Anti-Patterns to Avoid
- **Assuming `_ArithmeticVisitor` exists in the portfolio governance file.** It does not; the correct
  copy source is `_PortfolioArithmeticVisitor`. Writing `from tests.test_portfolio_phase_governance
  import _ArithmeticVisitor` (or citing that name in a `read_first` block) will fail at import time or
  send the executor to grep for a class that isn't there.
- **Collecting field reads only via `envelope.get("x")` textually.** As enumerated above, both modules
  use at least three distinct AST shapes (`.get()` on `envelope`, `.get()` on a destructured sub-dict,
  `in`-membership against a module-level frozenset constant, and direct subscript on a
  differently-named parameter). A collector keyed to one shape will under-count silently — exactly the
  "gate that reads like a control until someone greps for its use" failure CLAUDE.md's threat-model
  rule exists to catch, applied here to the gate's own construction rather than to the modules it
  audits.
- **Building "clean" synthetic envelopes without `identity`/`citations` anywhere in the new agreement
  table.** Once the gate's checks are added, every clean-envelope builder in the codebase — not just
  `_clean_envelope` — needs both fields to remain "clean." See D10-16 Blast Radius below.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Purity/import-closure proof | A new AST import-closure walker | `assert_pure`/`import_closure`, imported verbatim from `tests/test_aa4_launcher_purity.py` | Already proven non-vacuous (`test_the_purity_gate_rejects_an_impure_module`); the closure pins in `tests/test_portfolio_purity.py` are untouched by this phase and must stay that way |
| Verdict-token / fragment-assembly discipline | A new self-inclusion-safe token scheme | D9-08's fragment-tuple pattern (`_VERDICT_TOKEN_*_FRAGMENTS`, `_assembled_verdict_tokens`) | If the new test file needs to reference `CERTIFIED` (ruby's real recorded-status token, see D10-09) it should do so the same way `tests/test_portfolio_certification_gate.py` already legally does — but see the scope note below: the new file is *not* swept by D9-05's verdict-token sweep at all, so fragment-assembly is not even required there; it is only required if a *future* sweep is widened to include `tests/`, which this phase must not do |
| Field-set collection over AST | A regex-based field scraper | An `ast.NodeVisitor` subclass, `_PortfolioArithmeticVisitor`'s exact shape | Regex on Python source cannot distinguish `envelope.get("x")` from a string literal `"envelope.get(\"x\")"` inside a docstring, and this codebase's own modules carry long docstrings citing their own field names in prose |

**Key insight:** Every "don't hand-roll" item in this phase is "don't hand-roll it a *second* time" —
the codebase already has a purity walker, a fragment-assembly idiom, and an AST-visitor shape. D10-05
and D10-06 both explicitly instruct copying an existing shape rather than inventing a new one; the risk
this research surfaces is copying the *wrong* existing shape (see the `_ArithmeticVisitor` /
`_TranscriptionValueVisitor` file-location drift above), not inventing one from scratch.

## D10-16 Blast Radius — full enumeration (research priority 4)

**`_clean_envelope`'s 8 call sites**, every one checked (`tests/test_portfolio_certification_gate.py`,
confirmed by `grep -n "_clean_envelope("`):

| Line | Test | Assertion type | Effect of adding well-formed `identity`+`citations` to `_clean_envelope` |
|---|---|---|---|
| 687 | `test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable` (×6 parametrized) | specific refusal: `== CERTIFICATION_ENVELOPE_MALFORMED` | No change — still MALFORMED (anchor is what's degraded) |
| 701 | `test_the_anchor_durability_branch_still_decides_both_well_formed_cases` (clean leg) | **no-refusal: `is None`** | **Repaired by the fixture edit** — currently would newly refuse once gate checks identity/citations |
| 704 | same test (non-durable leg) | specific refusal: `== CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` | No change (anchor still non-durable; identity/citations well-formed lets flow reach check 5) |
| 731 | `test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated` (×5) | specific refusal: `== CERTIFICATION_ENVELOPE_MALFORMED` | No change |
| 746 | `test_both_enum_members_of_read_state_still_reach_their_own_outcome` (resolved leg) | **no-refusal: `is None`** | **Repaired by the fixture edit** |
| 750 | same test (blocked leg) | specific refusal: `== CERTIFICATION_STREAM_UNREADABLE` | No change |
| 813 | `test_a_module_that_is_not_the_expected_streams_own_is_refused` (×5) | specific refusal: `== CERTIFICATION_ENVELOPE_MALFORMED` | No change |
| 826 | `test_an_envelope_missing_the_module_field_entirely_is_refused` | specific refusal: `== CERTIFICATION_ENVELOPE_MALFORMED` | No change |

**Count: 8 call sites, 2 assert no-refusal (lines 701 and 746) and are the ones D10-16 genuinely
repairs; the other 6 assert a specific non-MALFORMED-caused-by-identity/citations refusal and are
unaffected as long as `_clean_envelope`'s new identity/citations values are themselves well-formed.**
This matches D10-16's own claim ("one function edit repairs every dependent test") for calls *through*
`_clean_envelope` — that part of D10-16 is sound.

**What D10-16 does NOT name, and must (research priority 4's actual finding):** two more places in the
same file build a literal clean-envelope dict **without calling `_clean_envelope` at all**, predating
its introduction (per `_clean_envelope`'s own docstring: "Mirrors
`::test_the_gate_accepts_a_synthetic_fully_clean_stream`'s own fixture shape" — i.e. that test's
literal came first):

1. **`test_the_gate_accepts_a_synthetic_fully_clean_stream`** (`:234-249`) — builds `clean_envelope` as
   an inline dict with `schema_version`/`stream_id`/`module`/`read_state`/`stream_recorded_state`/
   `anchor_status` and **no `identity`, no `citations`**. Asserts
   `_certification_refusal_for_stream(clean_envelope, "aa4") is None` (line 249). **Will break** the
   same way `_clean_envelope`'s line-701/746 callers would, once the gate's new checks land, unless
   this literal is also given well-formed `identity`/`citations`.
2. **`test_the_non_refusing_arm_is_reachable_at_all`** (`:524-562`) — builds THREE inline dicts
   (`clean_aa4`, `clean_ruby`, `clean_cpp3`, one per stream), each missing `identity`/`citations`,
   passes all three to `evaluate_portfolio_certification(...)`, and asserts
   `result["outcome"] == "RECOMMENDATION_PREPARED"` and `result["refusals"] == []` (lines 561-562).
   **Will break** for the same reason, ×3.

**Recommendation for the plan:** D10-16's task must repair three sites, not one:
`_clean_envelope` (:643-659), plus the two inline literals at :234-249 and :524-562. All three are
inside the *one* Phase-9 file D10-16 already discloses as touched, so this does not add a new
disclosed-exception file — it corrects the scope of the existing disclosed exception. The SUMMARY's
"Phase 9 file touched, with the reason" note (D10-16's own requirement) should name all three
functions repaired, not just `_clean_envelope`.

**Second file check (also required by research priority 4):** `tests/test_portfolio_coverage_matrix.py`
was read in full (154 lines). It builds no synthetic/literal envelopes at all — every test in that
file uses the module-scoped `envelopes` fixture (real data from `read_all_streams()`) or a
`copy.deepcopy()` of a real envelope. Since real envelopes are always well-formed (they come from the
actual adapters), extending the matrix's checks (anchor_status member types, exactly-one-status-entry)
introduces no new refusal risk anywhere in this file. **No second file is at risk.**

## D10-05 Closure-Pin Risk (research priority 5)

Confirmed by reading `tests/test_portfolio_purity.py:53-115` and
`tests/test_aa4_launcher_purity.py:104-142`:

- `test_portfolio_coverage_matrix_closure_is_exactly_the_two_allowed_modules` (`test_portfolio_purity.py:59-69`)
  and `test_portfolio_certification_gate_closure_is_exactly_the_two_allowed_modules` (`:104-115`) each
  assert `tops == frozenset({"__future__", "typing"})`, where `tops` comes from `import_closure()`.
- `import_closure`'s own top-name derivation (`test_aa4_launcher_purity.py:121`): `top =
  target.split(".")[0]` — confirmed verbatim, matching D10-05's rejected-alternative rationale exactly.
  Any `import hayes_verify.portfolio_envelope_boundary` (or `from hayes_verify import
  portfolio_envelope_boundary`) in either module would add `"hayes_verify"` to `tops`, which is not in
  `ALLOWED_IMPORTS` (`frozenset({"__future__", "typing"})`), failing both exact-set pins immediately
  and also failing the weaker `assert_pure` subset check first (`assert_pure` raises before the
  exact-set test would even get a chance to report a clean diff). **Confirms: a shared boundary module
  is not a "would eventually need adjustment" risk — it is an immediate, first-test-run failure.**

**Is the new test file itself subject to any purity/self-inclusion pin?**
- **Purity pins** (`test_portfolio_coverage_matrix_import_closure_is_allowlisted`,
  `test_portfolio_certification_gate_import_closure_is_allowlisted`, and their exact-set siblings) only
  ever call `import_closure`/`assert_pure` against `MATRIX_MODULE` and `CERTIFICATION_GATE_MODULE` —
  two `Path` constants pointing at `src/hayes_verify/portfolio_{coverage_matrix,certification_gate}.py`.
  They never glob or walk `tests/`. **The new test file is not subject to any purity pin.**
- **D9-05's verdict-token sweep** globs `src/hayes_verify/portfolio_*.py`
  (`_portfolio_module_files`, `test_portfolio_phase_governance.py:444-449`) and
  `schemas/portfolio_*.json` (`_portfolio_schema_files`, `:452-457`) — both confirmed by direct read,
  neither reaches into `tests/`. **The new file, `tests/test_portfolio_envelope_boundary_agreement.py`,
  is NOT scanned by the PASS/FAIL/APPROVED/CERTIFIED sweep.** It may spell `CERTIFIED` (ruby's real
  recorded-status token, needed for the degradation table per the phase's own "specifics" section)
  literally, with no fragment-assembly required for *that* sweep.
- **A different, narrower gate DOES reach the new file, and this is worth flagging even though it is
  benign:** `_portfolio_test_surface()` (`test_portfolio_phase_governance.py:1089-1096`) globs
  `tests/test_portfolio_*.py` — this pattern matches the new file's name exactly. It feeds
  `test_every_declared_certification_code_is_driven_by_a_positive_assertion` (:1099-1139, scans for
  `CERTIFICATION_`-prefixed name polarity, not verdict tokens) and
  `test_the_portfolio_test_surface_and_the_stream_test_surface_do_not_overlap` (:1162-1174, a disjointness
  check against `tests/test_stream_*.py`). Neither check can fail because of the new file alone: the
  positive-assertion check only fails if a code is used *only* negatively across the *entire* unioned
  surface, and all 5 `CERTIFICATION_*` codes already have positive assertions elsewhere in
  `tests/test_portfolio_certification_gate.py`; the disjointness check only fails if the new file's
  name also matched `test_stream_*.py`, which it does not. **No action needed, but the planner should
  know the new file is not invisible to Phase 9's governance surface — it is swept by the CERTIFICATION_
  code-polarity gate, just not by the verdict-token gate.**

## D10-09 / D10-10 Structural Leg Verification (research priority 7)

Grep-confirmed: `CERTIFICATION_STREAM_BLOCKED` is returned from exactly **one** location in
`src/hayes_verify/portfolio_certification_gate.py`:

```
src/hayes_verify/portfolio_certification_gate.py:137: CERTIFICATION_STREAM_BLOCKED: Final[str] = "CERTIFICATION_STREAM_BLOCKED"   (declaration)
src/hayes_verify/portfolio_certification_gate.py:147: CERTIFICATION_STREAM_BLOCKED,   (tuple membership)
src/hayes_verify/portfolio_certification_gate.py:234:     return CERTIFICATION_STREAM_BLOCKED   (the only return)
```

Line 234's `return` is reached only through line 233:
`if recorded_status_value in BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()):`. There is no other
`if`/`elif`/`return` anywhere in the module that can produce this code. **D10-10's structural leg is
sound: `BLOCKING_RECORDED_STATUS.get(expected_stream_id, ())` genuinely is the only route to
`CERTIFICATION_STREAM_BLOCKED`, confirmed by exhaustive grep, not by reading the one function and
trusting there's no other path.** A regression test asserting "the tuples for ruby/cpp3 are empty" is
therefore a complete unreachability proof *given* this single-route fact — the structural leg should
assert both: (a) `BLOCKING_RECORDED_STATUS["ruby"] == () and BLOCKING_RECORDED_STATUS["cpp3"] == ()`,
and (b) the single-route fact itself, which is best captured as a **source-count assertion** (grep or
AST-count the module source for occurrences of `CERTIFICATION_STREAM_BLOCKED` as a `return` target,
asserting exactly 1) — a `==` pin on the tuple alone does not, by itself, prove no *second* code path
exists; it was already true before this phase that only one path exists, but that fact has never been
pinned by a test, which is precisely W-2's complaint ("two `==` pins and a comment").

## D10-11 Leg (b): File-Surface Derivation to Pin (research priority 6)

Read directly from `tests/test_portfolio_phase_governance.py`:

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

**What leg (b)'s regression test must pin, concretely:**
1. The exact glob patterns: `"portfolio_*.py"` rooted at `<repo>/src/hayes_verify`, and
   `"portfolio_*.json"` rooted at `<repo>/schemas`. A test can assert this by calling both functions
   and checking `all(p.suffix == ".py" and p.parent.name == "hayes_verify" for p in
   _portfolio_module_files())` (and the schema equivalent), or more directly by asserting the returned
   path set equals an independently-derived `set(Path("src/hayes_verify").glob("portfolio_*.py"))` —
   i.e. a second, independent glob call as the oracle, so the pin does not just re-call the same
   function and trivially agree with itself.
2. "Non-empty" concretely means: `len(_portfolio_module_files()) >= 1` (currently 2:
   `portfolio_coverage_matrix.py`, `portfolio_certification_gate.py`) and
   `len(_portfolio_schema_files()) >= 1` (**currently 2**: `portfolio_coverage_matrix.schema.json`
   and `portfolio_certification_outcome.schema.json`). **Corrected in place 2026-09-03.** This
   sentence originally read "currently 3" and listed `stream_portfolio_envelope` among them. That
   was wrong: the glob is `portfolio_*.json`, and `stream_portfolio_envelope.schema.json` does not
   match a `portfolio_*` pattern. `ls schemas/portfolio_*.json` returns exactly the two files named
   above — found by plan 10-04, re-confirmed independently by the plan-checker, and confirmed again
   on correction. Plan 10-04 Task 3 pins two; pinning three would ship a red test. A test should
   pin an exact count or an exact set of
   filenames (stronger, and cheap since the module surface is small and stable), not merely `len(...) >
   0`, because a narrowing from 2 files to 1 file would still pass a bare non-empty check.
3. The assertion form for "scope was narrowed": compare the current derived set against a **named,
   explicit set of expected filenames** written into the new regression test
   (`{"portfolio_coverage_matrix.py", "portfolio_certification_gate.py"}` and the two schema names —
   corrected 2026-09-03 from "three", see point 2),
   asserted by `==`. This is the only form that catches narrowing — a `len() > 0` or `len() >= 1`
   check cannot distinguish "the sweep still covers both modules" from "the sweep now covers only one."

## D10-17 `-k` Mechanics and Selector Namespace Survey (research priority 8)

**Command form** (per CLAUDE.md's interpreter-binding rule — never bare `python`):
```
./.venv/Scripts/python.exe -m pytest --collect-only -q -k "<selector>"
```
Read the trailing summary line, e.g. `N/1184 tests collected (M deselected) in T s` — `N` is the count
to paste into the plan's acceptance criteria. **Basetemp hazard:** `--collect-only` performs no test
execution and therefore never touches `.pytest-temp` — confirmed safe to run repeatedly without the
concurrent-run collision CLAUDE.md warns about (that hazard is specific to a *second live run*
colliding on `tmp_path`, not to collection).

**Measured baseline (2026-09-03, this tree, 1184 tests collected total):**

| Selector | Collected | Verdict for Phase 10 use |
|---|---|---|
| `-k "envelope"` | **90** | **Do not use bare.** Matches 8+ unrelated files (`test_stream_portfolio_reader.py`, both stream-adapter test files, `test_aa4_run_orchestration*.py`, `test_stream_identity_authority.py`, `test_stream_mutation_proof.py`, etc.) |
| `-k "boundary"` | **1** (`tests/test_documentation_governance_family.py::test_ems_authority_boundary_requires_human_review`) | **Do not use bare** — collides with one unrelated test; combine with another word |
| `-k "agreement"` | **0** | Safe — currently collides with nothing. Will collect exactly the new tests once named to include "agreement" |
| `-k "degradation"` / `-k "degrad"` | **0** (no `def test_*degrad*` anywhere in `tests/*.py`) | Safe |
| substring survey (function names only, not file content) | — | Zero existing `def test_*` names contain "agreement" or any "degrad*" substring; exactly one contains "boundary"; three contain "envelope" as an exact-word match plus dozens more as a substring |

**Recommendation:** name Phase 10's test functions so that a selector combining two words (e.g.
`"envelope_boundary_agreement"` or `"boundary_agreement"`) is used for any `-k` in a plan's acceptance
criteria — both are currently 0-collision by direct measurement, and remain descriptive. Avoid `-k
envelope` or `-k boundary` alone. Whatever selector a plan uses, it must be run per D10-17 at
plan-write time and the observed count pasted verbatim — this research provides the *pre-Phase-10*
baseline (0 for both compound selectors) so the planner can compute the *expected* post-Phase-10 count
by adding exactly the number of new test functions/parametrized cases named with that substring, then
verify by actually running the command once the file exists.

## Common Pitfalls

### Pitfall 1: Citing the wrong file for the AST-visitor precedent
**What goes wrong:** A `read_first` block or task action cites `_ArithmeticVisitor` or
`_TranscriptionValueVisitor` as living in `tests/test_portfolio_phase_governance.py`, sending the
executor to grep a file that does not contain either name.
**Why it happens:** CONTEXT.md's code_context section names the file where the *Phase-9-scoped copy*
exists (`_PortfolioArithmeticVisitor`, correctly walking the two portfolio modules) but attaches the
*original, Phase-7/8-scoped* class names to it.
**How to avoid:** Cite `_PortfolioArithmeticVisitor` (`test_portfolio_phase_governance.py:761-808`) as
the shape to copy, and note its own in-file comment (lines 733-737) that says it copies
`_ArithmeticVisitor`'s *structure* from `test_stream_phase_governance.py`, not that it imports it.
There is no existing `_TranscriptionValueVisitor`-equivalent scoped to the portfolio modules — D10-06's
field-set collector is new code with `_PortfolioArithmeticVisitor` as its structural precedent (same
visitor idiom, same file-surface-then-visit pattern), not a renamed copy of an existing field-value
visitor.
**Warning signs:** `ImportError` or `AttributeError: module has no attribute '_ArithmeticVisitor'` if
someone attempts an actual import; a `grep` returning zero hits if someone tries to locate it by name
before writing code.

### Pitfall 2: Repairing only `_clean_envelope` and missing the two inline literals
**What goes wrong:** D10-16's task edits `_clean_envelope` to add well-formed `identity`/`citations`,
runs the file's test suite, and two tests still fail
(`test_the_gate_accepts_a_synthetic_fully_clean_stream`,
`test_the_non_refusing_arm_is_reachable_at_all`) because they build their own inline literal envelopes
that never call `_clean_envelope`.
**Why it happens:** Those two tests predate `_clean_envelope`'s introduction — `_clean_envelope`'s own
docstring says it "mirrors" the first one's fixture shape, meaning it was written *after*, as a
convenience for later tests, without retrofitting the earlier two.
**How to avoid:** Grep the whole file for literal dict construction with keys
`"schema_version"`/`"stream_id"`/`"module"`/`"read_state"` (not just for `_clean_envelope(` call
sites) before declaring the repair complete. This research already performed that grep — see D10-16
Blast Radius above — and found exactly these two additional sites; no others exist in this file, and
`test_portfolio_coverage_matrix.py` builds no such literals at all.
**Warning signs:** A green `pytest --collect-only` (collection never executes assertions) followed by a
red actual run on exactly these two test names — collection-only cannot catch this class of break, only
an actual run can (which the scope fence in this milestone does not authorize; see Environment
Availability below for how the planner should handle this).

### Pitfall 3: An AST field-set collector keyed only to the literal name `envelope`
**What goes wrong:** The collector visits `ast.Call`/`ast.Subscript` nodes and checks whether the
receiver's `id` is exactly `"envelope"`, missing every read on `anchor_status` (a local extracted from
`envelope.get("anchor_status")`), on `identity` (the parameter name inside
`_identity_is_the_five_kind_covering`, which is *not* named `envelope`), and every field named inside
`_REQUIRED_ENVELOPE_KEYS`'s own frozenset literal (consumed via `in`, never via `.get()` or subscript
at all).
**Why it happens:** The dominant, most visually obvious form (`envelope.get("x")`) is also the least
representative of the module's actual field-read surface — 3 of the 8 fields the gate reads (`schema_
version`, `stream_id`, `module`, `read_state` via the frozenset; `reachable_from_ref`/
`is_ancestor_of_head` via the sub-dict) are read through a different shape.
**How to avoid:** Enumerate every read form present in both files (done above, "D10-06 mechanics"
section) before writing the collector, and write the collector's own non-vacuity control to include an
offender exercising each of the six shapes found — not just the `.get()` case.
**Warning signs:** The AST gate reports a smaller field set for one module than the manual
field-by-field table above shows that module actually reads — cross-check the collector's real output
against this research's field-by-field table as the collector's own acceptance test.

### Pitfall 4: Treating W-2's "latent design-scope asymmetry" as a live fail-open
**What goes wrong:** A threat-model row or a plan's prose describes the identity/citations divergence
as something that lets a bad envelope through on the *real* portfolio today.
**Why it happens:** The divergence table makes the asymmetry look severe in isolation.
**How to avoid:** CONTEXT.md's canonical_refs section already carries the correction verbatim (from
`v2.0-MILESTONE-AUDIT.md` § GAP-1): corrupting `identity` or `citations` on AA4 does *not* yield
`RECOMMENDATION_PREPARED` against the real portfolio — all three streams already refuse for other,
independent reasons (AA4 on its own recorded status, ruby/cpp3 on non-durable anchors, per D9-09's
written ruling, re-confirmed by this research's re-read of
`test_the_gate_refuses_the_real_portfolio_as_measured`, lines 117-126, which pins `BLOCKED` with
exactly 3 refusals today). The asymmetry is observable only on a synthetic, otherwise-clean stream.
Plans must carry this correction verbatim, not restate the raw divergence table as if it were a live
exposure.
**Warning signs:** Any plan text implying "this phase closes a live security hole" — it closes a proven
gap in a *defense-in-depth* boundary, not a currently-exploitable path, because the outer decision
(BLOCKED, 3 refusals) is independently correct today regardless of this phase's outcome.

## Code Examples

### The single sound structural claim for BLOCKING_RECORDED_STATUS (D10-10 leg a)
```python
# Verified 2026-09-03 by direct grep of src/hayes_verify/portfolio_certification_gate.py:
#   line 137: declaration
#   line 147: tuple membership (CERTIFICATION_REASON_CODES)
#   line 234: return CERTIFICATION_STREAM_BLOCKED  <- the ONLY return of this code
# guarded only by line 233:
#   if recorded_status_value in BLOCKING_RECORDED_STATUS.get(expected_stream_id, ()):
#       return CERTIFICATION_STREAM_BLOCKED
```

### `_clean_envelope`'s current shape (the repair target)
```python
# Source: tests/test_portfolio_certification_gate.py:643-659 (verified 2026-09-03)
def _clean_envelope(stream_id: str, *, anchor: dict | None = None) -> dict:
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

### The two additional literals D10-16's scope must also cover
```python
# Source: tests/test_portfolio_certification_gate.py:241-248 (test_the_gate_accepts_a_synthetic_fully_clean_stream)
clean_envelope = {
    "schema_version": ENVELOPE_SCHEMA_VERSION,
    "stream_id": "aa4",
    "module": MODULE_NAME_BY_STREAM["aa4"],
    "read_state": "RESOLVED",
    "stream_recorded_state": [_status_entry(declared_by="stream_adapter_aa4", value="active")],
    "anchor_status": _durable_anchor(),
    # missing: "identity", "citations" -- add both
}

# Source: tests/test_portfolio_certification_gate.py:535-558 (test_the_non_refusing_arm_is_reachable_at_all)
# Same shape, ×3 (clean_aa4, clean_ruby, clean_cpp3) -- same two fields missing from all three.
```

## State of the Art

Not applicable in the conventional sense (no external library/framework version drift to track — this
phase touches only in-repo, hand-written Python). The one "state of the art" axis that matters here is
internal precedent drift, already covered in Line-Citation Verification and Common Pitfalls above:
the CR-01/CR-02/CR-03 remediation shape (2026-09-03, same day) is the most current precedent for "how
this repository fixes a fail-open divergence between two decision modules," and D10-01/D10-02 already
cite it as the model to mirror.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The scope of D10-06's AST field-set collector (whole-module walk vs. `_envelope_boundary_ok`/`_certification_refusal_for_stream`-only walk) is left to planner discretion, since CONTEXT.md's "Claude's Discretion: None" section names only "the exact allowlist syntax," not this prior scope question | D10-06 mechanics, point 6 | If the planner assumes whole-module scope without stating it, `_build_column`'s extra reads of `identity`/`citations`/`stream_recorded_state`/`anchor_status` will make the matrix's found-field set a strict superset of the gate's, and an equality assertion will fail on fields that were never actually part of the boundary-check divergence this phase closes — requiring an allowlist entry for every one of `_build_column`'s reads, which is a larger allowlist than D10-06's own framing implies |
| A2 | Citations `isinstance(..., list)` alone (no per-item shape check) is sufficient for the matrix's degradation-table "well-formed" baseline, since neither `_envelope_boundary_ok` nor `_certification_refusal_for_stream` (post-D10-01) descends into citation entries | Field-by-field table | Low — `_build_column` does read `citation.get("resolution_state")` per entry, but that is outside `_envelope_boundary_ok`'s own boundary-check scope (D10-06's scope question, A1, applies here too) |

*No other claim in this document rests on unverified inference — every other factual claim above cites
a specific line range independently re-read against the current tree on 2026-09-03.*

## Open Questions — ALL RESOLVED (2026-09-03)

Both questions below are answered. Each question's original text is preserved verbatim; the
resolution is recorded inline beneath it, naming where it was resolved. Nothing else in this
section changed.

1. **D10-06's collector scope (whole-module vs. two-predicate-only). — RESOLVED.**
   - What we know: `_PortfolioArithmeticVisitor`'s own precedent (the shape D10-06 copies) walks the
     *whole module*, not one function.
   - What's unclear: whether D10-06's "each module reads" language means the two boundary predicates
     specifically, or every field-read anywhere in each file (including `_build_column`, which is
     outside the boundary-check surface this phase's domain statement names).
   - Recommendation: the plan should state this scope choice explicitly (in
     `10-BOUNDARY-DECISIONS.md` or the new file's own docstring, consistent with D10-08's "cite
     enforcing test names" discipline) before writing the collector, since it changes the collector's
     expected output and allowlist size. Given the phase's own domain statement is scoped to
     `_envelope_boundary_ok` and `_certification_refusal_for_stream` specifically (not the whole
     module), the two-predicate-only scope appears the more literal reading of D10-06's text, but this
     research does not resolve it — CONTEXT.md's own "Claude's Discretion: None" section did not
     anticipate this sub-question.
   - **RESOLVED in `10-03-PLAN.md` § `<decisions_this_plan_settles>` (Q1), 2026-09-03:**
     boundary-surface scope — the boundary predicate plus its named helpers, declared as an explicit
     entry-point set (`_BOUNDARY_SURFACE_FUNCTIONS`, `_BOUNDARY_SURFACE_CONSTANTS`), not a
     whole-module walk. Both constants are pinned by `==` in that plan's Task 3, so narrowing the
     declared scope is a visible source change. The resolution is carried into
     `10-BOUNDARY-DECISIONS.md` § 2 by plan 10-05.

2. **Whether `_permissive_refusal_skipping_the_read_state_check`'s test-local duplicate needs updating. — RESOLVED (non-blocking).**
   - What we know: this function (`tests/test_portfolio_certification_gate.py:439-489`) is a hand-copied
     variant of `_certification_refusal_for_stream` used only to isolate check 3's behavior. It operates
     on `copy.deepcopy(envelopes["aa4"])` (real, well-formed data), so it will not break functionally
     once the real function gains identity/citations checks.
   - What's unclear: whether its own docstring's claim ("every other check is reproduced unchanged") is
     still accurate once the real function's check-1 fold gains two more sub-checks this duplicate does
     not reproduce.
   - Recommendation: out of scope for D10-07 (no new tests in Phase 9's files) and this function is not
     itself a test — but if the plan touches this file at all (per D10-16), a one-line docstring note
     that this duplicate intentionally does not track the identity/citations addition (since the real
     envelope it's driven with is unaffected) would keep the "reproduced unchanged" claim honest without
     requiring a code change. Not required by any of D10-01..D10-17; flagged for completeness only.
   - **RESOLVED as non-blocking, 2026-09-03** — declared so by this question's own Recommendation
     above, and no plan acts on it. The function is a helper, not a test, and it is driven with real
     well-formed AA4 data that the new `identity`/`citations` checks do not affect. Plan 10-02
     Task 3's action limits its edits to the five clean-envelope literals and forbids any other
     change to that file, so the optional docstring note contemplated here is deliberately not
     taken.

## Environment Availability

No external tool/service dependency beyond what's already verified working in this tree:

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| `./.venv/Scripts/python.exe` | All test collection/authoring | ✓ | 3.12.10 | — |
| `pytest` | Collection-only counts (D10-17), eventual full-suite run (out of this phase's live-run scope) | ✓ | 8.4.2 (from `.pyc` cache names observed) | — |
| `ast` (stdlib) | D10-06's collector | ✓ | stdlib, bundled with 3.12.10 | — |

**No missing dependencies.** Note the explicit scope fence: this phase's plans may use
`--collect-only` freely (verified safe re: the `.pytest-temp` basetemp hazard — collection performs no
execution and never touches `tmp_path`), but a full `pytest` run to observe RED-before-fix (D10-13)
and GREEN-after (both required as "ordinary discipline... recorded verbatim in the SUMMARY") is
execution, not a live run against the target repository or any external service — CLAUDE.md's pytest
hazard note is about *concurrent* runs colliding on `basetemp`, not about running pytest at all. The
milestone's "no live run" scope fence (CLAUDE.md § Scope, ROADMAP § Standing Scope Constraint) concerns
AA4/target-repository execution capability, never running this repository's own test suite — Phase 9's
own SUMMARY already models running full pytest as ordinary discipline. This research does not treat
"run pytest once, single process, to observe red-then-green" as a scope violation; it is what D10-13's
own text requires ("the pre-fix RED observation still happens during execution as ordinary
discipline").

## Validation Architecture

### Test Framework
| Property | Value |
|---|---|
| Framework | pytest 8.4.2 (installed in `.venv`) |
| Config file | `pyproject.toml:25-28` (`[tool.pytest.ini_options]`, `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (1184 tests collected today, pre-Phase-10) |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| BOUNDARY-01 | 8×5 field/degradation-kind agreement table; both predicates refuse-or-accept together on every case; four named divergences each closed in a stated direction | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "agreement" -q` | ❌ Wave 0 — new file |
| BOUNDARY-01 (drift protection) | AST field-set gate: both modules' read field-sets are equal (explicit allowlist for any deliberate asymmetry) | unit (AST-based, no runtime) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "field_set or ast" -q` | ❌ Wave 0 — new file |
| BOUNDARY-02 | `BLOCKING_RECORDED_STATUS` unreachability for ruby/cpp3 proven by structural leg (single-route assertion) + driven leg (synthetic aa4 "expired" still fires) | unit (structural assertion + fixture-driven) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "unreachab or check_4 or check4" -q` | ❌ Wave 0 — new file |
| BOUNDARY-02 (regression, sweep-not-weakened) | D9-05 fragment tuples pinned by `==`; file-surface derivation pinned (glob patterns + non-empty + exact expected filename set); synthetic offender proves the sweep still fires | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "sweep or surface" -q` | ❌ Wave 0 — new file |
| BOUNDARY-03 | Non-vacuity control for the degradation sweep — synthetic offender or pre-fix replay, RED observed before fix, GREEN after | unit + a one-time manual/recorded RED observation | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "non_vacuity or offender" -q` | ❌ Wave 0 — new file; RED observation is manual-once, recorded in SUMMARY per D10-13 |
| (fixture repair, D10-16) | `_clean_envelope` + the two inline literals (`test_the_gate_accepts_a_synthetic_fully_clean_stream`, `test_the_non_refusing_arm_is_reachable_at_all`) still produce `is None`/`RECOMMENDATION_PREPARED` after the fixture gains `identity`/`citations` | regression, existing Phase-9 file | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q` | ✓ exists (repair only, no new file) |

### Sampling Rate — the 8×5×2 question

**Is per-case parametrization the right granularity for the 80-case degradation table, or does it
over/under-sample?**

- **Per-case is correct, not over-sampling**, for the following reason specific to this codebase's own
  established idiom: every existing degradation-style test in `tests/test_portfolio_certification_gate.py`
  (e.g. `test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable`, 6 cases;
  `test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated`, 5 cases;
  `test_a_module_that_is_not_the_expected_streams_own_is_refused`, 5 cases) already uses
  `@pytest.mark.parametrize` at the single-mutation granularity, one assertion per case, never a bundled
  loop-with-one-assert-at-the-end. This is the established "enough evidence" bar in this repository: a
  parametrize id (`case`) that appears by name in pytest's own failure output identifies exactly which
  field/kind combination broke, without needing to read assertion messages to localize the failure. 80
  cases at this granularity is large but each case is a single dict-mutation-then-two-calls-then-compare
  — cheap, and each one is independently reportable.
- **Where under-sampling risk actually lives:** not in the 8×5 grid's cardinality, but in whether all 8
  fields × all 5 kinds genuinely produce distinguishable dict shapes. `whitespace-only` (D10-04's fifth
  kind) is meaningless for fields that are not strings — `identity` (a list), `citations` (a list),
  `stream_recorded_state` (a list), `anchor_status` (a dict), and the boolean members inside
  `anchor_status` have no natural "whitespace-only" mutation. The plan should either (a) skip
  whitespace-only for non-string fields explicitly (stating why, per the D-11 conflation precedent
  D10-04 cites — that precedent was specifically about a *string* field under a `minLength: 1` schema
  constraint, which does not apply to array/object/boolean fields), or (b) substitute a
  type-appropriate fifth kind for those fields (e.g., an empty-string entry *inside* a list, matching
  neither "absent" nor "empty-list"). A blanket 8×5 grid that silently applies "whitespace-only" to
  `anchor_status` (a dict) by, say, stringifying the whole field, tests a mutation kind no real producer
  could ever emit and inflates the case count without adding real coverage — this is the over-sampling
  risk, and it is a genuine risk if the grid is built mechanically rather than field-aware.
- **What "enough" means for the non-vacuity control (D10-13):** per this repository's own established
  bar (every existing sweep in `test_portfolio_phase_governance.py` pairs its absence assertion with a
  synthetic-offender test proving the detector can fire — `test_the_verdict_token_detector_can_actually_fire`,
  `test_the_matrix_key_walker_finds_a_planted_key`, `test_the_arithmetic_visitor_fires_on_synthetic_offenders`,
  `test_the_writer_detector_fires_on_a_synthetic_writer`), "enough" means: (1) the offender is built
  in-process (D10-14, no disk), (2) the offender is shown to trip the detector, (3) a clean control
  string/structure is shown NOT to trip it (both legs — this repo's pattern always pairs a positive
  and negative control, never just one), and (4) the offender exercises the *specific* mechanism under
  test (a relaxed copy of the predicate for the degradation sweep; an asymmetric synthetic module
  source for the AST gate) rather than a generic "this is broken" string.
- **How to tell a real gate from a decorative one in this codebase:** the codebase's own standing rule
  (CLAUDE.md § Threat models, restated in D10-08) is that a mitigation is real only if it names an
  executable check — a test function, a structural constraint, or a runnable command with its
  assertion. Applied to this phase's own three new sweeps: each must have (a) a named test function
  that fails on the pre-fix code (observed once, recorded in SUMMARY per D10-13), (b) an `==` or
  structural assertion, never a loose containment check that a partial fix could satisfy, and (c) its
  own non-vacuity control collected on every run (not a one-time manual step) — precisely the "gate
  stays collected on every pytest run" property D10-13 names as what distinguishes this phase's
  approach from "real and enforced" vs. "decorative."

### Wave 0 Gaps
- [ ] `tests/test_portfolio_envelope_boundary_agreement.py` — the one new file (D10-07); covers
  BOUNDARY-01, BOUNDARY-02, BOUNDARY-03 in full
- [ ] `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` — the decision-record
  artifact D10-12 requires (not a test file, but a required Wave 0 artifact criterion 1 depends on
  ("the choice written down"))
- [ ] No framework install needed — pytest, `ast`, `copy`, `json`, `pathlib` are all already present in
  this environment

## Security Domain

### Applicable ASVS Categories
This phase edits no authentication, session, or access-control surface — both modules remain pure,
capability-free, and take plain dict arguments. The only ASVS category with any bearing is input
validation, already the phase's entire subject matter.

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | no | n/a |
| V3 Session Management | no | n/a |
| V4 Access Control | no | n/a |
| V5 Input Validation | yes | Ordered, `isinstance`-guard-first refusal (the pattern both modules already use and this phase extends, never a schema-validator dependency — neither module imports `jsonschema`, confirmed: no `import jsonschema` anywhere in `src/hayes_verify/`) |
| V6 Cryptography | no | n/a |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| A degradation table that never actually drives the real predicate (harness bug hides a broken check) | Tampering (of the *test's own* trustworthiness) | A named non-vacuity control per sweep (D10-13/D10-14) — see Validation Architecture "how to tell a real gate from a decorative one" above |
| An AST field-set collector that silently under-counts a read form, permanently blind to a future field added asymmetrically | Tampering / Repudiation (a future defect the gate exists to catch goes unreported) | The 6-form enumeration in "D10-06 mechanics" above, each form exercised by the collector's own non-vacuity control per D10-14 |
| A fixture repair (D10-16) that widens what a Phase-9 assertion tolerates, rather than repairing it | Tampering (of a prior phase's proven boundary) | The D10-16 Blast Radius table above — every affected assertion's *expected outcome* is unchanged (same refusal code, or same no-refusal), only the *input* fixture gains fields; no assertion's pass/fail criterion is loosened |
| A `-k` selector that over-collects and silently includes/excludes tests the plan didn't intend | Tampering (of the acceptance-criteria count itself) | D10-17's collect-at-plan-write-time discipline, plus this research's own pre-measured 0-collision baseline for `agreement`/`degradation`-based selectors |
| Interpreter shadowing (bare `python` resolving to the sibling worktree) | Spoofing (of which repository is under test) | `./.venv/Scripts/python.exe` named explicitly in every command this document gives, per CLAUDE.md T-1-28 |
| pytest basetemp collision across concurrent runs | Denial of Service (of the test run's own fixtures) | Not applicable to `--collect-only` (confirmed above, no `tmp_path` use); a real full-suite run in this phase should be run alone, not concurrently with another pytest invocation in this tree — an operational note for the executor, not a code-level mitigation |

## Sources

### Primary (HIGH confidence — direct file reads against the current tree, 2026-09-03)
- `src/hayes_verify/portfolio_coverage_matrix.py` (full file, 239 lines)
- `src/hayes_verify/portfolio_certification_gate.py` (full file, 299 lines)
- `tests/test_portfolio_certification_gate.py` (full file read in sections, 901 lines; all 8
  `_clean_envelope(` call sites grep-confirmed; all `def test_`/`def _` names enumerated)
- `tests/test_portfolio_coverage_matrix.py` (full file, 154 lines)
- `tests/test_portfolio_purity.py` (full file, 228 lines)
- `tests/test_portfolio_phase_governance.py` (read in sections covering lines 1-60, 370-520,
  700-920, 1020-1175 of 1175 total)
- `tests/test_stream_phase_governance.py` (grepped for `_ArithmeticVisitor`/`_TranscriptionValueVisitor`
  location confirmation only, lines 798, 852)
- `tests/test_aa4_launcher_purity.py` (lines 1-142, `import_closure`/`assert_pure` implementation)
- `schemas/stream_portfolio_envelope.schema.json` (full file read in two passes, 308 lines total)
- `schemas/portfolio_certification_outcome.schema.json` (full file, 65 lines)
- `pyproject.toml` (`[tool.pytest.ini_options]`, `[tool.ruff]` sections)
- `.planning/config.json` (`workflow.nyquist_validation` absent → validation section required)
- Live `./.venv/Scripts/python.exe -m pytest --collect-only -q -k "..."` runs against this tree
  (baseline 1184 tests; `envelope`→90, `boundary`→1, `agreement`→0, `degradation`→0)
- `./.venv/Scripts/python.exe --version` → 3.12.10

### Secondary (MEDIUM confidence)
- None used — every claim above was independently re-verified against the tree rather than taken from
  a secondary paraphrase.

### Tertiary (LOW confidence)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack: N/A (no external dependency) — not scored
- Architecture: HIGH — both modules read in full; every field-read form enumerated by direct read, not
  inference
- Pitfalls: HIGH — each pitfall traces to a specific, re-verified line citation or grep result
- Line-citation drift findings: HIGH — every citation independently re-counted against the live file,
  not copied from CONTEXT.md

**Research date:** 2026-09-03
**Valid until:** This is a static, in-repo codebase with no external version drift; the research
remains valid until the two source modules or the three test files it cites are next edited (i.e.,
until Phase 10 itself executes and changes these line numbers). Treat as stale the moment any plan task
edits `portfolio_coverage_matrix.py`, `portfolio_certification_gate.py`,
`test_portfolio_certification_gate.py`, or `test_portfolio_phase_governance.py` — re-verify line
citations against the post-edit tree before writing the next task's `read_first` block.
