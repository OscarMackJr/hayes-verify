"""DIAG-01, D28-01, D28-02, D28-03, D28-05: the W1 fixture-only diagnosis.

This file resolves each of the 21 approved-profile controls at the confirmed EMS pin
(`CONFIRMED_EMS_PIN`) with `target_classification=None`, and never runs the entry point: an
entry-point run against the ruled DEMO-1B target SHA is impossible offline (target resolution is
local-git-shaped, and no local commit can carry that SHA).

"Position N" means the Nth `return` statement of `_entry_refusal`, counted after
`_document_refusal` (the document half of the precedence walk) and the entry-presence check
(`EMS_CONTROL_ENTRY_ABSENT`) have both already passed -- `_entry_refusal` is only ever reached for
an entry already in hand. Position 4 is `EMS_NOT_APPLICABLE_RULE_ABSENT`; position 3 is
`EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`.

The two counterfactual legs (D28-02) and the Path B counterfactual (D28-05) mutate only
`copy.deepcopy` copies of the admitted document, in memory, and call the pure
`applicability_refusal` directly -- never `resolve_control_applicability` or
`resolve_every_control`, both of which always read git (T-22-23's own in-memory-neutralisation
shape, mirrored from `tests/test_demo1a_applicability_resolution.py::_load_bearing_pair`). No leg
ever writes to a git-reading function, and no leg's mutated document is ever passed back to a
function that reads `../ems`.

Leg 2's injected rule (`RECOGNISED_NOT_APPLICABLE_RULE_KIND`,
`HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`) is a Hayes-declared hypothetical standing in for a
real EMS-published rule (D22-08). It is never EMS data, and no entry at the pin carries a non-null
`not_applicable_rule` (asserted directly by
`test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin`).

Reproduction (never a bare `python`, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_w1_diagnosis.py
"""

from __future__ import annotations

import ast
import copy
import inspect
import json
import re
import textwrap
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

DIAGNOSED_CONTROL_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-009",
    "EMS-CTRL-010",
    "EMS-CTRL-011",
    "EMS-CTRL-012",
    "EMS-CTRL-013",
    "EMS-CTRL-014",
    "EMS-CTRL-015",
    "EMS-CTRL-017",
    "EMS-CTRL-018",
    "EMS-CTRL-019",
    "EMS-CTRL-020",
    "EMS-CTRL-021",
    "EMS-CTRL-022",
    "EMS-CTRL-030",
    "EMS-CTRL-033",
    "EMS-CTRL-039",
    "EMS-CTRL-042",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
    "EMS-CTRL-079",
)

CLASSIFICATION_FIELDS: Final[tuple[str, ...]] = (
    "production",
    "internet_exposed",
    "contains_customer_data",
    "ai_enabled",
    "owner",
    "tier",
    "service_criticality",
    "data_classification",
)

ENTRY_REFUSAL_WALK: Final[tuple[str, ...]] = (
    "EMS_CONTROL_ENTRY_MALFORMED",
    "EMS_CONTROL_ENTRY_AMBIGUOUS",
    "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED",
    "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED",
    "EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED",
    "EMS_NOT_APPLICABLE_AUTHORITY_ABSENT",
    "EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED",
    "TARGET_CLASSIFICATION_UNKNOWN",
)

APPLICABILITY_REFUSAL_WALK: Final[tuple[str, ...]] = (
    "code",
    "EMS_CONTROL_ENTRY_ABSENT",
    "_entry_refusal",
)

DOCUMENT_REFUSAL_WALK: Final[tuple[object, ...]] = (
    "EMS_SOURCE_DOCUMENT_UNREADABLE",
    "semantics_problems",
    None,
)

LEG_TWO_CONTROL_ID: Final[str] = "EMS-CTRL-009"
PATH_B_CONTROL_ID: Final[str] = "EMS-CTRL-009"

EXPECTED_PER_STATE_COUNTS: Final[dict[str, int]] = {
    "AUTHORITY_GAP": 0,
    "FAIL": 0,
    "HUMAN_REVIEW_REQUIRED": 0,
    "NOT_APPLICABLE": 0,
    "PASS": 0,
    "UNSUPPORTED": 21,
}


def _approved_profile() -> dict:
    """The developer-approved 21-control profile, reachable from this repository's own HEAD."""
    return gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )


def _admitted_document() -> dict:
    """The document half of `_read_admitted_authority` at the confirmed EMS pin. Raises, never
    `assert`, when the result is `None` or not a mapping -- a load-bearing precondition, not a
    test expectation."""
    admitted = r._read_admitted_authority(
        ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
    )
    if admitted is None:
        raise RuntimeError("the confirmed EMS pin's authority source was not admitted")
    document, _citation = admitted
    if not isinstance(document, dict):
        raise TypeError("the confirmed EMS pin's authority document is not a mapping")
    return document


def _entry(document: dict, control_id: str) -> dict:
    """The one element of `document['controls']` whose `control_id` matches. Raises unless
    exactly one does."""
    matches = [
        element
        for element in document["controls"]
        if isinstance(element, dict) and element.get("control_id") == control_id
    ]
    if len(matches) != 1:
        raise RuntimeError(
            f"expected exactly one entry for {control_id!r}, found {len(matches)}"
        )
    return matches[0]


def _return_names(function: object) -> tuple[object, ...]:
    """The AST return order of `function`'s own `return` statements, sorted by source position.
    An `ast.Name` maps to its id; an `ast.Constant` to its value; an `ast.Call` to its function's
    name; an `ast.Subscript` to the subscripted `ast.Name`'s id."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    returns = sorted(
        (node for node in ast.walk(tree) if isinstance(node, ast.Return)),
        key=lambda node: (node.lineno, node.col_offset),
    )
    names: list[object] = []
    for node in returns:
        value = node.value
        if value is None:
            names.append(None)
        elif isinstance(value, ast.Name):
            names.append(value.id)
        elif isinstance(value, ast.Constant):
            names.append(value.value)
        elif isinstance(value, ast.Call):
            func = value.func
            names.append(getattr(func, "id", None) or getattr(func, "attr", None))
        elif isinstance(value, ast.Subscript):
            names.append(getattr(value.value, "id", None))
        else:
            names.append(ast.dump(value))
    return tuple(names)


def _guard_return_pairs(function: object) -> tuple[tuple[str, object], ...]:
    """WR-10: each `if` in `function` whose body is a single `return`, in source order, as
    `(guard, returned name)`. The guard is the unparsed test; when the statement just before the
    `if` assigns a name the test reads, that assignment is prefixed (`"<assign>; <test>"`); an
    `if` inside a `for` loop is prefixed with the loop header (`"for <t> in <it>: ..."`)."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    parents: dict[ast.AST, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent
    guards = sorted(
        (
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.If)
            and len(node.body) == 1
            and isinstance(node.body[0], ast.Return)
        ),
        key=lambda node: (node.lineno, node.col_offset),
    )
    pairs: list[tuple[str, object]] = []
    for node in guards:
        guard = ast.unparse(node.test)
        container = parents[node]
        body = getattr(container, "body", [])
        index = body.index(node) if node in body else -1
        previous = body[index - 1] if index > 0 else None
        read = {name.id for name in ast.walk(node.test) if isinstance(name, ast.Name)}
        if (
            isinstance(previous, ast.Assign)
            and len(previous.targets) == 1
            and isinstance(previous.targets[0], ast.Name)
            and previous.targets[0].id in read
        ):
            guard = f"{ast.unparse(previous)}; {guard}"
        if isinstance(container, ast.For):
            guard = f"for {ast.unparse(container.target)} in {ast.unparse(container.iter)}: {guard}"
        value = node.body[0].value
        pairs.append((guard, value.id if isinstance(value, ast.Name) else ast.dump(value)))
    return tuple(pairs)


# WR-10 (28-REVIEW.md): the guarding predicate of each position, pinned beside its code.
ENTRY_REFUSAL_GUARDS: Final[tuple[tuple[str, str], ...]] = (
    ("not _control_entry_well_formed(entry)", "EMS_CONTROL_ENTRY_MALFORMED"),
    ("_control_id_shared(entry, document)", "EMS_CONTROL_ENTRY_AMBIGUOUS"),
    (
        "not _control_default_applicability_recognised(entry)",
        "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED",
    ),
    ("not _not_applicable_rule_present(entry)", "EMS_NOT_APPLICABLE_RULE_ABSENT"),
    (
        "when = _recognised_rule_when(entry); when is None",
        "EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED",
    ),
    ("not _rule_fields_declared(when, document)", "EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED"),
    ("not _not_applicable_authority_present(entry)", "EMS_NOT_APPLICABLE_AUTHORITY_ABSENT"),
    (
        "not _not_applicable_authority_recognised(entry.get('not_applicable_authority'))",
        "EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED",
    ),
    (
        (
            "for field in when: actual_state = supplied.get(field, CLASSIFICATION_UNKNOWN); "
            "not _target_fact_known(actual_state)"
        ),
        "TARGET_CLASSIFICATION_UNKNOWN",
    ),
)

DIAGNOSIS_RECORD_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md"

_TABLE_ROW_RE: Final[re.Pattern[str]] = re.compile(r"^\| (\d+) \| (.+?) \| (.+?) \|$")
_BACKTICKED_RE: Final[re.Pattern[str]] = re.compile(r"`([^`]+)`")


def position_table_rows(text: str) -> dict[int, tuple[str, str]]:
    """WR-10, pure: the record's `## Chain-position numbering` table as `{position: (predicate
    cell, code cell)}`, read from the numbered rows only."""
    section = text.split("## Chain-position numbering", 1)[1].split("\n## ", 1)[0]
    rows: dict[int, tuple[str, str]] = {}
    for line in section.split("\n"):
        match = _TABLE_ROW_RE.match(line)
        if match:
            rows[int(match.group(1))] = (match.group(2), match.group(3))
    return rows


def position_table_problems(
    rows: dict[int, tuple[str, str]], guards: tuple[tuple[str, object], ...]
) -> list[str]:
    """WR-10, pure: each numbered row's first backticked code must be its position's returned
    code, and its first backticked predicate name must appear in its position's guard; the row
    without a predicate name (the per-field loop) must sit on a `for` guard."""
    problems: list[str] = []
    if sorted(rows) != list(range(1, len(guards) + 1)):
        problems.append(f"table positions {sorted(rows)} do not number {len(guards)} guards")
        return problems
    for position, (predicate_cell, code_cell) in sorted(rows.items()):
        guard, code = guards[position - 1]
        codes = _BACKTICKED_RE.findall(code_cell)
        if not codes or codes[0] != code:
            problems.append(f"position {position}: code {codes[:1]} is not {code}")
        names = _BACKTICKED_RE.findall(predicate_cell)
        if predicate_cell.startswith("per-field loop"):
            if not guard.startswith("for "):
                problems.append(f"position {position}: the per-field loop is not a for guard")
        elif not names or names[0] not in guard:
            problems.append(f"position {position}: predicate {names[:1]} is not in {guard!r}")
    return problems


def ems_head_observation() -> dict:
    """D28-03: a dated, one-time, non-test observation of local `../ems` HEAD -- never called by a
    test, because HEAD moves. Reads `../ems` HEAD, reads the authority file at that commit, and
    reports whether HEAD differs from the confirmed pin and which controls (if any) carry a
    non-null `not_applicable_rule` there. Asserts nothing; 28-04 is the sole caller."""
    head = reader.resolve_head_commit(repository_root=EMS_ROOT)
    blobs = reader.walk_blobs(head, repository_root=EMS_ROOT)
    blob = blobs[r.EMS_APPLICABILITY_AUTHORITY_PATH][1]
    raw = reader.read_blob_bytes(blob, repository_root=EMS_ROOT)
    document = json.loads(raw)
    non_null_rule_control_ids = sorted(
        element.get("control_id")
        for element in document.get("controls", [])
        if isinstance(element, dict) and element.get("not_applicable_rule") is not None
    )
    return {
        "ems_head": head,
        "confirmed_pin": r.CONFIRMED_EMS_PIN,
        "head_differs_from_pin": head != r.CONFIRMED_EMS_PIN,
        "non_null_rule_control_ids": non_null_rule_control_ids,
    }


def test_reach_the_diagnosed_control_set_is_the_approved_profile() -> None:
    """The profile's control ids, in order, equal `DIAGNOSED_CONTROL_IDS`; `len == 21`."""
    profile = _approved_profile()
    ids = tuple(control["control_id"] for control in profile["controls"])
    assert ids == DIAGNOSED_CONTROL_IDS
    assert len(ids) == 21


def test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported() -> None:
    """For each profiled control, resolving at the confirmed pin with `target_classification=None`
    gives `EMS_NOT_APPLICABLE_RULE_ABSENT` (by constant, never a number),
    `APPLICABILITY_UNRESOLVED`, and `outcome_when_authority_absent` gives `UNSUPPORTED`; the
    derived per-state counts equal `EXPECTED_PER_STATE_COUNTS`."""
    profile = _approved_profile()
    controls_by_id = {control["control_id"]: control for control in profile["controls"]}
    counts: dict[str, int] = {key: 0 for key in EXPECTED_PER_STATE_COUNTS}
    for control_id in DIAGNOSED_CONTROL_IDS:
        record = r.resolve_control_applicability(
            control_id,
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=EMS_ROOT,
            target_classification=None,
        )
        assert record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT, control_id
        assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, control_id
        control = controls_by_id[control_id]
        outcome = gate.outcome_when_authority_absent(control, record["code"])
        assert outcome == "UNSUPPORTED", control_id
        counts[outcome] += 1
    assert counts == EXPECTED_PER_STATE_COUNTS


def test_reach_every_step_of_the_chain_for_each_control() -> None:
    """`_document_refusal(document)` is `None`; per control, the entry appears exactly once, and
    `_entry_refusal(entry, ...)` equals the rule-absent code and equals
    `applicability_refusal(entry, ...)`."""
    document = _admitted_document()
    assert r._document_refusal(document) is None
    for control_id in DIAGNOSED_CONTROL_IDS:
        entry = _entry(document, control_id)
        entry_code = r._entry_refusal(
            entry, document=document, target_classification=None
        )
        assert entry_code == r.EMS_NOT_APPLICABLE_RULE_ABSENT, control_id
        full_code = r.applicability_refusal(
            entry, document=document, target_classification=None
        )
        assert full_code == entry_code, control_id


def test_reach_position_numbering_indexes_the_entry_refusal_walk() -> None:
    """The AST return order of `_entry_refusal`, `applicability_refusal` and `_document_refusal`
    equals the pinned tuples; position 4 (1-based) names `EMS_NOT_APPLICABLE_RULE_ABSENT` and
    position 3 names `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`."""
    assert _return_names(r._entry_refusal) == ENTRY_REFUSAL_WALK + (None,)
    assert ENTRY_REFUSAL_WALK[3] == "EMS_NOT_APPLICABLE_RULE_ABSENT"
    assert ENTRY_REFUSAL_WALK[2] == "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED"
    for name in ENTRY_REFUSAL_WALK:
        assert hasattr(r, name), name
    assert _return_names(r.applicability_refusal) == APPLICABILITY_REFUSAL_WALK
    assert _return_names(r._document_refusal) == DOCUMENT_REFUSAL_WALK


def test_reach_position_table_predicates_match_the_entry_refusal_guards() -> None:
    """WR-10: `_entry_refusal`'s guarding `if` tests, in source order, equal
    `ENTRY_REFUSAL_GUARDS`; their codes are the return walk; and every numbered row of the
    record's position table names its position's predicate and code."""
    guards = _guard_return_pairs(r._entry_refusal)
    assert guards == ENTRY_REFUSAL_GUARDS
    assert tuple(code for _guard, code in guards) == ENTRY_REFUSAL_WALK
    text = (REPO_ROOT / DIAGNOSIS_RECORD_PATH).read_text(encoding="utf-8")
    rows = position_table_rows(text)
    assert len(rows) == len(ENTRY_REFUSAL_GUARDS)
    assert position_table_problems(rows, guards) == []


def test_reach_position_table_check_fires_on_a_swapped_predicate() -> None:
    """WR-10 negative control, in memory: a table naming another predicate at position 4, or
    another code at position 3, is reported."""
    text = (REPO_ROOT / DIAGNOSIS_RECORD_PATH).read_text(encoding="utf-8")
    guards = _guard_return_pairs(r._entry_refusal)
    swapped = text.replace(
        "| 4 | `_not_applicable_rule_present` |", "| 4 | `_control_id_shared` |", 1
    )
    assert swapped != text
    problems = position_table_problems(position_table_rows(swapped), guards)
    assert any(problem.startswith("position 4: predicate") for problem in problems), problems
    wrong_code = text.replace(
        "| `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED` |",
        "| `EMS_NOT_APPLICABLE_RULE_ABSENT` |",
        1,
    )
    assert wrong_code != text
    problems = position_table_problems(position_table_rows(wrong_code), guards)
    assert any(problem.startswith("position 3: code") for problem in problems), problems


def test_legs_one_all_eight_facts_known_still_refuses_at_position_four() -> None:
    """Leg 1, D28-02: `CLASSIFICATION_FIELDS` equals the admitted document's
    `classification_vocabulary['fields']` as a tuple; for each of the 21, resolving with all eight
    facts `KNOWN_TRUE` still refuses `EMS_NOT_APPLICABLE_RULE_ABSENT` (Path C moves nothing)."""
    document = _admitted_document()
    fields = tuple(document["classification_vocabulary"]["fields"])
    assert fields == CLASSIFICATION_FIELDS
    all_known = {field: r.CLASSIFICATION_KNOWN_TRUE for field in CLASSIFICATION_FIELDS}
    for control_id in DIAGNOSED_CONTROL_IDS:
        record = r.resolve_control_applicability(
            control_id,
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=EMS_ROOT,
            target_classification=all_known,
        )
        assert record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT, control_id


def test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four() -> None:
    """Leg 2, D28-02: a deepcopy's `LEG_TWO_CONTROL_ID` entry gains an in-memory Hayes-hypothetical
    rule and authority. With the pure `applicability_refusal` only: the unmutated entry with no
    facts gives `EMS_NOT_APPLICABLE_RULE_ABSENT`; the mutated entry with no facts gives
    `TARGET_CLASSIFICATION_UNKNOWN`; the mutated entry with `{'production': KNOWN_TRUE}` gives
    `None` (resolved -- moved past position 4)."""
    document = _admitted_document()
    unmutated_entry = _entry(document, LEG_TWO_CONTROL_ID)
    unmutated_code = r.applicability_refusal(
        unmutated_entry, document=document, target_classification=None
    )
    assert unmutated_code == r.EMS_NOT_APPLICABLE_RULE_ABSENT

    mutated_document = copy.deepcopy(document)
    mutated_entry = _entry(mutated_document, LEG_TWO_CONTROL_ID)
    mutated_entry["not_applicable_rule"] = {
        "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
        "when": {"production": r.CLASSIFICATION_KNOWN_TRUE},
    }
    mutated_entry["not_applicable_authority"] = {
        "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
        "authority_ref": "HAYES_HYPOTHETICAL_LEG2_PROBE",
    }

    no_facts_code = r.applicability_refusal(
        mutated_entry, document=mutated_document, target_classification=None
    )
    assert no_facts_code == r.TARGET_CLASSIFICATION_UNKNOWN

    matched_code = r.applicability_refusal(
        mutated_entry,
        document=mutated_document,
        target_classification={"production": r.CLASSIFICATION_KNOWN_TRUE},
    )
    assert matched_code is None


def test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin() -> None:
    """Every element of the pinned document's `controls` has `not_applicable_rule` `None` (absent
    counts as `None`), and `RECOGNISED_NOT_APPLICABLE_RULE_KIND` is the Hayes-hypothetical shape,
    never EMS data."""
    document = _admitted_document()
    for element in document["controls"]:
        assert element.get("not_applicable_rule") is None, element.get("control_id")
    assert r.RECOGNISED_NOT_APPLICABLE_RULE_KIND == "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"


def test_legs_leave_the_admitted_document_unmutated() -> None:
    """The original document's digest is unchanged after the Leg 2 and Path B mutations (both run
    on deep copies) and equals a fresh re-read's."""
    document = _admitted_document()
    before = contracts.document_sha256(document)

    leg_two_copy = copy.deepcopy(document)
    leg_two_entry = _entry(leg_two_copy, LEG_TWO_CONTROL_ID)
    leg_two_entry["not_applicable_rule"] = {
        "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
        "when": {"production": r.CLASSIFICATION_KNOWN_TRUE},
    }
    leg_two_entry["not_applicable_authority"] = {
        "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
        "authority_ref": "HAYES_HYPOTHETICAL_LEG2_PROBE",
    }
    r.applicability_refusal(leg_two_entry, document=leg_two_copy, target_classification=None)

    path_b_copy = copy.deepcopy(document)
    path_b_entry = _entry(path_b_copy, PATH_B_CONTROL_ID)
    path_b_entry["default_applicability_result"] = "NOT_APPLICABLE"
    r.applicability_refusal(path_b_entry, document=path_b_copy, target_classification=None)

    assert contracts.document_sha256(document) == before
    assert contracts.document_sha256(_admitted_document()) == before


# WR-05 (28-REVIEW.md): the tests that mutate a document. Every mutation in each must land on a
# `copy.deepcopy` result or an entry `_entry` took from one.
LEG_MUTATING_TESTS: Final[tuple[str, ...]] = (
    "test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four",
    "test_legs_leave_the_admitted_document_unmutated",
    "test_path_b_a_republished_default_refuses_at_position_three",
)

_MUTATING_METHODS: Final[frozenset[str]] = frozenset(
    {
        "update",
        "pop",
        "popitem",
        "setdefault",
        "clear",
        "append",
        "extend",
        "insert",
        "remove",
        "sort",
        "reverse",
        "__setitem__",
        "__delitem__",
    }
)


def _base_name(expression: ast.AST) -> str | None:
    """The `Name` a subscript or attribute chain starts from, or `None`."""
    node = expression
    while isinstance(node, (ast.Subscript, ast.Attribute)):
        node = node.value
    return node.id if isinstance(node, ast.Name) else None


def mutation_target_problems(function: ast.AST) -> list[str]:
    """WR-05, pure: every subscript or attribute store, `del`, or mutating method call in
    `function` whose base name is not a `copy.deepcopy` result or an `_entry(<such a name>, ...)`
    result; plus a problem when `function` makes no deep copy or no subscript store at all (the
    check would be vacuous)."""
    copies: set[str] = set()
    assignments = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Assign)
        and len(node.targets) == 1
        and isinstance(node.targets[0], ast.Name)
        and isinstance(node.value, ast.Call)
    ]
    for node in assignments:
        if ast.unparse(node.value.func) == "copy.deepcopy":
            copies.add(node.targets[0].id)
    owned = set(copies)
    changed = True
    while changed:
        changed = False
        for node in assignments:
            name = node.targets[0].id
            call = node.value
            if (
                name not in owned
                and ast.unparse(call.func) == "_entry"
                and call.args
                and _base_name(call.args[0]) in owned
            ):
                owned.add(name)
                changed = True

    problems: list[str] = []
    stores = 0
    for node in ast.walk(function):
        targets: list[ast.AST] = []
        if isinstance(node, (ast.Assign, ast.Delete)):
            targets = list(node.targets)
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
            targets = [node.target]
        for target in targets:
            if isinstance(target, (ast.Subscript, ast.Attribute)):
                stores += isinstance(target, ast.Subscript)
                if _base_name(target) not in owned:
                    problems.append(f"{node.lineno}: stores into {ast.unparse(target)}")
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in _MUTATING_METHODS
            and _base_name(node.func.value) not in owned
        ):
            problems.append(f"{node.lineno}: mutates {ast.unparse(node.func)}")
    if not copies:
        problems.append("no copy.deepcopy")
    if not stores:
        problems.append("no subscript store")
    return problems


def test_legs_every_mutation_runs_on_a_deep_copy() -> None:
    """WR-05: in each of `LEG_MUTATING_TESTS`, read from this file's own source, every mutation
    lands on a deep copy of the admitted document -- deleting a `copy.deepcopy` from any of them
    turns this red."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    for name in LEG_MUTATING_TESTS:
        assert mutation_target_problems(functions[name]) == [], name


def test_legs_deep_copy_check_fires_on_a_mutation_of_the_admitted_document() -> None:
    """WR-05 negative control, in memory: an entry taken from the admitted document itself, a
    mutating call on it, and a function with no deep copy are each reported."""
    without_copy = ast.parse(
        "def f():\n"
        "    document = _admitted_document()\n"
        '    entry = _entry(document, "EMS-CTRL-009")\n'
        '    entry["default_applicability_result"] = "NOT_APPLICABLE"\n'
    )
    problems = mutation_target_problems(without_copy)
    assert any("stores into entry" in problem for problem in problems), problems
    assert "no copy.deepcopy" in problems

    mutating_call = ast.parse(
        "def f():\n"
        "    document = _admitted_document()\n"
        "    mutated = copy.deepcopy(document)\n"
        '    mutated["x"] = 1\n'
        '    document["controls"].append({})\n'
    )
    assert mutation_target_problems(mutating_call) == [
        "5: mutates document['controls'].append"
    ]

    honest = ast.parse(
        "def f():\n"
        "    document = _admitted_document()\n"
        "    mutated = copy.deepcopy(document)\n"
        '    entry = _entry(mutated, "EMS-CTRL-009")\n'
        '    entry["default_applicability_result"] = "NOT_APPLICABLE"\n'
    )
    assert mutation_target_problems(honest) == []


def test_path_b_a_republished_default_refuses_at_position_three() -> None:
    """D28-05: a deep copy with `PATH_B_CONTROL_ID`'s `default_applicability_result` set to
    `NOT_APPLICABLE` and no rule refuses `EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED`; the
    pinned document's `not_applicable_semantics.requires_explicit_controlled_rule` is `True`."""
    document = _admitted_document()
    mutated_document = copy.deepcopy(document)
    entry = _entry(mutated_document, PATH_B_CONTROL_ID)
    entry["default_applicability_result"] = "NOT_APPLICABLE"
    code = r.applicability_refusal(
        entry, document=mutated_document, target_classification=None
    )
    assert code == r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    assert document["not_applicable_semantics"]["requires_explicit_controlled_rule"] is True
