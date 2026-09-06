---
phase: 12-lint-enforcement
reviewed: 2026-09-06T12:00:00Z
depth: standard
files_reviewed: 2
files_reviewed_list:
  - tests/test_aa4_suite_lint.py
  - tests/test_lint_line_length_regression.py
findings:
  critical: 5
  warning: 7
  info: 6
  total: 18
status: issues_found
---

# Phase 12 gap-closure: Code Review Report

**Reviewed:** 2026-09-06
**Depth:** standard
**Files Reviewed:** 2
**Status:** issues_found

> **Scope note.** This report reviews `tests/test_aa4_suite_lint.py` and
> `tests/test_lint_line_length_regression.py` after gap-closure plans `12-11`, `12-12` and `12-13`.
> It does **not** replace `12-REVIEW.md`, which remains the governance record for the earlier round.
> Finding ids here use the `GR-` (critical) / `GW-` (warning) / `GI-` (info) prefixes so they can
> never be confused with that file's `CR-`/`WR-`/`IN-` ids.

## Summary

The three gap-closure plans did close the specific holes they named. I re-drove each closed finding
against the shipped code and confirmed it: `_selects_e501` now rejects `select`/`extend-ignore`
(CR-01); `_is_exempt_line` pins the D12-20 form by exact equality and a parameterised signature is no
longer exempt (WR-01); the `enforced-by` whole-line match is enforced (WR-02); both shape classes now
carry identity pins with `Counter`-based multiset diffing (WR-03); `_W6_D8_BASENAMES` is declared
independently of `tracked` (WR-04); the AA4-surface control is two-sided (WR-05); the tab/wide-char
pin exists (WR-06); `_git_ls_files` carries `timeout=30`, a `GIT_`-stripped `env` and a `>= 100`
floor (WR-07); the WR-08 claim is narrowed and a dynamic-import source check added; WR-09's prose is
corrected. All 18 tests in the two files pass in 2.79s
(`./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py tests/test_lint_line_length_regression.py`).

**That is the whole of the good news.** Every finding below is a fail-open that leaves those same 18
tests green. Five of them I reproduced against ruff 0.16.3 in this venv and then drove through the
shipped predicates directly:

1. A `.ruff.toml` at the repository root **completely overrides** `[tool.ruff]` in `pyproject.toml`.
   Both config gates read `pyproject.toml` only and stay green while E501 is off repository-wide.
   Measured: `All checks passed!` on a file with a 129-column line.
2. `[tool.ruff.lint.pycodestyle] max-line-length = 500` disables E501 up to 500 columns while
   `line-length = 100` and `extend-select = ["E501"]` stay exactly as pinned. Driven through the
   shipped code: `_ruff_config_offenders(cfg) -> []`, `_selects_e501(cfg) -> True`. This is CR-01's
   own defect class, still open after CR-01's fix.
3. Ruff honours **whitespace-separated** `noqa` codes. `_NOQA_DIRECTIVE`'s codes group accepts only
   comma-separated codes, so `# noqa: BLE001 SIM103` scans as `{"BLE001"}` — an already-pinned pair —
   while ruff suppresses both. Measured both halves.
4. The suppression pin compares **sets of `(file, code)` pairs**, so multiplicity is lost. The AA4
   surface carries **22 live suppression directives** today against **10 pinned pairs**. Twelve
   suppressions are already invisible to the gate that claims to pin "the *complete* set found on
   disk."
5. `str.splitlines()` splits on `\x0c`, `\x0b`, `\x85`, `\u2028` and `\u2029`; ruff splits only on
   `\n`/`\r\n`/`\r`. A 147-column source line containing one form feed is reported by ruff as
   `E501 Line too long (146 > 100)` and by `_over_length_line_numbers` as `[]`.

Beyond those: the two assertions the new `test_the_gate_surface_and_the_ruff_config_reach_agree`
labels *"the executable statement of the boundary itself"* are set-theoretic tautologies, and
`tokenize.TokenizeError` — named in an `except` clause — does not exist in Python 3.12.10.

**Method / repository constraints.** Every Python invocation was `./.venv/Scripts/python.exe`. Every
ruff invocation was `--isolated` or run inside a throwaway project written **outside** the
repository, under the session scratchpad. No `git clean/reset/stash/checkout --`, no `ruff --fix`, no
repo-wide `ruff check src tests`. The only repository writes were none: this was read-only apart from
one scoped pytest run with `--basetemp` redirected outside the tree (per the known fixed-basetemp
collision hazard). The `git ls-files` recomputation reproduced the pinned `345`/`94`/`137`/`100`
figures exactly.

## Narrative Findings (AI reviewer)

### Critical Issues

#### GR-01: A root `.ruff.toml` overrides `[tool.ruff]` entirely; both config gates read only `pyproject.toml`

**File:** `tests/test_aa4_suite_lint.py:271-299` (`test_ruff_configuration_carries_no_repository_wide_suppression_key`), `326-352` (`test_ruff_configuration_selects_e501`)

**Issue:** Both tests open exactly one file:

```python
pyproject_path = REPO_ROOT / "pyproject.toml"
with pyproject_path.open("rb") as handle:
    config = tomllib.load(handle)
ruff_table = config["tool"]["ruff"]
```

Ruff resolves configuration from the **nearest** `.ruff.toml` / `ruff.toml` / `pyproject.toml`, and a
`.ruff.toml` in the same directory **takes precedence over `pyproject.toml`'s `[tool.ruff]`
entirely** — it is not merged. Measured in this venv (ruff 0.16.3), in a throwaway project outside
the repository:

```
probe_ruff_toml/pyproject.toml   [tool.ruff] line-length = 100
                                 [tool.ruff.lint] extend-select = ["E501"]
probe_ruff_toml/.ruff.toml       line-length = 100
                                 [lint] extend-select = []
probe_ruff_toml/m.py             one 129-column line

$ ruff check .
All checks passed!
```

`[tool.ruff]` is untouched, so `_selects_e501` returns `True`, `_ruff_config_offenders` returns `[]`,
and the `line-length == 100` pin holds. Both gates are green and E501 is off for the whole
repository. The same works one level down: `tests/.ruff.toml` disables E501 for `tests/` alone.

Nothing else in the tree notices. `git grep -n -i "ruff\.toml"` across `tests/`, `src/` and
`pyproject.toml` returns **zero** hits — no gate anywhere is aware the file can exist.
`_EXTENDED_PIN_PATHS` (`tests/test_aa4_suite_lint.py:778-800`) only asserts pinned paths still
*exist*; it cannot notice a new one arriving. `test_pytest_configuration_is_unmodified...` walks the
tree for `conftest.py` only.

This defeats LINT-01's stated control directly. The docstring at
`tests/test_aa4_suite_lint.py:61-65` claims *"so a later addition that suppresses rules for the whole
repository with no comment anywhere cannot arrive undetected."*

**Fix:** assert the absence of every competing config file, using the same "vacuous absence" guard
the conftest walk already uses:

```python
_COMPETING_RUFF_CONFIG_NAMES: tuple[str, ...] = (".ruff.toml", "ruff.toml")


def test_no_competing_ruff_configuration_file_exists() -> None:
    """Ruff resolves the *nearest* config file, and a `.ruff.toml`/`ruff.toml` takes precedence
    over `[tool.ruff]` in `pyproject.toml` entirely rather than merging with it (measured, ruff
    0.16.3: a root `.ruff.toml` carrying `[lint] extend-select = []` reports zero E501 findings on
    a 129-column line while `[tool.ruff]` still reads exactly as pinned). Both config gates above
    read `pyproject.toml` alone, so this absence is what makes them mean anything.
    """
    visited = 0
    hits: list[str] = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = [d for d in dirnames if d not in _IGNORED_DIRS]
        visited += 1
        for name in _COMPETING_RUFF_CONFIG_NAMES:
            if name in filenames:
                hits.append((Path(dirpath) / name).as_posix())
    assert visited > 1, "competing-config search walked no subdirectories -- vacuous absence"
    assert not hits, f"a ruff config file that overrides [tool.ruff] exists: {hits}"

    # Non-vacuity, mandatory: the same membership predicate must fire on a synthetic filename set.
    assert any(name in {"README.md", ".ruff.toml"} for name in _COMPETING_RUFF_CONFIG_NAMES)
```

---

#### GR-02: `[tool.ruff.lint.pycodestyle] max-line-length` disables E501 with both config gates green

**File:** `tests/test_aa4_suite_lint.py:239-254` (the two key tuples), `301-323` (`_selects_e501`)

**Issue:** CR-01's fix widened `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` to six *rule-selection* keys and
taught `_selects_e501` about `select` and the offender list. It did not consider that E501's
threshold is a separate setting. `[tool.ruff.lint.pycodestyle] max-line-length` overrides
`line-length` **for E501 only** — `line-length` continues to govern formatting, so the pinned
`line-length == 100` assertion is untouched.

Measured, throwaway project outside the repository, ruff 0.16.3:

```toml
[tool.ruff]
line-length = 100
[tool.ruff.lint]
extend-select = ["E501"]
[tool.ruff.lint.pycodestyle]
max-line-length = 500
```

```
$ ruff check .          # m.py carries one 129-column line
All checks passed!
```

Driven through the shipped predicates on the equivalent dict:

```
cfg = {"line-length": 100,
       "lint": {"extend-select": ["E501"], "pycodestyle": {"max-line-length": 500}}}
_ruff_config_offenders(cfg) -> []
_selects_e501(cfg)          -> True
cfg.get("line-length") == 100 -> True
```

All three shipped assertions pass on a configuration under which LINT-01's rule fires on nothing
under 500 columns. This is exactly CR-01's finding — *"passes green against a `pyproject.toml` under
which ruff 0.16.3 reports zero E501 findings"* — reproduced through a key the widened tuples do not
enumerate. `_selects_e501`'s docstring claims it tests *"whether a `[tool.ruff]`-shaped dict actually
enforces E501, not merely names it."*

**Fix:** the threshold is part of "actually enforces E501". Pin it in `_selects_e501` rather than
adding another entry to a suppression-key tuple, so the predicate and its inline controls stay the
single source of truth:

```python
def _selects_e501(ruff_table: dict[str, object]) -> bool:
    ...
    # E501's threshold is `line-length` unless `[tool.ruff.lint.pycodestyle] max-line-length`
    # overrides it -- measured (ruff 0.16.3): max-line-length = 500 alongside an untouched
    # `line-length = 100` and `extend-select = ["E501"]` reports zero findings on a 129-column
    # line. A rule whose threshold has been raised is named, not enforced.
    pycodestyle_table = lint_table.get("pycodestyle")
    if isinstance(pycodestyle_table, dict) and "max-line-length" in pycodestyle_table:
        return False
    extend_select = lint_table.get("extend-select")
    ...
```

with the matching two-directional control beside the existing CR-01 ones:

```python
    assert _selects_e501(
        {"line-length": 100,
         "lint": {"extend-select": ["E501"], "pycodestyle": {"max-line-length": 500}}}
    ) is False
```

---

#### GR-03: `_NOQA_DIRECTIVE` accepts only comma-separated codes; ruff also honours whitespace-separated ones

**File:** `tests/test_aa4_suite_lint.py:373-377` (`_NOQA_DIRECTIVE`), `568-596` (`test_the_only_ruff_suppression_is_the_documented_one`)

**Issue:** The codes group is

```
(?:\s*:\s*(?P<codes>[A-Za-z]+[0-9]+(?:\s*,\s*[A-Za-z]+[0-9]+)*))?
```

— a first code token, then *only* comma-separated continuations. Ruff parses a `noqa` code list
separated by commas **and/or whitespace**. Measured, ruff 0.16.3, `--isolated --select E501
--line-length 100`:

| file | content | result |
|---|---|---|
| `t_ws_ctrl.py` | 126-col line `# noqa: BLE001` | `E501 Line too long (126 > 100)` |
| `t_ws_second.py` | 126-col line `# noqa: BLE001 E501` | **no E501 reported** |

The control proves it is the whitespace-separated second token doing the suppressing, not the first.

Now drive the shipped scanner on the same shape, against the real in-tree suppression style:

```
_noqa_codes_in_source(
    "        except Exception as exc:  # noqa: BLE001 SIM103 -- classify, never propagate"
) -> {'BLE001'}
```

**The concrete defeat:** change `src/hayes_verify/aa4_git_object_provider.py:259` from

```python
            except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
```

to

```python
            except Exception as exc:  # noqa: BLE001 SIM103 -- classify, never propagate (D-05)
```

Ruff now suppresses SIM103 on that line. `_find_ruff_suppressions` reports
`("src/hayes_verify/aa4_git_object_provider.py", "BLE001")` — a pair already in
`_PRE_EXISTING_RUFF_SUPPRESSIONS` — so `found == set(_DOCUMENTED_RUFF_SUPPRESSIONS)` holds and
`test_the_only_ruff_suppression_is_the_documented_one` stays **green**. Its docstring: *"'passes
clean' must not come to mean 'everything inconvenient was suppressed'."*

Note this was *introduced* by the WR-G06 gap-closure narrowing. The module docstring at lines 46-48
describes the narrowing as a fix — *"A rule code is matched as a code token ... never as a slurped
span, so a rationale written with no punctuation separator yields the real code rather than the whole
sentence"* — and the inline control at lines 624-626 pins exactly the wrong side of it:
`_assemble_directive("noqa: SIM103 deliberately uniform shape")` is asserted to yield `{"SIM103"}`.
Under ruff's own parser the tokens after the whitespace *are* candidate codes; the control encodes
the assumption that they are prose.

**Fix:** allow whitespace as a separator, and stop at the first non-code token rather than requiring
a comma:

```python
_NOQA_DIRECTIVE = re.compile(
    r"#\s*(?:(?P<prefix>ruff|flake8)\s*:\s*)?noqa"
    r"(?:\s*:\s*(?P<codes>[A-Za-z]+[0-9]+(?:[\s,]+[A-Za-z]+[0-9]+)*))?",
    re.IGNORECASE,
)
...
        codes.update(code.upper() for code in re.split(r"[\s,]+", raw) if code)
```

and add the control that would have caught it, beside the existing WR-G06 pair:

```python
    # Ruff honours whitespace-separated codes as well as comma-separated ones -- measured
    # (ruff 0.16.3): `# noqa: BLE001 E501` on a 126-column line suppresses E501, while
    # `# noqa: BLE001` alone does not.
    assert _noqa_codes_in_source(_assemble_directive("noqa: BLE001 SIM103")) == {
        "BLE001", "SIM103"
    }
    assert _noqa_codes_in_source(
        _assemble_directive("noqa: BLE001 SIM103 -- classify, never propagate")
    ) == {"BLE001", "SIM103"}
```

Keep the existing prose control passing by tightening it: `deliberately` is not `[A-Za-z]+[0-9]+`, so
it is still not slurped.

---

#### GR-04: The suppression pin is a set of `(file, code)` pairs, so 12 of the 22 live suppressions are already invisible

**File:** `tests/test_aa4_suite_lint.py:443-459` (`_find_ruff_suppressions`), `491-527` (the pinned constants), `591-596` (the assertion)

**Issue:** `_find_ruff_suppressions` returns `set[tuple[str, str]]` and the assertion is
`found == set(_DOCUMENTED_RUFF_SUPPRESSIONS)`. A second directive naming an already-pinned code in an
already-pinned file adds nothing to `found`.

This is not hypothetical — it is the tree's present state. Counting directive *occurrences* with the
module's own `_NOQA_DIRECTIVE` over its own `_lint_surface_paths()`:

```
distinct pairs: 10   total directive occurrences: 22
  src/hayes_verify/aa4_run_orchestration.py        BLE001 -> 6
  src/hayes_verify/aa4_real_evidence.py            BLE001 -> 4
  src/hayes_verify/aa4_fixture_evidence_provider.py BLE001 -> 2
  src/hayes_verify/aa4_github_app_launcher.py      BLE001 -> 2
  src/hayes_verify/aa4_live_runtime.py             BLE001 -> 2
  src/hayes_verify/aa4_run_record_sink.py          BLE001 -> 2
```

Twelve live suppressions sit outside anything the pin can see. Twelve more of the same shape can be
added with the gate green. The module comment at lines 505-508 states the opposite:

> A third suppression added by this phase now requires a deliberate edit to this constant and cannot
> arrive quietly (T-5-35).

and lines 488-490 claim the pin is *"the true, complete set found on disk -- never a hand-picked
subset compared only to itself (T-2-43's shape)."* A set of 10 pairs standing for 22 directives is
precisely a subset.

The one duplicate check that exists — `assert len(carrier_indices) == 1` at lines 640-643 — runs only
over `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` (2 pairs), never over the 8 pre-existing ones.

The prose is also numerically wrong. Line 52 reads *"eight pre-existing line-scoped BLE001
suppressions already exist across Phases 1-4"*; there are **20** pre-existing BLE001 directives
across eight *files*. (`test_the_new_suppression_lands_only_on_the_flagged_second_clause`'s own
docstring correctly says four for `aa4_real_evidence.py` — the module comment is the one that
conflates files with suppressions.)

The sister file already solved this defect class this phase, for exactly this reason:
`tests/test_lint_line_length_regression.py:84-94` uses `Counter`, with the comment *"a plain set
would hide a substitution of the duplicate."*

**Fix:** count, don't set. Make `_find_ruff_suppressions` return a `Counter[tuple[str, str]]` and pin
multiplicity, reusing the sister file's message shape:

```python
_DOCUMENTED_RUFF_SUPPRESSION_COUNTS: dict[tuple[str, str], int] = {
    ("src/hayes_verify/aa4_fixture_evidence_provider.py", "BLE001"): 2,
    ("src/hayes_verify/aa4_git_object_provider.py", "BLE001"): 1,
    ("src/hayes_verify/aa4_github_app_launcher.py", "BLE001"): 2,
    ("src/hayes_verify/aa4_live_runtime.py", "BLE001"): 2,
    ("src/hayes_verify/aa4_real_evidence.py", "BLE001"): 4,
    ("src/hayes_verify/aa4_real_evidence.py", "SIM103"): 1,
    ("src/hayes_verify/aa4_run_orchestration.py", "BLE001"): 6,
    ("src/hayes_verify/aa4_run_record_sink.py", "BLE001"): 2,
    ("tests/test_aa4_run_orchestration_checkpoint_record.py", "BLE001"): 1,
    ("tests/test_aa4_suite_checkpoint_record.py", "BLE001"): 1,
}
assert sum(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS.values()) == 22
```

and assert `Counter(found) == Counter(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS)`, with a failure message
naming the multiset symmetric difference. Correct the "eight pre-existing suppressions" prose to
"twenty pre-existing directives across eight files" in the same edit.

---

#### GR-05: `str.splitlines()` splits on characters ruff does not, so a form feed hides an over-length line

**File:** `tests/test_lint_line_length_regression.py:155-164` (`_over_length_line_numbers`), `510-519` (the sweep), `846-850` (the tab/wide sweep), `726-733` (the ungated count)

**Issue:** `_over_length_line_numbers` is
`enumerate(text.splitlines(), start=1)`. Python's `str.splitlines()` breaks on `\n`, `\r`, `\r\n`
**and** `\v` (`\x0b`), `\f` (`\x0c`), `\x1c`, `\x1d`, `\x1e`, `\x85`, `\u2028`, `\u2029`. Ruff breaks
on `\n`, `\r\n`, `\r` only. A form feed is legal Python whitespace and a common section separator; it
is also legal inside a string literal.

Measured. Source file (throwaway project outside the repository) containing one physical line:
`x = "` + 70×`a` + `\x0c` + 70×`b` + `"`:

```
$ ruff check .
E501 Line too long (146 > 100)
 --> m.py:1:102
```

Driven through the shipped predicates:

```
raw physical length (what ruff measures) -> 147
_over_length_line_numbers(src)           -> []
splitlines() pieces                      -> [75, 71]
_has_tab_or_wide_character on each piece -> [False, False]
```

The gate is silent on a line ruff reports. Both the gated sweep and the ungated
`_PINNED_UNGATED_E501_LINE_COUNT` under-report, and WR-06's own new tab/wide pin — which exists
precisely to catch measurement divergence — cannot see it either, because it splits the same way.
This is the wrong direction for a regression gate, and it is the same class of defect as WR-06 with a
different character.

**Fix:** split the way ruff splits, in one helper both sweeps and the tab/wide pin call:

```python
_RUFF_PHYSICAL_LINE_SPLIT = re.compile(r"\r\n|\r|\n")


def _physical_lines(text: str) -> list[str]:
    """Split `text` into physical lines the way ruff does -- on `\\n`, `\\r\\n` and `\\r` only.
    `str.splitlines()` additionally breaks on `\\x0b`, `\\x0c`, `\\x1c`-`\\x1e`, `\\x85`, `\\u2028`
    and `\\u2029`, none of which ruff treats as a line terminator. Measured (ruff 0.16.3): a
    147-column line carrying one form feed is `E501 Line too long (146 > 100)` to ruff and two
    sub-limit lines to `splitlines()`.
    """
    lines = _RUFF_PHYSICAL_LINE_SPLIT.split(text)
    return lines[:-1] if lines and lines[-1] == "" else lines
```

Use it in `_over_length_line_numbers`, in both sweep loops and in
`test_the_swept_surfaces_contain_no_tab_or_wide_character`, and add the control:

```python
    assert _over_length_line_numbers('x = "' + "a" * 70 + "\x0c" + "b" * 70 + '"\n') == [1]
```

Belt-and-braces: extend `_has_tab_or_wide_character` (or add a sibling) to reject any character in
`"\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029"` across both surfaces, so the divergence is pinned as absent
as well as handled.

### Warnings

#### GW-01: The two assertions labelled "the executable statement of the boundary itself" are tautologies

**File:** `tests/test_lint_line_length_regression.py:167-175` (`_ungated_tracked_python_surface`), `694-703`

**Issue:**

```python
def _ungated_tracked_python_surface() -> set[str]:
    return set(_git_ls_files("*.py")) - _tracked_python_surface()
...
    gated = _tracked_python_surface()
    ungated = _ungated_tracked_python_surface()
    all_tracked = set(_git_ls_files("*.py"))

    # 1. The boundary is total and disjoint ...
    assert gated | ungated == all_tracked, ...
    assert not (gated & ungated), ...
```

`ungated` is *defined* as `all_tracked - gated`. Therefore `gated | ungated == all_tracked` reduces to
`gated ⊆ all_tracked` (true for any pathspec narrowing of the same index), and `gated & ungated` is
empty by the definition of set difference. Neither assertion can fail on any input. They are
presented as *"the executable statement of the boundary itself; the counts below are the
disposition"* and as the executable half of CR-02.

This is the same defect class the same phase closed as WR-04 four commits earlier — a set constructed
by an operation over another set, then asserted to relate to it in the way the operation guarantees.
Items 2, 3 and 4 of the same test *are* real (the `scripts/` locality check and the two count pins),
so CR-02 is not wholly unclosed; but the two assertions carrying the boundary claim carry nothing.
The test's own "Non-vacuity, mandatory" block (item 5) exercises `_is_single_unsplittable_token`, not
the boundary.

**Fix:** derive one side independently, so the union can actually be violated:

```python
    # `gated` and `ungated` are derived from two *independent* pathspecs, so a path matched by
    # neither -- a tracked .py file outside src/, tests/ and the pathspec below -- fails here.
    # Deriving `ungated` as `all - gated` instead would make this assertion a tautology.
    gated = _tracked_python_surface()
    ungated = set(_git_ls_files(":(exclude)src/*.py", ":(exclude)tests/*.py", "*.py"))
    all_tracked = set(_git_ls_files("*.py"))
    assert gated | ungated == all_tracked, ...
    assert not (gated & ungated), ...

    # Non-vacuity, mandatory: a synthetic pair of surfaces that neither covers nor partitions the
    # whole must be reported by the same two operations.
    assert not ({"a.py"} | {"b.py"} == {"a.py", "b.py", "c.py"})
    assert {"a.py"} & {"a.py"}
```

---

#### GW-02: `tokenize.TokenizeError` does not exist, so the "loud failure" path raises `AttributeError` instead

**File:** `tests/test_aa4_suite_lint.py:443-459`

**Issue:**

```python
        try:
            codes = _noqa_codes_in_comment_tokens(source_text)
        except (tokenize.TokenizeError, SyntaxError) as exc:
            raise AssertionError(f"{entry} could not be tokenized: {exc}") from exc
```

Measured on this venv's interpreter:

```
$ ./.venv/Scripts/python.exe -c "import tokenize; print([n for n in dir(tokenize) if 'rror' in n])"
['TokenError']          # Python 3.12.10
```

There is no `tokenize.TokenizeError`. The `except` clause's tuple is only evaluated when an exception
propagates out of the `try`, so the module imports and all tests pass — but the first time a surface
file genuinely fails to tokenize, evaluating the handler raises
`AttributeError: module 'tokenize' has no attribute 'TokenizeError'`, which is not caught, and the
real `tokenize.TokenError` (raised for an unterminated string or an EOF inside a bracket) is never
matched. The result is a red run with a message about a missing attribute rather than the docstring's
promise: *"a loud failure -- a plain `AssertionError` naming the path and the tokenizer's own
error."*

This is dead-on-arrival error handling in the one place WR-G07 added it, and it is provably
unexercised: if any test had ever driven it, it would have failed.

**Fix:**

```python
        except (tokenize.TokenError, SyntaxError, UnicodeDecodeError) as exc:
            raise AssertionError(f"{entry} could not be tokenized: {exc}") from exc
```

and add the control that proves the handler is reachable, since the whole point of WR-07/WR-G07 was
"never a silently skipped file":

```python
def test_an_untokenizable_surface_file_is_a_loud_failure() -> None:
    """WR-G07's accounting hole, driven rather than asserted: the handler must be reachable and
    must name the path. A `tokenize.TokenError` (unterminated bracket) is the shape that arises
    from a truncated file on the real surface.
    """
    with pytest.raises(AssertionError, match="could not be tokenized"):
        _find_ruff_suppressions([_a_path_written_under_tmp_path_with("x = (\n")])
```

---

#### GW-03: `_is_single_unsplittable_token` is not "the exact rule ruff applies"; ruff also exempts trailing URLs

**File:** `tests/test_lint_line_length_regression.py:467-476`, `323-345` (the carve-out comment), `679-688` (the 345-line claim)

**Issue:** The docstring says the predicate is *"the exact rule ruff 0.16.3 applies to skip E501 on
such a line."* It is one of ruff's two `is_overlong` carve-outs. The second: a line whose **last**
whitespace-delimited chunk contains `://`, and whose width minus that chunk is within the limit, is
not reported.

Measured, ruff 0.16.3, `--isolated --select E501 --line-length 100`:

| file | line | ruff |
|---|---|---|
| `t_url.py` | `x = 1  # see https://example.com/` + 90×`a` (123 cols) | `All checks passed!` |
| `t_url_late.py` | URL starting past column 100 (134 cols) | `E501 Line too long (134 > 100)` |

Driven through the shipped predicates on the first line:

```
len -> 123   _over_length_line_numbers -> non-empty
_is_single_unsplittable_token -> False   _is_exempt_line -> False
```

Two consequences:

1. On the gated surface this is a **false red**: a legitimately ruff-clean line with a trailing URL
   turns `test_no_tracked_python_file_carries_an_over_length_line` red, and the maintainer's only
   documented remedies (reflow, or join the pinned exemption classes) both apply to a line that
   ruff never complained about.
2. On the ungated surface it **inflates the pin**. `test_the_gate_surface_and_the_ruff_config_reach_agree`'s
   docstring asserts as fact that *"The 137 files under `scripts/` this gate does not sweep carry 345
   E501 violations across 94 files"* and that *"`ruff check .` and `ruff check scripts/` both fail
   today because of these 345 lines."* Those numbers come from this predicate, not from ruff.

Currently latent: I recomputed the ungated set with the shipped predicate (137 files, 345 lines, 94
files — reproduces exactly) and **0** of the 345 are URL-shaped. But the claim is unqualified and the
number is pinned to the digit.

**Fix:** implement the second carve-out beside the first and name it in the docstring:

```python
def _is_url_tail_exempt(line_text: str, limit: int = 100) -> bool:
    """True if `line_text`'s last whitespace-delimited chunk contains `://` and the line without
    it is within `limit` -- ruff's second `is_overlong` carve-out (measured, ruff 0.16.3: a
    123-column `x = 1  # see https://...` draws no E501, while the same line with the URL
    starting past column 100 does).
    """
    chunks = line_text.split()
    if len(chunks) < 2 or "://" not in chunks[-1]:
        return False
    return len(line_text) - len(chunks[-1]) <= limit
```

Call it from `_is_exempt_line` and from the ungated counting loop, add both directions as inline
controls, and re-measure/re-pin 345/94 under the corrected predicate. If the counts do not move
(they should not, today), say so in the docstring — that is what makes the number ruff's number
rather than this file's.

---

#### GW-04: The `aa4_real_evidence.py` count check is case-sensitive raw-text, so `# NOQA:` evades it

**File:** `tests/test_aa4_suite_lint.py:719-741`

**Issue:**

```python
    sim103_lines = [line for line in lines if "SIM103" in line]
    ...
    noqa_lines = [line for line in lines if "noqa" in line]
    assert len(noqa_lines) == 5, ...
```

Both are case-sensitive substring tests over raw file text, while the scanner this file relies on
everywhere else is `re.IGNORECASE` (`_NOQA_DIRECTIVE`, line 376) and reads **comment tokens**
(`_noqa_codes_in_comment_tokens`, WR-G07). Three divergences follow:

- **Fail-open.** Adding `except Exception:  # NOQA: BLE001 -- rationale` to
  `src/hayes_verify/aa4_real_evidence.py` leaves `noqa_lines` at 5 (uppercase `NOQA` is not matched),
  so this test stays green. `test_the_only_ruff_suppression_is_the_documented_one` also stays green
  because `("src/hayes_verify/aa4_real_evidence.py", "BLE001")` is already pinned (GR-04). Ruff
  honours `# NOQA:` — the shipped control at line 606 asserts exactly that.
- **Fail-closed noise.** A docstring or comment that merely *mentions* `noqa` or `SIM103` — which the
  module's own prose does elsewhere — turns the count red for no suppression.
- The whole check is the raw-text scan WR-G07 removed from `_find_ruff_suppressions`, still in place
  in the one test that pins a hard count.

**Fix:** drive it from the same comment-token path the rest of the file uses:

```python
    source_text = target.read_text(encoding="utf-8")
    directive_lines = [
        token.start[0]
        for token in tokenize.generate_tokens(io.StringIO(source_text).readline)
        if token.type == tokenize.COMMENT and _NOQA_DIRECTIVE.search(token.string)
    ]
    assert len(directive_lines) == 5, (
        "expected 4 pre-existing BLE001 directives + 1 new SIM103 directive = 5 suppression "
        f"comments in aa4_real_evidence.py, found {len(directive_lines)}"
    )
    sim103_carriers = _carrier_line_indices(source_text.splitlines(), "SIM103")
    assert len(sim103_carriers) == 1
```

---

#### GW-05: Leg (b) of the W6 coverage claim is still unfalsifiable by naming

**File:** `tests/test_lint_line_length_regression.py:763-772`, `795-801`, `814-820`

**Issue:** WR-04's fix correctly made leg (a) real — `_W6_D8_BASENAMES` is declared independently and
`d8_population - tracked` can be non-empty. Leg (b) was not fixed:

```python
    d8_population = {f"tests/{name}" for name in _W6_D8_BASENAMES}
    assert not (d8_population & aa4_lint_surface), ...
```

Every member of `d8_population` is `tests/d8_*.py` or `tests/test_d8_*.py`.
`_derive_aa4_lint_surface`'s membership predicate (`test_aa4_suite_lint._is_lint_surface_member`)
admits a path only if its basename matches `aa4_*.py` or `test_aa4_*.py`, or it lives under
`tests/fixtures/aa4_*/`. No `d8_`-prefixed basename at `tests/` depth can satisfy any of those, so the
intersection is empty for every possible content of `aa4_lint_surface` — including an empty one. The
assertion cannot fail.

The WR-05 fix at lines 817-820 makes the *operator* two-sided, using `a_real_aa4_member` and a
synthetic non-member. That proves `-` and `&` behave; it does not restore falsifiability to leg (b),
which is the assertion the docstring stakes half of *"W6's population was ungated and is now gated"*
on. The docstring claims leg (b) *"is checked two-sidedly, proving the set-difference operation
discriminates in both directions"* — the operation, yes; the leg, no.

**Fix:** state leg (b) as a property of the derivation rather than of these six names, so it can fail
when the derivation widens:

```python
    # Leg (b), stated so it can fail: any d8_* basename would be admitted by the AA4 surface
    # predicate only if that predicate widened. Assert against the predicate directly, not
    # against a set membership that the naming rule already makes impossible.
    from test_aa4_suite_lint import _is_lint_surface_member

    for name in _W6_D8_BASENAMES:
        assert not _is_lint_surface_member(f"tests/{name}", name), (
            f"the AA4 lint surface predicate now admits {name} -- W6's population must remain "
            "outside the shipped AA4 surface"
        )
    assert not (d8_population & aa4_lint_surface)

    # Non-vacuity, mandatory: the same predicate must admit a real AA4 member.
    assert _is_lint_surface_member("tests/test_aa4_suite_lint.py", "test_aa4_suite_lint.py")
```

---

#### GW-06: `git ls-files` output is path-quoted, and index-derived paths are read from the working tree

**File:** `tests/test_lint_line_length_regression.py:97-124`, and every consumer (`511`, `619`, `727`, `847`)

**Issue:** Two related gaps in the hardened invocation `12-13` Task 1 built.

**Path quoting.** `git ls-files` applies C-style quoting to any path containing a non-ASCII byte
(`core.quotePath` defaults to true), a control character, a double quote or a backslash. A tracked
`src/café.py` returns as the literal 10-character string `"src/caf\303\251.py"`, quotes included. The
`env` rebuild at line 114 drops `GIT_*` but does not force the setting, and no `-z` is passed. Every
consumer then does `(REPO_ROOT / entry).read_text(...)` and dies with `FileNotFoundError` on a
mangled path — a crash, not a diagnosis, in the derivation the module docstring calls the thing
*"every downstream assertion in this file rests on."*

**Index versus working tree.** The surface comes from the **index**; the content comes from the
**working tree**. A tracked file deleted or renamed in the working tree but not yet staged is
returned by `ls-files` and raises `FileNotFoundError` on read. In this specific worktree — which
`CLAUDE.md` describes as carrying modified tracked paths and ~250 untracked ones — that is a live
hazard, and the failure names neither the file's status nor the mismatch.

Both are fail-closed today, so neither is a hole in the enforcement; both defeat the "loud rather than
silent" property `12-13` was written to establish.

**Fix:**

```python
    result = subprocess.run(
        ["git", "-c", "core.quotePath=false", "ls-files", "-z", "--", *pathspecs],
        cwd=str(REPO_ROOT),
        capture_output=True,
        check=True,
        timeout=30,
        env=env,
    )
    decoded = result.stdout.decode("utf-8", errors="replace")
    return [entry for entry in decoded.split("\0") if entry]
```

and give the readers their own diagnosis rather than a bare `FileNotFoundError`:

```python
def _surface_text(entry: str) -> str:
    path = REPO_ROOT / entry
    assert path.is_file(), (
        f"{entry} is tracked in the index but absent from the working tree -- this gate reads "
        "working-tree content for an index-derived surface; stage or restore before running"
    )
    return path.read_text(encoding="utf-8")
```

---

#### GW-07: The carrier-line and adjacent-comment predicates still read raw text, not comment tokens

**File:** `tests/test_aa4_suite_lint.py:538-565`, used at `637-659`

**Issue:** WR-G07's fix routed the *scan* through `tokenize` (`_noqa_codes_in_comment_tokens`,
`_find_ruff_suppressions`) with an explicit reverse-control
(`test_quoted_directive_is_not_scored_by_the_comment_token_path`). The rationale check beside it was
not converted:

```python
def _carrier_line_indices(lines: list[str], code: str) -> list[int]:
    return [i for i, line in enumerate(lines) if code in line and _NOQA_DIRECTIVE.search(line)]
```

`lines` is `read_text().splitlines()` — raw text. A directive quoted inside a docstring or a string
literal counts as a carrier line here, exactly as it did in the scanner before WR-G07. Since
`assert len(carrier_indices) == 1` (line 640) is the **only** duplicate-suppression protection
anywhere in this file (see GR-04), the one check that could catch a second directive is the one still
running on the surface WR-G07 declared untrustworthy.

Concretely: adding prose to `src/hayes_verify/aa4_real_evidence.py` that quotes both `SIM103` and a
`noqa`-shaped directive on one docstring line makes `carrier_indices` length 2 and turns the gate red
for a non-suppression — the same false red WR-G07's own docstring cites as its motivation, on a
different code path. `_adjacent_comment_block` inherits the same raw-line view.

**Fix:** derive carrier lines from comment tokens and keep `_adjacent_comment_block` operating on the
raw lines it needs (contiguity is a physical-line property), but seeded from a token-verified index:

```python
def _carrier_line_indices(source_text: str, code: str) -> list[int]:
    """The 0-based index of every line whose own **comment token** both names `code` and carries a
    directive (WR-G07). Reading comment tokens rather than raw text is what stops a directive
    quoted inside a docstring counting as a carrier -- the same correction
    `_noqa_codes_in_comment_tokens` applies to the scan.
    """
    indices: list[int] = []
    for token in tokenize.generate_tokens(io.StringIO(source_text).readline):
        if token.type == tokenize.COMMENT and code in token.string:
            if _NOQA_DIRECTIVE.search(token.string):
                indices.append(token.start[0] - 1)
    return indices
```

and extend `test_carrier_line_rationale_check_rejects_a_rationale_present_elsewhere_in_the_file` with
the reverse-control the scanner already has:

```python
    quoted = f'"""{_assemble_directive("noqa: SIM103")}"""\n'
    assert _carrier_line_indices(quoted, "SIM103") == []
```

### Info

#### GI-01: The new CR-01 controls assert list equality on an order-dependent return value

**File:** `tests/test_aa4_suite_lint.py:257-268`, `291`, `295-298`

**Issue:** `_ruff_config_offenders` returns a `list[str]` built by iterating the key tuples in
declaration order, and the controls assert exact list equality
(`== ["lint.extend-ignore"]`, `== ["lint.exclude"]`, `== ["lint.ignore"]`). Reordering
`_RUFF_LINT_TABLE_SUPPRESSION_KEYS` — a natural tidy-up, since the two tuples now contain the same six
keys in different orders — breaks controls that are meant to test detection, not ordering. Single-key
configs happen to hide this today.

**Fix:** compare as sets (`set(_ruff_config_offenders(cfg)) == {"lint.extend-ignore"}`), or sort the
return value and say so in the docstring.

---

#### GI-02: The two suppression-key tuples are now identical modulo order

**File:** `tests/test_aa4_suite_lint.py:239-254`

**Issue:** After CR-01's widening, `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS` and
`_RUFF_LINT_TABLE_SUPPRESSION_KEYS` contain the same six strings. Two constants that must stay in
sync but are written twice is the drift shape this file exists to prevent; the surrounding comment
still describes them as different ("an `exclude` or `extend-exclude` ... or a bare
`ignore`/`per-file-ignores`" versus a `lint`-nested set).

**Fix:** one tuple, applied at both levels:

```python
_RUFF_SUPPRESSION_KEYS: tuple[str, ...] = (
    "exclude", "extend-exclude", "ignore", "extend-ignore",
    "per-file-ignores", "extend-per-file-ignores",
)
```

---

#### GI-03: The module docstring cites a "self-scan assertion" that does not exist

**File:** `tests/test_aa4_suite_lint.py:369-372`

**Issue:** *"this definition does not match its own text (confirmed by
`test_the_only_ruff_suppression_is_the_documented_one`'s self-scan assertion below)."* No assertion in
that test is a self-scan. The property does hold — this file is on its own lint surface, so any
self-match would appear in `found` and break the equality — but that is implicit in the surface
derivation, not a named assertion. Under `CLAUDE.md` § "What does not satisfy it", naming a check
that does not exist is the defect the whole rule targets.

**Fix:** either name the real mechanism (*"this module is itself a member of the derived surface, so
a self-match would appear in `found` and break the equality assertion"*), or add the assertion the
prose promises:

```python
    assert ("tests/test_aa4_suite_lint.py", _BLANKET_SUPPRESSION_SENTINEL) not in found
    assert not [entry for entry, _ in found if entry == "tests/test_aa4_suite_lint.py"]
```

---

#### GI-04: The WR-08 caveat's premise about `importlib` is inaccurate

**File:** `tests/test_lint_line_length_regression.py:911-939`

**Issue:** The docstring argues *"`importlib.import_module("subprocess")` -- a dynamic import this
file's own one sanctioned network-capable import, `importlib`, makes available."*
`tests/test_aa4_suite_lint.py` contains **zero** occurrences of `importlib`
(`git grep -c importlib -- tests/test_aa4_suite_lint.py` → no match). Its entry at
`tests/test_aa4_suite_offline.py:455` is `frozenset({"importlib"})` because that gate's
`_import_targets_with_known_transitive_capability` closure **inherits** the capability from
`test_aa4_launcher_purity`, which the pin file does import for `REPO_ROOT`. The residual gap is
therefore smaller than stated: `import_module` is not a bound name in the pin file, and the
source-text check at lines 935-939 already forbids introducing one.

**Fix:** *"...`importlib`, which this file's sanctioned entry covers by transitive inheritance from
`test_aa4_launcher_purity` rather than by a direct import of its own..."*

---

#### GI-05: Two exact pins are held over 137 files of unrelated `scripts/` work

**File:** `tests/test_lint_line_length_regression.py:188-190`, `734-746`

**Issue:** `_PINNED_UNGATED_E501_LINE_COUNT = 345` and `_PINNED_UNGATED_E501_FILE_COUNT = 94` are
equalities over a population Phase 12 does not own and does not sweep. I reproduced both exactly. But
`CLAUDE.md` records this worktree as carrying modified tracked paths from unrelated Wave 2D work, and
`scripts/build_priority2_remaining_backlog.py` is modified right now — any long-line edit there turns
a Phase 12 gate red with a message inviting the reader to re-measure and re-pin. Contrast the
deliberate floors elsewhere in the same file (`>= 100`, `>= 52`, `>= 137`), each with a stated reason
for being a floor.

The failure messages are good (they name both hypotheses and point at
`12-LINT-MEASUREMENT.md`), so this is a cost, not a defect. Recorded because the cost lands on people
who are not working on Phase 12.

**Fix:** if the "cannot grow silently" ruling permits it, pin a ceiling
(`<= _PINNED_UNGATED_E501_LINE_COUNT`) plus a floor generous enough to absorb churn, and say in the
docstring which half of the pin encodes the ruling.

---

#### GI-06: The D12-20 exempt-form check and its load-bearing test disagree on indentation

**File:** `tests/test_lint_line_length_regression.py:491-493`, `575-579`

**Issue:** `_is_exempt_line` compares `line_text.strip() == f"def {name}() -> ("` — so a nested or
indented definition of one of the three names is exempt. `test_the_irreducible_line_exemptions_are_still_load_bearing`
asserts `exact_form in source_lines`, where `source_lines` is unstripped — so it requires the
definition to sit at column 0. The two predicates admit different sets. Currently harmless (the three
real definitions are at column 0, verified at
`tests/test_portfolio_envelope_boundary_agreement.py:343`), and the mismatch is fail-closed, but WR-01's
fix was specifically about the exemption being pinned to the exact form the file carries.

**Fix:** strip on both sides, or assert unstripped on both:

```python
        assert exact_form in [line.strip() for line in source_lines], ...
```

---

_Reviewed: 2026-09-06_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
_Scope: gap-closure delta `75a45c0651..HEAD` for plans 12-11/12-12/12-13, plus full re-read of both files_
