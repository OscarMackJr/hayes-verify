"""Phase 24's own governance file: the `24-*.md` document sweep, and ACQUIRE-04's fixture-coverage
tests.

**Three scopes, and what is deliberately not here.** First, the interpreter-binding and bare-runner
sweep over this phase's `24-*.md` documents (T-1-28, T-24-18). Second, the raw-byte check over the
same documents. Third, ACQUIRE-04: the named tests that the repository-wide credential sweep
reaches every file in every fixture directory this phase created, and that no recorded fixture
carries credential or token material. TARGET-02's byte-unchanged allowlist pin and its sibling
checks are **not** here -- they live in `tests/test_demo1a_target_allowlist_pins.py`, and this file
makes no claim about them.

**ACQUIRE-04's stated limit, which is real.** `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES` below is
**this phase's own** declared tuple. A later phase's fixture directory is covered by the
repository-wide sweep the moment it is tracked -- that coverage does not depend on being named here
-- but it is not *named* here until the phase that creates it names it. So this file proves
coverage of what it declares, never coverage of every fixture directory that will ever exist.

CLAUDE.md § Environment invariants records the hazard as measured, not hypothetical: a sibling
worktree at `C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the
system interpreter, so an unbound interpreter silently analyses and tests the **wrong repository**.

`tests/test_demo1a_*.py` and `src/hayes_verify/demo1a_*.py` are already reached by
`tests/test_demo1a_phase_governance.py`'s own sweep. This file's scope is narrower and
complementary: only the `24-*.md` documents under this phase's own directory, which no prior sweep
reaches.

**The detectors are imported, never reimplemented.** `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance` by basename, the precedent
`tests/test_demo1a_phase23_governance.py` follows. A second regex written here would drift from the
shared one, and the drift would always be in the direction of passing (T-24-21; CLAUDE.md's own
T-1-19/T-1-22 failure class this repository has already suffered).

**The exclusion set is empty**, and `test_the_phase_twenty_four_sweep_carries_no_exclusion` asserts
that it is. The response to a future offender in a Phase 24 document is to fix the document, not to
exempt it.

**The reach legs observe the scanner (the Phase 22 IN-06 lesson).** The reach-check leg runs
`_unreached` over a constructed directory, so a scanner that ignored its input would fail it;
subtracting a name from the real scan result would not. **The raw-byte check** asserts no
`24-*.md` carries a carriage return, a NUL, or a raw U+2028 or U+2029 separator.

**Two stated limits, neither overstated.**

First, the raw-byte check reads the **working copy**, not the stored blob. `core.autocrlf` is
`true` in this repository and `.gitattributes` pins only five exact paths, so every `24-*.md` blob
is LF while a fresh checkout on Windows would materialise it CRLF and turn this check red. Measured
at plan-writing time: every `24-*.md` on disk carries zero carriage returns, and every staged blob
likewise. `tests/test_demo1a_phase23_governance.py` carries the identical check with the identical
exposure, and this file inherits it rather than widening `.gitattributes`, which would be the
repository-wide normalisation threat T-1-11 forbids. The check is exercised here, not proven
checkout-independent.

Second, the declared set names the eight plans this phase ships (`24-01-PLAN.md`..`24-08-PLAN.md`);
every later record of this phase (SUMMARYs, RED observations, review, verification, security, UAT)
is swept by the live glob but is not declared here, exactly as
`tests/test_demo1a_phase23_governance.py` states of its own set.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase24_governance.py
"""

from __future__ import annotations

import inspect
import os
import re
import subprocess
from pathlib import Path
from typing import Final

from test_aa4_suite_credential_sweep import (
    _is_offender,
    _read_text_or_none,
    _scanned_surface,
    _tracked_paths,
    _untracked_paths,
)
from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

from hayes_verify.aa4_git_object_provider import ALLOWED_GIT_ENV_NAMES, GIT_CONFIG_OVERRIDES

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_FOUR_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "24-target-resolution-fixture-acquisition"
)

_DOCUMENT_GLOB: Final[str] = "24-*.md"

# Deliberately empty, for the reason argued in the module docstring, and asserted empty by
# `test_the_phase_twenty_four_sweep_carries_no_exclusion`.
_EXCLUDED_DOCUMENTS: Final[frozenset[str]] = frozenset()

# The eight plans this phase ships (24-01..24-08), declared independently of the glob, so a plan
# that stopped being reached by the scanner is visible rather than silently absent from both sides.
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"24-{number:02d}-PLAN.md" for number in range(1, 9)
)

# The four raw byte sequences no Phase 24 document may carry, written as escapes: carriage return,
# NUL, and the UTF-8 encodings of U+2028 LINE SEPARATOR and U+2029 PARAGRAPH SEPARATOR.
_RAW_BYTE_KINDS: Final[tuple[tuple[str, bytes], ...]] = (
    ("CR", b"\x0d"),
    ("NUL", b"\x00"),
    ("U+2028", b"\xe2\x80\xa8"),
    ("U+2029", b"\xe2\x80\xa9"),
)


def _offenders(text: str) -> list[tuple[int, str]]:
    """Every line of `text` that trips either imported detector, as `(line_number, line)` pairs.

    1-indexed to match an editor's own numbering. The previous physical line is carried into the
    runner detector because its soft-wrap guard needs it: a Markdown paragraph can break a bound
    command across two physical lines, and the second line's first word is then a continuation
    rather than a fresh unbound command.
    """
    found: list[tuple[int, str]] = []
    previous_line = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            found.append((number, line))
        previous_line = line
    return found


def _globbed_paths(directory: Path = _PHASE_TWENTY_FOUR_DIR) -> list[Path]:
    """Every `24-*.md` document under `directory` (this phase's own directory by default), with
    nothing removed."""
    return sorted(directory.glob(_DOCUMENT_GLOB))


def _scanned_paths(directory: Path = _PHASE_TWENTY_FOUR_DIR) -> list[Path]:
    """Every `24-*.md` document under `directory` (this phase's own directory by default), outside
    `_EXCLUDED_DOCUMENTS`."""
    return [path for path in _globbed_paths(directory) if path.name not in _EXCLUDED_DOCUMENTS]


def _unreached(expected: tuple[str, ...], directory: Path) -> list[str]:
    """The names in `expected` that `_scanned_paths(directory)` does not return, in declared order.

    The scanner is looked up by name at call time, so the reach check observes whatever scanner
    the module carries, over the directory it is given."""
    reached = {path.name for path in _scanned_paths(directory)}
    return [name for name in expected if name not in reached]


def _directory_holding(directory: Path, names: tuple[str, ...]) -> None:
    """Write one empty file under `directory` for each of `names`."""
    for name in names:
        (directory / name).write_bytes(b"")


def _raw_byte_offences(data: bytes) -> list[str]:
    """One entry per kind among CR, NUL, U+2028 and U+2029 present in `data`, in that order."""
    return [kind for kind, sequence in _RAW_BYTE_KINDS if sequence in data]


# ---------------------------------------------------------------------------------------------
# The gate
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_four_document_invokes_an_unbound_interpreter() -> None:
    """T-24-18: no Phase 24 plan, context, research, RED or record document instructs a reader to
    run an unbound interpreter or the bare test-runner console script.

    A clean result here is only meaningful beside
    `test_the_bare_runner_sweep_fires_on_an_injected_line`, which proves the same `_offenders`
    function can report. The failure message names the file, the line number and the offending
    line, so a future offender is fixable without re-deriving the scan.
    """
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    offenders: list[str] = []
    for path in paths:
        for number, line in _offenders(path.read_text(encoding="utf-8")):
            offenders.append(f"{path.name}:{number}: {line}")
    assert offenders == [], "unbound interpreter or bare-runner invocation(s) found:\n" + "\n".join(
        offenders
    )


def test_the_phase_twenty_four_sweep_carries_no_exclusion() -> None:
    """The exclusion set is empty, and the scanned set is the globbed set with nothing removed.
    Adding an exemption moves this assertion; it cannot be done silently. The response to a future
    offender is to fix the document, never to exempt it."""
    assert len(_EXCLUDED_DOCUMENTS) == 0, sorted(_EXCLUDED_DOCUMENTS)
    globbed = _globbed_paths()
    assert globbed, "the glob found nothing -- the equality below would hold vacuously"
    assert _scanned_paths() == globbed


def test_every_phase_twenty_four_plan_is_reached_by_the_scanner() -> None:
    """The scan surface must actually contain all eight plans (24-01..24-08)."""
    assert len(_EXPECTED_PLAN_FILES) == 8
    missing = _unreached(_EXPECTED_PLAN_FILES, _PHASE_TWENTY_FOUR_DIR)
    assert missing == [], f"plans not reached by the scanner: {missing}"


def test_the_scanner_reach_check_fires_on_a_withheld_plan(tmp_path: Path) -> None:
    """Non-vacuity for the plan reach test: `_unreached` over a directory holding every declared
    plan reports nothing, and over the same directory missing one plan reports exactly that plan.
    An input-ignoring scanner fails this leg."""
    withheld = "24-03-PLAN.md"
    assert withheld in _EXPECTED_PLAN_FILES
    _directory_holding(tmp_path, _EXPECTED_PLAN_FILES)
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == []
    (tmp_path / withheld).unlink()
    assert _unreached(_EXPECTED_PLAN_FILES, tmp_path) == [withheld]


def test_the_bare_runner_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory. Both detector routes are exercised: an unbound interpreter
    with a module flag, and the test-runner console script opening a command as its first word,
    each injected into an in-memory copy of `24-CONTEXT.md`. No committed document is edited.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- this file is itself on
    `test_demo1a_phase_governance.py`'s scanned surface.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    document = _PHASE_TWENTY_FOUR_DIR / "24-CONTEXT.md"
    original = document.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy_one = original + "\n" + injected_interpreter + "\n"
    assert _offenders(copy_one) == [(line_count + 1, injected_interpreter)]

    injected_runner = f"{runner_word} tests/test_demo1a_target_resolution.py"
    copy_two = original + "\n\n" + injected_runner + "\n"
    assert _offenders(copy_two) == [(line_count + 2, injected_runner)]


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything. The
    repository-relative bound spelling every Phase 24 document uses is not an offender."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The resolver reaches subprocess only through demo1a_git_reader's own allowlist."
    assert _offenders(prose) == []


def test_no_phase_twenty_four_document_carries_a_carriage_return_or_a_raw_separator() -> None:
    """No `24-*.md` carries a CR, NUL, U+2028 or U+2029 byte sequence, read from raw bytes (a
    text-mode read would translate a CR away). See the module docstring's first stated limit: this
    proves the working copy clean, not the check checkout-independent."""
    paths = _globbed_paths()
    assert paths, "the glob found nothing -- this gate would pass vacuously"
    offences = {
        path.name: found for path in paths if (found := _raw_byte_offences(path.read_bytes()))
    }
    assert offences == {}, offences


def test_the_raw_byte_check_fires_on_a_planted_carriage_return() -> None:
    """Non-vacuity for the raw-byte check: clean in-memory bytes report nothing, and each of the
    four kinds planted into an in-memory copy of `24-CONTEXT.md` is reported, alone, by name."""
    clean = (_PHASE_TWENTY_FOUR_DIR / "24-CONTEXT.md").read_bytes()
    assert _raw_byte_offences(clean) == []
    for kind, sequence in _RAW_BYTE_KINDS:
        planted = clean + b"planted" + sequence + b"line\n"
        assert _raw_byte_offences(planted) == [kind], kind


# ---------------------------------------------------------------------------------------------
# Plan 24-08 Task 3 -- ACQUIRE-04: the credential sweep's coverage of this phase's fixtures
# ---------------------------------------------------------------------------------------------
#
# `tests/test_aa4_suite_credential_sweep.py` already derives its surface repository-wide, from
# `git ls-files` unioned with `git ls-files --others --exclude-standard`, so coverage of a tracked
# fixture directory *follows from placement*. That is an argument. ACQUIRE-04 asks for a test, and
# these are it -- with the leg that shows the same claim would fail for a fixture placed under a
# gitignored directory.
#
# **The detectors and the surface derivation are imported, never reimplemented** (T-24-110). A
# second local copy of `_is_offender` or `_scanned_surface` would drift from the pair this
# repository has already proved non-vacuous, and the drift would always be in the direction of
# passing.

# The two fixture directories Phase 24 created: `tests/fixtures/demo1a/target_repositories` by
# plan 24-03 (the committed fixture-repository recipe) and `tests/fixtures/demo1a/platform` by plan
# 24-04 (the two authored recorded platform responses). A Phase 25 fixture directory must be added
# to this tuple **in the phase that creates it** -- the repository-wide sweep covers it from its
# first commit regardless, but this phase-scoped coverage claim names only what is declared here.
PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES: Final[tuple[str, ...]] = (
    "tests/fixtures/demo1a/target_repositories",
    "tests/fixtures/demo1a/platform",
)

# Three files across the two directories at the end of Phase 24: one recipe document and two
# recorded responses. Pinned so a later deletion is visible as a failure rather than silently
# reducing the coverage this file claims to prove.
PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT: Final[int] = 3

# The two gitignored directory prefixes this leg measures against. `.gitignore` excludes
# `generated/` (line 11) and `evidence/` (line 12) and does **not** exclude `tests/fixtures/`; that
# asymmetry is what makes placement, not luck, the reason the fixtures above are covered.
_IGNORED_DIRECTORY_PREFIXES: Final[tuple[str, ...]] = ("generated/", "evidence/")

# Probe paths under each ignored prefix, for the ignore-rule half of the leg. Written as
# file-shaped paths under the directory rather than as the bare directory name, for a measured
# reason: `git check-ignore` decides a trailing-slash pattern by the path's directory-ness, and no
# `evidence` directory exists on disk, so the bare name `evidence` is reported **not ignored**
# while `evidence/<anything>` is reported ignored. A fixture is a file, so the file-shaped probe is
# also the shape the claim is actually about.
_IGNORED_DIRECTORY_PROBES: Final[tuple[str, ...]] = (
    "generated/a-phase-24-fixture-would-live-here.json",
    "evidence/a-phase-24-fixture-would-live-here.json",
)

_GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# A path may not begin with a dash and may carry only these characters, so no probe can become a
# flag on the way to argv (T-24-113).
_PROBE_PATH_PATTERN: Final[str] = r"[A-Za-z0-9_.][A-Za-z0-9_./-]*"
_PROBE_PATH_RE: Final[re.Pattern[str]] = re.compile(_PROBE_PATH_PATTERN)


def _hardened_git_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from an allowlist rather than inherited and
    filtered -- the `demo1a_git_reader._git_env` / `aa4_git_object_provider._git_env` shape.

    Rebuilding rather than filtering is what closes `GIT_DIR` and `GIT_WORK_TREE`, which silently
    **override** `-C`: an ambient `GIT_DIR` would send every probe below at a different repository
    while the `-C` argument still read correctly. `deferred-items.md` item 3 records that exact
    mechanism escaping a test helper's sandbox in this tree, so this is measured, not theoretical.
    """
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    return env


def _git_check_ignore(path: str) -> int:
    """`git check-ignore -q --no-index -- <path>`'s own return code: `0` when `.gitignore`'s rules
    exclude `path`, non-zero when they do not.

    The verb is the fixed literal `"check-ignore"`; `GIT_CONFIG_OVERRIDES` is passed as `-c`
    arguments *before* it, so an injected `core.*` setting cannot execute a program; the
    environment is rebuilt by `_hardened_git_env`; and a literal `--` separates options from the
    path. `path` comes from `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES`, from
    `_IGNORED_DIRECTORY_PROBES`, or from a path this file itself computes under `REPO_ROOT`, and is
    validated against `_PROBE_PATH_RE` before it reaches argv regardless of which.

    **`--no-index` is load-bearing and the reason is measured, not stylistic.** Without it,
    `check-ignore` consults the index and reports a *tracked* path as not ignored -- so bare
    `generated` exits `1` in this tree, because `generated/` holds 26 tracked files, even though
    `.gitignore:11` plainly excludes it. The question this leg asks is about the **ignore rules**,
    because those are what `git ls-files --others --exclude-standard` applies to an untracked
    fixture. `--no-index` asks that question; the default asks a different one.
    """
    if not _PROBE_PATH_RE.fullmatch(path):
        raise ValueError(f"probe path {path!r} does not match {_PROBE_PATH_PATTERN!r}")
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            *config_args,
            "check-ignore",
            "-q",
            "--no-index",
            "--",
            path,
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
        timeout=_GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return completed.returncode


def _fixture_files(directory: str) -> tuple[str, ...]:
    """Every file under `directory`, as repository-relative POSIX paths, found by `rglob` so a
    nested subdirectory added later is covered without editing this helper."""
    root = REPO_ROOT / directory
    return tuple(
        sorted(
            path.relative_to(REPO_ROOT).as_posix()
            for path in root.rglob("*")
            if path.is_file()
        )
    )


def test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory() -> None:
    """**ACQUIRE-04's named test** (T-24-109). Every file in every fixture directory this phase
    created appears in the repository-wide credential sweep's own derived surface.

    Three arms, and the second exists because the first alone would be vacuous: each declared
    directory must exist; each must hold at least one file, so the coverage claim is not made over
    an empty directory; and every file under each, found by `rglob`, must appear as a
    repository-relative POSIX path in `_scanned_surface()` -- the sweep's own function, imported.

    The measured total is pinned at `PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT`, so a later deletion
    fails this test rather than quietly shrinking what is being proved covered.
    """
    surface = set(_scanned_surface())
    assert surface, "the scanned-surface derivation found nothing -- this gate would be vacuous"

    total = 0
    for directory in PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES:
        root = REPO_ROOT / directory
        assert root.is_dir(), f"declared fixture directory does not exist: {directory}"

        entries = _fixture_files(directory)
        assert entries, f"declared fixture directory holds no file: {directory}"

        missing = [entry for entry in entries if entry not in surface]
        assert missing == [], (
            f"fixture file(s) under {directory} are outside the credential sweep's surface, so "
            f"ACQUIRE-04's coverage claim does not hold for them: {missing}"
        )
        total += len(entries)

    assert total == PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT, (
        f"the declared fixture directories now hold {total} files, not "
        f"{PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT} -- update the pin deliberately, with a reason"
    )


def test_the_fixture_coverage_check_would_miss_a_gitignored_directory(tmp_path: Path) -> None:
    """The leg for the coverage test above (T-24-109, T-24-111). The claim it makes is a property
    of **placement**, and this measures that the sweep genuinely honours that property -- so the
    same claim would fail for a fixture placed under a gitignored directory, which is exactly why
    `24-CONTEXT.md` forbids one.

    Four arms, and the third is a correction to a reading of this asymmetry that is not true.

    1. **The ignore rules.** A file-shaped probe under `generated/` and under `evidence/` is
       reported ignored; each declared fixture directory, and every file in it, is not.
    2. **The mechanism.** `git ls-files --others --exclude-standard` -- the untracked half of the
       sweep's surface -- returns no entry under either ignored prefix. That is the exclusion the
       coverage claim would run into.
    3. **What is *not* true, stated because the convenient version of this leg would assert it.**
       "No scanned path begins `generated/`" is **false** in this tree: `generated/` holds tracked
       files, and the sweep's *tracked* half reaches them regardless of `.gitignore`. Ignoring a
       directory does not remove already-committed content from the sweep. What is asserted here
       is the true statement: every scanned entry under an ignored prefix is there by virtue of
       being tracked, never by virtue of being an untracked fixture.
    4. **The planted demonstration**, which is what makes this a leg rather than an argument. An
       ordinary (non-credential) file written under `tmp_path` -- which resolves inside
       `pyproject.toml`'s fixed, gitignored `.pytest-temp` basetemp, inside this repository -- is
       reported ignored and is **absent** from `_scanned_surface()`, while the declared fixture
       files are present in the same derivation on the same run. One function, two placements,
       opposite answers.
    """
    for probe in _IGNORED_DIRECTORY_PROBES:
        assert _git_check_ignore(probe) == 0, (
            f"{probe} is not reported ignored -- .gitignore's generated/ and evidence/ rules are "
            "the premise of this whole leg"
        )

    for directory in PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES:
        assert _git_check_ignore(directory) != 0, (
            f"{directory} is reported ignored -- this phase's fixtures would be invisible to the "
            "sweep's untracked half"
        )
        for entry in _fixture_files(directory):
            assert _git_check_ignore(entry) != 0, entry

    untracked = set(_untracked_paths())
    ignored_untracked = sorted(
        entry for entry in untracked if entry.startswith(_IGNORED_DIRECTORY_PREFIXES)
    )
    assert ignored_untracked == [], (
        "the sweep's untracked half returned path(s) under a gitignored prefix -- "
        f"--exclude-standard is not being applied: {ignored_untracked}"
    )

    planted = tmp_path / "a-fixture-placed-under-an-ignored-directory.json"
    planted.write_text('{"fixture_kind": "NOT_A_CREDENTIAL"}\n', encoding="utf-8")
    assert tmp_path.is_relative_to(REPO_ROOT), (
        "pytest's basetemp no longer resolves inside this repository, so this arm no longer "
        "demonstrates anything about an in-repo gitignored directory -- see pyproject.toml's "
        "fixed --basetemp and .gitignore's .pytest-temp/ rule"
    )
    planted_entry = planted.relative_to(REPO_ROOT).as_posix()
    assert _git_check_ignore(planted_entry) == 0, planted_entry

    surface = set(_scanned_surface())
    tracked = set(_tracked_paths())

    assert planted_entry not in surface, (
        "a file written under the gitignored basetemp appeared in the credential sweep's "
        f"surface: {planted_entry}"
    )

    under_ignored = sorted(
        entry for entry in surface if entry.startswith(_IGNORED_DIRECTORY_PREFIXES)
    )
    untracked_under_ignored = [entry for entry in under_ignored if entry not in tracked]
    assert untracked_under_ignored == [], (
        "an untracked path under a gitignored prefix reached the scanned surface: "
        f"{untracked_under_ignored}"
    )

    for directory in PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES:
        for entry in _fixture_files(directory):
            assert entry in surface, entry


def test_no_phase_twenty_four_fixture_carries_credential_material() -> None:
    """ACQUIRE-04's second half (T-24-108). No file in either declared fixture directory carries
    credential or token material, measured through the suite sweep's own `_read_text_or_none` and
    `_is_offender` rather than a second local scan.

    The repository-wide sweep already covers these paths -- that is what the coverage test above
    proves. This is the phase-scoped statement of the same fact, expressed through the same
    detectors, so the two can never disagree. Every file must actually be *read*: a file
    `_read_text_or_none` returned `None` for would pass a naive version of this test by never being
    scanned at all, which is the WR-07 silent-skip failure the suite sweep itself was hardened
    against.
    """
    read = 0
    for directory in PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES:
        entries = _fixture_files(directory)
        assert entries, f"declared fixture directory holds no file: {directory}"
        for entry in entries:
            text = _read_text_or_none(REPO_ROOT / entry)
            assert text is not None, (
                f"{entry} could not be read as UTF-8, so it was never scanned -- an unreadable "
                "fixture is outside this claim, not inside it"
            )
            assert not _is_offender(text), f"{entry} carries credential or token material"
            read += 1

    assert read == PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT, read


def test_the_fixture_credential_scan_fires_on_a_planted_token(tmp_path: Path) -> None:
    """The leg for the scan above (T-24-108, T-24-111). A synthetic credential-shaped string
    written to a file under `tmp_path` and read back is reported by the same `_is_offender` the
    clean claim is made with.

    The string is joined from fragments at call time, so this file's own source never carries it
    contiguously -- this file is itself on the repository-wide sweep's surface, and a contiguous
    copy here would make it an offender needing its own exclusion, the circularity D5-12 rejected.

    It is written under `tmp_path` and nowhere else. That path resolves inside `pyproject.toml`'s
    fixed `.pytest-temp` basetemp, which `.gitignore:9` excludes, so nothing planted here can enter
    the sweep's own surface -- `test_the_fixture_coverage_check_would_miss_a_gitignored_directory`
    is the check that the exclusion is real rather than assumed. Never pass `--basetemp`: a
    non-ignored in-repo basetemp would make the repository-wide sweep fail on the run's own temp
    directory, which is what took plan 19-09 to UNMET.
    """
    planted_value = "gh" + "u" + "_" + ("A" * 36)
    planted = tmp_path / "planted_token.txt"
    planted.write_text(planted_value + "\n", encoding="utf-8")

    assert _is_offender(planted.read_text(encoding="utf-8")), (
        "a real-shaped token written to a temp path was not reported -- the detector this file's "
        "clean claim rests on does not fire"
    )

    assert not _is_offender("a bare " + ("gh" + "u" + "_") + " prefix in prose is not a secret"), (
        "the detector reported a bare prefix with no payload -- it is not discriminating, and a "
        "clean result from it would mean nothing"
    )


def test_the_credential_sweep_helpers_are_the_suite_sweeps_own() -> None:
    """T-24-110. The four helpers imported here are the *same objects* as the suite sweep's.

    A future local copy -- pasted in to "fix" an import, or to avoid a circular one -- would
    substitute unproved detectors for the ones this repository has already exercised against five
    token prefixes, seven PEM key types, two fence suffixes and a lower-case block. That
    substitution must fail loudly here rather than silently weakening every claim in this section.
    """
    import test_aa4_suite_credential_sweep as sweep

    assert _is_offender is sweep._is_offender
    assert _scanned_surface is sweep._scanned_surface
    assert _read_text_or_none is sweep._read_text_or_none
    assert _tracked_paths is sweep._tracked_paths
    assert _untracked_paths is sweep._untracked_paths


def test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection() -> None:
    """T-24-113's enforcing check.

    The plan's threat register dispositions T-24-113 `mitigate` and describes the helper's shape --
    a fixed verb literal, an allowlist-rebuilt environment -- but names no check over that shape.
    Under CLAUDE.md's own central rule that is a description of an intention, not a mitigation, so
    the check is written here rather than left as prose. It has three arms, one per mechanism the
    row names.

    1. **Argument injection.** A flag-shaped path is refused by `_PROBE_PATH_RE` before it can
       reach argv, so no probe can become an option. Asserted by driving the helper with one.
    2. **Ambient redirection.** `_hardened_git_env()` carries nothing outside
       `ALLOWED_GIT_ENV_NAMES` plus the three names it forces itself. `GIT_DIR` and
       `GIT_WORK_TREE` in particular -- which override `-C` -- can never survive into the child,
       whatever the ambient environment holds. Asserted against a planted pair rather than against
       the current environment, which happens not to carry either.
    3. **The verb.** The literal `"check-ignore"` appears in this file's own source exactly where
       the helper builds its argument list, and no caller-supplied string sits in the verb
       position -- asserted by reading the helper's source, so a later edit that parameterised the
       verb fails here.
    """
    for injected in ("--help", "-c core.pager=echo", "--git-dir=/elsewhere"):
        try:
            _git_check_ignore(injected)
        except ValueError:
            continue
        raise AssertionError(f"a flag-shaped probe path reached argv: {injected!r}")

    forced = {"GIT_CONFIG_NOSYSTEM", "GIT_TERMINAL_PROMPT", "GIT_OPTIONAL_LOCKS"}
    original = dict(os.environ)
    os.environ["GIT_DIR"] = str(REPO_ROOT / "a-planted-git-dir")
    os.environ["GIT_WORK_TREE"] = str(REPO_ROOT / "a-planted-work-tree")
    try:
        env = _hardened_git_env()
    finally:
        os.environ.clear()
        os.environ.update(original)

    assert "GIT_DIR" not in env, "a planted GIT_DIR survived into the child git's environment"
    assert "GIT_WORK_TREE" not in env, "a planted GIT_WORK_TREE survived into the child"
    leaked = sorted(set(env) - set(ALLOWED_GIT_ENV_NAMES) - forced)
    assert leaked == [], f"the child environment is filtered, not rebuilt: {leaked}"
    assert forced <= set(env), sorted(forced - set(env))

    # Read through `inspect.getsource`, never this file's whole text: the assertion below carries
    # the verb literal itself, so scanning the file would let this arm satisfy itself. The
    # helper's own source contains the argument list and nothing else of this module.
    helper_source = inspect.getsource(_git_check_ignore)
    assert '"check-ignore",' in helper_source, (
        "the verb is no longer a fixed literal in the helper's argument list"
    )
    assert tuple(inspect.signature(_git_check_ignore).parameters) == ("path",), (
        "the helper grew a second parameter -- a caller-supplied verb is exactly what T-24-113 "
        "dispositions against"
    )
