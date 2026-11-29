"""Phase 66 (DRED-01, D66-01, D66-02): the ruled-reds record `.planning/v6.6-RULED-REDS.json`.

The record lists the 15 nodes that were red at F, F641 and in BASE65: the 15 `CLASS PRIOR` lines
of 65-WREG-RESULT.md. Each row is FIXED or REBASELINED and carries the ruling id of the
developer's verbatim selection in 66-RULINGS-CHECKPOINT.md, so no row is expected-red without a
ruling id (ROADMAP 66 SC3). Each row also repeats its 66-DIAGNOSIS.md cluster, cause class,
location and BASE65 E-line digest prefix as its evidence. The record carries the standing rule
R66-D13 with its verbatim selection.

Consumers (the Phase 66 TARGETED66 compare, Phase 69's classifier) treat a REBASELINED node as
expected-red and FIXED as expected-PASSED; a red that the record does not list is a stop.

Every check is a pure function over bytes. The plants of `test_the_record_check_is_load_bearing`
are built in memory from the committed record; nothing on disk is changed.
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import pytest

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
PH65: Final[str] = (
    ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
)
PH66: Final[str] = ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
RECORD: Final[str] = ".planning/v6.6-RULED-REDS.json"
PRIOR: Final[str] = PH65 + "/65-WREG-RESULT.md"
BASELINE: Final[str] = PH65 + "/65-WREG-BASELINE.txt"
RULINGS: Final[str] = PH66 + "/66-RULINGS-CHECKPOINT.md"
DIAGNOSIS: Final[str] = PH66 + "/66-DIAGNOSIS.md"
QUESTIONS: Final[str] = PH66 + "/66-03-PLAN.md"
BASELINE_SHA256: Final[str] = "a0ca98b95e5b58f7be417d6a5c14e433bdfd9ccfaed6a77c6bb9d06f4ab09768"

TOP_KEYS: Final[frozenset[str]] = frozenset(
    {
        "baseline",
        "diagnosis_record",
        "prior_record",
        "record_kind",
        "rows",
        "rulings_record",
        "schema_version",
        "standing_rules",
    }
)
ROW_KEYS: Final[frozenset[str]] = frozenset(
    {
        "base65_eline_sha256_prefix",
        "cause_class",
        "cluster",
        "disposition",
        "expected_outcome",
        "fix_id",
        "location",
        "n",
        "node",
        "ruling_id",
        "selected_label",
    }
)
RULE_KEYS: Final[frozenset[str]] = frozenset(
    {"description", "ruling_id", "selected_label", "source"}
)
EXPECTED_OUTCOME: Final[dict[str, str]] = {"FIXED": "PASSED", "REBASELINED": "FAILED"}
CAUSE_CLASSES: Final[frozenset[str]] = frozenset(
    {"ENVIRONMENTAL", "STALE_PIN", "TEST_DEFECT", "CODE_DEFECT"}
)
CAUSE_WORD: Final[dict[str, str]] = {
    "ENVIRONMENTAL": "environmental",
    "STALE_PIN": "stale pin",
    "TEST_DEFECT": "test defect",
}
NOT_CANONICAL: Final[str] = (
    "the record is not canonical JSON (sorted keys, two-space indent, one newline)"
)


def _read(relative: str) -> bytes:
    path = ROOT / relative
    assert path.is_file(), f"{relative} is absent"
    return path.read_bytes()


def _record_bytes() -> bytes:
    path = ROOT / RECORD
    assert path.is_file(), f"the ruled-reds record {RECORD} is absent"
    return path.read_bytes()


def _text(relative: str) -> str:
    return _read(relative).decode("utf-8")


def canonical(record: object) -> bytes:
    """The one byte form the record may take."""
    return (json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def form_problems(raw: bytes) -> list[str]:
    """Why the bytes are not a canonical record with the closed key sets."""
    if b"\r" in raw:
        return ["the record holds a CR byte"]
    try:
        record = json.loads(raw.decode("utf-8"))
    except ValueError:
        return ["the record does not parse as JSON"]
    if canonical(record) != raw:
        return [NOT_CANONICAL]
    if not isinstance(record, dict) or set(record) != TOP_KEYS:
        return ["the record keys are not the closed top-level set"]
    problems: list[str] = []
    if (record["record_kind"], record["schema_version"]) != ("V66_RULED_REDS", 1):
        problems.append("the record kind and schema version are not V66_RULED_REDS 1")
    if record["baseline"] != {"path": BASELINE, "sha256": BASELINE_SHA256}:
        problems.append("the baseline is not BASE65 by path and sha256")
    sources = (record["prior_record"], record["rulings_record"], record["diagnosis_record"])
    if sources != (PRIOR, RULINGS, DIAGNOSIS):
        problems.append("the source records are not the pinned paths")
    rows = record["rows"]
    if not isinstance(rows, list) or any(
        not isinstance(row, dict) or set(row) != ROW_KEYS for row in rows
    ):
        problems.append("a row is not an object with the closed row key set")
    elif [row["n"] for row in rows] != list(range(1, len(rows) + 1)):
        problems.append("the rows are not numbered 1..n in order")
    rules = record["standing_rules"]
    if not isinstance(rules, list) or any(
        not isinstance(rule, dict) or set(rule) != RULE_KEYS for rule in rules
    ):
        problems.append("a standing rule is not an object with the closed rule key set")
    return problems


def prior_nodes(prior_text: str) -> list[str]:
    """The node ids of the `CLASS PRIOR` lines of 65-WREG-RESULT.md, in order."""
    return re.findall(r"^- `CLASS PRIOR (\S+) FAILED ## ", prior_text, re.MULTILINE)


def population_problems(record: dict, prior_text: str) -> list[str]:
    """Why the rows are not exactly the 15 PRIOR nodes, once each, in their order."""
    prior = prior_nodes(prior_text)
    if len(prior) != 15 or len(set(prior)) != 15:
        return [f"65-WREG-RESULT.md holds {len(prior)} CLASS PRIOR lines, not 15 distinct"]
    nodes = [row["node"] for row in record["rows"]]
    if len(nodes) != 15:
        return [f"the record holds {len(nodes)} rows, not 15"]
    twice = sorted({node for node in nodes if nodes.count(node) > 1})
    if twice:
        return [f"node listed twice: {node}" for node in twice]
    extra, missing = sorted(set(nodes) - set(prior)), sorted(set(prior) - set(nodes))
    if extra or missing:
        return [f"the rows are not the 15 PRIOR nodes: extra {extra}, missing {missing}"]
    if nodes != prior:
        return ["the rows are not in the order of the CLASS PRIOR lines"]
    return []


def disposition_problems(record: dict) -> list[str]:
    """Why a row is not FIXED or REBASELINED with its outcome, a ruling id and a cause class."""
    problems: list[str] = []
    for row in record["rows"]:
        n, disposition = row["n"], row["disposition"]
        if disposition not in EXPECTED_OUTCOME:
            problems.append(f"#{n}: disposition {disposition!r} is not FIXED or REBASELINED")
        elif row["expected_outcome"] != EXPECTED_OUTCOME[disposition]:
            problems.append(f"#{n}: a {disposition} row expects {row['expected_outcome']!r}")
        rid = row["ruling_id"]
        if not isinstance(rid, str) or not re.fullmatch(r"R66-C\d\d", rid):
            problems.append(f"#{n}: ruling id {row['ruling_id']!r} is not an R66-Cnn id")
        if row["cause_class"] not in CAUSE_CLASSES:
            problems.append(f"#{n}: cause class {row['cause_class']!r} is not a known class")
        if (disposition == "FIXED") != (row["fix_id"] is not None):
            problems.append(f"#{n}: fix_id is set if and only if the row is FIXED")
    return problems


def ruling_sections(rulings_text: str) -> dict[str, tuple[str, str]]:
    """{ruling id: (subject, verbatim selection)} from 66-RULINGS-CHECKPOINT.md."""
    found: dict[str, tuple[str, str]] = {}
    for chunk in rulings_text.split("\n## ")[1:]:
        head = re.match(r"(R66-[CPD]\d\d) -- (.+)\n", chunk)
        selected = re.search(r'^\*\*Selected \(verbatim\):\*\* "(.*)"$', chunk, re.MULTILINE)
        if head and selected:
            found[head.group(1)] = (head.group(2), selected.group(1))
    return found


def label_agrees(row: dict) -> bool:
    """A FIXED row's selection is `Fix <fix_id>`; a REBASELINED row's names its cause."""
    label = row["selected_label"]
    if row["disposition"] == "FIXED":
        return label in (f"Fix {row['fix_id']}", f"Fix {row['fix_id']} (Recommended)")
    word = CAUSE_WORD.get(row["cause_class"])
    return word is not None and label.startswith(f"Re-baseline: {word}")


def ruling_problems(record: dict, rulings_text: str, questions_text: str) -> list[str]:
    """Why a row's ruling id does not resolve to a verbatim selection for its node that agrees
    with its disposition, or the standing rules are not exactly R66-D13 as selected."""
    sections = ruling_sections(rulings_text)
    problems: list[str] = []
    for row in record["rows"]:
        n, rid = row["n"], row["ruling_id"]
        if rid not in sections:
            problems.append(f"#{n}: the rulings record has no section {rid}")
            continue
        subject, selected = sections[rid]
        if subject != row["node"]:
            problems.append(f"#{n}: {rid} rules on {subject}, not on this row's node")
        elif selected != row["selected_label"]:
            problems.append(f"#{n}: the selected label is not {rid}'s verbatim selection")
        elif not label_agrees(row):
            problems.append(
                f"#{n}: {rid}'s selection {selected!r} does not agree with "
                f"{row['disposition']} {row['cause_class']}"
            )
    rules = record["standing_rules"]
    if [rule["ruling_id"] for rule in rules] != ["R66-D13"]:
        problems.append("the standing rules are not exactly R66-D13")
    else:
        rule = rules[0]
        offered = '"description": ' + json.dumps(rule["description"], ensure_ascii=False)
        d13 = sections.get("R66-D13")
        if d13 is None:
            problems.append("the rulings record has no section R66-D13")
        elif d13[1] != rule["selected_label"]:
            problems.append("R66-D13's selected label is not its verbatim selection")
        if rule["source"] != QUESTIONS or offered not in questions_text:
            problems.append("R66-D13's description is not an offered option text of 66-03")
    return problems


def diagnosis_rows(diagnosis_text: str) -> dict[int, dict[str, str]]:
    """{n: {"node", "cluster", "cause_class", "location", "base65_prefix"}} from 66-DIAGNOSIS.md."""
    rows: dict[int, dict[str, str]] = {}
    for chunk in diagnosis_text.split("\n## #")[1:]:
        head = re.match(r"(\d+) -- (\S+)\n", chunk)
        if not head:
            continue
        fields = {"node": head.group(2)}
        for line in chunk.split("\n"):
            for prefix, key in (
                ("- Cluster: ", "cluster"),
                ("- Cause class: ", "cause_class"),
                ("- Location: ", "location"),
                ("- E-line sha256 prefixes (F / F641 / BASE65 / fresh): ", "base65_prefix"),
            ):
                if line.startswith(prefix) and key not in fields:
                    fields[key] = line[len(prefix) :]
        if "base65_prefix" in fields:
            parts = fields["base65_prefix"].split(" / ")
            fields["base65_prefix"] = parts[2] if len(parts) == 4 else ""
        rows[int(head.group(1))] = fields
    return rows


def diagnosis_problems(record: dict, diagnosis_text: str, baseline: bytes) -> list[str]:
    """Why a row's evidence is not its 66-DIAGNOSIS.md row, its node is not FAILED in BASE65, or
    a FIXED row's fix has no FIXDIGEST line."""
    if hashlib.sha256(baseline).hexdigest() != BASELINE_SHA256:
        return ["BASE65 does not have its pinned sha256"]
    failed = set(re.findall(r"^FAILED (\S+)$", baseline.decode("utf-8"), re.MULTILINE))
    fixes = set(re.findall(r"^FIXDIGEST (\S+) ", diagnosis_text, re.MULTILINE))
    rows = diagnosis_rows(diagnosis_text)
    problems: list[str] = []
    for row in record["rows"]:
        n = row["n"]
        found = rows.get(n)
        if found is None or found["node"] != row["node"]:
            problems.append(f"#{n}: 66-DIAGNOSIS.md has no row #{n} for this node")
            continue
        for key, mine in (
            ("cluster", row["cluster"]),
            ("cause_class", row["cause_class"]),
            ("location", row["location"]),
            ("base65_prefix", row["base65_eline_sha256_prefix"]),
        ):
            if found.get(key) != mine:
                problems.append(f"#{n}: {key} differs from 66-DIAGNOSIS.md #{n}")
        if row["node"] not in failed:
            problems.append(f"#{n}: the node is not FAILED in BASE65")
        if row["fix_id"] is not None and row["fix_id"] not in fixes:
            problems.append(f"#{n}: fix {row['fix_id']} has no FIXDIGEST line in 66-DIAGNOSIS.md")
    return problems


def all_problems(raw: bytes) -> list[str]:
    """Every check over the record bytes and the committed records they cite."""
    problems = form_problems(raw)
    if problems:
        return problems
    record = json.loads(raw.decode("utf-8"))
    return (
        population_problems(record, _text(PRIOR))
        + disposition_problems(record)
        + ruling_problems(record, _text(RULINGS), _text(QUESTIONS))
        + diagnosis_problems(record, _text(DIAGNOSIS), _read(BASELINE))
    )


def ruled_red_nodes(raw: bytes) -> frozenset[str]:
    """The REBASELINED node ids: the reds a later compare treats as expected, and no others."""
    record = json.loads(raw.decode("utf-8"))
    return frozenset(r["node"] for r in record["rows"] if r["disposition"] == "REBASELINED")


def _record() -> dict:
    return json.loads(_record_bytes().decode("utf-8"))


def test_the_record_is_canonical_json_with_the_closed_key_set() -> None:
    raw = _record_bytes()
    assert form_problems(raw) == []
    assert all_problems(raw) == []
    assert form_problems(raw.replace(b"\n", b"\r\n")) == ["the record holds a CR byte"]


def test_the_record_holds_exactly_the_fifteen_phase_65_prior_nodes() -> None:
    record = _record()
    prior = prior_nodes(_text(PRIOR))
    assert len(prior) == 15
    assert population_problems(record, _text(PRIOR)) == []
    assert [row["node"] for row in record["rows"]] == prior


def test_every_row_is_fixed_or_rebaselined_with_a_ruling_id() -> None:
    record = _record()
    assert disposition_problems(record) == []
    dispositions = [row["disposition"] for row in record["rows"]]
    assert (dispositions.count("FIXED"), dispositions.count("REBASELINED")) == (5, 10)
    assert all(row["ruling_id"] == f"R66-C{row['n']:02d}" for row in record["rows"])
    assert len(ruled_red_nodes(_record_bytes())) == 10


def test_every_ruling_id_resolves_to_a_verbatim_selection_naming_its_node() -> None:
    record = _record()
    assert ruling_problems(record, _text(RULINGS), _text(QUESTIONS)) == []
    assert [rule["ruling_id"] for rule in record["standing_rules"]] == ["R66-D13"]


def test_every_row_agrees_with_its_diagnosis_row_and_base65() -> None:
    record = _record()
    assert diagnosis_problems(record, _text(DIAGNOSIS), _read(BASELINE)) == []


def _plant(record: dict, plant: str) -> tuple[str, bytes, list[str]]:
    """(checker, planted bytes, the exact problems that checker must report)."""
    planted = copy.deepcopy(record)
    rows = planted["rows"]
    first = rows[0]["node"]
    if plant == "non_canonical_bytes":
        loose = (json.dumps(record, indent=4, sort_keys=True) + "\n").encode("utf-8")
        return "form", loose, [NOT_CANONICAL]
    if plant == "fourteen_rows":
        del rows[-1]
        want = ["the record holds 14 rows, not 15"]
    elif plant == "sixteen_rows":
        rows.append(dict(rows[-1], n=16))
        want = ["the record holds 16 rows, not 15"]
    elif plant == "duplicate_node":
        rows[1]["node"] = first
        want = [f"node listed twice: {first}"]
    elif plant == "foreign_node":
        rows[0]["node"] = "tests/test_zz.py::test_foreign"
        want = [
            (
                "the rows are not the 15 PRIOR nodes: extra ['tests/test_zz.py::test_foreign'], "
                f"missing [{first!r}]"
            )
        ]
    elif plant == "expected_disposition":
        rows[0]["disposition"] = "EXPECTED"
        return (
            "disposition",
            canonical(planted),
            ["#1: disposition 'EXPECTED' is not FIXED or REBASELINED"],
        )
    elif plant == "missing_ruling_id":
        rows[0]["ruling_id"] = None
        return "disposition", canonical(planted), ["#1: ruling id None is not an R66-Cnn id"]
    elif plant == "unknown_ruling_id":
        rows[0]["ruling_id"] = "R66-C99"
        return "ruling", canonical(planted), ["#1: the rulings record has no section R66-C99"]
    elif plant == "label_disagrees":
        rows[0]["cause_class"] = "STALE_PIN"
        return (
            "ruling",
            canonical(planted),
            [
                (
                    "#1: R66-C01's selection 'Re-baseline: environmental (Recommended)' does not "
                    "agree with REBASELINED STALE_PIN"
                )
            ],
        )
    else:
        raise AssertionError(plant)
    return "population", canonical(planted), want


_PLANTS: Final[tuple[str, ...]] = (
    "fourteen_rows",
    "sixteen_rows",
    "duplicate_node",
    "foreign_node",
    "expected_disposition",
    "missing_ruling_id",
    "unknown_ruling_id",
    "label_disagrees",
    "non_canonical_bytes",
)


@pytest.mark.parametrize("plant", _PLANTS)
def test_the_record_check_is_load_bearing(plant: str) -> None:
    raw = _record_bytes()
    assert all_problems(raw) == []
    checker, planted, want = _plant(json.loads(raw.decode("utf-8")), plant)
    if checker == "form":
        got = form_problems(planted)
    else:
        record = json.loads(planted.decode("utf-8"))
        got = {
            "population": lambda: population_problems(record, _text(PRIOR)),
            "disposition": lambda: disposition_problems(record),
            "ruling": lambda: ruling_problems(record, _text(RULINGS), _text(QUESTIONS)),
        }[checker]()
    assert got == want
    assert set(want) <= set(all_problems(planted))


def test_a_missing_r66_d13_section_is_reported() -> None:
    """CR66-01 (R66-E7): no R66-D13 section and a null label is a problem, not None == None."""
    raw = _record_bytes()
    assert all_problems(raw) == []
    planted = json.loads(raw.decode("utf-8"))
    planted["standing_rules"][0]["selected_label"] = None
    rulings = _text(RULINGS)
    assert rulings.count("\n## R66-D13 -- ") == 1
    unruled = rulings.replace("\n## R66-D13 -- ", "\n## X66-D13 -- ")
    assert "R66-D13" not in ruling_sections(unruled)
    got = ruling_problems(planted, unruled, _text(QUESTIONS))
    assert got == ["the rulings record has no section R66-D13"]
