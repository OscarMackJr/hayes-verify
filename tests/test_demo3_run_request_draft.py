"""Phase 38 plan 04 tests: the draft Scope amendment (GATE-01, draft half).

The draft is rendered by code from the run-authorization request, is headed AGENT DRAFT -- NOT
ADOPTED, authorizes no run, carries one literal slot for the owner and holds no words of approval.
Nothing here is a developer ruling. CLAUDE.md is only ever read.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_draft.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
import textwrap
from pathlib import Path
from typing import Final

import demo3_design_gate as design_gate
import demo3_fixture_run_hygiene as hygiene
import demo3_run_request_builder as b
import demo3_run_request_draft as d
import demo3_run_request_endpoints as endpoints
import demo3_run_request_imports as imports
import pytest

ROOT: Final[Path] = d.REPO_ROOT
CLAUDE_BYTES: Final[bytes] = (ROOT / "CLAUDE.md").read_bytes()
CLAUDE_TEXT: Final[str] = CLAUDE_BYTES.decode("utf-8")
TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
BARE_WORD: Final[str] = "support" + "ed"
MODAL_WORD: Final[str] = "shou" + "ld"


def _request() -> dict:
    return json.loads(b.REQUEST_PATH.read_bytes().decode("utf-8"))


def _draft() -> str:
    return d.DRAFT_PATH.read_bytes().decode("utf-8")


def _v41_section() -> str:
    return CLAUDE_TEXT[CLAUDE_TEXT.index("## Scope amendment") :]


def test_the_committed_draft_equals_the_renderers_output() -> None:
    request = _request()
    raw = d.DRAFT_PATH.read_bytes()
    assert raw == d.render_draft_amendment(request).encode("utf-8")
    assert raw.count(b"\r") == 0
    assert raw.endswith(b"\n") and not raw.endswith(b"\n\n")
    shifted = copy.deepcopy(request)
    shifted["pre_registered_counts"]["phase_34"]["live_reachable_count"] += 1
    assert d.render_draft_amendment(shifted) != d.render_draft_amendment(request)


def test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run() -> None:
    draft = _draft()
    request = _request()
    lines = draft.split("\n")
    assert lines[0] == d.DRAFT_BANNER
    assert d.NOT_ADOPTED_MARK in lines[0]
    assert d.DRAFT_NOT_APPLIED_STATEMENT in lines
    assert request["statements"]["no_run"] in lines
    assert b.NO_RUN_STATEMENT in lines
    assert b.authorizing_text_problems(draft) == []
    for term in b.AUTHORIZING_TERMS:
        planted = b.authorizing_text_problems(draft + "\n" + term)
        assert planted == [f"term present: {term}"] or f"term present: {term}" in planted, term
    for slot in d.SLOTS:
        assert draft.count(slot) == 1, slot
    assert d.slot_problems(draft) == []
    replaced = draft.replace(d.SLOT_OWNER, TEST_INPUT)
    assert d.slot_problems(replaced) == [f"slot {d.SLOT_OWNER} occurs 0 times"]
    assert set(d.SLOT_ITEMS) == set(d.SLOTS)


def test_the_draft_names_the_target_endpoints_classes_and_the_count() -> None:
    draft = _draft()
    request = _request()
    proposal, list_a = request["target_proposal"], request["endpoints"]["list_a"]
    assert proposal["repository"] in draft and proposal["commit"] in draft
    for template in list_a["path_templates"]:
        assert template in draft, template
    assert len(list_a["path_templates"]) == 4
    assert list_a["methods"][0] in draft and list_a["host"] in draft
    classes = request["profile_and_classes"]["class_names"]
    assert len(classes) == 6
    for name in classes:
        assert name in draft, name
    head = "**Not permitted by this draft.**"
    not_permitted = [x for x in draft.split("\n") if x.startswith(head)]
    assert len(not_permitted) == 1
    codes = [e["source_code"] for e in request["endpoints"]["source_entries"]
             if e["group"] == "LIST_B_NOT_BUILT"]
    assert len(codes) == 9 and d.GRAPHQL_CODE in codes
    for code in codes:
        assert code in not_permitted[0], code
    assert endpoints.GRAPHQL_NOTE in not_permitted[0]
    total = 0
    for relative in (b.PHASE_34_COUNTS_PATH, b.POST_CRITERIA_COUNTS_PATH):
        raw = (ROOT / relative).read_bytes()
        record = json.loads(raw.decode("utf-8"))
        digest = hashlib.sha256(raw).hexdigest()
        reached, size = record["live_reachable_count"], record["control_total"]
        assert f"{reached} of {size} ({relative}, sha256 {digest})" in draft
        total = record["control_total"]
    assert total == 21


def test_the_draft_holds_no_words_of_approval() -> None:
    draft = _draft()
    assert b.approval_text_problems(draft, CLAUDE_TEXT) == []
    sentence = b.APPROVAL_RE.findall(CLAUDE_TEXT)
    assert len(sentence) == 1
    planted = b.approval_text_problems(draft + "\n" + sentence[0], CLAUDE_TEXT)
    assert len(planted) == 1
    assert d.SLOT_OWNER in draft


def test_the_carried_over_clauses_occur_in_the_v41_amendment() -> None:
    section = d.collapse(_v41_section())
    carried = (d.CARRIED_BOUNDS, d.CARRIED_CONSUMED, d.CARRIED_REST, d.CARRIED_WHO,
               d.CARRIED_NO_AGENT)
    lines = _draft().split("\n")
    for clause in carried:
        assert d.collapse(clause) in section, clause
        altered = d.collapse(clause).replace(" ", " one ", 1)
        assert altered != d.collapse(clause) and altered not in section, clause
        block = [x for x in lines if clause in x]
        assert len(block) == 1, clause
        assert block[0].index(d.CARRIED_OVER_LABEL) < block[0].index(clause)
    assert d.EXPIRY_CLAUSE in lines and d.MILESTONE_CLAUSE in lines


def test_binding_substitutes_only_bound_slots() -> None:
    draft = _draft()
    repository = _request()["target_proposal"]["repository"]
    bound = d.bind_slots(draft, {d.SLOT_TARGET: repository})
    permit = next(x for x in bound.split("\n") if x.startswith("**Would permit"))
    assert f"against {repository} at" in permit
    for slot in (d.SLOT_RUN, d.SLOT_SHA, d.SLOT_OWNER):
        assert bound.count(slot) == 1, slot
    assert bound.startswith(d.DRAFT_BANNER)
    assert bound.replace(repository, d.SLOT_TARGET, 1) == draft
    with pytest.raises(ValueError):
        d.bind_slots(draft, {"<NOT A SLOT>": "x"})
    with pytest.raises(ValueError):
        d.bind_slots(draft, {d.SLOT_RUN: "x " + d.SLOT_OWNER})


def test_the_draft_passes_the_wording_sweeps() -> None:
    draft = _draft()
    assert hygiene.hygiene_problems([d.DRAFT_PATH]) == []
    bare = re.compile(r"(?i)\b" + BARE_WORD + r"\b")
    assert bare.search(draft) is None
    assert design_gate.PREFERENCE_RE.search(draft) is None
    assert design_gate.AGENT_CONCLUSION_PATTERN.search(draft) is None
    planted = draft + "\nThis line " + MODAL_WORD + " be found.\n"
    assert design_gate.AGENT_CONCLUSION_PATTERN.search(planted) is not None


def test_the_draft_module_imports_no_network_capable_module(tmp_path: Path) -> None:
    module = Path(d.__file__).resolve()
    assert imports.import_problems(module, repository_root=ROOT, strict=True) == []
    sibling = tmp_path / "tests" / "planted_sibling.py"
    sibling.parent.mkdir()
    sibling.write_bytes(b"import urllib.request\n")
    reached = imports.import_problems(sibling, repository_root=tmp_path, strict=True)
    assert reached == ["planted_sibling.py: network-capable import urllib"]


def test_the_draft_amendment_is_not_applied_to_claude_md() -> None:
    assert d.applied_problems(CLAUDE_TEXT) == []
    for marker in d.APPLIED_MARKERS:
        planted = d.applied_problems(CLAUDE_TEXT + "\n" + marker + "\n")
        assert f"draft marker present: {marker}" in planted, marker
    assert d.applied_problems(CLAUDE_TEXT + "\n" + d.DRAFT_ID) == [
        f"draft marker present: {d.DRAFT_ID}"
    ]
    assert d.applied_problems(CLAUDE_TEXT + "\n" + d.DRAFT_DISTINCTIVE) == [
        f"draft marker present: {d.DRAFT_DISTINCTIVE}"
    ]
    assert len(d.applied_problems(CLAUDE_TEXT + "\n" + d.DRAFT_SENTINEL_HEADING)) == 2
    wrapped = "\n".join(textwrap.fill(x, width=60) for x in _draft().split("\n"))
    assert wrapped != _draft()
    assert len(d.applied_problems(CLAUDE_TEXT + "\n\n" + wrapped)) >= 3
    unrelated = CLAUDE_TEXT + "\n## Unrelated later section\n\nOne unrelated sentence.\n"
    assert d.applied_problems(unrelated) == []


def test_claude_md_is_unedited_in_place() -> None:
    assert len(CLAUDE_BYTES) >= d.CLAUDE_PREFIX_LENGTH
    assert d.claude_prefix_problems(CLAUDE_BYTES) == []
    edited = bytearray(CLAUDE_BYTES)
    edited[100] ^= 0x01
    assert d.claude_prefix_problems(bytes(edited)) != []
    assert d.claude_prefix_problems(CLAUDE_BYTES[: d.CLAUDE_PREFIX_LENGTH - 1]) != []
    assert d.claude_prefix_problems(CLAUDE_BYTES + b"\n## Unrelated later section\n") == []
    crlf = CLAUDE_BYTES.replace(b"\n", b"\r\n")
    assert d.claude_prefix_problems(crlf) != []
