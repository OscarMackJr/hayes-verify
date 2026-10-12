"""D38 GATE-02 ruling-record tests (38-11): the record is bound to the ruling commit.

The record is built by code from the checkpoint record's blob at its ruling commit and from the
packet, request and draft blobs at the freeze commit. These tests bind it to the ruling commit,
check that it transcribes the checkpoint verbatim, that an unruled item stays open, that the
record validates against its closed schema, and that it authorizes nothing. Every expectation is
read from the checkpoint blob at the ruling commit; no ruled value is typed here.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_ruling_record.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from typing import Final

import demo3_field_measurement as m
import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g
import demo3_run_request_ruling_builder as rb
import demo3_schema_checks as checks
import pytest
import test_demo3_run_request_hygiene as hygiene_tests
import test_demo3_run_request_ruling_builder as builder_tests
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader

# The ruling commit, as 38-10-SUMMARY.md records it (R).
RULING_COMMIT_R: Final[str] = "d667f67bdae58ed821e0758f7c6423d7d730e7a7"
# The freeze (packet) commit, as 38-10-SUMMARY.md records it (K).
PACKET_COMMIT_K: Final[str] = "565dd1c750a6e01cd3d2d1096b522492d717193d"
ASKED_ON: Final[str] = "2026-01-01"


def _raw_record() -> bytes:
    return rb.RECORD_PATH.read_bytes()


def _record() -> dict:
    return json.loads(_raw_record())


def _schema() -> dict:
    return json.loads(rb.SCHEMA_PATH.read_bytes())


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _head() -> str:
    return reader.resolve_head_commit(repository_root=g.REPO_ROOT)


def _text_at(commit: str) -> str:
    return rb.blob_bytes_at(commit, g.CHECKPOINT_RELATIVE_PATH).decode("utf-8")


def _parent_of_r() -> str:
    return reader.read_commit(RULING_COMMIT_R, repository_root=g.REPO_ROOT)["parents"][0]


def test_run_request_record_binds_to_the_ruling_commit() -> None:
    raw = _raw_record()
    assert b"\r" not in raw
    record = json.loads(raw)
    assert record["checkpoint"]["ruling_commit"] == RULING_COMMIT_R
    assert record["review_packet"]["commit"] == PACKET_COMMIT_K
    assert rb.binding_problems(record, repository_root=g.REPO_ROOT) == []
    root = g.REPO_ROOT
    assert reader.is_ancestor(RULING_COMMIT_R, _head(), repository_root=root)
    parents = reader.read_commit(RULING_COMMIT_R, repository_root=root)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], RULING_COMMIT_R, repository_root=root)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    blob_raw = rb.blob_bytes_at(RULING_COMMIT_R, g.CHECKPOINT_RELATIVE_PATH)
    digest = hashlib.sha256(blob_raw).hexdigest()
    assert digest == record["checkpoint"]["sha256_at_ruling_commit"]
    assert digest == hashlib.sha256(g.CHECKPOINT_PATH.read_bytes()).hexdigest()
    rebuilt = rb.build_from_commits(ruling_commit=RULING_COMMIT_R, packet_commit=PACKET_COMMIT_K)
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    drifted = copy.deepcopy(record)
    flipped = "1" if digest[0] == "0" else "0"
    drifted["checkpoint"]["sha256_at_ruling_commit"] = flipped + digest[1:]
    assert drifted["checkpoint"]["sha256_at_ruling_commit"] != digest
    assert raw != checks.canonical_text(drifted).encode("utf-8")
    assert rb.binding_problems(drifted, repository_root=root) != []


def test_the_record_is_judged_against_the_checkpoint_at_head() -> None:
    at_head = rb.blob_bytes_at(_head(), g.CHECKPOINT_RELATIVE_PATH)
    at_ruling = rb.blob_bytes_at(RULING_COMMIT_R, g.CHECKPOINT_RELATIVE_PATH)
    assert at_head == at_ruling
    assert at_head == g.CHECKPOINT_PATH.read_bytes()


def test_the_record_cannot_be_built_from_any_commit_before_the_ruling() -> None:
    with pytest.raises(rb.CheckpointNotPerformedError):
        rb.build_from_commits(ruling_commit=PACKET_COMMIT_K, packet_commit=PACKET_COMMIT_K)
    with pytest.raises(rb.CheckpointNotPerformedError):
        rb.build_from_commits(ruling_commit=_parent_of_r(), packet_commit=PACKET_COMMIT_K)
    early = copy.deepcopy(_record())
    early["checkpoint"]["ruling_commit"] = PACKET_COMMIT_K
    assert rb.binding_problems(early, repository_root=g.REPO_ROOT) != []
    assert rb.binding_problems(_record(), repository_root=g.REPO_ROOT) == []


def test_the_record_transcribes_the_checkpoint_at_r_verbatim() -> None:
    record = _record()
    text = _text_at(RULING_COMMIT_R)
    selections = g.ruled_selection(text)
    assert [entry["item_id"] for entry in record["items"]] == list(g.ITEM_IDS)
    for entry in record["items"]:
        item = entry["item_id"]
        question = g.asked_question(text, item)
        labels = g.offered_labels(text, item)
        selected = selections[item]
        assert entry["question_as_asked"] == (question or rb.NOT_YET_ASKED), item
        expected_labels = list(labels) if labels is not None and question is not None else []
        assert entry["options_offered"] == expected_labels, item
        assert entry["option_selected_verbatim"] == (selected or rb.NOT_YET_RULED), item
        assert entry["selection_kind"] == g.selection_kind(text, item), item
        assert entry["ruled_value"] == g.ruled_value(text, item), item
        if selected is None:
            assert entry["free_text_notes_verbatim"] == rb.NOTES_NONE, item
        elif entry["selection_kind"] == g.OTHER_FREE_TEXT:
            typed = g.decode_notes(entry["free_text_notes_verbatim"])
            assert typed == g.decoded_notes(text, item), item
    altered = copy.deepcopy(record)
    altered["items"][0]["question_as_asked"] += " "
    assert altered["items"][0]["question_as_asked"] != record["items"][0]["question_as_asked"]
    assert checks.canonical_text(altered) != checks.canonical_text(record)


def _partial_record() -> dict:
    """A synthetic partly performed checkpoint, a plain test input built in memory."""
    first = g.ITEM_IDS[0]
    answers = {first: (g.OFFERED_OPTIONS[first][0], None)}
    text = g.apply_answers(g.render_checkpoint_skeleton(), answers, asked_on=ASKED_ON)
    request_raw = rb.blob_bytes_at(PACKET_COMMIT_K, builder.REQUEST_RELATIVE_PATH)
    draft_raw = rb.blob_bytes_at(PACKET_COMMIT_K, draft.DRAFT_RELATIVE_PATH)
    return rb.build_ruling_record(
        text,
        ruling_commit="0" * 40,
        checkpoint_sha256="0" * 64,
        packet_commit="0" * 40,
        packet_sha256="0" * 64,
        request=json.loads(request_raw),
        request_sha256="0" * 64,
        draft_text=draft_raw.decode("utf-8"),
        draft_sha256="0" * 64,
    )


def _open_listing_problems(record: dict, text: str) -> list[str]:
    problems: list[str] = []
    ruled = {item: g.ruled_value(text, item) for item in g.ITEM_IDS}
    if record["open_items"] != [i for i in g.ITEM_IDS if ruled[i] == g.NOT_RULED]:
        problems.append("open_items differs from the parser's unruled items")
    unasked = [i for i in g.ITEM_IDS if g.asked_question(text, i) is None]
    if record["unasked_items"] != unasked:
        problems.append("unasked_items differs from the parser's unasked items")
    if sorted(record["asked_items"] + record["unasked_items"]) != sorted(g.ITEM_IDS):
        problems.append("asked and unasked items do not partition the items")
    entries = {entry["item_id"]: entry for entry in record["items"]}
    for item in unasked:
        entry = entries[item]
        reads = (entry["question_as_asked"], entry["option_selected_verbatim"])
        if reads != (rb.NOT_YET_ASKED, rb.NOT_YET_RULED):
            problems.append(f"{item}: an unasked item does not read as unasked")
        if entry["selection_kind"] != g.NOT_ASKED or entry["ruled_value"] != g.NOT_RULED:
            problems.append(f"{item}: an unasked item reads as asked or ruled")
    return problems


def test_unruled_items_are_listed_open_and_nothing_is_inferred() -> None:
    record = _record()
    assert _open_listing_problems(record, _text_at(RULING_COMMIT_R)) == []
    partial = _partial_record()
    first = g.ITEM_IDS[0]
    assert partial["asked_items"] == [first]
    assert partial["unasked_items"] == list(g.ITEM_IDS[1:])
    assert partial["open_items"] == list(g.ITEM_IDS[1:])
    partial_text = g.apply_answers(
        g.render_checkpoint_skeleton(),
        {first: (g.OFFERED_OPTIONS[first][0], None)},
        asked_on=ASKED_ON,
    )
    assert _open_listing_problems(partial, partial_text) == []
    listed_ruled = copy.deepcopy(partial)
    listed_ruled["open_items"] = []
    assert _open_listing_problems(listed_ruled, partial_text) != []
    inferred = copy.deepcopy(partial)
    inferred["items"][1]["ruled_value"] = inferred["items"][0]["ruled_value"]
    assert _open_listing_problems(inferred, partial_text) != []


def test_the_record_validates_against_its_committed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert schema == rb.build_ruling_schema()
    assert rb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
    assert _errors(schema, record) == []
    for path in checks.dict_node_paths(record):
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"
    assert checks.open_object_problems(schema) == []
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    basis = builder_tests.CAP_BASIS
    assert checks.cap_problems(schema, cap_basis=basis, measurement=measurement) == []
    opened = copy.deepcopy(schema)
    del opened["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_record_authorizes_nothing_and_the_draft_is_not_applied() -> None:
    record = _record()
    assert record["authorization_status"] == "NO_RUN_AUTHORIZED"
    assert record["bound_draft"]["status"] == "NOT_APPLIED"
    claude = g.REPO_ROOT / "CLAUDE.md"
    assert draft.applied_problems(claude.read_bytes().decode("utf-8")) == []
    assert draft.claude_prefix_problems(claude.read_bytes()) == []
    relative = hygiene_tests.RULING_JSON
    text = hygiene_tests._check_text(relative, _raw_record())
    assert builder.authorizing_text_problems(text) == []
    planted = text + " " + builder.AUTHORIZING_TERMS[0]
    assert builder.authorizing_text_problems(planted) != []
    appended = claude.read_bytes().decode("utf-8") + draft.DRAFT_PATH.read_bytes().decode("utf-8")
    assert draft.applied_problems(appended) != []


NOT_ANCESTOR: Final[str] = "the ruling commit is not an ancestor of HEAD"
NOT_ONE_PARENT: Final[str] = "parents, not exactly one"
NOT_CHECKPOINT: Final[str] = "the ruling commit did not change the checkpoint record"


def _messages() -> list[str]:
    return rb.binding_problems(_record(), repository_root=g.REPO_ROOT)


def _plant_not_an_ancestor(monkeypatch) -> None:
    real = reader.is_ancestor
    head = _head()

    def stub(ancestor: str, descendant: str, **kwargs: object) -> bool:
        if (ancestor, descendant) == (RULING_COMMIT_R, head):
            return False
        return real(ancestor, descendant, **kwargs)

    monkeypatch.setattr(reader, "is_ancestor", stub)


def _plant_two_parents(monkeypatch) -> None:
    real = reader.read_commit

    def stub(commit: str, **kwargs: object) -> dict:
        found = dict(real(commit, **kwargs))
        if commit == RULING_COMMIT_R:
            found["parents"] = [*found["parents"], PACKET_COMMIT_K]
        return found

    monkeypatch.setattr(reader, "read_commit", stub)


def _plant_checkpoint_untouched(monkeypatch) -> None:
    real = reader.diff_tree_blobs

    def stub(base: str, target: str, **kwargs: object) -> dict:
        found = dict(real(base, target, **kwargs))
        if target == RULING_COMMIT_R:
            found.pop(g.CHECKPOINT_RELATIVE_PATH, None)
        return found

    monkeypatch.setattr(reader, "diff_tree_blobs", stub)


def _history_without(monkeypatch, condition: str, replacement: str) -> None:
    """Replace `_history_problems` by itself with one limb removed, in memory only."""
    import inspect

    source = inspect.getsource(rb._history_problems)
    assert source.count(condition) == 1
    namespace = dict(vars(rb))
    exec(source.replace(condition, replacement), namespace)  # noqa: S102
    monkeypatch.setattr(rb, "_history_problems", namespace["_history_problems"])


LIMBS: Final[tuple] = (
    (
        NOT_ANCESTOR,
        _plant_not_an_ancestor,
        'problems.append("the ruling commit is not an ancestor of HEAD")',
        "pass",
    ),
    (NOT_ONE_PARENT, _plant_two_parents, "if len(parents) != 1:", "if False:"),
    (
        NOT_CHECKPOINT,
        _plant_checkpoint_untouched,
        "if g.CHECKPOINT_RELATIVE_PATH not in changed:",
        "if False:",
    ),
)


@pytest.mark.parametrize(("message", "plant", "condition", "replacement"), LIMBS)
def test_each_history_limb_of_the_binding_check_is_load_bearing(
    monkeypatch, message: str, plant, condition: str, replacement: str
) -> None:
    assert _messages() == []
    plant(monkeypatch)
    planted = _messages()
    assert any(message in problem for problem in planted), message
    others = [limb[0] for limb in LIMBS if limb[0] != message]
    assert not any(other in problem for other in others for problem in planted)
    monkeypatch.undo()
    assert _messages() == []
    plant(monkeypatch)
    _history_without(monkeypatch, condition, replacement)
    assert not any(message in problem for problem in _messages()), message
    monkeypatch.undo()
    assert _messages() == []
