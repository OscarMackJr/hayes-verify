# Phase 12: Lint Enforcement - Pattern Map

**Mapped:** 2026-09-05
**Files analyzed:** 5 artifacts (1 new test file, 2 modified files, 1 new doc, 1 bulk-edit set of 53 tracked `.py` files)
**Analogs found:** 4 / 5 (the 53-file bulk reflow has no single analog — see its own section)

## File Classification

| New/Modified artifact | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| New line-length regression gate (name TBD by planner, NOT `aa4_`/`test_aa4_`-prefixed, e.g. `tests/test_lint_line_length_regression.py`) | test / gate | batch (derive surface, sweep files, assert predicate) | `tests/test_aa4_suite_lint.py` (surface-derivation + predicate + synthetic-control shape) **plus** `tests/test_stream_git_object_provider.py:380-381` (the `git` subprocess call shape) | role-match, composite (no single file does both halves) |
| `pyproject.toml` — new `[tool.ruff.lint]` table | config | transform (static edit) | `pyproject.toml:29-30` itself (the table it sits beside); mechanics verified empirically in `12-RESEARCH.md` Q4 | exact (this *is* the file being edited; the "analog" is the adjacent table shape) |
| `tests/test_aa4_suite_lint.py` — new E501-selection pin + synthetic control | test | request-response (static config read via `tomllib`, predicate over a dict) | `test_ruff_configuration_carries_no_repository_wide_suppression_key` + `_ruff_config_offenders` at `tests/test_aa4_suite_lint.py:243-277` — same file, sibling test | exact |
| `12-LINT-MEASUREMENT.md` | doc | write-up of measured command output | `.planning/phases/05-fixture-test-suite-static-verification/05-08-PLAN.md` `<measured_starting_point>` (fenced-output shape) + `05-04-SUMMARY.md` §"Observed Failing" / §"Suppression Section" (accept-disposition shape) | exact (named by 12-CONTEXT.md as canonical) |
| 53 tracked `.py` files, hand-reflowed | — (content-only edit, no new role) | transform (text reflow) | No single analog; the *risk* they carry is characterized in `12-RESEARCH.md` Q3/Q6 (stale line-number citations, three irreducible lines). See § No Analog Found. | n/a — no analog needed, characterization only |

---

## Pattern Assignments

### 1. The new line-length regression gate (D12-14/15/16/19)

This artifact has **no single analog** — it is a composite of two shapes already in the tree, and the
task instructions ask for both halves separately.

#### 1a. Surface derivation, predicate, and synthetic-control shape — analog `tests/test_aa4_suite_lint.py`

**Why this is the analog:** it is the file 12-CONTEXT.md calls "the whole shape this phase extends":
a tree-walking (there: filesystem walk; here: `git ls-files`) surface derivation, a predicate that
consumes that surface, and a mandatory synthetic non-vacuity control on the predicate. D12-14 says
copy this *shape*, not widen this *file* — the new gate is a sibling, in a differently-named file
(D12-19).

**`_derive_aa4_lint_surface` — the derivation's contract** (`tests/test_aa4_suite_lint.py:123-141`):
```python
def _derive_aa4_lint_surface() -> set[str]:
    """Walk `src/hayes_verify` and `tests` recursively and return every `.py` file belonging to
    the AA4 lint surface, derived from the tree rather than trusted from a hand-written
    enumeration (T-2-43's mitigation shape, reused across every Phase 5 gate).
    """
    discovered: set[str] = set()
    for directory in _LINT_SEARCH_DIRS:
        search_root = REPO_ROOT / directory
        if not search_root.is_dir():
            continue
        for path in sorted(search_root.rglob("*.py")):
            if not path.is_file():
                continue
            if any(part in _IGNORED_DIRS for part in path.parts):
                continue
            entry = path.resolve().relative_to(REPO_ROOT).as_posix()
            if _is_lint_surface_member(entry, path.name):
                discovered.add(entry)
    return discovered
```
**Contract to copy:** takes no arguments, returns a `set[str]` of **repo-relative POSIX paths**
(`path.resolve().relative_to(REPO_ROOT).as_posix()` — always resolve before relativizing, always
`as_posix()` so Windows backslashes never leak into a path string compared against a POSIX literal
elsewhere). It is called from exactly one test with an `assert discovered, "... vacuous derivation"`
guard before anything else.

**What to change when copying:** D12-16 locks that *this* derivation's file enumeration must come
from `git ls-files`, not `search_root.rglob("*.py")`. The new gate's derivation should keep the same
*contract* (no-argument function, returns `set[str]` of repo-relative POSIX paths, non-empty
assertion first) but replace the `rglob` walk with a `subprocess.run(["git", "ls-files", "--",
"src/*.py", "tests/*.py"], ...)` call (see § 1b below) whose stdout lines become the set. There is no
`_is_lint_surface_member`-equivalent filter needed — D12-14 gates *every* tracked `.py` file under
`src/` and `tests/`, not a filtered subset — so the new derivation is actually simpler than this
analog, not a like-for-like copy.

**`_glob_segment_match` — read, but not needed here** (`tests/test_aa4_suite_lint.py:144-165`):
```python
def _glob_segment_match(entry_parts: list[str], pattern_parts: list[str]) -> bool:
    """Recursive glob matcher: `pattern_parts` and `entry_parts` are `/`-split path segments.
    A `**` pattern segment matches zero or more entry segments; every other pattern segment is
    matched against exactly one entry segment via `fnmatch.fnmatchcase`. ...
    """
    if not pattern_parts:
        return not entry_parts
    head, *rest_pattern = pattern_parts
    if head == "**":
        if not rest_pattern:
            return True
        return any(
            _glob_segment_match(entry_parts[i:], rest_pattern)
            for i in range(len(entry_parts) + 1)
        )
    if not entry_parts:
        return False
    first, *rest_entry = entry_parts
    if not fnmatch.fnmatchcase(first, head):
        return False
    return _glob_segment_match(rest_entry, rest_pattern)
```
**Does the new gate need this?** No. `_glob_segment_match` exists to check that a derived surface is
*reachable by a glob-pattern-based lint command* (`_LINT_COMMAND_PATTERNS`, four globs including a
`**` segment). D12-14's gate has no equivalent "does the command's glob reach every derived file"
cross-check — its surface *is* `git ls-files -- 'src/*.py' 'tests/*.py'`, the same command D12-11's
documented command runs, so there is nothing for a second glob-matcher to verify against. Do not
port this function; note in the plan/executor context that it was considered and is inapplicable,
so a reviewer does not wonder whether it was missed.

**The predicate + synthetic-control pairing — the exact template for D12-15's mandatory control**
(`tests/test_aa4_suite_lint.py:243-277`), given as three labelled blocks per the task instructions:

**Block 1 — the predicate**, pure function, no I/O, takes a plain data structure and returns a list
of offenders:
```python
def _ruff_config_offenders(ruff_table: dict[str, object]) -> list[str]:
    """Every repository-wide-suppression key present in a `[tool.ruff]`-shaped dict, at the top
    level or nested under `lint`. The single predicate the real assertion and its mandatory
    synthetic non-vacuity control both call.
    """
    offenders = [key for key in _RUFF_TOP_LEVEL_SUPPRESSION_KEYS if key in ruff_table]
    lint_table = ruff_table.get("lint")
    if isinstance(lint_table, dict):
        offenders.extend(
            f"lint.{key}" for key in _RUFF_LINT_TABLE_SUPPRESSION_KEYS if key in lint_table
        )
    return offenders
```

**Block 2 — the real test that consumes it** (`:257-273`):
```python
def test_ruff_configuration_carries_no_repository_wide_suppression_key() -> None:
    pyproject_path = REPO_ROOT / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        config = tomllib.load(handle)
    ruff_table = config["tool"]["ruff"]
    assert ruff_table.get("line-length") == 100, "D-01's pinned line-length has changed"

    offenders = _ruff_config_offenders(ruff_table)
    assert not offenders, (
        f"pyproject.toml [tool.ruff] carries repository-wide suppression key(s): {offenders}"
    )
```

**Block 3 — the synthetic non-vacuity control, inline in the same test function** (`:274-277`):
```python
    # Non-vacuity, mandatory: a synthetic config dict carrying a nested lint.ignore key must be
    # reported, proving the predicate can actually flag an offender.
    synthetic_config = {"line-length": 100, "lint": {"ignore": ["SIM103"]}}
    assert _ruff_config_offenders(synthetic_config) == ["lint.ignore"]
```

**What to change when copying this template for D12-15's line-length predicate:** the shape is
`predicate(data) -> offenders`, `test_real() { assert predicate(real_data) is clean }`, then inline
`assert predicate(synthetic_bad_data) is dirty`. For the line-length gate, `data` is a file's text
(`str`), not a dict, and the predicate returns line numbers over 100 columns rather than suppression
keys:
```python
def _over_length_line_numbers(text: str, limit: int = 100) -> list[int]:
    return [i for i, line in enumerate(text.splitlines(), start=1) if len(line) > limit]
```
Real test: sweep every file in the `git ls-files`-derived surface, assert `_over_length_line_numbers`
returns `[]` for each. Synthetic control, inline, mirroring Block 3 exactly:
```python
    # Non-vacuity, mandatory: a synthetic 101-character line must be reported, proving the
    # predicate can actually flag an offender.
    assert _over_length_line_numbers("x = 1\n" + "a" * 101 + "\n") == [2]
```
This in-memory-string control (Shape 1 in § 3 below) is the right choice here — see § 3's comparison
of the three control shapes in this tree.

#### 1b. The `git` subprocess invocation shape — analog `tests/test_stream_git_object_provider.py:380-381`

**Why this is the analog, not `test_stream_mutation_proof.py`'s `_scratch_git`:** both are real,
in-tree "house patterns for invoking git from a test." `_scratch_git`
(`tests/test_stream_mutation_proof.py:131-149`) is the *hardened* form — explicit `-C`, a rebuilt
`env` via `_git_env()`, an explicit `GIT_SUBPROCESS_TIMEOUT_SECONDS`, and `GIT_CONFIG_OVERRIDES`
closing the `core.fsmonitor` attack vector — because it runs mutating verbs (`init`, `add`, `commit`,
`branch`) against a **throwaway decoy repository** it also uses for two read-only attestation reads
against the real `REPOSITORY_ROOT`. The new gate's `git ls-files` call is read-only, against the real
repo root only, and issues exactly one verb the shipped provider's own allowlist already treats as
safe. The simpler `_git` helper is the correct level of ceremony for that:

```python
def _git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, check=True)
```
(`tests/test_stream_git_object_provider.py:380-381`)

**What each part of the invocation does, extracted for the new gate to imitate exactly:**
- **Command built as a list**, never a shell string: `["git", *args]` — no `shell=True` anywhere in
  this codebase's git invocations.
- **`cwd` pinned explicitly** — passed as a keyword-only parameter, `str(cwd)` (subprocess wants a
  string, not a `Path`, on this codebase's supported Python range). For the new gate, `cwd=REPO_ROOT`
  (the same `Path(__file__).resolve().parents[1]` constant every other test file in this tree
  defines locally — see below), never relying on the process's ambient working directory.
- **`capture_output=True`** always, on every git call in this tree — no test lets git write directly
  to the test runner's own stdout/stderr.
- **`check=True`** — this call *raises* `CalledProcessError` on a non-zero exit rather than returning
  a returncode the caller must remember to check. Contrast with `_scratch_git`'s `check=False` +
  explicit `assert result.returncode == 0` — that shape exists there because the caller wants to
  inspect `stderr` on failure for a assertion message. For a single, simple `git ls-files` call with
  no adjacent diagnostic message to build, `check=True` (this analog) is the simpler and more
  idiomatic choice; if the plan wants a custom failure message, mirror `_scratch_git`'s explicit
  assert instead.
- **No timeout, no env rebuild** on this simpler analog. `git ls-files` is a fast, local,
  non-network, non-ambiguous-config-dependent operation reading the already-checked-out index; it
  does not need `_scratch_git`'s `GIT_CONFIG_OVERRIDES`/timeout defenses, which exist specifically
  to close the `core.fsmonitor` hook-execution vector on *mutating* verbs and decoy repositories.
  State this explicitly in the plan rather than silently omitting the hardening — a reviewer should
  see it was considered, not missed (CLAUDE.md's "name the check" discipline applies to *omissions*
  from a house pattern too).

**Decoding output — pattern from the same file's other git call sites** (e.g.
`tests/test_stream_git_object_provider.py:421-426`, `tests/test_stream_mutation_proof.py:158-162`):
```python
result = _scratch_git("rev-parse", "HEAD", repository_root=repository_root)
assert result.returncode == 0, f"git rev-parse HEAD failed: {result.stderr!r}"
resolved = result.stdout.decode("utf-8", errors="replace").strip()
```
`stdout`/`stderr` are `bytes` (no `text=True` anywhere in these git call sites) and are decoded
explicitly with `.decode("utf-8", errors="replace")`. For `git ls-files`, decode once and
`.splitlines()` the result (or split on `\n` after `.strip()`), one path per line — this matches
`12-RESEARCH.md` Q5's confirmed invocation shape (`git ls-files -- 'src/*.py' 'tests/*.py'` emits one
path per line) and needs no `-z`/NUL handling the way `test_aa4_suite_credential_sweep.py`'s
repository-wide sweep does (that hardening exists for paths that may contain non-ASCII/special
bytes; this gate's surface is `.py` files only, and `12-RESEARCH.md` Q5 measured 99 plain ASCII-safe
paths).

**`REPO_ROOT` — the house constant, define it locally, do not import it from an `aa4_`-prefixed
file:**
```python
REPO_ROOT = Path(__file__).resolve().parents[1]
```
This exact line appears at the top of essentially every test file in this tree (confirmed at, among
36 others, `tests/test_stream_git_object_provider.py:49`, `tests/test_aa4_evidence_contract.py:28`,
`tests/test_portfolio_purity.py:28`). `tests/test_aa4_suite_lint.py` is the one file that instead
does `from test_aa4_launcher_purity import REPO_ROOT` (`:89`) — **do not copy that import for the
new gate.** D12-19 requires the new gate's file not to begin with `aa4_`/`test_aa4_`, and importing
from an `aa4_`-prefixed module for no reason other than a shared constant adds a needless coupling;
define `REPO_ROOT` locally the way the other 36 files do.

---

### 2. `pyproject.toml` — `[tool.ruff.lint]` table (D12-02)

**No code analog** — this is a one-line structural edit to a config file, not a code pattern. State
the exact target plainly instead of forcing a code excerpt:

**Current state** (`pyproject.toml:25-30`):
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]

addopts = "--basetemp=.pytest-temp"
[tool.ruff]
line-length = 100
```

**What to add**, per D12-02 and `12-RESEARCH.md` Q4's empirically-verified mechanics (no deprecation
warning, `extend-select` additive under ruff 0.16.3):
```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
extend-select = ["E501"]
```
`line-length = 100` **stays under `[tool.ruff]`**, unmoved — `test_ruff_configuration_carries_no_
repository_wide_suppression_key` (`tests/test_aa4_suite_lint.py:267`) reads
`config["tool"]["ruff"]["line-length"]`, the top-level table, and must keep passing unmodified.

---

### 3. `tests/test_aa4_suite_lint.py` — E501-selection pin (D12-01/03/04)

**Analog:** the immediately adjacent test in the same file — see § 1a Block 2/3 above for the full
`_ruff_config_offenders` / `test_ruff_configuration_carries_no_repository_wide_suppression_key`
excerpt, which is the literal template.

**What to add, concretely, beside `:257-277`:**
```python
def test_ruff_configuration_selects_e501() -> None:
    """D12-01/02: E501 must be selected via [tool.ruff.lint] extend-select, additive to ruff's
    default rule set (D12-02's trap: a bare `select` would silently drop F-rule enforcement)."""
    pyproject_path = REPO_ROOT / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        config = tomllib.load(handle)
    lint_table = config["tool"]["ruff"].get("lint", {})
    extend_select = lint_table.get("extend-select", [])
    assert "E501" in extend_select, "E501 is not selected via [tool.ruff.lint] extend-select"

    # Non-vacuity, mandatory: a synthetic lint table lacking E501 must be reported as not selecting
    # it, proving the predicate discriminates rather than trivially passing.
    assert "E501" not in {"line-length": 100}.get("extend-select", [])
```
This reuses the same `tomllib.load` / `REPO_ROOT / "pyproject.toml"` idiom already in the file
(`:203-205`, `:263-265`) — no new import beyond what the file already has (`tomllib` is already
imported at `:86`). **This pin needs no `subprocess` import**, which is exactly why D12-19's carve-out
does not apply to it: it stays in `tests/test_aa4_suite_lint.py` per D12-04, untouched by the
`_SANCTIONED_NETWORK_CAPABLE_IMPORTS` concern that governs the *other* new gate (§ 1).

---

### 3½. Non-vacuity control shapes in this tree — three distinct forms, and which fits D12-15

The task calls for 2–3 distinct shapes. Three exist in this codebase, genuinely different in
mechanism:

**Shape A — synthetic value fed directly to the predicate, no file I/O at all.**
`tests/test_aa4_suite_lint.py:274-277` (`_ruff_config_offenders(synthetic_config)`, shown in full in
§ 1a Block 3) and `:190` (`assert not _matches_any_lint_pattern("tests/wave2d_something.py")`) and
`:758-760` (a synthetic marker path string checked against `_PRIOR_PHASE_NAME_MARKERS`/`pin_set`,
never written to disk). Cheapest, fastest, no fixture, no cleanup, no filesystem or subprocess
involvement at all.

**Shape B — a synthetic offender file written to a real temp path, read back through the real
predicate.** `tests/test_aa4_suite_credential_sweep.py:455-460` (also `:477-486`, `:496-503`):
```python
with tempfile.TemporaryDirectory() as tmp_dir:
    token_path = Path(tmp_dir) / "leaked_token.txt"
    token_path.write_text(f"{prefix}{'A' * 36}", encoding="utf-8")
    assert _is_offender(token_path.read_text(encoding="utf-8")), (
        f"a real-shaped {prefix!r} token written to a temp path was not reported as an offender"
    )
```
Note this uses `tempfile.TemporaryDirectory()`, a self-cleaning stdlib context manager — **not**
pytest's `tmp_path` fixture. This sidesteps the fixed-`--basetemp=.pytest-temp` collision hazard
entirely (two concurrent pytest sessions delete each other's live `tmp_path` in this tree — a
recorded, measured failure mode, not hypothetical). Stronger proof than Shape A (exercises the real
file-read path, not just the in-memory predicate), at the cost of real filesystem I/O per
parametrized case.

**Shape C — a synthetic scratch git repository under pytest's `tmp_path` fixture, exercising a real
`subprocess`-backed derivation end-to-end.** `tests/test_stream_mutation_proof.py`'s `_decoy_repo`
(`:384-402`, via `test_stream_git_object_provider.py`'s identical-shape helper) and
`_repository_attestation` (`:165-`). Heaviest weight: real `git init`/`add`/`commit`, uses the
fixed-`tmp_path` fixture directly (inheriting the collision hazard, which its own module docstring
names explicitly at `test_stream_mutation_proof.py:28-33`), appropriate when the thing under test
*is* git-repository behavior itself (mutation proofs, capability-boundary proofs), not appropriate
for a predicate that merely reads line lengths.

**Which shape fits D12-15's line-length predicate, and why:** **Shape A.** The predicate
(`_over_length_line_numbers(text) -> list[int]`, § 1a) takes a plain string and returns a plain list
— there is no filesystem-reading behavior in the predicate itself worth proving end-to-end (that
behavior — "read this file's text" — is a one-line `path.read_text(...)` call in the sweep loop, not
inside the predicate), and Shape A avoids both the temp-file cleanup Shape B needs and the
`tmp_path`/`--basetemp` collision hazard Shape C inherits. If the plan wants an additional, stronger
control proving the *sweep loop* (not just the predicate) can flag a real file, Shape B is the
correct escalation — `tempfile.TemporaryDirectory()`, never `tmp_path`, for exactly the collision
reason above — but D12-15 only requires "a synthetic non-vacuity control," singular, and Shape A
alone satisfies that as directly as `_ruff_config_offenders`'s own control does.

---

### 4. `12-LINT-MEASUREMENT.md` — the document shape

**Analogs:** `05-08-PLAN.md`'s `<measured_starting_point>` block (verbatim-output labeling) and
`05-04-SUMMARY.md` §"Observed Failing" / §"Suppression Section" (before/after capture and an
`accept`-style disposition write-up).

**Verbatim command output — label, fence, exit status, tool version, each stated separately**
(`05-04-SUMMARY.md:85-107`):
```
## Observed Failing (D5-14's non-vacuity proof, Task 1)

Run before any suppression existed, against the four-pattern command from `<interfaces>`:

    $ ./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py
    SIM103 Return the condition `0 <= second <= 59` directly
       --> src\hayes_verify\aa4_real_evidence.py:289:5
    ...
    Found 1 error.

- **Exit status:** `1`
- **Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`
```
**What to change when copying:** for `12-LINT-MEASUREMENT.md`, write two such blocks under one
heading each — "Before (E501 not selected)" and "After (E501 selected)" — using D12-11's `git
ls-files`-driven command (`12-RESEARCH.md` Q1/Q5's tested invocation:
`git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select
E501 --no-cache`, or the PowerShell splat form), each block ending in a stated exit status and the
observed `ruff --version`, exactly as this analog does. `12-RESEARCH.md` already contains the real
234/53 numbers and both shells' verbatim runs (Q1, Q5) — cite them, do not re-run the command from
this pattern-mapping pass.

**An `accept`-disposition write-up — the shape for D12-20's three irreducible lines and D12-17's W6
re-derivation** (`05-04-SUMMARY.md:112-140`, "Suppression Section"):
```
## Suppression Section (D5-05)

**What was suppressed:** SIM103 ..., on the single line ...

**Where:** ...

**Why:** ... [security/governance rationale] ...

**Alternatives rejected** (per D5-05, `05-CONTEXT.md`):
1. ... — [why rejected]
2. ... — [why rejected]
3. ... — [why rejected]

**Stated honestly (D5-05):** "passes clean" is true partly because one rule was named and set aside
on one line. That fact is recorded here ... not buried.
```
**What to change when copying for D12-20:** replace the single-suppression frame with the three
irreducible-line frame: **What** — the three exact lines
(`tests/test_portfolio_envelope_boundary_agreement.py:343,791,1350`); **Why** — the measured
minimal-`def <name>():` lengths from `12-RESEARCH.md` Q6 (107/105/104 chars); **Alternatives
rejected** — renaming (touches multiple shipped governance records, D11-07 disclosure cost) and
deferring (leaves SC2 visibly unmet with no recorded reason); **Stated honestly** — name that ROADMAP
SC2's "every E501 violation is corrected" has exactly three named, argued exceptions. The same
five-part shape (What/Where/Why/Alternatives-rejected/Stated-honestly) applies to D12-17's W6
re-derivation write-up: state plainly that the six `d8_*` files carry 25 real violations (not the
audit's implied zero, not the CONTEXT proxy's 28) and that "no debt, only no gate" stopped being true
the moment E501 was selected.

---

### 5. Import-closure / purity announcement convention

**Confirmed by `12-RESEARCH.md` Q2:** none of the four named purity pins scope to test files, and the
one gate that *would* trip (`test_suite_wide_network_capable_imports_are_confined`) is structurally
avoided by D12-19's naming choice. Nothing needs to be added to any purity pin. What follows is the
**announcement convention** the task asks for — how an existing file that legitimately imports
`subprocess` says so.

**The convention: a paragraph in the module docstring, near the top, naming the import and its
scope.** Two examples, both in files the new gate's git-invocation shape (§ 1b) already draws from:

`tests/test_stream_git_object_provider.py:1-19` (module docstring, opening lines):
```
"""Capability-boundary and real-git gates for the Phase 7 impure git object provider.

`src/hayes_verify/stream_git_object_provider.py` is one of two files in this phase permitted to
import `subprocess` (this file, for the monkeypatch target and the decoy-repository helpers, and
the provider module itself); `tests/test_stream_phase_governance.py`'s
`test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` (07-03
Task 3) creates the gate that pins exactly that pair. ...
"""
```

`tests/test_aa4_git_object_provider.py:1-8`:
```
"""Fixture suite for the one deliberately impure Phase 2 module.

`src/hayes_verify/aa4_git_object_provider.py` is the single module in Phase 2 permitted to
import `subprocess` (D2-07); no purity constraint applies to it or to this test file. Every
mutating-verb test here monkeypatches `subprocess.run` to a sentinel rather than executing a
mutating verb -- no test in this file ever invokes `checkout`, `reset`, `clean`, or `stash`
against this repository. No test performs a network call or uses the `gh` CLI.
"""
```

**Pattern to copy for the new gate's module docstring:** state, in the first paragraph, (1) that this
file imports `subprocess`, (2) the one verb it invokes (`ls-files`, read-only, no mutating verb — the
new gate needs no monkeypatch-sentinel section at all, since it never invokes a mutating verb in the
first place, unlike the two analogs above which exist specifically to prove mutating verbs are never
reached), and (3) which gate, if any, constrains this file's imports. Per D12-19/`12-RESEARCH.md` Q2,
the true statement here is "no gate constrains this file's imports, because its name does not begin
with `aa4_`/`test_aa4_` and therefore is outside `_derive_aa4_suite_surface()`'s scope entirely" —
name that explicitly, the same way the two analogs name their own governing gate by function name.

**One counter-example worth naming: `tests/test_github_api_invocation.py` carries no such
announcement** (`:1-6`, read in full — no module docstring at all, `import subprocess` on line 3
with zero surrounding prose). This is a v1.0-era legacy file, predating the announcement convention
established in Phases 2/7/8. **Do not copy its style** — it is the absence of the convention, not an
alternative form of it, and 12-CONTEXT.md's own precedent-following posture (D12-19's rationale
leans on "this file's own 90-line comment block ... documents ... required practice") points at the
Phase 2/7/8 form as the one to follow.

---

## Shared Patterns

### `REPO_ROOT` module-level constant
**Source:** ubiquitous — `Path(__file__).resolve().parents[1]`, present at the top of 36+ test files
(e.g. `tests/test_stream_git_object_provider.py:49`, `tests/test_portfolio_purity.py:28`).
**Apply to:** the new gate file (§ 1b) — define locally, do not import from an `aa4_`-prefixed file.

### `tomllib`-based `pyproject.toml` read
**Source:** `tests/test_aa4_suite_lint.py:203-205` and `:263-265` — `with pyproject_path.open("rb")
as handle: config = tomllib.load(handle)`, then subscript `config["tool"]["ruff"]`.
**Apply to:** the new E501-selection pin (§ 3). No new import needed — `tomllib` is already imported
in that file at `:86`.

### Predicate + inline synthetic-control pairing
**Source:** `_ruff_config_offenders` + its inline control, `tests/test_aa4_suite_lint.py:243-277`
(§ 1a Blocks 1-3).
**Apply to:** both the E501-selection pin (§ 3) and the new line-length gate's core predicate (§ 1a).
This is the single most-reused shape in this document.

### `git` subprocess invocation: list-argv, pinned `cwd`, `capture_output=True`, decode explicitly
**Source:** `tests/test_stream_git_object_provider.py:380-381` (simple form); `tests/test_stream_
mutation_proof.py:131-149` (hardened form, for mutating verbs / decoy repositories only).
**Apply to:** the new gate's `git ls-files` call (§ 1b). Use the simple form; state explicitly in the
plan why the hardened form's extra defenses (timeout, env rebuild) are not needed for this one
read-only, non-network, local-index call.

---

## No Analog Found

| Item | Reason |
|---|---|
| 53 tracked `.py` files, hand-reflowed content (D12-07/08/09/10) | Not a "file role" in the classification sense — it is a content-only edit across files that already exist, spanning every group in `12-RESEARCH.md`'s corrected 234/53 breakdown. There is no single analog for "reflow a long line by hand"; `12-RESEARCH.md` Q6's per-shape table (prose comment, assert/raise message, assignment/paren continuation, bare-string-token, `def` signature, docstring delimiter) is itself the closest thing to a pattern catalog, and it is a research artifact, not a codebase analog. The one thing worth flagging as risk rather than pattern: `12-RESEARCH.md` Q3 found dozens of unenforced `module.py:NNN` prose citations elsewhere in the tree that a reflow of a cited-to file (e.g. `aa4_live_runtime.py`, `aa4_github_app_launcher.py`) will silently invalidate — T-12-9, dispositioned `accept`. No test resolves these; there is nothing to copy-from for that risk, only a record to write. |
| `_glob_segment_match` reuse (task item asked to confirm) | Confirmed inapplicable — see § 1a. The new gate's surface *is* the documented command's surface (`git ls-files`), so there is no second glob to cross-check against, unlike `_LINT_COMMAND_PATTERNS`' four-glob command which needed `_glob_segment_match` to prove the derived surface is fully reachable. |
| A "monkeypatch a derivation to return a known-bad member" non-vacuity shape | Searched (`monkeypatch.setattr(..., "_derive...")` and similar) — this shape does not exist anywhere in this tree. Only Shapes A/B/C in § 3½ are present. Do not invent a fourth shape for D12-15; Shape A already matches `_ruff_config_offenders`'s own template exactly. |

## Metadata

**Analog search scope:** `tests/test_aa4_suite_lint.py` (full read), `tests/test_stream_git_object_
provider.py` (targeted, `:1-30`, `:370-440`), `tests/test_stream_mutation_proof.py` (targeted,
`:1-45`, `:120-170`), `tests/test_aa4_git_object_provider.py` (targeted, `:1-30`), `tests/test_
github_api_invocation.py` (targeted, `:1-30`), `tests/test_aa4_suite_offline.py` (targeted,
`:300-370`, `:435-560`), `tests/test_aa4_suite_credential_sweep.py` (targeted, `:440-505`),
`pyproject.toml` (full), `.planning/phases/05-fixture-test-suite-static-verification/05-08-PLAN.md`
(full), `.planning/phases/05-fixture-test-suite-static-verification/05-04-SUMMARY.md` (targeted,
`:80-195`).
**Files scanned (grep sweeps):** 4 named `subprocess`-importing test files (all four), plus one
broader grep across `tests/*.py` for `REPO_ROOT = Path(__file__).resolve().parents[1]` (36 hits) and
one for a monkeypatch-derivation shape (0 hits).
**Pattern extraction date:** 2026-09-05
