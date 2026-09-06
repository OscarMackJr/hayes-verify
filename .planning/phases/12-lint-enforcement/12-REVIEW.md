---
phase: 12-lint-enforcement
reviewed: 2026-09-06T00:00:00Z
depth: standard
files_reviewed: 17
files_reviewed_list:
  - pyproject.toml
  - tests/test_lint_line_length_regression.py
  - tests/test_aa4_suite_lint.py
  - src/hayes_verify/aa4_github_app_launcher.py
  - src/hayes_verify/aa4_live_runtime.py
  - src/hayes_verify/aa4_run_orchestration.py
  - src/hayes_verify/aa4_run_record_sink.py
  - src/hayes_verify/portfolio_certification_gate.py
  - src/hayes_verify/portfolio_coverage_matrix.py
  - src/hayes_verify/stream_adapter_aa4.py
  - src/hayes_verify/stream_adapter_cpp3.py
  - src/hayes_verify/stream_adapter_ruby.py
  - src/hayes_verify/stream_identity_authority.py
  - src/hayes_verify/stream_portfolio_reader.py
  - tests/aa4_suite_coverage_analyser.py
  - tests/aa4_suite_structural_map.py
  - tests/d8_closure_structural_map.py
findings:
  critical: 2
  warning: 10
  info: 7
  total: 19
status: issues_found
---

# Phase 12: Code Review Report

**Reviewed:** 2026-09-06
**Depth:** standard
**Files Reviewed:** 17
**Status:** issues_found

## Summary

Phase 12 turned on `E501` for the first time in this repository, hand-reflowed 222 over-length
lines across 53 files, and built a permanent pure-Python regression gate
(`tests/test_lint_line_length_regression.py`, 419 lines).

**The reflow itself is clean.** I compared every one of the 54 changed source files at
`e5f589eb6e..HEAD` three ways — full `ast.dump`, a whitespace-collapsed `ast.dump` that ignores
docstring rewrapping, and a whitespace-normalised comment-token stream. Result: **zero** semantic
changes hidden inside a rewrap. Eight files carry genuine (whitespace-insensitive) AST changes, and
all eight are D12-08-shaped "restructure, never suppress" extractions of an assertion-message
subexpression into a named local — semantics-preserving. The two line-number citations that plan
`12-02` converted to symbol form (`aa4_github_app_launcher.py's PRIMARY_REASON_PRECEDENCE`,
`aa4_live_runtime.py's _all_chars_in`-based predicates) and the one in
`tests/aa4_suite_coverage_analyser.py` (`test_aa4_live_runtime_purity.py`'s
`_PHASE_TWO_IGNORED_DIRS`) all name symbols that genuinely exist — no fabricated targets. One
docstring typo was repaired in passing (`_control_as_embedded_ in_source` → `_control_as_embedded_in_source`).
The `# enforced-by:` markers are intact — no marker was split across two `#` lines. I re-derived the
16 / 9 / 3 exemption counts independently against the live tree and they reproduce exactly.

**The defects are in the enforcement machinery, not the reflow.** Two of them are fail-opens of the
kind `CLAUDE.md` § "Threat models: a mitigation must name what enforces it" exists to prevent — a
test whose docstring asserts a control the predicate does not implement:

1. `test_ruff_configuration_selects_e501` passes green against a `pyproject.toml` under which
   ruff 0.16.3 reports **zero** `E501` findings. Measured, not inferred.
2. `extend-select = ["E501"]` is a repository-wide switch, but the gate's surface is
   `git ls-files -- 'src/*.py' 'tests/*.py'` — 100 of 237 tracked `.py` files. The other 137 carry
   345 lines that ruff will now report, and no phase record addresses them.

Beyond those, the gate carries one tautological assertion, one always-passes non-vacuity control,
and three exemption predicates each broader than the class its own comment describes.

I ran nothing that mutates the tree: `git ls-files`, `git show`, `git grep`, `git diff`, one scoped
pytest run over 8 files, and `ruff --isolated` / `ruff --config` against throwaway files written
**outside** the repository. No `git clean/reset/stash/checkout --`, no `ruff --fix`, no repo-wide
`ruff check src tests`. Every Python invocation was `./.venv/Scripts/python.exe`.

## Critical Issues

### CR-01: `test_ruff_configuration_selects_e501` passes on a config where E501 is switched off

**File:** `tests/test_aa4_suite_lint.py:282-313` (predicate `_selects_e501`, lines 282-293)
**Also:** `tests/test_aa4_suite_lint.py:236-279` (`_RUFF_LINT_TABLE_SUPPRESSION_KEYS`, line 242)

**Issue:** `_selects_e501` returns `True` whenever `"E501" in lint["extend-select"]`. It reads no
other key. `_ruff_config_offenders` enumerates only `{"ignore", "per-file-ignores"}` under `lint`.
Neither predicate sees `lint.extend-ignore`, `lint.exclude`, or `lint.select`.

Measured against ruff 0.16.3 in this venv, with a config file containing only:

```toml
line-length = 100
[lint]
extend-select = ["E501"]
extend-ignore = ["E501"]
```

- `ruff check --config <that file> <a file with three real E501 lines>` → **`Found 4 errors`, none
  of them E501, exit 0.** E501 is completely disabled.
- `_ruff_config_offenders(cfg)` → `[]`
- `_selects_e501(cfg)` → `True`

Both shipped config gates report green on a configuration under which LINT-01's rule does nothing.

A second, independent bypass: `select = []` alongside `extend-select = ["E501"]` keeps E501 live but
silently drops ruff's whole default `E4`/`E7`/`E9`/`F` set (measured: the four `F821` findings on my
probe file vanish). `_selects_e501` returns `True` and `_ruff_config_offenders` returns `[]`. This
is the exact trap `test_ruff_configuration_selects_e501`'s own docstring names — *"D12-02's trap is
a bare `select` key, which silently replaces the default `E4`/`E7`/`E9`/`F` selection instead of
extending it"* — and the test does not detect it. Plan `12-01`'s one-off acceptance command
(`12-01-PLAN.md:411`) *did* assert `'select' not in r['lint']`; that assertion was not carried into
the permanent test, so the throwaway check was stronger than the shipped gate.

**Fix:** extend both predicates. `_selects_e501` must reject a config that neutralises the
selection, and the suppression-key tuple must cover ruff's actual suppression surface:

```python
_RUFF_LINT_TABLE_SUPPRESSION_KEYS: tuple[str, ...] = (
    "ignore",
    "extend-ignore",      # ruff 0.16.3: fully disables the named rule (measured)
    "per-file-ignores",
    "extend-per-file-ignores",
    "exclude",
    "extend-exclude",
)


def _selects_e501(ruff_table: dict[str, object]) -> bool:
    lint_table = ruff_table.get("lint")
    if not isinstance(lint_table, dict):
        return False
    # D12-02's named trap, now actually detected: a `select` key replaces ruff's default
    # E4/E7/E9/F set instead of extending it, so its mere presence fails this gate.
    if "select" in lint_table:
        return False
    extend_select = lint_table.get("extend-select")
    if not isinstance(extend_select, list):
        return False
    return "E501" in extend_select
```

and add a non-vacuity control that pins the fail-open shut, in the same shape the file already uses:

```python
    assert _selects_e501({"lint": {"select": [], "extend-select": ["E501"]}}) is False
    assert _ruff_config_offenders({"lint": {"extend-ignore": ["E501"]}}) == ["lint.extend-ignore"]
```

---

### CR-02: E501 is selected repository-wide, but the regression gate covers 100 of 237 tracked `.py` files

**File:** `pyproject.toml:32-33`
**Also:** `tests/test_lint_line_length_regression.py:82-89` (`_tracked_python_surface`)

**Issue:** `[tool.ruff.lint] extend-select = ["E501"]` at the project root applies to **every**
Python file ruff is pointed at. The regression gate's surface is
`git ls-files -- "src/*.py" "tests/*.py"` — measured at **100** files. The repository tracks **237**
`.py` files. The remaining **137** (overwhelmingly `scripts/*.py`) are now governed by the new rule
and gated by nothing.

Measured with the same predicate the gate uses (physical length > 100 **and** more than one
whitespace-delimited chunk, which is exactly ruff's own `is_overlong` condition — verified
empirically against ruff 0.16.3):

- **94 files** outside `src/`/`tests/` carry over-length lines
- **345 such lines** in total

Consequences:

- A plain `ruff check .` or `ruff check scripts/` — the natural invocation now that a lint config
  exists in `pyproject.toml` — fails with ~345 E501 findings. Before this phase it did not.
- `12-LINT-MEASUREMENT.md` correctly scopes every one of its commands to
  `git ls-files -- 'src/*.py' 'tests/*.py'`, so the *record* is not false. But there is no record
  anywhere in `.planning/phases/12-lint-enforcement/` that acknowledges the 137-file remainder. I
  grepped all 26 phase documents for `scripts/`, `137`, `237`, "whole repository", "entire
  repository": nothing. The three "Accepted residuals" in `12-LINT-MEASUREMENT.md:810-833` are
  docstring semantics (T-12-1b), stale prose citations (T-12-9), and the protected-worktree rule
  (T-12-4). This is a fourth, unrecorded one.
- There is no sanctioned escape hatch. `test_ruff_configuration_carries_no_repository_wide_suppression_key`
  (`tests/test_aa4_suite_lint.py:259-279`) explicitly forbids adding `exclude` or `extend-exclude`
  to `[tool.ruff]`, so narrowing the config to match the gate's surface would turn that gate red.
  The two halves of this phase's own enforcement are in direct tension.

**Fix:** pick one of three and record the choice, rather than leaving the config's reach and the
gate's reach silently unequal:

1. **Narrow the config to the enforced surface.** Add `[tool.ruff.lint.per-file-ignores]` scoped to
   `"scripts/*.py" = ["E501"]` — and widen the CR-01 predicate above to allow that one entry by
   exact match while still rejecting any other, so the exemption is pinned rather than blanket.
2. **Widen the gate to the config's reach.** Change the pathspec to `git ls-files -- '*.py'` and
   disposition the 345 lines in writing, the way the 12 in `src/`/`tests/` already are.
3. **Record it as a fourth accepted residual** in `12-LINT-MEASUREMENT.md` § Accepted residuals,
   naming the count, naming that `ruff check .` now fails, and naming what would have caught it.

Whichever is chosen, add an executable statement of the boundary so it cannot drift:

```python
def test_the_gate_surface_and_the_ruff_config_reach_agree() -> None:
    """The set of tracked .py files E501 applies to, minus the set this gate sweeps, must be
    exactly the dispositioned remainder -- never an unmeasured silence."""
    all_tracked = set(_git_ls_files("*.py"))
    gated = _tracked_python_surface()
    ungated = all_tracked - gated
    assert len(ungated) == _PINNED_UNGATED_COUNT, (
        f"E501 applies to {len(ungated)} tracked .py file(s) this gate does not sweep; "
        f"the pinned, dispositioned count is {_PINNED_UNGATED_COUNT}"
    )
```

## Warnings

### WR-01: The D12-20 exemption matches a `def` prefix, so a signature of any length is exempt

**File:** `tests/test_lint_line_length_regression.py:192-195`, `259-274`

**Issue:** `_is_exempt_line` exempts a line when
`stripped.startswith(f"def {name}(")`. The justification — recorded at lines 104-111 and asserted by
`test_the_irreducible_line_exemptions_are_still_load_bearing` — is that the **minimal zero-parameter
form** `def <name>():` already exceeds 100 columns. But nothing ties the exempted line to that
minimal form. Driving the shipped predicate:

```
len = 177, exempt = True
def test_the_envelope_boundary_field_read_set_collector_reports_a_dynamic_key_rather_than_dropping_it(alpha, beta, gamma, delta, epsilon, zeta, eta, theta, iota, kappa) -> None:
```

The load-bearing test only asserts `f"def {name}(" in source` and then does arithmetic on the *name*,
never on the line actually present in the file. So a future edit that adds ten parameters to one of
these three signatures inherits an exemption granted for a completely different reason, with both
tests green.

**Fix:** exempt the minimal form specifically, and assert the file carries the minimal form.

```python
    if path == _D12_20_IRREDUCIBLE_FILE:
        for name in _D12_20_IRREDUCIBLE_TEST_NAMES:
            if stripped == f"def {name}():":   # exact minimal form, not a prefix
                return True
```

and in `test_the_irreducible_line_exemptions_are_still_load_bearing`, replace the substring check:

```python
        assert f"def {name}():" in source.splitlines(), (
            f"D12-20 exempt name is no longer in its minimal zero-parameter form: {name}"
        )
```

---

### WR-02: The `# enforced-by:` "shortest legal form" check is not load-bearing

**File:** `tests/test_lint_line_length_regression.py:307-313`

**Issue:**

```python
token = stripped.split("enforced-by:", 1)[1].strip()
shortest_legal_form_length = len("#enforced-by:") + len(token)
assert shortest_legal_form_length > 100
```

`token` is *everything* after `enforced-by:`, not the substring `_ENFORCED_BY_MARKER_PATTERN`
actually matched. Because the pattern uses `.match()` (anchored at the start only, unanchored at the
end), any trailing prose is both (a) carried into the exemption and (b) counted into the
"irreducible" length. Driving the shipped code:

```
line length 279, _is_exempt_line -> True
shortest_legal_form_length computed by the gate -> 276   (> 100, assertion passes)
```

So the assertion that proves the exemption is "genuinely irreducible" is satisfied by appending
words to the line — the opposite of what its docstring claims ("proving the line genuinely cannot be
brought under the limit as a comment, not merely that it happens not to be today").

**Fix:** measure the matched marker, not the remainder of the line, and require the marker to be the
whole line.

```python
    for location, stripped in marker_lines:
        match = _ENFORCED_BY_MARKER_PATTERN.match(stripped)
        assert match is not None and match.group(0) == stripped, (
            f"{location}: the enforced-by marker line carries text beyond the marker itself, "
            f"so its length is not evidence of irreducibility: {stripped!r}"
        )
        citation = match.group(0).split("enforced-by:", 1)[1].strip()
        shortest_legal_form_length = len("#enforced-by:") + len(citation)
        assert shortest_legal_form_length > 100, ...
```

---

### WR-03: Both shape-based exemption classes are pinned by count only, so a substitution is invisible

**File:** `tests/test_lint_line_length_regression.py:144-149`, `165-170`, `222-228`, `301-305`

**Issue:** `_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9` and `_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16`
are cardinality pins. They fire on growth (10th marker, 17th single-token line) and on shrinkage.
They do **not** fire when one member leaves and a different one arrives in the same commit. Both
exemptions match by shape and are scoped to nothing (line 187: *"class 2 is recognised by the
marker's shape, scoped to nothing (the shape itself is the scope)"*), so the replacement need not be
in the same file or serve the same purpose.

The docstrings overstate what the pins buy: line 144 says a tenth marker line *"cannot be silently
absorbed"* and line 167 says a future single-token line *"cannot be silently absorbed"*. True for
growth; false for substitution, which is the likelier failure mode during a future refactor.

**Fix:** pin identity, not just cardinality — the file already has the right shape for this in
`_D12_20_IRREDUCIBLE_TEST_NAMES` (exempt by name) and in `test_aa4_suite_lint`'s
`_PRE_EXISTING_RUFF_SUPPRESSIONS` (exempt by `(file, code)` pair).

```python
# The nine marker citations Q12-A's accept-nine covers, by (file, cited-test) pair -- so one
# marker leaving and a different one arriving cannot net out to nine.
_Q12A_EXEMPT_MARKER_CITATIONS: frozenset[tuple[str, str]] = frozenset({
    ("src/hayes_verify/portfolio_certification_gate.py",
     "tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters"),
    ...  # all nine
})
assert len(_Q12A_EXEMPT_MARKER_CITATIONS) == _PINNED_ENFORCED_BY_EXEMPT_COUNT
```

and assert set equality in `test_the_enforced_by_marker_exemptions_are_still_load_bearing` rather
than length equality. Apply the same treatment to the 16 single-token lines (a
`frozenset[tuple[str, str]]` of `(file, line-text)` is enough; line numbers must stay out of it, per
the file's own stated principle).

---

### WR-04: Tautological assertion — `d8_population <= tracked` cannot fail

**File:** `tests/test_lint_line_length_regression.py:337-339`

**Issue:**

```python
d8_population = {entry for entry in tracked if "d8_" in entry.rsplit("/", 1)[-1]}
assert len(d8_population) == 6, ...
assert d8_population <= tracked, "d8_* population is not fully inside the tracked surface"
```

`d8_population` is constructed *by comprehension over* `tracked`. It is a subset of `tracked` by
construction; the assertion is unfalsifiable. It is presented as half of LINT-03's coverage claim
("W6's own `d8_*` population must be (a) inside this gate's derived surface"), so an always-true
statement is standing in for one of the two legs of the phase's headline claim. The other leg
(`not (d8_population & aa4_lint_surface)`) is real.

**Fix:** derive the `d8_*` population independently of `tracked`, then test membership — that is the
only version of this assertion that can fail.

```python
    d8_names = {
        "d8_closure_structural_map.py", "test_d8_closure_structural_map.py",
        "test_d8_closure_checkpoint_d4_15.py", "test_d8_closure_checkpoint_d5_13.py",
        "test_d8_closure_records.py", "test_d8_closure_interpreter_binding.py",
    }
    assert len(d8_names) == 6
    d8_population = {f"tests/{name}" for name in d8_names}
    missing = d8_population - tracked
    assert not missing, f"W6's d8_* population is not inside this gate's surface: {sorted(missing)}"
```

---

### WR-05: Always-passes non-vacuity control on the set-difference leg

**File:** `tests/test_lint_line_length_regression.py:350-353`

**Issue:**

```python
synthetic_outside = {"tests/not_in_the_aa4_surface_at_all.py"} - aa4_lint_surface
assert synthetic_outside
```

`_derive_aa4_lint_surface()` only ever returns paths whose basename matches `aa4_*.py` or
`test_aa4_*.py`, or that live under `tests/fixtures/aa4_*/`. `tests/not_in_the_aa4_surface_at_all.py`
matches none of those and structurally cannot be a member, so the difference is non-empty on every
possible input. This is one of the "mandatory non-vacuity control" legs the phase's own
`12-PATTERNS.md` § 3½ Shape A requires, and it does not discriminate — it proves only that Python's
`-` operator exists.

**Fix:** make the control two-sided, so it fails if the operand relationship inverts:

```python
    # Non-vacuity, mandatory: the same operation must yield empty for a real member and
    # non-empty for a non-member -- discrimination in both directions.
    a_real_member = next(iter(aa4_lint_surface))
    assert not ({a_real_member} - aa4_lint_surface)
    assert {"tests/not_in_the_aa4_surface_at_all.py"} - aa4_lint_surface
```

---

### WR-06: `len()`-based measurement diverges from ruff's display-width measurement (latent fail-open)

**File:** `tests/test_lint_line_length_regression.py:92-101`

**Issue:** `_over_length_line_numbers` compares `len(line)` — a count of Unicode code points —
against 100. Ruff's E501 compares *display width*: tabs expand to the configured indent width, and
East-Asian-wide characters count as 2 columns. Measured against ruff 0.16.3:

| line | `len()` | ruff |
|---|---|---|
| 6 tabs + `x = "<84 a's>"` | 96 | `E501 Line too long (114 > 100)` |

The gate stays silent on a line ruff reports at 114 columns. The gate would therefore go green on a
tree that `ruff check` fails — the opposite direction from what a regression gate should err in.

This is currently **latent**: `git grep -l -P "\t" -- 'src/*.py' 'tests/*.py'` returns nothing, so
no line in the surface contains a tab today. But nothing prevents one, and the gate is the thing
that is supposed to notice.

**Fix:** either measure width, or pin the assumption that makes `len()` sufficient. The second is
cheaper and self-documenting:

```python
def test_the_swept_surface_contains_no_tab_or_wide_character() -> None:
    """`_over_length_line_numbers` counts code points; ruff counts display columns. The two
    agree only while every swept line is tab-free and single-width. Pinned here so the day that
    stops being true this gate turns red rather than silently under-reporting (measured: a
    6-tab, 96-code-point line is 114 columns to ruff 0.16.3)."""
    import unicodedata
    offenders = []
    for entry in sorted(_tracked_python_surface()):
        for number, line in enumerate(
            (REPO_ROOT / entry).read_text(encoding="utf-8").splitlines(), start=1
        ):
            if "\t" in line or any(unicodedata.east_asian_width(c) in "WF" for c in line):
                offenders.append(f"{entry}:{number}")
    assert not offenders, f"code-point count no longer equals display width at: {offenders}"
    # Non-vacuity, mandatory: the same predicate must fire on a synthetic tabbed line.
    assert "\t" in "\tx"
```

---

### WR-07: `git ls-files` runs with no timeout and an inherited environment that can redirect the swept surface

**File:** `tests/test_lint_line_length_regression.py:82-87`

**Issue:**

```python
result = subprocess.run(
    ["git", "ls-files", "--", "src/*.py", "tests/*.py"],
    cwd=str(REPO_ROOT),
    capture_output=True,
    check=True,
)
```

No `timeout`, no rebuilt `env`. The docstring (lines 78-81, and lines 24-30 of the module docstring)
argues explicitly against copying `_scratch_git`'s hardening, on the grounds that this is *"one
read-only, non-network, local-index call issuing a verb with no hook surface."* That argument
addresses the `core.fsmonitor` hook-execution vector. It does not address the two things the omitted
options actually guard here:

- **`timeout`.** A blocked index read (a stale `index.lock`, a network-mounted worktree, a hung
  credential or filter process) hangs the whole pytest run indefinitely, with no diagnostic. The
  hardened sibling this file cites passes `timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS`
  (`tests/test_stream_mutation_proof.py:145-149`) for exactly this reason, not for the hook reason.
- **`env`.** With the ambient environment inherited, `GIT_INDEX_FILE`, `GIT_DIR`,
  `GIT_WORK_TREE`, `GIT_CONFIG_GLOBAL` and `GIT_CEILING_DIRECTORIES` all redirect *which index
  defines the swept surface*. A smaller index yields a smaller surface; the sweep then passes while
  covering less than it claims. `assert surface` (line 207) catches only the empty case, not a
  reduced one.

This matters more than usual here because the surface derivation **is** the gate — everything
downstream sweeps whatever this returns.

**Fix:**

```python
    result = subprocess.run(
        ["git", "ls-files", "--", "src/*.py", "tests/*.py"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        check=True,
        env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
        timeout=30,
    )
```

and pin the floor so a redirected or truncated index is loud rather than quiet — reusing the
`>= 52` floor precedent this file already cites from plan `10-09`:

```python
    assert len(surface) >= 100, (
        f"tracked Python surface shrank to {len(surface)}; the gate would sweep less than it claims"
    )
```

---

### WR-08: `test_the_lint_config_pin_file_imports_no_subprocess` does not close "exactly that gap"

**File:** `tests/test_lint_line_length_regression.py:382-419`

**Issue:** The docstring claims this test closes the gap left by
`test_suite_wide_network_capable_imports_are_confined` — *"it cannot catch a genuine new import
paired with a matching widening — this test closes exactly that gap."* `_imported_top_level_modules`
is a static walk over `ast.Import` / `ast.ImportFrom` nodes. It does not see:

- `importlib.import_module("subprocess")`
- `__import__("subprocess")`
- `getattr(importlib.import_module("sub" + "process"), "run")`

`tests/test_aa4_suite_lint.py`'s sanctioned network-capable-import entry is precisely
`frozenset({"importlib"})` — so the one dynamic-import mechanism that defeats this check is the one
module the file is already permitted to import. The check is worth keeping; the "exactly that gap"
claim is not accurate, and under `CLAUDE.md` § "What does not satisfy it" an overstated claim about
a control is itself the defect.

**Fix:** either widen the predicate to cover dynamic imports, or narrow the claim to what it proves.
Narrowing is honest and cheap:

```python
    """D12-19's consequence: `tests/test_aa4_suite_lint.py` (the LINT-01 config pin file) must
    carry no *static* `subprocess` import, so its sanctioned network-capable-import entry can
    remain `frozenset({"importlib"})`.

    **Stated bound, not a silent gap:** this is an `ast` walk over `Import`/`ImportFrom` nodes
    only. A dynamic `importlib.import_module("subprocess")` is invisible to it, and `importlib`
    is that file's one sanctioned import -- so this test narrows the gap the shipped
    exact-equality assertion leaves, it does not close it.
    """
```

If closing it is wanted, add to the same test:

```python
    source = pin_file.read_text(encoding="utf-8")
    assert "import_module" not in source and "__import__" not in source, (
        "D12-19: the config pin file must reach no module dynamically either"
    )
```

---

### WR-09: The single-token carve-out's documentation describes a far narrower class than the predicate implements

**File:** `tests/test_lint_line_length_regression.py:39-53`, `151-179`

**Issue:** The module docstring characterises this class as *"a quoted string or a bare identifier
with no other syntax on the physical line — sitting inside a docstring paragraph or a bracketed
multi-line literal."* The predicate is:

```python
def _is_single_unsplittable_token(line_text: str) -> bool:
    return len(line_text.split()) == 1
```

There is no "quoted string or bare identifier" test, and no "inside a docstring or bracketed
literal" test. Driving the shipped predicate:

```
len = 141, _is_exempt_line -> True
_v=_helper(_arg0,_arg1,_arg2,_arg3,_arg4,_arg5,_arg6,_arg7,_arg8,_arg9,_arg10,...,_arg19)
```

— arbitrary executable code at statement level, exempt.

**This is not a divergence from ruff.** I verified against ruff 0.16.3 that ruff's `is_overlong`
returns no diagnostic for any physical line with fewer than two whitespace-delimited chunks,
including that exact `_v=_helper(...)` line. So the *behaviour* is correct and the gate genuinely
agrees with ruff. The defect is that the documentation a future maintainer reads — when the pin
moves off 16 and they must decide whether the 17th line is legitimate — describes a class that would
exclude the very shape the predicate admits. Combined with WR-03 (count-only pinning), a future
whitespace-free code line joining this class reads as sanctioned by a rule that does not sanction it.

**Fix:** state the real rule and cite the measurement:

```
A third class exists for a different reason: it is not debt at all. A physical line that reduces,
after `.split()`, to fewer than two whitespace-delimited chunks is never reported as E501 by ruff
at all -- `is_overlong` returns early on it, unconditionally, regardless of what the chunk
contains or where in the file it sits. Measured against ruff 0.16.3 this session: a 141-column
`_v=_helper(_arg0,...,_arg19)` at statement level draws no E501. Sixteen tracked lines have this
shape today (`12-RESEARCH.md` Q1 enumerates them; every one happens to be a quoted path or test
name inside a docstring or a bracketed literal, but that is an observation about today's tree, not
the rule). Exempting this shape is what makes this pure-Python sweep agree with what ruff actually
enforces.
```

---

### WR-10: Review scope covered 17 of the 54 source files this phase changed

**File:** N/A — scoping of `12-REVIEW.md`'s own inputs

**Issue:** `git diff --name-only e5f589eb6e..HEAD -- 'src/*.py' 'tests/*.py'` returns **54** files.
The `<config>` block supplied **17**. I extended the mechanical AST / string-constant /
comment-token comparison to all 54 (results in the Summary), which is what lets me say the reflow is
clean — but 37 files got no line-by-line read.

Of the **8** files carrying genuine, whitespace-insensitive AST changes, **6 were outside the
supplied list**:

- `tests/test_aa4_run_orchestration.py`
- `tests/test_aa4_suite_credential_sweep.py`
- `tests/test_aa4_suite_offline.py`
- `tests/test_d8_closure_structural_map.py`
- `tests/test_stream_mutation_proof.py`
- `tests/test_stream_portfolio_envelope_schema.py`

Every one is a semantics-preserving extraction of an assertion-message subexpression into a named
local (or, in `test_stream_portfolio_envelope_schema.py`, a repeated path literal into
`_CPP3_ARTIFACT_PATH`). One behavioural note worth recording: hoisting a subexpression out of an
`assert`'s f-string message makes it **eagerly evaluated on every run** rather than only on failure.
All the hoisted expressions here are pure set/dict comprehensions over already-materialised data, so
there is no correctness consequence — but that is a property of these six instances, not of the
transformation in general.

**Fix:** when re-reviewing, pass the full 54-file list, or scope explicitly from the phase's own
commit range as `CLAUDE.md` § "Trusting the code-review git-diff fallback" instructs:

```
git diff --name-only e5f589eb6e..HEAD -- 'src/*.py' 'tests/*.py' 'pyproject.toml'
```

## Info

### IN-01: The new gate adds fresh `module.py:NNN` citations into files the same phase moved lines in

**File:** `tests/test_lint_line_length_regression.py:24-25`, `29`, `252`

**Issue:** `12-LINT-MEASUREMENT.md:820-828` records stale `module.py:NNN` prose citations as accepted
residual T-12-9, noting *"reflowing a cited-to file shifts its line numbers with nothing to notice
the resulting staleness."* The file that closes the phase then adds four more of them:
`tests/test_stream_mutation_proof.py:131-149`, `tests/test_stream_git_object_provider.py:385-386`,
`tests/test_aa4_suite_lint.py:146-167`. All three target files were modified by this phase.

I verified all four are **currently accurate** (`_scratch_git` is at 131-149; `_git` is at 385-386,
having moved from 380 during this phase; `_glob_segment_match` is at 146-167). So this is drift risk,
not present error — but it is drift risk added to a residual the phase itself named, in the one new
file the phase produced.

**Fix:** use the symbol form plan `12-02` adopted for the two citations it repaired —
`` `_scratch_git`'s hardening in `tests/test_stream_mutation_proof.py` `` rather than `:131-149`.

---

### IN-02: T-12-9's description of the repaired subset is narrower than what actually moved

**File:** `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md:826-828`

**Issue:** The residual says plan `12-02` *"repaired the subset whose targets its own edits moved."*
`tests/aa4_suite_coverage_analyser.py:134` and `:137` cite `aa4_run_orchestration.py:404` and `:415`
for `ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED` / `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED`. Those
targets sat at 413/424 before this phase and at 414/425 after it — they moved, and were not
repaired. (They were already stale by ~9 lines beforehand, so the practical impact is nil.)

The residual's closing sentence — *"the rest is out of LINT-01/02/03's stated scope and is Phase
14's tech-debt-triage territory"* — does disposition them. Only the characterisation of the repaired
subset is imprecise.

**Fix:** reword to "repaired the two citations plan `12-02` identified; other citations into
`aa4_run_orchestration.py` also shifted by one line and are left to Phase 14 with the rest."

---

### IN-03: The limit `100` is hardcoded in four places rather than derived from `[tool.ruff] line-length`

**File:** `tests/test_lint_line_length_regression.py:92` (default arg), `234-235`, `271`, `310`

**Issue:** If `[tool.ruff] line-length` ever changes, this gate keeps enforcing 100 with no
indication that the two have parted company. The coupling is real but implicit. (It is not
unguarded: `test_ruff_configuration_carries_no_repository_wide_suppression_key`
(`tests/test_aa4_suite_lint.py:269`) pins `line-length == 100` in a different file — so a change
turns *that* test red. The reader of this file has no way to know that.)

**Fix:** a module-level `_LINE_LENGTH_LIMIT: int = 100` with a one-line comment naming
`test_ruff_configuration_carries_no_repository_wide_suppression_key` as the pin that keeps it
honest, used in all four places.

---

### IN-04: The over-length sweep loop is duplicated between two tests, with a per-line re-split

**File:** `tests/test_lint_line_length_regression.py:209-219` and `292-299`

**Issue:** `test_the_enforced_by_marker_exemptions_are_still_load_bearing` reimplements the sweep
from `test_no_tracked_python_file_carries_an_over_length_line`, and calls `text.splitlines()` inside
the per-over-length-line loop (line 296) rather than once per file (line 213). The two copies can
drift; if the exemption logic is changed in one place only, the count pin and the sweep would
disagree.

**Fix:** extract one helper both call —
`_over_length_lines(entry: str) -> list[tuple[int, str]]` — and drive both tests from it.

---

### IN-05: Function-local `import ast`

**File:** `tests/test_lint_line_length_regression.py:387`

**Issue:** `_imported_top_level_modules` imports `ast` inside its body while the file's other four
imports sit at module level. There is a plausible reason (keeping the module's own import closure
minimal, which matters to `test_this_gate_file_is_outside_the_aa4_suite_surface`) but it is not
stated, and `_imported_top_level_modules` itself would report `ast` for this file either way — the
walk finds `ast.Import` nodes regardless of nesting.

**Fix:** move to module level, or add a one-line comment naming the constraint it serves.

---

### IN-06: `pyproject.toml` has no blank line between the pytest and ruff tables

**File:** `pyproject.toml:28-29`

**Issue:** `addopts = "--basetemp=.pytest-temp"` is followed immediately by `[tool.ruff]` with no
separating blank line, while every other table in the file is separated. Pre-existing (not
introduced by this phase's three-line addition, which is correctly spaced), and cosmetic — noted only
because it makes `[tool.ruff]` read as part of `[tool.pytest.ini_options]` at a glance.

**Fix:** insert a blank line before `[tool.ruff]`. Note that `pyproject.toml` is inside
`_EXTENDED_PIN_PATHS` (`tests/test_aa4_suite_lint.py:740`), so any edit must be deliberate.

---

### IN-07: The reflow split a prose `file.py::test_name` citation across two comment lines

**File:** `src/hayes_verify/stream_portfolio_reader.py:125-126`

**Issue:** Before: one line reading
`# tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`.
After: `# tests/test_stream_portfolio_reader.py::` / `# test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`.
A grep for the full nodeid in this file now returns one hit instead of two.

**Not flagged as a defect** for three reasons, recorded so a future reader does not re-raise it:

1. The load-bearing `# enforced-by:` marker at line 134 is **intact** and carries the same citation
   in full; `tests/test_portfolio_enforced_claim_gate.py` parses that marker, not this prose, and it
   passes (verified: 203 tests green across the six source-text-reading gate files).
2. The split form is an established repository convention — `git grep -E "\.py::\s*$"` finds **28**
   pre-existing instances at the review base, in eight files this phase never touched.
3. `12-LINT-MEASUREMENT.md` § Accepted residuals (T-12-1b) explicitly disposes of prose-meaning
   effects of the rewrap.

**Fix:** none required. If the convention is ever revisited, the natural target is a gate that
resolves prose `file.py::test` citations the way `test_portfolio_enforced_claim_gate` already
resolves marker citations — which is Phase 14 territory per `12-CONTEXT.md` § Deferred Ideas.

---

_Reviewed: 2026-09-06_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
