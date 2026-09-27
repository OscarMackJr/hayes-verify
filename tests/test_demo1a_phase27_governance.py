"""Phase 27's own governance file (D27-17, CERTIFY-03): the `27-*.md` document sweep for an
unbound interpreter or bare test-runner invocation (T-1-28), and the four written-record checks
CERTIFY-03 names -- no existing test deleted, `pyproject.toml` byte-identical to its `v3.0` blob,
no DEMO-0 artifact changed since `v3.0`, and `.gitattributes` unchanged since the phase start.

**What each check enforces.**
- `test_no_phase_twenty_seven_document_invokes_an_unbound_interpreter` /
  `test_the_phase_twenty_seven_sweep_fires_on_an_injected_line`: T-27-20 -- no Phase 27 plan,
  SUMMARY, the ledger or the packet invokes the unbound interpreter (T-1-28).
- `test_no_test_function_present_at_the_phase_start_is_missing_at_head` /
  `test_the_missing_test_check_fires_on_a_planted_deletion`: T-27-21 -- no test present at the
  phase start (`860f6aa110`) is missing at HEAD.
- `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob`,
  `test_no_demo0_artifact_has_changed_since_v3_0`,
  `test_gitattributes_has_not_changed_since_the_phase_start`: T-27-22 -- `pyproject.toml`, every
  DEMO-0 artifact and `.gitattributes` are unchanged (D27-17).
- `test_every_tracked_demo0_artifact_hashes_to_its_v3_0_blob_under_the_pinned_clean_filter`,
  `test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree`,
  `test_no_untracked_file_exists_under_the_demo0_directories`: WR-08, D27-12 -- CERTIFY-03's "no
  DEMO-0 artifact changed since v3.0" no longer depends on the index stat cache or the ambient,
  untracked `core.autocrlf` value; every tracked DEMO-0 path is re-hashed under the pinned clean
  filter and compared to its `v3.0` blob, the pin is shown load-bearing, and no untracked file
  exists under `generated/demo` or `docs/demo`.

**Scope and exclusions (design decision 4, `27-04-PLAN.md`).** The document sweep covers exactly
the files this phase's executors write -- `27-NN-PLAN.md`, `27-NN-SUMMARY.md`,
`27-RED-OBSERVATIONS.md` and `27-REVIEW-PACKET.md` -- at zero offences, with no exemption set. It
does not cover the five orchestrator-authored pre-planning documents (CONTEXT, DISCUSSION-LOG,
RESEARCH, PATTERNS, VALIDATION), which this phase may not edit (H6), nor the checkpoint record,
which will carry the developer's verbatim words that no sweep may force anyone to edit.

**No Phase 27 file is byte-compared here.** Unlike 27-03's supersession record, which pins new
tracked-file bytes, this file's own scope is interpreter/runner text and test-function presence
only -- so Phase 27 adds no `.gitattributes` pin for its own new files (27-03 design decision 1).

**The detectors are imported, never reimplemented**: `_line_has_offending_interpreter` and
`_line_has_offending_runner` come from `test_demo0_phase_governance`, `_git_diff_quiet` and
`_REVISION_RE` from `test_demo1a_target_allowlist_pins` -- the same identity-import convention
`test_demo1a_phase26_governance.py` follows, for the same reason: a second local copy would drift,
and the drift would always be in the direction of passing.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase27_governance.py
"""

from __future__ import annotations

import ast
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Final

from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)
from test_demo1a_target_allowlist_pins import _REVISION_RE, _git_diff_quiet

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

PHASE_TWENTY_SEVEN_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "27-certification-the-closing-review-gate"
)

PHASE_TWENTY_SEVEN_START_REVISION: Final[str] = "860f6aa110f29e8e9708e8e5254e448681afd792"
LAST_GITATTRIBUTES_EDIT_COMMIT: Final[str] = "e492d4e979bd8262ee28e87f2cead69458b61e0a"
V3_0_TAG_COMMIT: Final[str] = "c197a6f3f288d17aa81dc7649fb1790e396f25f1"

_SWEPT_DOCUMENT_RE: Final[re.Pattern[str]] = re.compile(
    r"^27-(?:\d{2}-(?:PLAN|SUMMARY)|RED-OBSERVATIONS|REVIEW-PACKET)\.md$"
)
_EXPECTED_PLAN_FILES: Final[tuple[str, ...]] = tuple(
    f"27-{number:02d}-PLAN.md" for number in range(1, 10)
)

_DOCUMENT_GLOB: Final[str] = "27-*.md"


def _git_bytes(args: list[str]) -> bytes:
    """Read-only git, run from test code rather than through any module under test."""
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        check=True,
    ).stdout


def _git_text(args: list[str]) -> str:
    return _git_bytes(args).decode("utf-8").strip()


def _resolved_head() -> str:
    """HEAD, resolved to a full SHA -- never the bare ref name -- so every revision this file
    reads is a written, pinned-shape record."""
    revision = _git_text(["rev-parse", "HEAD"])
    assert _REVISION_RE.fullmatch(revision), revision
    return revision


def _scanned_paths() -> list[Path]:
    """The document sweep's scope (design decision 4): every `27-*.md` document under this
    phase's own directory whose name matches `_SWEPT_DOCUMENT_RE` -- the plans, the SUMMARYs, the
    append-only ledger and the (not yet written) review packet. The five orchestrator-authored
    pre-planning documents and any checkpoint record are never members."""
    return sorted(
        path
        for path in PHASE_TWENTY_SEVEN_DIR.glob(_DOCUMENT_GLOB)
        if _SWEPT_DOCUMENT_RE.fullmatch(path.name)
    )


def _offenders(text: str) -> list[tuple[int, str]]:
    """Every line of `text` that trips either imported detector, as `(line_number, line)` pairs --
    1-indexed, the previous physical line carried in for the runner detector's soft-wrap guard,
    exactly `test_demo1a_phase26_governance.py::_offenders`'s own shape."""
    found: list[tuple[int, str]] = []
    previous_line = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            found.append((number, line))
        previous_line = line
    return found


def _tracked_test_blobs_at(revision: str) -> dict[str, str]:
    """`path -> blob object id` for every tracked `tests/**/*.py` file at `revision`, read
    through `git ls-tree -r -z`, never the working tree."""
    blobs: dict[str, str] = {}
    for record in _git_bytes(["ls-tree", "-r", "-z", revision, "--", "tests"]).split(b"\x00"):
        if not record:
            continue
        meta, raw_path = record.split(b"\t", 1)
        path = raw_path.decode("utf-8")
        if not path.endswith(".py"):
            continue
        _mode, _object_type, object_id = meta.decode("utf-8").split()
        blobs[path] = object_id
    return blobs


def _test_function_names(source: str) -> set[str]:
    """Every top-level and class-level function name beginning `test_` in `source`, found with
    `ast` -- never a nested (function-in-function) definition."""
    names: set[str] = set()
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(
            node, (ast.FunctionDef, ast.AsyncFunctionDef)
        ) and node.name.startswith("test_"):
            names.add(node.name)
        elif isinstance(node, ast.ClassDef):
            for child in node.body:
                if isinstance(
                    child, (ast.FunctionDef, ast.AsyncFunctionDef)
                ) and child.name.startswith("test_"):
                    names.add(child.name)
    return names


def _test_function_qualified_names_at(revision: str) -> set[str]:
    """`"<path>::<name>"` for every top-level or class-level `test_*` function in every tracked
    `tests/**/*.py` file at `revision` -- read through `git ls-tree` and `git cat-file blob`,
    never the working tree, so a checkout state can never change the answer."""
    names: set[str] = set()
    for path, blob in _tracked_test_blobs_at(revision).items():
        source = _git_bytes(["cat-file", "blob", blob]).decode("utf-8")
        for name in _test_function_names(source):
            names.add(f"{path}::{name}")
    return names


def _missing_test_functions(before: set[str], after: set[str]) -> list[str]:
    """The sorted qualified names present in `before` and absent from `after` -- pure, in-memory,
    no git call of its own. A test file present in `before` and absent from `after` reports every
    one of its own qualified names as missing, since none of them can be found in `after` either."""
    return sorted(before - after)


# ---------------------------------------------------------------------------------------------
# T-27-20: no Phase 27 document invokes the unbound interpreter or the bare test runner
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_seven_document_invokes_an_unbound_interpreter() -> None:
    """T-27-20. The swept set (design decision 4) carries zero offending lines."""
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    offenders: list[str] = []
    for path in paths:
        for number, line in _offenders(path.read_text(encoding="utf-8")):
            offenders.append(f"{path.name}:{number}: {line}")
    assert offenders == [], offenders


def test_every_phase_twenty_seven_plan_is_reached_by_the_sweep() -> None:
    """All nine plan files (`27-01-PLAN.md` .. `27-09-PLAN.md`) are members of the swept set."""
    names = {path.name for path in _scanned_paths()}
    for name in _EXPECTED_PLAN_FILES:
        assert name in names, name


def test_the_phase_twenty_seven_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg (T-27-20's negative control). Every synthetic offender is joined from
    fragments at test time, so this file's own source never carries the offending shape
    contiguously -- this file is itself on `tests/test_demo1a_phase_governance.py`'s own scanned
    surface."""
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    base_path = PHASE_TWENTY_SEVEN_DIR / "27-01-PLAN.md"
    original = base_path.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy = original + "\n" + injected + "\n"
    assert _offenders(copy) == [(line_count + 1, injected)]

    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(original + "\n" + bound + "\n") == []


# ---------------------------------------------------------------------------------------------
# T-27-21: no test present at the phase start is missing at HEAD
# ---------------------------------------------------------------------------------------------


def test_no_test_function_present_at_the_phase_start_is_missing_at_head() -> None:
    """T-27-21. Every top-level or class-level `test_*` function tracked at
    `PHASE_TWENTY_SEVEN_START_REVISION` is still present at HEAD."""
    before = _test_function_qualified_names_at(PHASE_TWENTY_SEVEN_START_REVISION)
    assert before, "the start-revision test-function set is empty -- this gate would be vacuous"
    after = _test_function_qualified_names_at(_resolved_head())
    assert _missing_test_functions(before, after) == []


def test_the_missing_test_check_fires_on_a_planted_deletion() -> None:
    """The non-vacuity leg: a planted removed function and a planted removed file are both
    reported; identical inputs report nothing. Pure and in-memory."""
    before = {
        "tests/test_x.py::test_a",
        "tests/test_x.py::test_b",
        "tests/test_y.py::test_c",
    }

    removed_function = before - {"tests/test_x.py::test_b"}
    assert _missing_test_functions(before, removed_function) == ["tests/test_x.py::test_b"]

    removed_file = before - {"tests/test_y.py::test_c"}
    assert _missing_test_functions(before, removed_file) == ["tests/test_y.py::test_c"]

    assert _missing_test_functions(before, before) == []


# ---------------------------------------------------------------------------------------------
# T-27-22: pyproject.toml, every DEMO-0 artifact and .gitattributes are unchanged
# ---------------------------------------------------------------------------------------------


def test_gitattributes_has_not_changed_since_the_phase_start() -> None:
    """D27-17. `.gitattributes` is byte-unchanged since the phase start, and its last edit is
    still `LAST_GITATTRIBUTES_EDIT_COMMIT`."""
    assert _git_diff_quiet(PHASE_TWENTY_SEVEN_START_REVISION, (".gitattributes",)) == 0
    assert (
        _git_text(["log", "-1", "--format=%H", "--", ".gitattributes"])
        == LAST_GITATTRIBUTES_EDIT_COMMIT
    )


def test_pyproject_toml_is_byte_identical_to_its_v3_0_blob() -> None:
    """CERTIFY-03. The working file's bytes equal its `v3.0` blob exactly, and the tree-to-tree
    diff against `v3.0` is empty."""
    working_bytes = (REPO_ROOT / "pyproject.toml").read_bytes()
    blob_bytes = _git_bytes(["cat-file", "blob", f"{V3_0_TAG_COMMIT}:pyproject.toml"])
    assert working_bytes == blob_bytes
    assert _git_diff_quiet(V3_0_TAG_COMMIT, ("pyproject.toml",)) == 0


def test_no_demo0_artifact_has_changed_since_v3_0() -> None:
    """CERTIFY-03. A tree-to-tree comparison, the working-tree legs of
    `tests/test_demo1a_demo0_byte_unchanged.py`'s own claim."""
    assert _git_diff_quiet(V3_0_TAG_COMMIT, ("generated/demo", "docs/demo")) == 0


# ---------------------------------------------------------------------------------------------
# WR-08 stubs (G8, RED): each models today's behaviour, so this Task's own RED failures are
# `AssertionError`s on the ambient/stat-cache defect, never `NameError`s. Task 2 replaces each with
# a pinned read (D27-12).
# ---------------------------------------------------------------------------------------------


def _pinned_hash_object(path: str) -> str:
    """WR-08, D27-12's pinned read: `git hash-object` under `-c core.autocrlf=true`, never the
    ambient, untracked repository-local setting `test_no_demo0_artifact_has_changed_since_v3_0`
    above effectively trusts. The same pin `test_demo1a_demo0_byte_unchanged.py` uses, defined
    again here since test files here do not import each other's private helpers."""
    return _git_text(["-c", "core.autocrlf=true", "hash-object", "--", path])


def _hash_object_of_bytes(data: bytes, *, path: str, autocrlf: str) -> str:
    """WR-08's load-bearing control: `git hash-object --stdin` over in-memory bytes, with the
    clean filter pinned explicitly by the caller -- never ambient. Never passes `-w`: nothing is
    ever written into the object database."""
    if autocrlf not in ("true", "false"):
        raise ValueError(f"autocrlf must be 'true' or 'false', got {autocrlf!r}")
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-c",
            f"core.autocrlf={autocrlf}",
            "-C",
            str(REPO_ROOT),
            "hash-object",
            "--stdin",
            f"--path={path}",
        ],
        input=data,
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8").strip()


def _untracked_demo0_problems(listing: str) -> list[str]:
    """WR-08: one problem per untracked path named in a `git ls-files --others` listing (design
    decision 1: without `--exclude-standard`, so an ignored file is seen too -- stricter than the
    reviewer's suggestion)."""
    return [f"{line}: untracked under a DEMO-0 directory" for line in listing.splitlines() if line]


def _demo0_v3_0_tracked_paths() -> tuple[str, ...]:
    """The tracked path set under `generated/demo` and `docs/demo` at `V3_0_TAG_COMMIT`, via
    `git ls-tree -r --name-only` -- never the working tree, so a checkout state can never change
    the set this compares HEAD's own tracked set against."""
    listing = _git_text(
        ["ls-tree", "-r", "--name-only", V3_0_TAG_COMMIT, "--", "generated/demo", "docs/demo"]
    )
    return tuple(sorted(line for line in listing.splitlines() if line))


def test_every_tracked_demo0_artifact_hashes_to_its_v3_0_blob_under_the_pinned_clean_filter() -> (
    None
):
    """WR-08, design decision 1. The tracked path set at HEAD equals the set at `v3.0`, and every
    path re-hashed through `_pinned_hash_object` equals its `v3.0` blob -- never the index stat
    entry `test_no_demo0_artifact_has_changed_since_v3_0` above trusts."""
    v3_0_paths = _demo0_v3_0_tracked_paths()
    assert v3_0_paths, "the v3.0 tracked-path derivation found nothing -- gate would be vacuous"

    head_paths = tuple(
        sorted(
            line
            for line in _git_text(["ls-files", "--", "generated/demo", "docs/demo"]).splitlines()
            if line
        )
    )
    assert head_paths == v3_0_paths

    for path in v3_0_paths:
        pinned_blob = _git_text(["rev-parse", f"{V3_0_TAG_COMMIT}:{path}"])
        assert _pinned_hash_object(path) == pinned_blob, path


def test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree() -> None:
    """WR-08, design decision 1's control. The criteria file's raw bytes, fed through
    `hash-object --stdin` under explicit `true` and explicit `false`, must disagree with each
    other: `true` gives the `v3.0` blob and `false` does not (measured: `9be5952c...` vs
    `8e696abd...`) -- proof that the pin is load-bearing, not incidental."""
    path = "generated/demo/demo_0_external_target_criteria.json"
    pinned_blob = _git_text(["rev-parse", f"{V3_0_TAG_COMMIT}:{path}"])
    data = (REPO_ROOT / path).read_bytes()

    assert _hash_object_of_bytes(data, path=path, autocrlf="true") == pinned_blob
    # 27-21, R27-06 (B), GC2-WR-03: the working-tree-bytes `false` leg above depended on the
    # checkout's own CRLF copy; this leg is checkout-independent, derived from the v3.0 blob.
    assert _crlf_pin_control_problems(path) == []


def test_no_untracked_file_exists_under_the_demo0_directories() -> None:
    """WR-08. `git ls-files --others` (without `--exclude-standard`, stricter than the reviewer's
    suggestion, so an ignored file is seen too) over `generated/demo` and `docs/demo` names
    nothing; `_untracked_demo0_problems` fires on a planted listing."""
    listing = _git_text(["ls-files", "--others", "--", "generated/demo", "docs/demo"])
    assert _untracked_demo0_problems(listing) == []

    assert _untracked_demo0_problems("generated/demo/planted.json\n") != []


# ---------------------------------------------------------------------------------------------
# 27-18: WR-08's remaining half, as far as additions allow (27-REVIEW-GAPCLOSURE.md). Everything
# below is an addition; no line above this banner is touched (G11, R27-01).
# ---------------------------------------------------------------------------------------------


def _fresh_scratch_index(directory: Path) -> str:
    """WR-08, design decision 7 (27-18-PLAN.md): a fresh git index built by `git read-tree HEAD`,
    written only to `<directory>/index` -- never the repository's own index (T-1-11). Returns the
    scratch index file's path."""
    index_path = str(directory / "index")
    env = os.environ.copy()
    env["GIT_INDEX_FILE"] = index_path
    subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "read-tree", "HEAD"],
        check=True,
        capture_output=True,
        env=env,
    )
    return index_path


def _pinned_demo0_diff_exit(*, index_file: str | None, autocrlf: str) -> int:
    """WR-08, design decision 7 (27-18-PLAN.md): `git diff --quiet <V3_0_TAG_COMMIT> --
    generated/demo docs/demo`'s own exit code, under an explicit, caller-supplied
    `-c core.autocrlf=<autocrlf>` -- never the ambient, untracked repository-local setting.
    `--no-optional-locks` stops the diff refreshing a scratch index, so every leg builds its own
    fresh index. When `index_file` is given it sets `GIT_INDEX_FILE`; `None` reads the
    repository's own index."""
    if autocrlf not in ("true", "false"):
        raise ValueError(f"autocrlf must be 'true' or 'false', got {autocrlf!r}")
    env = os.environ.copy()
    if index_file is not None:
        env["GIT_INDEX_FILE"] = index_file
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-c",
            f"core.autocrlf={autocrlf}",
            "-C",
            str(REPO_ROOT),
            "diff",
            "--quiet",
            V3_0_TAG_COMMIT,
            "--",
            "generated/demo",
            "docs/demo",
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=env,
    )
    return completed.returncode


def test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing() -> None:
    """WR-08, design decision 7 (27-18-PLAN.md). The real index under a pinned `autocrlf=true`
    reads `0`; a fresh scratch index under the same pin also reads `0`; the same scratch index
    under `autocrlf=false` does not; each scratch directory (T-1-11) is confirmed outside
    `REPO_ROOT` and its `_fresh_scratch_index` file exists; the repository's own index bytes
    (T-1-11) are unchanged before the first leg and after the last."""
    real_index_path = Path(_git_text(["rev-parse", "--git-path", "index"]))
    if not real_index_path.is_absolute():
        real_index_path = REPO_ROOT / real_index_path
    before = real_index_path.read_bytes()

    assert _pinned_demo0_diff_exit(index_file=None, autocrlf="true") == 0

    with tempfile.TemporaryDirectory() as scratch_dir:
        scratch_path = Path(scratch_dir).resolve()
        assert scratch_path != REPO_ROOT.resolve()
        assert REPO_ROOT.resolve() not in scratch_path.parents
        index_file = _fresh_scratch_index(scratch_path)
        assert Path(index_file).exists()
        assert _pinned_demo0_diff_exit(index_file=index_file, autocrlf="true") == 0

    with tempfile.TemporaryDirectory() as scratch_dir_false:
        scratch_path_false = Path(scratch_dir_false).resolve()
        assert scratch_path_false != REPO_ROOT.resolve()
        assert REPO_ROOT.resolve() not in scratch_path_false.parents
        index_file_false = _fresh_scratch_index(scratch_path_false)
        assert Path(index_file_false).exists()
        # 27-21, R27-06 (B), GC2-WR-03: the unconditional `!= 0` above depended on the checkout's
        # own CRLF copy; the expectation below is derived from the working tree's measured state.
        eols = _working_tree_eols(
            _git_text(["ls-files", "--eol", "--", "generated/demo", "docs/demo"])
        )
        assert sorted(eols) == list(_demo0_v3_0_tracked_paths())
        exit_false = _pinned_demo0_diff_exit(index_file=index_file_false, autocrlf="false")
        if _false_pinned_exit_must_be_nonzero(eols):
            assert exit_false != 0
        else:
            assert exit_false == 0

    after = real_index_path.read_bytes()
    assert after == before


# ---------------------------------------------------------------------------------------------
# 27-21: GC2-WR-03 fix under R27-06 (B). Lines 383 and 480 above are the only pre-existing lines
# this plan replaces, done in Task 2 -- no other line above this banner is touched (G11, R27-06).
# ---------------------------------------------------------------------------------------------

_DEMO0_CRLF_CONTROL_PATH: Final[str] = "generated/demo/demo_0_external_target_criteria.json"


def _scratch_tree_demo0_diff_exit(*, index_file: str, work_tree: Path, autocrlf: str) -> int:
    """27-21, GC2-WR-03, design decision 3 (the reviewer's own recommended fix). Diffs
    `V3_0_TAG_COMMIT` against a scratch work tree outside `REPO_ROOT` (T-1-11), under an explicit
    `-c core.autocrlf=<autocrlf>` and a caller-supplied scratch index file -- never the ambient
    setting and never the repository's own index or work tree."""
    if autocrlf not in ("true", "false"):
        raise ValueError(f"autocrlf must be 'true' or 'false', got {autocrlf!r}")
    resolved_work_tree = work_tree.resolve()
    resolved_root = REPO_ROOT.resolve()
    if resolved_work_tree == resolved_root or resolved_root in resolved_work_tree.parents:
        raise ValueError(f"work_tree must be outside REPO_ROOT, got {resolved_work_tree}")
    env = os.environ.copy()
    env["GIT_INDEX_FILE"] = index_file
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-c",
            f"core.autocrlf={autocrlf}",
            "-C",
            str(REPO_ROOT),
            f"--work-tree={resolved_work_tree}",
            "diff",
            "--quiet",
            V3_0_TAG_COMMIT,
            "--",
            "generated/demo",
            "docs/demo",
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=env,
    )
    return completed.returncode


def _crlf_pin_control_problems(path: str) -> list[str]:
    """27-21, GC2-WR-03, design decision 1: replaces a checkout-dependent working-tree-bytes
    control (the old line 383) with one derived from the pinned `v3.0` blob alone, never the
    working tree. Synthesizes CRLF bytes from the `v3.0` LF blob and requires the pin to matter --
    `true` must reproduce the blob and `false` must not, and a one-byte change must miss the blob
    under either setting. Calls the module-global `_hash_object_of_bytes` (never a local alias),
    so `test_the_synthesized_crlf_control_holds_and_fails_without_the_pin` can swap it for a
    mutant and prove the pin still matters. A git failure raises `CalledProcessError` and this
    fails closed."""
    problems: list[str] = []
    blob = _git_text(["rev-parse", f"{V3_0_TAG_COMMIT}:{path}"])
    lf_bytes = _git_bytes(["cat-file", "blob", f"{V3_0_TAG_COMMIT}:{path}"])
    if b"\r" in lf_bytes:
        problems.append(f"{path}: the v3.0 blob already carries CR")
        return problems

    crlf_bytes = lf_bytes.replace(b"\n", b"\r\n")
    if b"\r" not in crlf_bytes:
        problems.append(f"vacuous: {path}")
        return problems

    if _hash_object_of_bytes(crlf_bytes, path=path, autocrlf="true") != blob:
        problems.append(f"autocrlf=true: the pinned hash of {path} does not match the v3.0 blob")
    if _hash_object_of_bytes(crlf_bytes, path=path, autocrlf="false") == blob:
        problems.append(
            f"autocrlf=false: {path} matches the v3.0 blob -- the pin is not load-bearing"
        )

    changed_bytes = b" " + crlf_bytes
    for setting in ("true", "false"):
        if _hash_object_of_bytes(changed_bytes, path=path, autocrlf=setting) == blob:
            problems.append(
                f"one-byte change under autocrlf={setting}: {path} still matches the v3.0 blob"
            )
    return problems


def _working_tree_eols(listing: str) -> dict[str, str]:
    """27-21, GC2-WR-03, design decision 2: `path -> eol token` (the `w/` prefix removed) for a
    `git ls-files --eol` listing, never the working tree's own state directly -- the caller
    supplies the listing. Each non-empty line is split once on the single tab that separates the
    metadata from the path; the metadata's whitespace-separated tokens are searched for exactly
    one starting `w/`. Raises `ValueError` on a line with no tab, on metadata carrying zero or two
    or more `w/` tokens, or on a repeated path. Empty input gives `{}`."""
    eols: dict[str, str] = {}
    for line in listing.splitlines():
        if not line:
            continue
        if "\t" not in line:
            raise ValueError(f"no tab in eol listing line: {line!r}")
        metadata, path = line.split("\t", 1)
        w_tokens = [token for token in metadata.split() if token.startswith("w/")]
        if len(w_tokens) != 1:
            raise ValueError(f"metadata does not carry exactly one w/ token: {line!r}")
        if path in eols:
            raise ValueError(f"repeated path in eol listing: {path!r}")
        eols[path] = w_tokens[0][len("w/") :]
    return eols


def _false_pinned_exit_must_be_nonzero(eols: dict[str, str]) -> bool:
    """27-21, GC2-WR-03, design decision 2: the orchestrator's derived rule, replacing the old
    unconditional `!= 0` at line 480. `True` only when some tracked DEMO-0 path's working-tree eol
    is `crlf` -- the honest limit of design decision 7: a `w/mixed` or `w/none` copy is not
    counted, and that leg is disclosed, not widened (T-27-154)."""
    return any(eol == "crlf" for eol in eols.values())


def test_the_working_tree_eol_parse_fires_on_planted_listings() -> None:
    """27-21, design decisions 2 and 7 (GC2-WR-03). `_working_tree_eols` and
    `_false_pinned_exit_must_be_nonzero` on planted `git ls-files --eol` listings, never the
    working tree's own state, plus the real listing's coverage leg."""
    v3_0_paths = _demo0_v3_0_tracked_paths()

    def _planted_line(path: str, eol_token: str) -> str:
        return f"i/lf w/{eol_token} attr/                 \t{path}"

    all_lf_listing = "\n".join(_planted_line(path, "lf") for path in v3_0_paths)
    all_lf_eols = _working_tree_eols(all_lf_listing)
    assert all_lf_eols == {path: "lf" for path in v3_0_paths}
    assert _false_pinned_exit_must_be_nonzero(all_lf_eols) is False

    crlf_lines = [
        _planted_line(path, "crlf" if path == _DEMO0_CRLF_CONTROL_PATH else "lf")
        for path in v3_0_paths
    ]
    crlf_eols = _working_tree_eols("\n".join(crlf_lines))
    assert crlf_eols[_DEMO0_CRLF_CONTROL_PATH] == "crlf"
    assert _false_pinned_exit_must_be_nonzero(crlf_eols) is True

    mixed_lines = [
        _planted_line(path, "mixed" if path == _DEMO0_CRLF_CONTROL_PATH else "lf")
        for path in v3_0_paths
    ]
    mixed_eols = _working_tree_eols("\n".join(mixed_lines))
    assert mixed_eols[_DEMO0_CRLF_CONTROL_PATH] == "mixed"
    assert _false_pinned_exit_must_be_nonzero(mixed_eols) is False

    no_tab_listing = "i/lf w/lf attr/no-tab-anywhere-in-this-line.json"
    try:
        _working_tree_eols(no_tab_listing)
        raise AssertionError("expected ValueError for a line with no tab")
    except ValueError:
        pass

    no_w_token_listing = f"i/lf attr/                 \t{v3_0_paths[0]}"
    try:
        _working_tree_eols(no_w_token_listing)
        raise AssertionError("expected ValueError for metadata with no w/ token")
    except ValueError:
        pass

    two_w_tokens_listing = f"i/lf w/lf w/crlf attr/                 \t{v3_0_paths[0]}"
    try:
        _working_tree_eols(two_w_tokens_listing)
        raise AssertionError("expected ValueError for metadata with two w/ tokens")
    except ValueError:
        pass

    repeated_path_listing = "\n".join([_planted_line(v3_0_paths[0], "lf")] * 2)
    try:
        _working_tree_eols(repeated_path_listing)
        raise AssertionError("expected ValueError for a repeated path")
    except ValueError:
        pass

    assert _working_tree_eols("") == {}
    assert sorted({}) != list(v3_0_paths)

    real_listing = _git_text(["ls-files", "--eol", "--", "generated/demo", "docs/demo"])
    real_eols = _working_tree_eols(real_listing)
    assert sorted(real_eols) == list(v3_0_paths)


def test_the_synthesized_crlf_control_holds_and_fails_without_the_pin(monkeypatch) -> None:
    """27-21, design decisions 1 and 4 (GC2-WR-03). The real helper holds on the criteria file's
    v3.0 bytes, and four mutants of the module-global `_hash_object_of_bytes` each still trip it
    -- proof the pin still matters, never a control that passes for any hasher."""
    path = _DEMO0_CRLF_CONTROL_PATH
    assert _crlf_pin_control_problems(path) == []

    blob = _git_text(["rev-parse", f"{V3_0_TAG_COMMIT}:{path}"])
    lf_bytes = _git_bytes(["cat-file", "blob", f"{V3_0_TAG_COMMIT}:{path}"])
    assert b"\r" not in lf_bytes
    assert _hash_object_of_bytes(lf_bytes, path=path, autocrlf="true") == blob
    assert _hash_object_of_bytes(lf_bytes, path=path, autocrlf="false") == blob

    real_hash_object_of_bytes = _hash_object_of_bytes

    def _mutant_unpinned(data: bytes, *, path: str, autocrlf: str) -> str:
        del autocrlf
        completed = subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-C",
                str(REPO_ROOT),
                "hash-object",
                "--stdin",
                f"--path={path}",
            ],
            input=data,
            capture_output=True,
            check=True,
        )
        return completed.stdout.decode("utf-8").strip()

    def _mutant_always_true(data: bytes, *, path: str, autocrlf: str) -> str:
        del autocrlf
        return real_hash_object_of_bytes(data, path=path, autocrlf="true")

    def _mutant_always_false(data: bytes, *, path: str, autocrlf: str) -> str:
        del autocrlf
        return real_hash_object_of_bytes(data, path=path, autocrlf="false")

    def _mutant_returns_blob(data: bytes, *, path: str, autocrlf: str) -> str:
        del data, path, autocrlf
        return blob

    monkeypatch.setitem(globals(), "_hash_object_of_bytes", _mutant_unpinned)
    problems = _crlf_pin_control_problems(path)
    monkeypatch.undo()
    assert problems != [], problems

    monkeypatch.setitem(globals(), "_hash_object_of_bytes", _mutant_always_true)
    problems = _crlf_pin_control_problems(path)
    monkeypatch.undo()
    assert any("autocrlf=false" in p for p in problems), problems

    monkeypatch.setitem(globals(), "_hash_object_of_bytes", _mutant_always_false)
    problems = _crlf_pin_control_problems(path)
    monkeypatch.undo()
    assert any("autocrlf=true" in p for p in problems), problems

    monkeypatch.setitem(globals(), "_hash_object_of_bytes", _mutant_returns_blob)
    problems = _crlf_pin_control_problems(path)
    monkeypatch.undo()
    assert any("autocrlf=false" in p for p in problems), problems
    assert any("one-byte" in p for p in problems), problems

    assert _crlf_pin_control_problems(path) == []


def test_the_false_pinned_demo0_diff_is_load_bearing_in_a_scratch_work_tree() -> None:
    """27-21, design decision 3 (GC2-WR-03), the reviewer's own recommended fix. An LF scratch
    work tree reads 0 under both settings; a CRLF copy of the criteria file reads 0 only under
    `true`; a one-byte change reads non-zero under both -- proven outside `REPO_ROOT` (T-1-11) on
    any checkout, never on the working tree."""
    real_index_path = Path(_git_text(["rev-parse", "--git-path", "index"]))
    if not real_index_path.is_absolute():
        real_index_path = REPO_ROOT / real_index_path
    before = real_index_path.read_bytes()

    v3_0_paths = _demo0_v3_0_tracked_paths()

    def _exit(work_tree: Path, autocrlf: str) -> int:
        with tempfile.TemporaryDirectory() as idx_dir:
            index_file = _fresh_scratch_index(Path(idx_dir))
            return _scratch_tree_demo0_diff_exit(
                index_file=index_file, work_tree=work_tree, autocrlf=autocrlf
            )

    with tempfile.TemporaryDirectory() as work_dir:
        work_tree = Path(work_dir).resolve()
        assert work_tree != REPO_ROOT.resolve()
        assert REPO_ROOT.resolve() not in work_tree.parents

        for path in v3_0_paths:
            data = _git_bytes(["cat-file", "blob", f"{V3_0_TAG_COMMIT}:{path}"])
            assert b"\r" not in data, path
            dest = work_tree / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)

        assert _exit(work_tree, autocrlf="true") == 0
        assert _exit(work_tree, autocrlf="false") == 0

        criteria_dest = work_tree / _DEMO0_CRLF_CONTROL_PATH
        lf_bytes = criteria_dest.read_bytes()
        crlf_bytes = lf_bytes.replace(b"\n", b"\r\n")
        assert b"\r" in crlf_bytes
        criteria_dest.write_bytes(crlf_bytes)

        assert _exit(work_tree, autocrlf="true") == 0
        assert _exit(work_tree, autocrlf="false") != 0

        criteria_dest.write_bytes(b" " + crlf_bytes)
        assert _exit(work_tree, autocrlf="true") != 0
        assert _exit(work_tree, autocrlf="false") != 0

        criteria_dest.write_bytes(b" " + lf_bytes)
        assert _exit(work_tree, autocrlf="true") != 0
        assert _exit(work_tree, autocrlf="false") != 0

        with tempfile.TemporaryDirectory() as idx_dir:
            index_file = _fresh_scratch_index(Path(idx_dir))
            try:
                _scratch_tree_demo0_diff_exit(
                    index_file=index_file, work_tree=REPO_ROOT, autocrlf="true"
                )
                raise AssertionError("expected ValueError for work_tree=REPO_ROOT")
            except ValueError:
                pass

    after = real_index_path.read_bytes()
    assert after == before


# ---------------------------------------------------------------------------------------------
# GC4-WR-01 (27-REVIEW-GAPCLOSURE-4.md), under R27-06: the pin-dependence proof above runs on a
# copy of the diff helper, so nothing failed if `_pinned_demo0_diff_exit` itself lost its
# `-c core.autocrlf=<autocrlf>` pin. Addition only; no line above this banner is touched.
# ---------------------------------------------------------------------------------------------


def _pin_argv_problems(source: str, function_name: str) -> list[str]:
    """Pure: the problems with `function_name`'s pin in `source`. The function must exist exactly
    once, and every `subprocess.run` argv list literal in it must carry the constant `"-c"`
    immediately followed by an f-string whose text starts `core.autocrlf=` and whose only
    interpolation is the name `autocrlf` -- never a hard-coded value. Never raises on a parse."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return [f"source does not parse: {error}"]
    matches = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == function_name
    ]
    if len(matches) != 1:
        return [f"{function_name}: defined {len(matches)} times, expected exactly 1"]
    argv_lists = [
        call.args[0]
        for call in ast.walk(matches[0])
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Attribute)
        and call.func.attr == "run"
        and call.args
        and isinstance(call.args[0], ast.List)
    ]
    if not argv_lists:
        return [f"{function_name}: no subprocess.run argv list literal found"]
    problems: list[str] = []
    for argv in argv_lists:
        pinned = False
        for first, second in zip(argv.elts, argv.elts[1:], strict=False):
            if not (isinstance(first, ast.Constant) and first.value == "-c"):
                continue
            if not isinstance(second, ast.JoinedStr) or len(second.values) != 2:
                continue
            text, value = second.values
            if (
                isinstance(text, ast.Constant)
                and text.value == "core.autocrlf="
                and isinstance(value, ast.FormattedValue)
                and isinstance(value.value, ast.Name)
                and value.value.id == "autocrlf"
            ):
                pinned = True
        if not pinned:
            problems.append(f"{function_name}: argv lacks '-c' f'core.autocrlf={{autocrlf}}'")
    return problems


def test_the_real_pinned_diff_helper_keeps_its_autocrlf_pin() -> None:
    """GC4-WR-01. The real `_pinned_demo0_diff_exit` passes `-c` immediately followed by the
    f-string `core.autocrlf={autocrlf}` to git; a copy of its source with that pair removed, or
    with the value hard-coded, is reported."""
    source = Path(__file__).read_text(encoding="utf-8")
    assert _pin_argv_problems(source, "_pinned_demo0_diff_exit") == []

    # The mutants edit only the target function's own text: the same pin text also appears in
    # other helpers earlier in this file, so a whole-file replace would miss the target.
    start = source.index("def _pinned_demo0_diff_exit(")
    end = source.index("\ndef ", start + 1)
    body = source[start:end]
    pin = '            "-c",\n            f"core.autocrlf={autocrlf}",\n'
    assert body.count(pin) == 1, "the pin text the mutants edit was not found -- vacuous"
    unpinned = source[:start] + body.replace(pin, "") + source[end:]
    assert _pin_argv_problems(unpinned, "_pinned_demo0_diff_exit") != []
    hard_coded_body = body.replace('f"core.autocrlf={autocrlf}"', '"core.autocrlf=true"')
    hard_coded = source[:start] + hard_coded_body + source[end:]
    assert _pin_argv_problems(hard_coded, "_pinned_demo0_diff_exit") != []
    assert _pin_argv_problems(source, "_no_such_function") != []
