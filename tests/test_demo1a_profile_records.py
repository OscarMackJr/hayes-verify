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
    statement = candidate["applicability_statement"]
    assert statement == conditions.applicability_statement(committed_map)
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
