"""Phase 37 plan 07, task 2: fresh-process byte replay of the package and the test-only artifact
(SC2, D37-09, D37-10).

Four child processes are started once for the module, two for each document, each into a new empty
directory under `tmp_path_factory` and each with a different hash seed. The comparison is of raw
file bytes: there is no strip step and no allowlist of volatile keys. The package command is the
launcher module; the artifact command is the tests-side driver script. Each child is started with
`sys.executable`, which is the venv interpreter because this run was started from it. No child is
given an output directory inside the repository's committed or protected trees, and the real
`evidence/` tree is only read, before the first child starts and after the last returns.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_replay.py
"""

from __future__ import annotations

import hashlib
import inspect
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_driver as driver
import demo3_fixture_run_hygiene as hygiene
import pytest

import hayes_verify.demo3_fixture_run as entry

THIS = sys.modules[__name__]
REPO_ROOT = Path(__file__).resolve().parent.parent
VENV_ROOT = REPO_ROOT / ".venv"
SRC_PACKAGE = REPO_ROOT / "src" / "hayes_verify"
FIRST_FIXTURE = corpus.CLEAN_DIRECTORY
SECOND_FIXTURE = corpus.CLEAN_DIRECTORY
SEEDS = ("0", "12345")
CHILD_TIMEOUT_SECONDS = 600
LAUNCHER_MODULE = "hayes_verify.fixture_package_launcher"
DRIVER_SCRIPT = Path(driver.__file__).resolve()
NOT_UNDER = ("evidence", "generated", "docs", "src", "tests", "schemas", "contracts")
STDOUT_KEYS = {"file_name", "record_kind", "sha256", "byte_count"}
COMPARISON_NAME = "packages_agree_" + "except_volatile"
PACKAGE_GOLDEN = driver.PACKAGE_GOLDEN_PATH
TEST_ONLY_GOLDEN = driver.TEST_ONLY_GOLDEN_PATH


@dataclass(frozen=True)
class Child:
    """One finished child run."""

    label: str
    seed: str
    argv: tuple[str, ...]
    environment_seed: str
    out_dir: Path
    returncode: int
    stdout: bytes
    stderr: bytes
    file_name: str
    file_bytes: bytes


@dataclass(frozen=True)
class Runs:
    children: dict
    evidence_before: tuple
    evidence_after: tuple


# ---------------------------------------------------------------------------------------------
# Helpers (the named predicates; each is looked up through THIS at call time)
# ---------------------------------------------------------------------------------------------


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replay_problems(first: bytes, second: bytes) -> list[str]:
    """Problems found comparing the raw bytes of two runs. Nothing is stripped or ignored."""
    problems: list[str] = []
    if len(first) != len(second):
        problems.append(f"lengths differ: {len(first)} against {len(second)}")
    if first != second:
        shortest = min(len(first), len(second))
        offset = next((i for i in range(shortest) if first[i] != second[i]), shortest)
        problems.append(
            f"bytes differ at offset {offset}: sha256 {_sha256(first)} against {_sha256(second)}"
        )
    return problems


def assert_replays(first: bytes, second: bytes) -> None:
    """The assertion the replay tests use; it reads the comparison helper at call time."""
    problems = THIS.replay_problems(first, second)
    assert problems == [], problems


def volatile_allowlist_problems(paths: list[Path]) -> list[str]:
    """One problem per file whose text spells the demo1a volatile-key comparison's name."""
    return [
        f"{Path(path).name}: spells the volatile-key comparison"
        for path in paths
        if COMPARISON_NAME in Path(path).read_text(encoding="utf-8")
    ]


def signature_problems(function) -> list[str]:
    """A problem when `function` does not take exactly two parameters."""
    count = len(inspect.signature(function).parameters)
    return [] if count == 2 else [f"{function.__name__} takes {count} parameters, not 2"]


def evidence_problems(before: tuple, after: tuple) -> list[str]:
    """A problem when the two readings of the real evidence tree differ."""
    return [] if before == after else ["the real evidence tree differs between the readings"]


def stdout_problems(child: Child) -> list[str]:
    """Problems with the one JSON line a child printed, against the file it wrote. The only
    carriage return allowed is the one the platform's text-mode stdout adds to the terminator."""
    problems: list[str] = []
    body = child.stdout
    if body.endswith(b"\r\n"):
        body = body[:-2] + b"\n"
    if b"\r" in body:
        problems.append(f"{child.label}: stdout holds a carriage return beyond the line terminator")
    lines = body.decode("utf-8").splitlines()
    if len(lines) != 1:
        return problems + [f"{child.label}: stdout holds {len(lines)} lines, not 1"]
    printed = json.loads(lines[0])
    if set(printed) != STDOUT_KEYS:
        problems.append(f"{child.label}: stdout keys {sorted(printed)}")
    if printed.get("sha256") != _sha256(child.file_bytes):
        problems.append(f"{child.label}: printed sha256 differs from the file's")
    if printed.get("byte_count") != len(child.file_bytes):
        problems.append(f"{child.label}: printed byte_count differs from the file's")
    if printed.get("file_name") != child.file_name:
        problems.append(f"{child.label}: printed file_name differs from the file's")
    return problems


def _under(path: Path, root: Path) -> bool:
    return root == path or root in path.parents


def _start(label: str, argv_head: list[str], fixture: Path, seed: str, out_dir: Path) -> Child:
    argv = [*argv_head, "--fixture-dir", str(fixture), "--out-dir", str(out_dir)]
    environment = dict(os.environ)
    environment["PYTHONHASHSEED"] = seed
    completed = subprocess.run(
        argv,
        cwd=REPO_ROOT,
        env=environment,
        capture_output=True,
        check=False,
        timeout=CHILD_TIMEOUT_SECONDS,
    )
    file_name = entry.PACKAGE_FILE_NAME if label == "package" else entry.TEST_ONLY_FILE_NAME
    written = out_dir / file_name
    return Child(
        label=label,
        seed=seed,
        argv=tuple(argv),
        environment_seed=environment["PYTHONHASHSEED"],
        out_dir=out_dir,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
        file_name=file_name,
        file_bytes=written.read_bytes() if written.is_file() else b"",
    )


@pytest.fixture(scope="module")
def runs(tmp_path_factory: pytest.TempPathFactory) -> Runs:
    """Start the four children once. Each gets a new empty directory of its own."""
    before = hygiene.real_evidence_state()
    heads = {
        "package": [sys.executable, "-m", LAUNCHER_MODULE],
        "artifact": [sys.executable, str(DRIVER_SCRIPT)],
    }
    children: dict = {}
    for label, head in heads.items():
        for seed, fixture in zip(SEEDS, (FIRST_FIXTURE, SECOND_FIXTURE)):
            out_dir = tmp_path_factory.mktemp(f"replay_{label}_{seed}")
            children[(label, seed)] = _start(label, head, fixture, seed, out_dir)
    return Runs(children, before, hygiene.real_evidence_state())


def _pair(runs: Runs, label: str) -> tuple[Child, Child]:
    return runs.children[(label, SEEDS[0])], runs.children[(label, SEEDS[1])]


def _assert_pair_replays(runs: Runs, label: str) -> None:
    first, second = _pair(runs, label)
    assert first.returncode == 0, first.stderr[:200]
    assert second.returncode == 0, second.stderr[:200]
    assert first.out_dir != second.out_dir
    assert first.file_bytes != b"" and second.file_bytes != b""
    assert_replays(first.file_bytes, second.file_bytes)
    assert _sha256(first.file_bytes) == _sha256(second.file_bytes)


# ---------------------------------------------------------------------------------------------
# SC2 and D37-10
# ---------------------------------------------------------------------------------------------


def test_a_second_process_run_reproduces_the_package_byte_for_byte(runs: Runs) -> None:
    _assert_pair_replays(runs, "package")
    first, second = _pair(runs, "package")
    assert first.argv[:3] == (sys.executable, "-m", LAUNCHER_MODULE)
    assert first.argv[3:5] == ("--fixture-dir", str(FIRST_FIXTURE))
    assert first.argv[3:] != second.argv[3:]


def test_the_test_only_artifact_replays_byte_for_byte(runs: Runs) -> None:
    _assert_pair_replays(runs, "artifact")
    first, _second = _pair(runs, "artifact")
    assert first.argv[:2] == (sys.executable, str(DRIVER_SCRIPT))


def test_the_child_runs_equal_the_committed_goldens(runs: Runs) -> None:
    for label, golden in (("package", PACKAGE_GOLDEN), ("artifact", TEST_ONLY_GOLDEN)):
        for child in _pair(runs, label):
            assert child.returncode == 0, (label, child.stderr[:200])
            assert_replays(golden.read_bytes(), child.file_bytes)


def test_the_child_runs_leave_the_real_evidence_tree_unchanged(runs: Runs) -> None:
    assert THIS.evidence_problems(runs.evidence_before, runs.evidence_after) == []
    for child in runs.children.values():
        for name in NOT_UNDER:
            assert not _under(child.out_dir.resolve(), (REPO_ROOT / name).resolve()), child.label
    assert THIS.evidence_problems((("a", "1"),), (("a", "2"),)) != []
    assert THIS.evidence_problems(runs.evidence_before, hygiene.real_evidence_state()) == []


def test_the_replay_holds_under_different_hash_seeds(runs: Runs) -> None:
    for label in ("package", "artifact"):
        first, second = _pair(runs, label)
        assert (first.environment_seed, second.environment_seed) == SEEDS == ("0", "12345")
        assert_replays(first.file_bytes, second.file_bytes)


def test_the_child_interpreter_is_the_venv_interpreter(runs: Runs) -> None:
    assert _under(Path(sys.executable).absolute(), VENV_ROOT.absolute()), sys.executable
    for child in runs.children.values():
        assert child.argv[0] == sys.executable
    probe = "import hayes_verify, sys; print(hayes_verify.__file__)"
    for seed in SEEDS:
        environment = dict(os.environ)
        environment["PYTHONHASHSEED"] = seed
        completed = subprocess.run(
            [sys.executable, "-c", probe],
            cwd=REPO_ROOT,
            env=environment,
            capture_output=True,
            check=False,
            timeout=CHILD_TIMEOUT_SECONDS,
        )
        assert completed.returncode == 0, completed.stderr[:200]
        reported = Path(completed.stdout.decode("utf-8").strip()).resolve()
        assert _under(reported, SRC_PACKAGE.resolve()), reported


def test_the_child_stdout_names_the_same_digest_as_the_file(runs: Runs) -> None:
    assert len(runs.children) == 4
    for child in runs.children.values():
        assert child.returncode == 0, (child.label, child.stderr[:200])
        assert THIS.stdout_problems(child) == [], child.label
    first, _second = _pair(runs, "package")
    wrong = Child(**{**first.__dict__, "file_bytes": first.file_bytes + b"x"})
    assert THIS.stdout_problems(wrong) != []
    stray = Child(**{**first.__dict__, "stdout": first.stdout[:-1] + b"\r\r\n"})
    assert THIS.stdout_problems(stray) != []
    inner = first.stdout.replace(b'"byte_count"', b'\r"byte_count"')
    assert THIS.stdout_problems(Child(**{**first.__dict__, "stdout": inner})) != []


# ---------------------------------------------------------------------------------------------
# D37-09: the comparison is literal bytes, with nothing ignored
# ---------------------------------------------------------------------------------------------


def _planted_copies(golden: bytes) -> dict[str, bytes]:
    middle = bytearray(golden)
    middle[len(middle) // 2] ^= 0x01
    marker = b'"fixture_corpus_sha256": "'
    at = golden.index(marker) + len(marker)
    digest = bytearray(golden)
    digest[at] = ord("1") if golden[at] == ord("0") else ord("0")
    return {
        "one byte changed": bytes(middle),
        "trailing byte added": golden + b"\n",
        "line endings converted": golden.replace(b"\n", b"\r\n"),
        "one digest digit changed": bytes(digest),
    }


def test_the_replay_comparison_reports_a_planted_difference() -> None:
    golden = PACKAGE_GOLDEN.read_bytes()
    assert THIS.replay_problems(golden, golden) == []
    planted = _planted_copies(golden)
    assert len(planted) == 4
    for label, altered in planted.items():
        problems = THIS.replay_problems(golden, altered)
        assert problems != [], label
        assert any("bytes differ at offset" in problem for problem in problems), (label, problems)


def test_the_replay_comparison_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    golden = PACKAGE_GOLDEN.read_bytes()
    altered = _planted_copies(golden)["one byte changed"]
    assert_replays(golden, golden)
    with pytest.raises(AssertionError):
        assert_replays(golden, altered)
    monkeypatch.setattr(THIS, "replay_problems", lambda first, second: [])
    assert_replays(golden, altered)
    monkeypatch.undo()
    with pytest.raises(AssertionError):
        assert_replays(golden, altered)


def test_no_volatile_allowlist_is_used(tmp_path: Path) -> None:
    src = REPO_ROOT / "src" / "hayes_verify"
    swept = [Path(__file__), src / "demo3_fixture_run.py", src / "fixture_package_launcher.py"]
    assert THIS.volatile_allowlist_problems(swept) == []
    assert THIS.signature_problems(THIS.replay_problems) == []
    planted = tmp_path / "planted_module.py"
    planted.write_bytes(
        (src / "demo3_fixture_run.py").read_bytes() + f"\n{COMPARISON_NAME} = 1\n".encode()
    )
    assert THIS.volatile_allowlist_problems([planted]) != []

    def three_parameters(first, second, third):
        return []

    assert THIS.signature_problems(three_parameters) != []
