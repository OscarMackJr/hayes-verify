"""Pins for the DEMO-1A origin/main reconciliation record (RECON-01, RECON-02).

Every figure asserted here was measured from committed objects and pre-registered in
`20-01-PLAN.md` before this file existed. A test that disagrees with a pin is reporting a defect
in the builder, never a reason to move the pin.

**When a pin goes red after unrelated Wave 2D work.** Three tests measure the live working tree:
the presence-class counts, the population, and the fresh-build equality. 48 population paths have
untracked Wave 2D twins on disk, and an unrelated edit to any of them moves `UNTRACKED_SAME` to
`UNTRACKED_DIFF` and turns this file red. That red is correct: it says the dated record no longer
describes the tree it was measured against. The response is a dated supersession record -- a new
measurement, written down, with its date and cause -- and never a silent re-pin of these literals.
That is D20-13's supersession rule applied to the working-tree measurement rather than to the ref.

`test_the_committed_record_equals_a_fresh_build` is the gate that stops any value in the record
from being hand-typed: the committed bytes must equal what the builder produces right now.
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
from jsonschema import Draft202012Validator
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers

from hayes_verify import demo0_component_discovery
from hayes_verify import demo1a_reconciliation as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
)

ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
MERGE_BASE_COMMIT: Final[str] = "c10105fd7f86c09882089fe1b98e28a910d6f544"
BRANCH_MEASUREMENT_COMMIT: Final[str] = "c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"
CHARTER_SOURCE_PATH: Final[str] = ".planning/v4.0-MILESTONE-START-RULINGS.md"

POPULATION_COUNT: Final[int] = 289
CHANGE_COUNTS: Final[dict] = {"ADDED": 282, "MODIFIED": 7}
PRESENCE_COUNTS: Final[dict] = {
    "ABSENT": 219,
    "TRACKED_DIFF": 19,
    "TRACKED_SAME": 3,
    "UNTRACKED_SAME": 38,
    "UNTRACKED_DIFF": 10,
}
GROUP_COUNTS: Final[dict] = {
    "onboarding-module": 11,
    "onboarding-test-or-schema": 22,
    "evaluator-registry-or-family": 30,
    "aa4-live-evaluator": 2,
    "aa4-authority-record": 36,
    "generated-output": 125,
    "script": 29,
    "other": 34,
}
AUTHORITY_BASIS_COUNTS: Final[dict] = {
    "AUTHORITY_CANDIDATE_RECORD": 14,
    "ORIGIN_MAIN_AUTHORITY_RECORD": 5,
    "BINDING_RECORD": 2,
    "ORIGIN_MAIN_CERTIFICATION": 11,
    "CANDIDATE_OR_DRAFT_REGISTRY": 10,
    "NONE_BY_RULE": 247,
}
MODIFIED_PATHS: Final[tuple[str, ...]] = (
    ".gitignore",
    "contracts/consumer_manifest.json",
    "contracts/contract_freeze.json",
    "contracts/schemas/wave2d_evaluation_request.schema.json",
    "contracts/schemas/wave2d_evaluation_result.schema.json",
    "scripts/validate_contract_bundle.py",
    "tests/test_contracts.py",
)
TRACKED_SAME_PATHS: Final[tuple[str, ...]] = (
    (
        "generated/wave2d/evaluator-expansion/dependency-supply-chain-verification/"
        "verification_manifest.json"
    ),
    (
        "generated/wave2d/evaluator-expansion/"
        "dependency_supply_chain_registry_v1_5_certification.json"
    ),
    "registry/wave2d_evaluator_registry_v1_5.json",
)

# A tracked-on-both-sides path whose origin blob is a different artifact from this branch's file:
# 52 lines there, 809 here. Classifying the working file instead of the blob is T-20-05.
DIVERGENT_TRACKED_PATH: Final[str] = "src/hayes_verify/aa4_live_runtime.py"

_PHASE_FIFTEEN_TOKENS: Final[tuple[str, ...]] = (
    "applicability_state",
    "run_evaluation",
    "EvaluatorRegistry",
    "collect_repository_evidence",
    "live_evaluat",
)


def _git_bytes(args: list[str]) -> bytes:
    """Read-only git, run from test code rather than through the builder under test."""
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        check=True,
    ).stdout


def _git_text(args: list[str]) -> str:
    return _git_bytes(args).decode("utf-8").strip()


def _ls_tree_map(commit: str) -> dict[str, str]:
    blobs: dict[str, str] = {}
    for record in _git_bytes(["ls-tree", "-r", "-z", commit]).split(b"\x00"):
        if not record:
            continue
        meta, raw_path = record.split(b"\t", 1)
        _mode, _object_type, object_id = meta.decode("utf-8").split()
        blobs[raw_path.decode("utf-8")] = object_id
    return blobs


def _judgement(path: str) -> dict:
    """A schema-valid judgement, used only to drive the refusal paths."""
    return {
        "path": path,
        "technical_state": "not-relevant",
        "rationale": "A rationale long enough to satisfy the schema's forty-character floor.",
        "charter_clause": "excluded-ui",
        "charter_relation": "excluded-by",
        "depends_on_unheld_authority": False,
        "authority_dependency_reason": None,
        "citations": [
            {
                "role": "classified-artifact",
                "commit": ORIGIN_MAIN_COMMIT,
                "path": path,
                "blob": "0" * 40,
            }
        ],
    }


def _write_slice(directory: Path, name: str, judgements: list[dict]) -> None:
    payload = {"schema_version": "1.0.0", "slice": name, "judgements": judgements}
    (directory / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")


@pytest.fixture(scope="module")
def fresh_record() -> dict:
    return m.build_record(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def population() -> tuple[dict, ...]:
    return m.enumerate_population(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def committed_record() -> dict | None:
    """`None` rather than an error when the record has not been written yet, so the tests that
    depend on it fail on their own assertion instead of collapsing into a fixture error."""
    if not m.RECORD_PATH.is_file():
        return None
    return json.loads(m.RECORD_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------------------------
# The population (D20-01, T-20-05)
# ---------------------------------------------------------------------------------------------


def test_the_population_is_the_pinned_net_diff(population) -> None:
    """The builder's own tree walk must equal git's own net diff between the two pinned commits."""
    fields = _git_bytes(
        ["diff", "--no-renames", "--name-status", "-z", MERGE_BASE_COMMIT, ORIGIN_MAIN_COMMIT]
    ).split(b"\x00")
    expected: dict[str, str] = {}
    index = 0
    while index + 1 < len(fields):
        status = fields[index].decode("utf-8")
        path = fields[index + 1].decode("utf-8")
        if status:
            expected[path] = status
        index += 2

    assert len(expected) == POPULATION_COUNT
    assert {entry["path"] for entry in population} == set(expected)
    assert len(population) == POPULATION_COUNT
    measured = {"ADDED": 0, "MODIFIED": 0}
    for entry in population:
        assert entry["change"] == {"A": "ADDED", "M": "MODIFIED"}[expected[entry["path"]]]
        measured[entry["change"]] += 1
    assert measured == CHANGE_COUNTS
    assert not [status for status in expected.values() if status == "D"]


def test_the_seven_modified_paths_are_the_pinned_set(population) -> None:
    modified = tuple(entry["path"] for entry in population if entry["change"] == "MODIFIED")
    assert modified == MODIFIED_PATHS
    for entry in population:
        if entry["change"] == "MODIFIED":
            assert entry["base_blob"] is not None
        else:
            assert entry["base_blob"] is None


# ---------------------------------------------------------------------------------------------
# The derived presence class (D20-03, D20-17, T-20-06)
# ---------------------------------------------------------------------------------------------


def test_the_presence_class_counts_are_the_pinned_measurement(fresh_record) -> None:
    assert fresh_record["presence_class_counts"] == PRESENCE_COUNTS


def test_the_three_tracked_same_paths_are_the_pinned_set(fresh_record) -> None:
    same = tuple(
        row["path"] for row in fresh_record["rows"] if row["presence_class"] == "TRACKED_SAME"
    )
    assert same == tuple(sorted(TRACKED_SAME_PATHS))
    for row in fresh_record["rows"]:
        if row["presence_class"] == "TRACKED_SAME":
            assert row["branch_blob"] == row["origin_blob"]
        elif row["presence_class"] == "TRACKED_DIFF":
            assert row["branch_blob"] is not None
            assert row["branch_blob"] != row["origin_blob"]


def test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row(
    fresh_record,
) -> None:
    """D20-17's cross-check. The ruling chose a CRLF-to-LF normalised in-memory comparison over a
    blob-hashing helper in shipped code; the two must still agree on every untracked row, or the
    normalisation rule is wrong. `hash-object` is run from test code only, which is exactly the
    latitude the ruling grants."""
    untracked = [
        row for row in fresh_record["rows"] if row["presence_class"].startswith("UNTRACKED")
    ]
    assert len(untracked) == PRESENCE_COUNTS["UNTRACKED_SAME"] + PRESENCE_COUNTS["UNTRACKED_DIFF"]
    hashes = _git_text(["hash-object", "--", *[row["path"] for row in untracked]]).splitlines()
    assert len(hashes) == len(untracked)
    for row, working_blob in zip(untracked, hashes, strict=True):
        expected = "UNTRACKED_SAME" if working_blob.strip() == row["origin_blob"] else (
            "UNTRACKED_DIFF"
        )
        assert row["presence_class"] == expected, row["path"]


def test_a_crlf_only_difference_is_same_and_a_one_byte_difference_is_diff(tmp_path) -> None:
    """The D20-17 hazard in miniature: under `core.autocrlf=true` a byte-identical twin is on disk
    with CRLF endings. A raw comparison calls it different; the normalised one does not."""
    origin_bytes = b"alpha\nbeta\ngamma\n"

    def read_blob(_blob: str) -> bytes:
        return origin_bytes

    (tmp_path / "crlf.txt").write_bytes(b"alpha\r\nbeta\r\ngamma\r\n")
    (tmp_path / "onebyte.txt").write_bytes(b"alpha\nbeta\ngammaX\n")

    same = m.derive_presence_class(
        "crlf.txt",
        "a" * 40,
        branch_blobs={},
        workspace_root=tmp_path,
        read_blob=read_blob,
    )
    diff = m.derive_presence_class(
        "onebyte.txt",
        "a" * 40,
        branch_blobs={},
        workspace_root=tmp_path,
        read_blob=read_blob,
    )
    absent = m.derive_presence_class(
        "nothing-here.txt",
        "a" * 40,
        branch_blobs={},
        workspace_root=tmp_path,
        read_blob=read_blob,
    )

    assert same == {"presence_class": "UNTRACKED_SAME", "branch_blob": None}
    assert diff == {"presence_class": "UNTRACKED_DIFF", "branch_blob": None}
    assert absent == {"presence_class": "ABSENT", "branch_blob": None}


# ---------------------------------------------------------------------------------------------
# Only the origin blob is classified, and the twins are left alone (D20-08, T-20-05, T-20-07)
# ---------------------------------------------------------------------------------------------


def test_a_row_classifies_the_origin_blob_never_the_working_tree_twin(fresh_record) -> None:
    row = next(r for r in fresh_record["rows"] if r["path"] == DIVERGENT_TRACKED_PATH)
    assert row["origin_blob"] == _git_text(
        ["rev-parse", f"{ORIGIN_MAIN_COMMIT}:{DIVERGENT_TRACKED_PATH}"]
    )
    assert row["presence_class"] == "TRACKED_DIFF"
    assert row["branch_blob"] != row["origin_blob"]
    assert row["classified_artifact_citation"] == {
        "role": "classified-artifact",
        "commit": ORIGIN_MAIN_COMMIT,
        "path": DIVERGENT_TRACKED_PATH,
        "blob": row["origin_blob"],
    }
    origin_lines = len(
        _git_bytes(["cat-file", "blob", row["origin_blob"]]).splitlines()
    )
    working_lines = len((REPO_ROOT / DIVERGENT_TRACKED_PATH).read_bytes().splitlines())
    assert origin_lines != working_lines, (
        "this path's origin blob and working file are supposed to be different artifacts; if they "
        "have converged, this test no longer proves which one was classified"
    )


def test_no_untracked_twin_content_or_digest_enters_the_record(fresh_record) -> None:
    """T-20-07. A twin's bytes are compared in memory and discarded; nothing derived from them is
    representable in the record.

    The `hash-object` leg is applied only to `UNTRACKED_DIFF` rows on purpose: for an
    `UNTRACKED_SAME` twin that digest *equals* the origin blob id, which is legitimately in the
    record as `origin_blob`. Asserting its absence there would assert against the record's own
    subject matter rather than against leakage.
    """
    serialized = json.dumps(fresh_record, sort_keys=True)
    present_hexes = set(re.findall(r"[0-9a-f]{40}", serialized))
    present_hexes |= set(re.findall(r"[0-9a-f]{64}", serialized))

    untracked = [
        row for row in fresh_record["rows"] if row["presence_class"].startswith("UNTRACKED")
    ]
    assert untracked
    for row in untracked:
        assert row["branch_blob"] is None, row["path"]
        working = (REPO_ROOT / row["path"]).read_bytes()
        forbidden = {
            hashlib.sha256(working).hexdigest(),
            hashlib.sha256(m.normalise_line_endings(working)).hexdigest(),
        }
        if row["presence_class"] == "UNTRACKED_DIFF":
            forbidden.add(_git_text(["hash-object", "--", row["path"]]))
        leaked = forbidden & present_hexes
        assert not leaked, (row["path"], sorted(leaked))


def test_building_the_record_leaves_every_untracked_twin_byte_unchanged(fresh_record) -> None:
    """T-20-08 and T-1-11: the 48 protected twins must survive a build untouched."""
    twins = [
        row["path"] for row in fresh_record["rows"] if row["presence_class"].startswith("UNTRACKED")
    ]
    assert twins

    def _snapshot() -> dict[str, tuple[str, int, int]]:
        state: dict[str, tuple[str, int, int]] = {}
        for path in twins:
            target = REPO_ROOT / path
            stat = target.stat()
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            state[path] = (digest, stat.st_size, stat.st_mtime_ns)
        return state

    before = _snapshot()
    m.build_record(repository_root=REPO_ROOT)
    assert _snapshot() == before


# ---------------------------------------------------------------------------------------------
# Groups (D20-02) and the authority basis (D20-05)
# ---------------------------------------------------------------------------------------------


def test_the_group_counts_are_the_pinned_measurement(fresh_record) -> None:
    assert fresh_record["group_counts"] == GROUP_COUNTS
    named = {"onboarding-module", "aa4-live-evaluator", "aa4-authority-record"}
    assert named <= set(m.NAMED_GROUPS)


def test_a_path_matching_two_group_rules_takes_the_first() -> None:
    """First match in file order wins -- asserted in both directions, so the test cannot pass by
    the rule order happening to agree with some other ordering."""
    first_wins = {
        "schema_version": "1.0.0",
        "default_group": "other",
        "rules": [
            {"group": "script", "match": "prefix", "value": "scripts/", "suffix": None},
            {"group": "generated-output", "match": "exact", "value": "scripts/x.py",
             "suffix": None},
        ],
    }
    reversed_rules = {
        "schema_version": "1.0.0",
        "default_group": "other",
        "rules": list(reversed(first_wins["rules"])),
    }
    assert m.derive_group("scripts/x.py", first_wins) == "script"
    assert m.derive_group("scripts/x.py", reversed_rules) == "generated-output"
    assert m.derive_group("nowhere/x.py", first_wins) == "other"


def test_the_authority_basis_counts_are_the_pinned_measurement(fresh_record) -> None:
    assert fresh_record["authority_basis_counts"] == AUTHORITY_BASIS_COUNTS
    for row in fresh_record["rows"]:
        assert row["origin_status_authority"] == "NON_AUTHORITATIVE"
        if row["authority_basis"] == "NONE_BY_RULE":
            assert row["origin_status_fields"] == {}
    registries = [
        row
        for row in fresh_record["rows"]
        if row["authority_basis"] == "CANDIDATE_OR_DRAFT_REGISTRY"
    ]
    assert len(registries) == AUTHORITY_BASIS_COUNTS["CANDIDATE_OR_DRAFT_REGISTRY"]
    for row in registries:
        assert any(
            marker in value
            for value in row["origin_status_fields"].values()
            for marker in m.CANDIDATE_MARKERS
        ), row["path"]


# ---------------------------------------------------------------------------------------------
# Judgement loading and its refusals (D20-07)
# ---------------------------------------------------------------------------------------------


def test_an_empty_judgements_directory_yields_every_path_unjudged(tmp_path) -> None:
    record = m.build_record(repository_root=REPO_ROOT, judgements_dir=tmp_path)
    assert record["judged_count"] == 0
    assert len(record["unjudged_paths"]) == POPULATION_COUNT
    assert record["record_status"] == "INCOMPLETE_JUDGEMENT"
    assert all(row["judgement"] is None and row["outcome"] is None for row in record["rows"])
    assert record["final_state_counts"] == dict.fromkeys(m.FINAL_STATES, 0)


def test_a_slice_with_no_judgements_is_refused(tmp_path) -> None:
    _write_slice(tmp_path, "empty", [])
    with pytest.raises(m.ReconciliationRefusedError, match="JUDGEMENT_SLICE_INVALID"):
        m.load_judgements(judgements_dir=tmp_path, population_paths={"a/b.py"})


def test_a_judgement_for_a_path_outside_the_population_is_refused(tmp_path) -> None:
    _write_slice(tmp_path, "stray", [_judgement("not/in/the/population.py")])
    with pytest.raises(
        m.ReconciliationRefusedError, match="JUDGEMENT_FOR_PATH_OUTSIDE_POPULATION"
    ):
        m.load_judgements(judgements_dir=tmp_path, population_paths={"a/b.py"})


def test_a_path_judged_in_two_slices_is_refused(tmp_path) -> None:
    _write_slice(tmp_path, "alpha", [_judgement("a/b.py")])
    _write_slice(tmp_path, "beta", [_judgement("a/b.py")])
    with pytest.raises(m.ReconciliationRefusedError, match="PATH_JUDGED_TWICE"):
        m.load_judgements(judgements_dir=tmp_path, population_paths={"a/b.py"})


# ---------------------------------------------------------------------------------------------
# The committed record (T-20-11)
# ---------------------------------------------------------------------------------------------


def test_the_committed_record_validates_against_the_schema(committed_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors = sorted(
        Draft202012Validator(schema).iter_errors(committed_record),
        key=lambda error: list(error.path),
    )
    assert not errors, [f"{error.json_path}: {error.message}" for error in errors[:3]]
    assert committed_record["population_count"] == POPULATION_COUNT
    assert committed_record["judgement_review_state"] == (
        "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"
    )


def test_the_committed_record_equals_a_fresh_build(fresh_record, population, tmp_path) -> None:
    """Nothing in the record may be hand-typed or hand-repaired: the committed bytes must equal
    what the builder writes right now, byte for byte."""
    assert m.RECORD_PATH.is_file(), (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    fresh_path = tmp_path / "fresh.json"
    m.write_record(fresh_record, output_path=fresh_path, population=population)
    assert fresh_path.read_bytes() == m.RECORD_PATH.read_bytes()


def test_rows_are_sorted_by_path(fresh_record) -> None:
    paths = [row["path"] for row in fresh_record["rows"]]
    assert paths == sorted(paths)
    assert len(set(paths)) == len(paths)


def test_the_writer_refuses_a_final_state_that_disagrees_with_the_predicate(
    fresh_record, population, tmp_path
) -> None:
    """The mutated value is a *valid* enum member, so the schema passes it and only the semantic
    check can catch it -- which is the whole point of having one."""
    record = copy.deepcopy(fresh_record)
    judged = next(row for row in record["rows"] if row["outcome"] is not None)
    assert judged["outcome"]["final_state"] != "reference-only"
    judged["outcome"]["final_state"] = "reference-only"

    output = tmp_path / "refused.json"
    with pytest.raises(m.ReconciliationInvalidError, match="disagrees with the predicate"):
        m.write_record(record, output_path=output, population=population)
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


# ---------------------------------------------------------------------------------------------
# The pinned commits and the charter (D20-13, D20-07)
# ---------------------------------------------------------------------------------------------


def test_the_branch_measurement_commit_is_an_ancestor_of_head(fresh_record) -> None:
    assert fresh_record["branch_measurement_commit"] == BRANCH_MEASUREMENT_COMMIT
    assert fresh_record["origin_main_commit"] == ORIGIN_MAIN_COMMIT
    assert fresh_record["merge_base_commit"] == MERGE_BASE_COMMIT
    subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "merge-base",
            "--is-ancestor",
            BRANCH_MEASUREMENT_COMMIT,
            "HEAD",
        ],
        capture_output=True,
        check=True,
    )


def test_no_tracked_population_path_has_moved_since_the_measurement_commit(fresh_record) -> None:
    """The record pins this branch by SHA so a later commit cannot move it silently. If a commit
    after the measurement commit *did* touch a population path, this fails and the record needs a
    dated supersession, not a new pin."""
    head_blobs = _ls_tree_map("HEAD")
    for row in fresh_record["rows"]:
        if not row["presence_class"].startswith("TRACKED"):
            continue
        assert head_blobs.get(row["path"]) == row["branch_blob"], row["path"]


def test_every_charter_clause_quote_appears_verbatim_in_the_charter(fresh_record) -> None:
    charter = _git_bytes(
        ["cat-file", "blob", f"{BRANCH_MEASUREMENT_COMMIT}:{CHARTER_SOURCE_PATH}"]
    ).decode("utf-8")
    paragraph = next(
        line for line in charter.splitlines() if line.startswith("> **DEMO-1")
    )
    assert len(m.CHARTER_CLAUSES) == 14
    for clause_id, quote in m.CHARTER_CLAUSES:
        assert quote in paragraph, clause_id
    citation = fresh_record["charter_source_citation"]
    assert citation["commit"] == BRANCH_MEASUREMENT_COMMIT
    assert citation["path"] == CHARTER_SOURCE_PATH
    assert citation["blob"] == _git_text(
        ["rev-parse", f"{BRANCH_MEASUREMENT_COMMIT}:{CHARTER_SOURCE_PATH}"]
    )


def test_the_schema_clause_vocabulary_equals_the_module_constant() -> None:
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    assert schema["$defs"]["charter_clause_id"]["enum"] == [
        clause_id for clause_id, _quote in m.CHARTER_CLAUSES
    ]
    assert schema["$defs"]["judgement"]["properties"]["technical_state"]["enum"] == list(
        m.TECHNICAL_STATES
    )
    assert schema["$defs"]["outcome"]["properties"]["final_state"]["enum"] == list(m.FINAL_STATES)


# ---------------------------------------------------------------------------------------------
# Isolation: subprocess reach, discovery tokens, and Phase 15 discovery (T-20-09, T-20-10)
# ---------------------------------------------------------------------------------------------


def test_the_builder_reaches_subprocess_only_through_the_git_reader(monkeypatch) -> None:
    sanctioned = frozenset({"hayes_verify.demo1a_git_reader"})
    for module_name in ("hayes_verify.demo1a_reconciliation", "hayes_verify.demo1a_git_reader"):
        source = REPO_ROOT / "src" / "hayes_verify" / f"{module_name.split('.')[-1]}.py"
        assert_reach_only_sanctioned_subprocess_readers(
            source, module_name, monkeypatch, sanctioned=sanctioned
        )


def test_the_reach_proof_fires_on_a_network_violator(monkeypatch) -> None:
    """The non-vacuity leg: the proof above must be capable of failing."""
    fixture = purity.FIXTURES / "violator_toplevel_network.py"
    with pytest.raises(AssertionError, match="network imports present"):
        assert_reach_only_sanctioned_subprocess_readers(
            fixture,
            "fixtures.violator_toplevel_network",
            monkeypatch,
            sanctioned=frozenset({"hayes_verify.demo1a_git_reader"}),
        )


def test_no_demo1a_module_carries_a_phase_fifteen_signature_token() -> None:
    modules = sorted((REPO_ROOT / "src" / "hayes_verify").glob("demo1a_*.py"))
    assert modules, "the glob matched no demo1a module, so this sweep would pass vacuously"
    for path in modules:
        text = path.read_text(encoding="utf-8")
        for token in _PHASE_FIFTEEN_TOKENS:
            assert token not in text, (path.name, token)


def test_the_demo1a_modules_do_not_perturb_phase_fifteen_component_discovery() -> None:
    """A new module's own source text can silently reclassify a DEMO-0 component if it happens to
    name one of Phase 15's discovery signatures. Live discovery must still equal the committed
    authority record's inventory."""
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    live_by_item = {component["spec_item"]: component for component in live["components"]}
    recorded = json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))
    recorded_by_item = {
        component["spec_item"]: component for component in recorded["component_inventory"]
    }

    assert set(live_by_item) == set(recorded_by_item)
    for spec_item, recorded_component in recorded_by_item.items():
        live_component = live_by_item[spec_item]
        assert live_component["status"] == recorded_component["status"], (
            spec_item,
            live_component["status"],
            recorded_component["status"],
        )
        assert list(live_component["discovered_paths"]) == list(
            recorded_component["discovered_paths"]
        ), (spec_item, live_component["discovered_paths"])
