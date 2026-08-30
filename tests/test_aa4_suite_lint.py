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

**D5-07's lint surface (T-5-34).** The named command is
`./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/aa4_*.py
tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py`. `test_the_lint_command_reaches_every_derived_aa4_file`
derives the AA4 surface from the tree independently of that command and asserts every derived path
is matched by one of the four patterns -- so the surface can never silently shrink away from a
file the way `05-PATTERNS.md`'s own "No Analog Found" caveat predicted (confirmed this planning
session: the two non-`test_`-prefixed Phase 5 support modules match no three-pattern reading, which
is why a fourth pattern, `tests/aa4_*.py`, exists at all).

**The `**` matcher note.** `PurePath.match` has no recursive-glob form on Python 3.12
(`PurePath.full_match` arrives in 3.13), and plain `fnmatch.fnmatch` collapses `**` into one atomic
`.*?/` group that still demands exactly one path separator -- wrongly reporting
`tests/fixtures/aa4_purity/clean_control.py` (one directory deep) as unmatched. `_glob_segment_match`
below is a small recursive matcher, built on `fnmatch.fnmatchcase` for each single path segment,
that treats a `**` segment as zero-or-more path segments -- agreeing with what ruff itself resolves
(measured this session: `--show-files` reaches all nine `tests/fixtures/aa4_purity/*.py` files) and
with `05-04-PLAN.md`'s own `<glob_correction>` shell note.

**D5-05's suppression gate (T-5-35/T-5-36).** `test_the_only_ruff_suppression_is_the_documented_one`
pins the exact `(file, rule-code)` set of `# noqa` comments across the `src/hayes_verify/aa4_*.py`
surface. The set is not empty at this phase's start: seven pre-existing `# noqa: BLE001`
suppressions already exist (D-05's "classify, never propagate" convention, predating this phase --
`_PRE_EXISTING_RUFF_SUPPRESSIONS` below). This phase adds exactly one more, `SIM103` on
`aa4_real_evidence.py`'s flagged `second` clause (`_PHASE_5_ADDED_RUFF_SUPPRESSIONS`), together with
a check that its rationale words are present so a bare suppression can't survive a future edit that
strips the explanation.

**TEST-04's second half (T-5-42).** `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`
makes "the suite runs under the project's existing pytest configuration without modification" an
executable claim: the two `[tool.pytest.ini_options]` values, no `conftest.py` anywhere outside
`.venv`, and no `tests/__init__.py`.

**D5-04's extended pin (T-5-37/T-5-38), added in Task 3.** `test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads`
derives the prior-phase (Phases 1-4) `tests/test_aa4_*.py` surface by the eleven name markers
Phases 2, 3 and 4's own file-surface gates use, and asserts it is a subset of `_EXTENDED_PIN_PATHS`
-- the path list the named `git diff --quiet` pin actually runs against, held here as a module-level
constant so a later prior-phase test file absent from the pin fails this test rather than silently
going unpinned.
"""

from __future__ import annotations

import fnmatch
import os
import re
import tomllib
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


# ---- D5-05: the single ruff suppression gate ----------------------------------------------------

_NOQA_PATTERN = re.compile(r"#\s*noqa:\s*([A-Z0-9]+(?:\s*,\s*[A-Z0-9]+)*)")


def _noqa_codes_in_source(source_text: str) -> set[str]:
    """Return every rule code named by a `# noqa: CODE[,CODE...]` comment in `source_text`."""
    codes: set[str] = set()
    for line in source_text.splitlines():
        match = _NOQA_PATTERN.search(line)
        if match:
            codes.update(code.strip() for code in match.group(1).split(","))
    return codes


def _find_ruff_suppressions(paths: list[Path]) -> set[tuple[str, str]]:
    offenders: set[tuple[str, str]] = set()
    for path in paths:
        entry = path.resolve().relative_to(REPO_ROOT).as_posix()
        for code in _noqa_codes_in_source(path.read_text(encoding="utf-8")):
            offenders.add((entry, code))
    return offenders


# Deviation, recorded in 05-04-SUMMARY.md: D5-05's plan text assumed a zero-suppression starting
# point ("no suppression exists yet"), measured only against ruff's own error output -- which never
# reports rule `BLE001` because it is not in ruff's default rule selection (`pyproject.toml`
# selects nothing explicitly). Running the scanner below against the real tree found seven
# pre-existing suppression comments naming that rule, one per file, each already carrying its own
# inline rationale citing D-05 ("classify, never propagate"). These predate this phase and are not
# new suppressions this phase is choosing to permit -- they are Phase 1-4's own documented
# exception-handling convention.
# Splitting the pinned set into "pre-existing" and "added by this phase" keeps D5-05's literal claim
# ("SIM103 is closed by exactly one line-scoped suppression, this phase's one documented exception")
# true and checkable, while still pinning the scanner to the true, complete set found on disk --
# never a hand-picked subset compared only to itself (T-2-43's shape).
_PRE_EXISTING_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = frozenset(
    {
        ("src/hayes_verify/aa4_fixture_evidence_provider.py", "BLE001"),
        ("src/hayes_verify/aa4_git_object_provider.py", "BLE001"),
        ("src/hayes_verify/aa4_github_app_launcher.py", "BLE001"),
        ("src/hayes_verify/aa4_live_runtime.py", "BLE001"),
        ("src/hayes_verify/aa4_real_evidence.py", "BLE001"),
        ("src/hayes_verify/aa4_run_orchestration.py", "BLE001"),
        ("src/hayes_verify/aa4_run_record_sink.py", "BLE001"),
    }
)
assert len(_PRE_EXISTING_RUFF_SUPPRESSIONS) == 7

# Task 2: the single suppression this phase adds -- D5-05's one documented byte-level exception.
# A second suppression added by this phase requires a deliberate edit to this constant and cannot
# arrive quietly (T-5-35).
_PHASE_5_ADDED_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = frozenset(
    {("src/hayes_verify/aa4_real_evidence.py", "SIM103")}
)
assert len(_PHASE_5_ADDED_RUFF_SUPPRESSIONS) == 1

# The rationale words the suppression's adjacent comment must carry (D5-05) -- so a future edit
# that strips the explanation and leaves a bare suppression behind fails this test (T-5-36).
_SUPPRESSION_RATIONALE_WORDS: tuple[str, ...] = ("deliberately uniform", "900ecc7b10")

_DOCUMENTED_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = (
    _PRE_EXISTING_RUFF_SUPPRESSIONS | _PHASE_5_ADDED_RUFF_SUPPRESSIONS
)


def test_the_only_ruff_suppression_is_the_documented_one() -> None:
    """T-5-35/T-5-36: "passes clean" must not come to mean "everything inconvenient was
    suppressed," and the one documented exception must not widen into an edit of verified Phase 3
    logic. Scoped to `src/hayes_verify/aa4_*.py` -- the surface D5-05's suppression lives on.

    Pins the *complete* set found on disk (`_PRE_EXISTING_RUFF_SUPPRESSIONS |
    _PHASE_5_ADDED_RUFF_SUPPRESSIONS`), not a hand-picked subset -- see the module-level comment
    above for why the pre-existing D-05 `BLE001` suppressions are accounted for separately from
    what this phase itself adds.
    """
    src_surface = sorted((REPO_ROOT / "src" / "hayes_verify").glob("aa4_*.py"))
    assert src_surface, "src/hayes_verify aa4_*.py surface derivation found nothing -- vacuous"

    found = _find_ruff_suppressions(src_surface)
    assert found == set(_DOCUMENTED_RUFF_SUPPRESSIONS), (
        f"undocumented ruff suppression(s) found: {found - set(_DOCUMENTED_RUFF_SUPPRESSIONS)}; "
        f"documented suppression(s) no longer present: "
        f"{set(_DOCUMENTED_RUFF_SUPPRESSIONS) - found}"
    )

    # Non-vacuity, mandatory: a synthetic source string carrying a suppression comment must be
    # detected, proving the scanner can actually report an offender.
    assert _noqa_codes_in_source("if True:  # noqa: SIM999\n    pass\n") == {"SIM999"}

    # T-5-36: the suppression's rationale must be present inline in the module, not only in this
    # test -- a future edit that strips the explanation and leaves a bare suppression behind must
    # fail this test.
    for entry, code in _PHASE_5_ADDED_RUFF_SUPPRESSIONS:
        suppressed_text = (REPO_ROOT / entry).read_text(encoding="utf-8").lower()
        for word in _SUPPRESSION_RATIONALE_WORDS:
            assert word.lower() in suppressed_text, (
                f"{entry} carries {code} but its rationale is missing the word/phrase {word!r}"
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
