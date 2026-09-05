# Phase 12: Lint Enforcement - Research

**Researched:** 2026-09-05
**Domain:** ruff configuration (pycodestyle E501), Python AST-based governance gates, Windows/Git-Bash
process invocation
**Confidence:** HIGH (every number below is a verbatim command output measured this session against
the live tree at `./.venv/Scripts/python.exe` / ruff 0.16.3; no figure is carried forward from
`12-CONTEXT.md` without being independently re-derived)

## Summary

12-CONTEXT.md's own Measured Baseline flagged its 254-line/55-file table as an `awk` proxy for E501,
not E501 itself, and assigned "get the real ruff numbers" as this research pass's first job. That
number is now real: **234 violations across 53 tracked files**, confirmed by running
`ruff check --select E501` against the live config through a `git ls-files`-driven, tracked-files-only
invocation on this exact machine. The 20-line divergence between the proxy and reality is now fully
explained, line by line: 4 lines are `awk`'s own artifact (byte-counting a multi-byte UTF-8 em-dash
inflates a ≤100-codepoint line past the byte threshold) and 16 lines are a genuine pycodestyle/ruff
E501 carve-out — a physical line that reduces, after `.split()`, to one unsplittable token near the
left margin inside a multi-line logical construct (a docstring paragraph or a bracketed multi-line
literal) is exempt, by design, from E501. Two files (`tests/test_stream_anchor_reachability_guard.py`,
`tests/test_stream_identity_authority.py`) that the proxy counted as "in scope" turn out to already be
**fully compliant** under real ruff — every one of their over-length lines was this exact carve-out.

The four import-closure purity files 12-CONTEXT.md named as the open risk for a `subprocess`-importing
test file (`test_portfolio_purity.py`, `test_stream_adapters_purity.py`, `test_aa4_launcher_purity.py`,
`test_aa4_run_orchestration_purity.py`) are **confirmed safe** — every one of their `assert_pure`/
`import_closure` calls is scoped to a *named* `src/hayes_verify/*.py` module, never to a test file, and
several test files (`test_stream_mutation_proof.py`, `test_stream_git_object_provider.py`,
`test_aa4_git_object_provider.py`, `test_github_api_invocation.py`) already import `subprocess` today
with none of the four pins affected. **But there is a different, real gate the CONTEXT did not name
that would fire**: `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
asserts, by hand-maintained-dict equality, that the only files in the derived AA4 suite surface
(filename starts with `aa4_`/`test_aa4_`) importing a network-capable module are the ones listed in
`_SANCTIONED_NETWORK_CAPABLE_IMPORTS`. If D12-15/16's new `git ls-files` subprocess call lands inside a
file matching that naming pattern — including `tests/test_aa4_suite_lint.py`, the file D12-04 already
extends — this gate goes red until the plan adds a matching dict entry, exactly as it has five times
before in this file's own widening history. Naming the new gate file *outside* that pattern sidesteps
the gate entirely; either path is viable, but it is a real decision point the plan must make explicitly.

Reflowing the 53 files carries one confirmed structural risk, not the one CONTEXT flagged. The
structural map (`aa4_suite_structural_map.py`) and coverage analyser derive everything from AST walks,
file-path globs, and a pinned exclusion tuple — never from byte hashes or line numbers — so reflow is
safe there. The one gated line-citation ban (`test_the_envelope_boundary_cross_module_citations_name_a_
symbol_not_a_line`) scopes to exactly five files, none of which currently carry a line-number citation,
so reflow cannot break what that gate checks. But dozens of **unenforced** `module.py:NNN` prose
citations exist throughout the AA4-surface files outside that five-file gate (measured below), and
reflowing any cited-to file shifts its line numbers with nothing to notice the resulting staleness —
an accepted, out-of-scope-to-fully-repair risk that should be recorded, not silently absorbed. Separately,
three specific lines in `tests/test_portfolio_envelope_boundary_agreement.py` are **mathematically
irreducible** by any reflow technique: their bare, zero-parameter `def <name>():` signature already
exceeds 100 characters purely from the test function's own (cited-elsewhere) identifier length. D12-08's
"restructure, never suppress" rule has no path for these three lines short of a rename that would touch
multiple shipped, closed governance records.

**Primary recommendation:** Run the real, tracked-files-only ruff command first (Q1/Q5 below give the
exact working invocation for both shells) and use its 234/53 output — not the proxy's 254/55 — as the
D12-05 before/after evidence and the D12-07 remediation scope. Place D12-15/16's new subprocess-using
gate in a file whose name does **not** start with `aa4_`/`test_aa4_` (e.g. `tests/test_lint_line_length_
regression.py`), which keeps `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` untouched entirely; if the planner
instead prefers keeping all lint-related gates in `test_aa4_suite_lint.py`, add one explicit task widening
that dict, mirroring the file's own five-times-repeated precedent. Disposition the three irreducible
`test_portfolio_envelope_boundary_agreement.py` lines as `accept` in `12-LINT-MEASUREMENT.md` with the
measured rationale below, rather than silently expecting D12-08's restructuring instruction to apply to
lines it structurally cannot reach.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**LINT-01 — proving E501 is live**
- **D12-01**: A static configuration pin plus a written before/after measurement record. Pin = an
  executable test asserting E501 is selected; record = verbatim output of the documented command, run
  once before (reporting zero) and once after (reporting N).
- **D12-02**: `E501` is selected via `extend-select`, in a new `[tool.ruff.lint]` table.
  `pyproject.toml:29-30` currently holds `[tool.ruff]` with `line-length = 100` and nothing else. Trap:
  a bare `select = ["E501"]` *replaces* ruff's default `E4`/`E7`/`E9`/`F` set. `extend-select` is
  additive and not in `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS`/`_RUFF_LINT_TABLE_SUPPRESSION_KEYS`
  (`tests/test_aa4_suite_lint.py:234-240`).
- **D12-03**: The pin carries a mandatory synthetic non-vacuity control.
- **D12-04**: The pin and its control live in `tests/test_aa4_suite_lint.py`, beside
  `test_ruff_configuration_carries_no_repository_wide_suppression_key` (`:257`).
- **D12-05**: Flip first, then fix. Turn E501 on, capture the before/after record immediately, then
  correct lines. The documented command reports violations for the duration of the phase.
- **D12-06**: `12-LINT-MEASUREMENT.md` is the home for the written record (verbatim before/after
  command output, observed ruff version, exact in-scope file list, T-1-11 confirmation).

**LINT-02 — the fix blast radius**
- **D12-07**: In scope is every over-length line in a tracked `.py` file under `src/` and `tests/` —
  254 lines / 55 files per the (proxy) baseline table. Bounded and Wave-2D-free by construction.
- **D12-08**: Lines that resist reflow are restructured, never suppressed. No new `# noqa: E501`
  anywhere (`test_the_only_ruff_suppression_is_the_documented_one`, D5-05).
- **D12-09**: The full suite runs once per group, plus a final run — five runs. Budget pessimistically
  (8.5–30 min measured range).
- **D12-10**: Hand edits only. No formatter at any scope — no `ruff format`, no `--fix`, not even on a
  single named file.

**The documented command**
- **D12-11**: The documented command is driven by `git ls-files`. Shape:
  `git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501`
  (exact invocation is the planner's to settle, including PowerShell portability).
- **D12-12**: ROADMAP SC1's parenthetical is satisfied through its own qualifier; no planning document
  is edited. `12-LINT-MEASUREMENT.md` records why the parenthetical is not run verbatim.
- **D12-13**: The new command is additive; the shipped AA4 command (`tests/test_aa4_suite_lint.py`'s
  four-glob command, `test_the_lint_command_reaches_every_derived_aa4_file` at `:175`) is untouched.

**LINT-03 — W6**
- **D12-14**: Gate the whole ungated tracked set — 52 files — not the six W6 names. A new
  copy-and-scope gate, surface derived rather than enumerated, sibling to (not a widening of)
  `_derive_aa4_lint_surface()`.
- **D12-15**: A pure-Python in-suite line-length check is the regression guard, with a synthetic
  non-vacuity control. No ruff subprocess.
- **D12-16**: That surface is derived by shelling out to `git ls-files` — the one point a subprocess
  is accepted (not a reversal of D12-01, since `git ls-files` is deterministic where ruff's diagnostics
  move with its version).
- **D12-17**: W6's re-measurement and disposition are recorded in `12-LINT-MEASUREMENT.md`. Must state
  the corrected 52-file count and that W6's "no debt, only no gate" clause stopped being true the
  moment E501 was selected (those six files carry over-length lines).

### Claude's Discretion
- **D12-18**: Exact invocation form of the `git ls-files` command (cross-shell portability, Windows
  argument-length limits) is the planner's. The locked *property* is D12-16's: the surface is derived
  from tracked files, never a filesystem walk.
- **Symbol-form citations, not line numbers**, in any comment or docstring this phase writes
  (convention inherited from D11-04/plan 10-10; enforced only for the Phase 10 scope, convention
  elsewhere).

### Deferred Ideas (OUT OF SCOPE)
- Gating the 24 untracked Wave 2D `.py` files under `src/`/`tests/`. They stay ungated; D12-16's
  tracked-only surface makes this structural, not a promise.
- Pinning ruff's full rule vocabulary (the rejected half of D12-02).
- The remaining 10 v1.0 `tech_debt` items — Phase 14's job, not this phase's.
- `--fix`-based bulk remediation as a general practice — permanently out, T-1-11.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LINT-01 | `ruff` enforces `line-length = 100`; E501 selected; test or documented command proves it is live | Q1 gives the real before/after numbers (0 → 234/53) needed for the D12-05 evidence; Q4 empirically confirms `extend-select` is additive and untouched by the suppression-key gate at this ruff version (0.16.3), so D12-02's config shape is safe to implement as locked |
| LINT-02 | Over-length lines E501 surfaces are corrected, scoped to this milestone's touch-set plus Phase 9; protected-worktree rule holds | Q1's corrected 234/53 figure (not the 254/55 proxy) is the real remediation scope; Q3 identifies which of those 53 files carry citations sensitive to a line-number shift (five files gated, dozens more not); Q6 characterises the real violations by reflow difficulty and names three lines that are structurally irreducible, requiring an explicit `accept` disposition rather than D12-08's default "restructure" path |
| LINT-03 | v1.0's W6 is discharged or re-dispositioned; the 47-file `_derive_aa4_lint_surface()` re-measurement holds against the live tree | Q1 reconfirms `_derive_aa4_lint_surface()` = 47 files (unchanged) and the six `d8_*` files carry 25 real E501 violations (not 28); Q2 resolves the one open blocker on D12-15/16's implementation (the subprocess-import question) with a concrete file-naming decision point for the planner |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule**: every `mitigate`-disposition row in a plan's STRIDE register must name the
  executable check that enforces it (a test function name, schema constraint, or a runnable command);
  otherwise it must carry `accept` with a stated rationale. See § Threat Model Input below for this
  phase's register.
- **Interpreter binding (T-1-28)**: always `./.venv/Scripts/python.exe`, never bare `python`. Verified
  this session: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"`
  resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` — the correct tree.
- **Protected worktree (T-1-11)**: no `git clean`/`reset`/`stash`/`checkout --`; no `ruff check --fix`,
  `ruff format`, or a repo-wide `ruff check src tests` (reaches 24 untracked Wave 2D `.py` files).
  Confirmed this session: `git status --porcelain` shows 7 modified tracked / 249 untracked paths,
  unchanged from STATE.md's recorded baseline — nothing was touched by this research pass.
- **Milestone scope**: no live run, evidence acquisition, result persistence, GitHub App use, workflow
  dispatch, push, merge, or binding activation. Every criterion must be checkable by fixture test, code
  inspection, or written record. This phase's LINT-01 documented command is explicitly **human-run**,
  not an in-suite gate (12-CONTEXT.md § Specific Ideas) — see § Validation Architecture.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (`./.venv/Scripts/python.exe -m pytest --version`) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`,
  `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q` (existing
  file, ~seconds) — substitute the new LINT-03 gate's file once it is named |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (measured 8.5–30 min in this tree, per
  CLAUDE.md; do **not** run it during research/planning) |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|--------------------|-------------|
| LINT-01 | `pyproject.toml` selects E501 via `extend-select`, additive to defaults | unit (static config read via `tomllib`) | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -k test_ruff_configuration -x` (new test added beside the existing one at `:257`) | ❌ Wave 0 — new pin, D12-01..04 |
| LINT-01 | The 0→N transition is real, not asserted | **manual, human-run command** — no automated gate can prove "was zero before" retroactively; the verbatim output is the evidence | `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ./.venv/Scripts/python.exe -m ruff check --select E501` (Q5's tested invocation), captured before and after the config change | N/A — documented-command evidence, recorded in `12-LINT-MEASUREMENT.md`, not gated by a test |
| LINT-02 | Every real E501 violation in the 234/53 scope is corrected | unit (in-suite regression guard, D12-15) + **manual command** (the ruff run itself) | Automated: the new pure-Python line-length gate (D12-15/16, file TBD by the planner — see Q2). Manual: the same ruff command above, re-run after fixes, expected `All checks passed!` | ❌ Wave 0 for the automated half; the manual half needs no new file, only the documented command |
| LINT-02 | No repo-wide `--fix`/formatter ran; no Wave 2D path touched | code inspection + written record | `git status --porcelain` before/after (delta must show only the 53 in-scope files edited, `7 modified / 249 untracked` Wave 2D baseline unchanged) | N/A — written record in `12-LINT-MEASUREMENT.md` |
| LINT-03 | `_derive_aa4_lint_surface()` unchanged at 47; the ungated 52-file set is gated | unit (D12-14/15/16's new gate) | `./.venv/Scripts/python.exe -m pytest <new-file> -q` | ❌ Wave 0 — entirely new file/function |
| LINT-03 | W6 re-measurement is honest, not quoted from the audit | written record | none (human-authored analysis in `12-LINT-MEASUREMENT.md`, citing this document's Q1 numbers) | N/A |

### Sampling Rate
- **Per task commit**: quick run — the specific test file(s) the task touched
  (`./.venv/Scripts/python.exe -m pytest <file> -q`).
- **Per wave/group merge**: full suite, per D12-09's locked five-run budget (once per group of the four
  D12-07 groups, plus one final run). Budget pessimistically — up to 30 minutes per run, measured.
- **Phase gate**: full suite green before `/gsd:verify-work`, plus the human-run documented ruff command
  showing `All checks passed!` against the tracked-files-only surface.

### Wave 0 Gaps
- [ ] New test(s) in `tests/test_aa4_suite_lint.py` for D12-01/02/03/04 (E501-selected pin + synthetic
      non-vacuity control) — no subprocess needed, safe regardless of file-naming decision below.
- [ ] New gate file for D12-14/15/16 (the 52-file line-length regression guard) — **naming this file
      decides whether `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` needs a new entry** (see Q2). Recommended:
      a name that does not start with `aa4_`/`test_aa4_`.
- [ ] `12-LINT-MEASUREMENT.md` — the written record (D12-06/12/17), not a test file, but a Wave 0
      deliverable in the sense that later plans cite it.
- [ ] No pytest framework install needed — already present (`pytest>=8,<9` in `pyproject.toml`
      `[project.optional-dependencies].dev`, version 8.4.2 confirmed installed).

**Honest split, per 12-CONTEXT.md § Specific Ideas**: the ruff command itself is **never** automated by
this phase's design (D12-01 explicitly rejects an in-suite ruff subprocess, citing
`VOLATILE_KEY_MARKERS`'s `ruff_version` entry at `tests/aa4_suite_structural_map.py:92`). Any register
describing "ruff enforces E501" must say a human runs the documented command and records its output —
never imply a gate that exists in the suite. The suite-side automation is the D12-15/16 regression guard,
which enforces the same 100-column invariant by an independent, pure-Python route, not the ruff
subprocess itself.

## Q1 — The real ruff numbers (superseding the awk proxy)

### Exact command, verbatim, that works on this machine

Bash (Git Bash, this repo's secondary shell):
```
cd C:/temp/standars/hayes-verify
git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache
```

PowerShell (this repo's primary shell), tested and reproduces the identical count:
```powershell
$files = git ls-files -- 'src/*.py' 'tests/*.py'
& './.venv/Scripts/python.exe' -m ruff check --select E501 --no-cache @files
```

Both were run this session. Both terminate with `Found 234 errors.`

### Ruff version
```
./.venv/Scripts/python.exe -m ruff --version
ruff 0.16.3
```

### Real total
**234 violations across 53 files** (vs. the awk proxy's 254 lines / 55 files).

### Real per-group breakdown (real ruff vs. awk proxy)

| Group | Proxy lines | Real lines | Δ | Proxy files | Real files | Δ |
|---|---|---|---|---|---|---|
| AA4 lint surface (`aa4_*`, `test_aa4_*`, `tests/fixtures/aa4_*/`) | 138 | **130** | −8 | 26 | **26** | 0 |
| Phase 9 portfolio (`portfolio_*`) | 47 | **43** | −4 | 8 | **8** | 0 |
| Phases 7–8 streams (`stream_*`) | 41 | **36** | −5 | 15 | **13** | −2 |
| Phase 6 closure (`*d8_*`) — W6's population | 28 | **25** | −3 | 6 | **6** | 0 |
| **Total in scope** | **254** | **234** | **−20** | **55** | **53** | **−2** |

The two files that drop out of the "Phases 7–8 streams" group entirely are
`tests/test_stream_anchor_reachability_guard.py` and `tests/test_stream_identity_authority.py`.
Confirmed directly:
```
./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache tests/test_stream_anchor_reachability_guard.py tests/test_stream_identity_authority.py
All checks passed!
```
Every line the awk proxy flagged in these two files was the single-unsplittable-token carve-out
(below) — **these two files were already fully E501-compliant before this phase begins**, contrary to
the proxy's "in scope" classification. No other group loses or gains a whole file.

### The delta, explained line by line (all 20 divergent lines, no residue)

**4 lines are `awk`'s own false positive** — a line that is actually ≤100 *codepoints* wide (so ruff
correctly does not flag it) contains one multi-byte UTF-8 character (an em-dash, byte sequence
`\xef\xbf\xbd`-shaped when read back as a lone replacement character — i.e. `—` U+2014, 3 bytes in
UTF-8), and Git Bash's `awk length()` counts **bytes**, not codepoints, in this environment's locale —
so a 99–100-codepoint line reads as 101 bytes and awk over-flags it:

| File | Line | Codepoints (Python `len()`) | UTF-8 bytes | Verdict |
|---|---|---|---|---|
| `src/hayes_verify/portfolio_certification_gate.py` | 339 | 100 | 101 | not a real violation |
| `tests/test_aa4_suite_checkpoint_record.py` | 55 | 99 | 101 | not a real violation |
| `tests/test_d8_closure_checkpoint_d4_15.py` | 56 | 99 | 101 | not a real violation |
| `tests/test_stream_adapter_cpp3.py` | 706 | 100 | 101 | not a real violation |

This is exactly 12-CONTEXT.md's predicted "wide/combining Unicode" divergence source, mechanistically
confirmed: it is UTF-8 byte-count vs. codepoint-count, not glyph width or combining marks.

**16 lines are a genuine, documented pycodestyle/ruff E501 carve-out**, empirically reproduced with a
minimal repro (`scratchpad/repro_e501.py`, this session): a physical line that is a single unsplittable
whitespace-delimited token, sitting inside a multi-line logical construct (a wrapped docstring
paragraph, or a bracketed multi-line tuple/list literal), close enough to the left margin, is exempt
from E501 regardless of length:

```python
# Reproduced this session -- NOT flagged by ruff 0.16.3:
X = (
    (
        "aaa",
        "tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted",
    ),
)
def f():
    """Docstring.
    tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted_inside_docstring_xxxxxx
    """
# Reproduced this session -- IS flagged (has surrounding tokens / not a multi-line construct):
Y = "tests/test_aa4_run_orchestration_purity.py::...top_level_xx"   # E501 fires
```

The 16 real instances, all confirmed by reading the cited line in context (`Read` tool, this session):

| File | Line(s) | Codepoints | Shape |
|---|---|---|---|
| `src/hayes_verify/portfolio_certification_gate.py` | 34 | 103 | single backtick test-citation token, inside module docstring |
| `src/hayes_verify/stream_adapter_ruby.py` | 45 | 109 | same, docstring |
| `src/hayes_verify/stream_identity_authority.py` | 12 | 101 | same, docstring |
| `tests/d8_closure_structural_map.py` | 97, 101 | 103, 104 | single-line string inside a multi-line tuple-of-tuples literal |
| `tests/test_aa4_run_orchestration_purity.py` | 81–87 (7 lines) | ~106 each | single-line fixture-path strings inside a multi-line tuple literal |
| `tests/test_portfolio_certification_gate.py` | 463 | 105 | single identifier inside a parenthesized import-list continuation |
| `tests/test_portfolio_envelope_boundary_agreement.py` | 1399 | 108 | single backtick citation, closing a docstring |
| `tests/test_stream_anchor_reachability_guard.py` | 346 | 106 | single backtick citation, docstring |
| `tests/test_stream_identity_authority.py` | 174 | 111 | single backtick citation, docstring |

**Where the CONTEXT's baseline agrees exactly**: the total file-count-per-group and the AA4/Phase-9/
Phase-6 file counts (26/8/6) are unchanged between proxy and real — confirming the CONTEXT's group
*membership* work was sound; only the *line counts* (and 2 files' scope membership) needed the real
tool. `_derive_aa4_lint_surface()` = 47 files, re-measured directly this session (`python -c` import),
unchanged from CONTEXT's own figure.

### Confirmation: zero untracked Wave 2D paths reached

```
git ls-files -- 'src/*.py' 'tests/*.py' | wc -l    # 99
grep -c "evaluator_famil|evaluator_registry" <tracked-file-list>   # 0
git status --porcelain -- 'src/*.py' 'tests/*.py' | grep '^??' | wc -l   # 24 (the untracked Wave 2D count, confirmed present but untouched)
```
`git ls-files` returns tracked files only, by definition — none of the 24 untracked Wave 2D `.py` files
under `src/`/`tests/` can appear in its output regardless of glob pattern. Confirmed by construction and
by the explicit zero-match grep above.

## Q2 — Does a `subprocess` import trip any purity pin?

### The four named files: confirmed safe, by reading each one's actual scope

- **`tests/test_portfolio_purity.py`** (227 lines, read in full): `assert_pure`/`import_closure` are
  called only against `MATRIX_MODULE` (`portfolio_coverage_matrix.py`) and
  `CERTIFICATION_GATE_MODULE` (`portfolio_certification_gate.py`) — two named `src/` files
  (`:56`, `:101`). The write-capability sweep (`_phase_nine_source_files`, `:189-195`) globs
  `SRC.glob("portfolio_*.py")` — `src/` only, never `tests/`.
- **`tests/test_stream_adapters_purity.py`** (193 lines, read in full): `assert_pure` is called against
  the `ADAPTERS` tuple (`:45-49`, three named `src/` files) plus `stream_identity_authority.py`
  (`:103-105`) — again, only named `src/` modules, never any test file.
- **`tests/test_aa4_launcher_purity.py`**: `assert_pure(LAUNCHER, ...)` at `:250` is scoped to
  `LAUNCHER = src/hayes_verify/aa4_github_app_launcher.py` only. Its other sweeps
  (`test_no_key_material_in_repository`, `test_no_test_signature_requests_capsys`) iterate a *fixed,
  hand-enumerated* `PHASE_FILES_OWNED`/`_PHASE_TEST_SOURCES` tuple (Phase 1's fourteen named files) —
  a new Phase 12 file is not a member of either enumeration, so neither sweep reaches it.
- **`tests/test_aa4_run_orchestration_purity.py`** (869 lines; read `:1-260` and grepped the rest):
  `assert_pure`/`import_closure` at `:277,279` scope to `ORCHESTRATION_MODULE`
  (`src/hayes_verify/aa4_run_orchestration.py`) only.
  `test_phase_four_file_surface_is_derived_from_the_tree` (`:149-186`) does `rglob` over
  `schemas`/`src/hayes_verify`/`tests`/`contracts`, but only *keeps* a discovered file if its name
  contains one of `_PHASE_FOUR_NAME_MARKERS = ("aa4_run_orchestration", "aa4_run_record_sink",
  "aa4_sealed_run_record")` or it sits under one of two named Phase 4 fixture directories (`:107-116`)
  — a new lint-gate file matches none of these markers, so this derivation does not discover it either.

**Direct empirical confirmation that a test file importing `subprocess` is already fine today**: grepped
the tree — `tests/test_stream_mutation_proof.py`, `tests/test_stream_git_object_provider.py`,
`tests/test_aa4_git_object_provider.py`, and `tests/test_github_api_invocation.py` **already** contain
`import subprocess`, and the full-file reads above confirm none of the four purity files' scoping logic
would ever reach them. 12-CONTEXT.md's stated concern is resolved: **none of the four named files trips.**

### The gate the CONTEXT did not name, which DOES trip — and the planner's real decision point

`tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` (`:556`) is a
**different**, broader gate. It derives `_derive_aa4_suite_surface()` (`:535-553`) by walking
`src/hayes_verify` and `tests` and keeping every file whose name starts with `aa4_`/`test_aa4_`, or
sits under `tests/fixtures/aa4_*/` (`_is_aa4_suite_member`, `:521-532` — the *identical* naming rule
`_is_lint_surface_member` in `test_aa4_suite_lint.py` uses). For every file in that derived surface, it
computes the set of network-capable imports (`_NETWORK_CAPABLE_MODULES`, including `subprocess`,
`:308-322`) reachable directly or transitively through an already-sanctioned sibling
(`_import_targets_with_known_transitive_capability`, `:500-518`), and asserts, **by exact dict
equality** (`:575`), that the result equals the hand-maintained `_SANCTIONED_NETWORK_CAPABLE_IMPORTS`
(`:435-456`). `tests/test_aa4_suite_lint.py` is *already* an entry in that dict, sanctioned for
`{"importlib"}` only (`:452`) — it does not currently import `subprocess`.

**Consequence**: if D12-15/16's new `git ls-files`-via-`subprocess` code is added inside
`tests/test_aa4_suite_lint.py` (the file D12-04 already extends for the LINT-01 pin), or inside any
other `aa4_`/`test_aa4_`-prefixed file, `test_suite_wide_network_capable_imports_are_confined` goes RED
the moment the import lands, because the derived offender set for that file would include `subprocess`
while the sanctioned dict does not. This is not hypothetical — the file's own 90-line comment block
(`:326-434`) documents five prior rounds of exactly this: a new AA4-surface file gained `subprocess`
capability, the map was measured and widened to match (never narrowed to dodge), in the same commit.

Two viable paths for the planner, evidence-backed either way:
1. **Precedent-consistent**: keep the new gate in `tests/test_aa4_suite_lint.py` (or any `aa4_`/
   `test_aa4_`-prefixed file) and add one explicit task widening
   `_SANCTIONED_NETWORK_CAPABLE_IMPORTS["tests/test_aa4_suite_lint.py"]` from `frozenset({"importlib"})`
   to `frozenset({"importlib", "subprocess"})` in the same commit that adds the import — mirroring the
   file's own documented history. This touches a shipped Phase 5 file's *data*, not its *logic*, which
   the file's own docstring explicitly anticipates and requires when a genuinely new capability arrives.
2. **Sidestep**: name the new gate file so it does **not** start with `aa4_`/`test_aa4_` (e.g.
   `tests/test_lint_line_length_regression.py`). `_derive_aa4_suite_surface()` never discovers it, so
   `test_suite_wide_network_capable_imports_are_confined` is structurally unaffected — no dict edit at
   all. This is the lower-friction path, at the cost of not co-locating all of Phase 12's lint gates in
   one file.

Either is legitimate; **the plan must pick one explicitly** and, if path 1, must include the map-widening
task by name (the same discipline CLAUDE.md requires for any mitigation: name the check, don't assume it
already covers the new case).

### No other adjacent gate constrains a new test file's imports

Checked `aa4_suite_structural_map.py`, `aa4_suite_coverage_analyser.py`, and the Phase 4 file-surface
derivation above — none scans for import statements outside the two mechanisms already covered (the
four named purity files, and the one suite-wide network-capable-import gate). No AST gate or allowlist
elsewhere in the tree constrains what a new, unrelated-named test file may import.

## Q3 — What breaks when 53 files get reflowed

### The structural map and coverage analyser: confirmed content/line-number-independent

Read `tests/aa4_suite_structural_map.py` in full (255 lines) and the relevant portions of
`tests/aa4_suite_coverage_analyser.py`. `build_structural_map()` (`:221-248`) assembles exactly four
sections: `reason_codes` (reason-code string → covering `"tests/<f>.py::<fn>"` string or `"UNCOVERED"`,
derived by `analyse_coverage()`), `module_code_counts` (per-module integer counts, derived by
`module_owned_reason_codes`), `credential_sweep_exclusions` (a fixed five-entry dict, read from
`test_aa4_suite_credential_sweep._PINNED_EXCLUDED_FILES`), and `file_surfaces` (two sorted **path**
lists). `module_owned_reason_codes` (`aa4_suite_coverage_analyser.py:172-181`) reads module attribute
*names*, and coverage attribution walks `ast.Constant`/`ast.Name`/`ast.Attribute` nodes
(`_codes_in_node`, `:199-`) — never a byte hash, never a line number. **No field in the committed golden
map is sensitive to where a line breaks fall**, only to which files exist, what they are named, and
what identifiers/string constants they contain. A reflow that only rewraps existing text (never renaming
a function, never changing which reason-code constant a docstring or assertion names) cannot move
`test_structural_map_matches_the_golden_byte_for_byte` off green.

### The one gated line-citation ban: scoped to five files, none of which currently offend

`tests/test_portfolio_envelope_boundary_agreement.py:2556-2631` (`test_the_envelope_boundary_cross_
module_citations_name_a_symbol_not_a_line`, WR-04's enforcing check) bans any `<module-stem>.py:<digits>`
shape across exactly `_CITATION_SCANNED_FILES` (`:2568-2578`): `portfolio_coverage_matrix.py`,
`portfolio_certification_gate.py`, `test_portfolio_certification_gate.py`, this file itself, and
`10-BOUNDARY-DECISIONS.md`. Grepped all five for the banned shape this session (excluding the decision
record) — **zero matches**, confirming these five files carry no line-number citation today. Since the
gate proves an *absence*, and reflowing content inside these five files does not introduce a line-number
citation on its own, this gate stays green through the reflow of the two of these five files that are
in LINT-02's scope (`portfolio_certification_gate.py`, `test_portfolio_certification_gate.py`).

### The real risk: dozens of *unenforced* line-number citations elsewhere, which WILL go stale silently

Grepped every tracked `src/`/`tests/` `.py` file for the shape `\.py:[0-9]+` this session (excluding
`10-BOUNDARY-DECISIONS.md`, which is prose in a `.md` file, not a scanned `.py`). Found **dozens** of
genuine `module.py:NNN` / `module.py:NNN-MMM` cross-file prose citations, concentrated in the AA4-surface
files, none of which any test resolves against the real, current line count of the cited file:

```
src/hayes_verify/aa4_evidence_contract.py:42,73,86,97
src/hayes_verify/aa4_fixture_evidence_provider.py:13,70,140,182,221
src/hayes_verify/aa4_real_evidence.py:122,210,425,837
src/hayes_verify/aa4_run_orchestration.py:305-307,430
src/hayes_verify/aa4_run_record_sink.py:13,14,65,107
src/hayes_verify/portfolio_certification_gate.py:41
src/hayes_verify/stream_adapter_aa4.py:92,108
tests/aa4_suite_coverage_analyser.py:33,62,132,135,139,187
tests/aa4_suite_structural_map.py:31
tests/test_aa4_*.py: ~15 more files, each with 1-4 line citations
tests/test_d8_closure_records.py:609
tests/test_portfolio_enforced_claim_gate.py:251
```
(Full grep output retained in the research session transcript; representative, not exhaustive, above.)

Several of these citations point *into* files that carry real E501 violations in LINT-02's scope —
e.g. `aa4_run_orchestration.py:305-307` cites `aa4_github_app_launcher.py:70-89` (4 real violations),
`aa4_live_runtime.py:84-130` (6 real violations), and `aa4_real_evidence.py:56-111` (zero violations,
already compliant, so safe). **Reflowing `aa4_live_runtime.py` or `aa4_github_app_launcher.py` as part
of LINT-02 will shift their internal line numbers, silently invalidating any of these prose citations
that reference a line at or after the edit point — and nothing in the suite will ever notice**, because
no gate resolves these citations the way WR-04's gate resolves the five-file portfolio pair. This is the
same class of finding CLAUDE.md's threat-model rule exists to catch (a citation that reads accurate and
is not verified), just discovered by this research pass rather than by an audit after the fact.

**Recommendation, not a locked decision**: this is out of LINT-01/02/03's stated scope to fully repair
(a repo-wide line-citation sweep is not one of this phase's requirements, and 12-CONTEXT.md's Deferred
Ideas already reserves "the remaining 10 v1.0 tech_debt items" for Phase 14) — but the plan should record
this as an accepted, named risk in `12-LINT-MEASUREMENT.md` rather than silently absorbing it. Where a
reflow touch happens to fall on a line a nearby comment cites by number (rare, but possible within the
same file), fixing that specific citation to symbol form during the same edit is good practice and
consistent with D12-18's discretion note on symbol-form citations for prose this phase writes — but is
not achievable for citations living in *other*, un-touched files that merely reference a reflowed one.

### No hashing/fingerprinting mechanism exists anywhere in the reflow blast radius

Confirmed by reading `aa4_suite_structural_map.py` in full: it explicitly forbids committing any hash,
git-object-id, or timestamp into the golden map (`VOLATILE_KEY_MARKERS`, `_HEX_ID_VALUE_PATTERN`,
`:88-124`) — the map's own design principle is that nothing volatile-by-construction may enter it. There
is no separate content-hashing gate anywhere else in the tree (`aa4_suite_coverage_analyser.py` and the
Phase 4 file-surface derivation were also checked; both are path/AST-based).

## Q4 — Config mechanics for D12-02

Verified empirically this session with a scratch `pyproject.toml` (never touching the real one) plus a
synthetic offender file containing an unused import (F401), an unused local (F841), an undefined name
(F821), and a 111-character line (E501):

```
=== [tool.ruff.lint] extend-select = ["E501"] ===
F401 `os` imported but unused
F401 `sys` imported but unused
F841 Local variable `unused_var` is assigned to but never used
F841 Local variable `x` is assigned to but never used
E501 Line too long (111 > 100)
F821 Undefined name `undefined_name`
Found 6 errors.

=== [tool.ruff.lint] select = ["E501"] (the bare-select trap) ===
E501 Line too long (111 > 100)
Found 1 error.
```

**Confirmed**: `extend-select = ["E501"]` is additive to ruff 0.16.3's default `E4`/`E7`/`E9`/`F` rule
set (all four F-codes plus E501 fire); a bare `select = ["E501"]` silently drops every F-rule, exactly
as D12-02's trap warning states. This is now `[VERIFIED: measured, ruff 0.16.3]`, not `[ASSUMED]`.

**Suppression-key gate**: read `tests/test_aa4_suite_lint.py:234-240` directly —
`_RUFF_TOP_LEVEL_SUPPRESSION_KEYS = ("exclude", "extend-exclude", "ignore", "per-file-ignores")` and
`_RUFF_LINT_TABLE_SUPPRESSION_KEYS = ("ignore", "per-file-ignores")`. Neither `select` nor
`extend-select` appears in either tuple — confirmed `extend-select` cannot trip
`test_ruff_configuration_carries_no_repository_wide_suppression_key`.

**The existing `line-length` assertion**: `test_ruff_configuration_carries_no_repository_wide_
suppression_key` (`:267`) reads `config["tool"]["ruff"]["line-length"]` — the **top-level** `[tool.ruff]`
table, not `[tool.ruff.lint]`. D12-02's plan (leave `line-length = 100` where it is, add a *new*
`[tool.ruff.lint]` table alongside it for `extend-select`) is required to keep this assertion green, and
was directly tested this session: a `pyproject.toml` with `[tool.ruff] line-length = 100` plus a separate
`[tool.ruff.lint] extend-select = ["E501"]` table parses and behaves correctly under ruff 0.16.3 with
**no deprecation warning** (checked stderr with `--verbose`, grepped for `warn|deprecat|top-level|migrat`
— zero matches).

## Q5 — The `git ls-files` invocation, tested in both shells

**Bash (Git Bash)** — the form D12-11 already names, run this session, reproduces 234 errors:
```bash
git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache
```

**PowerShell** — the primary shell for this repo, tested this session, reproduces the identical 234:
```powershell
$files = git ls-files -- 'src/*.py' 'tests/*.py'
& './.venv/Scripts/python.exe' -m ruff check --select E501 --no-cache @files
```
`xargs` has no native PowerShell equivalent; array-splatting (`@files`) is the correct substitute and
was verified to work — `git ls-files` emits one path per line, PowerShell's pipeline captures it as a
string array, and `@files` expands it as discrete positional arguments (not one concatenated string).

**Argument-length headroom**: `git ls-files -- 'src/*.py' 'tests/*.py' | wc -l` → **99 files** (matching
12-CONTEXT.md's own arithmetic exactly). Total character count of the file list, including one
separator per entry: **≈4,000 characters** (measured with `awk '{total += length($0)+1}'`). Windows'
`CreateProcess` command-line limit is ~8,191 characters and PowerShell's own line-length practical limit
is far higher; **99 files at ~4KB is well inside both shells' headroom with no risk of truncation**, in
either the Bash/`xargs` or PowerShell/splat form.

**Which one was actually run**: both were run this session, independently, and both terminated with
`Found 234 errors.` — cross-shell agreement confirms the invocation, not just the shell.

## Q6 — Reflow technique per real violation shape

Sampled and classified all 234 real violations by physical-line shape (script-driven classification,
this session, cross-checked by manually reading the top six files by violation count):

| Shape | Count | Reflow technique |
|---|---|---|
| Prose comment (`#`-prefixed) | 42 | Rewrap at a word boundary onto the next `#`-prefixed line — trivial, no meaning risk if done carefully (see governance-docstring caveat below) |
| `assert`/`raise` with a long message | 24 | Split the f-string/message literal at a natural clause boundary using adjacent-string-literal concatenation (`"a" "b"` on separate lines, or parenthesized multi-line string) |
| Assignment / closing-paren continuation | 22 | Break the expression across the existing bracket structure (dict/tuple/call already has one) — usually a one-line change with no semantic risk |
| Bare-string-token line (backtick citations, standalone strings) | 18 | Most are *already* below the 100-char single-token exemption (Q1); the 18 real ones carry a trailing comma/prefix that breaks the exemption — hoist to a variable, or restructure so the string is genuinely alone on its line |
| `def` signature (long parameter list or return-type annotation) | 9 | Move parameters/return type onto continuation lines inside the existing parens — 6 of 9 are reflowable this way (verified: minimal `def <name>():` signature length ≤100) |
| Docstring open/close delimiter sharing a line with content | 5 | Move the delimiter to its own line |
| Other prose/code (mixed) | 114 | Case-by-case; largest bucket is wrapped-paragraph prose inside large module/function docstrings (e.g. `aa4_suite_coverage_analyser.py`'s 16 violations are almost entirely multi-sentence design-rationale paragraphs) — rewrap at a word boundary, same as comments |

### Hoisting a long URL to a module constant
Searched for `http://`/`https://` inside the 234 real violations: **none found** — this repository's
long lines are citations, prose, and code, not URLs. The "hoist a URL" technique D12-08 names is
available as a general pattern but is not needed anywhere in this phase's actual 234-line surface.

### Genuinely resistant cases — three lines, mathematically irreducible

Wrote a small AST-driven script this session to find every violation whose physical line is a `def`
signature, and computed the *minimal possible* signature length (`def <name>():`) for each:

| File:Line | Function name length | Minimal `def <name>():` length | Reflowable? |
|---|---|---|---|
| `tests/test_portfolio_envelope_boundary_agreement.py:343` | 100 chars | **107** | **No — minimal form alone exceeds 100** |
| `tests/test_portfolio_envelope_boundary_agreement.py:791` | 98 chars | **105** | **No** |
| `tests/test_portfolio_envelope_boundary_agreement.py:1350` | 97 chars | **104** | **No** |
| (6 other `def`-shaped violations in the 234) | ≤92 chars | ≤99 | Yes — parameter/return-type continuation suffices |

Confirmed by reading all three lines directly: each is a zero-parameter test function already using the
`-> (` / `None` / `):` return-type-continuation trick (the maximal available reflow technique), and each
is still over 100 characters because `"def " + <function name>` alone (104, 102, 101 characters
respectively) exceeds the limit before a single parenthesis is considered. **No reflow technique can
shorten these three lines without shortening the function name.**

Renaming is not a low-cost escape: grepped the tree for all three exact names — each is cited by name
across multiple **shipped, closed** governance records (`10-BOUNDARY-DECISIONS.md`,
`10-09-SUMMARY.md`, `10-10-SUMMARY.md`, `11-RESEARCH.md`, `11-PATTERNS.md`, plus the citation-resolution
gate at `test_portfolio_envelope_boundary_agreement.py:2421-2539` which resolves these exact strings
against the real collected test names). A rename would require editing multiple shipped records —
against the "never silently edit a shipped record" precedent (D11-07 requires *disclosure* even when a
rename is warranted) — for a net effect of shortening three E501 violations. **These three lines cannot
satisfy D12-08's "restructure, never suppress" instruction as written; they need an explicit `accept`
disposition, recorded with this exact rationale, in `12-LINT-MEASUREMENT.md`.** This is a genuine gap
between the locked decisions and the measured reality that the planner/discuss-phase should see named,
not silently worked around.

### Meaning-preservation caveat
D12-10 already forbids any formatter (which could otherwise silently normalize prose); for hand-edited
comment/docstring rewraps, the specific risk is a word moved across the wrap point changing which
sentence a modifier attaches to. None of the sampled 42 comment-shaped or 114 other-prose violations
showed an obvious case where a naive word-boundary rewrap would change meaning (checked by reading full
paragraphs, not just the offending line, for the top six files by violation count) — but this is a
per-line editorial judgment at execution time, not something a research pass can certify in advance for
all 234 lines.

## Corrected Measured Baseline (supersedes 12-CONTEXT.md's awk-proxy table)

**Measured 2026-09-05, ruff 0.16.3, against tracked files only via
`git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501`.**

| Group | Lines (real) | Files (real) | Lines (awk proxy) | Files (awk proxy) |
|---|---|---|---|---|
| AA4 lint surface | 130 | 26 | 138 | 26 |
| Phase 9 portfolio | 43 | 8 | 47 | 8 |
| Phases 7–8 streams | 36 | 13 | 41 | 15 |
| Phase 6 closure (W6's population) | 25 | 6 | 28 | 6 |
| **Total in scope (D12-07)** | **234** | **53** | **254** | **55** |

Every other tracked `.py` file under `src/`/`tests/` (99 total tracked, minus 53 in-scope = 46 already
compliant, plus the 47-file `_derive_aa4_lint_surface()` overlapping some of the in-scope set) reports
zero real E501 violations — re-confirmed this session for the two files the proxy miscounted
(`test_stream_anchor_reachability_guard.py`, `test_stream_identity_authority.py`).

**W6, re-derived against real ruff** (LINT-03):

| Fact | v1.0 audit, 2026-09-01 | 12-CONTEXT.md proxy, 2026-09-05 | This research, real ruff, 2026-09-05 |
|---|---|---|---|
| `_derive_aa4_lint_surface()` size | 47 files | 47 files | **47 files** — re-confirmed by direct import and call this session |
| Phase 6 `d8_*` files outside it | 6 | 6 | **6** — unchanged |
| Over-length lines in those 6 files | not stated | 28 (proxy) | **25** (real ruff) |
| All tracked files outside `_derive_aa4_lint_surface()` | not stated | 52 | **52** — confirmed: 99 tracked total − 47 AA4-surface = 52 |

W6's "no debt, only no gate" characterization is confirmed still false the moment E501 is selected: the
six `d8_*` files carry **25** real over-length lines (not the proxy's 28, but still a real, non-zero
population), so LINT-01 creates measurable debt inside W6's own population before LINT-02 discharges it.

## Threat Model Input

| # | Threat | STRIDE | Disposition | Mitigation Plan |
|---|---|---|---|---|
| T-12-1 | A hand-edited reflow silently changes the meaning of a governance docstring or fixture string | Tampering | mitigate | Full-suite run per D12-09's group boundary (5 runs) — no existing test asserts docstring *semantics*, only structural facts (reason-code names, test names, file paths), so this mitigation's real enforcement is the full-suite regression run, not a semantic check. **Residual risk accepted**: a meaning change that does not break any existing assertion (e.g. softening a claim's precision) would not be caught. Name this residual explicitly in `12-LINT-MEASUREMENT.md` rather than implying the full suite proves meaning-preservation |
| T-12-2 | The new E501 config selection lands, then is later silently removed (D12-01/03's pin) | Repudiation | mitigate | `test_ruff_configuration_carries_no_repository_wide_suppression_key`'s new sibling assertion (D12-01/03/04, to be added at `tests/test_aa4_suite_lint.py`, beside `:257`) — an executable test reading `pyproject.toml`'s `[tool.ruff.lint]` table via `tomllib` and asserting `"E501" in extend_select`, with a synthetic non-vacuity control (D12-03) proving the predicate can fire. Name this exact new test in the plan |
| T-12-3 | The new LINT-03 gate's derived surface drifts to include a Wave 2D path (D12-16's tracked-only property) | Tampering / Elevation of Privilege | mitigate | The gate derives its surface via `git ls-files`, never a filesystem walk (D12-16) — `git ls-files` structurally cannot return an untracked path. Name the specific new test function (TBD, D12-15/16's file) plus its mandatory non-vacuity control (a synthetic offender file proving the 100-column assertion actually fires) |
| T-12-4 | A repo-wide `--fix` or formatter is run by a future agent (T-1-11) | Tampering | accept | No executable gate can prevent a future agent from running a forbidden command — this is a process discipline (CLAUDE.md's Protected Worktree rule), not a code-level control. Accepted with rationale: `12-LINT-MEASUREMENT.md`'s written T-1-11 confirmation (D12-06) is the after-the-fact evidence, and `git status --porcelain`'s before/after delta (7 modified / 249 untracked, unchanged) is the check a human or reviewing agent runs to verify it did not happen |
| T-12-5 | Bare `python` is used in the documented command (T-1-28) | Tampering | mitigate | The documented command in `12-LINT-MEASUREMENT.md` is written verbatim with `./.venv/Scripts/python.exe`, never bare `python` — this is a written-record discipline, checkable by grepping the recorded command text for the exact substring `./.venv/Scripts/python.exe -m ruff` and the absence of a bare `python -m ruff` anywhere in the same document |
| T-12-6 | The before/after evidence is captured after the fix, destroying the 0→N transition (D12-05 ordering) | Repudiation | mitigate | Sequencing discipline enforced by the plan's task ordering, not a test (the transition is inherently a one-time, temporal fact — no test can retroactively prove "was zero before"). The enforcing check is the verbatim recorded command output in `12-LINT-MEASUREMENT.md`, captured and committed *before* any fix task runs — the plan must sequence the capture task strictly before the first reflow task, and the git commit history itself (documented command output committed in an earlier commit than the first fix commit) is the durable evidence a reviewer can check |
| T-12-7 | A `subprocess`-importing new gate file lands inside the AA4-named surface and trips `test_suite_wide_network_capable_imports_are_confined` without the map being updated | Denial of Service (breaks the suite) | mitigate | Either (a) name the new gate file outside the `aa4_`/`test_aa4_` pattern (structurally exempt, per Q2), or (b) if named inside that pattern, add the explicit task widening `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` in the same commit (`tests/test_aa4_suite_offline.py:435-456`) — name whichever path the plan takes explicitly; this is not optional, it is the single confirmed real risk from Q2 |
| T-12-8 | Three specific lines cannot be reflowed under D12-08's "restructure, never suppress" rule (irreducible test-function-name signatures) | Tampering (of the acceptance criterion's completeness) | accept | Rationale, measured this session (Q6): `tests/test_portfolio_envelope_boundary_agreement.py:343,791,1350` are zero-parameter test functions whose bare `def <name>():` form already exceeds 100 characters from the identifier alone; no reflow technique can shorten them without a rename, and each name is cited by multiple shipped, closed governance records. Record this `accept` explicitly in `12-LINT-MEASUREMENT.md`, naming all three lines and this rationale, rather than silently leaving ROADMAP SC2's "every E501 violation ... is corrected" apparently unmet with no explanation |
| T-12-9 | Reflowing a cited-to file (e.g. `aa4_live_runtime.py`) silently invalidates an unenforced `module.py:NNN` prose citation elsewhere in the tree | Repudiation | accept | Dozens of such citations exist outside the five-file WR-04-gated scope (Q3); no test resolves them, and a full repo-wide line-citation repair is outside LINT-01/02/03's stated scope (reserved territory: Phase 14's tech-debt triage, or a future phase). Record this residual explicitly in `12-LINT-MEASUREMENT.md` as a known, accepted, out-of-scope gap rather than silently absorbing or ignoring it |

## What I could not determine

- **Whether every one of the 114 "other-code-or-prose" real violations reflows without a meaning
  change.** I read the top six files by violation count in full and found no obvious case, but I did
  not read all 234 violation sites in their surrounding paragraph context — that is an execution-time,
  per-line editorial judgment this research pass cannot certify in advance for every line.
- **The exact file the planner will choose for D12-14/15/16's new gate.** Q2 gives both viable options
  with their consequences measured, but the choice itself is squarely planning discretion (D12-18
  already reserves the sibling invocation-form question to the planner; this is an adjacent, related
  discretion point this research surfaces rather than resolves).
- **Whether any of the ~40+ unenforced line-number citations found in Q3 point at a line number that
  will specifically become wrong after this phase's reflow** (as opposed to merely being at structural
  risk in general). Cross-referencing every citation's target line against the specific reflow edits a
  not-yet-written plan will make is not possible before the plan exists; Q3 identifies the *files* at
  risk (particularly `aa4_run_orchestration.py`'s citations into `aa4_github_app_launcher.py` and
  `aa4_live_runtime.py`, both in LINT-02's real scope) so the executing plan can spot-check them at edit
  time.
- **Whether ruff 0.16.3's single-unsplittable-token E501 exemption (Q1) is documented in ruff's own
  changelog/docs as opposed to inherited unmodified from pycodestyle.** I confirmed the *behavior*
  empirically (a minimal repro, this session) and cross-referenced it against pycodestyle's well-known
  `noqa`-adjacent long-URL exception, but did not independently verify ruff's own docs state this
  explicitly for 0.16.x — Context7 was not available in this environment and a targeted doc fetch was
  not attempted given the behavior was independently reproduced. Confidence in the *behavior* is HIGH
  (measured directly); confidence in *why ruff's authors implemented it this way* is MEDIUM (inferred
  from the well-known pycodestyle precedent, not read from ruff's own release notes).

## Sources

### Primary (HIGH confidence — measured this session)
- `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache` against `git ls-files -- 'src/*.py' 'tests/*.py'` — the real 234/53 baseline, run twice (Bash and PowerShell), identical result
- `./.venv/Scripts/python.exe -m ruff --version` — `ruff 0.16.3`
- A scratch `pyproject.toml`/synthetic-offender empirical test of `extend-select` vs. bare `select` (Q4)
- A scratch minimal repro of the single-unsplittable-token E501 exemption (Q1)
- Direct reads of `tests/test_portfolio_purity.py`, `tests/test_stream_adapters_purity.py`,
  `tests/test_aa4_launcher_purity.py` (relevant sections), `tests/test_aa4_run_orchestration_purity.py`
  (`:1-260` plus grep of the remainder), `tests/test_aa4_suite_offline.py` (`:300-590`),
  `tests/aa4_suite_structural_map.py` (in full), `tests/aa4_suite_coverage_analyser.py` (relevant
  sections), `tests/test_portfolio_envelope_boundary_agreement.py` (`:2360-2740`), `tests/test_aa4_suite_lint.py` (`:1-200`)
- `git status --porcelain` and `git ls-files` counts, run this session

### Secondary (MEDIUM confidence)
- The inference that ruff's single-unsplittable-token E501 carve-out descends from pycodestyle's
  documented long-URL exception (behavior confirmed directly; provenance inferred, not read from ruff's
  own changelog)

### Tertiary (LOW confidence)
- None — every claim in this document is either directly measured this session or read verbatim from
  the current tree's source files, with a file:line citation.

## Metadata

**Confidence breakdown:**
- Standard stack (ruff config mechanics, Q4): HIGH — empirically tested against the live ruff version
- Architecture / gate scoping (Q2, Q3): HIGH — every scoping claim is backed by a full or targeted read
  of the actual gate source, not inferred from docstrings alone
- Pitfalls / hard cases (Q6): HIGH for the three irreducible lines (measured with a script and confirmed
  by direct read); MEDIUM for the "no meaning-change risk in the sampled 114" claim (sampled, not
  exhaustive)

**Research date:** 2026-09-05
**Valid until:** Re-measure before relying on any count if the tree changes before planning executes —
these are live, tool-derived numbers, not stable documentation. The ruff version pin (0.16.3) should be
re-checked if `pyproject.toml`'s `ruff>=0.12,<1` dependency range resolves to a different version at
execution time; the additive `extend-select` behavior and the E501 single-token exemption are believed
stable across the `<1` range but were only directly tested at 0.16.3.
