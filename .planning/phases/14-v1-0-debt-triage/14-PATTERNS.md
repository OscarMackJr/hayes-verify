# Phase 14: v1.0 Debt Triage - Pattern Map

**Mapped:** 2026-09-08
**Files analyzed:** 12 (1 new written record + up to 5 production edits + up to 6 new/extended test
functions + 2 stale-text corrections)
**Analogs found:** 12 / 12

This phase is a governance re-derivation (DEBT-01) plus a small, precedented set of test additions
and up to two small production edits (DEBT-02). Per `14-RESEARCH.md` § Central Finding and §
Concerns for the planner, most of the "9 remaining live items" close with a written disposition or a
single new/extended test function copying an already-shipped sibling shape — there is no new module
shape to invent anywhere in this phase.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|
| `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` (new, DEBT-01) | config/record (disposition table) | batch (census over a fixed 19-item population) | `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md` | exact |
| `.planning/phases/14-v1-0-debt-triage/14-*-MEASUREMENT.md` (new, if the plan wants a separate re-runnable-command record) | config/record (measurement table) | batch | `.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md` / `12-LINT-MEASUREMENT.md` § "W6 re-derived" | exact |
| `.planning/ROADMAP.md` (in-place correction, "11 remaining" -> "10 remaining", Phase 14 goal/success-criteria text) | config (planning document) | transform (targeted edit + disclosure) | Phase 13's D13-09/D13-12 in-place corrections (same shape as `13-REVIEW-DISPOSITIONS.md` WR-05's own corrected-citation row) | exact |
| `.planning/REQUIREMENTS.md` (in-place correction, same "11"->"10" if that document restates the count) | config (planning document) | transform | same D13-09/D13-12 precedent | exact |
| `src/hayes_verify/aa4_run_orchestration.py` (W1 — a second validation surface, or leave alone and add a non-vacuity test) | production module (state-machine / sealing orchestrator) | request-response (pure function, provider-seam pattern) | itself — `_call_record_validator` (`:582-597`) and `seal_blocked_run` (`:1004-1188`) are the only site; the analog for *how a second call site would be shaped* is `_call_record_sink` (`:600+`), the sibling seam immediately below it | exact (self-analog) |
| `src/hayes_verify/aa4_github_app_launcher.py` (W2 — add `CHECK_NAMES`, derive `build_github_app_binding`'s `checks` list order from it) | production module (governed-envelope builder) | transform (CRUD-shaped: build a `checks[]` list from fixed inputs) | `src/hayes_verify/aa4_real_evidence.py` (`CHECK_NAMES`, `:45-51`) and `src/hayes_verify/aa4_live_runtime.py` (`CHECK_NAMES`, `:40-46`) | exact |
| `src/hayes_verify/aa4_evidence_contract.py` (N4 — only if the C-1 judgment call resolves to "add a call site"; otherwise no production edit) | production module (schema validator) | request-response | itself — `validate_evidence_record` (`:162-169`) sits beside `evidence_record_errors` (`:149-159`), which *is* called (by the fixture provider per its own docstring); that sibling function is the shape a new call site would mirror | exact (self-analog) |
| `tests/test_aa4_run_orchestration.py` (W1 non-vacuity test, W3/W4 reversed-code-order test, N3 reverse-direction assertion) | test | CRUD/batch (fixture-driven assertions over a pure function) | itself — `test_upstream_tier_sets_classify_every_code_each_module_declares` (`:932-954`, N3's forward leg) and `test_malformed_upstream_envelope_is_a_tier_one_stop` (`:957+`, nearest W3/W4 sibling) | exact |
| `tests/test_aa4_github_app_launcher.py` (W2 enum-correspondence gate) | test | CRUD | `tests/test_aa4_real_evidence.py::test_every_...check_names...` pattern (`:762`, `:958-966`) and `tests/test_aa4_run_orchestration.py:305-313` | exact |
| `tests/d8_closure_structural_map.py` or `tests/aa4_suite_coverage_analyser.py` + `tests/test_aa4_suite_analyser.py` (W7 totality assertion) | test / test-support module | batch (set-comparison over a fixed population) | `tests/test_lint_line_length_regression.py::test_the_tracked_surface_covers_w6s_ungated_population` (`:864-905` — floor-plus-superset, two-sided set-difference, mandatory non-vacuity legs) and `tests/test_aa4_suite_analyser.py::test_every_module_vocabulary_and_allowlist_is_non_empty` (`:493-500`) | exact |
| `tests/test_aa4_evidence_contract.py` (N4 registry-presence pin, if the judgment call resolves to "pin, don't wire") | test | CRUD (construction + assertion) | `evidence_record_errors`'s own call site pattern; no direct sibling test exists yet for `validate_evidence_record` specifically — nearest analog is the schema-registry construction already exercised in `aa4_evidence_contract.py:156-158` | role-match |
| `tests/test_aa4_real_evidence.py` (T-3-37 — a test reading `envelope['detail']['by_code']`) | test | CRUD | `tests/test_aa4_real_evidence.py:758-764` (the existing `CHECK_NAMES`-driven envelope-shape test, same file, same envelope-building fixture) | exact |
| `tests/test_aa4_git_object_provider.py` (Phase 2 fsmonitor flake — written `accept` disposition only; no code change) | test | event-driven (non-deterministic skip) | the test itself, `test_injected_fsmonitor_config_cannot_execute_a_program` (`:321-346`) — the analog is its own existing `pytest.skip("... gate unprovable")` arm, which is what makes the flake's honest disposition possible | exact (no new test needed) |
| `tests/aa4_suite_netblock.py` / `pyproject.toml` (Boundary 5 — only if the C-1 judgment call resolves to "wire the plugin in"; otherwise `accept`, no file touched) | config / test | N/A (plugin wiring, not a data flow) | the module's own docstring (`:1-40`) already states the D5-10/TEST-04 rationale for *not* touching `pyproject.toml`'s `addopts` — this is the analog for the `accept` rationale text, not a code pattern to copy | exact (as an accept-rationale source) |

## Pattern Assignments

### `.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md` (config/record, batch)

**Analog:** `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md`

**Disposition-table shape** (13-REVIEW-DISPOSITIONS.md:43-49):
```markdown
Three values only, exactly as `12-LINT-MEASUREMENT.md` § "Gap closure round two" uses them: `closed`
(names the check that now enforces it, confirmed present in the tree by a scoped `grep -n` before
this row was written), `corrected` (prose-only; the reworded text asserted a check rather than
performing one, so no new check exists or is needed), and `accept` (states the reason the risk is
taken).

| Finding | Disposition | Enforcing check or reason |
|---|---|---|
```

**Correction-in-place-with-disclosure pattern** (13-REVIEW-DISPOSITIONS.md:63, the WR-05 row):
```markdown
| WR-05 | closed | ... *(Line citation corrected 2026-09-08: this row originally cited `:669`,
which falls inside a different function's docstring ... Found by the pass-2 re-verification audit
of this table's citations and confirmed by direct line read. The named function and the leg it
claims both genuinely exist and were re-driven ... so only the line number was wrong. Recorded
rather than silently amended, because a wrong citation inside the very document written to
demonstrate citation discipline is worth naming.)*
```
Copy this shape directly for DEBT-01's own W6-labeling gap (RESEARCH's C-2: no clean bucket for
"closed by an earlier phase of this same milestone, on purpose") — state the gap, name the two
candidate resolutions, and record which one this document picks, rather than silently choosing.

**Programmatic count-verification pattern** (13-REVIEW-DISPOSITIONS.md:77-84):
```markdown
**23 findings, all dispositioned: 20 `closed` ... 1 `corrected` ... 1 `accept` ...** Counted
programmatically against the table above:
`./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('...').read_text(...); rows=re.
findall(r'^\| (CR-0[1-6]|...) \|', t, re.M); print(len(rows), len(set(rows)))"`
prints `23 23`.
```
For a 19-row (or 10-row, live) table, use the same self-counting command shape scoped to this
document's own row-ID pattern.

**"Named non-actions" closing section** (13-REVIEW-DISPOSITIONS.md:223-249):
```markdown
## Named non-actions

Three things this wave deliberately did not do, so a later reader does not mistake silence for
completion:

1. **`.planning/REQUIREMENTS.md` is not edited.** ...
2. **The Phase N checkbox in `.planning/ROADMAP.md`'s top checklist is not ticked** ...
3. **What this wave did not repair.** ...
```
Copy this section verbatim in shape — DEBT-01/DEBT-02 must state explicitly that
`v1.0-MILESTONE-AUDIT.md` was NOT edited (Pitfall 3), that 13.1-anchor-durability was NOT touched
(Pitfall/C-3), and which of the three C-1 judgment calls were resolved vs. left as a stated `accept`.

---

### `.planning/phases/14-*-MEASUREMENT.md` (optional, config/record, batch)

**Analog:** `.planning/phases/13-governance-coverage/13-K-COUNT-SWEEP.md`

**Re-runnable-command-paired-with-figure pattern** (13-K-COUNT-SWEEP.md:39-55):
```markdown
**Command (raw, whole-file text, any section, all `*-PLAN.md` under `.planning/phases/`):**

\`\`\`
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/**/*-PLAN.md', recursive=True))
...
print(len(hits))
...
"
\`\`\`

**Raw hit count: 27.** ...
```
Also see `12-LINT-MEASUREMENT.md:696-707` for the identical "19 = discharged + remaining,
arithmetic shown, nothing left implicit" shape DEBT-01's own 19-vs-10 reconciliation should copy —
note `14-RESEARCH.md` § Central Finding already performs this reconciliation; DEBT-01 should cite it
rather than re-deriving it a third time (RESEARCH itself warns against re-tracing its own narrative
arithmetic as more precise than the live enumeration).

---

### `.planning/ROADMAP.md` / `.planning/REQUIREMENTS.md` (in-place stale-text correction)

**Analog:** Phase 13's D13-09/D13-12 pattern, demonstrated at `13-REVIEW-DISPOSITIONS.md:63` (WR-05)
and referenced at `12-LINT-MEASUREMENT.md:735-738` ("Stated honestly" — W6's own correction-not-edit
rule).

**Core pattern:** edit the wrong figure ("11 remaining" -> "10 remaining") directly in place, and
immediately follow it with a one-sentence disclosure naming what changed and why, citing the
evidence. Do **not** create a second document that merely supersedes ROADMAP/REQUIREMENTS text the
way `12-LINT-MEASUREMENT.md` supersedes `v1.0-MILESTONE-AUDIT.md` — ROADMAP.md and REQUIREMENTS.md
are *not* "shipped, never-retro-edit" records the way the v1.0 audit is (`14-RESEARCH.md` § Central
Finding calls this "exactly the shape Phase 13's GOV-03/GOV-04 corrected in place — not a genuine
disagreement... needing adjudication").

---

### `src/hayes_verify/aa4_github_app_launcher.py` (production module, W2)

**Analog:** `src/hayes_verify/aa4_real_evidence.py` and `src/hayes_verify/aa4_live_runtime.py`

**`CHECK_NAMES` constant pattern** (aa4_real_evidence.py:45-51):
```python
# The five check names, in the order plan 03-01 appended them to
# schemas/aa4_governed_result.schema.json's `checks[].check` enum (8 -> 13).
CHECK_NAMES: Final[tuple[str, ...]] = (
    "authorization",
    "provenance_stamp",
    "contract_conformance",
    ...
)
```
(aa4_live_runtime.py:43-46 is the shorter 3-name sibling of the same shape.)
(aa4_run_orchestration.py:57-60 shows the *aliasing* variant — `CHECK_NAMES: Final[tuple[str, ...]]
= GATE_NAMES`, "the same tuple object, not a second literal" — relevant if Phase 1's four check
names should be derived from an existing gate/order constant rather than declared fresh.)

**What needs deriving from it** — today, `build_github_app_binding` (aa4_github_app_launcher.py:401-
459) hand-writes the four `"check"` string literals directly inside the `checks = [...]` list
(`:440`, `:445`, `:450`, `:455` — `"identity"`, `"scope"`, `"permissions"`, `"credential"`). The
fix is to declare `CHECK_NAMES: Final[tuple[str, ...]] = ("identity", "scope", "permissions",
"credential")` near the top of the module (mirroring `aa4_real_evidence.py`'s placement) and either
build the `checks` list by zipping over it or add an assertion the four literals equal it — the
choice a plan should make, not this document.

---

### `tests/test_aa4_github_app_launcher.py` (W2 enum-correspondence gate)

**Analog:** `tests/test_aa4_real_evidence.py:958-966` and `tests/test_aa4_run_orchestration.py:305-
313`

**Order + schema-enum-membership pattern** (test_aa4_real_evidence.py:957-966):
```python
"""... this is the test that would fail if the two ever drift."""
schema = _governed_schema()
enum = schema["$defs"]["check"]["properties"]["check"]["enum"]
assert set(module.CHECK_NAMES) <= set(enum)
assert module.CHECK_NAMES == (
    "authorization",
    "provenance_stamp",
    "contract_conformance",
    ...
)
```

**Runtime-emission-matches-constant pattern** (test_aa4_run_orchestration.py:305-313):
```python
"""... this module actually emits the five names, in order, and each is a member of the
governed-result schema's own check enum."""
outcome = _seal(tmp_path=tmp_path)
check_names = [entry["check"] for entry in outcome.envelope["checks"]]
assert check_names == list(module.CHECK_NAMES)

schema_enum = _governed_schema()["$defs"]["check"]["properties"]["check"]["enum"]
for name in check_names:
    assert name in schema_enum
```
Copy both legs against `aa4_github_app_launcher.build_github_app_binding`'s output.

---

### `tests/test_aa4_run_orchestration.py` (N3 reverse-direction leg; W3/W4 reversed-code-order
test; W1 non-vacuity test)

**Analog (N3):** the file's own forward-direction leg, `test_upstream_tier_sets_classify_every_
code_each_module_declares` (`:932-954`).

**Forward leg, to extend** (test_aa4_run_orchestration.py:932-954):
```python
def test_upstream_tier_sets_classify_every_code_each_module_declares():
    """... Completeness: the union of the two tier sets covers each module's whole declared
    PRIMARY_REASON_PRECEDENCE. Disjointness and non-emptiness are asserted too. A code added
    upstream without a Phase 4 classification fails here by name rather than being silently
    misclassified as tier-2 ..."""
    from hayes_verify import aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence

    upstream_modules = (aa4_github_app_launcher, aa4_live_runtime, aa4_real_evidence)
    combined = module.UPSTREAM_TIER_ONE_REASON_CODES | module.UPSTREAM_TIER_TWO_REASON_CODES

    assert module.UPSTREAM_TIER_ONE_REASON_CODES.isdisjoint(module.UPSTREAM_TIER_TWO_REASON_CODES)
    assert module.UPSTREAM_TIER_ONE_REASON_CODES
    assert module.UPSTREAM_TIER_TWO_REASON_CODES

    for upstream_module in upstream_modules:
        declared = set(upstream_module.PRIMARY_REASON_PRECEDENCE)
        uncovered = declared - combined
        assert uncovered == set(), (
            f"{upstream_module.__name__} declares codes not covered by either tier set: "
            f"{sorted(uncovered)}"
        )
```

**N3's missing reverse leg** (14-RESEARCH.md § Code Examples, the fix's exact stated shape):
```python
stale = combined - {code for m in upstream_modules for code in
                     set(m.PRIMARY_REASON_PRECEDENCE)}
assert stale == set(), f"tier sets classify codes no module declares: {sorted(stale)}"
```
Add this as either a new leg inside the same test function or a new sibling function
`test_upstream_tier_sets_classify_no_code_no_module_declares` — DEBT-02's own naming choice.

**W3/W4's nearest sibling** — `test_malformed_upstream_envelope_is_a_tier_one_stop` (:957+) and the
four call sites to `classify_upstream_envelope` found by RESEARCH's grep (none reversing tier-2 code
order). The new test should build a real tier-2-only `reasons` list with codes deliberately in
non-precedence order and assert `classify_upstream_envelope(...).primary_reason` equals the
precedence-correct code, not `codes[0]` incidentally — driving `aa4_run_orchestration.py:719-720`
(`if codes and code_set <= UPSTREAM_TIER_TWO_REASON_CODES: return _UnderlyingOutcome(source_module,
"FAIL", codes[0], codes, {"codes": list(codes)})`).

**W1's non-vacuity shape** — no single existing test drives every one of `seal_blocked_run`'s early-
return arms through `_call_record_validator` (`:582-597`, the sole call site at `:1182`). The
nearest sibling pattern is the same file's own `outcome.envelope["checks"]` assertions
(`test_aa4_run_orchestration.py:305-313` again) — build a fixture proving each named early-return
arm (malformed-envelope, gate-1/2/3-unmet, clock-seam-failure) never reaches `record` construction
at all (so validation is vacuously true for those arms, by construction, and is loud only about the
one arm that does reach it), which reframes W1 as "prove the one site's placement makes every
return arm pass through it or none reach record-building" per `14-RESEARCH.md`'s own framing
(Architectural Responsibility Map row for W1).

---

### W7 — totality assertion over `MODULE_ENTRY_POINTS` / `REVIEWED_MODULES`

**Analog:** `tests/test_lint_line_length_regression.py::test_the_tracked_surface_covers_w6s_
ungated_population` (`:864-905`) — the single closest precedent in this tree, since it discharged
an item from this very v1.0 list (W6) using exactly this floor-plus-superset, two-sided-difference,
mandatory-non-vacuity shape.

**Full pattern to copy** (test_lint_line_length_regression.py:864-905):
```python
def test_the_tracked_surface_covers_w6s_ungated_population() -> None:
    """... leg (a) is checked against `_W6_D8_BASENAMES`, declared independently of `tracked`
    rather than derived from it by comprehension, so a missing member is visible; leg (b) is
    checked two-sidedly, proving the set-difference operation discriminates in both directions
    rather than only ever returning non-empty. The remainder ... is pinned as a floor of 52, not
    an equality (plan `10-09`'s precedent), so this test catches shrinkage without breaking the
    day unrelated Wave 2D work becomes tracked and legitimately grows the surface."""
    tracked = _tracked_python_surface()
    aa4_lint_surface = _derive_aa4_lint_surface()

    assert len(_W6_D8_BASENAMES) == 6, f"expected 6 d8_* basenames, found {len(_W6_D8_BASENAMES)}"
    d8_population = {f"tests/{name}" for name in _W6_D8_BASENAMES}
    missing = d8_population - tracked
    assert not missing, f"..."
    assert not (d8_population & aa4_lint_surface), ("...")

    outside_aa4 = tracked - aa4_lint_surface
    assert len(outside_aa4) >= 52, f"... floor breached: {len(outside_aa4)} < 52"

    # Non-vacuity, mandatory: a synthetic entry NOT in the population must produce a non-empty
    # difference, proving the membership check can fail rather than restate a tautology.
    synthetic_untracked_d8_population = {"tests/d8_not_actually_tracked_anywhere.py"}
    assert synthetic_untracked_d8_population - tracked
```

**What to compare it against for W7** — `MODULE_ENTRY_POINTS` (tests/aa4_suite_coverage_analyser.py:
150-172, keyed by exactly `aa4_github_app_launcher`, `aa4_live_runtime`, `aa4_real_evidence`,
`aa4_run_orchestration` — 4 of the 8 live `aa4_*.py` modules) and `REVIEWED_MODULES`
(tests/d8_closure_structural_map.py:85-106, a hand-written 5-tuple naming those same 4 plus
`aa4_run_record_sink.py`). The totality assertion is: derive the live `aa4_*.py` population from
`Path("src/hayes_verify").glob("aa4_*.py")` (8 files today), and assert every module either appears
in one of these hand-maintained sets **or** is named, by an explicit allowlist entry with a stated
reason, as deliberately out of scope — mirroring the existing non-emptiness legs already present at
`tests/test_aa4_suite_analyser.py:493-500`:
```python
def test_every_module_vocabulary_and_allowlist_is_non_empty():
    for module_name in analyser.MODULE_REASON_PREFIXES:
        assert analyser.module_owned_reason_codes(module_name), (...)
        assert analyser.MODULE_ENTRY_POINTS[module_name], (...)
```

---

### N4 — `validate_evidence_record` orphan (judgment call; pattern given for both branches)

**If DEBT-02 wires a production call site:** the sibling call-site shape already exists one function
above it, `evidence_record_errors` (aa4_evidence_contract.py:149-159):
```python
def evidence_record_errors(record: dict) -> list[str]:
    """... Returns `[]` for a valid record -- the positive-path assertion D3-14 requires. This is
    the form the fixture provider (plan 03-04) consumes, so a non-conformant record becomes a
    governed reason code rather than a raised exception (D-05)."""
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    registry = build_registry()
    validator = Draft202012Validator(evidence_schema, registry=registry)
    return sorted(error.message for error in validator.iter_errors(record))
```

**If DEBT-02 pins the orphan's own correctness instead** — the function to test directly
(aa4_evidence_contract.py:162-169):
```python
def validate_evidence_record(record: dict) -> None:
    """Validate `record` against the frozen evidence-record schema, raising on the first error.
    Provided for callers that want the exception form; the pure module never calls it (D-05)."""
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    registry = build_registry()
    Draft202012Validator(evidence_schema, registry=registry).validate(record)
```
A new test should construct it directly and assert (a) a valid record raises nothing, (b) an
invalid record raises `jsonschema.exceptions.ValidationError`, and (c) the `registry=` kwarg is
genuinely load-bearing — e.g. by constructing with `registry=Registry()` (empty) against a record
whose schema needs the provenance-envelope `$ref` and observing it fails to resolve, the same
"prove the negative control fires" discipline every other gate in this tree uses.

---

### T-3-37 — `envelope['detail']['by_code']` never read by any test

**Analog:** `tests/test_aa4_real_evidence.py:758-764`, same file, same envelope-shape fixture.

**Existing sibling shape to extend from** (test_aa4_real_evidence.py:758-764):
```python
for envelope in (committed_envelope, active_envelope, revoked_envelope):
    assert len(envelope["checks"]) == 5
    assert [check["check"] for check in envelope["checks"]] == list(module.CHECK_NAMES)
    for check in envelope["checks"]:
        assert set(check.keys()) == {"check", "verdict", "reason_codes"}
```

**What `_merge_detail` builds, and where `by_code` is populated** (aa4_real_evidence.py:507-514,
816-863):
```python
def _merge_detail(
    detail_by_code: dict[str, dict], code: str, check_name: str, check_detail: dict
) -> None:
    ...
    detail_by_code.setdefault(code, {}).setdefault(check_name, check_detail)
...
    detail_by_code: dict[str, dict] = {}
    ...
        _merge_detail(detail_by_code, code, "authorization", authorization_outcome.detail)
        ...
    ...
        "by_code": detail_by_code,
```
A new test should build a fixture producing two distinct reason codes from two different checks
mapping into the same `detail_by_code` key, read `envelope["detail"]["by_code"][code][check_name]`
directly, and assert `_merge_detail`'s `setdefault`-on-`setdefault` (last-write-wins avoidance) is
load-bearing — e.g. driving the same code from two different checks and asserting **both** checks'
detail survive under that code's key, not just the first or last write.

---

### Phase 2 fsmonitor flake — written `accept` disposition only

**Analog:** the test's own docstring and skip arm, `tests/test_aa4_git_object_provider.py:321-346`.

```python
def test_injected_fsmonitor_config_cannot_execute_a_program(tmp_path, monkeypatch):
    """CR-03. `core.fsmonitor` turns the allowlisted, read-only `status` verb into a process
    launcher, and `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n` inject it from the environment alone --
    no repository or file access needed. ..."""
    ...
    subprocess.run(["git", "status", "--porcelain"], cwd=str(decoy), capture_output=True, check=False)
    if not marker.exists():
        pytest.skip("core.fsmonitor does not execute a program here; gate unprovable")
    marker.unlink()

    assert worktree_matches_head("schemas", decoy) is True
```
No code change belongs here (14-RESEARCH.md § C-1 and § Open Questions 2 both name this as almost
certainly `accept`). DEBT-01's disposition row should cite this test's file:line and its own
`pytest.skip(...)` arm as the reason the flake is structurally load-conditional, not a defect — do
not attempt to make it deterministic by altering what it tests.

---

### Boundary 5 — netblock plugin wiring (judgment call; `accept`-rationale source, not a code
pattern)

**Analog:** `tests/aa4_suite_netblock.py:1-40` (module docstring) and `pyproject.toml:28`.

```python
# tests/aa4_suite_netblock.py:25-31
**The opt-in limit.** The guarantee this module provides holds only where the named command below
is actually run. The pytest configuration in `pyproject.toml` is deliberately left unmodified --
no `addopts` change, no `conftest.py` -- per D5-10 and TEST-04, so a plain
`./.venv/Scripts/python.exe -m pytest -q` never loads this module as a plugin and never installs
the block. The named command that does install it, for this and every later Phase 5 plan, is:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
```
```toml
# pyproject.toml:28
addopts = "--basetemp=.pytest-temp"
```
If DEBT-02 resolves this as `accept` (the RESEARCH-recommended default absent a fresh ruling), cite
this docstring's own D5-10/TEST-04 rationale plus Phase 12's D12-11 ruling ("`pyproject.toml` left
untouched") as the precedent for treating `pyproject.toml`'s `addopts` as a shared-surface file this
milestone does not widen mid-stream. If instead a plan is authorized to wire it in, the change is
additive only (`-p tests.aa4_suite_netblock` appended to `addopts`, or a new `conftest.py` importing
it) — no existing pattern in this tree performs that wiring today, so there is no in-tree analog for
the wiring itself, only for the rationale against it.

## Shared Patterns

### The three-value disposition vocabulary
**Source:** `.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md:45-49`, restated
from `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` § "Gap closure round two"
**Apply to:** DEBT-01's own triage record, and every row of DEBT-02's closing record
```markdown
`closed` (names the check that now enforces it, confirmed present in the tree by a scoped `grep -n`
before this row was written), `corrected` (prose-only; the reworded text asserted a check rather
than performing one, so no new check exists or is needed), and `accept` (states the reason the risk
is taken).
```
Note: `14-RESEARCH.md` § Phase Requirements uses a *different* three-value vocabulary
(`already-closed-incidentally` / `still-true-and-actionable` / `still-true-and-correctly-accepted`)
inherited from ROADMAP.md's own Phase 14 success criteria. Both vocabularies exist in this tree;
the planner should pick ROADMAP's (it is what Success Criterion 1 literally requires) but may map
each bucket to a `closed` / `accept` disposition-and-evidence cell using this shared pattern's shape.

### Floor-plus-two-sided-set-difference-plus-mandatory-non-vacuity gate shape
**Source:** `tests/test_lint_line_length_regression.py:864-905` (also see `tests/test_aa4_suite_
analyser.py:493-512` for the non-emptiness/allowlist-boundary sibling shape)
**Apply to:** W7 (totality), N3 (reverse-direction leg), and any other set-membership gate DEBT-02
adds
```python
missing = population - surface
assert not missing, f"..."
assert not (population & excluded_surface), "..."
floor_remainder = surface - excluded_surface
assert len(floor_remainder) >= <measured floor>, f"... floor breached: ..."
synthetic_offender = {"a value guaranteed not in the real surface"}
assert synthetic_offender - surface  # proves the difference can be non-empty
```

### `CHECK_NAMES`-derived envelope ordering
**Source:** `src/hayes_verify/aa4_real_evidence.py:45-51`, `src/hayes_verify/aa4_live_runtime.py:
43-46`, `src/hayes_verify/aa4_run_orchestration.py:57-60`
**Apply to:** W2 (`aa4_github_app_launcher.py`'s missing `CHECK_NAMES`)
```python
CHECK_NAMES: Final[tuple[str, ...]] = (
    "identity",
    "scope",
    "permissions",
    "credential",
)
```
paired with the enum-correspondence test shape at `tests/test_aa4_real_evidence.py:958-966` and the
runtime-emission-order test shape at `tests/test_aa4_run_orchestration.py:305-313`.

### Interpreter binding and worktree protection (every command any record or test cites)
**Source:** `CLAUDE.md` § Environment invariants
**Apply to:** every command-citing cell in every DEBT-01/DEBT-02 record and every new test file
```
./.venv/Scripts/python.exe -m pytest -q -k "<selector>" <file> --basetemp=.pytest-temp
```
Never bare `python`. Never `ruff check --fix` or a repo-wide `ruff check src tests` — scope any
`ruff check --select E501 --no-cache` invocation to the exact files a task edits, mirroring
`12-LINT-MEASUREMENT.md:716` and `14-RESEARCH.md`'s own W6-reconfirmation command.

## No Analog Found

None. Every file in scope has an exact or role-match analog already in this tree (§ Key Patterns
above); the one item with no code-pattern analog (Boundary 5's *wiring*, if chosen over `accept`) is
flagged in its own section above rather than listed here, because the *rationale-against-it* pattern
is a strong analog even though the wiring change itself is not precedented.

## Metadata

**Analog search scope:** `.planning/phases/12-lint-enforcement/`, `.planning/phases/13-governance-
coverage/`, `src/hayes_verify/aa4_run_orchestration.py`, `src/hayes_verify/aa4_github_app_
launcher.py`, `src/hayes_verify/aa4_real_evidence.py`, `src/hayes_verify/aa4_live_runtime.py`,
`src/hayes_verify/aa4_evidence_contract.py`, `tests/aa4_suite_coverage_analyser.py`,
`tests/d8_closure_structural_map.py`, `tests/test_aa4_run_orchestration.py`, `tests/test_aa4_real_
evidence.py`, `tests/test_aa4_suite_analyser.py`, `tests/test_aa4_git_object_provider.py`,
`tests/aa4_suite_netblock.py`, `tests/test_lint_line_length_regression.py`, `pyproject.toml`.
**Files scanned:** ~20 (targeted `Read`/`Grep`, no full-file loads over ~250 lines; no re-reads of
any already-loaded range).
**Pattern extraction date:** 2026-09-08
