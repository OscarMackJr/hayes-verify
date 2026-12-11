"""D45-03, T-45-26: stage 2 is the one src path from a retained directory to the demo3 build.

What this proves, by AST over the shipped source.
* Every function of the entry that calls `fixture_run.build_document` is one of
  `_acquire_document`, `_rebuild_document` or `replay`, and each of those passes `**` of
  `globals()["_stage_two_arguments"](...)` to it, so a retained directory is verified and swapped
  for the materialised one before any build.
* `run_service_retained.py` calls no `build_document`, and no other `src/hayes_verify/*.py` module
  imports `run_service_retained` except `demo5_labels.py`, the one admitted reader (D82-08), whose
  use is pinned to three read constants by `labels_retained_use_problems` (R82-P2).
* The checker `retained_path_problems` fires, by function name, on a planted module whose `_sneak`
  builds without `_stage_two_arguments` (`test_the_retained_path_gate_fires_on_a_planted_caller`).
  `test_the_retained_path_gate_is_load_bearing` (S10) runs the real gate test over a planted copy
  of the entry: it raises AssertionError, passes once a second `pytest.MonkeyPatch()` collapses the
  checker to `lambda _tree: []`, and raises again once that patch is undone in `finally` (CR45-W5,
  R45-06). No tracked file is edited to disarm anything.

What this does not prove. Plan 45-05 adds the LIVE-04 gates to this file. It does not prove what
the verified set contains (`test_run_service_retained*.py`).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_gates.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest
import run_service_retained_stage1 as stage1
import test_run_service_pins as pins

import hayes_verify.run_service_entry as entry
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1b_github_transport as transport

SOURCE_DIRECTORY: Final[Path] = Path(entry.__file__).resolve().parent
RETAINED_MODULE: Final[str] = "run_service_retained"
ALLOWED_CALLERS: Final[frozenset[str]] = frozenset(
    {"_acquire_document", "_rebuild_document", "replay"}
)
STAGE_TWO: Final[str] = "_stage_two_arguments"
LABELS_MODULE: Final[str] = "demo5_labels.py"
LABELS_RETAINED_READS: Final[frozenset[str]] = frozenset(
    {"ORIGIN_RETAINED", "RETAINED_SOURCE_PREFIX", "WORKFLOW_SLOTS"}
)


def _is_build_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "build_document"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "fixture_run"
    )


def _through_stage_two(call: ast.Call) -> bool:
    """True when the call passes `**globals()["_stage_two_arguments"](...)`."""
    for keyword in call.keywords:
        value = keyword.value
        if keyword.arg is not None or not isinstance(value, ast.Call):
            continue
        target = value.func
        if (
            isinstance(target, ast.Subscript)
            and isinstance(target.value, ast.Call)
            and isinstance(target.value.func, ast.Name)
            and target.value.func.id == "globals"
            and isinstance(target.slice, ast.Constant)
            and target.slice.value == STAGE_TWO
        ):
            return True
    return False


def retained_path_problems(tree: ast.Module) -> list[str]:
    """One line per top-level function that builds the demo3 document off the retained path."""
    problems: list[str] = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        for inner in ast.walk(node):
            if not _is_build_call(inner):
                continue
            if node.name not in ALLOWED_CALLERS:
                problems.append(f"{node.name}: builds the demo3 document, not an allowed caller")
            elif not _through_stage_two(inner):
                problems.append(f"{node.name}: builds without {STAGE_TWO}")
    return problems


def _problems_of(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return globals()["retained_path_problems"](tree)


def _callers_of_the_build(tree: ast.Module) -> set[str]:
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and any(_is_build_call(i) for i in ast.walk(node))
    }


def _imports_retained(tree: ast.Module) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.Import | ast.ImportFrom):
            named = [alias.name for alias in node.names]
            if isinstance(node, ast.ImportFrom):
                named.append(node.module or "")
            if any(RETAINED_MODULE in name for name in named):
                return True
    return False


def labels_retained_use_problems(tree: ast.Module) -> list[str]:
    """RSG-STAGE-TWO (R80-35), D82-08, R82-P2: one line per way `tree` (the labels module) widens
    its use of the retained module beyond reading the three pinned constants.

    The module must import it once, as `from hayes_verify import run_service_retained as <alias>`,
    and import it no other way; read exactly `LABELS_RETAINED_READS` through `<alias>` as Load
    attributes; call none of them; use `<alias>` for nothing else; and call neither the demo3 build
    nor any `build_document`."""
    problems: list[str] = []
    aliases: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Import | ast.ImportFrom):
            continue
        names = [alias.name for alias in node.names]
        if isinstance(node, ast.ImportFrom):
            names.append(node.module or "")
        if not any(RETAINED_MODULE in name for name in names):
            continue
        if (
            isinstance(node, ast.ImportFrom)
            and node.module == "hayes_verify"
            and node.level == 0
            and len(node.names) == 1
            and node.names[0].name == RETAINED_MODULE
            and node.names[0].asname is not None
        ):
            aliases.append(node.names[0].asname)
        else:
            problems.append(f"line {node.lineno}: imports {RETAINED_MODULE} another way")
    if len(aliases) != 1:
        problems.append(f"{len(aliases)} aliased imports of {RETAINED_MODULE}, not one")
    for alias in aliases:
        read: set[str] = set()
        values: set[int] = set()
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == alias
            ):
                read.add(node.attr)
                values.add(id(node.value))
                if not isinstance(node.ctx, ast.Load):
                    problems.append(f"line {node.lineno}: {alias}.{node.attr} is not a read")
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == alias
            ):
                problems.append(f"line {node.lineno}: calls {alias}.{node.func.attr}")
        if read != LABELS_RETAINED_READS:
            problems.append(f"reads {sorted(read)}, not {sorted(LABELS_RETAINED_READS)}")
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id == alias and id(node) not in values:
                problems.append(f"line {node.lineno}: uses {alias} other than as a read")
    callers = _callers_of_the_build(tree)
    if callers:
        problems.append(f"builds the demo3 document in {sorted(callers)}")
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and (
            (isinstance(node.func, ast.Attribute) and node.func.attr == "build_document")
            or (isinstance(node.func, ast.Name) and node.func.id == "build_document")
        ):
            problems.append(f"line {node.lineno}: calls build_document")
    return problems


def _planted(tmp_path: Path) -> Path:
    # Fragments, so this file's own text carries no build call for another sweep to read.
    call = "fixture_run." + "build_document" + "(fixture_directory=directory)"
    path = tmp_path / "planted_module.py"
    path.write_text("def _sneak(directory):\n    return " + call + "\n", encoding="utf-8")
    return path


def test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path() -> None:
    entry_tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    assert globals()["retained_path_problems"](entry_tree) == []
    assert _callers_of_the_build(entry_tree) == ALLOWED_CALLERS

    retained_tree = ast.parse((SOURCE_DIRECTORY / (RETAINED_MODULE + ".py")).read_text("utf-8"))
    assert _callers_of_the_build(retained_tree) == set()
    assert not any(
        isinstance(node, ast.Call)
        and (
            (isinstance(node.func, ast.Attribute) and node.func.attr == "build_document")
            or (isinstance(node.func, ast.Name) and node.func.id == "build_document")
        )
        for node in ast.walk(retained_tree)
    )

    importers = sorted(
        path.name
        for path in SOURCE_DIRECTORY.glob("*.py")
        if path.name not in (RETAINED_MODULE + ".py", Path(entry.__file__).name)
        and _imports_retained(ast.parse(path.read_text(encoding="utf-8")))
    )
    # RSG-STAGE-TWO (R80-35), D82-08, R82-P2: demo5_labels.py is the one admitted reader, and its
    # use is pinned to the three read constants. Read from SOURCE_DIRECTORY, never entry.__file__.
    assert importers == [LABELS_MODULE]
    labels_source = (SOURCE_DIRECTORY / LABELS_MODULE).read_text(encoding="utf-8")
    assert labels_retained_use_problems(ast.parse(labels_source)) == []


def test_the_retained_path_gate_fires_on_a_planted_caller(tmp_path: Path) -> None:
    found = _problems_of(_planted(tmp_path))
    assert len(found) == 1, found
    assert found[0].startswith("_sneak:"), found


def test_the_retained_path_gate_is_load_bearing(tmp_path: Path) -> None:
    # Fragments, so this file's own text carries no build call for another sweep to read.
    stage_two = 'globals()["_stage' + '_two_arguments"](dict(arguments))'
    built = "fixture_run." + "build_document(**" + stage_two + ")"
    source = Path(entry.__file__).read_text(encoding="utf-8")
    assert source.count(built) == 2
    plant_directory = tmp_path / "plant"
    plant_directory.mkdir()
    planted = plant_directory / Path(entry.__file__).name
    planted.write_text(
        source.replace(built, "fixture_run." + "build_document(**dict(arguments))", 1),
        encoding="utf-8",
    )
    assert _problems_of(planted) == ["_acquire_document: builds without _stage_two_arguments"]

    real_gate = test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path
    real_gate()
    plant = pytest.MonkeyPatch()
    try:
        plant.setattr(entry, "__file__", str(planted))
        with pytest.raises(AssertionError):
            test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path()
        disarm = pytest.MonkeyPatch()
        try:
            disarm.setitem(globals(), "retained_path_problems", lambda _tree: [])
            test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path()
        finally:
            disarm.undo()
        with pytest.raises(AssertionError):
            test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path()
    finally:
        plant.undo()
    test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path()


def test_the_labels_retained_use_check_is_load_bearing() -> None:
    """RSG-STAGE-TWO (R80-35), D82-08, R82-P2: the labels check is clean on the real source and
    fires on each in-memory plant appended to it. No file is written."""
    source = (SOURCE_DIRECTORY / LABELS_MODULE).read_text(encoding="utf-8")
    assert labels_retained_use_problems(ast.parse(source)) == []
    # Fragments, so this file's own text carries no build call for another sweep to read.
    build = "fixture_run." + "build_document" + "(fixture_directory=None)"
    plants = {
        "a fourth attribute read": "\n_PLANTED = retained." + "OTHER_NAME\n",
        "a call of a pinned constant": "\n_PLANTED = retained.WORKFLOW_SLOTS()\n",
        "a bare use": "\n_PLANTED = [retained]\n",
        "a build call": "\n\ndef _sneak():\n    return " + build + "\n",
    }
    for label, plant in plants.items():
        assert labels_retained_use_problems(ast.parse(source + plant)) != [], label


# ---------------------------------------------------------------------------------------------
# LIVE-04 and SC1 (plan 45-05, D45-08, D45-10). What these prove, and what they do not.
#
# They prove: the transport is the byte-pinned file with the GET-only allowlist; no test can reach
# a socket (the netblock is installed and every stage-1 fetch is built with an injected opener);
# the real request checks run below the opener seam, so the recorded proof walks the path a live
# read would; the command has no mode that starts a live read; the transport is imported only by
# the pinned demo1b set; the four unserved classes stay supplied artifacts.
#
# They do not prove what any response contained. The corpus behind the recorded opener,
# `tests/fixtures/demo1b/transport/recorded_responses.json`, is a Phase 30 synthetic corpus (its
# own `$comment`: authored for fixture use only, never a live capture).
# The label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam",
# and the label is never "obtained from GitHub" -- it never claims that.
# ---------------------------------------------------------------------------------------------

TRANSPORT_PATH: Final[str] = "src/hayes_verify/demo1b_github_transport.py"
TRANSPORT_SHA256: Final[str] = "47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0"
TRANSPORT_MODULE: Final[str] = "demo1b_github_transport"
REPO_ROOT: Final[Path] = SOURCE_DIRECTORY.parent.parent
TOKEN_FOR_TESTS: Final[str] = double.SYNTHETIC_CLASSIC_TOKEN
UNRULED_URL: Final[str] = (
    "https://api.github.com/repos/oscarmackjr-twg/RiskMVP/branches/main/protection"
)
REPOSITORY_URL: Final[str] = "https://api.github.com/repos/oscarmackjr-twg/RiskMVP"
BLOB_URL: Final[str] = REPOSITORY_URL + "/git/blobs/c7dc17de37b9fdee9a4c9662acea8c1cc3a614b3"
SIX_RULED_URLS: Final[tuple[str, ...]] = (
    REPOSITORY_URL,
    REPOSITORY_URL + "/commits/42aa362c76980a934fbaa470e603b48c7ef4b0b7",
    REPOSITORY_URL + "/git/trees/a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1?recursive=1",
    BLOB_URL,
    BLOB_URL,
    BLOB_URL,
)
FIVE_IMPORTERS: Final[frozenset[str]] = frozenset(
    {
        "src/hayes_verify/demo1b_live_platform_evidence_provider.py",
        "src/hayes_verify/demo1b_live_repository_evidence_provider.py",
        "src/hayes_verify/demo1b_live_target_resolution.py",
        "src/hayes_verify/demo1b_retained_response_writer.py",
        "src/hayes_verify/demo1b_" + "run.py",
    }
)


def fetch_calls_without_opener(source: str) -> list[int]:
    """Line numbers of every `make_fetch(...)` call in `source` that passes no `opener=`."""
    found: list[int] = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
        if name == "make_fetch" and not any(k.arg == "opener" for k in node.keywords):
            found.append(node.lineno)
    return found


def _fetch_with(opener: object):
    return transport.make_fetch(
        token_provider=lambda: TOKEN_FOR_TESTS, clock=double.fixed_clock, opener=opener
    )


def _refusal_code(call) -> str | None:
    try:
        call()
    except transport.TransportRefusedError as exc:
        return exc.code
    return None


def test_the_transport_is_byte_unchanged() -> None:
    data = (REPO_ROOT / TRANSPORT_PATH).read_bytes()
    assert hashlib.sha256(data).hexdigest() == TRANSPORT_SHA256
    assert b"\r" not in data
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = reader.walk_blobs(head, repository_root=REPO_ROOT)[TRANSPORT_PATH][1]
    assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == data
    assert transport.ALLOWED_HTTP_METHODS == frozenset({"GET"})
    assert len(transport.RULED_URL_PATTERNS) == 4
    assert transport.TRANSPORT_REFUSAL_CODES == (
        "TRANSPORT_METHOD_REFUSED",
        "TRANSPORT_SCHEME_REFUSED",
        "TRANSPORT_HOST_REFUSED",
        "TRANSPORT_PATH_REFUSED",
    )


def test_no_network_call_is_reachable_in_tests() -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    unstubbed = transport.make_fetch(
        token_provider=lambda: TOKEN_FOR_TESTS, clock=double.fixed_clock
    )
    response = unstubbed(transport.repository_url())
    assert response.status is None
    assert response.error == "URLError: NetworkAccessBlockedError"

    driver = Path(stage1.__file__).read_text(encoding="utf-8")
    assert "make_fetch(" in driver
    assert fetch_calls_without_opener(driver) == []
    call = "make_fetch(token_provider=None, clock=None)"
    planted = "def _sneak():\n    return transport." + call + "\n"
    assert fetch_calls_without_opener(planted) == [2]
    assert fetch_calls_without_opener(planted.replace("clock=None", "clock=None, opener=1")) == []


def test_the_real_request_checks_run_below_the_opener_seam(tmp_path: Path) -> None:
    opener = double.RecordedOpener()
    fetch = _fetch_with(opener)
    assert _refusal_code(lambda: fetch(UNRULED_URL)) == "TRANSPORT_PATH_REFUSED"

    def post() -> object:
        return transport.github_get(
            REPOSITORY_URL,
            token_provider=lambda: TOKEN_FOR_TESTS,
            clock=double.fixed_clock,
            opener=opener,
            method="POST",
        )

    assert _refusal_code(post) == "TRANSPORT_METHOD_REFUSED"
    assert opener.requests == []

    built = stage1.build_retained_set(tmp_path / "set")
    requests = built["opener_requests"]
    assert [method for method, _url, _auth in requests] == ["GET"] * 6
    assert tuple(url for _method, url, _auth in requests) == SIX_RULED_URLS
    assert all(auth is not None and auth.startswith("Bearer ") for _m, _u, auth in requests)


def test_the_opener_seam_check_is_load_bearing() -> None:
    armed = double.RecordedOpener()
    assert _refusal_code(lambda: _fetch_with(armed)(UNRULED_URL)) == "TRANSPORT_PATH_REFUSED"
    assert armed.requests == []

    disarm = pytest.MonkeyPatch()
    disarmed = double.RecordedOpener()
    try:
        disarm.setattr(transport, "_REQUEST_CHECKS", ())
        assert _refusal_code(lambda: _fetch_with(disarmed)(UNRULED_URL)) is None
        assert len(disarmed.requests) == 1
    finally:
        disarm.undo()

    restored = double.RecordedOpener()
    assert _refusal_code(lambda: _fetch_with(restored)(UNRULED_URL)) == "TRANSPORT_PATH_REFUSED"
    assert restored.requests == []


REQUIRED_FLAGS: Final[tuple[str, ...]] = (
    "--request",
    "--authorization",
    "--fixture-dir",
    "--store-root",
    "--repository-root",
    "--now",
    "--hayes-commit",
)
FLAG_WORDS_REFUSED: Final[tuple[str, ...]] = ("live", "mode", "token", "url", "network", "fetch")
REQUEST_PROPERTIES: Final[tuple[str, ...]] = (
    "commit_sha",
    "control_ids",
    "ems_authority_pin",
    "profile_digest",
    "run_authorization_id",
    "target_repository",
)
SCHEMA_NAMES: Final[tuple[str, ...]] = ("request", "authorization", "manifest")
BASE_FIXTURE_DIGEST: Final[str] = "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
UNSERVED_CLASSES: Final[dict[str, str]] = {
    "EV-0016": "EMS_SERVICE_EVIDENCE",
    "EV-0021": "EMS_ORGANIZATIONAL_EVIDENCE",
    "EV-0022": "EMS_APPLICATION_EVIDENCE",
    "EV-0023": "EMS_EMS_EVIDENCE",
}


def _dict_keys_assigned_to(tree: ast.Module, function: str, target: str) -> set[str]:
    """The string keys of the dict literal assigned to `target` inside `function`."""
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function:
            for inner in ast.walk(node):
                if (
                    isinstance(inner, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == target for t in inner.targets)
                    and isinstance(inner.value, ast.Dict)
                ):
                    return {
                        key.value
                        for key in inner.value.keys
                        if isinstance(key, ast.Constant) and isinstance(key.value, str)
                    }
    return set()


def _valid_tokens() -> list[str]:
    return [token for flag in REQUIRED_FLAGS for token in (flag, "a")]


def test_the_command_flag_set_is_closed_at_eight() -> None:
    tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    required = _dict_keys_assigned_to(tree, "_parse_arguments", "flags")
    optional = _dict_keys_assigned_to(tree, "_parse_arguments", "optional")
    assert required == set(REQUIRED_FLAGS)
    assert optional == {"--retained-set"}
    for flag in required | optional:
        assert not any(word in flag for word in FLAG_WORDS_REFUSED), flag

    parse = entry._parse_arguments
    assert parse(_valid_tokens()) is not None
    assert parse([*_valid_tokens(), "--retained-set", "a"]) is not None
    for extra in ("--live", "--mode", "--token", "--fetch", "--network"):
        assert parse([*_valid_tokens(), extra, "on"]) is None, extra
        assert parse([*_valid_tokens(), extra + "=on", "a"]) is None, extra


def mode_property_names(schema: object) -> list[str]:
    """Every property name, at any depth, that spells `mode` or `live`."""
    found: list[str] = []
    if isinstance(schema, dict):
        for key, value in schema.items():
            if key == "properties" and isinstance(value, dict):
                found.extend(name for name in value if "mode" in name or "live" in name)
            found.extend(mode_property_names(value))
    elif isinstance(schema, list):
        for value in schema:
            found.extend(mode_property_names(value))
    return found


def test_the_request_schema_is_closed_and_has_no_mode() -> None:
    schemas = {
        name: json.loads(
            (REPO_ROOT / "schemas" / f"run_service_{name}.schema.json").read_text(encoding="utf-8")
        )
        for name in SCHEMA_NAMES
    }
    for name, schema in schemas.items():
        assert schema["additionalProperties"] is False, name
        assert mode_property_names(schema) == [], name
    assert sorted(schemas["request"]["properties"]) == list(REQUEST_PROPERTIES)
    assert sorted(schemas["request"]["required"]) == list(REQUEST_PROPERTIES)
    planted = {"properties": {"run_" + "mode": {}, "nested": {"properties": {"is_" + "live": {}}}}}
    assert mode_property_names(planted) == ["run_mode", "is_live"]


def _run_service_schemas() -> dict[str, dict]:
    return {
        name: json.loads(
            (REPO_ROOT / "schemas" / f"run_service_{name}.schema.json").read_text(encoding="utf-8")
        )
        for name in SCHEMA_NAMES
    }


def test_a_dot_git_target_is_refused_by_all_three_schema_patterns() -> None:
    """D49-01 (WR41-02): each schema's target pattern refuses a trailing lowercase `.git`."""
    base = "https://github.com/oscarmackjr-twg/"
    refused = (base + "RiskMVP.git", base + "RiskMVP.git.git", base + "a.git")
    kept = (
        base + "RiskMVP",
        base + "RiskMVP.GIT",
        base + "RiskMVP.gitx",
        "https://github.com/oscar.git/RiskMVP",
        "https://github.com/OSCARMACKJR-TWG/riskmvp",
    )
    for name, schema in _run_service_schemas().items():
        holder = schema["properties"]
        if name == "authorization":
            holder = holder["scope"]["properties"]
        pattern = holder["target_repository"]["pattern"]
        assert [t for t in refused if re.search(pattern, t) is not None] == [], name
        assert [t for t in kept if re.search(pattern, t) is None] == [], name


def required_lists(schema: object) -> list[list]:
    """Every `required` list, at any depth."""
    found: list[list] = []
    if isinstance(schema, dict):
        for key, value in schema.items():
            if key == "required" and isinstance(value, list):
                found.append(value)
            else:
                found.extend(required_lists(value))
    elif isinstance(schema, list):
        for value in schema:
            found.extend(required_lists(value))
    return found


def test_every_schema_required_list_is_sorted() -> None:
    """D49-11 I5 (HRET-03): every `required` list of the three schemas is in sorted order."""
    schemas = _run_service_schemas().values()
    lists = [found for schema in schemas for found in required_lists(schema)]
    assert len(lists) == 6
    assert [found for found in lists if found != sorted(found)] == []
    planted = {"required": ["b", "a"], "x": [{"required": ["c"]}]}
    assert required_lists(planted) == [["b", "a"], ["c"]]


def _imports_transport(tree: ast.Module) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            if any(alias.name.split(".")[-1] == TRANSPORT_MODULE for alias in node.names):
                return True
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[-1] == TRANSPORT_MODULE:
                return True
            if any(alias.name == TRANSPORT_MODULE for alias in node.names):
                return True
    return False


def transport_importers_in(paths: list[Path]) -> set[str]:
    """File names among `paths` (other than the transport) whose AST imports the transport."""
    return {
        path.name
        for path in paths
        if path.name != TRANSPORT_MODULE + ".py"
        and _imports_transport(ast.parse(path.read_text(encoding="utf-8")))
    }


def _planted_importer(tmp_path: Path) -> Path:
    path = tmp_path / "run_service_planted.py"
    path.write_text(
        "from hayes_verify import demo1b_" + "github_transport as transport\n", encoding="utf-8"
    )
    return path


def test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport(
    tmp_path: Path,
) -> None:
    found = globals()["transport_importers_in"](sorted(SOURCE_DIRECTORY.glob("*.py")))
    assert {"src/hayes_verify/" + name for name in found} == FIVE_IMPORTERS
    assert pins.pinned_paths_in("src/hayes_verify/" + name for name in found) == FIVE_IMPORTERS
    planted = _planted_importer(tmp_path)
    assert globals()["transport_importers_in"]([planted]) == {"run_service_planted.py"}


def test_the_transport_importer_gate_is_load_bearing(tmp_path: Path) -> None:
    """D50-11 CR45R2-I3: the disarm keeps both `from ... import` branches, so this leg proves only
    the plain-`import` branch load-bearing; the `from ... import` branches are unproven by it."""
    # The real gate test runs over a copy of src plus one module that imports the transport with a
    # plain `import`; the disarmed predicate keeps only the `from ... import` branches (CR45-W5).
    copied = tmp_path / "src-copy"
    copied.mkdir()
    for path in sorted(SOURCE_DIRECTORY.glob("*.py")):
        (copied / path.name).write_bytes(path.read_bytes())
    (copied / "run_service_sneak.py").write_text(
        "im" + "port hayes_verify.demo1b_" + "github_transport\n", encoding="utf-8"
    )
    counter = iter(range(100))

    def fresh() -> Path:
        directory = tmp_path / f"gate-{next(counter)}"
        directory.mkdir()
        return directory

    def from_import_only(tree: ast.Module) -> bool:
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if (node.module or "").split(".")[-1] == TRANSPORT_MODULE:
                    return True
                if any(alias.name == TRANSPORT_MODULE for alias in node.names):
                    return True
        return False

    gate = test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport
    gate(fresh())
    plant = pytest.MonkeyPatch()
    try:
        plant.setitem(globals(), "SOURCE_DIRECTORY", copied)
        with pytest.raises(AssertionError):
            test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport(fresh())
        disarm = pytest.MonkeyPatch()
        try:
            disarm.setitem(globals(), "_imports_transport", from_import_only)
            test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport(fresh())
        finally:
            disarm.undo()
        with pytest.raises(AssertionError):
            test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport(fresh())
    finally:
        plant.undo()
    gate(fresh())


def test_the_four_unserved_classes_remain_supplied_artifacts(tmp_path: Path) -> None:
    built = stage1.build_retained_set(tmp_path / "set")
    base = built["base_manifest"]
    stored = json.loads((built["root"] / "materialised" / "manifest.json").read_bytes())
    assert stored["supplied"] == base["supplied"]
    assert {e["evidence_record_id"]: e["evidence_source_class"] for e in stored["supplied"]} == (
        UNSERVED_CLASSES
    )
    labels = {e["evidence_record_id"]: e for e in built["index"]["records"]}
    for record_id in UNSERVED_CLASSES:
        label = labels[record_id]
        assert label["origin"] == "FIXTURE_SUPPLIED", record_id
        assert label["artifact_id"] is None and label["body_sha256"] is None, record_id
        assert label["fixture_corpus_sha256"] == BASE_FIXTURE_DIGEST, record_id
    assert built["index"]["base_fixture_corpus_sha256"] == BASE_FIXTURE_DIGEST


# ---------------------------------------------------------------------------------------------
# Phase 83 plan 05 (D83-03), R83-17 (CR82-WR-05), ruled at R83-F01: one plant per rule of
# `labels_retained_use_problems`, each plant yielding exactly its expected problem lines. An
# in-memory mutant checker (one rule's lines filtered out) is passed as a parameter; the test
# must name that rule's plant. No file is written and nothing is rebound.
# ---------------------------------------------------------------------------------------------

LABELS_ALIAS: Final[str] = "retained"
LABELS_IMPORT_LINE: Final[str] = (
    "from hayes_verify import " + RETAINED_MODULE + " as " + LABELS_ALIAS + "\n"
)


def _line_of(plant: str, needle: str) -> int:
    return plant[: plant.rindex(needle)].count("\n") + 1


def _without(checker: Callable[[ast.Module], list[str]], dropped: Callable[[str], bool]):
    def filtered(tree: ast.Module) -> list[str]:
        return [problem for problem in checker(tree) if not dropped(problem)]

    return filtered


RULE_DROPS: Final[dict[int, Callable[[str], bool]]] = {
    1: lambda problem: "another way" in problem,
    2: lambda problem: "aliased imports" in problem,
    3: lambda problem: "is not a read" in problem,
    4: lambda problem: ": calls " + LABELS_ALIAS + "." in problem,
    5: lambda problem: problem.startswith("reads "),
    6: lambda problem: "other than as a read" in problem,
    7: lambda problem: problem.startswith("builds the demo3 document"),
    8: lambda problem: problem.endswith("calls build_document"),
}
DROPPED_RULE_PLANTS: Final[dict[int, frozenset[str]]] = {
    1: frozenset({"rule 1"}),
    2: frozenset({"rule 2"}),
    3: frozenset({"rule 3"}),
    4: frozenset({"rule 4"}),
    5: frozenset({"rule 5a", "rule 5b"}),
    6: frozenset({"rule 6"}),
    7: frozenset({"rule 7+8"}),
    8: frozenset({"rule 8", "rule 7+8"}),
}


def rule_plant_mismatches(checker: Callable[[ast.Module], list[str]]) -> list[str]:
    """One line per plant whose problem list from `checker` is not exactly the expected list."""
    source = (SOURCE_DIRECTORY / LABELS_MODULE).read_text(encoding="utf-8")
    assert source.count(LABELS_IMPORT_LINE) == 1
    reads = sorted(LABELS_RETAINED_READS)
    # Fragments, so this file's own text carries no build call for another sweep to read.
    build = "fixture_run." + "build_document" + "(fixture_directory=None)"
    plants: dict[str, tuple[str, list[str]]] = {}

    def add(name: str, plant: str, needle: str, template: str) -> None:
        plants[name] = (plant, [template.format(line=_line_of(plant, needle))])

    other = source + "\nimport hayes_verify." + RETAINED_MODULE + "\n"
    add("rule 1", other, "import hayes_verify", "line {line}: imports " + RETAINED_MODULE
        + " another way")
    plants["rule 2"] = (
        source.replace(LABELS_IMPORT_LINE, ""),
        ["0 aliased imports of " + RETAINED_MODULE + ", not one"],
    )
    store = source + "\n" + LABELS_ALIAS + ".WORKFLOW_SLOTS = ()\n"
    add("rule 3", store, LABELS_ALIAS + ".WORKFLOW_SLOTS", "line {line}: " + LABELS_ALIAS
        + ".WORKFLOW_SLOTS is not a read")
    called = source + "\n_PLANTED = " + LABELS_ALIAS + ".WORKFLOW_SLOTS()\n"
    add("rule 4", called, "_PLANTED", "line {line}: calls " + LABELS_ALIAS + ".WORKFLOW_SLOTS")
    fourth = source + "\n_PLANTED = " + LABELS_ALIAS + ".OTHER_NAME\n"
    plants["rule 5a"] = (
        fourth,
        [f"reads {sorted(LABELS_RETAINED_READS | {'OTHER_NAME'})}, not {reads}"],
    )
    one_read = "entry[\"origin\"] == " + LABELS_ALIAS + ".ORIGIN_RETAINED"
    assert source.count(one_read) == 1
    fewer = source.replace(one_read, "entry[\"origin\"] == 'retained'")
    plants["rule 5b"] = (
        fewer,
        [f"reads {sorted(LABELS_RETAINED_READS - {'ORIGIN_RETAINED'})}, not {reads}"],
    )
    bare = source + "\n_PLANTED = [" + LABELS_ALIAS + "]\n"
    add("rule 6", bare, "_PLANTED", "line {line}: uses " + LABELS_ALIAS + " other than as a read")
    module_level = source + "\n_PLANTED = " + build + "\n"
    add("rule 8", module_level, "_PLANTED", "line {line}: calls build_document")
    in_function = source + "\n\ndef _sneak():\n    return " + build + "\n"
    # R83-F01 (co-fire stated): every demo3-build call (`_is_build_call`) is also a build_document
    # call, so rule 7 cannot fire without rule 8; this plant expects exactly both lines, rule 7
    # then rule 8, and the checker is unchanged.
    plants["rule 7+8"] = (
        in_function,
        [
            "builds the demo3 document in ['_sneak']",
            f"line {_line_of(in_function, build)}: calls build_document",
        ],
    )
    return [
        f"{name}: expected {expected}, got {got}"
        for name, (plant, expected) in plants.items()
        if (got := checker(ast.parse(plant))) != expected
    ]


def test_each_labels_retained_use_rule_fires_alone() -> None:
    assert rule_plant_mismatches(labels_retained_use_problems) == []
    for rule, dropped in RULE_DROPS.items():
        mutant = _without(labels_retained_use_problems, dropped)
        named = {line.split(":")[0] for line in rule_plant_mismatches(mutant)}
        assert named == DROPPED_RULE_PLANTS[rule], f"rule {rule}: {sorted(named)}"
