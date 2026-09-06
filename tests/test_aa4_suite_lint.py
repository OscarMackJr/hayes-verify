"""TEST-04 (criterion 4): the derived AA4 lint surface, the pytest-configuration-unmodified gate,
and the single-suppression gate.

**D5-14's non-vacuity proof for this criterion is a recorded fact, not a test in this file.** The
four-pattern lint command below was run against the real tree before any suppression existed and
was observed to FAIL on `SIM103` at `src/hayes_verify/aa4_real_evidence.py:289` -- the finding that
landed in `900ecc7b10`, a code-review remediation commit, and slipped through because scoped
per-task lint (T-1-11's discipline) is not the same thing as the whole AA4 surface being clean. The
verbatim output, exit status, and observed `ruff --version` are recorded in `05-04-SUMMARY.md`
under an "observed failing" heading -- that record, not a test, is what proves criterion 4 was
genuinely red before this plan closed it.

**D5-07's lint surface (T-5-34).** The named command is `./.venv/Scripts/python.exe -m ruff check
src/hayes_verify/aa4_*.py tests/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py`.
`test_the_lint_command_reaches_every_derived_aa4_file` derives the AA4 surface from the tree
independently of that command and asserts every derived path is matched by one of the four patterns
-- so the surface can never silently shrink away from a file the way `05-PATTERNS.md`'s own "No
Analog Found" caveat predicted (confirmed this planning session: the two non-`test_`-prefixed Phase
5 support modules match no three-pattern reading, which is why a fourth pattern, `tests/aa4_*.py`,
exists at all).

**The `**` matcher note.** `PurePath.match` has no recursive-glob form on Python 3.12
(`PurePath.full_match` arrives in 3.13), and plain `fnmatch.fnmatch` collapses `**` into one atomic
`.*?/` group that still demands exactly one path separator -- wrongly reporting
`tests/fixtures/aa4_purity/clean_control.py` (one directory deep) as unmatched.
`_glob_segment_match` below is a small recursive matcher, built on `fnmatch.fnmatchcase` for each
single path segment, that treats a `**` segment as zero-or-more path segments -- agreeing with what
ruff itself resolves (measured this session: `--show-files` reaches all nine
`tests/fixtures/aa4_purity/*.py` files) and with `05-04-PLAN.md`'s own `<glob_correction>` shell
note.

**D5-05's suppression gate (T-5-35/T-5-36/T-5-122).**
`test_the_only_ruff_suppression_is_the_documented_one` pins the exact `(file, rule-code)` set of
suppression comments across the *full derived AA4 lint surface* -- widened this phase from the
`src/hayes_verify/aa4_*.py` subset (CR-04: the narrower scan is what let a second suppression added
by this phase arrive without ever widening the pin). The scanner enumerates the forms its controls
exercise (CR-G02/WR-G06, gap-closure round): a line-scoped `ruff:`-prefixed directive naming one or
more comma-separated code tokens, a file-scoped bare `noqa` directive naming no code (the widest
possible suppression, applying to every rule in the whole file), a file-scoped `ruff:`-prefixed
directive naming codes, a file-scoped `flake8:`-prefixed bare directive, a file-scoped
`flake8:`-prefixed coded directive (which ruff itself treats as a **blanket** suppression, not a
coded one -- so this scanner reports the sentinel for it too, matching ruff's own semantics rather
than the scanner's own convenience), and any of these written in upper case. A directive naming no
code -- or a flake8-coded directive, mapped to blanket by an explicit branch on which prefix matched
-- is reported as a sentinel string rather than as an empty result, so the widest suppression can
never be silently absent from the pinned set. A rule code is matched as a code token (a run of
letters followed by a run of digits), never as a slurped span, so a rationale written with no
punctuation separator yields the real code rather than the whole sentence. The scan itself reads
**comment tokens** via `tokenize.generate_tokens` (WR-G07), not raw file text, so a directive quoted
inside a docstring or string literal is never scored; a surface file `_noqa_codes_or_loud_failure`
cannot tokenize is a hard failure -- a plain `AssertionError` naming the path and the tokenizer's
own error -- that stops the run, never a silently skipped file, named and driven by
`test_an_untokenizable_surface_file_is_a_loud_failure` (GW-02: the pre-fix `except` clause named
an exception attribute this interpreter's `tokenize` module has never defined -- measured:
`dir(tokenize)` names only `TokenError` -- so the handler itself raised `AttributeError` the one
time it was ever reached). The set is not empty at this phase's
start: eight files already carry pre-existing line-scoped BLE001 suppressions across Phases 1-4
(D-05's "classify, never propagate" convention, predating this phase --
`_PRE_EXISTING_RUFF_SUPPRESSIONS` below pins the 8 distinct `(file, code)` pairs; the
count-carrying `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` pins the 20 directive occurrences those 8
files actually carry -- GR-04 found a plain set could not tell "20 occurrences across 8 files"
from "8 occurrences," and that distinction is exactly what a duplicate-suppression gate needs).
This phase adds two: `SIM103` on `aa4_real_evidence.py`'s flagged `second` clause, and a
BLE001 suppression on `tests/test_aa4_suite_checkpoint_record.py`'s broad catch that must also
observe pytest's own `Skipped` type (`_PHASE_5_ADDED_RUFF_SUPPRESSIONS`), each checked for its own
rationale words on the suppression's own carrier line -- the one line in the file that both names
the code and carries a directive -- never anywhere else in the file, so a bare suppression can't
survive a future edit that strips the explanation and leaves the phrase sitting elsewhere.

**The ruff-configuration gate (T-5-121, CR-02).** `pyproject.toml`'s `[tool.ruff]` table is pinned
too: `test_ruff_configuration_carries_no_repository_wide_suppression_key` asserts it carries no
repository-wide suppression key (a list-based ignore or a per-file exemption map, at the top level
or nested under the lint table) and that `line-length` is still `100`, so a later addition that
suppresses rules for the whole repository with no comment anywhere cannot arrive undetected.

**TEST-04's second half (T-5-42).**
`test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` makes "the suite runs under
the project's existing pytest configuration without modification" an executable claim: the two
`[tool.pytest.ini_options]` values, no `conftest.py` anywhere outside `.venv`, and no
`tests/__init__.py`.

**D5-04's extended pin (T-5-37/T-5-38), added in Task 3.**
`test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads` derives the prior-phase
(Phases 1-4) `tests/test_aa4_*.py` surface by the eleven name markers Phases 2, 3 and 4's own
file-surface gates use, and asserts it is a subset of `_EXTENDED_PIN_PATHS` -- the path list the
named `git diff --quiet` pin actually runs against, held here as a module-level constant so a later
prior-phase test file absent from the pin fails this test rather than silently going unpinned.
"""

from __future__ import annotations

import fnmatch
import io
import os
import re
import tokenize
import tomllib
from collections import Counter
from pathlib import Path

from test_aa4_launcher_purity import REPO_ROOT

# ---- D5-07: the derived AA4 lint surface --------------------------------------------------------

_LINT_SEARCH_DIRS: tuple[str, ...] = ("src/hayes_verify", "tests")
_IGNORED_DIRS: frozenset[str] = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})

# The four patterns the named lint command in this module's docstring passes to ruff. Widened from
# three to four this phase (D5-07/D5-16's glob correction) so the two non-`test_`-prefixed Phase 5
# support modules (`tests/aa4_suite_netblock.py`, `tests/aa4_suite_coverage_analyser.py`) are
# reached too.
_LINT_COMMAND_PATTERNS: tuple[str, ...] = (
    "src/hayes_verify/aa4_*.py",
    "tests/aa4_*.py",
    "tests/test_aa4_*.py",
    "tests/fixtures/aa4_*/**/*.py",
)


def _is_lint_surface_member(entry: str, name: str) -> bool:
    """True if `entry` (repo-relative POSIX path, filename `name`) belongs to the AA4 lint
    surface: an `aa4_*.py` or `test_aa4_*.py` filename, or membership under a
    `tests/fixtures/aa4_*/` directory.
    """
    if fnmatch.fnmatchcase(name, "aa4_*.py") or fnmatch.fnmatchcase(name, "test_aa4_*.py"):
        return True
    parts = entry.split("/")
    if "fixtures" in parts:
        fixtures_index = parts.index("fixtures")
        if fixtures_index + 1 < len(parts) and parts[fixtures_index + 1].startswith("aa4_"):
            return True
    return False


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


def _glob_segment_match(entry_parts: list[str], pattern_parts: list[str]) -> bool:
    """Recursive glob matcher: `pattern_parts` and `entry_parts` are `/`-split path segments.
    A `**` pattern segment matches zero or more entry segments; every other pattern segment is
    matched against exactly one entry segment via `fnmatch.fnmatchcase`. See the module docstring
    for why plain `fnmatch.fnmatch`/`PurePath.match` cannot express this on Python 3.12.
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


def _matches_any_lint_pattern(entry: str) -> bool:
    return any(
        _glob_segment_match(entry.split("/"), pattern.split("/"))
        for pattern in _LINT_COMMAND_PATTERNS
    )


def test_the_lint_command_reaches_every_derived_aa4_file() -> None:
    """T-5-34's mitigation: the lint glob must never silently miss a file, so "clean" covers less
    than it claims. The derivation is independent of `_LINT_COMMAND_PATTERNS`; this test is what
    stops the two sides drifting apart unnoticed.
    """
    discovered = _derive_aa4_lint_surface()
    assert discovered, "AA4 lint surface derivation found nothing -- vacuous derivation"

    unmatched = {entry for entry in discovered if not _matches_any_lint_pattern(entry)}
    assert not unmatched, (
        f"derived AA4 file(s) not reached by any of the four lint patterns: {sorted(unmatched)}"
    )

    # Non-vacuity, mandatory: a synthetic Wave 2D-shaped path must be matched by none of the four
    # patterns, proving the matcher discriminates rather than accepting everything.
    assert not _matches_any_lint_pattern("tests/wave2d_something.py")


# ---- TEST-04's second half: the pytest configuration is unmodified ------------------------------


def test_pytest_configuration_is_unmodified_and_declares_no_addopts_change() -> None:
    """Makes "the suite runs under the project's existing pytest configuration without
    modification" an executable claim (T-5-42): the two `[tool.pytest.ini_options]` values are
    exactly what D-01 pinned, no `conftest.py` exists anywhere under the repository root outside
    `.venv`, and no `tests/__init__.py` exists -- prepend-mode import resolution (D5-16) depends on
    that absence.
    """
    pyproject_path = REPO_ROOT / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        config = tomllib.load(handle)
    ini_options = config["tool"]["pytest"]["ini_options"]
    assert ini_options["testpaths"] == ["tests"]
    assert ini_options["addopts"] == "--basetemp=.pytest-temp"

    visited_dirs = 0
    conftest_hits: list[str] = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = [d for d in dirnames if d not in _IGNORED_DIRS]
        visited_dirs += 1
        if "conftest.py" in filenames:
            conftest_hits.append(str(Path(dirpath) / "conftest.py"))

    # Assert the search actually walked a non-empty set of directories, so the absence below is
    # proved rather than merely unobserved.
    assert visited_dirs > 1, "conftest.py search walked no subdirectories -- vacuous absence"
    assert conftest_hits == [], f"conftest.py found outside .venv: {conftest_hits}"

    tests_init = REPO_ROOT / "tests" / "__init__.py"
    assert not tests_init.is_file(), "tests/__init__.py must not exist"


# ---- CR-02 / T-5-121: ruff's own configuration is pinned too ------------------------------------

# A repository-wide suppression key: found either at the top level of `[tool.ruff]` (an `exclude`
# or `extend-exclude` that removes files from linting entirely, a bare `ignore`/
# `per-file-ignores`, or ruff's deprecated top-level `extend-ignore`/`extend-per-file-ignores`
# forms) or nested one level under `lint`. Any of these suppresses rules with no `noqa`-shaped
# comment anywhere and no detection by the scanner below -- the repository-wide analogue of
# CR-02's blanket-comment hole. `extend-ignore` is the key measured this session (CR-01) to fully
# disable E501 under ruff 0.16.3 while leaving `extend-select` untouched, so it is not merely a
# theoretical bypass.
_RUFF_TOP_LEVEL_SUPPRESSION_KEYS: tuple[str, ...] = (
    "exclude",
    "extend-exclude",
    "ignore",
    "per-file-ignores",
    "extend-ignore",
    "extend-per-file-ignores",
)
_RUFF_LINT_TABLE_SUPPRESSION_KEYS: tuple[str, ...] = (
    "ignore",
    "extend-ignore",
    "per-file-ignores",
    "extend-per-file-ignores",
    "exclude",
    "extend-exclude",
)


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


def test_ruff_configuration_carries_no_repository_wide_suppression_key() -> None:
    """T-5-121 (CR-02): `pyproject.toml`'s `[tool.ruff]` table must never gain a repository-wide
    suppression key. Such a key would suppress rules for the whole repository with no directive
    comment anywhere and no detection by `test_the_only_ruff_suppression_is_the_documented_one`
    below -- a hole entirely outside that gate's own scan surface.
    """
    pyproject_path = REPO_ROOT / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        config = tomllib.load(handle)
    ruff_table = config["tool"]["ruff"]
    assert ruff_table.get("line-length") == 100, "D-01's pinned line-length has changed"

    offenders = _ruff_config_offenders(ruff_table)
    assert not offenders, (
        f"pyproject.toml [tool.ruff] carries repository-wide suppression key(s): {offenders}"
    )

    # Non-vacuity, mandatory: a synthetic config dict carrying a nested lint.ignore key must be
    # reported, proving the predicate can actually flag an offender.
    synthetic_config = {"line-length": 100, "lint": {"ignore": ["SIM103"]}}
    assert _ruff_config_offenders(synthetic_config) == ["lint.ignore"]

    # CR-01, two-directional: `extend-ignore` and `exclude` are the two suppression forms the
    # gap-closure review measured bypassing the shipped predicate; both must now be reported.
    assert _ruff_config_offenders({"lint": {"extend-ignore": ["E501"]}}) == [
        "lint.extend-ignore"
    ]
    assert _ruff_config_offenders({"lint": {"exclude": ["tests"]}}) == ["lint.exclude"]


def _selects_e501(ruff_table: dict[str, object]) -> bool:
    """Whether a `[tool.ruff]`-shaped dict actually enforces E501, not merely names it.
    `[tool.ruff.lint] extend-select` must carry `"E501"`, a bare `select` key -- D12-02's own
    named trap, which silently replaces ruff's default `E4`/`E7`/`E9`/`F` set instead of
    extending it -- must be absent at either level, and `_ruff_config_offenders` must report no
    suppression key at either level (CR-01: `extend-ignore` alongside `extend-select` reports
    zero E501 findings under real ruff 0.16.3 despite naming E501 as selected). E501's threshold
    is `line-length` unless `[tool.ruff.lint.pycodestyle] max-line-length` overrides it for E501
    alone -- measured (ruff 0.16.3): `max-line-length = 500` alongside an untouched
    `line-length = 100` and `extend-select = ["E501"]` reports zero findings on a 129-column
    line, while `line-length = 100` continues to govern formatting. A rule whose threshold has
    been raised is named, not enforced (GR-02). The deprecated top-level `[tool.ruff.pycodestyle]`
    spelling of the same table is rejected fail-closed too, so this predicate never has to be
    right about which spelling a future ruff honours (GR-02's second vector). The single
    predicate the real assertion and its inline synthetic non-vacuity controls both call.
    Tolerates an absent `lint` table and an absent `extend-select` key without raising.
    """
    if "select" in ruff_table:
        return False
    lint_table = ruff_table.get("lint")
    if not isinstance(lint_table, dict):
        return False
    if "select" in lint_table:
        return False
    if _ruff_config_offenders(ruff_table):
        return False
    lint_pycodestyle = lint_table.get("pycodestyle")
    if isinstance(lint_pycodestyle, dict) and "max-line-length" in lint_pycodestyle:
        return False
    top_level_pycodestyle = ruff_table.get("pycodestyle")
    if isinstance(top_level_pycodestyle, dict) and "max-line-length" in top_level_pycodestyle:
        return False
    extend_select = lint_table.get("extend-select")
    if not isinstance(extend_select, list):
        return False
    return "E501" in extend_select


def test_ruff_configuration_selects_e501() -> None:
    """D12-01/D12-02: E501 must be selected via `[tool.ruff.lint] extend-select`, additive to
    ruff's default rule set -- D12-02's trap is a bare `select` key, which silently replaces the
    default `E4`/`E7`/`E9`/`F` selection instead of extending it.
    """
    pyproject_path = REPO_ROOT / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        config = tomllib.load(handle)
    ruff_table = config["tool"]["ruff"]
    assert _selects_e501(ruff_table), (
        "pyproject.toml [tool.ruff.lint] extend-select does not select E501"
    )

    # Non-vacuity, mandatory: a synthetic lint table without E501 must not be reported as
    # selecting it, and a synthetic lint table with E501 must be reported as selecting it --
    # discrimination in both directions, not merely a predicate that can say no.
    assert _selects_e501({"line-length": 100, "lint": {"extend-select": ["F401"]}}) is False
    assert _selects_e501({"line-length": 100, "lint": {"extend-select": ["E501"]}}) is True

    # CR-01, two-directional: each config below is measured (ruff 0.16.3) to report zero E501
    # findings despite naming E501 in `extend-select`; the widened predicate must reject all three.
    assert _selects_e501({"lint": {"select": [], "extend-select": ["E501"]}}) is False
    assert _selects_e501({"select": [], "lint": {"extend-select": ["E501"]}}) is False
    assert (
        _selects_e501({"lint": {"extend-select": ["E501"], "extend-ignore": ["E501"]}})
        is False
    )

    # GR-02, three-directional: `[tool.ruff.lint.pycodestyle] max-line-length` overrides E501's
    # threshold alone while `line-length` keeps governing formatting -- measured (ruff 0.16.3):
    # max-line-length = 500 alongside line-length = 100 and extend-select = ["E501"] reports
    # zero findings on a 129-column line.
    assert (
        _selects_e501(
            {
                "line-length": 100,
                "lint": {
                    "extend-select": ["E501"],
                    "pycodestyle": {"max-line-length": 500},
                },
            }
        )
        is False
    )
    # The deprecated top-level `[tool.ruff.pycodestyle]` spelling of the same override, rejected
    # fail-closed the same way.
    assert (
        _selects_e501(
            {
                "line-length": 100,
                "pycodestyle": {"max-line-length": 500},
                "lint": {"extend-select": ["E501"]},
            }
        )
        is False
    )
    # Non-vacuity, mandatory: a `pycodestyle` table with no `max-line-length` key must still
    # select E501 -- proving the rejection keys on the threshold override, not on the mere
    # presence of a `pycodestyle` table.
    assert (
        _selects_e501(
            {
                "line-length": 100,
                "lint": {
                    "extend-select": ["E501"],
                    "pycodestyle": {"ignore-overlong-task-comments": True},
                },
            }
        )
        is True
    )


# ---- GR-01: ruff resolves the nearest config file, and does not merge it with pyproject.toml -----

# The two filenames ruff resolves ahead of `pyproject.toml`'s `[tool.ruff]`, replacing it entirely
# rather than merging with it -- measured (ruff 0.16.3): a root file carrying `[lint]
# extend-select = []` beside an untouched `pyproject.toml` reports `All checks passed!` on a
# 129-column line, and the same works one directory down for that subtree alone.
_COMPETING_RUFF_CONFIG_NAMES: tuple[str, ...] = (".ruff.toml", "ruff.toml")


def _competing_ruff_config_hits(dirpath: str, filenames: list[str]) -> list[str]:
    """Every competing-config filename present in one directory's filename list, as repo-relative
    POSIX paths. Pure: no I/O, no walk, so the real gate and its synthetic control drive the same
    code path -- `_ruff_config_offenders`'s shape applied to filenames instead of config keys.
    """
    return [
        (Path(dirpath) / name).as_posix()
        for name in _COMPETING_RUFF_CONFIG_NAMES
        if name in filenames
    ]


def test_no_competing_ruff_configuration_file_exists() -> None:
    """GR-01: ruff resolves the *nearest* config file, and a `.ruff.toml`/`ruff.toml` takes
    precedence over `[tool.ruff]` in `pyproject.toml` entirely rather than merging with it
    (measured, ruff 0.16.3: a root `.ruff.toml` carrying `[lint] extend-select = []` reports zero
    E501 findings on a 129-column line while `[tool.ruff]` still reads exactly as pinned). Both
    `_selects_e501` and `test_ruff_configuration_carries_no_repository_wide_suppression_key` read
    `pyproject.toml` alone, so this absence is what makes them mean anything.
    """
    visited = 0
    hits: list[str] = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = [d for d in dirnames if d not in _IGNORED_DIRS]
        visited += 1
        hits.extend(_competing_ruff_config_hits(dirpath, filenames))

    assert visited > 1, "competing-config search walked no subdirectories -- vacuous absence"
    assert not hits, (
        f"a ruff config file that overrides [tool.ruff] entirely exists: {hits}"
    )

    # Non-vacuity, mandatory, two-directional: the same predicate applied to a synthetic filename
    # list containing a competing name must return exactly the one expected path, and applied to a
    # synthetic list of ordinary filenames must return the empty list.
    assert _competing_ruff_config_hits("tests", [".ruff.toml", "README.md"]) == [
        "tests/.ruff.toml"
    ]
    assert _competing_ruff_config_hits("tests", ["README.md", "pyproject.toml"]) == []


# ---- D5-05: the ruff suppression gate ------------------------------------------------------------

# CR-G02/WR-G06 (gap-closure): the enumeration below is exactly what the inline controls in
# `test_the_only_ruff_suppression_is_the_documented_one` exercise, no wider and no narrower.
# Recognised forms: a bare line-scoped directive naming no code (blanket); a `ruff:`-prefixed
# file-scoped directive naming no code (blanket); a `ruff:`-prefixed file-scoped directive naming
# one or more code tokens, separated by commas, whitespace, or both (GR-03: measured, ruff 0.16.3,
# ruff itself honours whitespace-separated codes just as it honours comma-separated ones); a
# `flake8:`-prefixed file-scoped directive naming no code (blanket); a `flake8:`-prefixed
# file-scoped directive naming code(s) -- which ruff treats as
# a **blanket** file suppression, not a coded one, so this scanner maps it to the sentinel too (see
# `_noqa_codes_in_source`'s explicit prefix-keyed branch below); any of the above in any letter
# case. The prefix group is captured under its own name (`prefix`) so the flake8-coded-to-blanket
# mapping is a visible decision, not an accident of the codes group failing to match. The codes
# group matches code *tokens* (a run of letters followed by a run of digits), continuations
# separated by commas, whitespace, or both (GR-03), never
# a slurped span, so a rationale written with no punctuation separator after the code yields the
# code alone -- widening the separator to include whitespace does not start slurping that prose,
# because a rationale word such as `deliberately` is not itself shaped like a code token. The
# pattern source reads `#\s*(?:(?P<prefix>ruff|flake8)\s*:\s*)?noqa`; after the `#`
# comes a backslash rather than whitespace or the words `ruff`/`flake8`/`noqa`, so this definition
# does not match its own text -- this module is itself a member of the derived lint surface
# (`_lint_surface_paths`), so a self-match would appear in `found` and break
# `test_the_only_ruff_suppression_is_the_documented_one`'s equality assertion below (GI-03: naming
# the derived-surface mechanism, not a self-scan assertion that does not exist).
_NOQA_DIRECTIVE = re.compile(
    r"#\s*(?:(?P<prefix>ruff|flake8)\s*:\s*)?noqa"
    r"(?:\s*:\s*(?P<codes>[A-Za-z]+[0-9]+(?:[\s,]+[A-Za-z]+[0-9]+)*))?",
    re.IGNORECASE,
)

# The value reported for a directive that names no code -- a bare line-scoped directive or a
# blanket file-scoped one, both of which suppress every rule on their scope. A single
# non-alphanumeric character, so it can never collide with a real rule code and can never be
# silently represented as an empty result.
_BLANKET_SUPPRESSION_SENTINEL = "*"

# CR-02 self-reference note: no literal directive (a `#` immediately followed, after optional
# whitespace and an optional `ruff:` prefix, by the word this pattern matches) may appear anywhere
# else in this module's own source -- every control below assembles one from fragments at call
# time via `_assemble_directive` instead of writing one as a contiguous literal.
_DIRECTIVE_MARKER = chr(35)  # the comment marker itself, held apart from any directive body


def _assemble_directive(body: str) -> str:
    """Join the comment marker to `body` at call time. `body` (e.g. "ruff: noqa: SIM103") never
    itself carries the comment marker, so no control input in this module is a contiguous literal
    directive -- see the CR-02 self-reference note above and the credential sweep's
    `_control_as_embedded_in_source` for the same fragment-assembly shape.
    """
    return f"{_DIRECTIVE_MARKER} {body}"


def _noqa_codes_in_source(source_text: str) -> set[str]:
    """Return every rule code named by a suppression directive in `source_text`, upper-cased. A
    directive naming no code contributes `_BLANKET_SUPPRESSION_SENTINEL` instead of nothing.

    CR-G02: a `flake8:`-prefixed directive that *does* name a code is also mapped to the sentinel,
    not the named code -- ruff itself treats the coded flake8-compatibility form as a whole-file
    blanket suppression, so reporting the code alone here would understate what the directive
    actually silences. The branch is keyed on the captured `prefix` group explicitly, not on the
    codes group happening to fail to match, so the mapping is a visible decision.
    """
    codes: set[str] = set()
    for line in source_text.splitlines():
        for match in _NOQA_DIRECTIVE.finditer(line):
            raw = match.group("codes")
            prefix = match.group("prefix")
            # The flake8-coded-to-blanket mapping named above, kept as its own named decision
            # rather than folded silently into "raw is None" so a reader sees it is a choice, not
            # an accident of the codes group failing to match.
            is_flake8_coded_blanket = (
                raw is not None and prefix is not None and prefix.lower() == "flake8"
            )
            if raw is None or is_flake8_coded_blanket:
                codes.add(_BLANKET_SUPPRESSION_SENTINEL)
            else:
                # GR-03: ruff itself honours whitespace-separated codes as well as
                # comma-separated ones, so the split must read both -- `raw.split(",")` alone
                # left a whitespace-separated second code invisible to this scanner while ruff
                # suppressed it.
                codes.update(code.upper() for code in re.split(r"[\s,]+", raw) if code)
    return codes


def _noqa_codes_in_comment_tokens(source_text: str) -> set[str]:
    """Return every rule code named by a suppression directive found in `source_text`'s own
    **comment tokens**, via Python's own tokenizer -- not in raw text (WR-G07). A directive quoted
    inside a string literal or docstring is not a comment token and is therefore never scored.

    GR-04: this function unions every comment token's own codes into one whole-file set, so it
    cannot tell "two directives on this file name BLE001" from "one directive names it" -- that
    dedup is exactly what let twelve of the tree's twenty-two live suppression directives sit
    outside a set-based pin. The real scan (`_find_ruff_suppressions`) therefore does not call
    this function; it calls `_noqa_codes_or_loud_failure`, which drives the same per-token
    predicate this function's loop body does (`_noqa_codes_in_source` applied to each `COMMENT`
    token's own text), counting rather than deduping. The quoted-directive reverse-control below
    is the one caller of this function that genuinely wants the deduped, whole-file view -- it
    asks only "is this code suppressed anywhere in this file's real comment tokens," never "how
    many times."
    """
    codes: set[str] = set()
    for token in tokenize.generate_tokens(io.StringIO(source_text).readline):
        if token.type == tokenize.COMMENT:
            codes.update(_noqa_codes_in_source(token.string))
    return codes


def _noqa_codes_or_loud_failure(entry: str, source_text: str) -> list[str]:
    """Every rule code named by a suppression directive found in `source_text`'s own comment
    tokens (WR-G07), one list entry per code per directive occurrence -- not deduped across the
    file (GR-04), so a caller can count directive occurrences rather than merely detect a code's
    presence. Deviation from this module's own interface sketch, disclosed in the plan `12-16`
    SUMMARY: the sketch names this helper's return type `set[str]`; a `set` is exactly the shape
    that loses the multiplicity GR-04 exists to restore, so it returns `list[str]` instead, with
    duplicates preserved.

    GW-02: a file whose comment tokens cannot be extracted -- an unterminated string, an
    unbalanced bracket, or a syntax error -- is a loud failure here: a plain `AssertionError`
    naming `entry` and the tokenizer's own error, never a silently skipped file (the accounting
    hole WR-07 closed on the credential-sweep side). The pre-fix `except` clause named an
    exception attribute this interpreter's `tokenize` module has never defined (measured:
    `dir(tokenize)` names only `TokenError`); the wrong name evaluated only when an exception
    actually propagated out of the `try`, so the module imported and every test passed while the
    handler itself was dead code -- the first genuinely untokenizable file would have raised
    `AttributeError`, uncaught, instead of this docstring's promised `AssertionError`.
    `test_an_untokenizable_surface_file_is_a_loud_failure` below is the named test that drives
    this exact function and proves the handler is reachable.

    Pure -- no `Path`, no file I/O -- so that test can drive this exact code path directly with a
    literal string, never writing an untokenizable file into this protected worktree.
    """
    codes: list[str] = []
    try:
        for token in tokenize.generate_tokens(io.StringIO(source_text).readline):
            if token.type == tokenize.COMMENT:
                codes.extend(_noqa_codes_in_source(token.string))
    except (tokenize.TokenError, SyntaxError, UnicodeDecodeError) as exc:
        raise AssertionError(f"{entry} could not be tokenized: {exc}") from exc
    return codes


def _find_ruff_suppressions(paths: list[Path]) -> Counter[tuple[str, str]]:
    """Scan every path's own comment tokens for suppression directives (WR-G07), counting one
    occurrence per matched directive per file -- never one per distinct code per file (GR-04).
    A file carrying two directives that each name the same code contributes 2 to that pair's
    count, not 1: the tree carries 22 live suppression directives across 10 distinct `(file,
    code)` pairs, and a scan that returns a plain `set[tuple[str, str]]` (as this one did before
    GR-04) cannot see the 12 directives that share a pair with another directive already
    counted. `tests/test_lint_line_length_regression.py`'s `_multiset_symmetric_difference_message`
    solved the identical defect class for its own duplicate-carrying identity pin, with `Counter`
    rather than a set; this is the same fix applied here. Delegates the per-file scan and its
    loud-failure guard entirely to `_noqa_codes_or_loud_failure` (GW-02) rather than carrying its
    own `try`/`except`, so the control driving that guard drives this function's real code path.
    """
    offenders: Counter[tuple[str, str]] = Counter()
    for path in paths:
        entry = path.resolve().relative_to(REPO_ROOT).as_posix()
        source_text = path.read_text(encoding="utf-8")
        for code in _noqa_codes_or_loud_failure(entry, source_text):
            offenders[(entry, code)] += 1
    return offenders


# Deviation, recorded in 05-04-SUMMARY.md: D5-05's plan text assumed a zero-suppression starting
# point ("no suppression exists yet"). Running the scanner below against the real tree found
# pre-existing suppression comments naming rule BLE001, each already carrying its own inline
# rationale citing D-05 ("classify, never propagate"). These predate this phase and are not new
# suppressions this phase is choosing to permit -- they are Phase 1-4's own documented
# exception-handling convention.
#
# Correction (05-11, CR-04): an earlier version of this comment claimed ruff's own error output
# never reports rule BLE001 because that rule sits outside ruff's default rule selection. That
# claim is measurably false in this tree. Two commands establish the correction, both re-runnable:
# `./.venv/Scripts/python.exe -m ruff check --show-settings src/hayes_verify/aa4_real_evidence.py`
# lists blind-except under `linter.rules.enabled`, and a bare `except Exception:` written to a
# throwaway file under `.pytest-temp/` and linted in-tree reports exactly one BLE001 finding. The
# true reason ruff reports zero BLE001 findings on the AA4 surface is that the suppression comments
# below already suppress it -- cause and effect inverted in the earlier text, which is the same
# class of defect this file exists to gate.
#
# CR-04's second correction: the scan below was previously scoped to `src/hayes_verify/aa4_*.py`
# (8 of the 47-file derived AA4 lint surface), which is why a second suppression this phase added,
# on a `tests/` file, arrived without ever widening `_PHASE_5_ADDED_RUFF_SUPPRESSIONS`. The scan is
# now driven by `_derive_aa4_lint_surface()`, the same derivation every other Phase 5 gate uses, and
# the re-derived set below adds one pre-existing suppression on a prior-phase test file (D5-04: that
# file itself is not modified) and the genuinely-missed phase-5 addition.
#
# Splitting the pinned set into "pre-existing" and "added by this phase" keeps D5-05's literal claim
# ("SIM103 is closed by exactly one line-scoped suppression, this phase's one documented exception")
# checkable against the pre-existing-BLE001 subset. GR-04 correction: the two frozensets below pin
# the *distinct pairs* found on disk, never a hand-picked subset compared only to itself (T-2-43's
# shape) -- but a set of pairs cannot by itself distinguish "the true, complete set" from "a subset
# standing in for a larger one with duplicates," which is exactly what let 12 of 22 live directives
# arrive unseen. `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` below is the constant that carries the
# multiplicity these two frozensets cannot: it is asserted equal in key-set to their union
# (`_DOCUMENTED_RUFF_SUPPRESSIONS`), so the three constants cannot drift apart. This phase in fact
# adds two documented suppressions; see `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` below.
_PRE_EXISTING_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = frozenset(
    {
        ("src/hayes_verify/aa4_fixture_evidence_provider.py", "BLE001"),
        ("src/hayes_verify/aa4_git_object_provider.py", "BLE001"),
        ("src/hayes_verify/aa4_github_app_launcher.py", "BLE001"),
        ("src/hayes_verify/aa4_live_runtime.py", "BLE001"),
        ("src/hayes_verify/aa4_real_evidence.py", "BLE001"),
        ("src/hayes_verify/aa4_run_orchestration.py", "BLE001"),
        ("src/hayes_verify/aa4_run_record_sink.py", "BLE001"),
        ("tests/test_aa4_run_orchestration_checkpoint_record.py", "BLE001"),
    }
)
assert len(_PRE_EXISTING_RUFF_SUPPRESSIONS) == 8

# The two suppressions this phase adds -- D5-05's documented exceptions. CR-04 found the second: a
# suppression comment naming BLE001 on `tests/test_aa4_suite_checkpoint_record.py`'s broad catch,
# added by this phase but invisible to the pre-05-11 `src/`-only scan. A third suppression naming a
# pair not already in `_DOCUMENTED_RUFF_SUPPRESSIONS` now requires a deliberate edit to this
# constant and cannot arrive quietly (T-5-35). GR-04 correction: a *duplicate* of an
# already-pinned pair -- a second directive naming a pair already in this set -- is caught only by
# `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS`'s multiset equality below, not by this frozenset, which can
# only ever grow or shrink membership, never count repetition.
_PHASE_5_ADDED_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = frozenset(
    {
        ("src/hayes_verify/aa4_real_evidence.py", "SIM103"),
        ("tests/test_aa4_suite_checkpoint_record.py", "BLE001"),
    }
)
assert len(_PHASE_5_ADDED_RUFF_SUPPRESSIONS) == 2

# The rationale words each phase-added suppression's adjacent comment must carry (D5-05), keyed by
# the same (file, code) pair the suppression is pinned under -- so a future edit that strips either
# explanation and leaves a bare suppression behind fails this test (T-5-36).
_SUPPRESSION_RATIONALE_WORDS: dict[tuple[str, str], tuple[str, ...]] = {
    ("src/hayes_verify/aa4_real_evidence.py", "SIM103"): ("deliberately uniform", "900ecc7b10"),
    ("tests/test_aa4_suite_checkpoint_record.py", "BLE001"): ("pytest's own", "skipped type"),
}

_DOCUMENTED_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = (
    _PRE_EXISTING_RUFF_SUPPRESSIONS | _PHASE_5_ADDED_RUFF_SUPPRESSIONS
)

# GR-04: the true, complete count of directive *occurrences* found on disk, measured from the
# post-GR-03 scanner over `_lint_surface_paths()` -- 22 directives across the 10 distinct pairs
# `_DOCUMENTED_RUFF_SUPPRESSIONS` pins by membership alone. A set of pairs cannot tell "22
# occurrences across 10 pairs" from "10 occurrences," which is precisely the gap that let 12 live
# directives sit outside a membership-only pin. This constant is what
# `test_the_only_ruff_suppression_is_the_documented_one` asserts `Counter` equality against, so a
# second directive naming an already-pinned pair is visible, not merely a second pair.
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
# The counted pin and the two shipped frozensets must never drift apart (T-12H-17): the same key
# set, pinned by every one of this phase's three constants.
assert set(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS) == _DOCUMENTED_RUFF_SUPPRESSIONS


def _lint_surface_paths() -> list[Path]:
    """The full derived AA4 lint surface as absolute paths, sorted -- CR-04's fix. Driven by
    `_derive_aa4_lint_surface()`, the same derivation every other Phase 5 gate uses, rather than a
    second `src/`-only glob that structurally cannot reach a suppression added to a test file.
    """
    return sorted(REPO_ROOT / entry for entry in _derive_aa4_lint_surface())


def _carrier_line_indices(lines: list[str], code: str) -> list[int]:
    """The index of every line in `lines` that both names `code` and carries a directive
    `_NOQA_DIRECTIVE` matches -- the suppression's own carrier line(s) (WR-G07), never the whole
    file.
    """
    return [i for i, line in enumerate(lines) if code in line and _NOQA_DIRECTIVE.search(line)]


def _carrier_lines(lines: list[str], code: str) -> list[str]:
    """Every carrier line's own text -- see `_carrier_line_indices`. The real rationale check and
    its carrier-line reverse-control both build on this one predicate.
    """
    return [lines[i] for i in _carrier_line_indices(lines, code)]


def _adjacent_comment_block(lines: list[str], carrier_index: int) -> str:
    """`lines[carrier_index]` joined with the contiguous run of comment lines immediately above it
    (WR-G07's one permitted adjacency). Deviation from the plan's literal "one adjacent line": the
    real SIM103 rationale on `aa4_real_evidence.py` is a four-line prose paragraph immediately
    above its directive, not one line, so a single-line lookback fails a genuine, correctly-written
    suppression. Walking upward while each preceding line is itself a comment stays strictly
    adjacent -- it stops at the first non-comment line or the top of the file -- and never falls
    back to searching the whole file, which is exactly the search WR-G07 found and this replaces.
    """
    block_start = carrier_index
    while block_start > 0 and lines[block_start - 1].strip().startswith("#"):
        block_start -= 1
    return " ".join(lines[block_start : carrier_index + 1])


def _suppression_multiset_difference_message(
    found: Counter[tuple[str, str]], expected: dict[tuple[str, str], int]
) -> str:
    """A GR-04 failure message naming what arrived and what left, respecting multiplicity --
    `Counter` subtraction in both directions, the same shape
    `tests/test_lint_line_length_regression.py`'s `_multiset_symmetric_difference_message` uses
    for its own duplicate-carrying identity pin: a plain set difference would hide a second
    directive landing on an already-pinned pair, reporting no difference at all.
    """
    expected_counts = Counter(expected)
    arrived = sorted((found - expected_counts).elements())
    left = sorted((expected_counts - found).elements())
    return f"arrived: {arrived}; left: {left}"


def test_the_only_ruff_suppression_is_the_documented_one() -> None:
    """T-5-35/T-5-36/T-5-122: "passes clean" must not come to mean "everything inconvenient was
    suppressed," and the one documented `src/` exception must not widen into an edit of verified
    Phase 3 logic. Scoped to the full derived AA4 lint surface (CR-04) -- not a `src/`-only subset
    that cannot see a suppression added to a test file.

    Pins the *complete* count found on disk (`_DOCUMENTED_RUFF_SUPPRESSION_COUNTS`), not a
    hand-picked subset and not a bare set of distinct pairs (GR-04): a `Counter` equality is what
    makes a second directive landing on an already-pinned pair visible, since a set-of-pairs
    equality cannot distinguish one occurrence of a pair from two. See the module-level comment
    above `_PRE_EXISTING_RUFF_SUPPRESSIONS` for why the pre-existing D-05 `BLE001` suppressions are
    accounted for separately from what this phase itself adds.
    """
    surface = _lint_surface_paths()
    assert surface, "AA4 lint surface derivation found nothing -- vacuous"

    # Non-vacuity, mandatory (T-5-122): the scan surface must actually reach test files and must
    # exceed the old 8-file `src/hayes_verify/aa4_*.py` subset, so a future narrowing back to that
    # subset fails here rather than silently shrinking the scan CR-04 exists to widen.
    assert len(surface) > 8, f"lint surface unexpectedly narrow: {len(surface)} files"
    relative_surface = [path.relative_to(REPO_ROOT).as_posix() for path in surface]
    assert any(entry.startswith("tests/") for entry in relative_surface), (
        "lint surface carries no tests/ path -- the CR-04 widening did not take effect"
    )

    found = _find_ruff_suppressions(surface)
    assert found == Counter(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS), (
        _suppression_multiset_difference_message(found, _DOCUMENTED_RUFF_SUPPRESSION_COUNTS)
    )

    # Non-vacuity, mandatory (CR-02): all five previously-pinned directive shapes must still be
    # detected, each assembled from fragments via `_assemble_directive` per the self-reference note
    # above. The first two -- bare and blanket -- report the sentinel, never an empty result.
    assert _noqa_codes_in_source(_assemble_directive("noqa")) == {_BLANKET_SUPPRESSION_SENTINEL}
    assert _noqa_codes_in_source(_assemble_directive("ruff: noqa")) == {
        _BLANKET_SUPPRESSION_SENTINEL
    }
    assert _noqa_codes_in_source(_assemble_directive("ruff: noqa: SIM103")) == {"SIM103"}
    assert _noqa_codes_in_source(_assemble_directive("NOQA: E501")) == {"E501"}
    synthetic_inline_directive = "if True:  " + _assemble_directive("noqa: SIM999") + "\n    pass\n"
    assert _noqa_codes_in_source(synthetic_inline_directive) == {"SIM999"}

    # Non-vacuity, mandatory (CR-G02): the flake8-compatibility blanket forms are also detected.
    # A single line at the top of a source file that ruff's own `--isolated` run confirms silences
    # the whole file must never report an empty set here.
    assert _noqa_codes_in_source(_assemble_directive("flake8: noqa")) == {
        _BLANKET_SUPPRESSION_SENTINEL
    }
    # Ruff itself treats the coded flake8 form as a blanket file suppression, not a coded one --
    # this is ruff's own semantics being reported faithfully, not a limitation of this parser.
    assert _noqa_codes_in_source(_assemble_directive("flake8: noqa: BLE001")) == {
        _BLANKET_SUPPRESSION_SENTINEL
    }

    # Non-vacuity, mandatory (WR-G06): a rationale with no punctuation separator after the code must
    # yield the code alone, never the whole sentence swallowed as a "code".
    assert _noqa_codes_in_source(
        _assemble_directive("noqa: SIM103 deliberately uniform shape")
    ) == {"SIM103"}
    # The existing in-tree style -- a rationale after a dash -- is pinned too, so narrowing the
    # codes group cannot silently break the shipped suppressions' own shape.
    assert _noqa_codes_in_source(
        _assemble_directive("noqa: BLE001 -- rationale after a dash")
    ) == {"BLE001"}

    # GR-03, two-directional: ruff itself honours whitespace-separated codes as well as
    # comma-separated ones -- measured (ruff 0.16.3): a 126-column line carrying
    # `noqa: BLE001 E501` draws no E501, while the same line carrying `noqa: BLE001` alone does.
    # A second whitespace-separated code must be returned, both with and without a following
    # dash-introduced rationale.
    assert _noqa_codes_in_source(_assemble_directive("noqa: BLE001 SIM103")) == {
        "BLE001",
        "SIM103",
    }
    assert _noqa_codes_in_source(
        _assemble_directive("noqa: BLE001 SIM103 -- classify, never propagate")
    ) == {"BLE001", "SIM103"}

    # T-5-36/WR-G07: each phase-added suppression's rationale must be present on the suppression's
    # own carrier line -- the one line that both names the code and carries a directive -- never
    # merely somewhere in the file. A future edit that strips the inline explanation and leaves the
    # phrase sitting elsewhere in the file must fail this test.
    for entry, code in _PHASE_5_ADDED_RUFF_SUPPRESSIONS:
        lines = (REPO_ROOT / entry).read_text(encoding="utf-8").splitlines()
        carrier_indices = _carrier_line_indices(lines, code)
        assert len(carrier_indices) == 1, (
            f"{entry}: expected exactly one {code} directive carrier line, "
            f"found {len(carrier_indices)}"
        )
        carrier_index = carrier_indices[0]
        # WR-G07's one explicitly permitted adjacency: the rationale may sit on the carrier line
        # itself or on the contiguous comment block immediately above it (never anywhere else in
        # the file -- see `_adjacent_comment_block`'s docstring for why this is a block, not a
        # single line).
        search_text = _adjacent_comment_block(lines, carrier_index)
        rationale_words = _SUPPRESSION_RATIONALE_WORDS.get((entry, code))
        assert rationale_words is not None, (
            f"{entry}/{code} is pinned in _PHASE_5_ADDED_RUFF_SUPPRESSIONS but has no entry in "
            f"_SUPPRESSION_RATIONALE_WORDS -- a third suppression must not be pinned without one"
        )
        for word in rationale_words:
            assert word.lower() in search_text.lower(), (
                f"{entry}: {code}'s carrier line (and the contiguous comment block immediately "
                f"above it, if any) does not carry the rationale phrase {word!r}"
            )


def test_quoted_directive_is_not_scored_by_the_comment_token_path() -> None:
    """WR-G07 reverse-control: a directive that exists only inside a string literal is honoured by
    neither ruff nor a real gate reader, but the raw-text scanner still reports it. Pinning the
    difference between `_noqa_codes_in_source` (raw text) and `_noqa_codes_in_comment_tokens`
    (comment tokens only) is what fails if the real scan (`_find_ruff_suppressions`) ever reverts
    to scanning raw text -- exactly the hole that makes the gate go red for a non-suppression on a
    47-file surface that includes every AA4 test file.
    """
    synthetic_source = f'"""{_assemble_directive("noqa: SIM103")}"""\n'

    # The raw-text scanner cannot tell a directive inside a string literal from a real comment.
    assert _noqa_codes_in_source(synthetic_source) == {"SIM103"}

    # The comment-token scanner can: the directive sits inside a STRING token, never a COMMENT
    # token, so it is not scored.
    assert _noqa_codes_in_comment_tokens(synthetic_source) == set()


def test_an_untokenizable_surface_file_is_a_loud_failure() -> None:
    """GW-02's accounting hole, driven rather than asserted: the handler must be reachable and
    must name the path, not merely be described as reachable in prose. An unterminated bracket
    (`"x = (\\n"`) is the shape that arises from a truncated file on the real surface -- measured
    (this interpreter): `tokenize.generate_tokens` raises `tokenize.TokenError` on it, and
    `dir(tokenize)` names no other exception attribute at all, so the pre-fix `except` clause
    naming one raised `AttributeError` instead of ever reaching its own `AssertionError`. Uses a
    plain `try`/`except AssertionError`/`else` rather than `pytest.raises`, so this file gains no
    new import and the exact-equality sanctioned-imports pin needs no thought.
    """
    synthetic_entry = "synthetic/untokenizable_probe.py"
    try:
        _noqa_codes_or_loud_failure(synthetic_entry, "x = (\n")
    except AssertionError as exc:
        message = str(exc)
        assert synthetic_entry in message, f"failure message omits the path: {message!r}"
        assert "could not be tokenized" in message, f"failure message wrong shape: {message!r}"
    else:
        raise AssertionError(
            "_noqa_codes_or_loud_failure did not raise on unterminated-bracket source -- the "
            "loud-failure handler is not reachable"
        )

    # Reverse control, mandatory: the same helper on ordinary tokenizable source returns the
    # codes that source's comment tokens name, proving this is a scanner with a guard, not a
    # guard that always raises.
    ordinary_source = "x = 1  " + _assemble_directive("noqa: BLE001") + "\n"
    assert _noqa_codes_or_loud_failure("synthetic/ordinary_probe.py", ordinary_source) == [
        "BLE001"
    ]


def test_carrier_line_rationale_check_rejects_a_rationale_present_elsewhere_in_the_file() -> None:
    """WR-G07 reverse-control: `_carrier_lines` -- the strict, non-adjacency predicate -- reports
    only the directive's own line, never a comment line sitting immediately above it. Under the old
    whole-file substring search a rationale phrase anywhere in the file would incorrectly satisfy
    the check; this predicate reads only the one line the plan's carrier-line recipe names.
    """
    lines = [
        "# a comment naming the rationale phrase immediately above the directive",
        _assemble_directive("noqa: SIM103"),
    ]
    carrier = _carrier_lines(lines, "SIM103")
    assert len(carrier) == 1, "the synthetic directive line must be the sole carrier"
    assert "rationale phrase" not in carrier[0].lower(), (
        "the carrier-line predicate must read only the suppression's own line, "
        "not text sitting on an adjacent or unrelated line in the same file"
    )


def test_adjacent_comment_block_does_not_reach_past_a_non_comment_line() -> None:
    """WR-G07 reverse-control for the one deliberate widening beyond the plan's literal text
    (`_adjacent_comment_block`'s docstring): the block walks upward through contiguous comment
    lines only, and stops the instant it meets a non-comment line -- it must never fall back to the
    whole file. A rationale phrase sitting one non-comment line further up is reported as missing.
    """
    lines = [
        "# a rationale phrase written above an unrelated statement",
        "x = 1",
        "# a directly adjacent comment carrying no rationale at all",
        _assemble_directive("noqa: SIM103"),
    ]
    carrier_index = _carrier_line_indices(lines, "SIM103")[0]
    block = _adjacent_comment_block(lines, carrier_index)
    assert "a directly adjacent comment carrying no rationale at all" in block
    assert "rationale phrase" not in block, (
        "the adjacent-comment-block predicate must stop at the first non-comment line, "
        "never reaching back across it to the whole file"
    )


def test_the_new_suppression_lands_only_on_the_flagged_second_clause() -> None:
    """Deviation, recorded in 05-04-SUMMARY.md: the plan's literal acceptance shape ("`grep -c
    noqa` prints `1`") assumed `src/hayes_verify/aa4_real_evidence.py` carried zero pre-existing
    `noqa` comments. It does not -- four pre-existing D-05 `BLE001` suppressions already exist in
    this file (see `_PRE_EXISTING_RUFF_SUPPRESSIONS` above), so the true post-edit count is five,
    not one. The check this phase's edit must actually satisfy is narrower and still fully
    checkable: exactly one `SIM103` suppression exists, it sits on the flagged `second` clause, and
    this phase's edit added exactly one net new `noqa`-carrying line to the file.
    """
    target = REPO_ROOT / "src" / "hayes_verify" / "aa4_real_evidence.py"
    lines = target.read_text(encoding="utf-8").splitlines()

    sim103_lines = [line for line in lines if "SIM103" in line]
    assert len(sim103_lines) == 1, f"expected exactly one SIM103 suppression, found {sim103_lines}"
    assert "0 <= second <= 59" in sim103_lines[0], (
        f"SIM103 suppression is not on the flagged `second` clause: {sim103_lines[0]!r}"
    )

    noqa_lines = [line for line in lines if "noqa" in line]
    assert len(noqa_lines) == 5, (
        "expected 4 pre-existing BLE001 lines + 1 new SIM103 line = 5 noqa-carrying lines in "
        f"aa4_real_evidence.py, found {len(noqa_lines)}: {noqa_lines}"
    )


# ---- D5-04: the extended git diff --quiet pin, itself checked by a derived test -----------------

# The eleven prior-phase name markers Phases 2, 3 and 4's own file-surface gates use (union of
# `tests/test_aa4_live_runtime_purity.py`'s four, `tests/test_aa4_real_evidence_purity.py`'s four,
# and `tests/test_aa4_run_orchestration_purity.py`'s three), per 05-CONTEXT.md's D5-16 table.
_PRIOR_PHASE_NAME_MARKERS: tuple[str, ...] = (
    "aa4_ctrl039",
    "aa4_live_runtime",
    "aa4_git_object_provider",
    "aa4_governed_result",
    "aa4_real_evidence",
    "aa4_fixture_evidence",
    "aa4_evidence_contract",
    "aa4_one_run_authorization",
    "aa4_run_orchestration",
    "aa4_run_record_sink",
    "aa4_sealed_run_record",
)
assert len(_PRIOR_PHASE_NAME_MARKERS) == 11

# Deviation, recorded in 05-04-SUMMARY.md: 05-04-PLAN.md's own `<interfaces>` block names a
# ten-`tests/test_aa4_*.py`-file extended pin (plus `pyproject.toml` and `contracts.py`). Deriving
# the prior-phase test surface by the eleven markers above -- exactly as this task's own action
# text specifies -- found nine further marker-matching prior-phase test files the ten-file list
# omitted: `tests/test_aa4_ctrl039_target_binding_schema.py`, `tests/test_aa4_evidence_contract.py`,
# `tests/test_aa4_fixture_evidence_provider.py`, `tests/test_aa4_git_object_provider.py`,
# `tests/test_aa4_governed_result_schema.py`, `tests/test_aa4_one_run_authorization_artifact.py`,
# `tests/test_aa4_real_evidence_checkpoint_record.py`, `tests/test_aa4_run_record_sink.py`, and
# `tests/test_aa4_sealed_run_record_schema.py`. Every one of these already sits inside a prior
# phase's own derived file-surface gate and is therefore exactly the class of file D5-04 exists to
# pin. Widening only adds paths -- nothing named in the plan's own `<interfaces>` block was dropped
# (D5-04's "do not weaken... do not drop a path" instruction) -- and both forms of the widened pin
# were measured this session to exit 0, so no existing pin breaks by extending it (05-04-SUMMARY.md
# records both exit statuses).
_EXTENDED_PIN_PATHS: tuple[str, ...] = (
    "pyproject.toml",
    "src/hayes_verify/contracts.py",
    "tests/test_aa4_ctrl039_target_binding_schema.py",
    "tests/test_aa4_evidence_contract.py",
    "tests/test_aa4_fixture_evidence_provider.py",
    "tests/test_aa4_git_object_provider.py",
    "tests/test_aa4_github_app_launcher.py",
    "tests/test_aa4_governed_result_schema.py",
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_live_runtime.py",
    "tests/test_aa4_live_runtime_purity.py",
    "tests/test_aa4_one_run_authorization_artifact.py",
    "tests/test_aa4_real_evidence.py",
    "tests/test_aa4_real_evidence_checkpoint_record.py",
    "tests/test_aa4_real_evidence_purity.py",
    "tests/test_aa4_run_orchestration.py",
    "tests/test_aa4_run_orchestration_checkpoint_record.py",
    "tests/test_aa4_run_orchestration_fixtures.py",
    "tests/test_aa4_run_orchestration_purity.py",
    "tests/test_aa4_run_record_sink.py",
    "tests/test_aa4_sealed_run_record_schema.py",
)
assert len(_EXTENDED_PIN_PATHS) == 21


def _derive_prior_phase_test_surface() -> set[str]:
    """Every `tests/test_aa4_*.py` file whose name carries one of the eleven prior-phase name
    markers, derived from the tree rather than trusted from a hand-written enumeration (T-2-43's
    mitigation shape).
    """
    discovered: set[str] = set()
    tests_dir = REPO_ROOT / "tests"
    for path in sorted(tests_dir.glob("test_aa4_*.py")):
        if any(marker in path.name for marker in _PRIOR_PHASE_NAME_MARKERS):
            discovered.add(path.resolve().relative_to(REPO_ROOT).as_posix())
    return discovered


def test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads() -> None:
    """T-5-37/T-5-38: the D5-04 extended pin must not drift out of date as the surface grows -- a
    prior-phase test file that appears later and carries one of the eleven markers, but is absent
    from `_EXTENDED_PIN_PATHS`, fails this test rather than silently going unpinned.
    """
    derived = _derive_prior_phase_test_surface()
    assert derived, "prior-phase test surface derivation found nothing -- vacuous derivation"

    pin_set = set(_EXTENDED_PIN_PATHS)
    missing = derived - pin_set
    assert not missing, f"prior-phase test file(s) absent from the extended pin: {sorted(missing)}"

    for entry in _EXTENDED_PIN_PATHS:
        assert (REPO_ROOT / entry).is_file(), f"pinned path no longer exists: {entry}"

    # Non-vacuity, mandatory: a synthetic marker-carrying path absent from the pin must be
    # reportable as missing by the same predicate the real assertion above uses.
    synthetic_marker_path = "tests/test_aa4_run_orchestration_PROBE_DELETE_ME.py"
    assert any(marker in Path(synthetic_marker_path).name for marker in _PRIOR_PHASE_NAME_MARKERS)
    assert synthetic_marker_path not in pin_set
