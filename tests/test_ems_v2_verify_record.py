"""EVER-01 (plan 59-03, D59-04): the committed check over the EVER-01 verify record.

It reads one committed `.planning` record, `59-EVER01-RECORD.md`, and rules on nothing: the record
holds the developer's three verify outputs verbatim (D59-01) and this file asserts what they say.
Rules V1-V9 live in the `RULES` table; each one has an in-memory load-bearing leg that arms it on
a named mutant of the record text, disarms it through `monkeypatch.context()` on the table, and
restores it.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_verify_record.py
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_PATH: Final[str] = (
    ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record"
    + "/59-EVER01-RECORD.md"
)
PIN: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
PASTE_SHA256: Final[str] = "8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5"
# The PowerShell prompt ends `> ` (its own space); the paste then carries 8 more spaces, so the
# command starts 9 spaces after `>` (measured on the committed record).
PROMPT: Final[str] = "(.venv) PS C:\\Users\\OMack\\ems> " + " " * 8
FENCE: Final[str] = "```"
PASTE_HEADING: Final[str] = "## The paste (verbatim)"

INTERPRETER: Final[str] = "python "
AUTHORITY_SCRIPT: Final[str] = (
    "scripts/publish_archive_assessment_applicability_authority_v2.py"
)
NOTICE_SCRIPT: Final[str] = "scripts/build_archive_assessment_demo3_w1_req_001_notice_2_0_3.py"
EMS_BRANCH: Final[str] = "feature/ems-aa3-archive-applicability-authority"
RECORD_COMMIT: Final[str] = "87a46d147413bd99e931c71a1ab165eb0903f014"

EXPECTED_COMMANDS: Final[tuple[str, ...]] = (
    INTERPRETER + AUTHORITY_SCRIPT + " --validate --at-pin",
    "git checkout " + RECORD_COMMIT,
    INTERPRETER + AUTHORITY_SCRIPT + " --validate",
    "git checkout " + EMS_BRANCH,
    INTERPRETER + NOTICE_SCRIPT + " --validate",
)

DISC_TERMINAL: Final[str] = (
    "- The paste came from the developer's own terminal in C:\\Users\\OMack\\ems, "
    "not through !, on 2026-11-20 (D59-01)."
)
DISC_TRANSCRIBED: Final[str] = (
    "- It reached this file through the conversation, so it was transcribed through model "
    "text. Nothing outside the paste can confirm the bytes (D59-01)."
)

RESULT_KEYS: Final[tuple[str, ...]] = (
    "step_a_validate_at_pin",
    "step_b_validate_at_87a46d1",
    "step_c_notice_check",
)


def _section_values(lines: list[str], heading: str, prefix: str) -> dict[str, str]:
    """`key: value` lines starting with `prefix` inside the `## ` section named `heading`."""
    values: dict[str, str] = {}
    inside = False
    for line in lines:
        if line.startswith("## "):
            inside = line == heading
            continue
        if inside and line.startswith(prefix) and ": " in line:
            key, _, value = line.partition(": ")
            values[key] = value
    return values


def parse_record(text: str) -> dict[str, object]:
    """Split the record into its parts. Never raises; a missing part comes back empty."""
    lines = text.split("\n")
    heading_index = lines.index(PASTE_HEADING) if PASTE_HEADING in lines else len(lines)
    fence_indexes = [i for i, line in enumerate(lines) if line == FENCE]
    fenced: set[int] = set()
    fences: list[str] = []
    for start, end in zip(fence_indexes[0::2], fence_indexes[1::2], strict=False):
        fenced.update(range(start, end + 1))
        if start > heading_index:
            fences.append("".join(line + "\n" for line in lines[start + 1 : end]))
    outside_lines = [line for i, line in enumerate(lines) if i not in fenced]
    paste = fences[0] if len(fences) == 1 else ""
    blocks: list[tuple[str, list[str]]] = []
    paste_lines = paste.split("\n")
    if paste_lines and paste_lines[-1] == "":
        paste_lines = paste_lines[:-1]
    for line in paste_lines:
        if line.startswith(PROMPT):
            blocks.append((line[len(PROMPT) :], []))
        elif blocks:
            blocks[-1][1].append(line)
    return {
        "outside": "\n".join(outside_lines),
        "outside_lines": outside_lines,
        "fences": fences,
        "paste": paste,
        "blocks": blocks,
        "results": _section_values(outside_lines, "## Results", "step_"),
        "figures": _section_values(outside_lines, "## Figures", "paste_"),
    }


def _block(parsed: dict[str, object], index: int) -> tuple[str, list[str]]:
    blocks = parsed["blocks"]
    assert isinstance(blocks, list)
    if index < len(blocks):
        command, output = blocks[index]
        return command, list(output)
    return "", []


def _dict(parsed: dict[str, object], key: str) -> dict[str, str]:
    value = parsed[key]
    assert isinstance(value, dict)
    return value


def _rule_v1(parsed: dict[str, object]) -> list[str]:
    fences = parsed["fences"]
    assert isinstance(fences, list)
    if len(fences) != 1:
        return [f"V1: expected exactly one fenced paste, found {len(fences)}"]
    body = str(fences[0]).encode("utf-8")
    figures = _dict(parsed, "figures")
    problems: list[str] = []
    digest = hashlib.sha256(body).hexdigest()
    if digest != PASTE_SHA256:
        problems.append(f"V1: paste sha256 {digest} is not the pinned {PASTE_SHA256}")
    if digest != figures.get("paste_sha256"):
        problems.append("V1: paste sha256 differs from the paste_sha256 figure")
    if str(len(body)) != figures.get("paste_bytes"):
        problems.append(f"V1: paste is {len(body)} bytes, not the paste_bytes figure")
    return problems


def _rule_v2(parsed: dict[str, object]) -> list[str]:
    blocks = parsed["blocks"]
    assert isinstance(blocks, list)
    commands = tuple(command for command, _ in blocks)
    if commands != EXPECTED_COMMANDS:
        return [f"V2: the paste's commands {commands!r} are not the five expected, in order"]
    return []


def _rule_v3(parsed: dict[str, object]) -> list[str]:
    _, output = _block(parsed, 0)
    if len(output) != 1:
        return [f"V3: --validate --at-pin printed {len(output)} lines, not one JSON line"]
    try:
        payload = json.loads(output[0])
    except ValueError:
        return ["V3: --validate --at-pin output is not JSON"]
    if not isinstance(payload, dict):
        return ["V3: --validate --at-pin output is not a JSON object"]
    problems: list[str] = []
    if payload.get("status") != "PASS":
        problems.append("V3: --validate --at-pin status is not PASS")
    if payload.get("mode") != "AT_PIN":
        problems.append("V3: --validate --at-pin mode is not AT_PIN")
    deferred = payload.get("deferred")
    if not (
        isinstance(deferred, list)
        and len(deferred) == 1
        and isinstance(deferred[0], str)
        and deferred[0].startswith("PUBLICATION_RECORD_BINDING")
    ):
        problems.append("V3: deferred is not exactly one PUBLICATION_RECORD_BINDING item")
    return problems


def _rule_v4(parsed: dict[str, object]) -> list[str]:
    _, output = _block(parsed, 1)
    problems: list[str] = []
    if not (output and output[0].startswith("Previous HEAD position was 1544dc1 ")):
        problems.append("V4: --validate --at-pin did not run with HEAD at 1544dc1")
    if not PIN.startswith("1544dc1"):
        problems.append("V4: the pin does not abbreviate to 1544dc1")
    return problems


def _rule_v5(parsed: dict[str, object]) -> list[str]:
    command, output = _block(parsed, 1)
    _, validate_output = _block(parsed, 2)
    problems: list[str] = []
    if not any(line.startswith("HEAD is now at 87a46d1") for line in output):
        problems.append("V5: HEAD did not move to 87a46d1")
    if RECORD_COMMIT not in command:
        problems.append(f"V5: the checkout does not name {RECORD_COMMIT}")
    if validate_output != ["PASS"]:
        problems.append(f"V5: plain --validate printed {validate_output!r}, not ['PASS']")
    return problems


def _rule_v6(parsed: dict[str, object]) -> list[str]:
    _, output = _block(parsed, 3)
    _, notice_output = _block(parsed, 4)
    switched = (
        f"Switched to a new branch '{EMS_BRANCH}'",
        f"Switched to branch '{EMS_BRANCH}'",
    )
    problems: list[str] = []
    if not any(line in switched for line in output):
        problems.append(f"V6: the notice check did not run on {EMS_BRANCH}")
    if notice_output != ["PASS"]:
        problems.append(f"V6: the notice check printed {notice_output!r}, not ['PASS']")
    return problems


def _rule_v7(parsed: dict[str, object]) -> list[str]:
    outside_lines = parsed["outside_lines"]
    assert isinstance(outside_lines, list)
    if "pin: " + PIN not in outside_lines:
        return [f"V7: the record does not name the full pin {PIN}"]
    return []


def _rule_v8(parsed: dict[str, object]) -> list[str]:
    outside_lines = parsed["outside_lines"]
    assert isinstance(outside_lines, list)
    problems: list[str] = []
    if DISC_TERMINAL not in outside_lines:
        problems.append("V8: the own-terminal disclosure (D59-01) is missing")
    if DISC_TRANSCRIBED not in outside_lines:
        problems.append("V8: the transcribed-through-model-text disclosure (D59-01) is missing")
    return problems


def _rule_v9(parsed: dict[str, object]) -> list[str]:
    results = _dict(parsed, "results")
    return [
        f"V9: {key} is {results.get(key)!r}, not 'PASS'"
        for key in RESULT_KEYS
        if results.get(key) != "PASS"
    ]


Rule = Callable[[dict[str, object]], list[str]]

RULES: dict[str, Rule] = {
    "V1": _rule_v1,
    "V2": _rule_v2,
    "V3": _rule_v3,
    "V4": _rule_v4,
    "V5": _rule_v5,
    "V6": _rule_v6,
    "V7": _rule_v7,
    "V8": _rule_v8,
    "V9": _rule_v9,
}


def verify_record_problems(text: str) -> list[str]:
    """Parse once and run every rule in `RULES` order; no rule masks another."""
    parsed = parse_record(text)
    problems: list[str] = []
    for rule in list(RULES.values()):
        problems.extend(rule(parsed))
    return problems


def _record_text() -> str:
    return (REPO_ROOT / RECORD_PATH).read_bytes().decode("utf-8")


def _has_tag(problems: list[str], tag: str) -> bool:
    return any(problem.startswith(tag) for problem in problems)


def test_the_record_has_no_problems() -> None:
    assert verify_record_problems(_record_text()) == []


def test_the_record_on_disk_is_the_committed_blob() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, RECORD_PATH, repository_root=REPO_ROOT)
    assert blob is not None
    disk = (REPO_ROOT / RECORD_PATH).read_bytes()
    assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == disk


def test_the_rules_table_is_exactly_v1_to_v9() -> None:
    assert list(RULES) == [f"V{n}" for n in range(1, 10)]


def _assert_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, old: str, new: str
) -> None:
    text = _record_text()
    assert not _has_tag(verify_record_problems(text), tag)
    mutant = text.replace(old, new, 1)
    assert mutant != text
    assert _has_tag(verify_record_problems(mutant), tag)
    with monkeypatch.context() as patch:
        patch.setitem(RULES, tag, lambda parsed: [])
        assert not _has_tag(verify_record_problems(mutant), tag)
    assert _has_tag(verify_record_problems(mutant), tag)


def test_the_paste_sha256_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "V1", "feat(13-03)", "feat(13-04)")


def test_the_command_order_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = PROMPT + "git checkout " + EMS_BRANCH + "\n"
    new = PROMPT + "git checkout " + EMS_BRANCH + "-x\n"
    _assert_load_bearing(monkeypatch, "V2", old, new)


def test_the_validate_at_pin_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "V3", '"mode": "AT_PIN"', '"mode": "AT_HEAD"')


def test_the_head_at_pin_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "V4", "was 1544dc1 feat(13-02)", "was 1544dc2 feat(13-02)")


def test_the_validate_at_87a46d1_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = AUTHORITY_SCRIPT + " --validate\nPASS\n"
    new = AUTHORITY_SCRIPT + " --validate\nFAIL\n"
    _assert_load_bearing(monkeypatch, "V5", old, new)


def test_the_notice_check_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = NOTICE_SCRIPT + " --validate\nPASS\n"
    new = NOTICE_SCRIPT + " --validate\nFAIL\n"
    _assert_load_bearing(monkeypatch, "V6", old, new)


def test_the_full_pin_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "V7", "pin: " + PIN, "pin: " + PIN[:-1] + "e")


def test_the_disclosures_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "V8", "not through !", "through !")


def test_the_results_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = "step_c_notice_check: PASS"
    _assert_load_bearing(monkeypatch, "V9", old, "step_c_notice_check: NOT PASS")
