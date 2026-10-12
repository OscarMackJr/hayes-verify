"""Phase 38 plan 09: one committed sweep over every file Phase 38 adds (GATE-01, GATE-02).

`PHASE_38_FILES` pins the files the phase adds; `RULING_FILES` are the three a ruling commit would
add, and they are all present or all absent. The sweep is a chain of checks, each reached by name
through this module's namespace at call time so that a rebinding is observed. Nothing is written
under `src/`, `docs/`, `evidence/` or `generated/`, and nothing here is a developer ruling: every
ruled form is an in-memory text, or a `tmp_path` file, made by `apply_answers` with a test date.
This module is itself a member of the list, so every banned word it needs is built from fragments.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_hygiene.py
"""

from __future__ import annotations

import ast
import fnmatch
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Final

import demo3_fixture_run_hygiene as hygiene
import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g
import demo3_run_request_imports as imports
import demo3_run_request_packet as packet
import demo3_run_request_ruling_builder as rb
import pytest
import test_demo3_fixture_run_file_hygiene as phase_37

REPO_ROOT: Final[Path] = g.REPO_ROOT
THIS_MODULE = sys.modules[__name__]
MAX_COLUMNS: Final[int] = 100
PH: Final[str] = ".planning/phases/38-closing-gate-run-request-blocking-ruling"
TEST_DATE: Final[str] = "2026-01-01"

PHASE_38_FILES: tuple[str, ...] = (
    f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md",
    f"{PH}/38-REVIEW-PACKET.md",
    "docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.json",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.md",
    "docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json",
    "tests/demo3_run_request_builder.py",
    "tests/demo3_run_request_draft.py",
    "tests/demo3_run_request_endpoints.py",
    "tests/demo3_run_request_gate.py",
    "tests/demo3_run_request_imports.py",
    "tests/demo3_run_request_packet.py",
    "tests/demo3_run_request_ruling_builder.py",
    "tests/test_demo3_live_reachable_rule.py",
    "tests/test_demo3_run_request.py",
    "tests/test_demo3_run_request_draft.py",
    "tests/test_demo3_run_request_endpoints.py",
    "tests/test_demo3_run_request_gate.py",
    "tests/test_demo3_run_request_hygiene.py",
    "tests/test_demo3_run_request_packet.py",
    "tests/test_demo3_run_request_ruling_builder.py",
)

RULING_FILES: tuple[str, ...] = (
    "docs/demo3/RUN_REQUEST_RULING_RECORD.json",
    "docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json",
    "tests/test_demo3_run_request_ruling_record.py",
)

DISCOVERY_PATTERNS_38: tuple[str, ...] = (
    "docs/demo3/RUN_*",
    "tests/demo3_run_request_*.py",
    "tests/test_demo3_run_request_*.py",
    "tests/test_demo3_live_reachable_rule.py",
    "tests/test_demo3_run_request.py",
    f"{PH}/38-REVIEW-PACKET.md",
    f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md",
)

AA4_PREFIXES: Final[tuple[str, ...]] = ("aa4_", "test_aa4_")

FILE_LIST_DIFFERS = "FILE_LIST_DIFFERS"
PHASE_37_GLOB_COLLISION = "PHASE_37_GLOB_COLLISION"
BANNED_TOKEN_OR_VALUE = "BANNED_TOKEN_OR_VALUE"
FILE_SHAPE_BROKEN = "FILE_SHAPE_BROKEN"
NETWORK_IMPORT_REACHED = "NETWORK_IMPORT_REACHED"


def expected_files(repository_root: Path) -> tuple[str, ...]:
    """The pinned list, plus the ruling files when all three of them exist."""
    if all((repository_root / relative).is_file() for relative in RULING_FILES):
        return PHASE_38_FILES + RULING_FILES
    return PHASE_38_FILES


def discover_38(repository_root: Path) -> set[str]:
    """The regular files under `repository_root` that `DISCOVERY_PATTERNS_38` match."""
    found: set[str] = set()
    for pattern in DISCOVERY_PATTERNS_38:
        for path in repository_root.glob(pattern):
            if path.is_file():
                found.add(path.relative_to(repository_root).as_posix())
    return found


def _ruling_files_all_or_none(repository_root: Path) -> bool:
    present = [(repository_root / relative).is_file() for relative in RULING_FILES]
    return all(present) or not any(present)


def _list_matches_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    return discover_38(repository_root) == set(listed) and _ruling_files_all_or_none(
        repository_root
    )


def _collides_with_phase_37(relative: str) -> bool:
    name = relative.rsplit("/", 1)[-1]
    if name.startswith(AA4_PREFIXES):
        return True
    return any(fnmatch.fnmatch(relative, pattern) for pattern in phase_37.DISCOVERY_PATTERNS)


def _no_phase_37_collision(listed: tuple[str, ...], repository_root: Path) -> bool:
    if any(_collides_with_phase_37(relative) for relative in listed):
        return False
    return not (phase_37.discover(repository_root) & set(listed))


def _one_file_shape_holds(path: Path) -> bool:
    data = path.read_bytes()
    if b"\r" in data or not data.endswith(b"\n") or data.endswith(b"\n\n"):
        return False
    if path.suffix == ".py":
        if b"\t" in data:
            return False
        if any(len(line) > MAX_COLUMNS for line in data.decode("utf-8").split("\n")):
            return False
    return True


def _shape_holds_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    paths = [repository_root / p for p in listed if (repository_root / p).is_file()]
    return all(_one_file_shape_holds(path) for path in paths)


# ---------------------------------------------------------------- stand-in roots and plants


def _stand_in(tmp_path: Path, name: str = "root") -> Path:
    root = tmp_path / name
    for relative in PHASE_38_FILES:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / relative, target)
    return root


def _write(root: Path, relative: str, data: bytes) -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def _ruled_checkpoint(typed: str) -> str:
    return g.apply_answers(
        g.render_checkpoint_skeleton(), {"OWNER": ("Other", typed)}, asked_on=TEST_DATE
    )


# ---------------------------------------------------------------------------------- tests


def test_the_phase_38_file_list_is_complete(tmp_path: Path) -> None:
    assert list(PHASE_38_FILES) == sorted(PHASE_38_FILES)
    assert len(PHASE_38_FILES) == len(set(PHASE_38_FILES)) == 21
    assert len(RULING_FILES) == len(set(RULING_FILES)) == 3
    assert not set(PHASE_38_FILES) & set(RULING_FILES)
    assert f"{PH}/38-REVIEW-PACKET.md" == g.PACKET_RELATIVE_PATH
    assert f"{PH}/38-CHECKPOINT-RUN-REQUEST-GATE.md" == g.CHECKPOINT_RELATIVE_PATH
    assert discover_38(REPO_ROOT) == set(expected_files(REPO_ROOT))
    assert _list_matches_38(expected_files(REPO_ROOT), REPO_ROOT)

    control = _stand_in(tmp_path, "control")
    assert _list_matches_38(PHASE_38_FILES, control)

    extra = _stand_in(tmp_path, "extra")
    _write(extra, "docs/demo3/RUN_EXTRA.json", b"{}\n")
    assert not _list_matches_38(PHASE_38_FILES, extra)

    removed = _stand_in(tmp_path, "removed")
    (removed / PHASE_38_FILES[3]).unlink()
    assert not _list_matches_38(PHASE_38_FILES, removed)

    # A ruling record without its schema or without its binding test is a list failure.
    for index, lone in enumerate(RULING_FILES):
        partial = _stand_in(tmp_path, f"partial_{index}")
        _write(partial, lone, b"x\n")
        assert not _list_matches_38(expected_files(partial), partial), lone
        assert not _list_matches_38(PHASE_38_FILES + RULING_FILES, partial), lone

    # With the three ruling files present together the list holds, and only then.
    whole = _stand_in(tmp_path, "whole")
    for relative in RULING_FILES:
        _write(whole, relative, b"x\n")
    assert expected_files(whole) == PHASE_38_FILES + RULING_FILES
    assert _list_matches_38(expected_files(whole), whole)
    assert not _list_matches_38(PHASE_38_FILES, whole)


def test_no_phase_38_file_matches_a_phase_37_discovery_glob() -> None:
    every = PHASE_38_FILES + RULING_FILES
    assert not [relative for relative in every if _collides_with_phase_37(relative)]
    assert _no_phase_37_collision(every, REPO_ROOT)
    assert not phase_37.discover(REPO_ROOT) & set(every)

    fixture_word = "FIXTURE" + "_RUN"
    planted = (
        f"docs/demo3/{fixture_word}_REQUEST.json",
        f"tests/demo3_{fixture_word.lower()}_request.py",
        f"tests/test_demo3_{fixture_word.lower()}_request.py",
        "tests/aa4_request_helper.py",
        "tests/test_aa4_request_sweep.py",
    )
    for relative in planted:
        assert _collides_with_phase_37(relative), relative
        assert not _no_phase_37_collision(PHASE_38_FILES + (relative,), REPO_ROOT), relative


def test_every_phase_38_file_is_lf_only_and_within_width(tmp_path: Path) -> None:
    assert _shape_holds_38(expected_files(REPO_ROOT), REPO_ROOT)

    def planted(name: str, relative: str, edit) -> bool:
        root = _stand_in(tmp_path, name)
        path = root / relative
        path.write_bytes(edit(path.read_bytes()))
        return _shape_holds_38(PHASE_38_FILES, root)

    view = "docs/demo3/RUN_AUTHORIZATION_REQUEST.md"
    helper = "tests/demo3_run_request_builder.py"
    wide = b"#" + b"x" * (MAX_COLUMNS - 1) + b"\n"
    assert planted("at_width", helper, lambda d: d + wide)
    assert not planted("crlf", view, lambda d: d.replace(b"\n", b"\r\n", 1))
    assert not planted("no_final", view, lambda d: d[:-1])
    assert not planted("two_final", view, lambda d: d + b"\n")
    assert not planted("tab", helper, lambda d: d + b"#\tx\n")
    assert not planted("over_width", helper, lambda d: d + b"#" + b"x" * MAX_COLUMNS + b"\n")


def test_the_shape_check_holds_over_a_ruled_checkpoint_record(tmp_path: Path) -> None:
    ruled = _ruled_checkpoint("TEST INPUT first line\nTEST INPUT second line")
    assert "\r" not in ruled
    path = _write(tmp_path / "root", g.CHECKPOINT_RELATIVE_PATH, ruled.encode("utf-8"))
    assert _one_file_shape_holds(path)
    assert _shape_holds_38((g.CHECKPOINT_RELATIVE_PATH,), tmp_path / "root")
    # The line break is stored escaped: the typed text does not add a physical line.
    assert "TEST INPUT first line\nTEST INPUT second line" not in ruled
    broken = _write(tmp_path / "broken", g.CHECKPOINT_RELATIVE_PATH, ruled.encode("utf-8")[:-1])
    assert not _one_file_shape_holds(broken)


# ------------------------------------------------ the token check and the import-closure check

STRICT_MODULES: Final[tuple[str, ...]] = (
    "demo3_run_request_imports",
    "demo3_run_request_endpoints",
    "demo3_run_request_builder",
    "demo3_run_request_draft",
)
GIT_READER_MODULES: Final[tuple[str, ...]] = (
    "demo3_run_request_gate",
    "demo3_run_request_packet",
    "demo3_run_request_ruling_builder",
)
RULING_JSON: Final[str] = RULING_FILES[0]
BARE: Final[str] = "sup" + "ported"
BANNED_PLANTS: Final[dict[str, str]] = {
    "discovery": "applicability" + "_state\n",
    "bare_word": "a " + BARE + " thing\n",
    "hayes_value": "HAYES_HYPO" + "THETICAL_X\n",
    "synthetic": hygiene.SYNTHETIC_PREFIX + "TAG\n",
}
NETWORK_LINE: Final[str] = "import url" + "lib.request\n"


def _ruling_text(raw: bytes) -> str:
    """The ruling record without the three kinds of developer text: each item's notes, each
    slot's bound value and the bound draft's rendered lines."""
    text = raw.decode("utf-8")
    try:
        record = json.loads(text)
    except ValueError:
        return text
    if not isinstance(record, dict):
        return text
    items = record.get("items")
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict):
            item.pop("free_text_notes_verbatim", None)
    bound = record.get("bound_draft")
    if isinstance(bound, dict):
        slots = bound.get("slots")
        for row in slots if isinstance(slots, list) else []:
            if isinstance(row, dict):
                row.pop("value", None)
        bound.pop("text_lines", None)
    return json.dumps(record, indent=1, sort_keys=True)


def _check_text(relative: str, raw: bytes) -> str:
    """The text the token check reads for one file: agent-authored text only."""
    if relative == g.PACKET_RELATIVE_PATH:
        return packet.scannable_text(raw.decode("utf-8"))
    if relative == g.CHECKPOINT_RELATIVE_PATH:
        return g.agent_authored_checkpoint_text(raw.decode("utf-8"))
    if relative == RULING_JSON:
        return _ruling_text(raw)
    return raw.decode("utf-8")


def _tokens_absent_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    with tempfile.TemporaryDirectory() as scratch:
        paths: list[Path] = []
        for index, relative in enumerate(listed):
            source = repository_root / relative
            if not source.is_file():
                continue
            target = Path(scratch) / str(index) / Path(relative).name
            target.parent.mkdir()
            target.write_bytes(_check_text(relative, source.read_bytes()).encode("utf-8"))
            paths.append(target)
        return hygiene.hygiene_problems(paths) == []


def _direct_heads(tree: ast.AST) -> set[str]:
    heads: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            heads.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            heads.add(node.module.split(".")[0])
    return heads


def _no_network_import_38(listed: tuple[str, ...], repository_root: Path) -> bool:
    helpers = {
        Path(relative).stem
        for relative in listed
        if fnmatch.fnmatch(relative, "tests/demo3_run_request_*.py")
    }
    if helpers != set(STRICT_MODULES) | set(GIT_READER_MODULES):
        return False
    tests_dir = repository_root / "tests"
    for name in STRICT_MODULES + GIT_READER_MODULES:
        found = imports.import_problems(
            tests_dir / f"{name}.py",
            repository_root=repository_root,
            strict=name in STRICT_MODULES,
        )
        if found:
            return False
    for name in GIT_READER_MODULES:
        found = imports.import_problems(
            tests_dir / f"{name}.py", repository_root=repository_root, strict=True
        )
        if any(problem.rsplit(" ", 1)[-1] not in imports.PROCESS_HEADS for problem in found):
            return False
    for relative in listed:
        if fnmatch.fnmatch(relative, "tests/test_*.py"):
            tree = ast.parse((repository_root / relative).read_bytes().decode("utf-8"))
            if _direct_heads(tree) & imports.NETWORK_HEADS:
                return False
    return True


_FILE_CHECKS_38: tuple[tuple[str, str], ...] = (
    (FILE_LIST_DIFFERS, "_list_matches_38"),
    (PHASE_37_GLOB_COLLISION, "_no_phase_37_collision"),
    (BANNED_TOKEN_OR_VALUE, "_tokens_absent_38"),
    (FILE_SHAPE_BROKEN, "_shape_holds_38"),
    (NETWORK_IMPORT_REACHED, "_no_network_import_38"),
)
FILE_CHECK_CODES_38: tuple[str, ...] = tuple(code for code, _name in _FILE_CHECKS_38)


def file_problems_38(listed: tuple[str, ...], repository_root: Path) -> list[str]:
    """The code of every check that does not hold, in chain order. Each predicate is reached
    by name through this module's namespace at call time, so a rebinding is observed."""
    return [
        code for code, name in _FILE_CHECKS_38 if not globals()[name](listed, repository_root)
    ]


def _append(root: Path, relative: str, data: bytes) -> None:
    path = root / relative
    path.write_bytes(path.read_bytes() + data)


def _plant_file_list_differs(root: Path) -> tuple[str, ...]:
    _write(root, "docs/demo3/RUN_EXTRA.json", b"{}\n")
    return PHASE_38_FILES


def _plant_phase_37_glob_collision(root: Path) -> tuple[str, ...]:
    relative = "docs/demo3/" + "FIXTURE" + "_RUN_REQUEST.json"
    _write(root, relative, b"{}\n")
    return PHASE_38_FILES + (relative,)


def _plant_banned_token_or_value(root: Path) -> tuple[str, ...]:
    _append(root, g.PACKET_RELATIVE_PATH, BANNED_PLANTS["discovery"].encode("utf-8"))
    return PHASE_38_FILES


def _plant_file_shape_broken(root: Path) -> tuple[str, ...]:
    path = root / "docs/demo3/RUN_AUTHORIZATION_REQUEST.md"
    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n", 1))
    return PHASE_38_FILES


def _plant_network_import_reached(root: Path) -> tuple[str, ...]:
    _append(root, "tests/demo3_run_request_builder.py", NETWORK_LINE.encode("utf-8"))
    return PHASE_38_FILES


LEG_TABLE_38: tuple[tuple[str, object], ...] = (
    (FILE_LIST_DIFFERS, _plant_file_list_differs),
    (PHASE_37_GLOB_COLLISION, _plant_phase_37_glob_collision),
    (BANNED_TOKEN_OR_VALUE, _plant_banned_token_or_value),
    (FILE_SHAPE_BROKEN, _plant_file_shape_broken),
    (NETWORK_IMPORT_REACHED, _plant_network_import_reached),
)


def _planted_text(target: str, raw: bytes, plant: str) -> bytes:
    text = raw.decode("utf-8")
    if target == "checkpoint_header":
        return text.replace("\n## ", "\n" + plant + "\n## ", 1).encode("utf-8")
    return (text + plant).encode("utf-8")


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _built_ruling_record(checkpoint_text: str) -> dict:
    request_raw = builder.REQUEST_PATH.read_bytes()
    draft_raw = draft.DRAFT_PATH.read_bytes()
    return rb.build_ruling_record(
        checkpoint_text,
        ruling_commit="0" * 40,
        checkpoint_sha256="0" * 64,
        packet_commit="0" * 40,
        packet_sha256=_sha256(g.PACKET_PATH.read_bytes()),
        request=json.loads(request_raw),
        request_sha256=_sha256(request_raw),
        draft_text=draft_raw.decode("utf-8"),
        draft_sha256=_sha256(draft_raw),
    )


# ------------------------------------------------------------------------- the Task 2 tests


def test_no_phase_38_file_carries_a_banned_token_or_value(tmp_path: Path) -> None:
    assert _tokens_absent_38(expected_files(REPO_ROOT), REPO_ROOT)
    targets = {
        "packet": g.PACKET_RELATIVE_PATH,
        "checkpoint_header": g.CHECKPOINT_RELATIVE_PATH,
        "builder": "tests/demo3_run_request_builder.py",
    }
    for target, relative in targets.items():
        raw = (REPO_ROOT / relative).read_bytes()
        for kind, plant in BANNED_PLANTS.items():
            root = tmp_path / f"{target}_{kind}"
            _write(root, relative, raw)
            assert _tokens_absent_38((relative,), root), (target, kind, "control")
            _write(root, relative, _planted_text(target, raw, plant))
            assert not _tokens_absent_38((relative,), root), (target, kind)


def test_the_developers_words_are_outside_the_token_check(tmp_path: Path) -> None:
    ruled = _ruled_checkpoint("TEST INPUT " + BARE + " words")
    assert BARE in ruled
    checkpoint = g.CHECKPOINT_RELATIVE_PATH
    root = tmp_path / "checkpoint"
    _write(root, checkpoint, ruled.encode("utf-8"))
    assert _tokens_absent_38((checkpoint,), root)
    in_header = ruled.replace("\n## ", "\nA " + BARE + " line in the header\n\n## ", 1)
    assert in_header != ruled
    _write(root, checkpoint, in_header.encode("utf-8"))
    assert not _tokens_absent_38((checkpoint,), root)

    record = _built_ruling_record(ruled)
    record_text = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    assert BARE in record_text
    record_root = tmp_path / "record"
    _write(record_root, RULING_JSON, record_text.encode("utf-8"))
    assert _tokens_absent_38((RULING_JSON,), record_root)
    record["statement"] = record["statement"] + " " + BARE
    _write(record_root, RULING_JSON, json.dumps(record, indent=2).encode("utf-8"))
    assert not _tokens_absent_38((RULING_JSON,), record_root)

    quoted = packet.quote_lines("Q1", "some/other/author.md", "another author's " + BARE + " word")
    packet_text = "Agent-authored line.\n" + "\n".join(quoted) + "\n"
    packet_root = tmp_path / "packet"
    _write(packet_root, g.PACKET_RELATIVE_PATH, packet_text.encode("utf-8"))
    assert _tokens_absent_38((g.PACKET_RELATIVE_PATH,), packet_root)
    outside = packet_text + "An agent line with the " + BARE + " word.\n"
    _write(packet_root, g.PACKET_RELATIVE_PATH, outside.encode("utf-8"))
    assert not _tokens_absent_38((g.PACKET_RELATIVE_PATH,), packet_root)


def test_no_phase_38_module_reaches_a_network_capable_import(tmp_path: Path) -> None:
    assert _no_network_import_38(expected_files(REPO_ROOT), REPO_ROOT)
    listed = expected_files(REPO_ROOT)
    helpers = {p for p in listed if fnmatch.fnmatch(p, "tests/demo3_run_request_*.py")}
    assert {Path(p).stem for p in helpers} == set(STRICT_MODULES) | set(GIT_READER_MODULES)
    assert len(helpers) == 7
    for name in GIT_READER_MODULES:
        found = imports.import_problems(
            REPO_ROOT / "tests" / f"{name}.py", repository_root=REPO_ROOT, strict=True
        )
        assert all(p.rsplit(" ", 1)[-1] in imports.PROCESS_HEADS for p in found), (name, found)
    # A network-capable import planted in a strict module and in a git-reader module is reported.
    for module in ("demo3_run_request_endpoints", "demo3_run_request_gate"):
        root = _stand_in(tmp_path, module)
        _append(root, f"tests/{module}.py", NETWORK_LINE.encode("utf-8"))
        assert not _no_network_import_38(PHASE_38_FILES, root), module


def test_the_real_tree_has_no_file_problem() -> None:
    assert file_problems_38(expected_files(REPO_ROOT), REPO_ROOT) == []


@pytest.mark.parametrize("code", FILE_CHECK_CODES_38)
def test_each_file_check_is_load_bearing(
    code: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _stand_in(tmp_path)
    listed = dict(LEG_TABLE_38)[code](root)
    predicate_name = dict(_FILE_CHECKS_38)[code]

    armed = code in file_problems_38(listed, root)
    monkeypatch.setattr(THIS_MODULE, predicate_name, lambda listed, repository_root: True)
    disarmed = code in file_problems_38(listed, root)
    monkeypatch.undo()
    restored = code in file_problems_38(listed, root)

    print("file check leg", code, "(reported, not reported, reported):", armed, disarmed, restored)
    assert (armed, disarmed, restored) == (True, False, True)
    # A planted collider is also outside the pinned list, so the list check reports it as well.
    expected = [FILE_LIST_DIFFERS, code] if code == PHASE_37_GLOB_COLLISION else [code]
    assert file_problems_38(listed, root) == expected


def test_the_packet_text_selection_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    relative = g.PACKET_RELATIVE_PATH
    raw = (REPO_ROOT / relative).read_bytes()
    root = tmp_path / "root"
    _write(root, relative, _planted_text("packet", raw, BANNED_PLANTS["discovery"]))

    armed = not _tokens_absent_38((relative,), root)
    monkeypatch.setattr(packet, "scannable_text", lambda text: "")
    blinded = not _tokens_absent_38((relative,), root)
    monkeypatch.undo()
    restored = not _tokens_absent_38((relative,), root)

    print("packet text leg (reported, not reported, reported):", armed, blinded, restored)
    assert (armed, blinded, restored) == (True, False, True)


def test_every_file_check_has_exactly_one_leg() -> None:
    keys = tuple(code for code, _planter in LEG_TABLE_38)
    assert keys == FILE_CHECK_CODES_38
    assert FILE_CHECK_CODES_38 == (
        "FILE_LIST_DIFFERS",
        "PHASE_37_GLOB_COLLISION",
        "BANNED_TOKEN_OR_VALUE",
        "FILE_SHAPE_BROKEN",
        "NETWORK_IMPORT_REACHED",
    )
    assert len(set(keys)) == len(keys) == 5
    for code, predicate_name in _FILE_CHECKS_38:
        assert getattr(THIS_MODULE, code) == code
        assert callable(getattr(THIS_MODULE, predicate_name)), predicate_name
        assert predicate_name.startswith("_")
