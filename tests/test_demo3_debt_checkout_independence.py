"""D39-05 (TD-02, CR38R3-W1): the GATE-02 binding does not depend on the checkout's line endings.

Two reads turned the binding red on a checkout that converts line endings, although nothing had
changed: the on-disk comparison of the checkpoint with its blob at the ruling commit, and the two
working-tree file digests that `_skeleton_header` embeds. Both are tests-side code. Each fix is
shown here by a planted CRLF copy synthesized from the blob (never from the working tree), with a
vacuity guard, and each fix is paired with a control showing a one-byte content change is still
refused under both line endings.

What stays checkout-dependent, and is not changed here because it would be a forced change to an
existing assertion: in `tests/test_demo3_run_request_ruling_record.py`, the assertion in
`test_run_request_record_binds_to_the_ruling_commit` that compares the blob digest with the
working-tree checkpoint's digest, its `b"\\r" not in raw` assertion on the record file, and the
working-tree equality in `test_the_record_is_judged_against_the_checkpoint_at_head`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_checkout_independence.py
"""

from __future__ import annotations

import hashlib
import inspect
import json
import pathlib
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g
import demo3_run_request_ruling_builder as rb
import demo3_schema_checks as checks
import pytest
from test_demo3_run_request_ruling_record import PACKET_COMMIT_K, RULING_COMMIT_R

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[pathlib.Path] = pathlib.Path(__file__).resolve().parents[1]
RECORD_SHA256: Final[str] = "38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0"
DISK_MESSAGE: Final[str] = "the checkpoint file on disk differs from the blob at the ruling commit"
ENDINGS: Final[tuple[str, ...]] = ("lf", "crlf")


def _crlf(blob: bytes) -> bytes:
    """CRLF bytes synthesized from an LF-only blob; a vacuous plant is refused."""
    assert b"\r" not in blob
    planted = blob.replace(b"\n", b"\r\n")
    assert b"\r" in planted
    return planted


def _ending(blob: bytes, ending: str) -> bytes:
    return _crlf(blob) if ending == "crlf" else blob


def _one_byte_changed(blob: bytes) -> bytes:
    changed = blob.replace(b"e", b"E", 1)
    assert changed != blob
    assert len(changed) == len(blob)
    return changed


def _head() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)


def _checkpoint_at_ruling() -> bytes:
    return rb.blob_bytes_at(RULING_COMMIT_R, g.CHECKPOINT_RELATIVE_PATH)


def _record() -> dict:
    return json.loads(rb.RECORD_PATH.read_bytes())


def _plant_on_disk_checkpoint(monkeypatch, planted: bytes) -> None:
    """Return `planted` for the on-disk checkpoint path only; no file is written."""
    target = REPO_ROOT / g.CHECKPOINT_RELATIVE_PATH
    real = pathlib.Path.read_bytes

    def stub(self: pathlib.Path) -> bytes:
        return planted if self == target else real(self)

    monkeypatch.setattr(pathlib.Path, "read_bytes", stub)


def _binding() -> list[str]:
    return rb.binding_problems(_record(), repository_root=REPO_ROOT)


def test_the_on_disk_checkpoint_comparison_is_checkout_independent(monkeypatch) -> None:
    assert _binding() == []
    _plant_on_disk_checkpoint(monkeypatch, _crlf(_checkpoint_at_ruling()))
    assert _binding() == []


@pytest.mark.parametrize("ending", ENDINGS)
def test_a_changed_on_disk_checkpoint_is_refused_under_both_line_endings(
    monkeypatch, ending: str
) -> None:
    blob = _checkpoint_at_ruling()
    _plant_on_disk_checkpoint(monkeypatch, _ending(_one_byte_changed(blob), ending))
    assert DISK_MESSAGE in _binding()
    monkeypatch.undo()
    assert _binding() == []


def _plant_header_inputs(monkeypatch, tmp_path: pathlib.Path, ending: str) -> None:
    head = _head()
    request = rb.blob_bytes_at(head, builder.REQUEST_RELATIVE_PATH)
    amendment = rb.blob_bytes_at(head, draft.DRAFT_RELATIVE_PATH)
    request_copy = tmp_path / "request.json"
    amendment_copy = tmp_path / "amendment.md"
    request_copy.write_bytes(_ending(request, ending))
    amendment_copy.write_bytes(_ending(amendment, ending))
    monkeypatch.setattr(g, "REQUEST_PATH", request_copy)
    monkeypatch.setattr(g.draft_module, "DRAFT_PATH", amendment_copy)


def test_the_skeleton_header_digests_are_checkout_independent(monkeypatch, tmp_path) -> None:
    _plant_header_inputs(monkeypatch, tmp_path, "lf")
    expected = g._skeleton_header()
    _plant_header_inputs(monkeypatch, tmp_path, "crlf")
    assert g._skeleton_header() == expected


@pytest.mark.parametrize("ending", ENDINGS)
@pytest.mark.parametrize("which", ("request", "draft"))
def test_a_changed_request_or_draft_moves_the_header_digest(
    monkeypatch, tmp_path, which: str, ending: str
) -> None:
    _plant_header_inputs(monkeypatch, tmp_path, ending)
    expected = g._skeleton_header()
    name = "request.json" if which == "request" else "amendment.md"
    target = tmp_path / name
    target.write_bytes(_one_byte_changed(target.read_bytes()))
    assert g._skeleton_header() != expected


def test_the_normalisation_never_hides_a_lone_cr_or_a_cr_bearing_blob() -> None:
    same = rb._on_disk_matches_blob
    assert same(b"a\nb\n", b"a\nb\n")
    assert same(b"a\r\nb\r\n", b"a\nb\n")
    assert not same(b"a\rb\n", b"a\nb\n")
    assert not same(b"a\r\nb\rc\n", b"a\nb\nc\n")
    assert not same(b"a\r\r\nb\n", b"a\nb\n")
    assert same(b"a\r\nb\n", b"a\r\nb\n")
    assert not same(b"a\nb\n", b"a\r\nb\n")
    assert not same(b"a\r\r\nb\n", b"a\r\nb\n")


def test_the_on_disk_comparison_is_load_bearing(monkeypatch) -> None:
    condition = "not _on_disk_matches_blob(on_disk.read_bytes(), at_ruling)"
    source = inspect.getsource(rb._digest_problems)
    assert source.count(condition) == 1
    plant = _one_byte_changed(_checkpoint_at_ruling())
    _plant_on_disk_checkpoint(monkeypatch, plant)
    assert DISK_MESSAGE in _binding()
    namespace = dict(vars(rb))
    exec(source.replace(condition, "False"), namespace)  # noqa: S102
    monkeypatch.setattr(rb, "_digest_problems", namespace["_digest_problems"])
    assert DISK_MESSAGE not in _binding()
    monkeypatch.undo()
    _plant_on_disk_checkpoint(monkeypatch, plant)
    assert DISK_MESSAGE in _binding()


def test_the_ruling_record_bytes_are_unmoved() -> None:
    raw = rb.RECORD_PATH.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == RECORD_SHA256
    at_head = rb.blob_bytes_at(_head(), "docs/demo3/RUN_REQUEST_RULING_RECORD.json")
    assert hashlib.sha256(at_head).hexdigest() == RECORD_SHA256
    rebuilt = rb.build_from_commits(ruling_commit=RULING_COMMIT_R, packet_commit=PACKET_COMMIT_K)
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")


# ---------------------------------------------------------------------------------------------
# Review fix CR39-W9 (39-REVIEW.md). The header digests hash the LF form with no blob to compare
# with, so they cannot tell a CRLF blob from its LF form. That is sound only while the committed
# request and draft hold no CR; the first test below is that precondition, and the second shows
# which CR forms still move the digest and which one the LF form hides.
# ---------------------------------------------------------------------------------------------


CR_MESSAGE: Final[str] = "the committed blob holds a CR byte, so its LF-form digest is not its own"


def cr_bearing_inputs(named_blobs: dict[str, bytes]) -> list[str]:
    """One message per header input whose committed blob holds a CR byte."""
    return [
        f"{name}: {CR_MESSAGE}"
        for name, blob in sorted(named_blobs.items())
        if b"\r" in blob
    ]


def test_the_header_inputs_hold_no_cr_at_head() -> None:
    head = _head()
    names = (builder.REQUEST_RELATIVE_PATH, draft.DRAFT_RELATIVE_PATH)
    blobs = {name: rb.blob_bytes_at(head, name) for name in names}
    assert all(blobs.values())
    assert cr_bearing_inputs(blobs) == []
    for name in names:
        # For an LF-only blob the LF-form digest is the blob's own digest.
        lf_form = blobs[name].replace(b"\r\n", b"\n")
        assert hashlib.sha256(lf_form).hexdigest() == hashlib.sha256(blobs[name]).hexdigest()
        message = (
            f"{name}: the committed blob holds a CR byte, "
            "so its LF-form digest is not its own"
        )
        for planted in (_crlf(blobs[name]), blobs[name].replace(b"\n", b"\r", 1)):
            assert planted != blobs[name]
            assert cr_bearing_inputs(dict(blobs, **{name: planted})) == [message]


@pytest.mark.parametrize("form", ("lone_cr", "cr_cr_lf", "cr_inside_a_line"))
@pytest.mark.parametrize("which", ("request", "draft"))
def test_a_cr_that_is_not_a_line_ending_moves_the_header_digest(
    monkeypatch, tmp_path, which: str, form: str
) -> None:
    _plant_header_inputs(monkeypatch, tmp_path, "lf")
    expected = g._skeleton_header()
    target = tmp_path / ("request.json" if which == "request" else "amendment.md")
    original = target.read_bytes()
    assert b"\r" not in original and original.count(b"\n") >= 2
    at = original.index(b"\n")
    changed = {
        "lone_cr": original[:at] + b"\r" + original[at + 1 :],
        "cr_cr_lf": original[:at] + b"\r\r\n" + original[at + 1 :],
        "cr_inside_a_line": original[: at + 2] + b"\r" + original[at + 2 :],
    }[form]
    assert changed != original and changed.replace(b"\r\n", b"\n") != original
    target.write_bytes(changed)
    assert g._skeleton_header() != expected
    # The one form the LF form hides, by design: a single CRLF among LF line endings.
    target.write_bytes(original[:at] + b"\r\n" + original[at + 1 :])
    assert g._skeleton_header() == expected
    target.write_bytes(original)
    assert g._skeleton_header() == expected
