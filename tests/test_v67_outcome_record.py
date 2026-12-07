"""D74-08 / RREC-02: the v6.7 outcome record cites the committed consumption record.

The record's name reaches this module only through the store's constant. The committed-tree
legs run anywhere; the sealed-package leg runs only where the developer's local store root
exists, and skips with a stated reason elsewhere (D74-01, D74-08).
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import riskmvp_fetch as fetch
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_RELATIVE: Final[str] = ".planning/" + store.V67_CONSUMPTION_RECORD_NAME
PHASE_DIRECTORY: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "74-the-one-run-records-developer-run-consumption-and-outcome"
)
OUTCOME_PATH: Final[Path] = PHASE_DIRECTORY / "74-OUTCOME.md"

EXPECTED_RECORD_KIND: Final[str] = "V67_RISKMVP_CONSUMPTION"
EXPECTED_AUTHORIZATION_ID: Final[str] = "RSA-V67-RISKMVP-42AA362C"
EXPECTED_COMMIT_SHA: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
NO_EXIT_STATUS: Final[str] = "none (process ended without status)"
NOT_PROMOTED_SENTENCE: Final[str] = (
    "The package is not promoted: it stays under the developer's local store root outside "
    "this repository, and nothing under evidence/ or generated/ was written by the run."
)

_SHA_OR_NONE: Final[str] = r"([0-9a-f]{64}|none)"
# label -> (line prefix, strict line pattern); every cited line must occur exactly once.
CITED_LINES: Final[dict[str, tuple[str, str]]] = {
    "run_id": ("**Run id:** ", r"^\*\*Run id:\*\* `([^`\s]+)`$"),
    "package": ("**Sealed package:** ", r"^\*\*Sealed package:\*\* `([^`]+)`$"),
    "package_sha256": (
        "**Sealed package sha256:** ",
        r"^\*\*Sealed package sha256:\*\* `" + _SHA_OR_NONE + r"`$",
    ),
    "terminal": ("**Terminal record:** ", r"^\*\*Terminal record:\*\* `([^`]+)`$"),
    "terminal_sha256": (
        "**Terminal record sha256:** ",
        r"^\*\*Terminal record sha256:\*\* `" + _SHA_OR_NONE + r"`$",
    ),
    "terminal_state": ("**Terminal state:** ", r"^\*\*Terminal state:\*\* `([^`]+)`$"),
    "exit_code": (
        "**Exit code:** ",
        r"^\*\*Exit code:\*\* `(-?\d+|none \(process ended without status\))`$",
    ),
    "record": ("**Consumption record:** ", r"^\*\*Consumption record:\*\* `([^`]+)`$"),
    "record_sha256": (
        "**Consumption record sha256:** ",
        r"^\*\*Consumption record sha256:\*\* `([0-9a-f]{64})`$",
    ),
    "promoted": ("**Promoted:** ", r"^\*\*Promoted:\*\* (no)$"),
}


def _cited_values(outcome_text: str) -> tuple[dict[str, str], list[str]]:
    """Each cited value by label, and one problem per line not present exactly once."""
    values: dict[str, str] = {}
    problems: list[str] = []
    lines = outcome_text.splitlines()
    for label, (prefix, pattern) in CITED_LINES.items():
        prefixed = sum(1 for line in lines if line.startswith(prefix))
        matches = re.findall(pattern, outcome_text, flags=re.MULTILINE)
        if prefixed != 1 or len(matches) != 1:
            problems.append(
                f"{label}: {prefixed} line(s) start with {prefix.strip()!r}, "
                f"{len(matches)} match the cited form; exactly one of each is required"
            )
            continue
        values[label] = matches[0]
    return values, problems


def outcome_problems(outcome_text: str, record_bytes: bytes, record_relative: str) -> list[str]:
    """Pure: one problem string per way the outcome text fails to cite the record."""
    values, problems = _cited_values(outcome_text)
    try:
        record = json.loads(record_bytes)
    except ValueError as exc:
        return [*problems, f"the consumption record is not JSON: {exc}"]
    if not isinstance(record, dict):
        return [*problems, "the consumption record is not a JSON object"]
    if "record" in values and values["record"] != record_relative:
        problems.append(f"cited record path {values['record']!r} is not {record_relative!r}")
    digest = hashlib.sha256(record_bytes).hexdigest()
    if "record_sha256" in values and values["record_sha256"] != digest:
        problems.append(f"cited record sha256 {values['record_sha256']} is not {digest}")
    run_id = record.get("run_id")
    if "run_id" in values and values["run_id"] != run_id:
        problems.append(f"cited run id {values['run_id']!r} is not the record's {run_id!r}")
    for label, name in (("package", "package.json"), ("terminal", "terminal.json")):
        if label in values and values[label] != f"C:/temp/v67-run/store/runs/{run_id}/{name}":
            problems.append(f"cited {label} path {values[label]!r} is not the record's run")
    expected_fields = (
        ("record_kind", EXPECTED_RECORD_KIND),
        ("authorization_id", EXPECTED_AUTHORIZATION_ID),
        ("commit_sha", EXPECTED_COMMIT_SHA),
    )
    for field, expected in expected_fields:
        if record.get(field) != expected:
            problems.append(f"record {field} {record.get(field)!r} is not {expected!r}")
    if NOT_PROMOTED_SENTENCE not in " ".join(outcome_text.split()):
        problems.append("the not-promoted sentence is absent")
    return problems


def _record_bytes() -> bytes:
    return (REPO_ROOT / RECORD_RELATIVE).read_bytes()


def _head_blob(relative: str) -> bytes:
    return subprocess.run(
        ["git", "cat-file", "blob", "HEAD:" + relative],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    ).stdout


def _sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_the_outcome_record_cites_the_committed_consumption_record() -> None:
    record_bytes = _record_bytes()
    assert record_bytes == _head_blob(RECORD_RELATIVE), (
        "the working record is not the committed one"
    )
    outcome_text = OUTCOME_PATH.read_text(encoding="utf-8")
    assert outcome_problems(outcome_text, record_bytes, RECORD_RELATIVE) == []

    found = sorted(
        path.relative_to(REPO_ROOT).as_posix()
        for path in (REPO_ROOT / ".planning").rglob(store.V67_CONSUMPTION_RECORD_NAME)
    )
    assert found == [RECORD_RELATIVE]
    assert store.v67_consumption_record_exists(repository_root=REPO_ROOT) is True

    fetch_refusal = fetch._consumption_problem()
    assert fetch_refusal is not None, "the fetch would start a new run"
    run_refusal = entry._v67_start_refusal(REPO_ROOT)
    if store.v67_close_marker_exists(repository_root=REPO_ROOT):
        assert fetch_refusal[0] == fetch.FETCH_AUTHORIZATION_EXPIRED
        assert run_refusal == entry.SVC_AUTHORIZATION_EXPIRED
    else:
        assert fetch_refusal[0] == fetch.FETCH_CONSUMPTION_RECORD_EXISTS
        assert run_refusal == entry.SVC_CONSUMPTION_RECORD_EXISTS


def test_the_outcome_check_is_load_bearing() -> None:
    record_bytes = _record_bytes()
    outcome_text = OUTCOME_PATH.read_text(encoding="utf-8")
    assert outcome_problems(outcome_text, record_bytes, RECORD_RELATIVE) == []
    values, _ = _cited_values(outcome_text)

    digest = values["record_sha256"]
    changed_digit = "0" if digest[0] != "0" else "1"
    digest_line = f"**Consumption record sha256:** `{digest}`"
    assert outcome_text.count(digest_line) == 1
    wrong_digest = outcome_text.replace(
        digest_line, f"**Consumption record sha256:** `{changed_digit}{digest[1:]}`"
    )

    promoted_lines = [
        line for line in outcome_text.splitlines(keepends=True) if line.startswith("**Promoted:**")
    ]
    assert len(promoted_lines) == 1
    without_promoted = outcome_text.replace(promoted_lines[0], "")

    run_id = values["run_id"]
    other_run_id = run_id[:-1] + ("0" if run_id[-1] != "0" else "1")
    run_id_line = f"**Run id:** `{run_id}`"
    assert outcome_text.count(run_id_line) == 1
    wrong_run_id = outcome_text.replace(run_id_line, f"**Run id:** `{other_run_id}`")

    for mutated in (wrong_digest, without_promoted, wrong_run_id):
        assert mutated != outcome_text
        assert outcome_problems(mutated, record_bytes, RECORD_RELATIVE) != []


def test_the_sealed_package_matches_the_outcome_record_where_the_store_exists() -> None:
    outcome_text = OUTCOME_PATH.read_text(encoding="utf-8")
    values, problems = _cited_values(outcome_text)
    assert problems == []
    package = Path(values["package"])
    store_root = package.parents[2]
    if not store_root.is_dir():
        pytest.skip(
            f"the local store root {store_root} is absent; it lives outside the repository (D74-08)"
        )
    terminal = Path(values["terminal"])
    if values["package_sha256"] == "none":
        assert not package.exists(), "a package.json exists but the outcome cites none"
    else:
        assert _sha256_of(package) == values["package_sha256"]
    if values["terminal_sha256"] == "none":
        assert not terminal.exists(), "a terminal.json exists but the outcome cites none"
    else:
        assert _sha256_of(terminal) == values["terminal_sha256"]
    record = json.loads(_record_bytes())
    assert _sha256_of(package.parent / "manifest.json") == record["manifest_sha256"]
