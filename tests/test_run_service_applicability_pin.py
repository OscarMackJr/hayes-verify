"""Phase 43 plan 03, re-bound by plan 63-04: the pinned applicability records (D63-01, SVC-02).

What this proves. `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` holds the 21 stamped
real-authority records as canonical bytes whose sha256 is `PINNED_RECORDS_SHA256`. Every record
carries the `EMS_AUTHORITY` stamp and cites exactly the 2.0.3 applicability triple (EMS commit,
authority path, authority blob) of the request module (D63-01), so the set yields the package kind
and the run service's own citation check (`run_service_entry._pinned_records_bound`) accepts it.
The installed file is byte-equal to the staged, builder-derived
`docs/ems_v2/ems_v2_run_records_2_0_3.json` (D62-03), so drift fails. The file lives outside
`evidence/`, `generated/` and `.planning/`.

What this does not prove. It does not prove the EMS authority itself, and it reads no EMS
checkout: the live-EMS resolution at the v1 pin is gone (D63-01). The fresh derivation of the
staged bytes is `tests/test_ems_v2_run_records.py::test_the_staged_records_equal_a_fresh_derivation`
(offline, from the vendored 2.0.3 copy). The `-m` command's own check of this file is plan 43-06's.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_applicability_pin.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Final, Self

import pytest

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.ems_v2_run_records as rr
import hayes_verify.run_service_chain as chain
import hayes_verify.run_service_entry as entry
from hayes_verify import demo3_fixture_run
from hayes_verify.run_service_request import (
    APPLICABILITY_AUTHORITY_BLOB,
    APPLICABILITY_AUTHORITY_PATH,
    APPLICABILITY_EMS_COMMIT,
    APPROVED_CONTROL_IDS,
    EMS_PIN_2_0_3,
    SUPERSEDED_AUTHORITY_BLOB,
    SUPERSEDED_AUTHORITY_PATH,
    SUPERSEDED_EMS_COMMIT,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PINNED_RELATIVE_PARTS: Final[tuple[str, ...]] = (
    "docs",
    "run_service",
    "PINNED_APPLICABILITY_RECORDS.json",
)
PINNED_PATH: Final[Path] = REPO_ROOT.joinpath(*PINNED_RELATIVE_PARTS)
STAGED_PATH: Final[Path] = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_records_2_0_3.json"
PINNED_RECORDS_SHA256: Final[str] = (
    "f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6"
)
PINNED_RECORDS_LENGTH: Final[int] = 15340


def _pinned_bytes() -> bytes:
    return PINNED_PATH.read_bytes()


def _pinned_records() -> dict:
    return json.loads(_pinned_bytes().decode("utf-8"))


def _wanted() -> list[dict[str, str]]:
    return [
        {
            "blob": APPLICABILITY_AUTHORITY_BLOB,
            "ems_commit": APPLICABILITY_EMS_COMMIT,
            "path": APPLICABILITY_AUTHORITY_PATH,
        }
    ]


def test_the_pinned_file_digest_is_the_constant() -> None:
    data = _pinned_bytes()
    assert hashlib.sha256(data).hexdigest() == PINNED_RECORDS_SHA256
    assert chain.sha256_hex(data) == PINNED_RECORDS_SHA256
    assert len(data) == PINNED_RECORDS_LENGTH
    assert b"\r" not in data
    assert chain.record_bytes(json.loads(data.decode("utf-8"))) == data
    # The digest is load-bearing: one changed byte, in memory only, gives another digest.
    changed = bytearray(data)
    changed[len(changed) // 2] ^= 0x01
    assert bytes(changed) != data
    assert hashlib.sha256(bytes(changed)).hexdigest() != PINNED_RECORDS_SHA256


def test_the_pinned_records_are_bound_to_the_confirmed_triple() -> None:
    """D63-01: the records cite the 2.0.3 applicability triple, and the run service's own
    citation check accepts them; the launcher's v1 check is no longer the reference."""
    records = _pinned_records()
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    assert list(records) == [binding[0] for binding in collectors.CONTROL_BINDINGS]
    assert evaluators.EMS_AUTHORITY == "EMS_AUTHORITY"
    wanted = _wanted()
    for control_id, record in records.items():
        assert record["applicability_source"] == evaluators.EMS_AUTHORITY, control_id
        assert record["applicability_rule_citations"] == wanted, control_id
    assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND
    assert entry._pinned_records_bound(_pinned_bytes()) is True
    # The binding check is load-bearing (D63-01): another blob on the first record, in memory only.
    other = copy.deepcopy(records)
    first = next(iter(other))
    other[first]["applicability_rule_citations"][0]["blob"] = "0" * 40
    assert entry._pinned_records_bound(chain.record_bytes(other)) is False


def test_the_pinned_records_equal_a_fresh_resolution() -> None:
    """The installed bytes equal the staged bytes, which are canonical. The fresh derivation is
    `tests/test_ems_v2_run_records.py::test_the_staged_records_equal_a_fresh_derivation`
    (offline, from the vendored 2.0.3 copy); no EMS checkout is read here (D63-01)."""
    assert _pinned_bytes() == STAGED_PATH.read_bytes()
    staged = json.loads(STAGED_PATH.read_bytes().decode("utf-8"))
    assert chain.record_bytes(staged) == _pinned_bytes()


def test_the_installed_records_equal_the_staged_records_byte_for_byte() -> None:
    """D62-03 on the installed file: staged in Phase 62, swapped in Phase 63, byte for byte."""
    installed = _pinned_bytes()
    assert installed == STAGED_PATH.read_bytes()
    records = json.loads(installed.decode("utf-8"))
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    wanted = _wanted()
    for control_id, record in records.items():
        assert record["applicability_source"] == "EMS_AUTHORITY", control_id
        assert record["applicability_rule_citations"] == wanted, control_id


def test_the_pinned_file_is_outside_the_protected_trees() -> None:
    parts = PINNED_PATH.relative_to(REPO_ROOT).parts
    assert parts == ("docs", "run_service", "PINNED_APPLICABILITY_RECORDS.json")
    for protected in ("evidence", "generated", ".planning"):
        assert protected not in parts
    assert PINNED_PATH.is_file()


# Plan 63-05 (WBIND-01, D63-02, R63-01): the negative control after the swap. The real v1 bytes
# are a committed fixture read by tests only; the run service never names it.
V1_CONTROL_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_records_v1_negative_control.json"
)
V1_RECORDS_SHA256: Final[str] = (
    "149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d"
)
V1_RECORDS_LENGTH: Final[int] = 13711
V1_CONTROL_TOKEN: Final[str] = "ems_v2_run_records_v1_negative_control"
ENTRY_SOURCE_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "run_service_entry.py"
APPLICABILITY_NAMES: Final[tuple[str, ...]] = (
    "APPLICABILITY_EMS_COMMIT",
    "APPLICABILITY_AUTHORITY_PATH",
    "APPLICABILITY_AUTHORITY_BLOB",
)
V1_NAMES: Final[tuple[str, ...]] = (
    "CONFIRMED_EMS_COMMIT",
    "CONFIRMED_AUTHORITY_BLOB",
    "AUTHORITY_PATH",
)


def _v1_citation() -> list[dict[str, str]]:
    """The one v1 citation, built from the request module's superseded set (D67-04; never
    typed hex)."""
    return [
        {
            "blob": SUPERSEDED_AUTHORITY_BLOB,
            "ems_commit": SUPERSEDED_EMS_COMMIT,
            "path": SUPERSEDED_AUTHORITY_PATH,
        }
    ]


def _v1_control_bytes() -> bytes:
    data = V1_CONTROL_PATH.read_bytes()
    assert hashlib.sha256(data).hexdigest() == V1_RECORDS_SHA256
    return data


def _files_naming(root: Path, token: str) -> tuple[list[str], int]:
    """Files under `root` (`__pycache__` parts left out) whose bytes hold `token`, as sorted posix
    paths relative to `root.parent`, and the number of `*.py` files scanned."""
    needle = token.encode("ascii")
    hits: list[str] = []
    scanned = 0
    for path in root.rglob("*.py"):
        if "__pycache__" in path.parts:
            continue
        scanned += 1
        if needle in path.read_bytes():
            hits.append(path.relative_to(root.parent).as_posix())
    return sorted(hits), scanned


def _citation_source_problems(source: str) -> list[str]:
    """Problems with the entry's citation sources: each APPLICABILITY_* constant cited exactly
    twice through `request_contract`, no v1 constant cited, and no `"ems_authority_pin"` string."""
    tree = ast.parse(source)
    counts: dict[str, int] = {}
    problems: list[str] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == "request_contract"
        ):
            counts[node.attr] = counts.get(node.attr, 0) + 1
        if isinstance(node, ast.Constant) and node.value == "ems_authority_pin":
            problems.append(f"manifest pin string at line {node.lineno}")
    for name in APPLICABILITY_NAMES:
        if counts.get(name, 0) != 2:
            problems.append(f"{name} cited {counts.get(name, 0)} times, expected 2")
    for name in V1_NAMES:
        if counts.get(name, 0) != 0:
            problems.append(f"{name} cited {counts.get(name, 0)} times, expected 0")
    return problems


def test_the_run_service_triple_equals_the_builder_triple() -> None:
    """The builder is imported on the test side only; the run service never imports it."""
    assert APPLICABILITY_EMS_COMMIT == rr.EMS_COMMIT
    assert APPLICABILITY_AUTHORITY_PATH == rr.AUTHORITY_PATH_IN_EMS
    assert APPLICABILITY_AUTHORITY_BLOB == rr.EXPECTED_BLOB
    # D67-04 / R67-03: the live family is the one 2.0.3 pin and differs from the superseded set.
    assert (
        APPLICABILITY_EMS_COMMIT,
        APPLICABILITY_AUTHORITY_PATH,
        APPLICABILITY_AUTHORITY_BLOB,
    ) == EMS_PIN_2_0_3
    assert APPLICABILITY_EMS_COMMIT != SUPERSEDED_EMS_COMMIT
    assert APPLICABILITY_AUTHORITY_PATH != SUPERSEDED_AUTHORITY_PATH
    assert APPLICABILITY_AUTHORITY_BLOB != SUPERSEDED_AUTHORITY_BLOB


def test_the_v1_negative_control_is_the_real_v1_bytes() -> None:
    """R63-01: the fixture is the real v1 records file, pinned by sha256 and length."""
    data = _v1_control_bytes()
    assert len(data) == V1_RECORDS_LENGTH
    assert b"\r" not in data
    records = json.loads(data.decode("utf-8"))
    assert chain.record_bytes(records) == data
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    v1 = _v1_citation()
    for control_id, record in records.items():
        assert record["applicability_rule_citations"] == v1, control_id


def test_the_installed_records_are_not_the_v1_bytes() -> None:
    installed = _pinned_bytes()
    assert installed != _v1_control_bytes()
    assert hashlib.sha256(installed).hexdigest() != V1_RECORDS_SHA256
    assert PINNED_RECORDS_SHA256 != V1_RECORDS_SHA256


def test_the_real_v1_bytes_are_refused_by_the_sha_pin() -> None:
    """Leg 1 (D63-02): the real v1 bytes stop at the sha pin; with the pin disarmed in memory
    they reach the citation check; restored, the digest refusal returns."""
    data = _v1_control_bytes()
    assert (
        entry._first_refusal(entry._PINNED_CHECKS, data)
        == entry.SVC_APPLICABILITY_FILE_DIGEST_MISMATCH
    )
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(entry, "_pinned_file_digest_matches", lambda *_arguments: True)
        assert (
            entry._first_refusal(entry._PINNED_CHECKS, data)
            == entry.SVC_APPLICABILITY_FILE_NOT_BOUND
        )
    assert (
        entry._first_refusal(entry._PINNED_CHECKS, data)
        == entry.SVC_APPLICABILITY_FILE_DIGEST_MISMATCH
    )


def test_a_v1_citing_records_file_is_refused_by_the_citation_check() -> None:
    """Leg 2 (D63-02): the staged 2.0.3 records citing the v1 triple, with the sha pin patched to
    match, stop at the citation check; disarmed in memory they pass; restored, refused again."""
    assert entry._PINNED_CHECKS == (
        (entry.SVC_APPLICABILITY_FILE_UNREADABLE, "_pinned_file_readable"),
        (entry.SVC_APPLICABILITY_FILE_DIGEST_MISMATCH, "_pinned_file_digest_matches"),
        (entry.SVC_APPLICABILITY_FILE_NOT_BOUND, "_pinned_records_bound"),
    )
    records = json.loads(STAGED_PATH.read_bytes().decode("utf-8"))
    for record in records.values():
        record["applicability_rule_citations"] = _v1_citation()
    data = chain.record_bytes(records)
    digest = chain.sha256_hex(data)
    assert digest != PINNED_RECORDS_SHA256
    assert digest != V1_RECORDS_SHA256
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(entry, "PINNED_APPLICABILITY_SHA256", digest)
        assert (
            entry._first_refusal(entry._PINNED_CHECKS, data)
            == entry.SVC_APPLICABILITY_FILE_NOT_BOUND
        )
        with pytest.MonkeyPatch.context() as inner:
            inner.setattr(entry, "_pinned_records_bound", lambda *_arguments: True)
            assert entry._first_refusal(entry._PINNED_CHECKS, data) is None
        assert (
            entry._first_refusal(entry._PINNED_CHECKS, data)
            == entry.SVC_APPLICABILITY_FILE_NOT_BOUND
        )
    assert (
        entry._first_refusal(entry._PINNED_CHECKS, data)
        == entry.SVC_APPLICABILITY_FILE_DIGEST_MISMATCH
    )


def test_no_src_module_reads_the_v1_negative_control() -> None:
    """R63-01: no src module names the fixture."""
    hits, scanned = _files_naming(REPO_ROOT / "src", V1_CONTROL_TOKEN)
    assert hits == []
    assert scanned >= 80


def test_the_v1_negative_control_walk_is_load_bearing(tmp_path: Path) -> None:
    planted = tmp_path / "src" / "hayes_verify" / "x.py"
    planted.parent.mkdir(parents=True)
    planted.write_bytes(f'NAME = "{V1_CONTROL_TOKEN}"\n'.encode("ascii"))
    hits, _scanned = _files_naming(tmp_path / "src", V1_CONTROL_TOKEN)
    assert hits == ["src/hayes_verify/x.py"]
    planted.unlink()
    hits, _scanned = _files_naming(tmp_path / "src", V1_CONTROL_TOKEN)
    assert hits == []


def test_the_entry_cites_only_the_applicability_triple() -> None:
    """WBIND-01: the entry cites each APPLICABILITY_* constant twice, and no v1 constant or
    manifest pin."""
    source = ENTRY_SOURCE_PATH.read_bytes().decode("utf-8")
    assert _citation_source_problems(source) == []


def test_the_citation_source_check_is_load_bearing() -> None:
    source = ENTRY_SOURCE_PATH.read_bytes().decode("utf-8")
    old = "request_contract.APPLICABILITY_EMS_COMMIT"
    assert old in source
    swapped = source.replace(old, "request_contract.CONFIRMED_EMS_COMMIT", 1)
    assert len(_citation_source_problems(swapped)) == 2
    planted = source + '\nX = manifest.get("ems_authority_pin")\n'
    assert len(_citation_source_problems(planted)) == 1
    assert _citation_source_problems(source) == []


# ---------------------------------------------------------------------------------------------
# Phase 64.1 (WBIND-01, v6.5 audit ruling A1, D64.1-01, D64.1-02): the verify path binds the
# caller's applicability records to the 2.0.3 triple before it may seal SEALED.
# ---------------------------------------------------------------------------------------------


def _miscited_records() -> dict:
    """A1's plant (0726c0d328~1:tests/test_run_service_resume.py:589): one record's citation
    names another EMS commit; every other byte is the pinned 2.0.3 set."""
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
    return records


def _verify_over_miscited(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, records: object = None
) -> tuple:
    """VERIFY_PACKAGE_THEN_SEAL over a fresh residue with `records` when given, else the
    miscited records."""
    from test_run_service_entry import _sealed_state
    from test_run_service_resume import _count, _next, _verify_residue

    if records is None:
        records = _miscited_records()
    store_root, repository_root, run_id = _verify_residue(tmp_path)
    rebuilt = _count(monkeypatch, "_rebuild_document")
    envelope = _next(store_root, repository_root, applicability_records=records)
    monkeypatch.undo()
    return envelope, _sealed_state(store_root, repository_root, run_id), rebuilt


def _verified_rebuild_with_clause_stood_in(stand_in: object) -> object:
    """DDEBT-03 (CR641-W2): a delegate that runs an exec'd copy of the entry's own
    `_verified_rebuild` source with only `_applicability_bound` rebound to `stand_in`. The
    namespace is copied from the entry module INSIDE the delegate, at call time, so any rebinding
    made since (`_count`'s `_rebuild_document` wrapper) is seen (65-RESEARCH.md Pitfall 2). Every
    other call site keeps the real predicate, because the module global is never touched."""
    text = Path(entry.__file__).read_bytes().decode("utf-8")
    [node] = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef) and node.name == "_verified_rebuild"
    ]
    source = ast.get_source_segment(text, node)
    assert source is not None
    code = compile(source, "<65-05 copy of _verified_rebuild>", "exec")

    def delegate(**keywords: object) -> object:
        namespace = dict(vars(entry))
        namespace["_applicability_bound"] = stand_in
        exec(code, namespace)  # noqa: S102 -- R44-113 copy
        return namespace["_verified_rebuild"](**keywords)

    return delegate


def test_verify_over_miscited_applicability_records_seals_failed_interrupted(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D64.1-01, D64.1-02 (WBIND-01, A1): a durable package verified over records whose citation
    is not the 2.0.3 triple seals FAILED interrupted (exit 31), never SEALED and never a
    refusal; the pre-existing package is kept and none is published by this run."""
    from test_run_service_entry import PACKAGE_GOLDEN_PATH
    from test_run_service_resume import _assert_interrupted

    envelope, state, rebuilt = _verify_over_miscited(monkeypatch, tmp_path)
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()


def test_the_verify_applicability_binding_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D64.1-02, DDEBT-03 (CR641-W2): only the 64.1 clause inside `_verified_rebuild` is
    disarmed, by an exec'd copy of `_verified_rebuild` whose `_applicability_bound` is a counting
    stand-in returning True; the module-wide predicate is untouched. Disarmed, the plant seals
    SEALED (the A1 defect) with the stand-in called exactly once, positionally, with the records
    object, the stored manifest and the fixture directory, one rebuild and the golden package;
    while the copy is installed a RESUME over the miscited set still seals BLOCKED NOT_BOUND, so
    the disarm does not leak. Armed before and restored after, it seals FAILED interrupted. Each
    leg on a fresh residue."""
    from test_run_service_entry import CLEAN_DIRECTORY, PACKAGE_GOLDEN_PATH, _sealed_state
    from test_run_service_resume import (
        _assert_interrupted,
        _assert_resume_blocked,
        _next,
        _unconsumed,
    )

    envelope, state, _rebuilt = _verify_over_miscited(monkeypatch, tmp_path)
    _assert_interrupted(envelope, state, "EVALUATING")
    records = _miscited_records()
    calls: list[tuple[tuple, dict]] = []

    def counting(*args, _calls=calls, **kwargs):
        _calls.append((args, kwargs))
        return True

    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(
            entry, "_verified_rebuild", _verified_rebuild_with_clause_stood_in(counting)
        )
        envelope, state, rebuilt = _verify_over_miscited(monkeypatch, tmp_path, records=records)
        store_root, repository_root, run_id = _unconsumed(tmp_path, ())
        resumed = _next(store_root, repository_root, applicability_records=_miscited_records())
        resumed_state = _sealed_state(store_root, repository_root, run_id)
        _assert_resume_blocked(resumed, resumed_state, "SVC_APPLICABILITY_NOT_BOUND", None)
        assert len(calls) == 1, calls
    finally:
        disarm.undo()
    assert len(calls) == 1, calls
    assert calls[0][1] == {}
    assert calls[0][0][0] is records
    assert calls[0][0][1] == chain.manifest_document(state["manifest_bytes"])
    assert calls[0][0][2] == CLEAN_DIRECTORY
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["reason_code"] is None, envelope
    assert entry.exit_code_of(envelope) == 0
    assert state["names"][-1] == "0007-SEALED.json"
    envelope, state, _rebuilt = _verify_over_miscited(monkeypatch, tmp_path)
    _assert_interrupted(envelope, state, "EVALUATING")


def test_resume_over_miscited_applicability_records_is_blocked_not_bound(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Regression guard (planner proposal, not a ruling; RESUME measured BLOCKED in
    64.1-RESEARCH.md M3): a RESUME over the miscited set from each unconsumed residue seals
    BLOCKED SVC_APPLICABILITY_NOT_BOUND (exit 30) before anything is acquired or consumed."""
    from test_run_service_entry import _sealed_state
    from test_run_service_resume import (
        _assert_resume_blocked,
        _consumed_ids,
        _count,
        _next,
        _unconsumed,
    )

    for events in (
        (),
        ("RECEIVED",),
        ("RECEIVED", "VALIDATED"),
        ("RECEIVED", "VALIDATED", "AUTHORIZED"),
    ):
        store_root, repository_root, run_id = _unconsumed(tmp_path, events)
        acquired = _count(monkeypatch, "_acquire_document")
        envelope = _next(store_root, repository_root, applicability_records=_miscited_records())
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, run_id)
        _assert_resume_blocked(envelope, state, "SVC_APPLICABILITY_NOT_BOUND", None)
        assert acquired == [0], events
        assert _consumed_ids(store_root, repository_root) == frozenset(), events
        assert not (store_root / "consumed").exists(), events


# ---------------------------------------------------------------------------------------------
# Phase 65 (DDEBT-01, D65-01, D65-02): FINISH_SEAL refuses an unbound applicability set before
# either arm.
# ---------------------------------------------------------------------------------------------

FINISH_ARMS: Final[tuple[str, ...]] = ("_finishable", "_finishable_beside_stray_package")


def _finish_seal_residue(tmp_path: Path, arm: str) -> tuple[Path, Path]:
    """A FINISH_SEAL residue in a fresh `tmp_path` sub-directory: a SEALED record (the
    `_finishable` arm) or a FAILED interrupted record beside a package (the
    `_finishable_beside_stray_package` arm, as the crash matrix's finished legs)."""
    from test_run_service_entry import _case
    from test_run_service_resume import THROUGH, _residue

    store_root, repository_root = _case(tmp_path)
    if arm == "SEALED":
        _residue(
            store_root,
            repository_root,
            events=THROUGH["EVALUATING"],
            ledger="this",
            package=True,
            terminal_state="SEALED",
        )
    else:
        _residue(
            store_root,
            repository_root,
            events=THROUGH["EVALUATING"],
            ledger="this",
            package=True,
            terminal_state="FAILED",
            reason_code="SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
            stopped_at="EVALUATING",
        )
    return store_root, repository_root


def _recorded_next(store_root: Path, repository_root: Path, **overrides) -> tuple[dict, list]:
    """`_next` with both FINISH_SEAL arms wrapped in memory by a recorder that calls the real
    arm and appends `(name, result)`; undone in `finally`."""
    from test_run_service_resume import _next

    record: list[tuple[str, object]] = []
    arms = pytest.MonkeyPatch()
    try:
        for name in FINISH_ARMS:
            original = getattr(entry, name)

            def recording(*args, _name=name, _original=original, **kwargs):
                result = _original(*args, **kwargs)
                record.append((_name, result))
                return result

            arms.setattr(entry, name, recording)
        envelope = _next(store_root, repository_root, **overrides)
    finally:
        arms.undo()
    return envelope, record


def _assert_finish_refused(envelope: dict) -> None:
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert envelope["terminal_state"] is None, envelope
    assert entry.exit_code_of(envelope) == 34, envelope


FINISHED_OF_ARM: Final[dict[str, tuple[str, int, list[tuple[str, bool]]]]] = {
    "SEALED": ("SEALED", 0, [("_finishable", True)]),
    "FAILED": (
        "FAILED",
        31,
        [("_finishable", False), ("_finishable_beside_stray_package", True)],
    ),
}


def test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms(
    tmp_path: Path,
) -> None:
    """D65-01, D65-02 (DDEBT-01): FINISH_SEAL over records whose citation is not the 2.0.3
    triple returns the existing SVC_APPLICABILITY_NOT_BOUND envelope (terminal_state None, exit
    34), writes nothing and consults neither arm; the same residue then finishes with the bound
    set (SEALED exit 0 through `_finishable`, FAILED exit 31 through
    `_finishable_beside_stray_package`), so the run stays open for a later invocation.

    Reachability: through `main`, `_PINNED_CHECKS` refuses a miscited pinned file first with exit
    34, so the stop is reachable only through in-process `run()`; this test drives `run()`
    (through `test_run_service_resume._next`)."""
    from test_run_service_store import _target_snapshot

    for arm, (state, code, arm_record) in FINISHED_OF_ARM.items():
        store_root, repository_root = _finish_seal_residue(tmp_path / arm, arm)
        before = _target_snapshot(store_root)
        envelope, record = _recorded_next(
            store_root, repository_root, applicability_records=_miscited_records()
        )
        _assert_finish_refused(envelope)
        assert _target_snapshot(store_root) == before, arm
        assert record == [], arm
        envelope, record = _recorded_next(store_root, repository_root)
        assert envelope["terminal_state"] == state, envelope
        assert entry.exit_code_of(envelope) == code, envelope
        assert record == arm_record, arm


def test_the_finish_seal_applicability_stop_is_load_bearing(tmp_path: Path) -> None:
    """D65-02: armed, the miscited set is refused on both arms; with `_applicability_bound`
    replaced in memory by a counting stand-in returning True it finishes (SEALED 0 / FAILED 31)
    with exactly one call, so FINISH_SEAL is the only call site on this path; restored, a fresh
    residue refuses again. Each leg on a fresh residue."""
    from test_run_service_entry import CLEAN_DIRECTORY
    from test_run_service_resume import _next

    for arm in FINISHED_OF_ARM:
        store_root, repository_root = _finish_seal_residue(tmp_path / f"armed-{arm}", arm)
        envelope = _next(store_root, repository_root, applicability_records=_miscited_records())
        _assert_finish_refused(envelope)
    for arm, (state, code, _arm_record) in FINISHED_OF_ARM.items():
        store_root, repository_root = _finish_seal_residue(tmp_path / f"disarmed-{arm}", arm)
        records = _miscited_records()
        calls: list[tuple[tuple, dict]] = []

        def counting(*args, _calls=calls, **kwargs):
            _calls.append((args, kwargs))
            return True

        disarm = pytest.MonkeyPatch()
        try:
            disarm.setattr(entry, "_applicability_bound", counting)
            envelope = _next(store_root, repository_root, applicability_records=records)
        finally:
            disarm.undo()
        assert envelope["terminal_state"] == state, envelope
        assert entry.exit_code_of(envelope) == code, envelope
        assert len(calls) == 1, calls
        assert calls[0][1] == {}
        assert calls[0][0][0] is records
        assert type(calls[0][0][1]) is dict
        assert calls[0][0][1]["control_ids"] == sorted(records)
        assert calls[0][0][2] == CLEAN_DIRECTORY
    for arm in FINISHED_OF_ARM:
        store_root, repository_root = _finish_seal_residue(tmp_path / f"restored-{arm}", arm)
        envelope = _next(store_root, repository_root, applicability_records=_miscited_records())
        _assert_finish_refused(envelope)


def _globals_key(node: ast.AST) -> str | None:
    """The string key of a `globals()["<name>"](...)` call, else None."""
    if not isinstance(node, ast.Call):
        return None
    func = node.func
    if not (
        isinstance(func, ast.Subscript)
        and isinstance(func.value, ast.Call)
        and isinstance(func.value.func, ast.Name)
        and func.value.func.id == "globals"
        and isinstance(func.slice, ast.Constant)
        and type(func.slice.value) is str
    ):
        return None
    return func.slice.value


def test_the_finish_seal_stop_precedes_both_arms() -> None:
    """D65-02 by AST: the first statement of `_existing_run`'s FINISH_SEAL branch is an `if` on
    `globals()["_applicability_bound"](...)` whose body is the one
    `return _envelope(reason_code=terminal.SVC_APPLICABILITY_NOT_BOUND)`, and that call's line
    precedes every `globals()["_finishable"]` and `globals()["_finishable_beside_stray_package"]`
    call in the branch."""
    tree = ast.parse(Path(entry.__file__).read_bytes().decode("utf-8"))
    [function] = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_existing_run"
    ]
    branches = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and isinstance(node.test.left, ast.Name)
        and node.test.left.id == "action"
        and len(node.test.comparators) == 1
        and isinstance(node.test.comparators[0], ast.Attribute)
        and isinstance(node.test.comparators[0].value, ast.Name)
        and node.test.comparators[0].value.id == "recovery"
        and node.test.comparators[0].attr == "FINISH_SEAL"
    ]
    assert len(branches) == 1, len(branches)
    [branch] = branches
    stop = branch.body[0]
    assert isinstance(stop, ast.If), (
        f"no stop: the FINISH_SEAL branch opens with {type(stop).__name__} at line {stop.lineno}"
    )
    bound_calls = [
        node for node in ast.walk(stop.test) if _globals_key(node) == "_applicability_bound"
    ]
    assert len(bound_calls) == 1, "the stop's test does not call globals()['_applicability_bound']"
    assert len(stop.body) == 1 and isinstance(stop.body[0], ast.Return), "stop body"
    returned = stop.body[0].value
    assert isinstance(returned, ast.Call), "stop return"
    assert isinstance(returned.func, ast.Name) and returned.func.id == "_envelope"
    assert [keyword.arg for keyword in returned.keywords] == ["reason_code"]
    value = returned.keywords[0].value
    assert isinstance(value, ast.Attribute) and isinstance(value.value, ast.Name)
    assert (value.value.id, value.attr) == ("terminal", "SVC_APPLICABILITY_NOT_BOUND")
    stop_line = bound_calls[0].lineno
    for name in FINISH_ARMS:
        arm_lines = [node.lineno for node in ast.walk(branch) if _globals_key(node) == name]
        assert arm_lines, name
        assert all(stop_line < line for line in arm_lines), (name, stop_line, arm_lines)


# Phase 65 (DDEBT-02, DDEBT-03, D65-03): exact-type binding and the clause-specific 64.1 leg.


def _entry_function(tree: ast.Module, name: str) -> ast.FunctionDef:
    [function] = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    return function


def _entry_tree() -> ast.Module:
    return ast.parse(Path(entry.__file__).read_bytes().decode("utf-8"))


def test_the_verify_binding_clause_sits_only_in_verified_rebuild() -> None:
    """DDEBT-03 (CR641-W2) by AST: exactly one `globals()["_applicability_bound"]` call sits in
    `_verified_rebuild`, inside the test of its `if not (...)`, after its one
    `globals()["_rebuild_document"]` call; `_verify_inputs_refusal` calls none (R48-01)."""
    tree = _entry_tree()
    rebuild = _entry_function(tree, "_verified_rebuild")
    bound = [node for node in ast.walk(rebuild) if _globals_key(node) == "_applicability_bound"]
    assert len(bound) == 1, len(bound)
    guards = [
        node
        for node in ast.walk(rebuild)
        if isinstance(node, ast.If)
        and isinstance(node.test, ast.UnaryOp)
        and isinstance(node.test.op, ast.Not)
        and any(inner is bound[0] for inner in ast.walk(node.test))
    ]
    assert len(guards) == 1, "the clause is not inside an `if not (...)` test"
    rebuilds = [node for node in ast.walk(rebuild) if _globals_key(node) == "_rebuild_document"]
    assert len(rebuilds) == 1, len(rebuilds)
    assert rebuilds[0].lineno < bound[0].lineno, (rebuilds[0].lineno, bound[0].lineno)
    refusal = _entry_function(tree, "_verify_inputs_refusal")
    named = [
        node
        for node in ast.walk(refusal)
        if _globals_key(node) == "_applicability_bound"
        or (isinstance(node, ast.Name) and node.id == "_applicability_bound")
    ]
    assert named == [], [node.lineno for node in named]


class _LyingRecord(dict):
    """CR641-W1's plant: a record whose `.get("applicability_rule_citations")` returns the
    2.0.3 citation while its stored content stays miscited."""

    def get(self, key, default=None):
        if key == "applicability_rule_citations":
            return _wanted()
        return dict.get(self, key, default)


def _lying_records() -> dict:
    records = _miscited_records()
    first = min(records)
    records[first] = _LyingRecord(records[first])
    return records


def test_a_dict_subclass_with_an_overridden_get_is_refused_through_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D65-03 (DDEBT-02, CR641-W1, SC4): a dict subclass whose `.get` returns the 2.0.3
    citation over a miscited stored record is refused by the binding check through `run()`:
    a fresh run is SVC_APPLICABILITY_NOT_BOUND (exit 34) with nothing written; a VERIFY seals
    FAILED interrupted (exit 31, `0007-FAILED.json`) with one rebuild and the package unchanged."""
    from test_run_service_entry import PACKAGE_GOLDEN_PATH, _case, _files_under, _run
    from test_run_service_resume import _assert_interrupted

    records = _lying_records()
    first = min(records)
    assert type(records[first]) is _LyingRecord
    assert records[first].get("applicability_rule_citations") == _wanted()
    assert dict.get(records[first], "applicability_rule_citations") != _wanted()
    store_root, repository_root = _case(tmp_path / "fresh")
    envelope = _run(store_root, repository_root, applicability_records=records)
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert entry.exit_code_of(envelope) == 34, envelope
    assert _files_under(store_root) == []
    envelope, state, rebuilt = _verify_over_miscited(
        monkeypatch, tmp_path / "verify", records=records
    )
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()


# `record` is pinned here for form, not as a proven gate: its clause is loosened only together
# with the record read in EXACT_CLAUSE_LEGS (D65.1-03, CR651-I2).
EXACT_TYPE_SUBJECTS: Final[frozenset[str]] = frozenset(
    {"applicability_records", "record", "citations", "citations[0]", "manifest", "ids"}
)
EXACT_STR_SUBJECTS: Final[frozenset[str]] = frozenset(
    {"key", "field", "value", "stamp", "name", "control_id"}
)
RECORD_GET_KEYS: Final[tuple[str, str]] = ("applicability_rule_citations", "applicability_source")


def test_applicability_bound_uses_no_isinstance_on_its_inputs() -> None:
    """D65-03 by AST: `_applicability_bound` has no `isinstance` call on the records, a record or
    the citations and no `record.get` call; it has a `type(...) is not` comparison for each of
    the records, the record, the citations, `citations[0]`, the manifest and the ids, and an
    exact-`str` one for the key, field, value, stamp, name and control id; it has two
    `dict.get(record, ...)` calls, whose keys are exactly `applicability_rule_citations` and
    `applicability_source` (CR651R2-I2), and its loop precedes the `document_kind_of` call
    (65-RESEARCH.md Pitfall 3)."""
    function = _entry_function(_entry_tree(), "_applicability_bound")
    loose: list[str] = []
    exact: set[str] = set()
    dict_gets: list[int] = []
    get_keys: list[str] = []
    for node in ast.walk(function):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "isinstance"
            and node.args
            and ast.unparse(node.args[0]) in EXACT_TYPE_SUBJECTS
        ):
            loose.append(f"isinstance({ast.unparse(node.args[0])}, ...) at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            owner = node.func.value
            if isinstance(owner, ast.Name) and node.func.attr == "get":
                if owner.id == "record":
                    loose.append(f"record.get at line {node.lineno}")
                if (
                    owner.id == "dict"
                    and node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "record"
                ):
                    dict_gets.append(node.lineno)
                    if len(node.args) > 1 and isinstance(node.args[1], ast.Constant):
                        get_keys.append(str(node.args[1].value))
        if (
            isinstance(node, ast.Compare)
            and isinstance(node.left, ast.Call)
            and isinstance(node.left.func, ast.Name)
            and node.left.func.id == "type"
            and len(node.left.args) == 1
            and [type(op) for op in node.ops] == [ast.IsNot]
            and isinstance(node.comparators[0], ast.Name)
            and node.comparators[0].id in ("dict", "list", "str")
        ):
            exact.add(ast.unparse(node.left.args[0]))
    assert loose == [], loose
    assert EXACT_TYPE_SUBJECTS <= exact, sorted(EXACT_TYPE_SUBJECTS - exact)
    assert EXACT_STR_SUBJECTS <= exact, sorted(EXACT_STR_SUBJECTS - exact)
    # R65.1-E5 (CR651-C1): the stamp read is the second `dict.get(record, ...)` call.
    assert len(dict_gets) == 2, dict_gets
    assert sorted(get_keys) == sorted(RECORD_GET_KEYS), get_keys
    loops = [node for node in ast.walk(function) if isinstance(node, ast.For)]
    kinds = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "document_kind_of"
    ]
    assert len(loops) == 1 and len(kinds) == 1, (len(loops), len(kinds))
    assert loops[0].lineno < kinds[0].lineno, (loops[0].lineno, kinds[0].lineno)
    handlers = [node for node in ast.walk(function) if isinstance(node, ast.ExceptHandler)]
    assert len(handlers) == 1, [node.lineno for node in handlers]
    [handler] = handlers
    assert isinstance(handler.type, ast.Name) and handler.type.id == "Exception", ast.dump(handler)
    assert len(handler.body) == 1 and isinstance(handler.body[0], ast.Return), handler.lineno
    returned = handler.body[0].value
    assert isinstance(returned, ast.Constant) and returned.value is False, handler.lineno
    owners = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Try) and any(each is handler for each in node.handlers)
    ]
    assert len(owners) == 1, len(owners)
    inside = [node for statement in owners[0].body for node in ast.walk(statement)]
    assert any(node is loops[0] for node in inside), "the loop is outside the try"
    assert any(node is kinds[0] for node in inside), "the kind check is outside the try"


# Phase 65.1 (DDEBT-01, DDEBT-02, D65.1-02): the predicate never raises and requires exact str.


class _RaisingOrderStr(str):
    """CR65-W1's key plant: a records key whose ordering raises."""

    def __lt__(self, other: object) -> bool:
        raise ValueError("planted ordering")

    def __gt__(self, other: object) -> bool:
        raise ValueError("planted ordering")


class _RaisingEqStr(str):
    """CR65-W1's value plant: a citation value or stamp whose comparison raises."""

    __hash__ = str.__hash__

    def __eq__(self, other: object) -> bool:
        raise RuntimeError("planted __eq__")

    def __ne__(self, other: object) -> bool:
        raise RuntimeError("planted __eq__")


class _LiarEqStr(str):
    """CR65-IN-01's plant (OQ6): a str subclass that claims equality with anything."""

    __hash__ = str.__hash__

    def __eq__(self, other: object) -> bool:
        return True

    def __ne__(self, other: object) -> bool:
        return False


HOSTILE_PLANTS: Final[tuple[str, ...]] = ("raising_lt_key", "raising_eq_value", "raising_eq_stamp")


def _hostile_records(plant: str) -> dict:
    """The bound pinned set (not miscited, so only the plant can refuse) with one hostile
    object planted in its first record."""
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    first = min(records)
    if plant == "raising_lt_key":
        return {
            (_RaisingOrderStr(key) if key == first else key): value
            for key, value in records.items()
        }
    if plant == "raising_eq_value":
        citation = records[first]["applicability_rule_citations"][0]
        citation["blob"] = _RaisingEqStr(citation["blob"])
        return records
    assert plant == "raising_eq_stamp", plant
    records[first]["applicability_source"] = _RaisingEqStr(records[first]["applicability_source"])
    return records


def _liar_commit_records() -> dict:
    records = _miscited_records()
    records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = _LiarEqStr("1" * 40)
    return records


def _raised_as_assertion(call: Callable[[], tuple[dict, list]]) -> tuple[dict, list]:
    """The RED wrapper: any raise out of `call` becomes an AssertionError naming it."""
    try:
        return call()
    except Exception as exc:  # the RED wrapper converts every raise
        raise AssertionError(f"run() raised {type(exc).__name__}: {exc}") from exc


@pytest.mark.parametrize("plant", HOSTILE_PLANTS)
def test_finish_seal_over_hostile_applicability_records_is_refused_not_raised(
    plant: str, tmp_path: Path
) -> None:
    """D65.1-02 (CR65-W1): FINISH_SEAL over records holding a key whose ordering raises, a
    citation value whose `__eq__` raises or an `applicability_source` stamp whose `__eq__` raises
    returns the D65-01 envelope (SVC_APPLICABILITY_NOT_BOUND, terminal_state None, exit 34) on
    both arms instead of raising out of `run()`: nothing is written, neither arm is consulted, and
    the same residue then finishes with the bound set, so the run stays open."""
    from test_run_service_store import _target_snapshot

    for arm, (state, code, arm_record) in FINISHED_OF_ARM.items():
        store_root, repository_root = _finish_seal_residue(tmp_path / arm, arm)
        before = _target_snapshot(store_root)
        envelope, record = _raised_as_assertion(
            lambda store_root=store_root, repository_root=repository_root: _recorded_next(
                store_root, repository_root, applicability_records=_hostile_records(plant)
            )
        )
        _assert_finish_refused(envelope)
        assert _target_snapshot(store_root) == before, arm
        assert record == [], arm
        envelope, record = _recorded_next(store_root, repository_root)
        assert envelope["terminal_state"] == state, envelope
        assert entry.exit_code_of(envelope) == code, envelope
        assert record == arm_record, arm


def test_a_str_subclass_citation_is_refused_through_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D65.1-02 (CR65-IN-01, OQ6 folded): a citation `ems_commit` that is a str subclass whose
    `__eq__` claims equality over a miscited value is refused through `run()`: a fresh run is
    SVC_APPLICABILITY_NOT_BOUND (exit 34) with nothing written; a VERIFY seals FAILED interrupted
    (exit 31, `0007-FAILED.json`) with one rebuild and the package unchanged."""
    from test_run_service_entry import PACKAGE_GOLDEN_PATH, _case, _files_under, _run
    from test_run_service_resume import _assert_interrupted

    records = _liar_commit_records()
    planted = records[min(records)]["applicability_rule_citations"][0]["ems_commit"]
    real = _wanted()[0]["ems_commit"]
    assert type(planted) is _LiarEqStr
    assert planted == real
    assert str.__eq__(planted, real) is False
    store_root, repository_root = _case(tmp_path / "fresh")
    envelope = _run(store_root, repository_root, applicability_records=records)
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND"
    assert entry.exit_code_of(envelope) == 34, envelope
    assert _files_under(store_root) == []
    envelope, state, rebuilt = _verify_over_miscited(
        monkeypatch, tmp_path / "verify", records=records
    )
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()


# Phase 65.1 (DDEBT-02, D65.1-03, CR65-W2): one load-bearing leg per
# exact-type clause, each with the plant only that clause stops.


class _ValuesOverrideRecords(dict):
    """values_override: miscited storage whose `values()` returns the bound pinned records."""

    def values(self):  # type: ignore[override]
        from test_run_service_entry import PINNED_RECORDS

        return copy.deepcopy(PINNED_RECORDS).values()


class _LyingCitations(list):
    """lying_list: a citations list whose length, items and iteration all claim the 2.0.3
    citation over a stored `{"x": "y"}` (`__iter__` too: 65.1-RESEARCH.md Pitfall 2)."""

    def __len__(self) -> int:
        return 1

    def __getitem__(self, index):  # type: ignore[override]
        return dict(_wanted()[0])

    def __iter__(self):  # type: ignore[override]
        return iter([dict(_wanted()[0])])


class _NeverUnequalCitation(dict):
    """ne_dict: a citation dict that is never unequal to anything."""

    def __ne__(self, other: object) -> bool:
        return False


class _HashAsStr(str):
    """A str subclass that hashes as `hash_as` and claims equality with anything."""

    def __new__(cls, text: str, hash_as: str) -> Self:
        made = super().__new__(cls, text)
        made._hash_as = hash_as
        return made

    def __hash__(self) -> int:
        return hash(self._hash_as)

    def __eq__(self, other: object) -> bool:
        return True

    def __ne__(self, other: object) -> bool:
        return False


def _values_override_records() -> dict:
    return _ValuesOverrideRecords(_miscited_records())


def _lying_list_records() -> dict:
    records = _miscited_records()
    records[min(records)]["applicability_rule_citations"] = _LyingCitations([{"x": "y"}])
    return records


def _ne_dict_records() -> dict:
    records = _miscited_records()
    first = min(records)
    [citation] = records[first]["applicability_rule_citations"]
    records[first]["applicability_rule_citations"] = [_NeverUnequalCitation(citation)]
    return records


def _liar_key_records() -> dict:
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    first = min(records)
    return {
        (_HashAsStr(first + "~", first) if key == first else key): value
        for key, value in records.items()
    }


def _liar_field_records() -> dict:
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    first = min(records)
    [citation] = records[first]["applicability_rule_citations"]
    records[first]["applicability_rule_citations"] = [
        {
            (_HashAsStr("zzz", "ems_commit") if field == "ems_commit" else field): value
            for field, value in citation.items()
        }
    ]
    return records


def _liar_stamp_records() -> dict:
    """liar_stamp (R65.1-E5, CR651-C1): the bound pinned set with every `applicability_source`
    stamp a str subclass that claims equality with anything. Each keeps the real stamp's text, so
    a VERIFY rebuild is byte-equal and only the stamp's exact-type check refuses the set."""
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    for record in records.values():
        record["applicability_source"] = _LiarEqStr(evaluators.EMS_AUTHORITY)
    return records


def _lookup_caller() -> str:
    """The name of the function whose dict lookup or insertion is comparing a `_CallerKey`
    (two frames up: this helper, then the key's `__eq__` or `__ne__`)."""
    import sys

    return sys._getframe(2).f_code.co_name


class _CallerKey(str):
    """CR651R2-W1's record-key plant: a str subclass with the text `applicability_source` that
    claims equality with that probe for every lookup except those made from
    `_applicability_bound` and from the plant builder below."""

    __hash__ = str.__hash__

    def __eq__(self, other: object) -> bool:
        return _lookup_caller() not in _CALLER_KEY_DENIERS

    def __ne__(self, other: object) -> bool:
        return _lookup_caller() in _CALLER_KEY_DENIERS


def _liar_record_key_records() -> dict:
    """liar_record_key (R65.1-E8, CR651R2-W1): the pinned set with each record's exact-str stamp
    the stand-in `TEST_ONLY_SEAM`, behind a first-inserted `_CallerKey` holding `EMS_AUTHORITY`.
    `_applicability_bound` reads the stand-in stamp and every other reader the real one, so only
    the record-key exact-type check refuses the set."""
    from test_run_service_entry import PINNED_RECORDS

    records = {}
    for control_id, stored in copy.deepcopy(PINNED_RECORDS).items():
        record = {_CallerKey("applicability_source"): evaluators.EMS_AUTHORITY}
        for name, value in stored.items():
            record[name] = value
        record["applicability_source"] = evaluators.TEST_ONLY_SEAM
        records[control_id] = record
    return records


_CALLER_KEY_DENIERS: Final[frozenset[str]] = frozenset(
    {"_applicability_bound", _liar_record_key_records.__name__}
)


EXACT_PLANTS: Final[dict[str, Callable[[], dict]]] = {
    "values_override": _values_override_records,
    "lying_get": _lying_records,
    "lying_list": _lying_list_records,
    "ne_dict": _ne_dict_records,
    "liar_key": _liar_key_records,
    "liar_field": _liar_field_records,
    "liar_value": _liar_commit_records,
    "raising_eq_stamp": lambda: _hostile_records("raising_eq_stamp"),
    "liar_stamp": _liar_stamp_records,
    "liar_record_key": _liar_record_key_records,
}
EXACT_PLANT_IDS: Final[tuple[str, ...]] = (
    "values_override",
    "lying_get",
    "lying_list",
    "ne_dict",
    "liar_key",
    "liar_field",
    "liar_value",
    "raising_eq_stamp",
    "liar_stamp",
    "liar_record_key",
)
EXACT_CLAUSE_LEGS: Final[tuple[tuple[str, tuple[tuple[str, str], ...], str], ...]] = (
    (
        "records_type",
        (
            (
                "type(applicability_records) is not dict",
                "not isinstance(applicability_records, dict)",
            ),
        ),
        "values_override",
    ),
    # The record pair is loosened together on purpose, as defence in depth: neither
    # `type(record)` nor `dict.get(record, ...)` is shown to matter alone (D65.1-03).
    (
        "record_pair",
        (
            ("type(record) is not dict", "not isinstance(record, dict)"),
            (
                'dict.get(record, "applicability_rule_citations")',
                'record.get("applicability_rule_citations")',
            ),
        ),
        "lying_get",
    ),
    (
        "citations_type",
        (("type(citations) is not list", "not isinstance(citations, list)"),),
        "lying_list",
    ),
    ("citation0_type", (("type(citations[0]) is not dict", "False"),), "ne_dict"),
    ("key_str", (("type(key) is not str", "False"),), "liar_key"),
    ("field_str", (("type(field) is not str", "False"),), "liar_field"),
    ("value_str", (("type(value) is not str", "False"),), "liar_value"),
    # R65.1-E5 (CR651-C1): the stamp's exact-type check, before the kind check compares it.
    ("stamp_str", (("type(stamp) is not str", "False"),), "liar_stamp"),
    # R65.1-E8 (CR651R2-W1): the record-key exact-type check, before either `dict.get` read.
    ("record_key_str", (("type(name) is not str", "False"),), "liar_record_key"),
    # R65.1-05: the stamp's exact-type check now refuses the raising stamp before any comparison,
    # so this leg loosens that check too (two clauses together, as `record_pair` does).
    (
        "broad_except",
        (
            ("except Exception:", "except ZeroDivisionError:"),
            ("type(stamp) is not str", "False"),
        ),
        "raising_eq_stamp",
    ),
)


def _applicability_bound_loosened(
    clause_id: str, replacements: tuple[tuple[str, str], ...]
) -> object:
    """An exec'd copy of the entry's `_applicability_bound` with only `clause_id`'s clause
    loosened: each `(old, new)` must occur exactly once in the committed function source (the
    R44-113 `_entry_function_without` mechanism, a text replace instead of a removal)."""
    text = Path(entry.__file__).read_bytes().decode("utf-8")
    original = ast.get_source_segment(
        text, _entry_function(ast.parse(text), "_applicability_bound")
    )
    assert original is not None
    source = original
    for old, new in replacements:
        assert source.count(old) == 1, (clause_id, old, source.count(old))
        source = source.replace(old, new)
    assert source != original, clause_id
    namespace = dict(vars(entry))
    copied = compile(source, f"<65.1-04 loosened copy: {clause_id}>", "exec")
    exec(copied, namespace)  # noqa: S102 -- R44-113 copy
    return namespace["_applicability_bound"]


@pytest.mark.parametrize("clause_id", [row[0] for row in EXACT_CLAUSE_LEGS])
def test_the_exact_type_check_is_load_bearing(
    clause_id: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D65.1-03 (CR65-W2): one leg per exact-type clause of `_applicability_bound`. The entry's
    own function is replaced in memory by a copy with only this clause loosened; the plant only
    this clause stops then reaches SEALED exit 0 on VERIFY (for `broad_except`, a fresh run
    raises the plant's RuntimeError, because VERIFY's own handler masks it). Restored, the plant
    seals FAILED interrupted on VERIFY (and `broad_except`'s plant is SVC_APPLICABILITY_NOT_BOUND,
    exit 34, nothing written, on a fresh run). Each leg on a fresh sub-directory."""
    from test_run_service_entry import _case, _files_under, _run
    from test_run_service_resume import _assert_interrupted

    [(replacements, plant)] = [
        (row[1], row[2]) for row in EXACT_CLAUSE_LEGS if row[0] == clause_id
    ]
    loosened = _applicability_bound_loosened(clause_id, replacements)
    if clause_id == "broad_except":
        disarm = pytest.MonkeyPatch()
        try:
            disarm.setattr(entry, "_applicability_bound", loosened)
            store_root, repository_root = _case(tmp_path / "loosened")
            with pytest.raises(RuntimeError, match="planted __eq__"):
                _run(store_root, repository_root, applicability_records=EXACT_PLANTS[plant]())
        finally:
            disarm.undo()
        store_root, repository_root = _case(tmp_path / "restored")
        envelope = _run(store_root, repository_root, applicability_records=EXACT_PLANTS[plant]())
        assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
        assert entry.exit_code_of(envelope) == 34, envelope
        assert _files_under(store_root) == []
        envelope, state, _rebuilt = _verify_over_miscited(
            monkeypatch, tmp_path / "restored-verify", records=EXACT_PLANTS[plant]()
        )
        _assert_interrupted(envelope, state, "EVALUATING")
        assert state["names"][-1] == "0007-FAILED.json"
        return
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_applicability_bound", loosened)
        envelope, state, _rebuilt = _verify_over_miscited(
            monkeypatch, tmp_path / "loosened", records=EXACT_PLANTS[plant]()
        )
    finally:
        disarm.undo()
    assert envelope["terminal_state"] == "SEALED", (clause_id, envelope)
    assert envelope["reason_code"] is None, (clause_id, envelope)
    assert entry.exit_code_of(envelope) == 0, clause_id
    assert state["names"][-1] == "0007-SEALED.json", clause_id
    envelope, state, _rebuilt = _verify_over_miscited(
        monkeypatch, tmp_path / "restored", records=EXACT_PLANTS[plant]()
    )
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json", clause_id


@pytest.mark.parametrize("plant", EXACT_PLANT_IDS)
def test_each_exact_type_plant_is_refused_through_run(
    plant: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """D65.1-03 (CR65-W2, a parametrised sibling of D65-03's lying-get test): each exact-type
    plant, with the real predicate, is refused through `run()`: a fresh run is
    SVC_APPLICABILITY_NOT_BOUND (exit 34) with nothing written; a VERIFY seals FAILED interrupted
    (exit 31, `0007-FAILED.json`) with one rebuild and the package unchanged."""
    from test_run_service_entry import PACKAGE_GOLDEN_PATH, _case, _files_under, _run
    from test_run_service_resume import _assert_interrupted

    assert (
        sorted(EXACT_PLANT_IDS)
        == sorted(row[2] for row in EXACT_CLAUSE_LEGS)
        == sorted(EXACT_PLANTS)
    )
    store_root, repository_root = _case(tmp_path / "fresh")
    envelope = _run(store_root, repository_root, applicability_records=EXACT_PLANTS[plant]())
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert entry.exit_code_of(envelope) == 34, envelope
    assert _files_under(store_root) == []
    envelope, state, rebuilt = _verify_over_miscited(
        monkeypatch, tmp_path / "verify", records=EXACT_PLANTS[plant]()
    )
    _assert_interrupted(envelope, state, "EVALUATING")
    assert state["names"][-1] == "0007-FAILED.json"
    assert rebuilt == [1]
    assert state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()


# Phase 71 (RDEBT-03, R71-13, CR651-I1): the manifest and its control ids are exact-typed too.

CLEAN_DIRECTORY: Final[Path] = Path("fixture-directory-is-not-read")


class _NeverUnequalList(list):
    """CR651-I1's id plant: a list that claims equality with anything and is never unequal."""

    def __eq__(self, other: object) -> bool:
        return True

    def __ne__(self, other: object) -> bool:
        return False


class _SubDict(dict):
    """CR651-I1's manifest plant: a dict subclass holding the same control ids."""


def _manifest_plants(records: dict) -> tuple[dict, dict, dict, dict]:
    """The good manifest, a dict-subclass manifest, a plain-dict manifest whose control ids
    are a never-unequal list holding one extra id, and (CR71-IN-01, R72-04) a plain-dict
    manifest of the same length whose ids are liar-equal str subclasses of other text, so list
    equality holds only through the liar `__eq__`."""
    ids = sorted(records)
    good = {"control_ids": list(ids)}
    subclass = _SubDict({"control_ids": list(ids)})
    never_unequal = {"control_ids": _NeverUnequalList([*ids, "EMS-CTRL-999"])}
    liar_ids = {"control_ids": [_LiarEqStr("X" + control_id) for control_id in ids]}
    return good, subclass, never_unequal, liar_ids


def _assert_manifest_plants_refused(bound) -> None:
    from test_run_service_entry import PINNED_RECORDS

    good, subclass, never_unequal, liar_ids = _manifest_plants(PINNED_RECORDS)
    assert bound(PINNED_RECORDS, good, CLEAN_DIRECTORY) is True
    assert bound(PINNED_RECORDS, subclass, CLEAN_DIRECTORY) is False
    assert bound(PINNED_RECORDS, never_unequal, CLEAN_DIRECTORY) is False
    assert bound(PINNED_RECORDS, liar_ids, CLEAN_DIRECTORY) is False


def test_a_dict_subclass_or_never_unequal_manifest_is_refused() -> None:
    """R71-13 (CR651-I1): `_applicability_bound` binds the pinned records for a plain-dict
    manifest and refuses a dict-subclass manifest and a never-unequal control-id list."""
    _assert_manifest_plants_refused(entry._applicability_bound)


MANIFEST_LEGS: Final[tuple[tuple[str, tuple[tuple[str, str], ...]], ...]] = (
    ("manifest_type", (("type(manifest) is not dict", "not isinstance(manifest, dict)"),)),
    ("ids_type", (("type(ids) is not list", "False"),)),
    ("control_id_type", (("type(control_id) is not str", "False"),)),
)


def test_a_liar_eq_control_id_manifest_is_refused() -> None:
    """R72-04 (CR71-IN-01, T-72-33): a manifest of same-length liar-equal ids of other text
    binds nothing."""
    from test_run_service_entry import PINNED_RECORDS

    liar_ids = _manifest_plants(PINNED_RECORDS)[3]
    assert entry._applicability_bound(PINNED_RECORDS, liar_ids, CLEAN_DIRECTORY) is False


def test_the_manifest_exact_type_checks_are_load_bearing(capsys) -> None:
    """R71-13 (CR651-I1, T-71-09) and R72-04 (CR71-IN-01): the entry's own function is replaced
    in memory by a copy with one of three manifest clauses (manifest type, ids type, control-id
    type) loosened; its plant is then bound, and the helper is RED with an AssertionError.
    Restored, the real function refuses every plant again."""
    _assert_manifest_plants_refused(entry._applicability_bound)
    for clause_id, replacements in MANIFEST_LEGS:
        loosened = _applicability_bound_loosened(clause_id, replacements)
        with pytest.raises(AssertionError):
            _assert_manifest_plants_refused(loosened)
        with capsys.disabled():
            print(f"\nRED {clause_id} AssertionError")
        _assert_manifest_plants_refused(entry._applicability_bound)


def _liar_seam_stamp_records() -> dict:
    """CR651R2-I1: the bound pinned set with every `applicability_source` stamp a str subclass
    that claims equality with anything, holding the stand-in `TEST_ONLY_SEAM` text. It is not an
    EXACT_PLANTS row: the `liar_stamp` plant keeps the EMS text for its VERIFY leg."""
    from test_run_service_entry import PINNED_RECORDS

    records = copy.deepcopy(PINNED_RECORDS)
    for record in records.values():
        record["applicability_source"] = _LiarEqStr(evaluators.TEST_ONLY_SEAM)
    return records


def test_a_test_only_seam_liar_stamp_is_refused_on_a_fresh_run(capsys, tmp_path: Path) -> None:
    """R71-13 (CR651R2-I1, T-71-11): a fresh run over records stamped by a liar str holding
    `TEST_ONLY_SEAM` is SVC_APPLICABILITY_NOT_BOUND, exit 34, nothing written. With the stamp's
    exact-type check loosened in memory the same fresh run seals; restored, it is refused."""
    from test_run_service_entry import _case, _files_under, _run

    store_root, repository_root = _case(tmp_path / "real")
    envelope = _run(store_root, repository_root, applicability_records=_liar_seam_stamp_records())
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert entry.exit_code_of(envelope) == 34, envelope
    assert _files_under(store_root) == []
    loosened = _applicability_bound_loosened("stamp_str", (("type(stamp) is not str", "False"),))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(entry, "_applicability_bound", loosened)
        store_root, repository_root = _case(tmp_path / "loosened")
        envelope = _run(
            store_root, repository_root, applicability_records=_liar_seam_stamp_records()
        )
        assert envelope["terminal_state"] == "SEALED", envelope
        disarmed_state = envelope["terminal_state"]
    with capsys.disabled():
        # CR71-WR-06 (R71-E4): print what the disarmed leg observed, never a constant RED line.
        print(f"\nDISARMED liar_seam_stamp {disarmed_state}")
    store_root, repository_root = _case(tmp_path / "restored")
    envelope = _run(store_root, repository_root, applicability_records=_liar_seam_stamp_records())
    assert envelope["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", envelope
    assert entry.exit_code_of(envelope) == 34, envelope
    assert _files_under(store_root) == []
