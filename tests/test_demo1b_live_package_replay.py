"""ACCEPT-01's offline replay mechanism over a synthetic run (32-01; D32-01, D32-03, D32-19).

What this file proves: given the injected inputs, replaying a run from its own retained responses
alone reproduces `package.json` and every retained `RESP-nnnn.json` and `.body` byte for byte, with
every retained artifact consumed exactly once. What it cannot prove: that those injected inputs
(the two clock readings and the HEAD commit) could be reproduced independently -- they are read
from the source package, so this is determinism given the injections, not independent
reproduction of them (D32-19). Each injection is shown load-bearing and is named in the report.

The replay writes only to an OS temporary directory that is gone when the driver returns; the
source tree is compared before and after. No test in this plan reads the sealed package.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_package_replay.py
"""

from __future__ import annotations

import ast
import copy
import json
import re
import shutil
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import demo1b_sealed_package as sealed
import jsonschema
import pytest
from test_demo1a_applicability_resolution import EMS_ROOT
from test_demo1a_evidence_acquisition import _approved_profile

from hayes_verify import demo1a_git_reader, demo1b_run
from hayes_verify import demo1b_evidence_acquisition as acquisition
from hayes_verify import demo1b_live_target_resolution as live_target_resolution
from hayes_verify import demo1b_retained_response_replay_provider as replay_provider
from hayes_verify import demo1b_retained_response_writer as writer

REPORT_RECORD_TYPE: Final[str] = "DEMO1B_CERTIFYING_REPLAY_REPORT"
_HEX40_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
_INSTANT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z")
SYNTHETIC_START: Final[str] = "2026-09-28T00:00:00Z"
SYNTHETIC_FINISH: Final[str] = "2026-09-28T00:00:07Z"
_CONTRACT_FIXTURE_PATH: Final[Path] = sealed.REPO_ROOT.joinpath(
    "tests", "fixtures", "demo1b", "contracts", "live_target_contract.valid.json"
)
_ACQUISITION_PATHS: Final[tuple[str, ...]] = ("README.md", "docs/SECURITY.md")
_DIGEST_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{64}")
_ARTIFACT_ID_RE: Final[re.Pattern[str]] = re.compile(r"RESP-[0-9]{4}")
_POINTER_RE: Final[re.Pattern[str]] = re.compile(r"/run_manifest/[A-Za-z0-9_]+(?:/[A-Za-z0-9_]+)*")
_POINTER_KEY: Final[str] = "package_differing_pointers"

REPORT_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_type",
        "netblock_installed",
        "replay_exit_code",
        "sealed_package_sha256",
        "replayed_package_sha256",
        "package_bytes_equal",
        "package_differing_pointers",
        "artifacts",
        "retained_file_count",
        "retained_file_set_equal",
        "consumed_artifact_count",
        "unconsumed_artifact_ids",
        "clock_readings_consumed",
        "injected_inputs",
        "sealed_tree_unchanged",
        "output_root_was_outside_the_repository",
        "output_root_removed",
    }
)
ARTIFACT_KEYS: Final[frozenset[str]] = frozenset(
    {
        "artifact_id",
        "sealed_json_sha256",
        "replayed_json_sha256",
        "json_bytes_equal",
        "sealed_body_sha256",
        "replayed_body_sha256",
        "body_bytes_equal",
    }
)
INJECTED_KEYS: Final[frozenset[str]] = frozenset(
    {"started_at_utc", "finished_at_utc", "hayes_commit", "head_injected"}
)
_NESTED_KEYS: Final[dict[str, frozenset[str]]] = {
    "artifacts": ARTIFACT_KEYS,
    "injected_inputs": INJECTED_KEYS,
}

REPORT_BEGIN: Final[str] = "BEGIN DEMO1B CERTIFYING REPLAY REPORT"
REPORT_END: Final[str] = "END DEMO1B CERTIFYING REPLAY REPORT"
CERTIFYING_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock "
    '"tests/test_demo1b_live_package_replay.py::'
    'test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses"'
)
_CONSUMPTION_RECORD_PATH: Final[Path] = sealed.REPO_ROOT.joinpath(
    ".planning", "v4.1-DEMO1B-" + "CONSUMPTION" + ".json"
)
RECORD_PATH: Final[Path] = sealed.REPO_ROOT.joinpath(
    "docs", "demo1b", "DEMO_1B_CERTIFYING_REPLAY.json"
)
RECORD_SCHEMA_PATH: Final[Path] = sealed.REPO_ROOT.joinpath(
    "docs", "demo1b", "DEMO_1B_CERTIFYING_REPLAY.schema.json"
)
# The only attributes this file may read from the run entry module (T-32-83). Its `main` is never
# among them: reading it is one step from starting a run.
RUN_ENTRY_ALLOWED_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {"build_run_inputs", "assess", "RUN_DIRECTORY"}
)
_RUN_ENTRY_NAME: Final[str] = "demo1b" + "_run"

GOVERNED_DRIVER_FUNCTIONS: Final[frozenset[str]] = frozenset(
    {
        "replay_run_directory",
        "two_reading_clock",
        "differing_pointers",
        "identity_holds",
        "report_content_problems",
    }
)


# ---------------------------------------------------------------------------------------------
# Planted sources. Every one is assembled from fragments with `+` where a pinned needle would
# otherwise appear contiguously (P32-H14, rule L2c).
# ---------------------------------------------------------------------------------------------

_SEALED_NAME_TEXT: Final[str] = "SEALED_RUN" + "_DIRECTORY"
_RUNS_SEGMENT_TEXT: Final[str] = "demo1a" + "_runs"

_SANCTIONED_GUARD: Final[str] = (
    "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):\n"
    "        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)\n"
)


def _joined(*lines: str) -> str:
    return "\n".join(lines) + "\n"


_CLEAN_SKIP_SOURCE: Final[str] = (
    "import demo1b_sealed_package as sealed\n"
    "import pytest\n"
    "\n"
    "def test_x():\n" + _SANCTIONED_GUARD + "    assert True\n"
)

_DECORATED_TAIL: Final[tuple[str, ...]] = ("def test_x():", "    pass")

_PLANTED_SKIP_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("unguarded skip", _joined("import pytest", "def test_x():", "    pytest.skip('r')")),
    (
        "skip inside a for loop",
        _joined(
            "import pytest",
            "def test_x():",
            "    for _ in range(1):",
            "        if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
            "            pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)",
        ),
    ),
    (
        "skip guarded by another predicate",
        _joined(
            "import pytest",
            "def test_x():",
            "    if sealed.other(sealed." + _SEALED_NAME_TEXT + "):",
            "        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)",
        ),
    ),
    (
        "guarded skip not the first statement",
        "import pytest\ndef test_x():\n    value = 1\n" + _SANCTIONED_GUARD,
    ),
    (
        "skip with another reason",
        _joined(
            "import pytest",
            "def test_x():",
            "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
            "        pytest.skip('some other reason')",
        ),
    ),
    ("pytest.mark.skip", _joined("import pytest", "@pytest.mark.skip", *_DECORATED_TAIL)),
    (
        "skipif",
        _joined("import pytest", "@pytest.mark.skipif(True, reason='r')", *_DECORATED_TAIL),
    ),
    ("importorskip", _joined("import pytest", "def test_x():", "    pytest.importorskip('m')")),
    ("xfail", _joined("import pytest", "@pytest.mark.xfail", *_DECORATED_TAIL)),
    ("module-level pytestmark", _joined("pytestmark = []", "def test_x():", "    pass")),
    (
        "raise unittest.SkipTest",
        _joined("import unittest", "def test_x():", "    raise unittest.SkipTest('r')"),
    ),
    (
        "raise Skipped",
        _joined(
            "from _pytest.outcomes import Skipped", "def test_x():", "    raise Skipped('r')"
        ),
    ),
    (
        "raise a name ending Skip",
        _joined("class LaterSkip(Exception):", "    pass", "def test_x():", "    raise LaterSkip"),
    ),
    (
        "getattr on pytest with a concatenated name",
        _joined("import pytest", "def test_x():", "    getattr(pytest, 'sk' + 'ip')('r')"),
    ),
    (
        "getattr on pytest with a variable name",
        _joined("import pytest", "def test_x(name):", "    getattr(pytest, name)('r')"),
    ),
    (
        "early return when the directory is missing",
        _joined(
            "def test_x():",
            "    if not sealed." + _SEALED_NAME_TEXT + ".exists():",
            "        return",
            "    assert True",
        ),
    ),
    (
        "early return after the absence predicate",
        _joined(
            "def test_x():",
            "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
            "        return",
            "    assert True",
        ),
    ),
)

_SAFE_LEAK_SOURCE: Final[str] = _joined(
    "def f(key):",
    "    raise ValueError('constant message ' + key)",
)

_PLANTED_L1_L2_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("L1 assert", _joined("def f(x):", "    assert x == 1")),
    ("L1 pytest.fail", _joined("import pytest", "def f(x):", "    pytest.fail('x')")),
    ("L1 print", _joined("def f(x):", "    print(x)")),
    (
        "L1 raise interpolating an unlisted name",
        _joined("def f(secret):", "    raise ValueError(f'bad {secret}')"),
    ),
    (
        "L1 raise interpolating a call",
        _joined("def f(key):", "    raise ValueError(f'bad {len(key)}')"),
    ),
    (
        "L2a method receiver",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return sealed." + _SEALED_NAME_TEXT + ".read_bytes()",
        ),
    ),
    (
        "L2a argument of a non-reader",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return open(sealed." + _SEALED_NAME_TEXT + ")",
        ),
    ),
    (
        "L2b import by name with as",
        "from demo1b_sealed_package import " + _SEALED_NAME_TEXT + " as d\n",
    ),
    (
        "L2b assignment alias",
        _joined(
            "import demo1b_sealed_package as sealed",
            "alias = sealed." + _SEALED_NAME_TEXT,
        ),
    ),
    (
        "L2b getattr with a constant",
        _joined("def f(sealed):", "    return getattr(sealed, '" + _SEALED_NAME_TEXT + "')"),
    ),
    (
        "L2b getattr with a + built name",
        _joined("def f(sealed):", "    return getattr(sealed, 'SEALED_RUN' + '_DIRECTORY')"),
    ),
    (
        "L2c rebuilt path segment",
        _joined("def f():", "    return 'evidence/" + _RUNS_SEGMENT_TEXT + "/x'"),
    ),
)

_CLEAN_L1_L2_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("constant message and a safe name", _SAFE_LEAK_SOURCE),
    (
        "passed to a sealed reader",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f():",
            "    return sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + ")",
        ),
    ),
    (
        "compared",
        _joined(
            "import demo1b_sealed_package as sealed",
            "def f(p):",
            "    return p == sealed." + _SEALED_NAME_TEXT,
        ),
    ),
)

_WRAPPED_PARSE_SOURCE: Final[str] = _joined(
    "import json",
    "def f(p):",
    "    try:",
    "        body = json.loads(p.decode('utf-8'))",
    "        value = body['k']",
    "    except Exception:",
    "        raise ValueError('constant') from None",
    "    return value",
)

_OTHER_HANDLER_LINES: Final[tuple[str, ...]] = (
    "import json",
    "def f(p):",
    "    try:",
    "        body = json.loads(p)",
    "        value = body['k']",
    "    except Exception:",
    "        raise ValueError('constant') from None",
)

_PLANTED_L3_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("loads outside any try", _joined("import json", "def f(p):", "    return json.loads(p)")),
    ("decode outside any try", _joined("def f(b):", "    return b.decode('utf-8')")),
    (
        "subscript of a parsed body outside the wrapper",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception:",
            "        raise ValueError('constant') from None",
            "    return body['k']",
        ),
    ),
    (
        "bare re-raise in a handler",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError:",
            "        raise",
            "    return value",
        ),
    ),
    (
        "raise of the caught name",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError as exc:",
            "        raise exc",
            "    return value",
        ),
    ),
    (
        "raise from the caught exception",
        _joined(
            *_OTHER_HANDLER_LINES,
            "    try:",
            "        other()",
            "    except ValueError as exc:",
            "        raise RuntimeError('constant') from exc",
            "    return value",
        ),
    ),
    (
        "wrapper handler interpolating the caught exception",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception as exc:",
            "        raise ValueError(f'bad {exc}') from None",
            "    return 1",
        ),
    ),
    (
        "wrapper handler chaining from the caught exception",
        _joined(
            "import json",
            "def f(p):",
            "    try:",
            "        body = json.loads(p)",
            "    except Exception as exc:",
            "        raise ValueError('constant') from exc",
            "    return 1",
        ),
    ),
)


# ---------------------------------------------------------------------------------------------
# The replay driver (D32-03, D32-04, D32-19). Governed by `leak_scope_problems`: it holds no
# `assert`, no print, and every parse of a source file sits inside one wrapper that raises a
# constant message `from None`.
# ---------------------------------------------------------------------------------------------


class ReplayIdentityError(AssertionError):
    """A replay precondition or identity failure. Its message is always a constant."""


def two_reading_clock(readings: tuple[str, ...]) -> Callable[[], str]:
    """A zero-argument clock handing out `readings` in order. A reading beyond the last raises
    `ReplayIdentityError`. `.consumed` counts the readings handed out."""
    state = {"consumed": 0}

    def clock() -> str:
        if state["consumed"] >= len(readings):
            raise ReplayIdentityError("clock asked for a reading beyond the injected readings")
        reading = readings[state["consumed"]]
        state["consumed"] += 1
        clock.consumed = state["consumed"]  # type: ignore[attr-defined]
        return reading

    clock.consumed = 0  # type: ignore[attr-defined]
    return clock


def differing_pointers(left: object, right: object, pointer: str = "") -> list[str]:
    """JSON pointers (key paths only, never values) of the leaves where `left` and `right`
    differ. A list of unequal length, or a type change, is reported at its own pointer."""
    if isinstance(left, dict) and isinstance(right, dict):
        found: list[str] = []
        for key in sorted(set(left) | set(right)):
            if key not in left or key not in right:
                found.append(f"{pointer}/{key}")
            else:
                found.extend(differing_pointers(left[key], right[key], f"{pointer}/{key}"))
        return found
    if isinstance(left, list) and isinstance(right, list):
        if len(left) != len(right):
            return [pointer or "/"]
        found = []
        for index in range(len(left)):
            found.extend(differing_pointers(left[index], right[index], f"{pointer}/{index}"))
        return found
    return [] if left == right and type(left) is type(right) else [pointer or "/"]


def identity_holds(report: dict) -> bool:
    """True only when the replay exited 0 and reproduced the package, every retained file and
    the retained file-name set, consumed every artifact, left the source tree unchanged, wrote
    outside the repository and left nothing behind."""
    return (
        report["replay_exit_code"] == 0
        and report["package_bytes_equal"] is True
        and len(report["artifacts"]) > 0
        and all(
            artifact["json_bytes_equal"] is True and artifact["body_bytes_equal"] is True
            for artifact in report["artifacts"]
        )
        and report["retained_file_set_equal"] is True
        and report["unconsumed_artifact_ids"] == []
        and report["sealed_tree_unchanged"] is True
        and report["output_root_was_outside_the_repository"] is True
        and report["output_root_removed"] is True
    )


def _leaf_is_admissible(value: object) -> bool:
    """A report leaf: a boolean, a number, null, or a string that is a 64-hex digest, a 40-hex
    commit, a `RESP-nnnn` id, a UTC-second instant or the record-type constant."""
    if value is None or isinstance(value, bool | int):
        return True
    if not isinstance(value, str):
        return False
    return (
        _DIGEST_RE.fullmatch(value) is not None
        or _HEX40_RE.fullmatch(value) is not None
        or _ARTIFACT_ID_RE.fullmatch(value) is not None
        or _INSTANT_RE.fullmatch(value) is not None
        or value == REPORT_RECORD_TYPE
    )


def report_content_problems(report: object) -> list[str]:
    """Every way `report` is not digest-only: an undeclared or missing key, a nested object under
    a key that declares none, a string that is not a digest, commit, id, instant or the record
    type, a differing-pointer that is not under `/run_manifest/`. The problems name key paths
    only, never a value."""
    problems: list[str] = []

    def walk(value: object, pointer: str, child_keys: frozenset[str] | None) -> None:
        if isinstance(value, dict):
            if child_keys is None:
                problems.append(f"{pointer}: nested object under a key that declares none")
                return
            for key in sorted(set(value) - child_keys):
                problems.append(f"{pointer}/{key}: undeclared key")
            for key in sorted(child_keys - set(value)):
                problems.append(f"{pointer}/{key}: missing key")
            for key in sorted(set(value) & child_keys):
                here = f"{pointer}/{key}"
                if key == _POINTER_KEY:
                    entries = value[key]
                    if not isinstance(entries, list) or not all(
                        isinstance(entry, str) and _POINTER_RE.fullmatch(entry) is not None
                        for entry in entries
                    ):
                        problems.append(f"{here}: not a list of run manifest pointers")
                else:
                    walk(value[key], here, _NESTED_KEYS.get(key))
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{pointer}/{index}", child_keys)
        elif not _leaf_is_admissible(value):
            problems.append(f"{pointer}: value is not a digest, id, instant or constant")

    walk(report, "", REPORT_KEYS)
    return problems


def _head_returning(commit: str) -> Callable[..., str]:
    def resolve_head_commit(*, repository_root: Path) -> str:
        return commit

    return resolve_head_commit


def _manifest_is_well_formed(hayes_commit: object, started: object, finished: object) -> bool:
    return (
        isinstance(hayes_commit, str)
        and _HEX40_RE.fullmatch(hayes_commit) is not None
        and isinstance(started, str)
        and _INSTANT_RE.fullmatch(started) is not None
        and isinstance(finished, str)
        and _INSTANT_RE.fullmatch(finished) is not None
    )


def _tree_digest(root: Path) -> list[tuple[str, str]]:
    """Sorted (relative path, sha256) of every file under `root`: digests only."""
    return sorted(
        (path.relative_to(root).as_posix(), sealed.sha256_hex(path.read_bytes()))
        for path in root.rglob("*")
        if path.is_file()
    )


def _digest_or_none(path: Path) -> str | None:
    return sealed.sha256_hex(path.read_bytes()) if path.is_file() else None


def _retained_file_names(root: Path) -> list[str]:
    directory = root / writer.RETAINED_RESPONSES_DIRNAME
    return sorted(path.name for path in directory.iterdir()) if directory.is_dir() else []


def replay_run_directory(
    source: Path,
    *,
    build_inputs: Callable[..., dict],
    run: Callable[[dict], dict],
    inject_head: bool = True,
    clock_readings: tuple[str, ...] | None = None,
) -> dict:
    """Replay the run in `source` from its own retained responses and report digests only.

    Injected inputs (D32-19): a two-reading clock (the source package's start, then finish, or
    `clock_readings`) and, when `inject_head`, `demo1a_git_reader.resolve_head_commit` patched to
    the source package's `hayes_commit`. Output goes to an OS temporary directory that is removed
    before this returns; the source tree is digested before and after."""
    source = Path(source)
    try:
        package_bytes = (source / writer.LIVE_PACKAGE_FILENAME).read_bytes()
        sealed_package = json.loads(package_bytes)
        manifest = sealed_package["run_manifest"]
        hayes_commit = manifest["hayes_commit"]
        started_at_utc = manifest["started_at_utc"]
        finished_at_utc = manifest["finished_at_utc"]
    except Exception:  # noqa: BLE001 -- L3 wrapper: constant message, from None
        raise ReplayIdentityError("source package is unreadable or lacks a run manifest") from None
    if not _manifest_is_well_formed(hayes_commit, started_at_utc, finished_at_utc):
        raise ReplayIdentityError("source run manifest fields are malformed")
    readings = clock_readings if clock_readings is not None else (started_at_utc, finished_at_utc)
    if len(readings) != 2:
        raise ReplayIdentityError("exactly two clock readings are required")

    inventory = sealed.retained_inventory(source)
    source_file_names = _retained_file_names(source)
    tree_before = _tree_digest(source)

    with tempfile.TemporaryDirectory(
        prefix="demo1b-replay-", ignore_cleanup_errors=True
    ) as temporary_name:
        output_root = Path(temporary_name)
        resolved_output = output_root.resolve()
        if resolved_output == sealed.REPO_ROOT or sealed.REPO_ROOT in resolved_output.parents:
            raise ReplayIdentityError("replay output directory is inside the repository")
        run_root = output_root / "run"
        clock = two_reading_clock(readings)
        with pytest.MonkeyPatch.context() as patch:
            if inject_head:
                patch.setattr(
                    demo1a_git_reader, "resolve_head_commit", _head_returning(hayes_commit)
                )
            replay = replay_provider.RetainedResponseReplay(root=source)
            result = run(build_inputs(fetch=replay, clock=clock, run_root=run_root))
        replayed_package_bytes = (
            (run_root / writer.LIVE_PACKAGE_FILENAME).read_bytes()
            if (run_root / writer.LIVE_PACKAGE_FILENAME).is_file()
            else None
        )
        replayed_package = None
        if replayed_package_bytes is not None:
            try:
                replayed_package = json.loads(replayed_package_bytes)
            except Exception:  # noqa: BLE001 -- L3 wrapper: constant message, from None
                raise ReplayIdentityError("replayed package is not parseable") from None
        pointers = (
            ["/package"]
            if replayed_package is None
            else differing_pointers(sealed_package, replayed_package)
        )
        retained_directory = run_root / writer.RETAINED_RESPONSES_DIRNAME
        artifacts = []
        for entry in inventory:
            artifact_id = entry["artifact_id"]
            replayed_json = _digest_or_none(retained_directory / f"{artifact_id}.json")
            replayed_body = _digest_or_none(retained_directory / f"{artifact_id}.body")
            artifacts.append(
                {
                    "artifact_id": artifact_id,
                    "sealed_json_sha256": entry["json_sha256"],
                    "replayed_json_sha256": replayed_json,
                    "json_bytes_equal": replayed_json == entry["json_sha256"],
                    "sealed_body_sha256": entry["body_sha256"],
                    "replayed_body_sha256": replayed_body,
                    "body_bytes_equal": replayed_body == entry["body_sha256"],
                }
            )
        replayed_file_names = _retained_file_names(run_root)
        unconsumed = list(replay.unconsumed_artifact_ids())
        replayed_digest = (
            None if replayed_package_bytes is None else sealed.sha256_hex(replayed_package_bytes)
        )
    tree_after = _tree_digest(source)

    return {
        "record_type": REPORT_RECORD_TYPE,
        "netblock_installed": getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True,
        "replay_exit_code": result["exit_code"],
        "sealed_package_sha256": sealed.sha256_hex(package_bytes),
        "replayed_package_sha256": replayed_digest,
        "package_bytes_equal": replayed_digest == sealed.sha256_hex(package_bytes),
        "package_differing_pointers": pointers,
        "artifacts": artifacts,
        "retained_file_count": len(source_file_names),
        "retained_file_set_equal": replayed_file_names == source_file_names,
        "consumed_artifact_count": len(inventory) - len(unconsumed),
        "unconsumed_artifact_ids": unconsumed,
        "clock_readings_consumed": clock.consumed,  # type: ignore[attr-defined]
        "injected_inputs": {
            "started_at_utc": readings[0],
            "finished_at_utc": readings[1],
            "hayes_commit": hayes_commit,
            "head_injected": inject_head,
        },
        "sealed_tree_unchanged": tree_before == tree_after,
        "output_root_was_outside_the_repository": True,
        "output_root_removed": not output_root.exists(),
    }


# ---------------------------------------------------------------------------------------------
# The synthetic route: one source run made under a HEAD other than the measuring tree's
# ---------------------------------------------------------------------------------------------


def _synthetic_inputs(*, fetch: Callable, clock: Callable, run_root: Path) -> dict:
    """`run_live_assessment`'s eight keyword parameters over the frozen contract fixture."""
    return {
        "target_contract": json.loads(_CONTRACT_FIXTURE_PATH.read_bytes().decode("utf-8")),
        "profile": _approved_profile(),
        "registry": {
            ("github.com", "oscarmackjr-twg", "RiskMVP"): (
                live_target_resolution.LiveTargetRegistration(
                    "github.com", "oscarmackjr-twg", "RiskMVP", double.REPOSITORY_ID
                )
            )
        },
        "fetch": fetch,
        "repository_acquisition_paths": _ACQUISITION_PATHS,
        "run_root": run_root,
        "clock": clock,
        "ems_repository_root": EMS_ROOT,
    }


def _synthetic_run(inputs: dict) -> dict:
    return acquisition.run_live_assessment(**inputs)


@pytest.fixture(scope="module")
def synthetic_source(tmp_path_factory: pytest.TempPathFactory) -> dict:
    """One synthetic source run, made once, under a patched HEAD (the real HEAD's first parent)
    and a two-instant clock. The synthetic corpus is not private; only replay output is bound by
    P32-H16."""
    head = demo1a_git_reader.resolve_head_commit(repository_root=sealed.REPO_ROOT)
    parent = demo1a_git_reader.read_commit(head, repository_root=sealed.REPO_ROOT)["parents"][0]
    source = tmp_path_factory.mktemp("demo1b-synthetic-source") / "run"
    clock = two_reading_clock((SYNTHETIC_START, SYNTHETIC_FINISH))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(demo1a_git_reader, "resolve_head_commit", _head_returning(parent))
        result = _synthetic_run(
            _synthetic_inputs(fetch=double.RecordedFetch(), clock=clock, run_root=source)
        )
    assert result["exit_code"] == acquisition.EXIT_OK
    return {"source": source, "hayes_commit": parent}


def _replay(source: Path, **options: object) -> dict:
    return replay_run_directory(
        source,
        build_inputs=_synthetic_inputs,
        run=_synthetic_run,
        **options,  # type: ignore[arg-type]
    )


# ---------------------------------------------------------------------------------------------
# 1. The absence predicate and the one sanctioned skip form (D32-01)
# ---------------------------------------------------------------------------------------------


class _DanglingLinkStub:
    """A path-shaped stub for a dangling link: never a real link or junction (P32-H16)."""

    def exists(self) -> bool:
        return False

    def is_symlink(self) -> bool:
        return True


def test_package_is_absent_is_true_only_for_a_missing_path(tmp_path: Path) -> None:
    missing = tmp_path / "missing-run"
    assert sealed.package_is_absent(missing) is True

    empty_directory = tmp_path / "empty-run"
    empty_directory.mkdir()
    assert sealed.package_is_absent(empty_directory) is False

    only_package = tmp_path / "package-only-run"
    only_package.mkdir()
    (only_package / "package.json").write_bytes(b"{}\n")
    assert sealed.package_is_absent(only_package) is False

    plain_file = tmp_path / "plain-file"
    plain_file.write_bytes(b"x")
    assert sealed.package_is_absent(plain_file) is False

    assert sealed.package_is_absent(_DanglingLinkStub()) is False  # type: ignore[arg-type]
    assert "This is a skip, not a pass." in sealed.PACKAGE_ABSENT_SKIP_REASON


def test_the_skip_site_check_fires_on_planted_sources() -> None:
    assert sealed.skip_site_problems(_CLEAN_SKIP_SOURCE) == []
    for label, planted in _PLANTED_SKIP_SOURCES:
        assert sealed.skip_site_problems(planted) != [], label
    assert sealed.skip_site_problems("def broken(:\n") != []


def test_the_skip_site_check_admits_a_final_return_after_the_sanctioned_guard() -> None:
    final_return = _joined(
        "import demo1b_sealed_package as sealed",
        "import pytest",
        "def helper():",
        "    return sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + ")",
        "def test_x():",
        "    if sealed.package_is_absent(sealed." + _SEALED_NAME_TEXT + "):",
        "        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)",
        "    return",
    )
    assert sealed.skip_site_problems(final_return) == []


# ---------------------------------------------------------------------------------------------
# 2. The leak-scope check (P32-H4; rules L1 to L3)
# ---------------------------------------------------------------------------------------------


def test_the_leak_scope_check_fires_on_planted_sources() -> None:
    for label, planted in _PLANTED_L1_L2_SOURCES:
        problems = sealed.leak_scope_problems(planted, governed_functions=None)
        assert problems != [], label
    for label, clean in _CLEAN_L1_L2_SOURCES:
        assert sealed.leak_scope_problems(clean, governed_functions=None) == [], label
    rebuilt = dict(_PLANTED_L1_L2_SOURCES)["L2c rebuilt path segment"]
    assert sealed.leak_scope_problems(rebuilt, governed_functions=None, is_sealed_helper=True) == []
    ungoverned = _joined("def g(x):", "    assert x", "def f(key):", "    return key")
    assert sealed.leak_scope_problems(ungoverned, governed_functions=frozenset({"f"})) == []
    assert sealed.leak_scope_problems(ungoverned, governed_functions=frozenset({"g"})) != []
    assert sealed.leak_scope_problems("def broken(:\n", governed_functions=None) != []


def test_the_leak_scope_parse_rule_fires_on_planted_sources() -> None:
    assert sealed.leak_scope_problems(_WRAPPED_PARSE_SOURCE, governed_functions=None) == []
    for label, planted in _PLANTED_L3_SOURCES:
        assert sealed.leak_scope_problems(planted, governed_functions=None) != [], label


# ---------------------------------------------------------------------------------------------
# 3. The driver's identity proof over a synthetic run (D32-03, D32-19)
# ---------------------------------------------------------------------------------------------


def test_the_replay_reproduces_a_synthetic_run_byte_for_byte(
    synthetic_source: dict, tmp_path: Path
) -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    source = synthetic_source["source"]
    report = _replay(source)
    assert report["package_bytes_equal"] is True
    assert report["package_differing_pointers"] == []
    assert len(report["artifacts"]) == 10
    assert all(a["json_bytes_equal"] and a["body_bytes_equal"] for a in report["artifacts"])
    assert report["retained_file_set_equal"] is True
    assert report["retained_file_count"] == 20
    assert report["unconsumed_artifact_ids"] == []
    assert report["consumed_artifact_count"] == 10
    assert report["clock_readings_consumed"] == 2
    assert report["replay_exit_code"] == 0
    assert identity_holds(report) is True

    # A changed byte in a copy of one retained .json is seen although the package is unchanged.
    planted_root = tmp_path / "planted-json"
    shutil.copytree(source, planted_root)
    target = planted_root / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0001.json"
    original = target.read_bytes()
    assert original.endswith(b"\n")
    target.write_bytes(original[:-1] + b" ")
    planted = _replay(planted_root)
    assert planted["package_bytes_equal"] is True
    assert [a["artifact_id"] for a in planted["artifacts"] if not a["json_bytes_equal"]] == [
        "RESP-0001"
    ]
    assert identity_holds(planted) is False


def test_the_head_injection_is_load_bearing_and_named_in_the_report(
    synthetic_source: dict,
) -> None:
    source = synthetic_source["source"]
    package = json.loads((source / writer.LIVE_PACKAGE_FILENAME).read_bytes().decode("utf-8"))
    own_commit = package["run_manifest"]["hayes_commit"]
    injected = _replay(source)
    assert injected["injected_inputs"]["hayes_commit"] == own_commit
    assert injected["injected_inputs"]["head_injected"] is True

    bare = _replay(source, inject_head=False)
    assert bare["package_differing_pointers"] == ["/run_manifest/hayes_commit"]
    assert identity_holds(bare) is False
    assert bare["injected_inputs"]["head_injected"] is False


def test_the_clock_injection_is_load_bearing_and_named_in_the_report(
    synthetic_source: dict,
) -> None:
    source = synthetic_source["source"]
    package = json.loads((source / writer.LIVE_PACKAGE_FILENAME).read_bytes().decode("utf-8"))
    manifest = package["run_manifest"]
    start, finish = manifest["started_at_utc"], manifest["finished_at_utc"]
    assert start != finish

    clock = two_reading_clock((start, finish))
    assert [clock(), clock()] == [start, finish]
    assert clock.consumed == 2  # type: ignore[attr-defined]
    with pytest.raises(ReplayIdentityError):
        clock()

    default = _replay(source)
    assert identity_holds(default) is True
    assert default["injected_inputs"]["started_at_utc"] == start
    assert default["injected_inputs"]["finished_at_utc"] == finish

    same_reading = _replay(source, clock_readings=(start, start))
    assert same_reading["package_differing_pointers"] == ["/run_manifest/finished_at_utc"]
    assert identity_holds(same_reading) is False
    assert same_reading["injected_inputs"]["finished_at_utc"] == start


def test_a_tampered_retained_body_fails_the_replay(synthetic_source: dict, tmp_path: Path) -> None:
    source = synthetic_source["source"]
    tampered_root = tmp_path / "tampered-body"
    shutil.copytree(source, tampered_root)
    body = tampered_root / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0001.body"
    original = body.read_bytes()
    body.write_bytes(bytes([original[0] ^ 1]) + original[1:])
    report = _replay(tampered_root)
    assert report["replay_exit_code"] != 0
    assert identity_holds(report) is False

    # The exit code alone is enough to refuse identity: an otherwise identical report whose only
    # change is a non-zero exit code is not an identity.
    identical = _replay(source)
    assert identity_holds(identical) is True
    assert identity_holds({**identical, "replay_exit_code": 14}) is False


# ---------------------------------------------------------------------------------------------
# 4. The driver's refusals and hygiene (D32-01, D32-04, P32-H4)
# ---------------------------------------------------------------------------------------------


def _outcome_of(call: Callable[[], object]) -> BaseException | None:
    """The exception `call` raises, including a skip outcome, or None. A skip must be seen as an
    outcome here, never allowed to turn the calling test into a skipped one."""
    try:
        call()
    except BaseException as outcome:  # noqa: BLE001 -- a skip outcome must be observed
        return outcome
    return None


def test_a_present_but_wrong_run_directory_fails_and_never_skips(synthetic_source: dict) -> None:
    with tempfile.TemporaryDirectory(prefix="demo1b-wrong-", ignore_cleanup_errors=True) as name:
        wrong = Path(name)
        assert sealed.package_is_absent(wrong) is False
        raised = _outcome_of(
            lambda: replay_run_directory(wrong, build_inputs=_synthetic_inputs, run=_synthetic_run)
        )
        assert isinstance(raised, ReplayIdentityError), type(raised).__name__

        package_only = Path(name) / "package-only"
        package_only.mkdir()
        shutil.copyfile(
            synthetic_source["source"] / writer.LIVE_PACKAGE_FILENAME,
            package_only / writer.LIVE_PACKAGE_FILENAME,
        )
        assert sealed.package_is_absent(package_only) is False
        raised = _outcome_of(
            lambda: replay_run_directory(
                package_only, build_inputs=_synthetic_inputs, run=_synthetic_run
            )
        )
        assert isinstance(raised, sealed.SealedPackageMalformedError | ReplayIdentityError), (
            type(raised).__name__
        )


def test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind(
    synthetic_source: dict,
) -> None:
    report = _replay(synthetic_source["source"])
    assert report["output_root_was_outside_the_repository"] is True
    assert report["output_root_removed"] is True
    assert report["sealed_tree_unchanged"] is True
    leftovers = sorted(path.name for path in Path(tempfile.gettempdir()).glob("demo1b-replay-*"))
    assert leftovers == []


def test_the_replay_report_is_digest_only(synthetic_source: dict) -> None:
    report = _replay(synthetic_source["source"])
    assert report_content_problems(report) == []

    first_artifact = report["artifacts"][0]
    planted = {
        "free-text value": {**report, "record_type": "a sentence of free text"},
        "url value": {**report, "sealed_package_sha256": "https://example.invalid/some/path"},
        "free text in an artifact": {
            **report,
            "artifacts": [{**first_artifact, "artifact_id": "free text"}],
        },
        "free text in the injected inputs": {
            **report,
            "injected_inputs": {**report["injected_inputs"], "hayes_commit": "free text"},
        },
        "nested object under an undeclared key": {**report, "extra": {"key": "value"}},
        "nested object under a scalar key": {**report, "record_type": {"key": "value"}},
        "pointer outside the run manifest": {
            **report,
            "package_differing_pointers": ["/control_results/0"],
        },
    }
    for label, document in planted.items():
        problems = report_content_problems(document)
        assert problems != [], label
        assert all("free text" not in problem for problem in problems), label
        assert all("example.invalid" not in problem for problem in problems), label


def test_the_replay_driver_and_the_sealed_helper_are_leak_scope_clean() -> None:
    helper_source = (Path(__file__).parent / "demo1b_sealed_package.py").read_bytes()
    assert (
        sealed.leak_scope_problems(
            helper_source.decode("utf-8"), governed_functions=None, is_sealed_helper=True
        )
        == []
    )
    this_source = Path(__file__).read_bytes().decode("utf-8")
    assert (
        sealed.leak_scope_problems(this_source, governed_functions=GOVERNED_DRIVER_FUNCTIONS) == []
    )
    defined = {
        node.name
        for node in ast.parse(this_source).body
        if isinstance(node, ast.FunctionDef)
    }
    assert GOVERNED_DRIVER_FUNCTIONS <= defined


# ---------------------------------------------------------------------------------------------
# 5. The one sealed package (ACCEPT-01 / SC1; D32-01, D32-03, D32-19)
# ---------------------------------------------------------------------------------------------


def _uses_import_machinery(node: ast.AST) -> bool:
    """Any `importlib` import or name, or a call to `import_module` or `__import__`."""
    if isinstance(node, ast.Import):
        return any(alias.name.split(".")[0] == "importlib" for alias in node.names)
    if isinstance(node, ast.ImportFrom):
        return (node.module or "").split(".")[0] == "importlib"
    if isinstance(node, ast.Name):
        return node.id in ("importlib", "import_module", "__import__")
    if isinstance(node, ast.Attribute):
        return node.attr in ("import_module", "__import__")
    return False


def run_entry_reference_problems(source: str) -> list[str]:
    """Pure AST. Every way `source` reaches the run entry module beyond `build_run_inputs`,
    `assess` and a comparison operand `RUN_DIRECTORY`: another attribute (`main` above all), the
    real-path attribute anywhere but a comparison, a from-import out of the module, the module
    imported under an alias or by its dotted name, any use of `importlib` or `__import__`, or the
    bare module name passed around."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable source"]
    parents = {
        id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
    }
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and (node.module or "").endswith(_RUN_ENTRY_NAME):
            problems.append(f"line {node.lineno}: names imported out of the run entry module")
        elif isinstance(node, ast.ImportFrom) and any(
            alias.name == _RUN_ENTRY_NAME and alias.asname is not None for alias in node.names
        ):
            problems.append(f"line {node.lineno}: run entry module imported under an alias")
        elif isinstance(node, ast.Import) and any(
            alias.name.endswith(_RUN_ENTRY_NAME) for alias in node.names
        ):
            problems.append(f"line {node.lineno}: run entry module imported by dotted name")
        elif _uses_import_machinery(node):
            problems.append(f"line {getattr(node, 'lineno', 0)}: importlib or __import__ use")
        elif isinstance(node, ast.Attribute) and (
            (isinstance(node.value, ast.Name) and node.value.id == _RUN_ENTRY_NAME)
            or (isinstance(node.value, ast.Attribute) and node.value.attr == _RUN_ENTRY_NAME)
        ):
            if node.attr not in RUN_ENTRY_ALLOWED_ATTRIBUTES:
                problems.append(f"line {node.lineno}: run entry attribute {node.attr}")
            elif node.attr == "RUN_DIRECTORY" and not isinstance(
                parents.get(id(node)), ast.Compare
            ):
                problems.append(f"line {node.lineno}: run entry real path outside a comparison")
        elif isinstance(node, ast.Name) and node.id == _RUN_ENTRY_NAME:
            parent = parents.get(id(node))
            if not (isinstance(parent, ast.Attribute) and parent.value is node):
                problems.append(f"line {node.lineno}: run entry module passed around")
    return problems


_RUN_ENTRY_IMPORT: Final[str] = "from hayes_verify import " + _RUN_ENTRY_NAME + "\n"

_PLANTED_RUN_ENTRY_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("reads main", _RUN_ENTRY_IMPORT + "entry = " + _RUN_ENTRY_NAME + "." + "main\n"),
    (
        "calls main",
        _RUN_ENTRY_IMPORT + "code = " + _RUN_ENTRY_NAME + "." + "main()\n",
    ),
    (
        "real path as a call argument",
        _RUN_ENTRY_IMPORT + "f(" + _RUN_ENTRY_NAME + ".RUN_" + "DIRECTORY)\n",
    ),
    (
        "another real path",
        _RUN_ENTRY_IMPORT + "f(" + _RUN_ENTRY_NAME + ".CONSUMPTION_RECORD" + "_PATH)\n",
    ),
    (
        "main imported by name",
        "from hayes_verify." + _RUN_ENTRY_NAME + " import " + "main\n",
    ),
    (
        "module passed to getattr",
        _RUN_ENTRY_IMPORT + "entry = getattr(" + _RUN_ENTRY_NAME + ", 'ma' + 'in')\n",
    ),
    (
        "aliased import then main",
        "from hayes_verify import " + _RUN_ENTRY_NAME + " as entry\nentry.main()\n",
    ),
    (
        "dotted import then main",
        "import hayes_verify."
        + _RUN_ENTRY_NAME
        + "\nhayes_verify."
        + _RUN_ENTRY_NAME
        + ".main()\n",
    ),
    (
        "dotted attribute main without an import statement",
        "code = hayes_verify." + _RUN_ENTRY_NAME + ".main()\n",
    ),
    (
        "importlib import_module",
        (
            "import importlib\n"
            "importlib.import_module('hayes_verify.' + 'demo1b' + '_run').main()\n"
        ),
    ),
    ("from importlib import", "from importlib import import_module\n"),
    ("bare import_module call", "entry = import_module('hayes_verify.' + 'x')\n"),
    ("dunder import call", "entry = __import__('hayes_verify.' + 'x')\n"),
)

_CLEAN_RUN_ENTRY_SOURCE: Final[str] = (
    _RUN_ENTRY_IMPORT
    + "inputs = "
    + _RUN_ENTRY_NAME
    + ".build_run_inputs(fetch=1, clock=2, run_root=3)\n"
    + "result = "
    + _RUN_ENTRY_NAME
    + ".assess(inputs)\n"
    + "same = p == "
    + _RUN_ENTRY_NAME
    + ".RUN_"
    + "DIRECTORY\n"
)


@pytest.fixture(scope="module")
def sealed_replay_report() -> dict:
    """The one real replay, made once per module run, over the sealed package. On a tree without
    the package the first statement is the one sanctioned skip (D32-01)."""
    if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
    return replay_run_directory(
        sealed.SEALED_RUN_DIRECTORY,
        build_inputs=demo1b_run.build_run_inputs,
        run=demo1b_run.assess,
    )


def test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses(
    sealed_replay_report: dict,
) -> None:
    report = sealed_replay_report
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    assert report["netblock_installed"] is True
    assert report["package_differing_pointers"] == []
    assert report["package_bytes_equal"] is True
    assert identity_holds(report) is True
    assert report["replay_exit_code"] == 0
    assert report["sealed_package_sha256"] == sealed.SEALED_PACKAGE_SHA256
    assert len(report["artifacts"]) == 12
    assert all(a["json_bytes_equal"] is True for a in report["artifacts"])
    assert all(a["body_bytes_equal"] is True for a in report["artifacts"])
    assert report["retained_file_count"] == 24
    assert report["retained_file_set_equal"] is True
    assert report["consumed_artifact_count"] == 12
    assert report["unconsumed_artifact_ids"] == []
    assert report["clock_readings_consumed"] == 2
    assert report["injected_inputs"]["head_injected"] is True
    consumption = json.loads(_CONSUMPTION_RECORD_PATH.read_bytes().decode("utf-8"))
    assert report["injected_inputs"]["started_at_utc"] == consumption["started_at_utc"]
    assert report_content_problems(report) == []

    print(REPORT_BEGIN)
    print(sealed.canonical_json(report), end="")
    print(REPORT_END)


def test_every_skip_in_this_file_is_guarded_by_the_absence_predicate() -> None:
    this_source = Path(__file__).read_bytes().decode("utf-8")
    assert sealed.skip_site_problems(this_source) == []


def test_the_replay_driver_never_references_the_run_entry_main() -> None:
    this_source = Path(__file__).read_bytes().decode("utf-8")
    assert run_entry_reference_problems(this_source) == []
    assert run_entry_reference_problems(_CLEAN_RUN_ENTRY_SOURCE) == []
    for label, planted in _PLANTED_RUN_ENTRY_SOURCES:
        assert run_entry_reference_problems(planted) != [], label
    assert run_entry_reference_problems("def broken(:\n") != []


def test_the_sealed_run_directory_is_the_run_entrys_pinned_directory() -> None:
    assert sealed.SEALED_RUN_DIRECTORY == demo1b_run.RUN_DIRECTORY


def test_the_sealed_tree_is_byte_identical_before_and_after_a_replay(
    sealed_replay_report: dict,
) -> None:
    report = sealed_replay_report
    assert report["sealed_tree_unchanged"] is True
    assert report["output_root_was_outside_the_repository"] is True
    assert report["output_root_removed"] is True


# ---------------------------------------------------------------------------------------------
# 6. The certifying replay record and its closed schema (D32-02, D32-04)
# ---------------------------------------------------------------------------------------------


def _load_record() -> dict:
    return json.loads(RECORD_PATH.read_bytes().decode("utf-8"))


def _load_record_schema() -> dict:
    return json.loads(RECORD_SCHEMA_PATH.read_bytes().decode("utf-8"))


def _record_errors(record: object, schema: dict | None = None) -> list[str]:
    chosen = schema if schema is not None else _load_record_schema()
    validator = jsonschema.Draft202012Validator(chosen)
    return [error.message for error in validator.iter_errors(record)]


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    """Every dict node reachable from `document` as a key/index path from the root."""
    paths: list[tuple[object, ...]] = []

    def _walk(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, path + (index,))

    _walk(document, ())
    return paths


def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def _schema_object_nodes(schema: object) -> list[dict]:
    nodes: list[dict] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return nodes


def _open_object_problems(schema: dict) -> list[str]:
    """Every object node lacking `additionalProperties: false`; `["no object node"]` when none."""
    nodes = _schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    return [
        "object node without additionalProperties:false"
        for node in nodes
        if node.get("additionalProperties") is not False
    ]


def test_the_replay_record_validates_against_its_closed_schema() -> None:
    schema = _load_record_schema()
    jsonschema.Draft202012Validator.check_schema(schema)
    assert _record_errors(_load_record(), schema) == []
    schema_text = RECORD_SCHEMA_PATH.read_bytes().decode("utf-8")
    assert "$ref" not in schema_text
    assert b"\r" not in RECORD_SCHEMA_PATH.read_bytes()
    assert schema["$id"] == (
        "https://hayes-verify.local/docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json"
    )
    assert _open_object_problems(schema) == []


def test_the_replay_record_schema_rejects_an_undeclared_key_at_every_level() -> None:
    record = _load_record()
    schema = _load_record_schema()
    paths = _dict_node_paths(record)
    assert len(paths) == sealed.canonical_json(record).encode("utf-8").count(b"{")
    assert len(paths) >= 15, paths
    for path in paths:
        mutated = _inject_at(record, path, "unexpected_extra_key", "intruder")
        assert _record_errors(mutated, schema) != [], f"undeclared key accepted at {path!r}"

    # Load-bearing leg: with the closing keyword removed the same injection is accepted.
    opened = copy.deepcopy(schema)
    del opened["additionalProperties"]
    assert _record_errors(_inject_at(record, (), "unexpected_extra_key", "intruder"), opened) == []
    assert _open_object_problems(opened) != []
    assert _open_object_problems({}) == ["no object node"]


def test_the_replay_record_is_pinned_to_the_printed_report() -> None:
    raw = RECORD_PATH.read_bytes()
    record = json.loads(raw.decode("utf-8"))
    printed = sealed.canonical_json(record["output"]).encode("utf-8")
    assert sealed.sha256_hex(printed) == record["output_sha256"]
    assert raw == sealed.canonical_json(record).encode("utf-8")
    assert b"\r" not in raw
    assert record["command"] == CERTIFYING_COMMAND


def test_the_committed_replay_record_equals_a_fresh_replay_report(
    sealed_replay_report: dict,
) -> None:
    record = _load_record()
    fresh = sealed.sha256_hex(sealed.canonical_json(sealed_replay_report).encode("utf-8"))
    recorded = sealed.sha256_hex(sealed.canonical_json(record["output"]).encode("utf-8"))
    assert fresh == recorded


# ---------------------------------------------------------------------------------------------
# 7. What the record may and may not say (D32-02, D32-19)
# ---------------------------------------------------------------------------------------------

PINNED_IDENTITY_RULE: Final[dict] = {
    "decision": "D32-19",
    "selected_option_verbatim": "Strict, with disclosed injection",
    "ruling_commit": "87956e8308dbfdc8e6213c61c2b7d95641e7fd5b",
    "ruling_record": ".planning/phases/32-demo-1-acceptance-certification/32-DISCUSSION-LOG.md",
    "pointers_stripped": [],
    "allowlist_used": False,
}
PINNED_WHAT_THIS_PROVES: Final[str] = (
    "Given the two injected clock readings and the injected HEAD identity, the run reproduces "
    "the sealed package.json and all 24 retained files byte for byte from the retained "
    "responses alone, with no network access."
)
PINNED_WHAT_THIS_DOES_NOT_PROVE: Final[str] = (
    "It does not independently reproduce the two instants or the HEAD identity; they are read "
    "from the sealed package and supplied. It is not acceptance and it says nothing about the "
    "target repository."
)
_PINNED_RECORD_CONSTANTS: Final[frozenset[str]] = frozenset(
    {
        "DEMO1B_CERTIFYING_REPLAY",
        "DEMO1B_CERTIFYING_REPLAY_REPORT",
        "1.0.0",
        "D32-19",
        "Strict, with disclosed injection",
        PINNED_WHAT_THIS_PROVES,
        PINNED_WHAT_THIS_DOES_NOT_PROVE,
        CERTIFYING_COMMAND,
    }
)
_SUMMARY_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"[0-9]+ passed in [0-9.]+s(?: \([0-9:]+\))?"
)
_RELATIVE_PATH_RE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+")
_GOVERNED_PREFIXES: Final[tuple[str, ...]] = ("src/", "schemas/", "tests/fixtures/demo1b/")


def governed_paths_changed(diff: dict) -> list[str]:
    """The paths of `diff` under `src/`, `schemas/` or `tests/fixtures/demo1b/`, sorted."""
    return sorted(path for path in diff if path.startswith(_GOVERNED_PREFIXES))


def _record_string_is_admissible(value: str) -> bool:
    return (
        value in _PINNED_RECORD_CONSTANTS
        or _SUMMARY_LINE_RE.fullmatch(value) is not None
        or _DIGEST_RE.fullmatch(value) is not None
        or _HEX40_RE.fullmatch(value) is not None
        or _ARTIFACT_ID_RE.fullmatch(value) is not None
        or _INSTANT_RE.fullmatch(value) is not None
        or (
            _RELATIVE_PATH_RE.fullmatch(value) is not None
            and sealed.REPO_ROOT.joinpath(*value.split("/")).is_file()
        )
    )


def record_string_problems(record: object) -> list[str]:
    """Every string leaf of `record` that is not a pinned constant, a summary line, a digest, a
    commit, a `RESP-nnnn` id, an instant or an existing repository-relative path. The problems
    name key paths only, never a value."""
    problems: list[str] = []

    def walk(value: object, pointer: str) -> None:
        if isinstance(value, dict):
            for key in sorted(value):
                walk(value[key], f"{pointer}/{key}")
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{pointer}/{index}")
        elif isinstance(value, str) and not _record_string_is_admissible(value):
            problems.append(f"{pointer}: string is not admissible in a digest-only record")

    walk(record, "")
    return problems


def test_the_replay_record_names_both_injected_inputs_and_the_ruled_identity_rule() -> None:
    record = _load_record()
    assert record["identity_rule"] == PINNED_IDENTITY_RULE
    assert record["what_this_proves"] == PINNED_WHAT_THIS_PROVES
    assert record["what_this_does_not_prove"] == PINNED_WHAT_THIS_DOES_NOT_PROVE
    injected = record["output"].get("injected_inputs")
    assert isinstance(injected, dict)
    assert _INSTANT_RE.fullmatch(injected["started_at_utc"]) is not None
    assert _INSTANT_RE.fullmatch(injected["finished_at_utc"]) is not None
    assert _HEX40_RE.fullmatch(injected["hayes_commit"]) is not None
    assert injected["head_injected"] is True

    log_path = sealed.REPO_ROOT.joinpath(*PINNED_IDENTITY_RULE["ruling_record"].split("/"))
    log_text = log_path.read_bytes().decode("utf-8")
    assert PINNED_IDENTITY_RULE["selected_option_verbatim"] in log_text
    ruling = demo1a_git_reader.read_commit(
        PINNED_IDENTITY_RULE["ruling_commit"], repository_root=sealed.REPO_ROOT
    )
    assert ruling["tree"]


_OUTSIDE = ("output", "output_root_was_outside_the_repository")

# Each case: label, record path, violating value, and the schema keyword that forbids it.
_STRICT_IDENTITY_CASES: Final[tuple[tuple[str, tuple[object, ...], object, str], ...]] = (
    ("package bytes unequal", ("output", "package_bytes_equal"), False, "const"),
    ("retained file set unequal", ("output", "retained_file_set_equal"), False, "const"),
    ("sealed tree changed", ("output", "sealed_tree_unchanged"), False, "const"),
    ("output root inside the repository", _OUTSIDE, False, "const"),
    ("output root left behind", ("output", "output_root_removed"), False, "const"),
    ("netblock not installed (report)", ("output", "netblock_installed"), False, "const"),
    ("netblock not installed (record)", ("netblock",), False, "const"),
    ("head not injected", ("output", "injected_inputs", "head_injected"), False, "const"),
    ("json bytes unequal", ("output", "artifacts", 0, "json_bytes_equal"), False, "const"),
    ("body bytes unequal", ("output", "artifacts", 0, "body_bytes_equal"), False, "const"),
    ("unconsumed artifact", ("output", "unconsumed_artifact_ids"), ["RESP-0001"], "maxItems"),
    (
        "differing pointer",
        ("output", "package_differing_pointers"),
        ["/run_manifest/hayes_commit"],
        "maxItems",
    ),
    ("replay exit code", ("output", "replay_exit_code"), 14, "const"),
    ("pytest exit code", ("pytest_exit_code",), 1, "const"),
)


def _set_at(document: dict, path: tuple[object, ...], value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path[:-1]:
        target = target[segment]
    target[path[-1]] = value
    return mutated


def _schema_node_for(schema: dict, path: tuple[object, ...]) -> dict:
    node = schema
    for segment in path:
        node = node["items"] if isinstance(segment, int) else node["properties"][segment]
    return node


def test_the_replay_record_states_strict_identity_only_when_every_comparison_is_equal() -> None:
    record = _load_record()
    schema = _load_record_schema()
    assert _record_errors(record, schema) == []
    for label, path, value, keyword in _STRICT_IDENTITY_CASES:
        refused = _record_errors(_set_at(record, path, value), schema)
        assert refused != [], label
        loosened = copy.deepcopy(schema)
        del _schema_node_for(loosened, path)[keyword]
        assert _record_errors(_set_at(record, path, value), loosened) == [], label

    eleven = _set_at(record, ("output", "artifacts"), record["output"]["artifacts"][:11])
    assert _record_errors(eleven, schema) != []
    loosened = copy.deepcopy(schema)
    del _schema_node_for(loosened, ("output", "artifacts"))["minItems"]
    assert _record_errors(eleven, loosened) == []


def test_no_source_or_schema_changed_between_the_sealed_commit_and_the_measured_commit() -> None:
    record = _load_record()
    sealed_commit = record["output"]["injected_inputs"]["hayes_commit"]
    measured = record["measured_at_head"]
    root = sealed.REPO_ROOT
    assert demo1a_git_reader.is_ancestor(sealed_commit, measured, repository_root=root)
    diff = demo1a_git_reader.diff_tree_blobs(sealed_commit, measured, repository_root=root)
    assert governed_paths_changed(diff) == []

    control = {
        "src/hayes_verify/x.py": {},
        "schemas/y.json": {},
        "tests/fixtures/demo1b/z.json": {},
        "docs/other.md": {},
    }
    assert governed_paths_changed(control) == [
        "schemas/y.json",
        "src/hayes_verify/x.py",
        "tests/fixtures/demo1b/z.json",
    ]


def test_the_replay_record_is_digest_only() -> None:
    record = _load_record()
    assert record_string_problems(record) == []

    planted = {
        "free-text summary line": _set_at(record, ("pytest_summary_line",), "all went well"),
        "free-text artifact id": _set_at(
            record, ("output", "artifacts", 0, "artifact_id"), "a free text sentence"
        ),
        "url in a digest": _set_at(
            record, ("output", "sealed_package_sha256"), "https://example.invalid/some/path"
        ),
        "path that is not a repository file": _set_at(
            record, ("identity_rule", "ruling_record"), "docs/nonexistent-file.md"
        ),
    }
    for label, document in planted.items():
        problems = record_string_problems(document)
        assert problems != [], label
        assert all("free text" not in problem for problem in problems), label
        assert all("example.invalid" not in problem for problem in problems), label
