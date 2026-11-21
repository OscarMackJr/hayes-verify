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
import re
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
# 59-08 (WR59R2-05): every non-blank line of ## Figures and ## Results is exactly `key: value`.
FIGURE_KEYS: Final[tuple[str, ...]] = ("paste_bytes", "paste_sha256", "paste_lines")
RECORD_KEY_LINE: Final[re.Pattern[str]] = re.compile(r"([a-z0-9_]+): (.*)")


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


def _section_lists(lines: list[str], heading: str, prefix: str) -> dict[str, list[str]]:
    """Every value of every `key: value` line starting with `prefix`, across every `heading`
    section, in order (WR59-09: a repeated key or section is kept, never overwritten)."""
    values: dict[str, list[str]] = {}
    inside = False
    for line in lines:
        if line.startswith("## "):
            inside = line == heading
            continue
        if inside and line.startswith(prefix) and ": " in line:
            key, _, value = line.partition(": ")
            values.setdefault(key, []).append(value)
    return values


def _section_body(lines: list[str], heading: str) -> list[str]:
    """The non-blank lines inside every `## ` section whose heading line is exactly `heading`."""
    body: list[str] = []
    inside = False
    for line in lines:
        if line.startswith("## "):
            inside = line == heading
            continue
        if inside and line.strip():
            body.append(line)
    return body


# Sub-rule gating (59-07, WR59-07): every sub-check runs only while its sub-rule id is not set in
# OFF; the load-bearing cases below disarm one id at a time through monkeypatch.
OFF: dict[str, bool] = {}


def _on(sid: str) -> bool:
    return not OFF.get(sid, False)


# 59-08 (WR59R2-05): the second gate spelling, covered by its own test over SUB_RULES_R2.
def _on_r2(sid: str) -> bool:
    return not OFF.get(sid, False)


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
        "results_all": _section_lists(outside_lines, "## Results", "step_"),
        "figures_all": _section_lists(outside_lines, "## Figures", "paste_"),
        "results_headings": sum(1 for line in outside_lines if line == "## Results"),
        "figures_headings": sum(1 for line in outside_lines if line == "## Figures"),
        "results_body": _section_body(outside_lines, "## Results"),
        "figures_body": _section_body(outside_lines, "## Figures"),
        "results_heading_variants": sum(
            1 for line in outside_lines if line.strip() == "## Results" and line != "## Results"
        ),
        "figures_heading_variants": sum(
            1 for line in outside_lines if line.strip() == "## Figures" and line != "## Figures"
        ),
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


def _lists(parsed: dict[str, object], key: str) -> dict[str, list[str]]:
    value = parsed[key]
    assert isinstance(value, dict)
    return value


def _count(parsed: dict[str, object], key: str) -> int:
    value = parsed[key]
    assert isinstance(value, int)
    return value


def _rule_v1(parsed: dict[str, object]) -> list[str]:
    fences = parsed["fences"]
    assert isinstance(fences, list)
    if len(fences) != 1:
        message = f"V1: expected exactly one fenced paste, found {len(fences)}"
        return [message] if _on("V1.count") else []
    body = str(fences[0]).encode("utf-8")
    figures = _dict(parsed, "figures")
    problems: list[str] = []
    digest = hashlib.sha256(body).hexdigest()
    if digest != PASTE_SHA256 and _on("V1.pinned"):
        problems.append(f"V1: paste sha256 {digest} is not the pinned {PASTE_SHA256}")
    if digest != figures.get("paste_sha256") and _on("V1.figure_sha"):
        problems.append("V1: paste sha256 differs from the paste_sha256 figure")
    if str(len(body)) != figures.get("paste_bytes") and _on("V1.bytes"):
        problems.append(f"V1: paste is {len(body)} bytes, not the paste_bytes figure")
    headings = _count(parsed, "figures_headings")
    if headings != 1 and _on("V1.headings"):
        problems.append(f"V1: the record has {headings} '## Figures' headings, not one")
    for key, found in _lists(parsed, "figures_all").items():
        if len(found) > 1 and _on("V1.duplicate"):
            problems.append(f"V1: '{key}' appears {len(found)} times in ## Figures")
    figures_body = parsed["figures_body"]
    assert isinstance(figures_body, list)
    for line in figures_body:
        match = RECORD_KEY_LINE.fullmatch(line)
        if not (match and match.group(1) in FIGURE_KEYS) and _on_r2("V1.lines"):
            problems.append(
                f"V1: line {line!r} in ## Figures is not a '<key>: <value>' line for a figure key"
            )
    variants = _count(parsed, "figures_heading_variants")
    if variants and _on_r2("V1.heading_variant"):
        problems.append(f"V1: {variants} line(s) read '## Figures' only once stripped")
    return problems


def _rule_v2(parsed: dict[str, object]) -> list[str]:
    blocks = parsed["blocks"]
    assert isinstance(blocks, list)
    commands = tuple(command for command, _ in blocks)
    if commands != EXPECTED_COMMANDS:
        return [
            f"V2: the paste's commands {commands!r} are not the five expected, in order"
        ] if _on("V2.commands") else []
    return []


def _rule_v3(parsed: dict[str, object]) -> list[str]:
    _, output = _block(parsed, 0)
    if len(output) != 1:
        return [
            f"V3: --validate --at-pin printed {len(output)} lines, not one JSON line"
        ] if _on("V3.lines") else []
    try:
        payload = json.loads(output[0])
    except ValueError:
        return ["V3: --validate --at-pin output is not JSON"] if _on("V3.json") else []
    if not isinstance(payload, dict):
        message = "V3: --validate --at-pin output is not a JSON object"
        return [message] if _on("V3.object") else []
    problems: list[str] = []
    if payload.get("status") != "PASS" and _on("V3.status"):
        problems.append("V3: --validate --at-pin status is not PASS")
    if payload.get("mode") != "AT_PIN" and _on("V3.mode"):
        problems.append("V3: --validate --at-pin mode is not AT_PIN")
    deferred = payload.get("deferred")
    if not (
        isinstance(deferred, list)
        and len(deferred) == 1
        and isinstance(deferred[0], str)
        and deferred[0].startswith("PUBLICATION_RECORD_BINDING")
    ) and _on("V3.deferred"):
        problems.append("V3: deferred is not exactly one PUBLICATION_RECORD_BINDING item")
    return problems


def _rule_v4(parsed: dict[str, object]) -> list[str]:
    _, output = _block(parsed, 1)
    problems: list[str] = []
    at_pin = output and output[0].startswith("Previous HEAD position was 1544dc1 ")
    if not at_pin and _on("V4.head"):
        problems.append("V4: --validate --at-pin did not run with HEAD at 1544dc1")
    if not PIN.startswith("1544dc1") and _on("V4.abbrev"):
        problems.append("V4: the pin does not abbreviate to 1544dc1")
    return problems


def _rule_v5(parsed: dict[str, object]) -> list[str]:
    command, output = _block(parsed, 1)
    _, validate_output = _block(parsed, 2)
    problems: list[str] = []
    moved = any(line.startswith("HEAD is now at 87a46d1") for line in output)
    if not moved and _on("V5.head"):
        problems.append("V5: HEAD did not move to 87a46d1")
    if RECORD_COMMIT not in command and _on("V5.commit"):
        problems.append(f"V5: the checkout does not name {RECORD_COMMIT}")
    if validate_output != ["PASS"] and _on("V5.validate"):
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
    if not any(line in switched for line in output) and _on("V6.branch"):
        problems.append(f"V6: the notice check did not run on {EMS_BRANCH}")
    if notice_output != ["PASS"] and _on("V6.notice"):
        problems.append(f"V6: the notice check printed {notice_output!r}, not ['PASS']")
    return problems


def _rule_v7(parsed: dict[str, object]) -> list[str]:
    outside_lines = parsed["outside_lines"]
    assert isinstance(outside_lines, list)
    if "pin: " + PIN not in outside_lines:
        return [f"V7: the record does not name the full pin {PIN}"] if _on("V7.pin") else []
    pins = sum(1 for line in outside_lines if str(line).strip().startswith("pin:"))
    if pins != 1 and _on_r2("V7.unique"):
        return [f"V7: the record has {pins} 'pin:' lines, not one"]
    return []


def _rule_v8(parsed: dict[str, object]) -> list[str]:
    outside_lines = parsed["outside_lines"]
    assert isinstance(outside_lines, list)
    problems: list[str] = []
    if DISC_TERMINAL not in outside_lines and _on("V8.terminal"):
        problems.append("V8: the own-terminal disclosure (D59-01) is missing")
    if DISC_TRANSCRIBED not in outside_lines and _on("V8.transcribed"):
        problems.append("V8: the transcribed-through-model-text disclosure (D59-01) is missing")
    return problems


def _rule_v9(parsed: dict[str, object]) -> list[str]:
    results = _dict(parsed, "results")
    problems = [
        f"V9: {key} is {results.get(key)!r}, not 'PASS'"
        for key in RESULT_KEYS
        if results.get(key) != "PASS" and _on("V9.results")
    ]
    headings = _count(parsed, "results_headings")
    if headings != 1 and _on("V9.headings"):
        problems.append(f"V9: the record has {headings} '## Results' headings, not one")
    for key, found in _lists(parsed, "results_all").items():
        if len(found) > 1 and _on("V9.duplicate"):
            problems.append(f"V9: '{key}' appears {len(found)} times in ## Results")
    results_body = parsed["results_body"]
    assert isinstance(results_body, list)
    for line in results_body:
        match = RECORD_KEY_LINE.fullmatch(line)
        if not (match and match.group(1) in RESULT_KEYS) and _on_r2("V9.lines"):
            problems.append(
                f"V9: line {line!r} in ## Results is not a '<key>: <value>' line for a result key"
            )
    variants = _count(parsed, "results_heading_variants")
    if variants and _on_r2("V9.heading_variant"):
        problems.append(f"V9: {variants} line(s) read '## Results' only once stripped")
    return problems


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


# 59-07 (R59E-01, WR59-07, WR59-09): one load-bearing case per sub-rule. Each case arms exactly
# one problem string of its rule, loses it when only its sub-rule id is disarmed in OFF, and has
# it again once restored.

SUB_RULES: Final[tuple[str, ...]] = (
    "V1.count",
    "V1.pinned",
    "V1.figure_sha",
    "V1.bytes",
    "V1.headings",
    "V1.duplicate",
    "V2.commands",
    "V3.lines",
    "V3.json",
    "V3.object",
    "V3.status",
    "V3.mode",
    "V3.deferred",
    "V4.head",
    "V4.abbrev",
    "V5.head",
    "V5.commit",
    "V5.validate",
    "V6.branch",
    "V6.notice",
    "V7.pin",
    "V8.terminal",
    "V8.transcribed",
    "V9.results",
    "V9.headings",
    "V9.duplicate",
)
UNMUTATED: Final[dict[str, str]] = {
    "V4.abbrev": "IN59-02: a tautology over two constants; stays information",
}


def _swap(text: str, old: str, new: str) -> str:
    """Replace the first occurrence of `old`; the text must change."""
    mutant = text.replace(old, new, 1)
    assert mutant != text, old
    return mutant


def _flip_last(value: str) -> str:
    return value[:-1] + ("0" if value[-1] != "0" else "1")


def _pinned_mutant(text: str) -> str:
    """`feat(13-03)` -> `feat(13-04)` in the paste, with the figure set to the mutant's sha256."""
    mutant = _swap(text, "feat(13-03)", "feat(13-04)")
    fences = parse_record(mutant)["fences"]
    assert isinstance(fences, list) and len(fences) == 1
    digest = hashlib.sha256(str(fences[0]).encode("utf-8")).hexdigest()
    return _swap(mutant, "paste_sha256: " + PASTE_SHA256, "paste_sha256: " + digest)


def _pinned_mutant_digest() -> str:
    fences = parse_record(_pinned_mutant(_record_text()))["fences"]
    assert isinstance(fences, list) and len(fences) == 1
    return hashlib.sha256(str(fences[0]).encode("utf-8")).hexdigest()


V2_MUTANT_COMMANDS: Final[tuple[str, ...]] = (
    EXPECTED_COMMANDS[:3] + ("git checkout " + EMS_BRANCH + "-x",) + EXPECTED_COMMANDS[4:]
)

SubCase = tuple[str, str, Callable[[str], str], str]

VERIFY_SUB_CASES: Final[list[SubCase]] = [
    (
        "V1.count",
        "V1.count",
        lambda t: _swap(
            t, FENCE + "\n(.venv)", PASTE_HEADING + "\n\n```\nx\n```\n\n" + FENCE + "\n(.venv)"
        ),
        "V1: expected exactly one fenced paste, found 2",
    ),
    (
        "V1.pinned",
        "V1.pinned",
        _pinned_mutant,
        f"V1: paste sha256 {_pinned_mutant_digest()} is not the pinned {PASTE_SHA256}",
    ),
    (
        "V1.figure_sha",
        "V1.figure_sha",
        lambda t: _swap(
            t, "paste_sha256: " + PASTE_SHA256, "paste_sha256: " + _flip_last(PASTE_SHA256)
        ),
        "V1: paste sha256 differs from the paste_sha256 figure",
    ),
    (
        "V1.bytes",
        "V1.bytes",
        lambda t: _swap(t, "paste_bytes: 1264", "paste_bytes: 1265"),
        "V1: paste is 1264 bytes, not the paste_bytes figure",
    ),
    (
        "V1.duplicate",
        "V1.duplicate",
        lambda t: _swap(t, "paste_bytes: 1264\n", "paste_bytes: 1264\npaste_bytes: 1264\n"),
        "V1: 'paste_bytes' appears 2 times in ## Figures",
    ),
    (
        "V1.headings",
        "V1.headings",
        lambda t: _swap(t, "## Results\n", "## Figures\n\n## Results\n"),
        "V1: the record has 2 '## Figures' headings, not one",
    ),
    (
        "V2.commands",
        "V2.commands",
        lambda t: _swap(
            t,
            PROMPT + "git checkout " + EMS_BRANCH + "\n",
            PROMPT + "git checkout " + EMS_BRANCH + "-x\n",
        ),
        f"V2: the paste's commands {V2_MUTANT_COMMANDS!r} are not the five expected, in order",
    ),
    (
        "V3.lines",
        "V3.lines",
        lambda t: _swap(t, 'it"]}\n', 'it"]}\nextra\n'),
        "V3: --validate --at-pin printed 2 lines, not one JSON line",
    ),
    (
        "V3.json",
        "V3.json",
        lambda t: _swap(t, '"PASS", "mode"', '"PASS" "mode"'),
        "V3: --validate --at-pin output is not JSON",
    ),
    (
        "V3.object",
        "V3.object",
        lambda t: _swap(
            _swap(t, '{"status": "PASS"', '[{"status": "PASS"'), 'it"]}\n', 'it"]}]\n'
        ),
        "V3: --validate --at-pin output is not a JSON object",
    ),
    (
        "V3.status",
        "V3.status",
        lambda t: _swap(t, '"status": "PASS"', '"status": "FAIL"'),
        "V3: --validate --at-pin status is not PASS",
    ),
    (
        "V3.mode",
        "V3.mode",
        lambda t: _swap(t, '"mode": "AT_PIN"', '"mode": "AT_HEAD"'),
        "V3: --validate --at-pin mode is not AT_PIN",
    ),
    (
        "V3.deferred",
        "V3.deferred",
        lambda t: _swap(t, '["PUBLICATION_RECORD_BINDING', '["OTHER_BINDING'),
        "V3: deferred is not exactly one PUBLICATION_RECORD_BINDING item",
    ),
    (
        "V4.head",
        "V4.head",
        lambda t: _swap(t, "was 1544dc1 feat(13-02)", "was 1544dc2 feat(13-02)"),
        "V4: --validate --at-pin did not run with HEAD at 1544dc1",
    ),
    (
        "V5.head",
        "V5.head",
        lambda t: _swap(t, "HEAD is now at 87a46d1", "HEAD is now at 87a46d2"),
        "V5: HEAD did not move to 87a46d1",
    ),
    (
        "V5.commit",
        "V5.commit",
        lambda t: _swap(
            t, "git checkout " + RECORD_COMMIT, "git checkout " + _flip_last(RECORD_COMMIT)
        ),
        f"V5: the checkout does not name {RECORD_COMMIT}",
    ),
    (
        "V5.validate",
        "V5.validate",
        lambda t: _swap(
            t, AUTHORITY_SCRIPT + " --validate\nPASS\n", AUTHORITY_SCRIPT + " --validate\nFAIL\n"
        ),
        "V5: plain --validate printed ['FAIL'], not ['PASS']",
    ),
    (
        "V6.branch",
        "V6.branch",
        lambda t: _swap(
            t,
            f"Switched to a new branch '{EMS_BRANCH}'",
            "Switched to a new branch 'feature/other'",
        ),
        f"V6: the notice check did not run on {EMS_BRANCH}",
    ),
    (
        "V6.notice",
        "V6.notice",
        lambda t: _swap(
            t, NOTICE_SCRIPT + " --validate\nPASS\n", NOTICE_SCRIPT + " --validate\nFAIL\n"
        ),
        "V6: the notice check printed ['FAIL'], not ['PASS']",
    ),
    (
        "V7.pin",
        "V7.pin",
        lambda t: _swap(t, "pin: " + PIN, "pin: " + PIN[:-1] + "e"),
        f"V7: the record does not name the full pin {PIN}",
    ),
    (
        "V8.terminal",
        "V8.terminal",
        lambda t: _swap(t, "not through !", "through !"),
        "V8: the own-terminal disclosure (D59-01) is missing",
    ),
    (
        "V8.transcribed",
        "V8.transcribed",
        lambda t: _swap(t, "so it was transcribed through model text", "so it was copied"),
        "V8: the transcribed-through-model-text disclosure (D59-01) is missing",
    ),
    (
        "V9.results.step_a",
        "V9.results",
        lambda t: _swap(t, "step_a_validate_at_pin: PASS", "step_a_validate_at_pin: FAIL"),
        "V9: step_a_validate_at_pin is 'FAIL', not 'PASS'",
    ),
    (
        "V9.results.step_b",
        "V9.results",
        lambda t: _swap(
            t, "step_b_validate_at_87a46d1: PASS", "step_b_validate_at_87a46d1: FAIL"
        ),
        "V9: step_b_validate_at_87a46d1 is 'FAIL', not 'PASS'",
    ),
    (
        "V9.results.step_c",
        "V9.results",
        lambda t: _swap(t, "step_c_notice_check: PASS", "step_c_notice_check: NOT PASS"),
        "V9: step_c_notice_check is 'NOT PASS', not 'PASS'",
    ),
    (
        "V9.duplicate",
        "V9.duplicate",
        lambda t: _swap(
            t,
            "step_c_notice_check: PASS",
            "step_c_notice_check: FAIL\nstep_c_notice_check: PASS",
        ),
        "V9: 'step_c_notice_check' appears 2 times in ## Results",
    ),
    (
        "V9.headings",
        "V9.headings",
        lambda t: _swap(t, PASTE_HEADING, "## Results\n\n" + PASTE_HEADING),
        "V9: the record has 2 '## Results' headings, not one",
    ),
]


def _assert_sub_load_bearing(monkeypatch: pytest.MonkeyPatch, case: SubCase) -> None:
    _, sid, build, expected = case
    rule = RULES[sid.split(".")[0]]
    text = _record_text()
    assert rule(parse_record(text)) == []
    assert verify_record_problems(text) == []
    mutant = build(text)
    assert mutant != text
    assert rule(parse_record(mutant)) == [expected]
    assert expected in verify_record_problems(mutant)
    with monkeypatch.context() as patch:
        patch.setitem(OFF, sid, True)
        assert rule(parse_record(mutant)) == []
        assert expected not in verify_record_problems(mutant)
    assert rule(parse_record(mutant)) == [expected]
    assert expected in verify_record_problems(mutant)


@pytest.mark.parametrize("case", VERIFY_SUB_CASES, ids=[case[0] for case in VERIFY_SUB_CASES])
def test_each_verify_sub_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, case: SubCase
) -> None:
    _assert_sub_load_bearing(monkeypatch, case)


def test_every_verify_sub_rule_has_a_load_bearing_case() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    gated = re.findall(r'_on\("([^"]+)"\)', source)
    assert set(gated) == set(SUB_RULES)
    assert len(set(SUB_RULES)) == len(SUB_RULES) == 26
    assert set(UNMUTATED) <= set(SUB_RULES)
    cased = {case[1] for case in VERIFY_SUB_CASES}
    assert cased <= set(SUB_RULES)
    assert set(SUB_RULES) - set(UNMUTATED) <= cased
    assert len({case[0] for case in VERIFY_SUB_CASES}) == len(VERIFY_SUB_CASES) == 27


def test_a_second_results_section_cannot_override_the_first() -> None:
    text = _record_text()
    second = "## Results\n\nstep_a_validate_at_pin: PASS\n\n" + PASTE_HEADING
    mutant = text.replace(PASTE_HEADING, second, 1)
    mutant = mutant.replace("step_a_validate_at_pin: PASS", "step_a_validate_at_pin: FAIL", 1)
    assert mutant != text
    problems = RULES["V9"](parse_record(mutant))
    assert "V9: the record has 2 '## Results' headings, not one" in problems
    assert "V9: 'step_a_validate_at_pin' appears 2 times in ## Results" in problems


# 59-08 (R59E-04, WR59R2-05): the round-2 sub-rules, gated by `_on_r2`, with their own cases and
# coverage test so the 59-07 table and its coverage test stay as they were.

SUB_RULES_R2: Final[tuple[str, ...]] = (
    "V1.lines",
    "V1.heading_variant",
    "V7.unique",
    "V9.lines",
    "V9.heading_variant",
)
RESULT_C: Final[str] = "step_c_notice_check: PASS"

VERIFY_SUB_CASES_R2: Final[list[SubCase]] = [
    (
        "V9.lines.space",
        "V9.lines",
        lambda t: _swap(t, RESULT_C, RESULT_C + "\nstep_c_notice_check : FAIL"),
        (
            "V9: line 'step_c_notice_check : FAIL' in ## Results is not a '<key>: <value>' line"
            " for a result key"
        ),
    ),
    (
        "V9.lines.indent",
        "V9.lines",
        lambda t: _swap(t, RESULT_C, RESULT_C + "\n  step_c_notice_check: FAIL"),
        (
            "V9: line '  step_c_notice_check: FAIL' in ## Results is not a '<key>: <value>' line"
            " for a result key"
        ),
    ),
    (
        "V9.lines.bullet",
        "V9.lines",
        lambda t: _swap(t, RESULT_C, RESULT_C + "\n- step_c_notice_check: FAIL"),
        (
            "V9: line '- step_c_notice_check: FAIL' in ## Results is not a '<key>: <value>' line"
            " for a result key"
        ),
    ),
    (
        "V9.lines.suffix",
        "V9.lines",
        lambda t: _swap(t, RESULT_C, RESULT_C + "\nstep_c_notice_check_rerun: FAIL"),
        (
            "V9: line 'step_c_notice_check_rerun: FAIL' in ## Results is not a '<key>: <value>'"
            " line for a result key"
        ),
    ),
    (
        "V9.heading_variant",
        "V9.heading_variant",
        lambda t: _swap(
            t,
            "\n## Results\n",
            "\n## Results \n\nstep_a_validate_at_pin: FAIL\n\n## Results\n",
        ),
        "V9: 1 line(s) read '## Results' only once stripped",
    ),
    (
        "V1.lines",
        "V1.lines",
        lambda t: _swap(t, "paste_lines: 13\n", "paste_lines: 13\npaste_lines : 14\n"),
        (
            "V1: line 'paste_lines : 14' in ## Figures is not a '<key>: <value>' line"
            " for a figure key"
        ),
    ),
    (
        "V1.heading_variant",
        "V1.heading_variant",
        lambda t: _swap(t, "\n## Figures\n", "\n## Figures \n\npaste_bytes: 9\n\n## Figures\n"),
        "V1: 1 line(s) read '## Figures' only once stripped",
    ),
    (
        "V7.unique.second",
        "V7.unique",
        lambda t: _swap(
            t, "pin: " + PIN, "pin: " + PIN + "\npin: 87a46d147413bd99e931c71a1ab165eb0903f014"
        ),
        "V7: the record has 2 'pin:' lines, not one",
    ),
    (
        "V7.unique.indent",
        "V7.unique",
        lambda t: _swap(t, "pin: " + PIN, "pin: " + PIN + "\n  pin: " + "0" * 40),
        "V7: the record has 2 'pin:' lines, not one",
    ),
]


@pytest.mark.parametrize(
    "case", VERIFY_SUB_CASES_R2, ids=[case[0] for case in VERIFY_SUB_CASES_R2]
)
def test_each_verify_r2_sub_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, case: SubCase
) -> None:
    _assert_sub_load_bearing(monkeypatch, case)


def test_every_verify_r2_sub_rule_has_a_load_bearing_case() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    gated_r2 = re.findall(r'_on_r2\("([^"]+)"\)', source)
    assert set(gated_r2) == set(SUB_RULES_R2)
    assert not set(SUB_RULES_R2) & set(SUB_RULES)
    every_gate = re.findall(r'_on(?:_r2)?\("([^"]+)"\)', source)
    assert set(every_gate) == set(SUB_RULES) | set(SUB_RULES_R2)
    assert len(set(SUB_RULES_R2)) == len(SUB_RULES_R2) == 5
    cased = {case[1] for case in VERIFY_SUB_CASES_R2}
    assert cased == set(SUB_RULES_R2)
    assert len({case[0] for case in VERIFY_SUB_CASES_R2}) == len(VERIFY_SUB_CASES_R2) == 9
