"""Phase 43 plan 06, the run service's one `-m` command: `run_service_entry.main`.

What this proves.
* SVC-02 / D43-15: `-m hayes_verify.run_service_entry` resolves to the repository file, which ends
  with the two-line `__main__` guard, and it is the only `run_service_*` module carrying one.
* D43-17 / R43-06: every outcome (exits 0, 30, 31, 32, 33, 34 and 35) prints exactly one stdout
  line holding one JSON object with exactly the eight envelope keys, codes and digests only, and
  nothing on stderr.
* R43-07 / R43-14: the closed hand-written parser refuses every argument list other than the
  seven flags once each; an unreadable or undecodable request or authorization file, a non-Z
  instant and a short commit are exit 35 with nothing written; a JSON null authorization is
  journaled SVC_AUTHORIZATION_ABSENT with exit 32.
* D43-04: the pinned applicability file is checked before submission; each of its three checks
  has one load-bearing leg (disarmed in memory through the `monkeypatch` fixture parameter, then
  restored), and the entry's constant is the committed file's digest.
* SC5, runtime half: with `os.environ` replaced by a recording mapping, the command reads no
  environment variable on any exit path; a read made inside the window is recorded, so the
  recorder is load-bearing. The entry's closure holds no argument-parser library.
* D44-03 / D44-05 / D44-17 (superseding D43-03 / T-43-14): the command reads the store's ledger
  as its consumed ids, and a second request with the same identity is answered as a duplicate.
* D43-16, working-directory half: changing the working directory changes nothing.

What this does not prove. The recorder sees reads made through the `os` module's `environ`
attribute (including `os.getenv` and `os.path` helpers that look it up); a binding of the
mapping taken before the window, or a read through the platform module directly, is not seen. The
module-location, clock and git halves of D43-16 are `tests/test_run_service_entry_gates.py`.
`main` is driven in-process with `capsys`; no process is started.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_command.py
"""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import shutil
from pathlib import Path
from typing import Final

import pytest
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_aa4_launcher_purity import import_closure
from test_run_service_applicability_pin import PINNED_RECORDS_SHA256
from test_run_service_authorization import (
    NOW,
    OTHER_COMMIT,
    VALID_AUTHORIZATION,
    VALID_REQUEST,
)
from test_run_service_entry import (
    BOUND_FILES,
    HAYES_COMMIT,
    PINNED_PATH,
    REPO_ROOT,
    _case,
    _files_under,
    _listing,
    _planted_unusable_corpus,
)
from test_run_service_store import _target_snapshot, leg_problems

import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_request as request_contract

SRC = REPO_ROOT / "src" / "hayes_verify"
ENTRY_PATH = SRC / "run_service_entry.py"
ENTRY_NAME = "hayes_verify.run_service_entry"
PINNED_RELATIVE: Final[str] = "docs/run_service/PINNED_APPLICABILITY_RECORDS.json"
GUARD_TAIL: Final[str] = 'if __name__ == "__main__":\n    raise SystemExit(main())'
# Pre-registered at planning (43-06-PLAN.md): the entry's closure tops after this plan.
EXPECTED_TOPS: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "collections",
        "datetime",
        "errno",
        "hashlib",
        "hayes_verify",
        "json",
        "jsonschema",
        "os",
        "pathlib",
        "re",
        "referencing",
        "sys",
        "tempfile",
        "typing",
    }
)
PARSER_LIBRARIES: Final[frozenset[str]] = frozenset({"argparse", "gettext", "locale"})
ARGUMENTS_REFUSED: Final[dict] = {
    "journal_entry": None,
    "package_sha256": None,
    "reason_code": "SVC_ARGUMENTS_REFUSED",
    "record_kind": "RUN_SERVICE_RESULT_ENVELOPE",
    "run_id": None,
    "submission": None,
    "terminal_record_sha256": None,
    "terminal_state": None,
}


# ---------------------------------------------------------------------------------------------
# Helpers: a fake repository with the pinned file, input files, one driven command
# ---------------------------------------------------------------------------------------------


def _input_bytes(value: object) -> bytes:
    return value if type(value) is bytes else chain.record_bytes(value)


def _command_case(
    tmp_path: Path, *, request: object = VALID_REQUEST, authorization: object = VALID_AUTHORIZATION
) -> dict:
    """A fresh store and fake repository (with a byte copy of the pinned file), and the request
    and authorization files beside them, never under the store root."""
    store_root, repository_root = _case(tmp_path)
    pinned = repository_root / PINNED_RELATIVE
    pinned.parent.mkdir(parents=True)
    pinned.write_bytes(PINNED_PATH.read_bytes())
    inputs = store_root.parent / "inputs"
    inputs.mkdir()
    request_file = inputs / "request.json"
    request_file.write_bytes(_input_bytes(request))
    authorization_file = inputs / "authorization.json"
    authorization_file.write_bytes(_input_bytes(authorization))
    return {
        "store_root": store_root,
        "repository_root": repository_root,
        "pinned": pinned,
        "request": request_file,
        "authorization": authorization_file,
        "fixture_dir": CLEAN_DIRECTORY,
    }


def _argv(case: dict, replaced: dict | None = None, omitted: str | None = None) -> list:
    values = {
        "--request": str(case["request"]),
        "--authorization": str(case["authorization"]),
        "--fixture-dir": str(case["fixture_dir"]),
        "--store-root": str(case["store_root"]),
        "--repository-root": str(case["repository_root"]),
        "--now": NOW,
        "--hayes-commit": HAYES_COMMIT,
        **(replaced or {}),
    }
    argv: list = []
    for flag, value in values.items():
        if flag != omitted:
            argv.extend([flag, value])
    return argv


def _main(capsys: pytest.CaptureFixture, argv: list) -> tuple[int, str, str]:
    capsys.readouterr()
    status = entry.main(argv)
    captured = capsys.readouterr()
    return status, captured.out, captured.err


def _envelope_of(out: str) -> dict:
    lines = out.split("\n")
    assert len(lines) == 2 and lines[1] == "", out
    parsed = json.loads(lines[0])
    assert type(parsed) is dict, out
    assert tuple(sorted(parsed)) == entry.ENVELOPE_KEYS, sorted(parsed)
    assert parsed["record_kind"] == "RUN_SERVICE_RESULT_ENVELOPE"
    return parsed


def _changed_blob_bytes() -> bytes:
    """The pinned file's bytes with one byte of its first citation blob changed."""
    data = PINNED_PATH.read_bytes()
    blob = request_contract.APPLICABILITY_AUTHORITY_BLOB
    changed = blob[:-1] + ("0" if blob[-1] != "0" else "1")
    planted = data.replace(blob.encode("ascii"), changed.encode("ascii"), 1)
    assert len(planted) == len(data)
    assert sum(1 for left, right in zip(data, planted, strict=True) if left != right) == 1
    return planted


def _arm_outcome(case_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """The one in-memory rebinding an outcome needs: BLOCKED cannot be reached by argv alone,
    because the pinned file is intact; the pre-run applicability copy is bypassed so the post-open
    check blocks (R43-17). The caller undoes it."""
    if case_name == "blocked":
        monkeypatch.setattr(entry, "_applicability_bound", lambda *_arguments: False)
        monkeypatch.setattr(
            entry, "_pre_run_applicability_refusal", lambda *_arguments, **_keywords: None
        )


def _prepare_outcome(case_name: str, tmp_path: Path) -> dict:
    """A prepared case and argv for one command outcome; nothing is rebound here."""
    case = _command_case(tmp_path, request=b"42\n" if case_name == "journaled" else VALID_REQUEST)
    argv = _argv(case)
    if case_name == "failed":
        case["fixture_dir"] = _planted_unusable_corpus(tmp_path)
        argv = _argv(case)
    elif case_name == "absent_root":
        case["store_root"] = case["store_root"].parent / "absent"
        argv = _argv(case)
    elif case_name == "pinned_altered":
        case["pinned"].write_bytes(_changed_blob_bytes())
    elif case_name == "help":
        argv = ["-h"]
    else:
        assert case_name in ("sealed", "blocked", "journaled"), case_name
    return {"case": case, "argv": argv}


# The ruled outcomes (D43-17): case, exit, terminal_state, reason_code.
OUTCOMES: Final[tuple[tuple, ...]] = (
    ("sealed", 0, "SEALED", None),
    ("blocked", 30, "BLOCKED", "SVC_APPLICABILITY_NOT_BOUND"),
    ("failed", 31, "FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED"),
    ("journaled", 32, None, "SVC_REQUEST_NOT_AN_OBJECT"),
    ("absent_root", 33, None, "STORE_ROOT_ABSENT"),
    ("pinned_altered", 34, None, "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH"),
    ("help", 35, None, "SVC_ARGUMENTS_REFUSED"),
)


# D48-03 half 2 (CR43-07): the two ways a failure escapes `run()` into `main`.
ESCAPE_CASES: Final[tuple[str, ...]] = (
    "second_failure_in_the_handler",
    "failure_in_the_sealed_seal",
)
ESCAPE_TARGETS: Final[dict[str, tuple[str, str | None]]] = {
    "second_failure_in_the_handler": ("FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY"),
    "failure_in_the_sealed_seal": ("SEALED", None),
}


# D50-11 CR43-11 (R50-02): the five exits the `OUTCOMES` recorder test does not drive: case,
# exit, terminal_state, reason_code, each copied from the existing test cited above its row.
UNDRIVEN_OUTCOMES: Final[tuple[tuple, ...]] = (
    # tests/test_run_service_command.py:1130-1137 (empty fixture directory, R43-03 pre-run 35)
    ("pre_run_unreadable_fixture", 35, None, "SVC_FIXTURE_MANIFEST_UNREADABLE"),
    # tests/test_run_service_entry.py:1321-1339 (append_event refused at ACQUIRING, a run id)
    ("mid_run_store_refusal", 33, None, "STORE_WRITE_FAILED"),
    # tests/test_run_service_command.py:238 and :309-312 (exit 31: test_run_service_entry.py:190)
    ("raised_unexpectedly", 31, "FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY"),
    # tests/test_run_service_entry.py:706 and :735-740 (exit 31: test_run_service_entry.py:181)
    ("publish_refused", 31, "FAILED", "SVC_PACKAGE_PUBLISH_REFUSED"),
    # tests/test_run_service_command.py:326 and :330 (Phase 48's 36, D48-03)
    ("command_raised", 36, None, "SVC_COMMAND_RAISED_UNEXPECTEDLY"),
)


def _prepare_undriven(case_name: str, tmp_path: Path) -> list:
    """The argv of one `UNDRIVEN_OUTCOMES` row; nothing is rebound here. Every row but the
    pre-run one starts from the SEALED case of `_prepare_outcome`."""
    if case_name == "pre_run_unreadable_fixture":
        case = _command_case(tmp_path)
        empty_fixture = tmp_path / "undriven_empty_fixture"
        empty_fixture.mkdir()
        case["fixture_dir"] = empty_fixture
        return _argv(case)
    return _prepare_outcome("sealed", tmp_path)["argv"]


def _arm_undriven(case_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """The copied plant of one `UNDRIVEN_OUTCOMES` row. The caller undoes it before the next."""
    if case_name == "mid_run_store_refusal":
        original = store.append_event

        def append(**arguments: object) -> str:
            if arguments["entered_state"] == "ACQUIRING":
                raise store.StoreRefusedError("STORE_WRITE_FAILED")
            return original(**arguments)

        monkeypatch.setattr(store, "append_event", append)
    elif case_name == "raised_unexpectedly":

        def acquiring(**_arguments: object) -> object:
            raise RuntimeError("planted uncoded error")

        monkeypatch.setattr(entry, "_acquire_document", acquiring)
    elif case_name == "publish_refused":

        def refusing(*_arguments: object, **_keywords: object) -> str:
            raise store.StoreRefusedError("STORE_WRITE_FAILED")

        monkeypatch.setattr(store, "publish_package", refusing)
    elif case_name == "command_raised":
        _plant_escaping_failure("second_failure_in_the_handler", monkeypatch)
    else:
        assert case_name == "pre_run_unreadable_fixture", case_name


def _plant_escaping_failure(case_name: str, monkeypatch: pytest.MonkeyPatch) -> list[tuple]:
    """The case's plants; returns the list each failing seal call is recorded in. For the
    handler case an uncoded acquisition error reaches the broad handler, whose RAISED seal then
    fails; otherwise the SEALED seal fails after the package publish. The caller undoes it."""
    target = ESCAPE_TARGETS[case_name]
    recorded: list[tuple] = []
    original = entry._seal
    if case_name == "second_failure_in_the_handler":

        def acquiring(**_arguments: object) -> object:
            raise RuntimeError("planted uncoded error")

        monkeypatch.setattr(entry, "_acquire_document", acquiring)

    def sealing(**keywords: object) -> dict:
        key = (keywords["terminal_state"], keywords["reason_code"])
        if key == target:
            recorded.append(key)
            raise KeyError("planted second failure")
        return original(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing)
    return recorded


def _assert_one_raised_envelope(status: int, out: str, err: str) -> None:
    assert status == 36, (status, out)
    assert err == "", err
    assert out.count("\n") == 1, out
    envelope = _envelope_of(out)
    assert envelope["reason_code"] == "SVC_COMMAND_RAISED_UNEXPECTEDLY", envelope
    assert envelope["record_kind"] == "RUN_SERVICE_RESULT_ENVELOPE", envelope
    for key in (
        "submission",
        "run_id",
        "terminal_state",
        "terminal_record_sha256",
        "package_sha256",
        "journal_entry",
    ):
        assert envelope[key] is None, (key, envelope)
    assert tuple(sorted(envelope)) == entry.ENVELOPE_KEYS


def _main_without_its_guard() -> object:
    """An exact copy of `main` from the entry module's source file with its one `except
    Exception` `try` replaced by its body, compiled into a copy of the module's namespace
    (the R44-113 pattern). Read from the file, so no rebinding can change the copy."""
    tree = ast.parse(ENTRY_PATH.read_text(encoding="utf-8"))
    [function] = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main"
    ]
    removed: list[int] = []

    class Unguarded(ast.NodeTransformer):
        def visit_Try(self, node: ast.Try) -> object:
            self.generic_visit(node)
            caught = [handler.type for handler in node.handlers]
            if any(isinstance(name, ast.Name) and name.id == "Exception" for name in caught):
                removed.append(node.lineno)
                return node.body
            return node

    copied = Unguarded().visit(function)
    assert len(removed) == 1, removed
    module = ast.fix_missing_locations(ast.Module(body=[copied], type_ignores=[]))
    namespace = dict(vars(entry))
    exec(compile(module, "<d48-03 copy>", "exec"), namespace)  # noqa: S102 -- R44-113 copy
    return namespace["main"]


@pytest.mark.parametrize("case", ESCAPE_CASES)
def test_a_failure_escaping_run_prints_one_envelope(
    case: str,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """HSEAL-03 half 2 (D48-03, CR43-07): when `run()` raises, `main` prints exactly one
    envelope, SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36, and nothing on stderr (D43-17)."""
    command = _command_case(tmp_path)
    recorded = _plant_escaping_failure(case, monkeypatch)
    status, out, err = _main(capsys, _argv(command))
    monkeypatch.undo()
    assert recorded == [ESCAPE_TARGETS[case]], recorded
    _assert_one_raised_envelope(status, out, err)


def test_the_command_guard_is_load_bearing(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """In memory: `main` without its guard lets the second failure propagate; the real `main`,
    with the same plants, answers one envelope at exit 36 again."""
    unguarded = _main_without_its_guard()
    recorded = _plant_escaping_failure("second_failure_in_the_handler", monkeypatch)
    with pytest.raises(KeyError):
        unguarded(_argv(_command_case(tmp_path)))
    assert len(recorded) == 1, recorded
    status, out, err = _main(capsys, _argv(_command_case(tmp_path)))
    monkeypatch.undo()
    assert len(recorded) == 2, recorded
    _assert_one_raised_envelope(status, out, err)


def _main_guard_count(path: Path) -> int:
    """The number of top-level `if __name__ == "__main__":` blocks, by AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    count = 0
    for node in tree.body:
        test = node.test if isinstance(node, ast.If) else None
        if (
            isinstance(test, ast.Compare)
            and isinstance(test.left, ast.Name)
            and test.left.id == "__name__"
            and len(test.ops) == 1
            and isinstance(test.ops[0], ast.Eq)
            and len(test.comparators) == 1
            and isinstance(test.comparators[0], ast.Constant)
            and test.comparators[0].value == "__main__"
        ):
            count += 1
    return count


def _parser_library_imports(path: Path) -> list[str]:
    """Every import of an argument-parser library (or the locale modules it reads), by AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
            found.extend(name for name in names if name.split(".")[0] in PARSER_LIBRARIES)
        elif (
            isinstance(node, ast.ImportFrom)
            and (node.module or "").split(".")[0] in PARSER_LIBRARIES
        ):
            found.append(node.module or "")
    return found


class _RecordingEnviron(dict):
    """A copy of the environment that records every read made through it."""

    def __init__(self, base: dict, reads: list) -> None:
        super().__init__(base)
        self.reads = reads

    def get(self, key: object, default: object = None) -> object:
        self.reads.append(("get", key))
        return super().get(key, default)

    def __getitem__(self, key: object) -> object:
        self.reads.append(("__getitem__", key))
        return super().__getitem__(key)

    def __contains__(self, key: object) -> bool:
        self.reads.append(("__contains__", key))
        return super().__contains__(key)

    def __iter__(self):
        self.reads.append(("__iter__", None))
        return super().__iter__()

    def keys(self):
        self.reads.append(("keys", None))
        return super().keys()

    def items(self):
        self.reads.append(("items", None))
        return super().items()

    # R50-02 (D50-11, CR43-11): `values` and `len` are recorded too.
    def values(self):
        self.reads.append(("values", None))
        return super().values()

    def __len__(self) -> int:
        self.reads.append(("__len__", None))
        return super().__len__()

    def copy(self) -> dict:
        self.reads.append(("copy", None))
        return dict(super().items())


# ---------------------------------------------------------------------------------------------
# SVC-02: the one `-m` command
# ---------------------------------------------------------------------------------------------


def test_the_command_is_the_one_m_command_of_the_service(tmp_path: Path) -> None:
    spec = importlib.util.find_spec(ENTRY_NAME)
    assert spec is not None and spec.origin is not None
    assert Path(spec.origin).resolve() == ENTRY_PATH.resolve()
    assert (REPO_ROOT / "src") in Path(spec.origin).resolve().parents
    text = ENTRY_PATH.read_text(encoding="utf-8")
    assert text.rstrip("\n").endswith(GUARD_TAIL)
    guarded = [
        path.name for path in sorted(SRC.glob("run_service_*.py")) if _main_guard_count(path)
    ]
    assert guarded == ["run_service_entry.py"], guarded
    assert _main_guard_count(ENTRY_PATH) == 1
    planted = tmp_path / "run_service_planted.py"
    planted.write_bytes(("def main():\n    return 0\n\n\n" + GUARD_TAIL + "\n").encode("utf-8"))
    assert _main_guard_count(planted) == 1


def test_every_command_outcome_prints_one_json_envelope(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for case_name, exit_code, terminal_state, reason_code in OUTCOMES:
        driven = _prepare_outcome(case_name, tmp_path)
        _arm_outcome(case_name, monkeypatch)
        status, out, err = _main(capsys, driven["argv"])
        monkeypatch.undo()
        envelope = _envelope_of(out)
        assert err == "", (case_name, err)
        assert status == exit_code, (case_name, status, envelope)
        assert envelope["terminal_state"] == terminal_state, (case_name, envelope)
        assert envelope["reason_code"] == reason_code, (case_name, envelope)
        assert entry.exit_code_of(envelope) == exit_code, case_name
        for value in envelope.values():
            if value is not None:
                assert "/" not in value and "\\" not in value, (case_name, value)
                assert str(tmp_path) not in value, (case_name, value)
        if case_name == "sealed":
            assert envelope["terminal_record_sha256"] == (
                "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
            )
            assert envelope["package_sha256"] == (
                "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
            )
        if case_name == "journaled":
            assert envelope["journal_entry"] == "000001-SVC_REQUEST_NOT_AN_OBJECT.json"


# ---------------------------------------------------------------------------------------------
# R43-07 / R43-14: argument and input-file refusals
# ---------------------------------------------------------------------------------------------


def test_the_command_refuses_bad_arguments_with_exit_35_and_writes_nothing(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    case = _command_case(tmp_path)
    inputs = case["request"].parent
    unreadable = inputs / "undecodable.json"
    unreadable.write_bytes(b"\xff")
    truncated = inputs / "truncated.json"
    truncated.write_bytes(b"{")
    full = _argv(case)
    without_commit = full[:-2]
    lists: dict[str, list] = {
        "no_arguments": [],
        "short_help": ["-h"],
        "long_help": ["--help"],
        "now_twice_in_place": [*without_commit, "--now", NOW],
        "now_twice_added": [*full, "--now", NOW],
        "unknown_flag_in_place": [*without_commit, "--target", HAYES_COMMIT],
        "unknown_flag_added": [*full, "--target", "x"],
        "abbreviation": ["--req", *full[1:]],
        "offset_instant": _argv(case, {"--now": "2026-10-17T12:00:00+00:00"}),
        "short_commit": _argv(case, {"--hayes-commit": HAYES_COMMIT[:39]}),
        "absent_request": _argv(case, {"--request": str(inputs / "absent.json")}),
        "undecodable_request": _argv(case, {"--request": str(unreadable)}),
        "truncated_authorization": _argv(case, {"--authorization": str(truncated)}),
        "flag_equals_value": ["--request=" + str(case["request"]), *full[2:]],
        "odd_token_count": [*full, "--now"],
        "value_starting_with_dashes": _argv(case, {"--request": "--authorization"}),
        "non_string_token": _argv(case, {"--request": case["request"]}),
    }
    for flag in full[0::2]:
        lists["omitted" + flag.replace("-", "_")] = _argv(case, omitted=flag)
    assert len(lists) == 24
    assert sum(1 for name in lists if name.startswith("omitted")) == 7
    for name, argv in lists.items():
        status, out, err = _main(capsys, argv)
        assert (status, err) == (35, ""), (name, status, err)
        assert _envelope_of(out) == ARGUMENTS_REFUSED, (name, out)
        assert _files_under(case["store_root"]) == [], name
    status, out, _err = _main(capsys, full)
    assert (status, _envelope_of(out)["terminal_state"]) == (0, "SEALED")


def test_a_null_authorization_is_journaled_with_exit_32(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    case = _command_case(tmp_path, authorization=b"null\n")
    status, out, err = _main(capsys, _argv(case))
    envelope = _envelope_of(out)
    assert (status, err) == (32, "")
    assert envelope["submission"] == "REQUEST_JOURNALED"
    assert envelope["reason_code"] == "SVC_AUTHORIZATION_ABSENT"
    assert envelope["journal_entry"] == "000001-SVC_AUTHORIZATION_ABSENT.json"
    names = [path.name for path in _files_under(case["store_root"])]
    assert "000001-SVC_AUTHORIZATION_ABSENT.json" in names, names
    runs = case["store_root"] / "runs"
    assert not runs.exists() or list(runs.iterdir()) == []


# ---------------------------------------------------------------------------------------------
# D43-04: the pinned applicability file
# ---------------------------------------------------------------------------------------------


def _pinned_outcome(case: dict, capsys: pytest.CaptureFixture) -> tuple:
    status, out, err = _main(capsys, _argv(case))
    assert err == ""
    return _envelope_of(out)["reason_code"], status


def _drive_svc_applicability_file_unreadable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> tuple:
    case = _command_case(tmp_path)
    case["pinned"].unlink()
    return _pinned_outcome(case, capsys)


def _drive_svc_applicability_file_digest_mismatch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> tuple:
    case = _command_case(tmp_path)
    case["pinned"].write_bytes(_changed_blob_bytes())
    return _pinned_outcome(case, capsys)


def _drive_svc_applicability_file_not_bound(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> tuple:
    case = _command_case(tmp_path)
    planted = _changed_blob_bytes()
    case["pinned"].write_bytes(planted)
    monkeypatch.setattr(entry, "PINNED_APPLICABILITY_SHA256", hashlib.sha256(planted).hexdigest())
    return _pinned_outcome(case, capsys)


PINNED_LEGS: Final[tuple] = (
    (
        "SVC_APPLICABILITY_FILE_UNREADABLE",
        "_pinned_file_readable",
        _drive_svc_applicability_file_unreadable,
    ),
    (
        "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH",
        "_pinned_file_digest_matches",
        _drive_svc_applicability_file_digest_mismatch,
    ),
    (
        "SVC_APPLICABILITY_FILE_NOT_BOUND",
        "_pinned_records_bound",
        _drive_svc_applicability_file_not_bound,
    ),
)
# What follows when each check alone is disarmed: the next check refuses, or the run's pre-run
# applicability check refuses the planted records (R43-17).
PINNED_FOLLOW_ONS: Final[dict[str, tuple]] = {
    "SVC_APPLICABILITY_FILE_UNREADABLE": ("SVC_APPLICABILITY_FILE_DIGEST_MISMATCH", 34),
    "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH": ("SVC_APPLICABILITY_FILE_NOT_BOUND", 34),
    "SVC_APPLICABILITY_FILE_NOT_BOUND": ("SVC_APPLICABILITY_NOT_BOUND", 34),
}


def test_the_pinned_applicability_file_is_checked_before_submission(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    absent = _command_case(tmp_path)
    absent["pinned"].unlink()
    undecodable = _command_case(tmp_path)
    undecodable["pinned"].write_bytes(b"\xff")
    one_byte = _command_case(tmp_path)
    one_byte["pinned"].write_bytes(_changed_blob_bytes())
    not_bound = _command_case(tmp_path)
    planted = _changed_blob_bytes()
    not_bound["pinned"].write_bytes(planted)
    cases = (
        (absent, "SVC_APPLICABILITY_FILE_UNREADABLE", None),
        (undecodable, "SVC_APPLICABILITY_FILE_UNREADABLE", None),
        (one_byte, "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH", None),
        (not_bound, "SVC_APPLICABILITY_FILE_NOT_BOUND", hashlib.sha256(planted).hexdigest()),
    )
    for case, code, rebound_digest in cases:
        if rebound_digest is not None:
            monkeypatch.setattr(entry, "PINNED_APPLICABILITY_SHA256", rebound_digest)
        outcome = _pinned_outcome(case, capsys)
        monkeypatch.undo()
        assert outcome == (code, 34), (code, outcome)
        assert _files_under(case["store_root"]) == [], code
    assert entry.PINNED_APPLICABILITY_SHA256 == PINNED_RECORDS_SHA256


def test_every_pinned_file_check_has_exactly_one_leg(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    declared = set(entry._PINNED_CHECKS)
    problems = leg_problems(PINNED_LEGS, declared)
    assert all(not found for found in problems.values()), problems
    assert [code for code, _predicate, _driver in PINNED_LEGS] == [
        code for code, _predicate in entry._PINNED_CHECKS
    ]
    for code, predicate_name, driver in PINNED_LEGS:
        before = driver(tmp_path, monkeypatch, capsys)
        monkeypatch.undo()
        monkeypatch.setattr(entry, predicate_name, lambda *_arguments: True)
        follow_on = driver(tmp_path, monkeypatch, capsys)
        monkeypatch.undo()
        restored = driver(tmp_path, monkeypatch, capsys)
        monkeypatch.undo()
        assert before == (code, 34), (code, before)
        assert follow_on == PINNED_FOLLOW_ONS[code], (code, follow_on)
        assert follow_on != before, code
        assert restored == (code, 34), (code, restored)
    duplicated = leg_problems(PINNED_LEGS + (PINNED_LEGS[0],), declared)
    assert duplicated["duplicated"] == [(PINNED_LEGS[0][0], PINNED_LEGS[0][1])], duplicated
    missing = leg_problems(PINNED_LEGS[1:], declared)
    assert missing["unlegged"] == [(PINNED_LEGS[0][0], PINNED_LEGS[0][1])], missing


def test_the_entry_constant_is_the_pinned_file_digest() -> None:
    committed = hashlib.sha256(PINNED_PATH.read_bytes()).hexdigest()
    assert entry.PINNED_APPLICABILITY_SHA256 == PINNED_RECORDS_SHA256 == committed
    assert entry.PINNED_APPLICABILITY_RELATIVE_PATH == (
        "docs/run_service/PINNED_APPLICABILITY_RECORDS.json"
    )
    assert (REPO_ROOT / entry.PINNED_APPLICABILITY_RELATIVE_PATH) == PINNED_PATH


# ---------------------------------------------------------------------------------------------
# R43-18 (CR43-02): the five bound files are checked before submission
# ---------------------------------------------------------------------------------------------

# Pre-registered at planning (43-09-PLAN.md), measured at HEAD bee5c8b098: path, size, sha256.
MEASURED_BOUND_FILES: Final[tuple[tuple[str, int, str], ...]] = (
    (
        "docs/demo3/PER_CONTROL_DESIGN_RECORD.json",
        38881,
        "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60",
    ),
    (
        "docs/demo3/DESIGN_RULING_RECORD.json",
        7879,
        "b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9",
    ),
    (
        "docs/demo3/CRITERIA_RULING_RECORD.json",
        26495,
        "91659faecbc2c177258b270265cc82ec19e8d63014606ed81b1a3408852822b6",
    ),
    (
        "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json",
        22769,
        "6e3d57ce7f6ccaacfcf50bd423f7fa29d881a94baa903043c15590ad2ec0ab00",
    ),
    (
        "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
        22913,
        "fcb175a1c9e87907a49c97724a352f006f5e59ef447807f6ada08ccd6dd56fa3",
    ),
)
# The package a criteria ruling with one appended newline seals when the check is disarmed.
DISARMED_PACKAGE_SHA256: Final[str] = (
    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
)


def test_the_bound_files_are_checked_before_submission(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    plants = [(name, "appended") for name in BOUND_FILES]
    plants.append(("CRITERIA_RULING_RECORD.json", "deleted"))
    assert len(plants) == 6
    for name, plant in plants:
        case = _command_case(tmp_path)
        copied = case["repository_root"] / "docs" / "demo3" / name
        if plant == "appended":
            copied.write_bytes(copied.read_bytes() + b"\n")
        else:
            copied.unlink()
        outcome = _pinned_outcome(case, capsys)
        assert outcome == ("SVC_BOUND_FILE_DIGEST_MISMATCH", 34), (name, plant, outcome)
        assert _files_under(case["store_root"]) == [], (name, plant)


def _drive_svc_bound_file_digest_mismatch(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture,
    seen: list | None = None,
) -> tuple:
    case = _command_case(tmp_path)
    criteria = case["repository_root"] / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    criteria.write_bytes(criteria.read_bytes() + b"\n")
    status, out, err = _main(capsys, _argv(case))
    assert err == ""
    envelope = _envelope_of(out)
    if seen is not None:
        seen.append(envelope)
    return envelope["reason_code"], status


BOUND_FILE_LEGS: Final[tuple] = (
    (
        "SVC_BOUND_FILE_DIGEST_MISMATCH",
        "_bound_files_pinned",
        _drive_svc_bound_file_digest_mismatch,
    ),
)


def test_every_bound_file_check_has_exactly_one_leg(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    declared = set(entry._BOUND_FILE_CHECKS)
    problems = leg_problems(BOUND_FILE_LEGS, declared)
    assert all(not found for found in problems.values()), problems
    assert [code for code, _predicate, _driver in BOUND_FILE_LEGS] == [
        code for code, _predicate in entry._BOUND_FILE_CHECKS
    ]
    [(code, predicate_name, driver)] = BOUND_FILE_LEGS
    before = driver(tmp_path, monkeypatch, capsys)
    monkeypatch.undo()
    disarmed: list = []
    monkeypatch.setattr(entry, predicate_name, lambda *_arguments: True)
    monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)
    follow_on = driver(tmp_path, monkeypatch, capsys, disarmed)
    monkeypatch.undo()
    restored = driver(tmp_path, monkeypatch, capsys)
    monkeypatch.undo()
    assert before == ("SVC_BOUND_FILE_DIGEST_MISMATCH", 34), before
    assert follow_on == (None, 0), follow_on
    assert disarmed[0]["terminal_state"] == "SEALED", disarmed
    assert disarmed[0]["package_sha256"] == DISARMED_PACKAGE_SHA256, disarmed
    assert restored == before, restored
    duplicated = leg_problems(BOUND_FILE_LEGS + BOUND_FILE_LEGS, declared)
    assert duplicated["duplicated"] == [(code, predicate_name)], duplicated
    missing = leg_problems((), declared)
    assert missing["unlegged"] == [(code, predicate_name)], missing


def test_the_entry_table_is_the_measured_bound_file_digests() -> None:
    table = entry.PINNED_BOUND_FILE_SHA256S
    assert type(table) is dict
    assert table == {
        "docs/demo3/PER_CONTROL_DESIGN_RECORD.json": MEASURED_BOUND_FILES[0][2],
        "docs/demo3/DESIGN_RULING_RECORD.json": MEASURED_BOUND_FILES[1][2],
        "docs/demo3/CRITERIA_RULING_RECORD.json": MEASURED_BOUND_FILES[2][2],
        "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json": MEASURED_BOUND_FILES[3][2],
        "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json": MEASURED_BOUND_FILES[4][2],
    }
    assert list(table) == ["docs/demo3/" + name for name in BOUND_FILES]
    assert [path for path, _size, _digest in MEASURED_BOUND_FILES] == list(table)
    for path, size, digest in MEASURED_BOUND_FILES:
        data = (REPO_ROOT / path).read_bytes()
        assert (len(data), hashlib.sha256(data).hexdigest()) == (size, digest), path


# ---------------------------------------------------------------------------------------------
# SC5, runtime: no environment variable is read on any exit path (R43-14)
# ---------------------------------------------------------------------------------------------


def test_the_command_reads_no_environment_variable_at_run_time(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # BLOCKED is driven last: its rebinding stays armed until the one `undo` below.
    ordered = [row for row in OUTCOMES if row[0] != "blocked"]
    ordered += [row for row in OUTCOMES if row[0] == "blocked"]
    prepared = [
        (case_name, exit_code, _prepare_outcome(case_name, tmp_path))
        for case_name, exit_code, _state, _reason in ordered
    ]
    reads: list = []
    monkeypatch.setattr(os, "environ", _RecordingEnviron(dict(os.environ), reads))
    observed = []
    for case_name, exit_code, driven in prepared:
        _arm_outcome(case_name, monkeypatch)
        start = len(reads)
        status, out, err = _main(capsys, driven["argv"])
        observed.append((case_name, exit_code, status, list(reads[start:]), out, err))
    monkeypatch.undo()
    assert not isinstance(os.environ, _RecordingEnviron)
    assert sorted(row[0] for row in observed) == sorted(row[0] for row in OUTCOMES)
    for case_name, exit_code, status, path_reads, out, err in observed:
        assert path_reads == [], (case_name, path_reads)
        assert (status, err) == (exit_code, ""), (case_name, status, err)
        _envelope_of(out)
    assert reads == []
    load_bearing: list = []
    monkeypatch.setattr(os, "environ", _RecordingEnviron(dict(os.environ), load_bearing))
    os.environ.get("LANG")
    monkeypatch.undo()
    assert load_bearing == [("get", "LANG")]


def test_the_five_undriven_exits_read_no_environment_variable_at_run_time(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D50-11 CR43-11 (R50-02): the five exits the test above does not drive (the pre-run 35, a
    mid-run store 33 with a run id, the RAISED and PUBLISH_REFUSED stops, and Phase 48's 36)
    each read no environment variable, through the recorder that also sees `values` and `len`.
    The seven `OUTCOMES` exits are not re-driven here; the test above drives them. Each row's
    plant is undone before the next row, while the recorder stays installed."""
    prepared = [
        (case_name, exit_code, state, reason, _prepare_undriven(case_name, tmp_path))
        for case_name, exit_code, state, reason in UNDRIVEN_OUTCOMES
    ]
    reads: list = []
    monkeypatch.setattr(os, "environ", _RecordingEnviron(dict(os.environ), reads))
    observed = []
    for case_name, exit_code, state, reason, argv in prepared:
        plants = pytest.MonkeyPatch()
        try:
            _arm_undriven(case_name, plants)
            start = len(reads)
            status, out, err = _main(capsys, argv)
        finally:
            plants.undo()
        path_reads = list(reads[start:])
        observed.append((case_name, exit_code, state, reason, status, path_reads, out, err))
    monkeypatch.undo()
    assert not isinstance(os.environ, _RecordingEnviron)
    assert [row[0] for row in observed] == [row[0] for row in UNDRIVEN_OUTCOMES]
    for case_name, exit_code, state, reason, status, path_reads, out, err in observed:
        assert path_reads == [], (case_name, path_reads)
        assert (status, err) == (exit_code, ""), (case_name, status, err)
        envelope = _envelope_of(out)
        assert envelope["terminal_state"] == state, (case_name, envelope)
        assert envelope["reason_code"] == reason, (case_name, envelope)
        if case_name == "mid_run_store_refusal":
            assert envelope["run_id"] is not None, envelope
    assert reads == []
    control: list = []
    monkeypatch.setattr(os, "environ", _RecordingEnviron(dict(os.environ), control))
    os.environ.values()
    len(os.environ)
    monkeypatch.undo()
    assert control == [("values", None), ("__len__", None)]


# ---------------------------------------------------------------------------------------------
# D44-03: the command reads the ledger; R44-10: exit 34 precedes the duplicate path; R44-14: the
# ledger read answers 33 before run()'s 35
# ---------------------------------------------------------------------------------------------


def _ledger_record_bytes() -> bytes:
    """A canonical ledger record for `RSA-PHASE41-TEST-01`, naming a stand-in run."""
    return chain.record_bytes(
        chain.consumption_record_for(
            authorization_id="RSA-PHASE41-TEST-01",
            run_id="SVC-" + "0" * 64,
            manifest_sha256="0" * 64,
            consumed_at_utc=NOW,
        )
    )


def _plant_malformed_ledger(store_root: Path) -> None:
    """A ledger file for `RSA-PHASE41-TEST-01` that is not a consumption record."""
    consumed = store_root / "consumed"
    consumed.mkdir()
    (consumed / "RSA-PHASE41-TEST-01.json").write_bytes(b"{}\n")


def test_the_command_reads_the_consumption_ledger(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    calls: list = []

    def recording_run(request: object, authorization: object, **arguments: object) -> dict:
        calls.append(arguments)
        return entry._envelope(
            submission="RUN_OPENED",
            run_id="SVC-" + "0" * 64,
            terminal_state="SEALED",
            terminal_record_sha256="0" * 64,
            package_sha256="0" * 64,
        )

    # (1) A fresh store passes the empty set; a published ledger record is passed after it.
    recorded_case = _command_case(tmp_path)
    monkeypatch.setattr(entry, "run", recording_run)
    status, _out, _err = _main(capsys, _argv(recorded_case))
    assert status == 0
    [arguments] = calls
    assert type(arguments["consumed_ids"]) is frozenset
    assert arguments["consumed_ids"] == frozenset()
    store.publish_consumption(
        _ledger_record_bytes(),
        authorization_id="RSA-PHASE41-TEST-01",
        store_root=recorded_case["store_root"],
        repository_root=recorded_case["repository_root"],
    )
    status, _out, _err = _main(capsys, _argv(recorded_case))
    assert status == 0
    assert len(calls) == 2
    assert type(calls[1]["consumed_ids"]) is frozenset
    assert calls[1]["consumed_ids"] == frozenset({"RSA-PHASE41-TEST-01"})
    # (2) The read is what supplies the set: rebound, the recorder sees the empty set again.
    monkeypatch.setattr(store, "read_consumed_ids", lambda **_keywords: frozenset())
    status, _out, _err = _main(capsys, _argv(recorded_case))
    monkeypatch.undo()
    assert status == 0
    assert len(calls) == 3
    assert calls[2]["consumed_ids"] == frozenset()

    # (3) A malformed ledger file refuses the whole read: exit 33, run never called.
    planted_case = _command_case(tmp_path)
    _plant_malformed_ledger(planted_case["store_root"])
    planted_before = _listing(planted_case["store_root"])
    monkeypatch.setattr(entry, "run", recording_run)
    status, out, err = _main(capsys, _argv(planted_case))
    monkeypatch.undo()
    refused = _envelope_of(out)
    assert (status, err) == (33, ""), refused
    assert refused["reason_code"] == "STORE_LEDGER_NOT_INTACT", refused
    assert refused["run_id"] is None and refused["submission"] is None, refused
    assert len(calls) == 3
    assert _listing(planted_case["store_root"]) == planted_before

    # (4) Unrebound: after a SEALED run, the reordered request is a duplicate of it.
    case = _command_case(tmp_path)
    status, out, _err = _main(capsys, _argv(case))
    first = _envelope_of(out)
    assert (status, first["terminal_state"]) == (0, "SEALED")
    before = _listing(case["store_root"])
    reversed_request = dict(VALID_REQUEST, control_ids=list(reversed(VALID_REQUEST["control_ids"])))
    assert chain.record_bytes(reversed_request) != chain.record_bytes(VALID_REQUEST)
    second = case["request"].parent / "second_request.json"
    second.write_bytes(chain.record_bytes(reversed_request))
    status, out, _err = _main(capsys, _argv(case, {"--request": str(second)}))
    again = _envelope_of(out)
    assert status == 0, again
    assert again["submission"] == "RUN_EXISTS", again
    assert again["run_id"] == first["run_id"], again
    assert again["terminal_state"] == "SEALED", again
    assert _listing(case["store_root"]) == before

    other = case["request"].parent / "other_commit_request.json"
    other.write_bytes(chain.record_bytes(dict(VALID_REQUEST, commit_sha=OTHER_COMMIT)))
    assert "commit_sha" in request_contract.SCOPE_FIELDS
    status, out, _err = _main(capsys, _argv(case, {"--request": str(other)}))
    scoped = _envelope_of(out)
    assert status == 32, scoped
    assert scoped["submission"] == "REQUEST_JOURNALED"
    assert scoped["reason_code"] == "SVC_AUTHORIZATION_OUT_OF_SCOPE"


def test_a_duplicate_whose_pinned_files_changed_exits_34_and_writes_nothing(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-10: `main`'s order is unchanged, so the exit-34 checks precede the duplicate path."""
    case = _command_case(tmp_path)
    status, out, _err = _main(capsys, _argv(case))
    sealed = _envelope_of(out)
    assert (status, sealed["terminal_state"]) == (0, "SEALED"), sealed
    probes: list = []
    original_probe = entry._existing_run

    def recording_probe(*arguments: object, **keywords: object) -> dict | None:
        probes.append(keywords["store_root"])
        return original_probe(*arguments, **keywords)

    monkeypatch.setattr(entry, "_existing_run", recording_probe)
    pinned_bytes = case["pinned"].read_bytes()
    criteria = case["repository_root"] / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    criteria_bytes = criteria.read_bytes()
    legs = (
        (case["pinned"], _changed_blob_bytes(), "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH"),
        (criteria, criteria_bytes + b"\n", "SVC_BOUND_FILE_DIGEST_MISMATCH"),
    )
    for path, changed, code in legs:
        snapshot = _target_snapshot(case["store_root"])
        original_bytes = path.read_bytes()
        path.write_bytes(changed)
        status, out, err = _main(capsys, _argv(case))
        path.write_bytes(original_bytes)
        refused = _envelope_of(out)
        assert (status, err, refused["reason_code"]) == (34, "", code), refused
        assert refused["submission"] is None and refused["run_id"] is None, refused
        assert _target_snapshot(case["store_root"]) == snapshot, code
        assert probes == [], code
    assert case["pinned"].read_bytes() == pinned_bytes
    assert criteria.read_bytes() == criteria_bytes
    # Control: with both files restored the same command reaches the probe and is a duplicate.
    snapshot = _target_snapshot(case["store_root"])
    status, out, _err = _main(capsys, _argv(case))
    monkeypatch.undo()
    duplicate = _envelope_of(out)
    assert (status, duplicate["submission"]) == (0, "RUN_EXISTS"), duplicate
    assert len(probes) == 1
    assert _target_snapshot(case["store_root"]) == snapshot


def test_a_bad_ledger_answers_33_before_an_unreadable_fixture_manifest(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-14, change 2: the ledger read precedes `run`, so a bad store root or a malformed ledger
    answers 33 before `run()`'s 35 for an unreadable fixture manifest."""
    calls: list = []
    original_run = entry.run

    def recording_run(request: object, authorization: object, **arguments: object) -> dict:
        calls.append(arguments)
        return original_run(request, authorization, **arguments)

    empty_fixture = tmp_path / "empty_fixture"
    empty_fixture.mkdir()
    monkeypatch.setattr(entry, "run", recording_run)
    # (1) A malformed ledger: 33 STORE_LEDGER_NOT_INTACT, run never called, nothing written.
    planted = _command_case(tmp_path)
    planted["fixture_dir"] = empty_fixture
    _plant_malformed_ledger(planted["store_root"])
    before = _listing(planted["store_root"])
    status, out, err = _main(capsys, _argv(planted))
    ledger_refused = _envelope_of(out)
    assert (status, err) == (33, ""), ledger_refused
    assert ledger_refused["reason_code"] == "STORE_LEDGER_NOT_INTACT", ledger_refused
    assert calls == []
    assert _listing(planted["store_root"]) == before
    # (2) An absent store root: 33 STORE_ROOT_ABSENT, run never called, the root not created.
    absent = _command_case(tmp_path)
    absent["fixture_dir"] = empty_fixture
    absent["store_root"] = absent["store_root"].parent / "absent"
    status, out, err = _main(capsys, _argv(absent))
    root_refused = _envelope_of(out)
    assert (status, err) == (33, ""), root_refused
    assert root_refused["reason_code"] == "STORE_ROOT_ABSENT", root_refused
    assert calls == []
    assert not absent["store_root"].exists()
    # (3) Control: no plant, the same empty fixture directory: `run` answers 35.
    control = _command_case(tmp_path)
    control["fixture_dir"] = empty_fixture
    status, out, err = _main(capsys, _argv(control))
    monkeypatch.undo()
    unreadable = _envelope_of(out)
    assert (status, err) == (35, ""), unreadable
    assert unreadable["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", unreadable
    assert len(calls) == 1
    assert _files_under(control["store_root"]) == []


# ---------------------------------------------------------------------------------------------
# R43-14: no argument-parser library; D43-16: nothing from the working directory
# ---------------------------------------------------------------------------------------------


def test_the_entry_closure_holds_no_argument_parser_library(tmp_path: Path) -> None:
    assert _parser_library_imports(ENTRY_PATH) == []
    tops, _dynamic = import_closure(ENTRY_PATH, ENTRY_NAME)
    assert tops == set(EXPECTED_TOPS), sorted(tops)
    assert tops.isdisjoint(PARSER_LIBRARIES)
    import_lines = [
        line
        for line in ENTRY_PATH.read_text(encoding="utf-8").splitlines()
        if line.startswith(("import ", "from "))
    ]
    assert "import json" in import_lines and "import sys" in import_lines
    planted = tmp_path / "planted_entry.py"
    planted.write_bytes(("\n".join([*import_lines, "import argparse"]) + "\n").encode("utf-8"))
    assert _parser_library_imports(planted) == ["argparse"]
    plant_tops, _plant_dynamic = import_closure(planted, "hayes_verify.planted_entry")
    assert plant_tops & PARSER_LIBRARIES == {"argparse"}


def test_the_command_reads_nothing_from_the_working_directory(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    here = _command_case(tmp_path)
    status, out, _err = _main(capsys, _argv(here))
    elsewhere = _command_case(tmp_path)
    empty = tmp_path / "empty_working_directory"
    empty.mkdir()
    with pytest.MonkeyPatch.context() as working_directory:
        working_directory.chdir(empty)
        moved_status, moved_out, _moved_err = _main(capsys, _argv(elsewhere))
    assert (status, moved_status) == (0, 0)
    first, moved = _envelope_of(out), _envelope_of(moved_out)
    assert first == moved
    assert first["terminal_state"] == "SEALED"
    run_id = first["run_id"]
    terminal_here = (here["store_root"] / "runs" / run_id / "terminal.json").read_bytes()
    terminal_there = (elsewhere["store_root"] / "runs" / run_id / "terminal.json").read_bytes()
    assert terminal_here == terminal_there
    assert list(empty.iterdir()) == []


def test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing(
    capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    relative = {
        "--request": "inputs/request.json",
        "--authorization": "inputs/authorization.json",
        "--fixture-dir": "fixture",
        "--store-root": "store",
        "--repository-root": "repo",
    }
    case = _command_case(tmp_path)
    root = case["store_root"].parent
    shutil.copytree(CLEAN_DIRECTORY, root / "fixture")
    monkeypatch.chdir(root)
    lists: dict[str, list] = {}
    for flag, value in relative.items():
        lists["relative" + flag] = _argv(case, {flag: value})
        lists["empty" + flag] = _argv(case, {flag: ""})
    drive = root.drive
    assert drive != "", root
    rooted = str(root)[len(drive) :]
    assert rooted.startswith("\\"), rooted
    for flag, name in (("--store-root", "store"), ("--repository-root", "repo")):
        # Both forms name the real directories under this working directory.
        assert os.path.isdir(drive + name) and os.path.isdir(rooted + "\\" + name), name
        lists["drive_relative" + flag] = _argv(case, {flag: drive + name})
        lists["root_relative" + flag] = _argv(case, {flag: rooted + "\\" + name})
    lists["all_relative"] = _argv(case, relative)
    assert len(lists) == 15
    for name, argv in lists.items():
        status, out, err = _main(capsys, argv)
        assert (status, err) == (35, ""), (name, status, err)
        assert _envelope_of(out) == ARGUMENTS_REFUSED, (name, out)
        assert _files_under(case["store_root"]) == [], name
    monkeypatch.setattr(entry, "_paths_absolute", lambda parsed: True)
    status, out, err = _main(capsys, lists["all_relative"])
    disarmed = _envelope_of(out)
    assert (status, err, disarmed["terminal_state"]) == (0, "", "SEALED"), disarmed
    assert disarmed["terminal_record_sha256"] == (
        "06fbadbde2cb9113b476e619f4b202767b137114ee99c2f88fd91f696be5a3bd"
    )
    assert disarmed["package_sha256"] == (
        "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
    )
    assert (root / "store" / "runs" / disarmed["run_id"] / "terminal.json").is_file()
    monkeypatch.undo()
    second = _command_case(tmp_path)
    second_root = second["store_root"].parent
    shutil.copytree(CLEAN_DIRECTORY, second_root / "fixture")
    monkeypatch.chdir(second_root)
    status, out, err = _main(capsys, _argv(second, relative))
    assert (status, err) == (35, ""), (status, err)
    assert _envelope_of(out) == ARGUMENTS_REFUSED, out
    assert _files_under(second["store_root"]) == []
    monkeypatch.undo()
    status, out, _err = _main(capsys, _argv(second))
    assert (status, _envelope_of(out)["terminal_state"]) == (0, "SEALED")
    assert entry._PATH_FLAGS == (
        "request",
        "authorization",
        "fixture_dir",
        "store_root",
        "repository_root",
    )
