# Phase 5: Fixture Test Suite & Static Verification - Pattern Map

**Mapped:** 2026-08-30
**Files analyzed:** 8 new files (proposed in RESEARCH.md § Recommended Project Structure) + 1
`src/` edit (D5-05's `# noqa`)
**Analogs found:** 8 / 8 (one — the netblock plugin — has no direct analog; its *conventions* are
mapped instead, per the brief)

**Re-verify before use:** this repository's own RESEARCH.md and CONTEXT.md both say the worktree
drifts fast. Line numbers below were read at HEAD `586dd3d6` (`git status --porcelain` = 255
entries) on 2026-08-30. Re-run the cited `grep -n` before trusting a line number in a plan.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/aa4_suite_netblock.py` | plugin/utility (pytest `-p` module) | event-driven (monkeypatch at import time) | *(none — genuinely new mechanism)* | no analog — see § Shared Patterns "pytest module conventions" |
| `tests/test_aa4_suite_offline.py` | test | request-response (unit) + batch (whole-suite named command) | `tests/test_aa4_launcher_purity.py` (control-then-assert idiom) | role-match |
| `tests/test_aa4_suite_coverage.py` (+ optional `tests/aa4_suite_coverage_analyser.py`) | static-analysis gate / test | transform (AST walk → covered/uncovered set) | `tests/test_aa4_launcher_purity.py`'s `assert_pure`/`import_closure` (AST-sweep idiom); `tests/test_aa4_real_evidence.py:296-320` and `:916-947` (the two concrete coverage/non-coverage cases) | exact (idiom) / exact (test cases) |
| `tests/test_aa4_suite_credential_sweep.py` | test / filesystem scan | batch (repo-wide read-only scan) | `tests/test_aa4_launcher_purity.py:320-377` (`_KEY_MATERIAL_PATTERNS`, `_THIS_FILE_ENTRY`, `test_no_key_material_in_repository`) | exact |
| `tests/test_aa4_suite_structural_map.py` (+ committed golden artifact) | test / golden-file comparison | file-I/O (byte-compare) | `tests/test_aa4_run_orchestration.py:474-505` (`test_sealed_record_matches_the_golden_fixture_byte_for_byte`, `test_golden_record_carries_the_expected_governed_properties`) | exact |
| `tests/test_aa4_suite_checkpoint_record.py` | test / governance-record gate | file-I/O (reads `.planning/*.md` as text) | `tests/test_aa4_run_orchestration_checkpoint_record.py` (copy verbatim, re-scope `PHASE_DIR`/headings) | exact |
| `tests/test_aa4_suite_*` file-surface derivation (likely folded into whichever Phase-5 test file owns `PHASE_FILES_OWNED`) | test / structural derivation | transform (tree walk → set-equality) | `tests/test_aa4_run_orchestration_purity.py:72-200` (name markers + fixture-dir-membership derivation) | exact |
| `src/hayes_verify/aa4_real_evidence.py` (one-line `# noqa` comment edit) | source / governed-stop predicate | transform (validity predicate) | itself — `_is_calendar_valid_instant` at `:270-291` | n/a (in-place annotation, not a new file) |

## Pattern Assignments

### `tests/test_aa4_suite_coverage.py` (+ analyser) — test / static-analysis gate

**Analog:** `tests/test_aa4_launcher_purity.py` (AST idiom) and `tests/test_aa4_real_evidence.py`
(the two concrete cases the analyser must separate)

**The AST-sweep idiom to copy the *shape* of, never the content of** (`tests/test_aa4_launcher_purity.py:104-151`):
```python
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only into first-party
    source. ..."""
    seen: set[str] = set()
    tops: set[str] = set()
    dynamic: list[tuple[str, str]] = []
    pending: list[tuple[str, Path]] = [(module_name, source)]
    while pending:
        name, path = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                ...
            elif isinstance(node, ast.Call):
                fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                if fn in FORBIDDEN_CALLS:
                    dynamic.append((name, fn))
    return tops, dynamic


def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```
**This is `import_closure`/`assert_pure` themselves — import from `test_aa4_launcher_purity`, do
NOT reimplement them for LAUNCH-05 purity purposes.** The Phase 5 coverage analyser is a *sibling*
idiom (walk `ast.parse`d `test_*` function bodies for `Call` nodes and `assert`/`parametrize`
`Constant` strings), not a reuse of this exact function — but every prior phase's purity gate
carries a named "analyser-identity pin" so a future accidental fork is caught loudly
(`tests/test_aa4_live_runtime_purity.py:51-59`):
```python
def test_purity_analyser_is_the_launcher_gates_analyser():
    """Guards against the exact failure mode this file's module docstring describes: a future
    "fix" that replaces the cross-file import with a pasted local copy must fail this named test
    loudly, rather than silently substituting an unproved analyser for the one Phase 1 proved
    non-vacuous against nine violator fixtures.
    """
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
```
**If the coverage analyser reuses `import_closure`/`assert_pure` for anything (it likely does not
need to — it needs its own AST walk over `test_*` functions, not an import-closure check), copy
this identity-pin pattern rather than inventing a new non-vacuity shape for the same risk.**

**The two concrete cases the analyser's own tests must reproduce** (verified this session, both
read in full):

*NOT covered under D5-03 — names 16 codes, drives no entry point*
(`tests/test_aa4_real_evidence.py:916-947`):
```python
_TIER_1_CODES = (
    module.EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    module.EVIDENCE_AUTHORIZATION_ABSENT,
    module.EVIDENCE_AUTHORIZATION_MALFORMED,
    module.EVIDENCE_CLOCK_UNAVAILABLE,
    module.EVIDENCE_CLOCK_MALFORMED,
    module.EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE,
    module.EVIDENCE_FIXTURE_RESULT_MALFORMED,
    module.EVIDENCE_PROVENANCE_MALFORMED,
)
_TIER_2_CODES = (...)  # 7 more codes
_TIER_3_CODES = (module.EVIDENCE_ACQUISITION_NOT_ATTEMPTED,)


def test_reason_vocabulary_is_internally_consistent():
    """Tier membership is enumerated explicitly here rather than derived from the tuple, so this
    test asserts the intended grouping rather than whatever grouping the tuple currently has."""
    assert len(module.PRIMARY_REASON_PRECEDENCE) == len(set(module.PRIMARY_REASON_PRECEDENCE))
    assert set(module.ALL_REASON_CODES) == set(module.PRIMARY_REASON_PRECEDENCE)
    for code in module.ALL_REASON_CODES:
        assert getattr(module, code) == code   # <- equality of module attrs, not a
                                                 #    literal-string match against a named code
    enumerated = set(_TIER_1_CODES) | set(_TIER_2_CODES) | set(_TIER_3_CODES)
    assert enumerated == set(module.ALL_REASON_CODES)
    # no call to module.acquire_governed_evidence(...) anywhere in this function
```
This is the false green (`getattr(module, code) == code` is not a `Constant`-string `assert`, and
no `Call` to a governed entry point exists in the function body).

*Covered under D5-03 — names one code via `parametrize`, drives the module via a same-file helper*
(`tests/test_aa4_real_evidence.py:296-319`, with the helper it calls at `:131-148`):
```python
@pytest.mark.parametrize(
    ("build_clock_provider", "expected_code"),
    [
        (lambda: _raising_seam(RuntimeError), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock(12345), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock("NOT-A-DATE"), module.EVIDENCE_CLOCK_MALFORMED),  # line 301
    ],
)
def test_broken_clock_never_reports_unexpired(build_clock_provider, expected_code):
    envelope = _run(
        clock_provider=build_clock_provider(), evidence_provider=_empty_evidence_seam()
    )
    codes = _codes(envelope)
    assert envelope["state"] == "BLOCKED"
    assert expected_code in codes
    ...

# _run, same file, line 131:
def _run(**overrides) -> dict:
    params = {...}
    params.update(overrides)
    return module.acquire_governed_evidence(**params)   # <- the module's public governed entry point
```
`EVIDENCE_CLOCK_MALFORMED` is a `Constant` string inside the `@pytest.mark.parametrize` decorator's
argument list (not inside an `assert`), and `test_broken_clock_never_reports_unexpired`'s own body
calls `_run(...)`, a **same-file helper** whose own body calls `module.acquire_governed_evidence`.
The analyser must resolve exactly this one level of same-file helper indirection — RESEARCH.md's
explicit recommendation is not to do general call-graph resolution, only "walk each `test_*`
function's own AST body for `Call` nodes, and separately confirm at least one such call's callee
reaches a public entry point by checking one level of local same-file helper functions whose own
bodies call the entry point."

**Public-entry-point call forms, by module** (no `__all__` exists in any of the four modules —
confirmed by grep; the allowlist must be hand-maintained per module):

| Module | Import style in its own test file | Call form the analyser must detect |
|---|---|---|
| `aa4_github_app_launcher` | `from hayes_verify.aa4_github_app_launcher import build_github_app_binding` (`tests/test_aa4_github_app_launcher.py:20`) | `ast.Name` callee (bare `build_github_app_binding(...)`) |
| `aa4_live_runtime` | `from hayes_verify.aa4_live_runtime import (...)` (`tests/test_aa4_live_runtime.py:33`) | `ast.Name` callee (bare name) |
| `aa4_real_evidence` | `from hayes_verify import aa4_real_evidence as module` (`tests/test_aa4_real_evidence.py:33`) | `ast.Attribute` callee (`module.acquire_governed_evidence(...)`) |
| `aa4_run_orchestration` | `from hayes_verify import aa4_run_orchestration as module` (`tests/test_aa4_run_orchestration.py:28`) | `ast.Attribute` callee (`module.seal_blocked_run(...)`, etc.) |

The illustrative dual-form AST detector from RESEARCH.md § Code Examples (not yet built, needs a
dry run against all 480 existing AA4 tests before the allowlist is trusted):
```python
def function_calls_allowlisted_entry_point(
    func_node: ast.FunctionDef, allowlisted_names: frozenset[str]
) -> bool:
    for node in ast.walk(func_node):
        if not isinstance(node, ast.Call):
            continue
        target = node.func
        if isinstance(target, ast.Name) and target.id in allowlisted_names:
            return True
        if isinstance(target, ast.Attribute) and target.attr in allowlisted_names:
            return True
    return False
```

**Deriving the 75-code expected set from the modules themselves (D5-01)** — read the *imported
module object's* attributes rather than re-parsing source text (RESEARCH.md's recommended, smaller
option): `vars(module)` filtered by prefix and by `getattr(module, name) == name`. Do not
hand-enumerate the 75 codes anywhere — that is the T-2-43 shape every prior phase's file-surface
gate exists to avoid.

---

### `tests/test_aa4_suite_credential_sweep.py` — test / repository-wide filesystem scan

**Analog:** `tests/test_aa4_launcher_purity.py:320-377`, whose own docstring names Phase 5
explicitly.

**Exact excerpt to extend, not replace** (`tests/test_aa4_launcher_purity.py:320-377`):
```python
_KEY_MATERIAL_PATTERNS: tuple[str, ...] = (
    "BEGIN RSA PRIVATE KEY",
    "BEGIN PRIVATE KEY",
    "BEGIN OPENSSH PRIVATE KEY",
    "ghs_",
    "ghp_",
    "github_pat_",
)

# This file's own repo-relative path -- excluded from the byte-content scan in
# test_no_key_material_in_repository below, never from the existence/set-equality checks there.
_THIS_FILE_ENTRY = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


def _contains_key_material(text: str) -> bool:
    return any(pattern in text for pattern in _KEY_MATERIAL_PATTERNS)


def test_no_key_material_in_repository():
    """Sweeps the thirteen phase files this plan can itself guarantee are on disk when it runs
    ... This test advances TEST-03 ahead of Phase 5's repository-wide sweep.

    This file itself (tests/test_aa4_launcher_purity.py) is skipped in the byte-content loop
    only, for the reason recorded at _THIS_FILE_ENTRY's definition above; it still participates
    fully in the existence and set-equality assertions below.
    """
    existing = {entry for entry in PHASE_FILES_OWNED if (REPO_ROOT / entry).is_file()}
    assert existing == set(PHASE_FILES_OWNED), (
        f"missing phase files: {set(PHASE_FILES_OWNED) - existing}"
    )
    ...
    for entry in PHASE_FILES_OWNED:
        if entry == _THIS_FILE_ENTRY:
            continue
        text = (REPO_ROOT / entry).read_text(encoding="utf-8")
        assert not _contains_key_material(text), f"key material pattern found in {entry}"

    # Non-vacuity, mandatory: prove the scanner itself detects a synthetic positive control.
    synthetic_control = (
        "-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----"
    )
    assert _contains_key_material(synthetic_control)
```
**What Phase 5 must change, not copy verbatim:**
1. **Scope**: `git ls-files` + `git ls-files --others --exclude-standard`, not a fixed
   `PHASE_FILES_OWNED` tuple — the sweep is repository-wide (D5-11), not phase-scoped.
2. **Patterns**: shape-tighten to a payload-bound regex, not a bare prefix (D5-11) —
   `re.compile(r"gh[ps]_[A-Za-z0-9]{36,}")`, `re.compile(r"github_pat_[A-Za-z0-9_]{40,}")`,
   `re.compile(r"-----BEGIN ([A-Z ]+PRIVATE KEY)-----.*?-----END \1-----", re.S)` — verified this
   session against all tracked+untracked paths: 3 hits, all three the known synthetic PEM control.
3. **Exclusions**: exactly three files, each asserted to be exactly three total and to contain the
   known synthetic control *and nothing else matching* (D5-12) — **re-derive the three at plan time
   with the shape-tightened patterns above; do not copy this list without re-running the scan.**
   This session's independent re-derivation found: `tests/test_aa4_launcher_purity.py`,
   `tests/test_aa4_run_orchestration_purity.py`, and
   `.planning/phases/04-run-orchestration/04-08-SUMMARY.md` (each with exactly one PEM-shaped match
   and zero token/fine-grained matches).
4. **Mandatory control**: same idiom (a real-shaped key/token) but written to a
   `tempfile.TemporaryDirectory()` path, not a bare string, since this sweep must prove it reaches
   files on disk it did not itself enumerate.

---

### `tests/test_aa4_suite_structural_map.py` (+ committed golden artifact) — golden byte-comparison

**Analog:** `tests/test_aa4_run_orchestration.py:474-505` (D4-03's shape, cited directly by D5-15).

**Exact excerpt** (`tests/test_aa4_run_orchestration.py:474-505`):
```python
def test_sealed_record_matches_the_golden_fixture_byte_for_byte(tmp_path):
    """D4-03. This comparison is non-vacuous by construction: perturb any seam, any derivation, or
    any serializer kwarg and it fails -- and the correct response to a failure is to find which
    value stopped being derived, never to relax the comparison to a structural one
    (04-RESEARCH.md Pitfall 4)."""
    outcome = _seal(tmp_path=tmp_path)
    produced = sink.serialize_record(outcome.sealed_record)
    golden = GOLDEN_PATH.read_text(encoding="utf-8")

    if produced != golden:
        produced_lines = produced.splitlines()
        golden_lines = golden.splitlines()
        first_diff = next(
            (
                i
                for i, (a, b) in enumerate(zip(produced_lines, golden_lines))
                if a != b
            ),
            min(len(produced_lines), len(golden_lines)),
        )
        raise AssertionError(
            f"golden fixture diverged at line {first_diff + 1}:\n"
            f"  produced: {produced_lines[first_diff] if first_diff < len(produced_lines) else '<missing>'}\n"
            f"  golden:   {golden_lines[first_diff] if first_diff < len(golden_lines) else '<missing>'}"
        )


def test_golden_record_carries_the_expected_governed_properties():
    """Asserted against the **committed file**, independently of any fresh seal, so the committed
    artifact stands on its own for a reviewer who runs nothing else."""
    record = json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))
```
**Two things to carry over exactly:**
1. **Produce fresh, compare byte-for-byte, report the first diverging line** — not a bare
   `assert produced == golden`.
2. **A second, independent test against the committed file directly** ("independently of any fresh
   seal") so a reviewer who runs nothing else still has a self-standing artifact.

**What Phase 5's golden file holds, per D5-15 (different content, same shape):** the 75-code
→ covering-test correspondence (or `"UNCOVERED"`), the three sweep exclusions with their reasons,
and the derived file surfaces (D5-07's AA4 glob file count). **Volatile counts (suite pass count,
ruff version, blocked-run result, sweep's total scanned-path count) stay in plan SUMMARYs, never in
the golden file** — that is what keeps a Wave 2D-only commit from breaking this byte comparison.

---

### `tests/test_aa4_suite_checkpoint_record.py` — D5-13's copy, Phase-5-scoped

**Analog:** `tests/test_aa4_run_orchestration_checkpoint_record.py` (copy this file's structure
exactly — this is D5-13's explicit instruction, "copy it, do not widen it").

**The whole file was read this session (340 lines).** The load-bearing constants to re-point
(`tests/test_aa4_run_orchestration_checkpoint_record.py:43-55`):
```python
REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration"

CHECKPOINT_TASK_MARKER = "checkpoint:human-verify"
RULING_HEADING = "## Checkpoint — Phase 4 scope (blocking human ruling on two new capabilities)"
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"

_APPROVAL_ASSERTION_WORDS: tuple[str, ...] = ("approved", "ruling given", "developer confirmed")
```
**For Phase 5:** `PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "05-fixture-test-suite-static-verification"`
and `RULING_HEADING` re-worded for D5-13's own heading (the vocabulary-completeness question, not
Phase 4's scope question). `VERBATIM_MARKER`/`NOT_PERFORMED_MARKER`/`PARTIAL_MARKER` are unchanged
literals — this is the shared vocabulary the plan's checkpoint task and this gate must both use.

**The non-vacuity guard that must not be dropped** (`:58-71`, discovery by directory glob, never
hard-coded to a single plan number):
```python
def _checkpoint_plans() -> list[Path]:
    """Every `*-PLAN.md` under `PHASE_DIR` whose text contains `CHECKPOINT_TASK_MARKER`, sorted.

    Derived from the directory, never hard-coded to a single plan number: a later gap-closure plan
    that adds a second checkpoint must be discovered here automatically, or this file's own
    non-vacuity guarantee (`test_phase_contains_at_least_one_checkpoint_plan`) would be the only
    thing standing between a deleted checkpoint and every other test in this module passing on an
    empty iteration.
    """
    return sorted(
        path
        for path in PHASE_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_MARKER in path.read_text(encoding="utf-8")
    )


def test_phase_contains_at_least_one_checkpoint_plan():
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert any(path.name == "04-09-PLAN.md" for path in plans), (
        f"expected 04-09-PLAN.md among the derived checkpoint plans, found: "
        f"{[p.name for p in plans]}"
    )
```
For Phase 5, the second assertion's hard-coded plan name (`"04-09-PLAN.md"`) must be re-pointed to
whichever plan number actually carries D5-13's checkpoint task — do not carry the literal
`"04-09-PLAN.md"` forward.

**The CR-06 regression this file fixes and Phase 5 must keep** (`:106-132`, the four-state
classifier) and (`:168-227`, the "no `pytest.skip` inside the loop" structure) — both read in full
this session; copy unmodified except for the docstring's phase number. The critical shape: classify
every plan/SUMMARY pair, collect `unexecuted` into a list rather than skipping immediately, run all
seven non-vacuity controls unconditionally, and only skip (if anything is unexecuted) as the very
last statement:
```python
def test_every_phase_four_checkpoint_summary_is_in_a_permissible_state():
    unexecuted: list[str] = []
    defects: list[str] = []
    for plan_path in _checkpoint_plans():
        summary_path = plan_path.with_name(plan_path.name.replace("-PLAN.md", "-SUMMARY.md"))
        if not summary_path.is_file():
            unexecuted.append(summary_path.name)
            continue
        text = summary_path.read_text(encoding="utf-8")
        if _summary_state(text) == "DEFECT":
            ...
            defects.append(...)
    assert defects == [], (...)

    # Non-vacuity, mandatory: all four states proved against the classifier directly ...
    ruled_text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
    assert _summary_state(ruled_text) == "RULED"
    not_performed_text = f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\nno ruling given\n"
    assert _summary_state(not_performed_text) == "NOT PERFORMED"
    # ... (partial + 4 DEFECT controls, all present in the analog, copy all seven)

    if unexecuted:
        pytest.skip(f"unexecuted checkpoint plan(s), no SUMMARY yet: {unexecuted}")
```
**Also read this session, per the brief: `tests/test_aa4_real_evidence_checkpoint_record.py`'s
module docstring (D3-29's original, lines 1-27)** — it is the fabrication/rebuild history in prose:
Phase 1's agent auto-approved a blocking checkpoint and fabricated a verbatim "APPROVED" ruling
(`01-06-SUMMARY.md:106-141`, struck in `055f37e936`); Phase 2 rebuilt the gate structurally
(`02-06-PLAN.md:277,501`); Phase 3 (D3-29) made the check continuous and added the fourth `"DEFECT"`
state. Phase 4's version (the one to copy) adds the CR-06 loop-skip fix on top — copy Phase 4's
version, not Phase 3's, since Phase 4's is the more-corrected sibling.

---

### File-surface derivation (fold into the Phase 5 file that owns `PHASE_FILES_OWNED`, if one exists)

**Analog:** `tests/test_aa4_run_orchestration_purity.py:72-200` (name markers + fixture-directory
membership, the most complete of the three).

**The exact derivation loop to copy the shape of** (`tests/test_aa4_run_orchestration_purity.py:163-199`):
```python
def test_phase_four_file_surface_is_derived_from_the_tree():
    discovered: set[str] = set()
    for directory in _PHASE_FOUR_SEARCH_DIRS:
        search_root = REPO_ROOT / directory
        if not search_root.is_dir():
            continue
        for path in sorted(search_root.rglob("*")):
            if not path.is_file() or path.suffix not in _PHASE_FOUR_SOURCE_SUFFIXES:
                continue
            if any(part in _IGNORED_DIRS for part in path.parts):
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            marker_match = any(marker in path.name for marker in _PHASE_FOUR_NAME_MARKERS)
            fixture_dir_member = any(
                entry.startswith(prefix) for prefix in _PHASE_FOUR_FIXTURE_DIRS
            )
            if marker_match or fixture_dir_member:
                discovered.add(entry)

    assert discovered, "phase 4 file surface derivation found nothing -- vacuous derivation"
    assert discovered == set(PHASE_FOUR_FILES_OWNED), (
        "phase 4 file surface disagrees with the tree -- "
        f"missing from enumeration: {sorted(discovered - set(PHASE_FOUR_FILES_OWNED))}; "
        f"enumerated but absent from tree: {sorted(set(PHASE_FOUR_FILES_OWNED) - discovered)}"
    )
```
Note `_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})`
(`:121`) — **`.pytest-temp` must be in this set or `--basetemp=.pytest-temp` (which puts `tmp_path`
inside the repository) pollutes the derivation, exactly as it once bit Phase 2** (comment at `:118-120`
cites `tests/test_aa4_live_runtime_purity.py:265` as the origin of this lesson).

**D5-16's naming constraint applies directly here — see § Shared Patterns "Name-marker collision
table" below** before choosing `_PHASE_FIVE_NAME_MARKERS`.

---

### `src/hayes_verify/aa4_real_evidence.py` — the one `src/` edit (D5-05)

**Analog:** itself. Read the six-clause ladder in full (`src/hayes_verify/aa4_real_evidence.py:270-291`):
```python
def _is_calendar_valid_instant(digits: str) -> bool:
    """`digits` is the fourteen-character YYYYMMDDHHMMSS run `_date_time_digits` extracts, already
    proven all-digit by the caller. True only if every group is a real calendar/time value."""
    year = int(digits[0:4])
    month = int(digits[4:6])
    day = int(digits[6:8])
    hour = int(digits[8:10])
    minute = int(digits[10:12])
    second = int(digits[12:14])
    if year < 1:
        return False
    if not 1 <= month <= 12:
        return False
    if not 1 <= day <= _days_in_month(year, month):
        return False
    if not 0 <= hour <= 23:
        return False
    if not 0 <= minute <= 59:
        return False
    if not 0 <= second <= 59:          # <- line 289, the SIM103 site
        return False
    return True
```
`ruff` flags line 289 specifically (`SIM103 Return the condition '0 <= second <= 59' directly`,
confirmed this session at the exact cited line). D5-05's edit is to add a scoped `# noqa: SIM103`
on that one line, with a comment stating the ladder is deliberately uniform (six independently
readable parallel clauses; collapsing one would leave five that read one way and one that reads
differently) and that it is a security-relevant validity predicate landed in a code-review
remediation commit (`900ecc7b10`). **Do not touch any other line of this function** — this is
D5-04's one documented exception to "no prior-phase test/source file is modified," and it is
scoped to exactly this line, not the surrounding function. Confirm before committing that
`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` (D3-28's existing pin) still
exits 0 — it does not cover `aa4_real_evidence.py`, so this edit does not break it (confirmed this
session).

## Shared Patterns

### Derivation-over-enumeration + non-vacuity control
**Source:** all three purity gates (`tests/test_aa4_live_runtime_purity.py:277-305`,
`tests/test_aa4_real_evidence_purity.py:168-219`, `tests/test_aa4_run_orchestration_purity.py:149-199`)
**Apply to:** every one of Phase 5's four gates. Each must derive its expected/scanned set from the
tree or the module object at run time, assert the derivation is non-empty, and compare by set
equality — never a hand-written list asserted against itself (T-2-43, named explicitly in
CLAUDE.md's rule and RESEARCH.md's Anti-Patterns section).

### `assert_pure`/`import_closure` — import, never reimplement
**Source:** `tests/test_aa4_launcher_purity.py:104-151`
**Apply to:** any Phase 5 file that needs an import-closure or purity check (the D5-08 import
confinement half). Import by name (`from test_aa4_launcher_purity import assert_pure,
import_closure, ALLOWED_IMPORTS`) and pin the identity as every prior phase does
(`tests/test_aa4_live_runtime_purity.py:51-59`, reproduced above under the coverage-gate section).

### Two-permissible-SUMMARY-states checkpoint structure
**Source:** `tests/test_aa4_run_orchestration_checkpoint_record.py` (whole file, copied verbatim
per D5-13)
**Apply to:** `tests/test_aa4_suite_checkpoint_record.py` only. Also apply the plan-frontmatter half
of this pattern (`autonomous: false`, numbered prohibitions on agent-authored rulings in the
`<action>`) from `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:277,501` —
not read directly this session (RESEARCH.md's canonical-refs list it; the planner should read it
directly when writing the checkpoint task, since it is a `.planning/` document, not source code).

### Name-marker collision table (D5-16) — verbatim, re-verify at plan time
**Source:** `tests/test_aa4_live_runtime_purity.py:252-258`, `tests/test_aa4_real_evidence_purity.py:106-112`,
`tests/test_aa4_run_orchestration_purity.py:107-115`
**Apply to:** every filename and every fixture-directory choice Phase 5 makes, before a single file
is created.

**The eleven confirmed name markers, by owning gate:**

| Phase | Gate file | Name markers |
|---|---|---|
| 2 | `tests/test_aa4_live_runtime_purity.py:252-257` | `aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result` |
| 3 | `tests/test_aa4_real_evidence_purity.py:106-111` | `aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization` |
| 4 | `tests/test_aa4_run_orchestration_purity.py:107-111` | `aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record` |

**The two fixture-directory prefixes Phase 4's gate additionally pulls files into, independent of
name marker** (`tests/test_aa4_run_orchestration_purity.py:112-115`):
```python
_PHASE_FOUR_FIXTURE_DIRS: tuple[str, ...] = (
    "tests/fixtures/aa4_run_orchestration/",
    "tests/fixtures/aa4_runs/",
)
```
A Phase 5 fixture placed under either of these two directories is pulled into Phase 4's derived
surface and its set-equality assertion (`tests/test_aa4_run_orchestration_purity.py:182`) even if
its filename carries none of the three Phase-4 name markers. **Avoid both prefixes as well as all
eleven name markers.**

**Proposed Phase 5 filenames, checked against all eleven markers and both fixture-dir prefixes**
(re-verify by direct substring inspection before creating any file — this table is not a
substitute for that check):

| Proposed name | Collision? |
|---|---|
| `tests/aa4_suite_netblock.py` | none |
| `tests/test_aa4_suite_coverage.py` | none |
| `tests/test_aa4_suite_offline.py` | none |
| `tests/test_aa4_suite_credential_sweep.py` | none |
| `tests/test_aa4_suite_structural_map.py` | none |
| `tests/test_aa4_suite_checkpoint_record.py` | none |
| `tests/fixtures/aa4_suite_governance_map.json` (if a fixture directory is used) | none — different directory name from either Phase-4 prefix |

The set-equality assertion line each candidate name must not trip
(`tests/test_aa4_run_orchestration_purity.py:182`) was the exact line a probe filename
(`tests/test_aa4_run_orchestration_PROBE_DELETE_ME.py`) tripped during context-gathering — confirmed
by direct experiment, not assumed. Re-run an equivalent probe-and-revert (never leaving the probe
committed) if there is any doubt about a candidate name before committing to it.

### `# noqa` scoped-suppression convention
**Source:** none pre-existing in this codebase for `ruff` specifically (searched: no `# noqa`
comment currently exists under `src/hayes_verify/`) — this is D5-05's own new convention. Use
Python's standard `# noqa: SIM103` form, scoped to the single flagged line, with a trailing prose
comment stating the rationale (see the `src/` edit section above for the exact content to state).

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `tests/aa4_suite_netblock.py` | pytest plugin (`-p`-loaded) | event-driven (patches `socket` at import time, in-process) | No prior phase has built a runtime monkeypatch-at-import pytest plugin; `tests/` has zero `conftest.py` and zero `__init__.py` files anywhere (confirmed absent), and this is the first `-p`-loaded module in the tree. RESEARCH.md verified the mechanics empirically (§ Pattern 2) rather than finding an in-tree analog: patch the *methods* (`socket.socket.connect`, `connect_ex`) and the *module-level functions* (`socket.create_connection`, `socket.getaddrinfo`), never reassign `socket.socket` itself; load via `-p tests.aa4_suite_netblock` (dotted namespace-package form, confirmed to resolve under pytest's prepend mode with no `PYTHONPATH` juggling). **The conventions this module must still follow, all confirmed elsewhere in this tree:** no `conftest.py`, no `tests/__init__.py` (both absent everywhere, and pytest prepend-mode resolution for the cross-file `assert_pure` import is load-bearing on this staying true); the module must sit inside D5-07's derived AA4 lint glob (`tests/test_aa4_*.py` does not match a bare `tests/aa4_suite_netblock.py` — confirm the glob RESEARCH.md proposes, `src/hayes_verify/aa4_*.py` + `tests/test_aa4_*.py` + `tests/fixtures/aa4_*/**/*.py`, actually reaches a non-`test_`-prefixed file, or name it `tests/test_aa4_suite_netblock_plugin.py`-style if it must be linted and the glob doesn't reach it as written); a small always-running unit test proving the block fires lives in a *separate* `test_*` file (`tests/test_aa4_suite_offline.py`), since the plugin module itself is not collected as a test module unless it also matches a `test_*` pattern. |

## Metadata

**Analog search scope:** `tests/test_aa4_launcher_purity.py`, `tests/test_aa4_live_runtime_purity.py`,
`tests/test_aa4_real_evidence_purity.py`, `tests/test_aa4_run_orchestration_purity.py`,
`tests/test_aa4_run_orchestration_checkpoint_record.py`,
`tests/test_aa4_real_evidence_checkpoint_record.py` (docstring only), `tests/test_aa4_real_evidence.py`
(targeted ranges: 120-149, 293-320, 905-949), `tests/test_aa4_run_orchestration.py` (targeted ranges:
460-505, 678-698), `src/hayes_verify/aa4_real_evidence.py` (targeted range: 255-299).
**Files scanned (read, in whole or targeted ranges):** 10
**Pattern extraction date:** 2026-08-30, HEAD `586dd3d6` (`git status --porcelain` = 255 entries)
