"""PROFILE-01..03: the Phase 23 committed records, each proven equal to its regeneration.

Four records under `docs/demo1a/`, each derived and never authored (override 32):

- `DEMO_1A_PROFILE_CONDITION_MAP.json` (PROFILE-01): the per-control ten-condition map at the
  developer-confirmed EMS pin, with Hayes facts read at the pinned Hayes commit. Regenerated here
  through `condition_map_at_confirmed_pin` and compared by strictly parsed content.
- `DEMO_1A_PROFILE_CANDIDATE.json` (PROFILE-02; D23-08, D23-09, D23-10): a candidate *record*,
  never a profile. It carries no approval, fails the profile schema and is refused by the Phase 21
  gate. For each of the six pre-registered membership rules it carries the members, the candidate
  controls without `control_version`, the controls digest and every excluded control with every
  blocking condition and its owner. An empty rule is stated as zero and never padded (D23-09).
- `DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md` (D23-06): the map beside DEMO-0's matrix, a cross-check
  and never authority. This test file, not the derivation module, reads DEMO-0's matrix and passes
  the parsed document to the pure renderer.
- `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (PROFILE-03; D23-20): every EMS-owned gap written as a
  request row citing the EMS commit, path and blob. A request is a written ask; Hayes sets no EMS
  value, and transmitting a request is not Hayes's act.

JSON records are compared by strictly parsed content and Markdown records by text with CRLF
normalised (override 12: autocrlf is true in this repository); separately, every record is
asserted to carry zero CR bytes in this working tree. Every JSON document is parsed through the
module's strict loader (override 29), never a bare `json.loads`.

Module functions are reached through the module object (`conditions.candidate_record`), so an
in-memory rebinding by a scratch plugin is observed (override 30).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_records.py
"""

from __future__ import annotations

import collections
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from hayes_verify import demo0_control_support_matrix as d0
from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_conditions as conditions
from hayes_verify import demo1a_profile_consumption_gate as gate

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

# The Hayes commit conditions 4, 5 and 7-10 are read at (the research commit; D23-04).
HAYES_CONDITION_COMMIT: Final[str] = "23094e6877a3a12e81c5facfd2c1212563a38d11"

MAP_PATH: Final[str] = "docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json"
CANDIDATE_PATH: Final[str] = "docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json"
CROSSCHECK_PATH: Final[str] = "docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md"
REQUESTS_PATH: Final[str] = "docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md"
APPROVED_PROFILE_PATH: Final[str] = "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"

# The test is the only reader of DEMO-0's matrix (D23-06); the module never names this path.
DEMO0_MATRIX_PATH: Final[str] = "generated/demo/demo_0_control_support_matrix.json"


def _load_record(path: str) -> dict:
    """A committed JSON record, read as bytes and parsed strictly (override 29)."""
    document = conditions.load_json_strictly((REPO_ROOT / path).read_bytes())
    assert isinstance(document, dict), path
    return document


def _canonical(document: dict) -> object:
    """`document` as the strict loader reads its canonical bytes: the committed form."""
    return conditions.load_json_strictly(contracts.canonical_json_bytes(document))


def _ids(*spans: tuple[int, int]) -> tuple[str, ...]:
    """`EMS-CTRL-` ids over inclusive numeric spans, sorted."""
    return tuple(
        sorted(f"EMS-CTRL-{n:03d}" for first, last in spans for n in range(first, last + 1))
    )


_CONDITION_THREE_FAILED: Final[tuple[str, ...]] = _ids((1, 6), (8, 8), (16, 16), (55, 60))

# rule: (size, members, digest, excluded controls, blocking entries over the excluded).
# Pre-registered by 23-02 at the real pin; restated here as literals (T-23-22).
_RulePopulation = tuple[int, tuple[str, ...], str | None, int, int]
_EXPECTED_RULES: Final[dict[str, _RulePopulation]] = {
    "R0": (0, (), None, 80, 654),
    "R1": (
        21,
        _ids((9, 15), (17, 22), (30, 30), (33, 33), (39, 39), (42, 42), (52, 52), (62, 62))
        + _ids((75, 75), (79, 79)),
        "fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff",
        59,
        486,
    ),
    "R2": (
        17,
        _ids((9, 15), (17, 22), (33, 33), (39, 39), (42, 42), (79, 79)),
        "d58e48880b9cd55e3f8242ea0b77fa9ea6216fe05117cd79d064e1ca3ab92012",
        63,
        518,
    ),
    "R2P": (
        15,
        _ids((9, 15), (17, 21), (33, 33), (39, 39), (79, 79)),
        "f310d4172ded3287926f1ee6e8357dc9f130d2c972e5ba39e0ec825af0c28644",
        65,
        534,
    ),
    "R3": (
        66,
        tuple(cid for cid in _ids((1, 80)) if cid not in _CONDITION_THREE_FAILED),
        "67c1e7bc98643484aefaf0f12c0d2d40a55774d7d0064eb6b452aa82e2ad33d2",
        14,
        126,
    ),
    "R4": (0, (), None, 80, 654),
}

_CLASSIFICATION_INPUTS: Final[tuple[str, ...]] = (
    "production",
    "internet_exposed",
    "contains_customer_data",
    "ai_enabled",
    "owner",
    "tier",
    "service_criticality",
    "data_classification",
)


# ---------------------------------------------------------------------------------------------
# Task 1: the map and the candidate
# ---------------------------------------------------------------------------------------------


def test_the_committed_condition_map_equals_its_regeneration_at_the_recorded_commits() -> None:
    """PROFILE-01, T-23-20: the committed map is exactly what the pin-bound entry point produces
    at the confirmed pin and the pinned Hayes commit."""
    committed = _load_record(MAP_PATH)
    assert committed["record_kind"] == "DEMO1A_PROFILE_CONDITION_MAP"
    assert committed["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    assert committed["hayes_commit"] == HAYES_CONDITION_COMMIT
    regenerated = conditions.condition_map_at_confirmed_pin(
        ems_commit=resolution.CONFIRMED_EMS_PIN,
        ems_repository_root=EMS_ROOT,
        hayes_commit=HAYES_CONDITION_COMMIT,
        hayes_repository_root=REPO_ROOT,
    )
    assert _canonical(regenerated) == committed
    assert len(committed["rows"]) == 80


def test_the_committed_candidate_equals_its_regeneration_from_the_committed_map() -> None:
    """PROFILE-02, T-23-20: the committed candidate is `candidate_record` of the committed map,
    and it binds that map by digest."""
    committed_map = _load_record(MAP_PATH)
    committed = _load_record(CANDIDATE_PATH)
    assert _canonical(conditions.candidate_record(committed_map)) == committed
    assert committed["record_kind"] == conditions.CANDIDATE_RECORD_KIND
    assert committed["record_kind"] == "DEMO1A_PROFILE_CANDIDATE"
    assert committed["condition_map_sha256"] == contracts.document_sha256(committed_map)
    assert committed["ems_commit"] == committed_map["ems_commit"]
    assert committed["hayes_commit"] == committed_map["hayes_commit"]


def test_the_candidate_rule_populations_and_digests_are_the_pre_registered_figures() -> None:
    """D23-08, D23-09, T-23-22: each rule carries its pre-registered size, members and digest;
    the empty rules R0 and R4 are stated as zero with a note, never padded."""
    candidate = _load_record(CANDIDATE_PATH)
    rules = candidate["rules"]
    assert tuple(rules) == tuple(sorted(conditions.MEMBERSHIP_RULES))
    for rule, (size, members, digest, excluded, entries) in _EXPECTED_RULES.items():
        entry = rules[rule]
        assert set(entry) == {
            "text",
            "member_count",
            "members",
            "controls",
            "controls_sha256",
            "evidence_source_classes",
            "excluded",
            "empty_candidate_note",
        }, rule
        assert entry["text"] == conditions.MEMBERSHIP_RULE_TEXT[rule], rule
        assert entry["member_count"] == size, rule
        assert tuple(entry["members"]) == members, rule
        assert [control["control_id"] for control in entry["controls"]] == list(members), rule
        assert entry["controls_sha256"] == digest, rule
        assert len(entry["excluded"]) == excluded, rule
        assert sum(len(item["blocking"].split("; ")) for item in entry["excluded"]) == entries
        for control in entry["controls"]:
            assert "control_version" not in control, (rule, control)
        if size == 0:
            assert entry["controls"] == [], rule
            assert entry["controls_sha256"] is None, rule
            assert entry["evidence_source_classes"] == [], rule
            note = entry["empty_candidate_note"]
            assert isinstance(note, str) and "minItems: 1" in note, rule
            assert "padded" in note, rule
        else:
            assert entry["controls_sha256"] == conditions.profile_controls_digest(
                entry["controls"]
            ), rule
            assert entry["empty_candidate_note"] is None, rule
            assert entry["evidence_source_classes"] == sorted(
                {cls for control in entry["controls"] for cls in control["evidence_source_classes"]}
            ), rule
    assert candidate["human_review_triggers_default"] == []
    assert candidate["when_authority_absent_default"] == "UNSUPPORTED"
    assert candidate["binding_ids"]["collector_id_prefix"] == "hayes.collector."
    assert candidate["binding_ids"]["evaluator_id_prefix"] == "hayes.evaluator."
    vocabulary = candidate["evidence_source_class_vocabulary"]
    assert [item["token"] for item in vocabulary] == sorted(item["token"] for item in vocabulary)
    assert len(vocabulary) == 6


def test_every_excluded_control_in_the_candidate_names_every_non_demonstrated_condition() -> None:
    """D23-08, T-23-23: each excluded control's `blocking` names exactly the map's
    non-DEMONSTRATED conditions of that control, in condition order, each with its owner."""
    committed_map = _load_record(MAP_PATH)
    by_id = {row["control_id"]: row for row in committed_map["rows"]}
    candidate = _load_record(CANDIDATE_PATH)
    for rule, entry in candidate["rules"].items():
        members = set(entry["members"])
        excluded_ids = [item["control_id"] for item in entry["excluded"]]
        assert excluded_ids == sorted(set(by_id) - members), rule
        for item in entry["excluded"]:
            row = by_id[item["control_id"]]
            expected = "; ".join(
                f"{key} {cell['status']} {cell['owner']}"
                for key in d0.CONDITION_KEYS
                for cell in [row["conditions"][key]]
                if cell["status"] != d0.DEMONSTRATED
            )
            assert item["blocking"] == expected, (rule, item["control_id"])


def test_the_candidate_states_the_applicability_fact_in_full() -> None:
    """D22-07, D23-02, D23-20, T-23-24: the candidate states that every control is unresolved at
    the pin (the resolver code read from the map, never typed here) and that resolving it would
    also need eight inputs the C1 target contract cannot carry -- a Hayes-side fact."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    statement = candidate["applicability_fact"]
    assert statement == conditions.applicability_fact(committed_map)
    assert "80 of 80" in statement
    codes = collections.Counter(
        code for row in committed_map["rows"] for code in row["conditions"]["2"]["reason_codes"]
    )
    assert len(codes) == 1
    for code, count in codes.items():
        assert f"{code} x{count}" in statement
    for name in _CLASSIFICATION_INPUTS:
        assert name in statement, name
    assert "additionalProperties: false" in statement
    assert "not an EMS ask" in statement


def test_the_candidate_is_a_record_and_never_a_consumable_profile() -> None:
    """D23-10, T-23-21: no approval, rejected by the profile schema, refused by the Phase 21
    gate with `PROFILE_APPROVAL_ABSENT`."""
    candidate = _load_record(CANDIDATE_PATH)
    assert "approval" not in candidate
    assert "not_a_profile" in candidate
    assert "D23-10" in candidate["not_a_profile"]
    assert contracts.supported_control_profile_errors(candidate) != []
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    refusal = gate.profile_consumption_refusal(
        candidate, repository_root=REPO_ROOT, reachable_from=head
    )
    assert refusal == "PROFILE_APPROVAL_ABSENT"


def test_the_recorded_hayes_commit_is_the_pinned_ancestor_of_head() -> None:
    """D23-04: both JSON records name the pinned Hayes commit and the confirmed EMS pin, and the
    Hayes commit is an ancestor of this repository's HEAD (resolved here, in the test only)."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    assert committed_map["hayes_commit"] == HAYES_CONDITION_COMMIT
    assert candidate["hayes_commit"] == HAYES_CONDITION_COMMIT
    assert candidate["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert reader.is_ancestor(HAYES_CONDITION_COMMIT, head, repository_root=REPO_ROOT) is True


# ---------------------------------------------------------------------------------------------
# Task 2: the DEMO-0 cross-check and the EMS authority request register
# ---------------------------------------------------------------------------------------------

_EMS_CELL_REQUESTS: Final[dict[str, str]] = {
    "1": "EMSREQ-IDENTITY",
    "2": "EMSREQ-APPLIC-RULES",
    "3": "EMSREQ-SCOPE-EVIDENCE",
}
_EXPECTED_REQUEST_COUNTS: Final[dict[str, int]] = {
    "EMSREQ-APPLIC-RULES": 80,
    "EMSREQ-SCOPE-EVIDENCE": 14,
    "EMSREQ-CONTROL-VERSION": 80,
    "EMSREQ-CATALOG-STATUS": 1,
    "EMSREQ-CATALOG-LINEAGE": 1,
}
_EXPECTED_APPLIC_CANDIDATE_OF: Final[dict[str, int]] = {"R1": 21, "R2": 17, "R2P": 15, "R3": 66}
_EVIDENCE_LINE: Final[re.Pattern[str]] = re.compile(
    r"^  - `([0-9a-f]{40}):([^:`]+):([0-9a-f]{40})`$", re.MULTILINE
)
_CELL_LETTERS: Final[dict[str, str]] = {"DEMONSTRATED": "D", "NOT_DEMONSTRATED": "N", "FAILED": "F"}


def _load_demo0() -> dict:
    """DEMO-0's matrix, read by this test (never by the module) and parsed strictly."""
    document = conditions.load_json_strictly((REPO_ROOT / DEMO0_MATRIX_PATH).read_bytes())
    assert isinstance(document, dict)
    return document


def _committed_text(path: str) -> str:
    """A committed Markdown record as text with CRLF normalised (override 12)."""
    return (REPO_ROOT / path).read_bytes().decode("utf-8").replace("\r\n", "\n")


def _section(text: str, heading: str) -> str:
    """The body under `## <heading>` up to the next level-2 heading."""
    start = text.index(f"\n## {heading}\n")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def _register_row_problems(rows: list[dict], map_record: dict) -> list[str]:
    """Each EMS-owned non-DEMONSTRATED cell with no row, each cell row with no such cell (or
    under the wrong request id, or repeated), and each control missing its
    `EMSREQ-CONTROL-VERSION` row."""
    expected = collections.Counter(
        (row["control_id"], key)
        for row in map_record["rows"]
        for key, cell in row["conditions"].items()
        if cell["status"] != d0.DEMONSTRATED and cell["owner"] == "EMS_AUTHORITY"
    )
    found = collections.Counter(
        (row["control"], row["condition"])
        for row in rows
        if row["request_id"] in _EMS_CELL_REQUESTS.values()
    )
    problems = [
        f"no row for {control} condition {key}"
        for (control, key) in sorted(expected)
        if found[(control, key)] == 0
    ]
    problems += [
        f"row without an EMS-owned gap: {control} condition {key}"
        for (control, key) in sorted(found)
        if expected[(control, key)] == 0
    ]
    problems += [
        f"repeated row: {control} condition {key}"
        for (control, key), count in sorted(found.items())
        if count > 1
    ]
    problems += [
        f"wrong request id {row['request_id']} for {row['control']} condition {row['condition']}"
        for row in rows
        if row["request_id"] in _EMS_CELL_REQUESTS.values()
        and _EMS_CELL_REQUESTS.get(row["condition"]) != row["request_id"]
    ]
    versioned = {row["control"] for row in rows if row["request_id"] == "EMSREQ-CONTROL-VERSION"}
    problems += [
        f"no EMSREQ-CONTROL-VERSION row for {row['control_id']}"
        for row in map_record["rows"]
        if row["control_id"] not in versioned
    ]
    return problems


def test_the_crosscheck_equals_its_regeneration_and_records_every_divergence() -> None:
    """D23-06, T-23-20: the committed cross-check is the pure rendering of the committed map
    beside DEMO-0's matrix; 0 status disagreements and 104 reason divergences, each under the
    condition-2 or condition-5 explanation."""
    committed_map = _load_record(MAP_PATH)
    demo0 = _load_demo0()
    rendered = conditions.crosscheck_markdown(
        committed_map, demo0_document=demo0, demo0_label=DEMO0_MATRIX_PATH
    )
    text = _committed_text(CROSSCHECK_PATH)
    assert text == rendered

    demo0_rows = {row["control_id"]: row["eligibility_conditions"] for row in demo0["rows"]}
    status_differ = 0
    reason_differ: collections.Counter[str] = collections.Counter()
    for row in committed_map["rows"]:
        for key, cell in row["conditions"].items():
            theirs = demo0_rows[row["control_id"]][key]
            if cell["status"] != theirs["status"]:
                status_differ += 1
            elif cell["reason_codes"] != theirs["reason_codes"]:
                reason_differ[key] += 1
    assert status_differ == 0
    assert dict(reason_differ) == {"2": 80, "5": 24}
    assert demo0["ems_commit"] == resolution.CONFIRMED_EMS_PIN
    assert "hayes_commit" not in demo0

    assert "- Cells compared: 800 (80 controls x 10 conditions)." in text
    assert "- Status disagreements: 0." in text
    assert "- Reason-level divergences (same status, different reason codes): 104." in text
    assert _section(text, "Status disagreements").strip().endswith("none")
    divergences = _section(text, "Reason-level divergences")
    assert re.findall(r"^### Condition (\d+): (\d+) controls$", divergences, re.MULTILINE) == [
        ("2", "80"),
        ("5", "24"),
    ]
    assert divergences.count("- Explanation: ") == 2
    assert "the Phase 22 resolver" in divergences
    assert "untracked evaluator family modules are absent" in divergences
    assert "NO PRE-REGISTERED EXPLANATION" not in text


def test_the_crosscheck_is_labelled_and_never_resolves_toward_demo0() -> None:
    """D23-06, T-23-27: labelled cross-check and not authority; every map status in the 80-row
    table is the committed map's, and a planted DEMO-0 disagreement still shows the map's
    status while being listed as a disagreement."""
    committed_map = _load_record(MAP_PATH)
    text = _committed_text(CROSSCHECK_PATH)
    title, _, rest = text.partition("\n\n")
    first_paragraph = rest.partition("\n\n")[0]
    assert "cross-check, not authority" in title
    assert "cross-check, not authority" in first_paragraph
    assert "No disagreement is resolved toward DEMO-0" in text

    table = dict(
        re.findall(r"^\| (EMS-CTRL-\d{3}) \| ([DNF]{10}) \| [DNF?]{10} \|$", text, re.MULTILINE)
    )
    assert len(table) == 80
    for row in committed_map["rows"]:
        expected = "".join(
            _CELL_LETTERS[row["conditions"][key]["status"]] for key in d0.CONDITION_KEYS
        )
        assert table[row["control_id"]] == expected, row["control_id"]

    planted = _load_demo0()
    target = next(row for row in planted["rows"] if row["control_id"] == "EMS-CTRL-009")
    map_row = next(row for row in committed_map["rows"] if row["control_id"] == "EMS-CTRL-009")
    assert map_row["conditions"]["4"]["status"] == "NOT_DEMONSTRATED"
    target["eligibility_conditions"]["4"]["status"] = "DEMONSTRATED"
    planted_text = conditions.crosscheck_markdown(
        committed_map, demo0_document=planted, demo0_label=DEMO0_MATRIX_PATH
    )
    assert "- Status disagreements: 1." in planted_text
    assert "| EMS-CTRL-009 | 4 | NOT_DEMONSTRATED | DEMONSTRATED |" in planted_text
    planted_rows = {
        control_id: (map_cells, demo0_cells)
        for control_id, map_cells, demo0_cells in re.findall(
            r"^\| (EMS-CTRL-\d{3}) \| ([DNF]{10}) \| ([DNF?]{10}) \|$", planted_text, re.MULTILINE
        )
    }
    assert len(planted_rows) == 80
    map_cells, demo0_cells = planted_rows["EMS-CTRL-009"]
    # The map's status is never resolved toward DEMO-0; the planted DEMO-0 value is shown beside
    # it, at condition 4's position in `d0.CONDITION_KEYS`.
    assert map_cells == table["EMS-CTRL-009"]
    index = list(d0.CONDITION_KEYS).index("4")
    assert index == 3
    assert demo0_cells[index] == "D"
    assert map_cells[index] == "N"


def test_the_ems_request_register_equals_its_regeneration() -> None:
    """D23-20, T-23-20: the committed register is the rendering of the committed map and
    candidate."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rendered = conditions.ems_authority_requests_markdown(committed_map, candidate)
    assert _committed_text(REQUESTS_PATH) == rendered


def test_every_ems_owned_gap_of_every_control_has_a_request_row() -> None:
    """PROFILE-03, D23-20, T-23-25: every EMS-owned non-DEMONSTRATED cell has exactly one row,
    every control has its control-version row, and the per-id and candidate-of counts are the
    pre-registered ones."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rows = list(conditions.ems_authority_request_rows(committed_map, candidate))
    assert _register_row_problems(rows, committed_map) == []
    assert len(rows) == 176
    counts = collections.Counter(row["request_id"] for row in rows)
    assert dict(counts) == _EXPECTED_REQUEST_COUNTS
    applic = [row for row in rows if row["request_id"] == "EMSREQ-APPLIC-RULES"]
    applic_of = collections.Counter(rule for row in applic for rule in row["candidate_of"])
    assert dict(applic_of) == _EXPECTED_APPLIC_CANDIDATE_OF
    for row in applic:
        members = {
            rule for rule, entry in candidate["rules"].items() if row["control"] in entry["members"]
        }
        assert set(row["candidate_of"]) == members, row
    scope = [row for row in rows if row["request_id"] == "EMSREQ-SCOPE-EVIDENCE"]
    assert all(row["candidate_of"] == [] for row in scope)
    text = _committed_text(REQUESTS_PATH)
    headings = re.findall(r"^## (EMSREQ-[A-Z-]+)$", text, re.MULTILINE)
    assert headings == list(_EXPECTED_REQUEST_COUNTS)
    assert "EMSREQ-IDENTITY" not in text
    table_rows = re.findall(r"^\| (EMS-CTRL-\d{3}|ALL CONTROLS) \| ", text, re.MULTILINE)
    assert len(table_rows) == 176


def test_every_profiled_control_has_an_applic_rules_request_row() -> None:
    """D28-04, DIAG-02: every profiled control already has an EMSREQ-APPLIC-RULES row, so Phase 28
    files no new or changed request; the register stays byte-stable."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rows = list(conditions.ems_authority_request_rows(committed_map, candidate))
    applic_ids = {row["control"] for row in rows if row["request_id"] == "EMSREQ-APPLIC-RULES"}
    profiled_ids = {c["control_id"] for c in _load_record(APPROVED_PROFILE_PATH)["controls"]}
    assert len(profiled_ids) == 21
    assert profiled_ids - applic_ids == set()


def test_every_request_cites_the_ems_commit_path_and_blob() -> None:
    """D23-20, T-23-25: every evidence line is `<pin>:<path>:<blob>`, and each blob is the blob
    at that path in the EMS tree at the pin."""
    text = _committed_text(REQUESTS_PATH)
    blobs = reader.walk_blobs(resolution.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    for heading in _EXPECTED_REQUEST_COUNTS:
        cited = _EVIDENCE_LINE.findall(_section(text, heading))
        assert cited, heading
        for commit, path, blob in cited:
            assert commit == resolution.CONFIRMED_EMS_PIN, (heading, path)
            assert blobs[path][1] == blob, (heading, path)


def test_catalog_status_and_lineage_are_requests_and_not_condition_failures() -> None:
    """Orchestrator decision 3, T-23-26: the catalog status and the lineage mismatch are one
    document-level request each, carrying the measured facts; conditions 1 and 3 keep 80 and
    66/14."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rows = conditions.ems_authority_request_rows(committed_map, candidate)
    documents = [row for row in rows if row["control"] == "ALL CONTROLS"]
    assert documents == [
        {
            "request_id": request_id,
            "control": "ALL CONTROLS",
            "condition": "none (informational; changes no condition)",
            "candidate_of": [],
        }
        for request_id in ("EMSREQ-CATALOG-STATUS", "EMSREQ-CATALOG-LINEAGE")
    ]
    facts = committed_map["ems_facts"]
    assert facts["catalog_classification_status_counts"] == {"PROVISIONAL": 80}
    assert facts["scope_registry_classification_status_counts"] == {"APPROVED": 80}
    assert facts["archive_declared_catalog_sha256"] != facts["catalog_blob_sha256"]
    text = _committed_text(REQUESTS_PATH)
    status = _section(text, "EMSREQ-CATALOG-STATUS")
    assert '{"PROVISIONAL": 80}' in status and '{"APPROVED": 80}' in status
    lineage = _section(text, "EMSREQ-CATALOG-LINEAGE")
    assert facts["archive_declared_catalog_sha256"] in lineage
    assert facts["catalog_blob_sha256"] in lineage
    statuses = {
        key: collections.Counter(row["conditions"][key]["status"] for row in committed_map["rows"])
        for key in ("1", "3")
    }
    assert dict(statuses["1"]) == {"DEMONSTRATED": 80}
    assert dict(statuses["3"]) == {"DEMONSTRATED": 66, "FAILED": 14}


def test_the_register_carries_the_hayes_contract_fact_as_not_an_ems_ask() -> None:
    """D22-07, D23-20, T-23-24: under `EMSREQ-APPLIC-RULES`, a subsection records the eight
    classification inputs the C1 contract cannot carry as a Hayes-side fact, not an EMS ask."""
    text = _committed_text(REQUESTS_PATH)
    applic = _section(text, "EMSREQ-APPLIC-RULES")
    marker = "\n### Hayes-side contract fact (not an EMS ask)\n"
    assert applic.count(marker) == 1
    assert text.count(marker) == 1
    fact = applic.split(marker, 1)[1].split("\n| control |", 1)[0]
    for name in _CLASSIFICATION_INPUTS:
        assert name in fact, name
    assert "additionalProperties: false" in fact
    assert "not an EMS ask" in fact
    candidate = _load_record(CANDIDATE_PATH)
    assert fact.strip() in candidate["applicability_fact"]


def test_the_register_row_check_fires_on_a_dropped_row() -> None:
    """T-23-25 (override 30): the row-completeness check is `[]` over the real rows and reports
    exactly the one dropped `EMSREQ-APPLIC-RULES` row, naming its control and condition 2."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rows = list(conditions.ems_authority_request_rows(committed_map, candidate))
    assert _register_row_problems(rows, committed_map) == []
    dropped = next(row for row in rows if row["request_id"] == "EMSREQ-APPLIC-RULES")
    remaining = [row for row in rows if row is not dropped]
    problems = _register_row_problems(remaining, committed_map)
    assert problems == [f"no row for {dropped['control']} condition 2"]


# The two ways the module's pinned rule texts and the committed candidate record can disagree,
# named so a planted leg can assert exactly which one fired rather than merely that something did.
RULE_TEXT_DIFFERS: Final[str] = "RULE_TEXT_DIFFERS"
RULE_ID_ON_ONE_SIDE_ONLY: Final[str] = "RULE_ID_ON_ONE_SIDE_ONLY"


def _rule_text_problems(record: Mapping) -> list[str]:
    """Every way `record`'s six rule entries and `conditions.MEMBERSHIP_RULE_TEXT` disagree, in a
    declared order: first each rule id present on one side only, then each rule whose recorded
    `text` is not byte-identical to the module's.

    Pure over its argument and performing no file access, so a planted record reaches exactly the
    entry the committed record reaches (override 39, T-23-90).
    """
    recorded = record["rules"]
    expected = conditions.MEMBERSHIP_RULE_TEXT
    problems = [
        f"{RULE_ID_ON_ONE_SIDE_ONLY}: {rule}"
        for rule in sorted(set(recorded) ^ set(expected))
    ]
    problems += [
        f"{RULE_TEXT_DIFFERS}: {rule}"
        for rule in sorted(set(recorded) & set(expected))
        if recorded[rule].get("text") != expected[rule]
    ]
    return problems


def test_the_membership_rule_texts_are_the_texts_the_candidate_record_carries() -> None:
    """Override 39, WR-05, T-23-90: `MEMBERSHIP_RULE_TEXT` is byte-identical, for each of the six
    rules, to the `text` that rule's entry carries in the committed candidate record -- the text
    quoted verbatim in `23-REVIEW-PACKET.md`, the document the developer read end to end before
    ruling.

    The decision is `_rule_text_problems`, which is pure over a parsed record, so the two planted
    records below reach exactly the entry the committed record reaches and the empty list is a
    measurement rather than a vacuity. Both plants are in memory; no file on disk is touched.

    This pins a record of what was reviewed. It never licenses rewriting that record to suit a
    later fix: if the two ever disagree, the fix moves, not the record.
    """
    candidate = _load_record(CANDIDATE_PATH)
    assert _rule_text_problems(candidate) == []
    assert tuple(sorted(candidate["rules"])) == tuple(sorted(conditions.MEMBERSHIP_RULES))
    assert len(conditions.MEMBERSHIP_RULE_TEXT) == 6

    reworded_entry = {
        **candidate["rules"]["R4"],
        "text": conditions.MEMBERSHIP_RULE_TEXT["R4"] + " (reworded)",
    }
    reworded = {**candidate, "rules": {**candidate["rules"], "R4": reworded_entry}}
    assert _rule_text_problems(reworded) == [f"{RULE_TEXT_DIFFERS}: R4"]

    dropped = {
        **candidate,
        "rules": {rule: entry for rule, entry in candidate["rules"].items() if rule != "R1"},
    }
    assert _rule_text_problems(dropped) == [f"{RULE_ID_ON_ONE_SIDE_ONLY}: R1"]


def test_every_phase_twenty_three_record_is_lf_only_and_free_of_raw_separators() -> None:
    """Override 31, T-23-28: the four records carry no CR, NUL, U+2028 or U+2029 byte in this
    working tree."""
    for path in (MAP_PATH, CANDIDATE_PATH, CROSSCHECK_PATH, REQUESTS_PATH):
        raw = (REPO_ROOT / path).read_bytes()
        for forbidden in (b"\r", b"\x00", "\u2028".encode(), "\u2029".encode()):
            assert forbidden not in raw, (path, forbidden)
