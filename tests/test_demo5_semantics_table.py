"""D5SEM-03: the ruled report-read semantics table, committed as data, and its lookup.

D76-05: the table lives at `docs/demo5/SEMANTICS_TABLE.json`. D76-06: it holds the rows sitting 1
ruled, copied from the Phase 75 draft at the draft commit that sitting cited, with
`proposed_category` renamed `category`. This test is the only reader of `.planning/`: it compares
the data file with `ruled_rows_in_order` (the CR-01-fixed, order-aware closure of 76-01) over the
committed sittings, so a later re-ruling or a hand edit turns it red. No src code reads
`.planning/`.

D76-07: `hayes_verify.demo5_semantics` loads the table and looks a (field, value, qualifier) key up,
refusing an unknown or ambiguous key with no default branch. Q9 ("PASS (criterion matched)"
(Recommended)) fixes how PASS is displayed; this test reads the selection from the rulings file
rather than retyping it.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo5_semantics_table.py
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Final

import pytest
import test_demo5_semantics_checkpoint as checkpoint
import test_demo5_semantics_draft as draft_mod

from hayes_verify import demo5_semantics as semantics

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
TABLE_PATH: Final[Path] = REPO_ROOT / "docs" / "demo5" / "SEMANTICS_TABLE.json"
TABLE_RECORD_KIND: Final[str] = "DEMO5_SEMANTICS_TABLE"
TABLE_VERSION: Final[int] = 1


def load_committed_table() -> dict:
    return json.loads(TABLE_PATH.read_bytes().decode("utf-8"))


def _as_draft_row(row: dict) -> dict:
    """The table row with `category` renamed back to `proposed_category`, key order kept."""
    return {
        ("proposed_category" if key == "category" else key): value for key, value in row.items()
    }


def table_problems(table: dict, ruled_draft: dict, ruled: dict, unruled: list) -> list[str]:
    """Every way the table differs from what the committed sittings ruled."""
    problems: list[str] = []
    if table.get("record_kind") != TABLE_RECORD_KIND:
        problems.append(f"record_kind is {table.get('record_kind')!r}")
    if table.get("table_version") != TABLE_VERSION:
        problems.append(f"table_version is {table.get('table_version')!r}")
    if table.get("categories") != ruled_draft["categories"]:
        problems.append(f"categories differ from the draft: {table.get('categories')!r}")
    rows = table.get("rows")
    if not isinstance(rows, list):
        return [*problems, "rows is not a list"]
    table_ids = [row.get("row_id") for row in rows]
    draft_ids = [row["row_id"] for row in ruled_draft["rows"]]
    if table_ids != draft_ids:
        problems.append(
            f"row ids differ from the draft: missing {sorted(set(draft_ids) - set(table_ids))}, "
            f"added {sorted(set(table_ids) - set(draft_ids))}, or reordered"
        )
    draft_by_id = {row["row_id"]: row for row in ruled_draft["rows"]}
    for row in rows:
        if "proposed_category" in row:
            problems.append(f"{row.get('row_id')}: carries proposed_category")
        shown = draft_by_id.get(row.get("row_id"))
        if shown is not None and _as_draft_row(row) != shown:
            problems.append(f"{row.get('row_id')}: differs from the draft row")
    categories = {row.get("row_id"): row.get("category") for row in rows}
    if categories != ruled:
        differing = sorted(
            key for key in set(categories) | set(ruled) if categories.get(key) != ruled.get(key)
        )
        problems.append(f"row categories differ from the ruling: {differing}")
    if unruled:
        problems.append(f"unruled after the committed sittings: {list(unruled)}")
    if table.get("excluded_vocabularies") != ruled_draft["excluded_vocabularies"]:
        problems.append("excluded_vocabularies differ from the draft")
    return problems


def ruled_draft_commit() -> str:
    """The draft commit sitting 1 cited, read from its Draft line (never retyped)."""
    match = checkpoint.DRAFT_LINE_RE.search(checkpoint.committed_sitting_texts()[0])
    assert match is not None, "sitting 1 has no Draft line"
    return match.group(1)


def ruled_draft_at(commit: str) -> dict:
    return json.loads(checkpoint.git_draft_at(commit)[0])


def test_the_table_equals_the_ruled_rows_of_the_committed_sittings() -> None:
    commit = ruled_draft_commit()
    ruled_draft = ruled_draft_at(commit)
    texts = checkpoint.committed_sitting_texts()
    ruled, unruled = checkpoint.ruled_rows_in_order(ruled_draft, texts, checkpoint.git_draft_at)
    assert checkpoint.amendment_problems(texts, checkpoint.git_draft_at) == []
    table = load_committed_table()
    assert table_problems(table, ruled_draft, ruled, unruled) == []
    assert table["ruled_from"]["draft_commit"] == commit


def test_the_table_equality_is_load_bearing() -> None:
    commit = ruled_draft_commit()
    ruled_draft = ruled_draft_at(commit)
    texts = checkpoint.committed_sitting_texts()
    ruled, unruled = checkpoint.ruled_rows_in_order(ruled_draft, texts, checkpoint.git_draft_at)
    table = load_committed_table()
    assert table_problems(table, ruled_draft, ruled, unruled) == []

    def planted(change) -> dict:
        changed = copy.deepcopy(table)
        change(changed)
        assert changed != table
        return changed

    def category_changed(t: dict) -> None:
        t["rows"][0]["category"] = "failed" if t["rows"][0]["category"] != "failed" else "blocked"

    def row_dropped(t: dict) -> None:
        del t["rows"][5]

    def phantom_added(t: dict) -> None:
        phantom = copy.deepcopy(t["rows"][-1])
        phantom["row_id"] = "R999"
        t["rows"].append(phantom)

    def reason_changed(t: dict) -> None:
        t["rows"][3]["reason"] = t["rows"][3]["reason"] + " (changed)"

    def exclusion_changed(t: dict) -> None:
        t["excluded_vocabularies"][0]["reason"] = "changed"

    def categories_reordered(t: dict) -> None:
        t["categories"] = list(reversed(t["categories"]))

    plants = {
        "category changed": (category_changed, "differs from the draft row"),
        "row dropped": (row_dropped, "row ids differ from the draft"),
        "phantom row": (phantom_added, "row ids differ from the draft"),
        "reason changed": (reason_changed, "differs from the draft row"),
        "exclusion changed": (exclusion_changed, "excluded_vocabularies differ"),
        "categories reordered": (categories_reordered, "categories differ"),
    }
    for label, (change, needle) in plants.items():
        problems = table_problems(planted(change), ruled_draft, ruled, unruled)
        assert any(needle in problem for problem in problems), (label, problems)

    category_problems = table_problems(planted(category_changed), ruled_draft, ruled, unruled)
    assert any("row categories differ from the ruling" in p for p in category_problems)

    excl_texts = texts[:-1] + [checkpoint._excl_left_unruled(texts[-1])]
    assert excl_texts != texts
    excl_ruled, excl_unruled = checkpoint.ruled_rows_in_order(
        ruled_draft, excl_texts, checkpoint.git_draft_at
    )
    assert excl_unruled == [entry["excl_id"] for entry in ruled_draft["excluded_vocabularies"]]
    problems = table_problems(table, ruled_draft, excl_ruled, excl_unruled)
    assert any("unruled after the committed sittings" in p for p in problems), problems


# ---------------------------------------------------------------------------------------------
# Task 2: lookup with no default, exactly one category per value, Q9 display, banned word
# ---------------------------------------------------------------------------------------------

RULINGS_PATH: Final[Path] = REPO_ROOT / ".planning" / "v7.0-MILESTONE-START-RULINGS.md"
Q9_HEADING: Final[str] = "\n## Q9 -- "
Q9_SELECTED_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* ""([^"]+)" \(Recommended\)"$', re.MULTILINE
)
# The two open-pattern keys, each with a sample value its pattern fully matches.
OPEN_SAMPLES: Final[dict[tuple[str, str, None], tuple[str, str]]] = {
    (draft_mod.CAUSE_FIELD, draft_mod.terminal.CAUSE_CODE_PATTERN, None): (
        "FIXTURE_MANIFEST_UNUSABLE",
        "R042",
    ),
    (draft_mod.TRAILING_FIELD, draft_mod.terminal.CONDITION_CODE_PATTERN, None): (
        "EMS_NOT_APPLICABLE_RULE_ABSENT",
        "R043",
    ),
}


def q9_selected_display() -> str:
    """The quoted display inside the Q9 'Option selected (verbatim)' line of the rulings file."""
    text = RULINGS_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")
    section = text.split(Q9_HEADING, 1)[1].split("\n## ", 1)[0]
    found = Q9_SELECTED_RE.findall(section)
    assert len(found) == 1, found
    return found[0]


def banned_word_problems(texts: dict[str, str]) -> list[str]:
    """Each named text that spells the banned word, in any case."""
    banned = draft_mod.BANNED_WORD.lower()
    return [
        f"{name}: spells the banned word" for name, text in texts.items() if banned in text.lower()
    ]


def semantics_output_texts(table: dict) -> dict[str, str]:
    texts = {
        "table": TABLE_PATH.read_bytes().decode("utf-8"),
        "PASS_DISPLAY": semantics.PASS_DISPLAY,
    }
    texts.update({f"category {name}": name for name in table["categories"]})
    texts.update(
        {
            f"display {row['row_id']}": row["display"]
            for row in table["rows"]
            if row["display"] is not None
        }
    )
    return texts


def test_every_vocabulary_value_has_exactly_one_category() -> None:
    table = semantics.load_table()
    clusters = draft_mod.vocabulary_clusters(
        draft_mod.evaluators, draft_mod.terminal, draft_mod.lifecycle, draft_mod.SCHEMA
    )
    assert set(OPEN_SAMPLES) <= set(clusters)
    reached: dict[str, list[tuple]] = {}
    for key in clusters:
        if key in OPEN_SAMPLES:
            sample, expected_id = OPEN_SAMPLES[key]
            row = semantics.lookup(table, key[0], sample, key[2])
            assert row["row_id"] == expected_id, (key, row["row_id"])
        else:
            row = semantics.lookup(table, *key)
            assert (row["field"], row["value"], row["qualifier"]) == key, (key, row["row_id"])
        assert row["category"] in table["categories"], row["row_id"]
        reached.setdefault(row["row_id"], []).append(key)
    all_ids = [row["row_id"] for row in table["rows"]]
    assert sorted(reached) == sorted(all_ids)
    assert len(all_ids) == 68
    assert {row_id: len(keys) for row_id, keys in reached.items() if len(keys) != 1} == {}
    origins = {
        key[1] for row_id, keys in reached.items() for key in keys if key[0] == "evidence_origin"
    }
    assert origins == set(draft_mod.ORIGIN_LABELS)


def test_an_unknown_token_is_refused_not_defaulted() -> None:
    table = semantics.load_table()
    assert (
        semantics.lookup(table, "control_result.outcome", "PASS", "CRITERION_MATCHED")["row_id"]
        == "R059"
    )
    assert (
        semantics.lookup(table, "terminal.cause_code", "FIXTURE_MANIFEST_UNUSABLE", None)["row_id"]
        == "R042"
    )
    assert semantics.lookup(table, "terminal.cause_code", None, None)["row_id"] == "R068"
    refused = {
        "unknown value": ("control_result.outcome", "PASSED", "CRITERION_MATCHED"),
        "unknown qualifier": ("control_result.outcome", "PASS", "FIELD_VALUE_MISMATCH"),
        "unknown field": ("control_result.verdict", "PASS", "CRITERION_MATCHED"),
        "lowercase cause code": ("terminal.cause_code", "fixture_manifest_unusable", None),
    }
    for label, key in refused.items():
        with pytest.raises(semantics.UnknownToken) as caught:
            semantics.lookup(table, *key)
        assert caught.value.code == "SEMANTICS_UNKNOWN_TOKEN", label
        assert caught.value.key == key, label

    duplicated = copy.deepcopy(table)
    pass_row = next(row for row in duplicated["rows"] if row["row_id"] == "R059")
    duplicated["rows"].append(copy.deepcopy(pass_row))
    assert duplicated != table
    with pytest.raises(semantics.UnknownToken) as caught:
        semantics.lookup(duplicated, "control_result.outcome", "PASS", "CRITERION_MATCHED")
    assert caught.value.code == "SEMANTICS_UNKNOWN_TOKEN"


def test_pass_is_displayed_as_criterion_matched() -> None:
    assert semantics.PASS_DISPLAY == q9_selected_display()
    assert semantics.outcome_display("PASS") == "PASS (criterion matched)"
    assert semantics.outcome_display("FAIL") == "FAIL"
    assert semantics.outcome_display(None) is None
    pass_row = semantics.lookup(
        semantics.load_table(), "control_result.outcome", "PASS", "CRITERION_MATCHED"
    )
    assert pass_row["category"] == "criterion matched"


def test_no_semantics_output_spells_the_banned_word() -> None:
    texts = semantics_output_texts(semantics.load_table())
    assert len(texts) >= 2 + 7
    assert banned_word_problems(texts) == []
    planted = {"planted": "criterion matched, " + "COMPL" + "IANT" + " in caps"}
    assert banned_word_problems({**texts, **planted}) == ["planted: spells the banned word"]
