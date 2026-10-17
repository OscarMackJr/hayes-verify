"""D40-06 under D1 "B1 pinned closing commit": the signed list is complete up to `BOUND`.

What this proves. Every file that existed at the opening commit of Phase 40 and differs at
`BOUND` under `tests/`, `scripts/` and `.planning/suite-runtime/`, and every changed or new
top-level node of such a file, is named by an approved item of the signed record
`.planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md`. The comparator is
`completeness_problems` of `tests/test_suite_shard_completeness.py`, read over `tree_facts`.

The bound. The developer's D1 selection is "B1 pinned closing commit". `BOUND` is the last
Phase 40 code commit, fixed here as a literal (plan 40-08 Task 3). Edits made after `BOUND` are
not seen by this test; that is the stated limit of B1. This file is in no measured shard run.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_completeness_bound.py
"""

from __future__ import annotations

import re
from typing import Final

from test_suite_shard_completeness import OPENING_COMMIT, ROOT, completeness_problems, tree_facts
from test_suite_shard_signed_list import ITEMS, RECORD_PATH, approved_items

from hayes_verify import demo1a_git_reader as reader

BOUND: Final[str] = "e052f4612da31429ddc450df85b452c68bf3c294"


def test_every_touched_pre_existing_file_and_node_is_on_the_signed_list() -> None:
    assert re.fullmatch(r"[0-9a-f]{40}", BOUND)
    head = reader.resolve_head_commit(repository_root=ROOT)
    assert reader.is_ancestor(BOUND, head, repository_root=ROOT) is True
    record_text = RECORD_PATH.read_bytes().decode("utf-8")
    approved = approved_items(record_text)
    facts = tree_facts(OPENING_COMMIT, BOUND)
    assert completeness_problems(*facts, ITEMS, approved) == []
    # Removing one approved file item, in memory, makes the comparison report it. The manifest's
    # content change is signed by M1 or M3, so that pair is removed together.
    touched = set(facts[0])
    kinds = ("named", "added", "whole-file")
    needed = sorted(
        i["id"]
        for i in ITEMS
        if i["id"] in approved and i["file"] in touched and i["kind"] in kinds
    )
    assert needed
    for item_id in needed:
        fewer = set(approved) - {item_id}
        assert completeness_problems(*facts, ITEMS, fewer) != [], item_id
    assert facts[2] == "content"
    assert completeness_problems(*facts, ITEMS, set(approved) - {"M1", "M3"}) == [
        "manifest content changed without an approved manifest item"
    ]
