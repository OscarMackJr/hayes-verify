"""EPIN-01 (plan 59-05, ROADMAP 59-SC3): the committed check over the vendored EMS 2.0.3 copy.

It reads the sibling EMS clone through `hayes_verify.demo1a_git_reader` only (objects by full
name, HEAD never moved) and rules on nothing. It asserts that the vendored copy is the EMS blob at
the pin, that the sidecar names that blob, that the copy and the pin record were added after the
verify record and its test, and that the pin record says what plan 59-04 committed.

Rules C1-C5 (copy), P1-P5 (pin record) and O1-O3 (add order) live in three tables; each one has an
in-memory load-bearing leg that arms it on a named mutant, disarms it through
`monkeypatch.context()` on its table, and restores it. A clone that lacks the pin object is a
problem (C4, C5), so the copy test fails; no path here bypasses a check.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_pin_copy.py
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo0_git_reader, demo1a_applicability_resolution
from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
PIN: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
V1_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"
BASE: Final[str] = "2237ab9d23c4115551ed270b0f9a3774a4490020"
COPY_PATH: Final[str] = "docs/ems_v2/ems_v2_applicability_authority_2_0_3.json"
SIDECAR_PATH: Final[str] = COPY_PATH + ".git-blob"
PIN_RECORD_PATH: Final[str] = "docs/ems_v2/EMS_2_0_3_PIN_RECORD.md"
VERIFY_RECORD_PATH: Final[str] = (
    ".planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record"
    + "/59-EVER01-RECORD.md"
)
VERIFY_TEST_PATH: Final[str] = "tests/test_ems_v2_verify_record.py"
RECORDED_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
EMS_AUTHORITY_PATH_V2: Final[str] = "registry/archive_assessment_applicability_authority_v2.json"
VERIFY_RECORD_COMMIT: Final[str] = "42d8dc050d84ea7d1f6b0e8c67efc06212c39afe"
VERIFY_CHECK_COMMIT: Final[str] = "b550b895233c569e1c0987eb8eb8ec8aefa472ca"
PUBLICATION_SUBJECT: Final[str] = (
    "feat(13-02): publish EMS-AA3 archive applicability authority 2.0.3"
)

HEX40: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
KEY_LINE: Final[re.Pattern[str]] = re.compile(r"([a-z0-9_]+): (.*)")
# 59-08 (WR59R2-05): a line that looks like a key line must be exactly `key: value`.
KEY_LIKE: Final[re.Pattern[str]] = re.compile(r"^\s*[-*]?\s*[a-z0-9_]+\s*:")


def git_blob_id(data: bytes) -> str:
    """The git blob object id of `data` (sha1 over the `blob <len>\\0` header and the bytes)."""
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def sidecar_value(sidecar: str) -> str | None:
    """The blob id a sidecar holds, if it is exactly one 40-hex line; else `None`."""
    lines = sidecar.split("\n")
    if len(lines) == 2 and lines[1] == "" and HEX40.fullmatch(lines[0]):
        return lines[0]
    return None


CopyRule = Callable[[dict[str, object], str], list[str]]
PinRule = Callable[[str, dict[str, list[str]]], list[str]]
OrderRule = Callable[[dict[str, str | None], list[str]], list[str]]

# Sub-rule gating (59-07, WR59-07): every sub-check runs only while its sub-rule id is not set in
# OFF; the load-bearing cases below disarm one id at a time through monkeypatch.
OFF: dict[str, bool] = {}


def _on(sid: str) -> bool:
    return not OFF.get(sid, False)


# 59-08 (WR59R2-05): the second gate spelling, covered by its own test over SUB_RULES_R2.
def _on_r2(sid: str) -> bool:
    return not OFF.get(sid, False)


def _rule_c1(facts: dict[str, object], recorded: str) -> list[str]:
    value = sidecar_value(str(facts["sidecar"]))
    if value is None:
        return ["C1: the sidecar is not exactly one 40-hex line"] if _on("C1.form") else []
    if value != recorded and _on("C1.value"):
        return [f"C1: the sidecar names {value}, not the recorded blob {recorded}"]
    return []


def _rule_c2(facts: dict[str, object], recorded: str) -> list[str]:
    disk = facts["disk"]
    assert isinstance(disk, bytes)
    computed = git_blob_id(disk)
    if computed != sidecar_value(str(facts["sidecar"])) and _on("C2.blob"):
        return [f"C2: the copy's computed blob id {computed} is not the sidecar's"]
    return []


def _rule_c3(facts: dict[str, object], recorded: str) -> list[str]:
    head_blob = facts["head_blob"]
    if head_blob != recorded and _on("C3.head"):
        return [f"C3: HEAD holds blob {head_blob!r} at the copy path, not {recorded}"]
    return []


def _rule_c4(facts: dict[str, object], recorded: str) -> list[str]:
    ems_blob = facts["ems_blob"]
    if ems_blob is None:
        message = "C4: the EMS clone does not resolve the authority path at the pin"
        return [message] if _on("C4.none") else []
    if ems_blob != recorded and _on("C4.value"):
        return [f"C4: EMS holds blob {ems_blob} at the pin, not {recorded}"]
    return []


def _rule_c5(facts: dict[str, object], recorded: str) -> list[str]:
    ems_bytes = facts["ems_bytes"]
    if ems_bytes is None:
        return ["C5: the EMS clone cannot read the recorded blob"] if _on("C5.none") else []
    if ems_bytes != facts["disk"] and _on("C5.bytes"):
        return ["C5: the EMS blob bytes differ from the vendored copy's bytes"]
    return []


def _single(
    values: dict[str, list[str]], key: str, expected: str, tag: str, *, on: bool
) -> list[str]:
    found = values.get(key, [])
    if found != [expected] and on:
        return [f"{tag}: `{key}:` lines are {found!r}, not exactly [{expected!r}]"]
    return []


def _rule_p1(text: str, values: dict[str, list[str]]) -> list[str]:
    return _single(values, "current_hayes_applicability_pin", PIN, "P1", on=_on("P1.current"))


def _rule_p2(text: str, values: dict[str, list[str]]) -> list[str]:
    problems = _single(values, "v1_chain_pin", V1_PIN, "P2", on=_on("P2.v1pin"))
    if "CONFIRMED_EMS_PIN" not in text and _on("P2.confirmed"):
        problems.append("P2: the pin record does not name CONFIRMED_EMS_PIN")
    if "RECORDED_EMS_PIN" not in text and _on("P2.recorded"):
        problems.append("P2: the pin record does not name RECORDED_EMS_PIN")
    if "unedited (Q5)" not in text and _on("P2.unedited"):
        problems.append("P2: the pin record does not name unedited (Q5)")
    return problems


def _rule_p3(text: str, values: dict[str, list[str]]) -> list[str]:
    if "87a46d1" in text:
        return ["P3: the pin record cites 87a46d1"] if _on("P3.no87") else []
    return []


def _rule_p4(text: str, values: dict[str, list[str]]) -> list[str]:
    return (
        _single(values, "vendored_copy", COPY_PATH, "P4", on=_on("P4.copy"))
        + _single(values, "git_blob", RECORDED_BLOB, "P4", on=_on("P4.blob"))
        + _single(values, "ems_authority_path", EMS_AUTHORITY_PATH_V2, "P4", on=_on("P4.path"))
        + [
            f"P4: line {line!r} has a key but is not exactly '<key>: <value>'"
            for line in text.split("\n")
            if KEY_LIKE.match(line) and not KEY_LINE.fullmatch(line) and _on_r2("P4.keyform")
        ]
    )


def _rule_p5(text: str, values: dict[str, list[str]]) -> list[str]:
    return (
        _single(values, "verify_record", VERIFY_RECORD_PATH, "P5", on=_on("P5.record"))
        + _single(values, "verify_check", VERIFY_TEST_PATH, "P5", on=_on("P5.check"))
        + _single(
            values,
            "verify_record_commit",
            VERIFY_RECORD_COMMIT,
            "P5",
            on=_on("P5.record_commit"),
        )
        + _single(
            values, "verify_check_commit", VERIFY_CHECK_COMMIT, "P5", on=_on("P5.check_commit")
        )
    )


def _index(adds: dict[str, str | None], chain: list[str], path: str) -> int | None:
    commit = adds.get(path)
    if commit is None or commit not in chain:
        return None
    return chain.index(commit)


def _later(
    adds: dict[str, str | None],
    chain: list[str],
    tag: str,
    later: str,
    earlier: str,
    *,
    on_missing: bool,
    on_order: bool,
) -> list[str]:
    later_index = _index(adds, chain, later)
    earlier_index = _index(adds, chain, earlier)
    if later_index is None or earlier_index is None:
        message = f"{tag}: no first-add commit on the chain for {later} or {earlier}"
        return [message] if on_missing else []
    if later_index <= earlier_index and on_order:
        return [f"{tag}: {later} was not added after {earlier}"]
    return []


def _rule_o1(adds: dict[str, str | None], chain: list[str]) -> list[str]:
    return _later(
        adds,
        chain,
        "O1",
        COPY_PATH,
        VERIFY_RECORD_PATH,
        on_missing=_on("O1.missing"),
        on_order=_on("O1.order"),
    )


def _rule_o2(adds: dict[str, str | None], chain: list[str]) -> list[str]:
    return _later(
        adds,
        chain,
        "O2",
        COPY_PATH,
        VERIFY_TEST_PATH,
        on_missing=_on("O2.missing"),
        on_order=_on("O2.order"),
    )


def _rule_o3(adds: dict[str, str | None], chain: list[str]) -> list[str]:
    return _later(
        adds,
        chain,
        "O3",
        PIN_RECORD_PATH,
        VERIFY_RECORD_PATH,
        on_missing=_on("O3.record.missing"),
        on_order=_on("O3.record.order"),
    ) + _later(
        adds,
        chain,
        "O3",
        PIN_RECORD_PATH,
        VERIFY_TEST_PATH,
        on_missing=_on("O3.test.missing"),
        on_order=_on("O3.test.order"),
    )


COPY_RULES: dict[str, CopyRule] = {
    "C1": _rule_c1,
    "C2": _rule_c2,
    "C3": _rule_c3,
    "C4": _rule_c4,
    "C5": _rule_c5,
}
PIN_RULES: dict[str, PinRule] = {
    "P1": _rule_p1,
    "P2": _rule_p2,
    "P3": _rule_p3,
    "P4": _rule_p4,
    "P5": _rule_p5,
}
ORDER_RULES: dict[str, OrderRule] = {
    "O1": _rule_o1,
    "O2": _rule_o2,
    "O3": _rule_o3,
}


def copy_problems(facts: dict[str, object], recorded: str = RECORDED_BLOB) -> list[str]:
    """Run every rule in `COPY_RULES` order; no rule masks another."""
    problems: list[str] = []
    for rule in list(COPY_RULES.values()):
        problems.extend(rule(facts, recorded))
    return problems


def key_values(text: str) -> dict[str, list[str]]:
    """Every `key: value` line of the pin record, keyed, in order (a key may repeat)."""
    values: dict[str, list[str]] = {}
    for line in text.split("\n"):
        match = KEY_LINE.fullmatch(line)
        if match:
            values.setdefault(match.group(1), []).append(match.group(2))
    return values


def pin_record_problems(text: str) -> list[str]:
    """Parse once and run every rule in `PIN_RULES` order."""
    values = key_values(text)
    problems: list[str] = []
    for rule in list(PIN_RULES.values()):
        problems.extend(rule(text, values))
    return problems


def add_order_problems(adds: dict[str, str | None], chain: list[str]) -> list[str]:
    """Run every rule in `ORDER_RULES` order over first-add commits and an oldest-first chain."""
    problems: list[str] = []
    for rule in list(ORDER_RULES.values()):
        problems.extend(rule(adds, chain))
    return problems


def _has_tag(problems: list[str], tag: str) -> bool:
    return any(problem.startswith(tag) for problem in problems)


def _pin_record_text() -> str:
    return (REPO_ROOT / PIN_RECORD_PATH).read_bytes().decode("utf-8")


SYNTHETIC_BYTES: Final[bytes] = b'{"synthetic": "authority"}\n'
SYNTHETIC_BLOB: Final[str] = git_blob_id(SYNTHETIC_BYTES)


def _synthetic_facts() -> dict[str, object]:
    return {
        "disk": SYNTHETIC_BYTES,
        "sidecar": SYNTHETIC_BLOB + "\n",
        "head_blob": SYNTHETIC_BLOB,
        "ems_blob": SYNTHETIC_BLOB,
        "ems_bytes": SYNTHETIC_BYTES,
    }


def _flip_last_hex(value: str) -> str:
    return value[:-1] + ("0" if value[-1] != "0" else "1")


def _assert_copy_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, field: str, value: object
) -> None:
    facts = _synthetic_facts()
    assert copy_problems(facts, SYNTHETIC_BLOB) == []
    mutant = dict(facts)
    mutant[field] = value
    assert mutant != facts
    assert _has_tag(copy_problems(mutant, SYNTHETIC_BLOB), tag)
    with monkeypatch.context() as patch:
        patch.setitem(COPY_RULES, tag, lambda facts, recorded: [])
        assert not _has_tag(copy_problems(mutant, SYNTHETIC_BLOB), tag)
    assert _has_tag(copy_problems(mutant, SYNTHETIC_BLOB), tag)


def _assert_pin_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, old: str, new: str
) -> None:
    text = _pin_record_text()
    assert not _has_tag(pin_record_problems(text), tag)
    mutant = text.replace(old, new, 1)
    assert mutant != text
    assert _has_tag(pin_record_problems(mutant), tag)
    with monkeypatch.context() as patch:
        patch.setitem(PIN_RULES, tag, lambda text, values: [])
        assert not _has_tag(pin_record_problems(mutant), tag)
    assert _has_tag(pin_record_problems(mutant), tag)


SYNTHETIC_CHAIN: Final[list[str]] = ["c0", "c1", "c2", "c3", "c4"]


def _synthetic_adds() -> dict[str, str | None]:
    return {
        VERIFY_RECORD_PATH: "c1",
        VERIFY_TEST_PATH: "c2",
        COPY_PATH: "c3",
        PIN_RECORD_PATH: "c3",
    }


def _assert_order_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, path: str, value: str | None
) -> None:
    adds = _synthetic_adds()
    assert add_order_problems(adds, SYNTHETIC_CHAIN) == []
    mutant = dict(adds)
    mutant[path] = value
    assert mutant != adds
    assert _has_tag(add_order_problems(mutant, SYNTHETIC_CHAIN), tag)
    with monkeypatch.context() as patch:
        patch.setitem(ORDER_RULES, tag, lambda adds, chain: [])
        assert not _has_tag(add_order_problems(mutant, SYNTHETIC_CHAIN), tag)
    assert _has_tag(add_order_problems(mutant, SYNTHETIC_CHAIN), tag)


def test_the_sidecar_form_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    sidecar = _flip_last_hex(SYNTHETIC_BLOB) + "\n"
    _assert_copy_load_bearing(monkeypatch, "C1", "sidecar", sidecar)


def test_the_disk_blob_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_copy_load_bearing(monkeypatch, "C2", "disk", SYNTHETIC_BYTES + b" ")


def test_the_head_blob_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_copy_load_bearing(monkeypatch, "C3", "head_blob", None)


def test_the_ems_blob_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_copy_load_bearing(monkeypatch, "C4", "ems_blob", None)


def test_the_ems_bytes_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    changed = SYNTHETIC_BYTES[:-2] + b"X" + SYNTHETIC_BYTES[-1:]
    _assert_copy_load_bearing(monkeypatch, "C5", "ems_bytes", changed)


def test_the_current_pin_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_pin_load_bearing(monkeypatch, "P1", PIN, _flip_last_hex(PIN))


def test_the_v1_chain_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_pin_load_bearing(monkeypatch, "P2", "unedited (Q5)", "untouched")


def test_the_no_87a46d1_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = "rewiring it to 2.0.3"
    _assert_pin_load_bearing(monkeypatch, "P3", old, old + " (not 87a46d1)")


def test_the_copy_identity_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = "git_blob: " + RECORDED_BLOB
    _assert_pin_load_bearing(monkeypatch, "P4", old, "git_blob: " + _flip_last_hex(RECORDED_BLOB))


def test_the_verify_commits_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    old = "verify_check_commit: " + VERIFY_CHECK_COMMIT
    new = "verify_check_commit: " + _flip_last_hex(VERIFY_CHECK_COMMIT)
    _assert_pin_load_bearing(monkeypatch, "P5", old, new)


def test_the_copy_after_record_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_order_load_bearing(monkeypatch, "O1", COPY_PATH, "c0")


def test_the_copy_after_test_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_order_load_bearing(monkeypatch, "O2", COPY_PATH, "c2")


def test_the_pin_record_last_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_order_load_bearing(monkeypatch, "O3", PIN_RECORD_PATH, None)


def _ems_bytes_or_none() -> bytes | None:
    """The recorded blob's bytes from the EMS clone, or `None` (a C5 problem, never a bypass)."""
    try:
        return reader.read_blob_bytes(RECORDED_BLOB, repository_root=EMS_ROOT)
    except reader.GitReadError:
        return None


def _local_facts() -> dict[str, object]:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    return {
        "disk": (REPO_ROOT / COPY_PATH).read_bytes(),
        "sidecar": (REPO_ROOT / SIDECAR_PATH).read_bytes().decode("utf-8"),
        "head_blob": blob_at_commit(head, COPY_PATH, repository_root=REPO_ROOT),
        "ems_blob": None,
        "ems_bytes": None,
    }


def test_the_copy_equals_the_authority_at_the_pin() -> None:
    facts = _local_facts()
    facts["ems_blob"] = blob_at_commit(PIN, EMS_AUTHORITY_PATH_V2, repository_root=EMS_ROOT)
    facts["ems_bytes"] = _ems_bytes_or_none()
    assert copy_problems(facts) == []


def test_the_sidecar_names_the_copy_blob_and_head_holds_it() -> None:
    facts = _local_facts()
    problems: list[str] = []
    for tag in ("C1", "C2", "C3"):
        problems.extend(COPY_RULES[tag](facts, RECORDED_BLOB))
    assert problems == []


def test_the_pin_commit_is_the_2_0_3_publication() -> None:
    assert reader.read_commit(PIN, repository_root=EMS_ROOT)["subject"] == PUBLICATION_SUBJECT


def _first_parent_chain() -> list[str]:
    """First-parent commits from BASE to HEAD, oldest first; fails if BASE is not reached."""
    commit = reader.resolve_head_commit(repository_root=REPO_ROOT)
    newest_first: list[str] = []
    for _ in range(5000):
        newest_first.append(commit)
        if commit == BASE:
            return list(reversed(newest_first))
        parents = reader.read_commit(commit, repository_root=REPO_ROOT)["parents"]
        assert parents, f"first-parent walk ended at {commit} without reaching {BASE}"
        commit = parents[0]
    raise AssertionError(f"{BASE} not reached within 5000 first-parent commits")


def _first_add(chain: list[str], path: str) -> str | None:
    blobs = [blob_at_commit(commit, path, repository_root=REPO_ROOT) for commit in chain]
    for index in range(1, len(chain)):
        if blobs[index] is not None and blobs[index - 1] is None:
            return chain[index]
    return None


def test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test() -> None:
    chain = _first_parent_chain()
    paths = (VERIFY_RECORD_PATH, VERIFY_TEST_PATH, COPY_PATH, PIN_RECORD_PATH)
    adds = {path: _first_add(chain, path) for path in paths}
    assert add_order_problems(adds, chain) == []
    assert adds[VERIFY_RECORD_PATH] == VERIFY_RECORD_COMMIT
    assert adds[VERIFY_TEST_PATH] == VERIFY_CHECK_COMMIT


def test_the_pin_record_declares_the_2_0_3_pin_and_keeps_the_v1_chain() -> None:
    assert pin_record_problems(_pin_record_text()) == []


def test_the_pin_record_never_cites_87a46d1() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, PIN_RECORD_PATH, repository_root=REPO_ROOT)
    assert blob is not None
    head_text = reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")
    assert "87a46d1" not in _pin_record_text()
    assert "87a46d1" not in head_text


def test_the_v1_chain_constants_keep_62a8955() -> None:
    assert demo1a_applicability_resolution.CONFIRMED_EMS_PIN == V1_PIN
    assert demo0_git_reader.RECORDED_EMS_PIN == V1_PIN


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token


# 59-07 (R59E-01, WR59-07): one load-bearing case per sub-rule. A case's sid names its rules table
# by its tag letter (C: COPY_RULES, P: PIN_RULES, O: ORDER_RULES). Each case arms exactly one
# problem string of its rule, loses it when only its sub-rule id is disarmed in OFF, and has it
# again once restored.

SUB_RULES: Final[tuple[str, ...]] = (
    "C1.form",
    "C1.value",
    "C2.blob",
    "C3.head",
    "C4.none",
    "C4.value",
    "C5.none",
    "C5.bytes",
    "P1.current",
    "P2.v1pin",
    "P2.confirmed",
    "P2.recorded",
    "P2.unedited",
    "P3.no87",
    "P4.copy",
    "P4.blob",
    "P4.path",
    "P5.record",
    "P5.check",
    "P5.record_commit",
    "P5.check_commit",
    "O1.missing",
    "O1.order",
    "O2.missing",
    "O2.order",
    "O3.record.missing",
    "O3.record.order",
    "O3.test.missing",
    "O3.test.order",
)
UNMUTATED: Final[dict[str, str]] = {}


def _text_swap(text: str, old: str, new: str) -> str:
    """Replace the first occurrence of `old`; the text must change."""
    mutant = text.replace(old, new, 1)
    assert mutant != text, old
    return mutant


def _with(base: dict[str, object], **changes: object) -> dict[str, object]:
    mutant = dict(base)
    mutant.update(changes)
    return mutant


def _adds_with(changes: dict[str, str | None]) -> Callable[[dict[str, str | None]], object]:
    def build(adds: dict[str, str | None]) -> dict[str, str | None]:
        mutant = dict(adds)
        mutant.update(changes)
        return mutant

    return build


FLIPPED_BLOB: Final[str] = _flip_last_hex(SYNTHETIC_BLOB)
MOVED_BYTES: Final[bytes] = SYNTHETIC_BYTES[:-2] + b"X" + SYNTHETIC_BYTES[-1:]


def _single_message(tag: str, key: str, found: str, expected: str) -> str:
    return f"{tag}: `{key}:` lines are {[found]!r}, not exactly [{expected!r}]"


def _no_add(tag: str, later: str, earlier: str) -> str:
    return f"{tag}: no first-add commit on the chain for {later} or {earlier}"


def _not_after(tag: str, later: str, earlier: str) -> str:
    return f"{tag}: {later} was not added after {earlier}"


PinSubCase = tuple[str, str, Callable[..., object], str]

PIN_SUB_CASES: Final[list[PinSubCase]] = [
    (
        "C1.form",
        "C1.form",
        lambda f: _with(f, sidecar="not-hex\n"),
        "C1: the sidecar is not exactly one 40-hex line",
    ),
    (
        "C1.value",
        "C1.value",
        lambda f: _with(f, sidecar=FLIPPED_BLOB + "\n"),
        f"C1: the sidecar names {FLIPPED_BLOB}, not the recorded blob {SYNTHETIC_BLOB}",
    ),
    (
        "C2.blob",
        "C2.blob",
        lambda f: _with(f, disk=SYNTHETIC_BYTES + b" "),
        f"C2: the copy's computed blob id {git_blob_id(SYNTHETIC_BYTES + b' ')} is not the "
        + "sidecar's",
    ),
    (
        "C3.head",
        "C3.head",
        lambda f: _with(f, head_blob=None),
        f"C3: HEAD holds blob None at the copy path, not {SYNTHETIC_BLOB}",
    ),
    (
        "C4.none",
        "C4.none",
        lambda f: _with(f, ems_blob=None),
        "C4: the EMS clone does not resolve the authority path at the pin",
    ),
    (
        "C4.value",
        "C4.value",
        lambda f: _with(f, ems_blob=FLIPPED_BLOB),
        f"C4: EMS holds blob {FLIPPED_BLOB} at the pin, not {SYNTHETIC_BLOB}",
    ),
    (
        "C5.none",
        "C5.none",
        lambda f: _with(f, ems_bytes=None),
        "C5: the EMS clone cannot read the recorded blob",
    ),
    (
        "C5.bytes",
        "C5.bytes",
        lambda f: _with(f, ems_bytes=MOVED_BYTES),
        "C5: the EMS blob bytes differ from the vendored copy's bytes",
    ),
    (
        "P1.current",
        "P1.current",
        lambda t: _text_swap(t, PIN, _flip_last_hex(PIN)),
        _single_message("P1", "current_hayes_applicability_pin", _flip_last_hex(PIN), PIN),
    ),
    (
        "P2.v1pin",
        "P2.v1pin",
        lambda t: _text_swap(
            t, "v1_chain_pin: " + V1_PIN, "v1_chain_pin: " + _flip_last_hex(V1_PIN)
        ),
        _single_message("P2", "v1_chain_pin", _flip_last_hex(V1_PIN), V1_PIN),
    ),
    (
        "P2.confirmed",
        "P2.confirmed",
        lambda t: _text_swap(t, "CONFIRMED_EMS_PIN", "CONFIRMED_PIN"),
        "P2: the pin record does not name CONFIRMED_EMS_PIN",
    ),
    (
        "P2.recorded",
        "P2.recorded",
        lambda t: _text_swap(t, "RECORDED_EMS_PIN", "RECORDED_PIN"),
        "P2: the pin record does not name RECORDED_EMS_PIN",
    ),
    (
        "P2.unedited",
        "P2.unedited",
        lambda t: _text_swap(t, "unedited (Q5)", "untouched"),
        "P2: the pin record does not name unedited (Q5)",
    ),
    (
        "P3.no87",
        "P3.no87",
        lambda t: _text_swap(t, "rewiring it to 2.0.3", "rewiring it to 2.0.3 (not 87a46d1)"),
        "P3: the pin record cites 87a46d1",
    ),
    (
        "P4.copy",
        "P4.copy",
        lambda t: _text_swap(
            t, "vendored_copy: " + COPY_PATH, "vendored_copy: docs/ems_v2/other.json"
        ),
        _single_message("P4", "vendored_copy", "docs/ems_v2/other.json", COPY_PATH),
    ),
    (
        "P4.blob",
        "P4.blob",
        lambda t: _text_swap(
            t, "git_blob: " + RECORDED_BLOB, "git_blob: " + _flip_last_hex(RECORDED_BLOB)
        ),
        _single_message("P4", "git_blob", _flip_last_hex(RECORDED_BLOB), RECORDED_BLOB),
    ),
    (
        "P4.path",
        "P4.path",
        lambda t: _text_swap(
            t,
            "ems_authority_path: " + EMS_AUTHORITY_PATH_V2,
            "ems_authority_path: registry/other.json",
        ),
        _single_message("P4", "ems_authority_path", "registry/other.json", EMS_AUTHORITY_PATH_V2),
    ),
    (
        "P5.record",
        "P5.record",
        lambda t: _text_swap(t, "59-EVER01-RECORD.md", "59-EVER01-RECORX.md"),
        _single_message(
            "P5",
            "verify_record",
            VERIFY_RECORD_PATH.replace("59-EVER01-RECORD.md", "59-EVER01-RECORX.md"),
            VERIFY_RECORD_PATH,
        ),
    ),
    (
        "P5.check",
        "P5.check",
        lambda t: _text_swap(
            t, "verify_check: " + VERIFY_TEST_PATH, "verify_check: tests/test_ems_v2_other.py"
        ),
        _single_message("P5", "verify_check", "tests/test_ems_v2_other.py", VERIFY_TEST_PATH),
    ),
    (
        "P5.record_commit",
        "P5.record_commit",
        lambda t: _text_swap(
            t,
            "verify_record_commit: " + VERIFY_RECORD_COMMIT,
            "verify_record_commit: " + _flip_last_hex(VERIFY_RECORD_COMMIT),
        ),
        _single_message(
            "P5",
            "verify_record_commit",
            _flip_last_hex(VERIFY_RECORD_COMMIT),
            VERIFY_RECORD_COMMIT,
        ),
    ),
    (
        "P5.check_commit",
        "P5.check_commit",
        lambda t: _text_swap(
            t,
            "verify_check_commit: " + VERIFY_CHECK_COMMIT,
            "verify_check_commit: " + _flip_last_hex(VERIFY_CHECK_COMMIT),
        ),
        _single_message(
            "P5", "verify_check_commit", _flip_last_hex(VERIFY_CHECK_COMMIT), VERIFY_CHECK_COMMIT
        ),
    ),
    (
        "O1.missing",
        "O1.missing",
        _adds_with({COPY_PATH: None}),
        _no_add("O1", COPY_PATH, VERIFY_RECORD_PATH),
    ),
    (
        "O1.order",
        "O1.order",
        _adds_with({COPY_PATH: "c0"}),
        _not_after("O1", COPY_PATH, VERIFY_RECORD_PATH),
    ),
    (
        "O2.missing",
        "O2.missing",
        _adds_with({VERIFY_TEST_PATH: None}),
        _no_add("O2", COPY_PATH, VERIFY_TEST_PATH),
    ),
    (
        "O2.order",
        "O2.order",
        _adds_with({COPY_PATH: "c2"}),
        _not_after("O2", COPY_PATH, VERIFY_TEST_PATH),
    ),
    (
        "O3.record.missing",
        "O3.record.missing",
        _adds_with({VERIFY_RECORD_PATH: None}),
        _no_add("O3", PIN_RECORD_PATH, VERIFY_RECORD_PATH),
    ),
    (
        "O3.record.order",
        "O3.record.order",
        _adds_with({VERIFY_RECORD_PATH: "c2", VERIFY_TEST_PATH: "c1", PIN_RECORD_PATH: "c2"}),
        _not_after("O3", PIN_RECORD_PATH, VERIFY_RECORD_PATH),
    ),
    (
        "O3.test.missing",
        "O3.test.missing",
        _adds_with({VERIFY_TEST_PATH: None}),
        _no_add("O3", PIN_RECORD_PATH, VERIFY_TEST_PATH),
    ),
    (
        "O3.test.order",
        "O3.test.order",
        _adds_with({PIN_RECORD_PATH: "c2"}),
        _not_after("O3", PIN_RECORD_PATH, VERIFY_TEST_PATH),
    ),
]


def _sub_case_runners(
    tag: str,
) -> tuple[object, Callable[[object], list[str]], Callable[[object], list[str]]]:
    """(unmutated input, the rule of `tag` read from its table now, the module's full check)."""
    if tag.startswith("C"):
        return (
            _synthetic_facts(),
            lambda facts: COPY_RULES[tag](facts, SYNTHETIC_BLOB),
            lambda facts: copy_problems(facts, SYNTHETIC_BLOB),
        )
    if tag.startswith("P"):
        return (
            _pin_record_text(),
            lambda text: PIN_RULES[tag](text, key_values(text)),
            pin_record_problems,
        )
    assert tag.startswith("O"), tag
    return (
        _synthetic_adds(),
        lambda adds: ORDER_RULES[tag](adds, SYNTHETIC_CHAIN),
        lambda adds: add_order_problems(adds, SYNTHETIC_CHAIN),
    )


def _assert_sub_load_bearing(monkeypatch: pytest.MonkeyPatch, case: PinSubCase) -> None:
    _, sid, build, expected = case
    base, rule, full = _sub_case_runners(sid.split(".")[0])
    assert rule(base) == []
    assert full(base) == []
    mutant = build(base)
    assert mutant != base
    assert rule(mutant) == [expected]
    assert expected in full(mutant)
    with monkeypatch.context() as patch:
        patch.setitem(OFF, sid, True)
        assert rule(mutant) == []
        assert expected not in full(mutant)
    assert rule(mutant) == [expected]
    assert expected in full(mutant)


@pytest.mark.parametrize("case", PIN_SUB_CASES, ids=[case[0] for case in PIN_SUB_CASES])
def test_each_pin_copy_sub_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, case: PinSubCase
) -> None:
    _assert_sub_load_bearing(monkeypatch, case)


def test_every_pin_copy_sub_rule_has_a_load_bearing_case() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    gated = re.findall(r'_on\("([^"]+)"\)', source)
    assert set(gated) == set(SUB_RULES)
    assert len(set(SUB_RULES)) == len(SUB_RULES) == 29
    assert set(UNMUTATED) <= set(SUB_RULES)
    cased = {case[1] for case in PIN_SUB_CASES}
    assert cased <= set(SUB_RULES)
    assert set(SUB_RULES) - set(UNMUTATED) <= cased
    assert len({case[0] for case in PIN_SUB_CASES}) == len(PIN_SUB_CASES) == 29


# 59-08 (R59E-04, WR59R2-05): the round-2 sub-rule, gated by `_on_r2`, with its own cases and
# coverage test so the 59-07 table and its coverage test stay as they were.

SUB_RULES_R2: Final[tuple[str, ...]] = ("P4.keyform",)
BLOB_LINE: Final[str] = "git_blob: " + RECORDED_BLOB

PIN_SUB_CASES_R2: Final[list[PinSubCase]] = [
    (
        "P4.keyform.space",
        "P4.keyform",
        lambda t: _text_swap(t, BLOB_LINE, BLOB_LINE + "\ngit_blob : " + "0" * 40),
        "P4: line 'git_blob : " + "0" * 40 + "' has a key but is not exactly '<key>: <value>'",
    ),
    (
        "P4.keyform.indent",
        "P4.keyform",
        lambda t: _text_swap(t, BLOB_LINE, BLOB_LINE + "\n  git_blob: " + "0" * 40),
        "P4: line '  git_blob: " + "0" * 40 + "' has a key but is not exactly '<key>: <value>'",
    ),
    (
        "P4.keyform.bullet",
        "P4.keyform",
        lambda t: _text_swap(t, BLOB_LINE, BLOB_LINE + "\n- git_blob: " + "0" * 40),
        "P4: line '- git_blob: " + "0" * 40 + "' has a key but is not exactly '<key>: <value>'",
    ),
]


@pytest.mark.parametrize("case", PIN_SUB_CASES_R2, ids=[case[0] for case in PIN_SUB_CASES_R2])
def test_each_pin_copy_r2_sub_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, case: PinSubCase
) -> None:
    _assert_sub_load_bearing(monkeypatch, case)


def test_every_pin_copy_r2_sub_rule_has_a_load_bearing_case() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    gated_r2 = re.findall(r'_on_r2\("([^"]+)"\)', source)
    assert set(gated_r2) == set(SUB_RULES_R2)
    assert not set(SUB_RULES_R2) & set(SUB_RULES)
    every_gate = re.findall(r'_on(?:_r2)?\("([^"]+)"\)', source)
    assert set(every_gate) == set(SUB_RULES) | set(SUB_RULES_R2)
    assert len(set(SUB_RULES_R2)) == len(SUB_RULES_R2) == 1
    cased = {case[1] for case in PIN_SUB_CASES_R2}
    assert cased == set(SUB_RULES_R2)
    assert len({case[0] for case in PIN_SUB_CASES_R2}) == len(PIN_SUB_CASES_R2) == 3
