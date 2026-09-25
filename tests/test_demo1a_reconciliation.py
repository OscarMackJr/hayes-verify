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

**The first dated supersession.** The response the paragraph above promises is
`docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` (27-03, D27-11), which the moved-path test
below reads.
"""

from __future__ import annotations

import copy
import hashlib
import inspect
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
from jsonschema import Draft202012Validator
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers

from hayes_verify import demo0_component_discovery, demo1a_git_reader
from hayes_verify import demo1a_reconciliation as m
from hayes_verify.demo1a_adoption_manifest import git_blob_id

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
)

ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
MERGE_BASE_COMMIT: Final[str] = "c10105fd7f86c09882089fe1b98e28a910d6f544"
BRANCH_MEASUREMENT_COMMIT: Final[str] = "c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"
CHARTER_SOURCE_PATH: Final[str] = ".planning/v4.0-MILESTONE-START-RULINGS.md"

# D27-11, D27-17, 27-03: the dated supersession record and the last `.gitattributes` edit it must
# postdate. Read-only from here -- this file never writes either.
SUPERSESSION_RECORD_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_RECONCILIATION_SUPERSESSION.json"
)
LAST_GITATTRIBUTES_EDIT_COMMIT: Final[str] = "e492d4e979bd8262ee28e87f2cead69458b61e0a"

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


# DI-25-02, D27-12, 27-01. The same clean-filter pin `test_demo1a_demo0_byte_unchanged.py` uses,
# defined again in this file rather than imported from it: test files do not import each other's
# private helpers here.
_PINNED_CLEAN_FILTER: Final[tuple[str, str]] = ("-c", "core.autocrlf=true")


def _pinned_hash_objects(paths: list[str]) -> list[str]:
    """`git hash-object` over one or more paths with the clean filter pinned (DI-25-02, D27-12),
    read-only. One pinned call, split into lines, mirroring `_git_text`'s batch shape."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            *_PINNED_CLEAN_FILTER,
            "-C",
            str(REPO_ROOT),
            "hash-object",
            "--",
            *paths,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.splitlines()


def _hash_object_of_bytes(data: bytes, *, path: str, autocrlf: str) -> str:
    """`git hash-object --stdin` over in-memory bytes, with the clean filter pinned explicitly by
    the caller (never ambient) -- the RED control's own proof that the pin is load-bearing
    (T-27-02). Defined again in this file rather than imported from the DEMO-0 test file (design
    decision 3). Never passes `-w`: nothing is ever written into the object database.
    """
    if autocrlf not in ("true", "false"):
        raise ValueError(f"autocrlf must be 'true' or 'false', got {autocrlf!r}")
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-c",
            f"core.autocrlf={autocrlf}",
            "-C",
            str(REPO_ROOT),
            "hash-object",
            "--stdin",
            f"--path={path}",
        ],
        input=data,
        capture_output=True,
        check=True,
    )
    return completed.stdout.decode("utf-8").strip()


def _ls_tree_map(commit: str) -> dict[str, str]:
    blobs: dict[str, str] = {}
    for record in _git_bytes(["ls-tree", "-r", "-z", commit]).split(b"\x00"):
        if not record:
            continue
        meta, raw_path = record.split(b"\t", 1)
        _mode, _object_type, object_id = meta.decode("utf-8").split()
        blobs[raw_path.decode("utf-8")] = object_id
    return blobs


def _moved_tracked_paths(
    rows: list[dict], first_blobs: dict[str, str], second_blobs: dict[str, str]
) -> list[str]:
    """The sorted paths of `TRACKED*` rows whose blob differs between the two maps. Pure,
    in-memory -- no git call of its own (D27-11, T-27-17)."""
    return sorted(
        row["path"]
        for row in rows
        if row["presence_class"].startswith("TRACKED")
        and first_blobs.get(row["path"]) != second_blobs.get(row["path"])
    )


def _supersession() -> dict:
    """Reads the dated supersession record fresh, inside each test body rather than through a
    fixture, so an absent record is that test's own failure and not a setup error (D27-11)."""
    return json.loads(SUPERSESSION_RECORD_PATH.read_bytes().decode("utf-8"))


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
    latitude the ruling grants. Read through the pinned helper (DI-25-02, D27-12): the untracked
    Wave 2D rows this cross-check reads are exactly where the repository-local `core.autocrlf`
    drift was measured to move 24 of 48 rows off their recorded presence class."""
    untracked = [
        row for row in fresh_record["rows"] if row["presence_class"].startswith("UNTRACKED")
    ]
    assert len(untracked) == PRESENCE_COUNTS["UNTRACKED_SAME"] + PRESENCE_COUNTS["UNTRACKED_DIFF"]
    hashes = _pinned_hash_objects([row["path"] for row in untracked])
    assert len(hashes) == len(untracked)
    for row, working_blob in zip(untracked, hashes, strict=True):
        expected = "UNTRACKED_SAME" if working_blob.strip() == row["origin_blob"] else (
            "UNTRACKED_DIFF"
        )
        assert row["presence_class"] == expected, row["path"]


def test_the_pinned_hash_object_reads_a_crlf_twin_as_its_lf_blob() -> None:
    """T-27-02's RED control (DI-25-02, D27-12). Proves the pin is load-bearing for the
    reconciliation file's own `hash-object` read: a CRLF twin's bytes must read as its LF blob only
    when the clean filter is explicitly pinned `true`; pinned `false` must disagree. The Wave 2D
    file itself is never opened -- only its path is passed to `--path`, exercising `hash-object`'s
    own clean-filter decision rather than reading anything under a protected path (T-1-11).
    """
    path = "generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json"
    crlf_twin = b"alpha\r\nbeta\r\n"
    lf_blob = git_blob_id(b"alpha\nbeta\n")

    assert _hash_object_of_bytes(crlf_twin, path=path, autocrlf="true") == lf_blob
    assert _hash_object_of_bytes(crlf_twin, path=path, autocrlf="false") != lf_blob


def test_every_hash_object_read_in_this_file_pins_the_clean_filter() -> None:
    """T-27-03's RED control. A later edit reverting the untracked-row cross-check to the ambient
    `hash-object` read must fail this. The forbidden-digest leg keeps its original ambient read by
    design decision 3, and also gains the pinned digest, so its forbidden set only grows.
    """
    untracked_source = inspect.getsource(
        test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row
    )
    assert "_pinned_hash_objects(" in untracked_source

    forbidden_source = inspect.getsource(test_no_untracked_twin_content_or_digest_enters_the_record)
    assert "_pinned_hash_objects(" in forbidden_source
    assert '"hash-object"' in forbidden_source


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


def test_a_byte_copy_planted_at_an_absent_population_path_moves_its_presence_class(
    tmp_path, fresh_record
) -> None:
    """T-20-38 gap closure (D20-19): the control that covers the destination the widened adoption
    scan deliberately cannot reach (population paths are exempt, D20-08/D20-18). A byte copy
    landing at an `ABSENT` population path is not caught by the adoption scan, but it does move
    that path's derived presence class from `ABSENT` to `UNTRACKED_SAME` -- which turns
    `::test_the_presence_class_counts_are_the_pinned_measurement` red against the pinned
    219/19/3/38/10. That count-pin, not the adoption scan, is this case's detection path."""
    absent_row = next(
        row for row in fresh_record["rows"] if row["presence_class"] == "ABSENT"
    )
    origin_bytes = demo1a_git_reader.read_blob_bytes(
        absent_row["origin_blob"], repository_root=REPO_ROOT
    )
    assert b"\r\n" not in origin_bytes, "the chosen row's origin blob must be LF-only here"

    def read_blob(blob: str) -> bytes:
        return demo1a_git_reader.read_blob_bytes(blob, repository_root=REPO_ROOT)

    branch_blobs = demo1a_git_reader.walk_blobs(
        BRANCH_MEASUREMENT_COMMIT, repository_root=REPO_ROOT
    )
    target = tmp_path / absent_row["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(origin_bytes)

    result = m.derive_presence_class(
        absent_row["path"],
        absent_row["origin_blob"],
        branch_blobs=branch_blobs,
        workspace_root=tmp_path,
        read_blob=read_blob,
    )
    assert result == {"presence_class": "UNTRACKED_SAME", "branch_blob": None}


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
            forbidden.add(_pinned_hash_objects([row["path"]])[0])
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


# ---------------------------------------------------------------------------------------------
# A malformed `prefix_suffix` group rule is refused, not a silent no-op (U-03, review WR-06,
# T-20-136, T-20-137)
# ---------------------------------------------------------------------------------------------


def _prefix_suffix_rules(suffix: str | None) -> dict:
    return {
        "schema_version": "1.0.0",
        "default_group": "other",
        "rules": [
            {
                "group": "evaluator-registry-or-family",
                "match": "prefix_suffix",
                "value": "registry/",
                "suffix": suffix,
            },
        ],
    }


@pytest.mark.parametrize("suffix", [None, ""], ids=["none", "empty-string"])
def test_a_prefix_suffix_group_rule_without_a_suffix_is_refused(suffix: str | None) -> None:
    rules = _prefix_suffix_rules(suffix)
    with pytest.raises(m.ReconciliationRefusedError, match="GROUP_RULE_SUFFIX_MISSING"):
        m.derive_group("registry/dependency_supply_chain_rules.json", rules)


def test_the_group_derivation_is_unchanged_for_every_well_formed_rule(population) -> None:
    """The regression leg: refusing a malformed rule must not change the group any well-formed
    rule assigns. `derive_group` over every one of the 289 population paths, using the committed
    rules, must reproduce the record's own pinned `group_counts` exactly."""
    rules = m.load_group_rules(m.GROUP_RULES_PATH)
    counts: dict[str, int] = {}
    for entry in population:
        group = m.derive_group(entry["path"], rules)
        counts[group] = counts.get(group, 0) + 1
    assert counts == GROUP_COUNTS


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
# An unreadable or unparseable origin blob is refused rather than read as no authority
# (U-02, review WR-03, T-20-134, T-20-135)
# ---------------------------------------------------------------------------------------------

# A real `registry/*.json` population path whose committed row reads
# `authority_basis: CANDIDATE_OR_DRAFT_REGISTRY` (measured 2026-09-16). Its own origin blob is
# never actually read by these tests -- every `read_blob` below is injected -- so the literal
# blob id does not need to resolve to anything.
_UNREADABLE_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_10.json"
_UNREADABLE_REGISTRY_BLOB: Final[str] = "7dc8bc2493a46ad0f986c65cabc4576942632b65"


def _raise_unicode_decode_error(_blob: str) -> bytes:
    raise UnicodeDecodeError("utf-8-sig", b"\xff\xfe", 0, 1, "invalid start byte")


def _raise_os_error(_blob: str) -> bytes:
    raise OSError("the blob object could not be read")


def _return_unparseable_json(_blob: str) -> bytes:
    return b"{not valid json"


@pytest.mark.parametrize(
    "read_blob",
    [_raise_unicode_decode_error, _raise_os_error, _return_unparseable_json],
    ids=["unicode-decode-error", "os-error", "invalid-json-bytes"],
)
def test_an_unreadable_origin_blob_is_refused_rather_than_read_as_no_authority(read_blob) -> None:
    assert m._needs_origin_record(_UNREADABLE_REGISTRY_PATH) is True
    with pytest.raises(m.ReconciliationRefusedError, match="ORIGIN_RECORD_UNREADABLE"):
        m._origin_record(_UNREADABLE_REGISTRY_PATH, _UNREADABLE_REGISTRY_BLOB, read_blob=read_blob)


def test_an_origin_blob_that_is_not_a_json_object_is_refused() -> None:
    def read_blob(_blob: str) -> bytes:
        return b"[1, 2, 3]"

    with pytest.raises(m.ReconciliationRefusedError, match="ORIGIN_RECORD_NOT_AN_OBJECT"):
        m._origin_record(_UNREADABLE_REGISTRY_PATH, _UNREADABLE_REGISTRY_BLOB, read_blob=read_blob)


def test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read() -> None:
    """The refusal must not widen which blobs the builder reads (T-20-135): a path
    `_needs_origin_record` rejects returns `None` without ever calling `read_blob`."""
    calls: list[str] = []

    def read_blob(blob: str) -> bytes:
        calls.append(blob)
        raise AssertionError("read_blob must never be called for a path outside the gate")

    path = "scripts/anything_not_authority_shaped.py"
    assert m._needs_origin_record(path) is False
    result = m._origin_record(path, "a" * 40, read_blob=read_blob)
    assert result is None
    assert calls == []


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
    # Selected by state, never by position: the planted value has to be a genuine change, and
    # which row sorts first is an accident of the judged set that every later wave can move.
    judged = next(
        row
        for row in record["rows"]
        if row["outcome"] is not None and row["outcome"]["final_state"] != "reference-only"
    )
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
    dated supersession, not a new pin.

    Two legs, since 27-03 (D27-11, R26-03). (a) The original measurement still holds: every
    tracked row's blob at `BRANCH_MEASUREMENT_COMMIT` still equals the committed `branch_blob`.
    (b) `HEAD` is checked against the dated supersession record's own `blob_at_superseding` for
    each path, read from `docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json` -- never against a
    silent re-pin of these literals. A later movement, after the supersession was taken, still
    fails leg (b), because the supersession record's own `blob_at_superseding` would then disagree
    with a fresh `HEAD` read."""
    superseded_blobs = _ls_tree_map(BRANCH_MEASUREMENT_COMMIT)
    head_blobs = _ls_tree_map("HEAD")
    superseding_by_path = {
        row["path"]: row["blob_at_superseding"] for row in _supersession()["rows"]
    }
    for row in fresh_record["rows"]:
        if not row["presence_class"].startswith("TRACKED"):
            continue
        assert superseded_blobs.get(row["path"]) == row["branch_blob"], row["path"]
        assert head_blobs.get(row["path"]) == superseding_by_path.get(row["path"]), row["path"]


# ---------------------------------------------------------------------------------------------
# The dated supersession record (D27-11, D27-17, R26-03, T-27-14..T-27-18, 27-03)
# ---------------------------------------------------------------------------------------------


def test_the_supersession_record_is_dated_and_names_its_cause() -> None:
    record = _supersession()
    measured_on = record["measured_on"]
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", measured_on), measured_on
    assert record["superseded_measurement_commit"] == BRANCH_MEASUREMENT_COMMIT
    superseding = record["superseding_measurement_commit"]
    assert re.fullmatch(r"[0-9a-f]{40}", superseding), superseding
    cause = record["cause"]
    for token in ("26-05", "T-26-52", "DI-26-04", "R26-03", ".gitattributes"):
        assert token in cause, token


def test_the_supersession_measurement_postdates_the_last_gitattributes_edit() -> None:
    """D27-17: the supersession measurement is taken after the last `.gitattributes` edit in the
    phase, and that edit is `e492d4e979` (26-06) -- Phase 27 makes no `.gitattributes` edit of its
    own."""
    record = _supersession()
    superseding = record["superseding_measurement_commit"]
    for ancestor, descendant in (
        (LAST_GITATTRIBUTES_EDIT_COMMIT, superseding),
        (BRANCH_MEASUREMENT_COMMIT, superseding),
        (superseding, "HEAD"),
    ):
        subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-C",
                str(REPO_ROOT),
                "merge-base",
                "--is-ancestor",
                ancestor,
                descendant,
            ],
            capture_output=True,
            check=True,
        )
    assert _git_text(["log", "-1", "--format=%H", "--", ".gitattributes"]) == (
        LAST_GITATTRIBUTES_EDIT_COMMIT
    )


def test_the_supersession_record_is_a_fresh_measurement_of_the_population(fresh_record) -> None:
    record = _supersession()
    superseding = record["superseding_measurement_commit"]
    assert [row["path"] for row in record["rows"]] == [
        row["path"] for row in fresh_record["rows"]
    ]
    for fresh_row, record_row in zip(fresh_record["rows"], record["rows"], strict=True):
        assert record_row["presence_class"] == fresh_row["presence_class"], fresh_row["path"]
    assert record["presence_class_counts"] == PRESENCE_COUNTS

    superseded_blobs = _ls_tree_map(BRANCH_MEASUREMENT_COMMIT)
    superseding_blobs = _ls_tree_map(superseding)
    for row in record["rows"]:
        if row["presence_class"].startswith("TRACKED"):
            assert row["blob_at_superseded"] == superseded_blobs.get(row["path"]), row["path"]
            assert row["blob_at_superseding"] == superseding_blobs.get(row["path"]), row["path"]
        else:
            assert row["blob_at_superseded"] is None, row["path"]
            assert row["blob_at_superseding"] is None, row["path"]


def test_the_supersession_names_exactly_the_moved_paths(fresh_record) -> None:
    record = _supersession()
    superseding = record["superseding_measurement_commit"]
    superseded_blobs = _ls_tree_map(BRANCH_MEASUREMENT_COMMIT)
    superseding_blobs = _ls_tree_map(superseding)
    expected = _moved_tracked_paths(fresh_record["rows"], superseded_blobs, superseding_blobs)
    assert record["moved_paths"] == expected == [".gitattributes"]


def test_the_moved_path_check_fires_on_a_planted_move() -> None:
    """Pure, in-memory (T-27-17's negative control): a planted differing blob for one tracked row
    is reported, identical maps report nothing, and an untracked row's own difference is ignored
    entirely."""
    rows = [
        {"path": "a", "presence_class": "TRACKED_SAME"},
        {"path": "b", "presence_class": "TRACKED_DIFF"},
        {"path": "c", "presence_class": "UNTRACKED_SAME"},
    ]
    identical = {"a": "1" * 40, "b": "2" * 40, "c": "3" * 40}
    planted = {"a": "1" * 40, "b": "9" * 40, "c": "4" * 40}
    assert _moved_tracked_paths(rows, identical, identical) == []
    assert _moved_tracked_paths(rows, identical, planted) == ["b"]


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


# =============================================================================================
# Plan 20-02 Task 1: consistency refusals, citation resolution, the authority-blocked function
# and the ruling-claim guard (D20-04, D20-05, D20-07, D20-11, T-20-14, T-20-17..T-20-19).
#
# Pre-registered by the planner on 2026-09-15 from the origin blobs, parsed with `ast`, and not
# re-derived here: the first path below carries a first-party import, the second calls
# `subprocess`, and the third carries neither.
# =============================================================================================

FIRST_PARTY_REUSE_PATH: Final[str] = "tests/test_aa4_live_evaluator.py"
SUBPROCESS_REUSE_PATH: Final[str] = "src/hayes_verify/onboarding_checkout.py"
NEITHER_IMPORT_PATH: Final[str] = "src/hayes_verify/evaluator_registry.py"

RUNTIME_BINDING_CONTRACT_PATH: Final[str] = (
    "contracts/authorities/aa4/"
    "ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json"
)
ISSUED_002_PATH: Final[str] = (
    "contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json"
)
V1_10_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_10.json"

# Measured 2026-09-15 from the committed record: the rows whose own JSON carries status text.
ROWS_WITH_ORIGIN_STATUS_FIELDS: Final[int] = 42
PINNED_ORIGIN_STATUS_FIELDS: Final[dict] = {
    ISSUED_002_PATH: {"status": "ISSUED_ACTIVE_NOT_CONSUMED"},
    V1_10_REGISTRY_PATH: {"status": "DRAFT", "registry_state": "CANDIDATE_FROZEN"},
    RUNTIME_BINDING_CONTRACT_PATH: {"status": "PUBLISHED"},
}

# One phrase per entry of `m.RULING_CLAIM_PATTERNS`, in the tuple's own order. Measured
# 2026-09-16 with the bound interpreter: six patterns, and each phrase below matches exactly the
# pattern it sits beside. The first four are as plan 20-02 wrote them; `ratified` and `reviewed
# and approved` were added by plan 20-11 Task 1, which found the corpus exercising four of the six
# patterns while the register row claimed all of them. `::test_every_ruling_claim_pattern_has_a_
# phrase_in_the_non_vacuity_corpus` is what keeps the two tuples the same length from here on.
RULING_CLAIM_PHRASES: Final[tuple[str, ...]] = (
    "approved by the developer",
    "the developer reviewed this",
    "ruled acceptable",
    "signed-off",
    "ratified",
    "reviewed and approved",
)


@pytest.fixture(scope="module")
def blob_maps() -> dict:
    """The two pinned commits' blob maps, walked once for the whole module."""
    return m.pinned_blob_maps(repository_root=REPO_ROOT)


def _origin_blob(record: dict, path: str) -> str:
    return next(row for row in record["rows"] if row["path"] == path)["origin_blob"]


def _reuse_judgement(path: str, blob: str, *, depends: bool = False) -> dict:
    """A schema-valid `reuse` judgement for one path, used only to drive the derivations and the
    refusals -- never to state anything about the artifact."""
    return {
        "path": path,
        "technical_state": "reuse",
        "rationale": "A rationale long enough to satisfy the schema's forty-character floor.",
        "charter_clause": "deterministic-collectors-and-evaluators",
        "charter_relation": "serves",
        "depends_on_unheld_authority": depends,
        "authority_dependency_reason": (
            "The judged use needs an authority this branch does not hold." if depends else None
        ),
        "citations": [
            {
                "role": "classified-artifact",
                "commit": ORIGIN_MAIN_COMMIT,
                "path": path,
                "blob": blob,
            }
        ],
    }


def _slice_dir(tmp_path: Path, name: str, judgements: list[dict]) -> Path:
    """A judgements directory under `tmp_path` holding exactly one slice, so the output of a
    later write in the same `tmp_path` can never be read back as a judgement."""
    directory = tmp_path / "slices"
    directory.mkdir(exist_ok=True)
    _write_slice(directory, name, judgements)
    return directory


# ---------------------------------------------------------------------------------------------
# Mechanical import facts and the consistency refusals (D20-04, D20-11, T-20-17)
# ---------------------------------------------------------------------------------------------


def test_import_facts_read_absolute_relative_and_function_local_imports() -> None:
    for source in (
        b"from hayes_verify.x import y\n",
        b"import hayes_verify\n",
        b"from . import z\n",
    ):
        assert m.python_import_facts(source) == {"first_party": True, "subprocess": False}, source

    nested = b"def go():\n    import subprocess\n    return subprocess\n"
    assert m.python_import_facts(nested) == {"first_party": False, "subprocess": True}
    assert m.python_import_facts(b"from subprocess import run\n") == {
        "first_party": False,
        "subprocess": True,
    }
    assert m.python_import_facts(b"import json\n") == {
        "first_party": False,
        "subprocess": False,
    }
    with pytest.raises(m.ReconciliationRefusedError, match="ORIGIN_PYTHON_UNPARSEABLE"):
        m.python_import_facts(b"def (:\n")


def test_reuse_is_refused_for_code_with_a_first_party_import(fresh_record, tmp_path) -> None:
    """D20-11: an adopted copy lands at a new `demo1a_` path, so a first-party import must be
    rewritten -- and D20-04 counts an import rewrite as an edit, which rules out `reuse`."""
    blob = _origin_blob(fresh_record, FIRST_PARTY_REUSE_PATH)
    directory = _slice_dir(
        tmp_path, "first-party", [_reuse_judgement(FIRST_PARTY_REUSE_PATH, blob)]
    )
    with pytest.raises(m.ReconciliationRefusedError) as excinfo:
        m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    assert "REUSE_REQUIRES_IMPORT_REWRITE" in str(excinfo.value)
    assert FIRST_PARTY_REUSE_PATH in str(excinfo.value)


def test_reuse_is_refused_for_code_that_imports_subprocess(fresh_record, tmp_path) -> None:
    """D20-04's own example: removing a `subprocess` call is scoping work, which is `adapt`."""
    blob = _origin_blob(fresh_record, SUBPROCESS_REUSE_PATH)
    directory = _slice_dir(
        tmp_path, "subprocess", [_reuse_judgement(SUBPROCESS_REUSE_PATH, blob)]
    )
    with pytest.raises(m.ReconciliationRefusedError) as excinfo:
        m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    assert "REUSE_WITH_SUBPROCESS_IMPORT" in str(excinfo.value)
    assert SUBPROCESS_REUSE_PATH in str(excinfo.value)


def test_reuse_stays_available_for_code_with_neither_import(fresh_record, tmp_path) -> None:
    """The non-vacuity leg: the refusals above must not be refusing every `reuse` judgement."""
    blob = _origin_blob(fresh_record, NEITHER_IMPORT_PATH)
    directory = _slice_dir(tmp_path, "neither", [_reuse_judgement(NEITHER_IMPORT_PATH, blob)])
    record = m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    row = next(r for r in record["rows"] if r["path"] == NEITHER_IMPORT_PATH)
    assert row["authority_basis"] == m.NONE_BY_RULE
    assert row["outcome"] == {
        "authority_blocked": False,
        "final_state": "reuse",
        "precedence_arm": "TECHNICAL_STATE_STANDS",
    }


# ---------------------------------------------------------------------------------------------
# Citation resolution (D20-07, T-20-18)
# ---------------------------------------------------------------------------------------------


def test_every_citation_resolves_to_its_recorded_blob(committed_record, blob_maps) -> None:
    """IN-01: `citation_resolution_problems` resolves the **judgement** citations -- every row's
    own `citations` list, checked against the two pinned commits' blob maps. It is not the whole of
    this record's citation surface. Six further citations live elsewhere in the record, resolved by
    six other named tests, not by this one:

    - `::test_every_charter_clause_quote_appears_verbatim_in_the_charter`
      (the charter-clause citations)
    - `tests/test_demo1a_capability_figures.py`
      `::test_the_onboarding_figures_are_read_from_the_pinned_origin_blob` and
      `::test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative`
      (the two `capability_figures.onboarding_figures` citations)
    - `tests/test_demo1a_capability_figures.py`
      `::test_the_demo0_figures_are_read_from_the_committed_summary`
      (`capability_figures.demo0_figures.citation`)
    - `tests/test_demo1a_demo0_byte_unchanged.py`
      `::test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record` and
      `::test_the_scope_limitation_names_origin_main_counterparts_for_both_components`
      (`demo0_scope_limitation.authority_record_citation` and the two
      `demo0_scope_limitation.origin_main_counterparts[].citation` entries)

    The narrowing is in this docstring; the coverage was already there, under six
    differently-named tests."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert m.citation_resolution_problems(committed_record, blob_maps=blob_maps) == []


def test_a_citation_with_a_wrong_blob_is_refused(fresh_record, population, tmp_path) -> None:
    judgement = _reuse_judgement(
        FIRST_PARTY_REUSE_PATH, _origin_blob(fresh_record, FIRST_PARTY_REUSE_PATH)
    )
    # `adapt`, so the first-party import refusal above cannot be what makes this one refuse.
    judgement["technical_state"] = "adapt"
    judgement["citations"].append(
        {
            "role": "origin-dependency",
            "commit": ORIGIN_MAIN_COMMIT,
            "path": NEITHER_IMPORT_PATH,
            "blob": "0" * 40,
        }
    )
    directory = _slice_dir(tmp_path, "wrong-blob", [judgement])
    record = m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    output = tmp_path / "refused.json"
    with pytest.raises(m.ReconciliationInvalidError, match="CITATION_BLOB_MISMATCH"):
        m.write_record(
            record, output_path=output, population=population, repository_root=REPO_ROOT
        )
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


def test_every_judgement_cites_its_own_origin_blob(committed_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    judged = [row for row in committed_record["rows"] if row["judgement"] is not None]
    assert judged, "no judged row, so this sweep would pass vacuously"
    for row in judged:
        expected = {
            "role": "classified-artifact",
            "commit": ORIGIN_MAIN_COMMIT,
            "path": row["path"],
            "blob": row["origin_blob"],
        }
        assert expected in row["judgement"]["citations"], row["path"]


# ---------------------------------------------------------------------------------------------
# The authority override (D20-05, T-20-14)
# ---------------------------------------------------------------------------------------------


def test_the_authority_blocked_function_reads_both_inputs() -> None:
    no_dependency = {"depends_on_unheld_authority": False}
    dependency = {"depends_on_unheld_authority": True}
    assert m.derive_authority_blocked("ORIGIN_MAIN_AUTHORITY_RECORD", no_dependency) is True
    assert m.derive_authority_blocked(m.NONE_BY_RULE, dependency) is True
    assert m.derive_authority_blocked(m.NONE_BY_RULE, no_dependency) is False


def test_the_authority_override_outranks_reuse_and_adapt() -> None:
    for state in ("reuse", "adapt"):
        assert m.derive_final_state(state, True) == {
            "final_state": m.BLOCKED_PENDING_AUTHORITY,
            "precedence_arm": "AUTHORITY_OVERRIDE",
        }, state
        assert m.derive_final_state(state, False) == {
            "final_state": state,
            "precedence_arm": "TECHNICAL_STATE_STANDS",
        }, state


def test_blocked_authority_never_hides_reference_only_or_not_relevant() -> None:
    """A blocked authority record can still be cited as a design reference (D20-05)."""
    for state in ("reference-only", "not-relevant"):
        for blocked in (True, False):
            assert m.derive_final_state(state, blocked) == {
                "final_state": state,
                "precedence_arm": "TECHNICAL_STATE_STANDS",
            }, (state, blocked)


def test_every_origin_main_authority_record_is_blocked_whatever_its_status_text(
    fresh_record, tmp_path
) -> None:
    """The live case D20-05 settles: this contract reads `PUBLISHED` on origin/main, which is not
    authority this branch holds. A `reuse` judgement of it still computes blocked."""
    row = next(r for r in fresh_record["rows"] if r["path"] == RUNTIME_BINDING_CONTRACT_PATH)
    assert row["origin_status_fields"] == {"status": "PUBLISHED"}
    directory = _slice_dir(
        tmp_path,
        "published-contract",
        [_reuse_judgement(RUNTIME_BINDING_CONTRACT_PATH, row["origin_blob"])],
    )
    record = m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    judged = next(r for r in record["rows"] if r["path"] == RUNTIME_BINDING_CONTRACT_PATH)
    assert judged["authority_basis"] == "ORIGIN_MAIN_AUTHORITY_RECORD"
    assert judged["origin_status_authority"] == "NON_AUTHORITATIVE"
    assert judged["outcome"] == {
        "authority_blocked": True,
        "final_state": m.BLOCKED_PENDING_AUTHORITY,
        "precedence_arm": "AUTHORITY_OVERRIDE",
    }


def test_a_judged_dependency_on_unheld_authority_blocks_reuse(fresh_record, tmp_path) -> None:
    """The second authority input, on a path whose own basis is `NONE_BY_RULE` -- so only the
    judgement's declared dependency can be what blocks it."""
    blob = _origin_blob(fresh_record, NEITHER_IMPORT_PATH)
    directory = _slice_dir(
        tmp_path, "declared-dependency", [_reuse_judgement(NEITHER_IMPORT_PATH, blob, depends=True)]
    )
    record = m.build_record(repository_root=REPO_ROOT, judgements_dir=directory)
    row = next(r for r in record["rows"] if r["path"] == NEITHER_IMPORT_PATH)
    assert row["authority_basis"] == m.NONE_BY_RULE
    assert row["outcome"] == {
        "authority_blocked": True,
        "final_state": m.BLOCKED_PENDING_AUTHORITY,
        "precedence_arm": "AUTHORITY_OVERRIDE",
    }


def test_origin_status_text_is_recorded_verbatim_and_labelled_non_authoritative(
    fresh_record,
) -> None:
    """T-20-14: an artifact's self-described status is recorded as the artifact's own text and
    never read as authority this branch holds."""
    carrying = [row for row in fresh_record["rows"] if row["origin_status_fields"]]
    assert len(carrying) == ROWS_WITH_ORIGIN_STATUS_FIELDS
    for row in carrying:
        assert row["origin_status_authority"] == "NON_AUTHORITATIVE", row["path"]
        assert row["authority_basis"] != m.NONE_BY_RULE, row["path"]
    by_path = {row["path"]: row["origin_status_fields"] for row in carrying}
    for path, expected in PINNED_ORIGIN_STATUS_FIELDS.items():
        assert by_path[path] == expected, path


# ---------------------------------------------------------------------------------------------
# No agent-authored text may claim a developer ruling (CLAUDE.md, T-20-19)
# ---------------------------------------------------------------------------------------------


def test_no_judgement_text_claims_a_developer_ruling(fresh_record, committed_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert m.ruling_claim_hits(fresh_record) == []
    assert m.ruling_claim_hits(committed_record) == []


@pytest.mark.parametrize("phrase", RULING_CLAIM_PHRASES)
@pytest.mark.parametrize("field", ["rationale", "authority_dependency_reason"])
def test_the_ruling_claim_sweep_fires_on_an_injected_claim(
    fresh_record, phrase: str, field: str
) -> None:
    """The non-vacuity leg. A sweep never observed firing proves nothing about a clean result."""
    record = copy.deepcopy(fresh_record)
    row = next(r for r in record["rows"] if r["judgement"] is not None)
    row["judgement"][field] = f"Prefix text. {phrase}. Suffix text."
    hits = m.ruling_claim_hits(record)
    assert hits, (phrase, field)
    assert all(hit.startswith(f"{row['path']}: {field}: ") for hit in hits), hits


def test_the_writer_refuses_a_record_carrying_a_ruling_claim(
    fresh_record, population, tmp_path
) -> None:
    record = copy.deepcopy(fresh_record)
    row = next(r for r in record["rows"] if r["judgement"] is not None)
    row["judgement"]["rationale"] += " This was approved by the developer."
    output = tmp_path / "refused.json"
    with pytest.raises(m.ReconciliationInvalidError, match="RULING_CLAIM_IN_RECORD"):
        m.write_record(
            record, output_path=output, population=population, repository_root=REPO_ROOT
        )
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


# ---------------------------------------------------------------------------------------------
# Plan 20-11 (T-20-19, CR-02): the sweep reaches every place an agent authors free text.
#
# `ruling_claim_hits` swept `RULING_CLAIM_FIELDS` over `record["rows"]` and nothing else, while
# the T-20-19 register row's Component read "Agent-authored text". The three authored narrative
# statements -- the prose rendered verbatim into sections 3, 4 and 5 of the markdown a Phase 21
# contracts review actually reads -- were swept by nothing at all. The record's own
# `judgement_review_state` is AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER, so a ruling claim in that
# prose would contradict the record's own pin with nothing standing in its way.
#
# These legs observe the widened sweep firing at each of the three new locations -- a clean
# result from a sweep nobody has seen fire is worth nothing, which is the defect class this
# phase's own audit was about -- and pin the sweep surface by `==` rather than by containment, so
# a location cannot drop back out of it silently.
# ---------------------------------------------------------------------------------------------

# Spelled out literally rather than imported from the module under test: an independent copy is
# what makes the `==` in `::test_the_sweep_locations_are_the_five_declared_places_text_is_authored`
# a pin rather than a tautology.
NARRATIVE_SWEEP_LOCATIONS: Final[tuple[tuple[str, str], ...]] = (
    ("read_only_proof", "statement"),
    ("capability_figures", "statement"),
    ("demo0_scope_limitation", "statement"),
)


def test_every_ruling_claim_pattern_has_a_phrase_in_the_non_vacuity_corpus() -> None:
    """The non-vacuity legs are only as wide as their corpus.

    Plan 20-11 found `RULING_CLAIM_PHRASES` carrying four phrases against six patterns, so
    `\\bratified\\b` and `\\breviewed and (approved|accepted)\\b` had never been observed firing
    anywhere while the T-20-19 row was read as covering all six. This ties the corpus to the
    tuple: a pattern added to the module with no phrase to exercise it fails here rather than
    quietly widening the claim without widening the evidence.
    """
    assert len(RULING_CLAIM_PHRASES) == len(m.RULING_CLAIM_PATTERNS)
    for pattern in m.RULING_CLAIM_PATTERNS:
        exercised = [p for p in RULING_CLAIM_PHRASES if re.search(pattern, p, re.IGNORECASE)]
        assert exercised, pattern
    for phrase in RULING_CLAIM_PHRASES:
        matched = [p for p in m.RULING_CLAIM_PATTERNS if re.search(p, phrase, re.IGNORECASE)]
        assert matched, phrase


@pytest.mark.parametrize("phrase", RULING_CLAIM_PHRASES)
@pytest.mark.parametrize(("block", "field"), NARRATIVE_SWEEP_LOCATIONS)
def test_the_ruling_claim_sweep_fires_on_a_claim_in_a_narrative_statement(
    fresh_record, phrase: str, block: str, field: str
) -> None:
    """The non-vacuity leg for the three narrative locations: every pattern, every location."""
    record = copy.deepcopy(fresh_record)
    record[block][field] = f"{record[block][field]} Prefix text. {phrase}. Suffix text."
    hits = m.ruling_claim_hits(record)
    assert hits, (block, field, phrase)
    assert all(hit.startswith(f"{block}: {field}: ") for hit in hits), hits


def test_the_ruling_claim_sweep_still_reaches_every_judgement_field(fresh_record) -> None:
    """The regression leg. The widening is additive: it may not be delivered by moving the sweep
    off the rows, and a clean record must still come back clean."""
    for field in m.RULING_CLAIM_FIELDS:
        record = copy.deepcopy(fresh_record)
        row = next(r for r in record["rows"] if r["judgement"] is not None)
        row["judgement"][field] = "Prefix text. approved by the developer. Suffix text."
        hits = m.ruling_claim_hits(record)
        assert hits, field
        assert all(hit.startswith(f"{row['path']}: {field}: ") for hit in hits), hits
    assert m.ruling_claim_hits(fresh_record) == []


def test_the_sweep_locations_are_the_five_declared_places_text_is_authored() -> None:
    """Equality, not containment. A location silently dropped from either tuple is exactly how
    this widening would rot back to the two-field sweep it replaced."""
    assert m.RULING_CLAIM_FIELDS == ("rationale", "authority_dependency_reason")
    assert m.NARRATIVE_STATEMENT_LOCATIONS == NARRATIVE_SWEEP_LOCATIONS
    assert len(m.RULING_CLAIM_FIELDS) + len(m.NARRATIVE_STATEMENT_LOCATIONS) == 5


def test_the_writer_refuses_a_record_carrying_a_ruling_claim_in_a_narrative_statement(
    fresh_record, population, tmp_path
) -> None:
    """The refusal at the writer, on the narrative surface: `_check_record` reuses the sweep, so
    the writer's refusal is only as wide as the sweep is."""
    record = copy.deepcopy(fresh_record)
    record["capability_figures"]["statement"] += " This was approved by the developer."
    output = tmp_path / "refused-narrative.json"
    with pytest.raises(m.ReconciliationInvalidError, match="RULING_CLAIM_IN_RECORD"):
        m.write_record(
            record, output_path=output, population=population, repository_root=REPO_ROOT
        )
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


def test_every_narrative_statement_carries_the_agent_authorship_disclaimer(
    fresh_record, committed_record
) -> None:
    """All three statements say in their own words that they are agent-authored and that no
    developer review has taken place. Requiring it in shipped code is the point: authored prose
    that stops disclosing its own authorship reads to a reader exactly like reviewed prose."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert m.narrative_disclaimer_problems(fresh_record) == []
    assert m.narrative_disclaimer_problems(committed_record) == []


@pytest.mark.parametrize("block", [block for block, _ in NARRATIVE_SWEEP_LOCATIONS])
def test_the_disclaimer_requirement_fires_on_a_statement_that_drops_the_phrase(
    fresh_record, block: str
) -> None:
    """The non-vacuity leg for the disclaimer requirement. All three statements carry the phrase
    today, so the requirement lands green on contact and would prove nothing unobserved."""
    record = copy.deepcopy(fresh_record)
    statement = record[block]["statement"]
    assert m.NARRATIVE_DISCLAIMER_PHRASE in statement.lower(), block
    record[block]["statement"] = re.sub(
        re.escape(m.NARRATIVE_DISCLAIMER_PHRASE),
        "no such disclosure",
        statement,
        flags=re.IGNORECASE,
    )
    assert m.narrative_disclaimer_problems(record) == [
        f"{m.NARRATIVE_DISCLAIMER_MISSING}: {block}"
    ]


# =============================================================================================
# Plan 20-06 Task 2: named-group rationales are individual (D20-07, T-20-59).
#
# The schema can require a rationale to be present and at least forty characters. It cannot
# require the rationale to be *about* the blob it judges, and no test can: "usable against the
# charter" is a judgement (D20-07). What a test can add, for RECON-01's five named groups, are
# the two mechanical properties boilerplate fails -- no two rows share a rationale, and each
# clears eighty characters. Rows outside NAMED_GROUPS are deliberately not inspected, because
# J8 lets a bulk group share a group-level template with the row's own path substituted.
# =============================================================================================

NAMED_GROUP_RATIONALE_FLOOR: Final[int] = 80


def named_group_rationale_problems(record: dict) -> list[str]:
    """Every named-group rationale shared with another row, or shorter than the floor.

    Returns `DUPLICATE_RATIONALE: <paths>` naming every path that shares one rationale, and
    `RATIONALE_TOO_SHORT: <path>`, sorted. Only rows whose group is one of `m.NAMED_GROUPS` and
    that carry a judgement are inspected: J8 lets a bulk group share a group-level template with
    the row's own path substituted, so reaching those rows would forbid what the plan permits.

    Test-local by design. This is a property of how the judgements were authored, not of the
    builder, so it belongs beside the pins rather than in the shipped module.
    """
    paths_by_rationale: dict[str, list[str]] = {}
    problems: list[str] = []
    for row in record.get("rows", []):
        if row.get("group") not in m.NAMED_GROUPS:
            continue
        judgement = row.get("judgement")
        if not isinstance(judgement, dict):
            continue
        rationale = judgement["rationale"]
        paths_by_rationale.setdefault(rationale, []).append(row["path"])
        if len(rationale) < NAMED_GROUP_RATIONALE_FLOOR:
            problems.append(f"RATIONALE_TOO_SHORT: {row['path']}")
    for shared in paths_by_rationale.values():
        if len(shared) > 1:
            problems.append("DUPLICATE_RATIONALE: " + ", ".join(sorted(shared)))
    return sorted(problems)


def _judged_named_group_rows(record: dict, count: int) -> list[dict]:
    """The first `count` judged rows whose group is one of RECON-01's five named groups."""
    rows = [
        row
        for row in record["rows"]
        if row["group"] in m.NAMED_GROUPS and row["judgement"] is not None
    ]
    assert len(rows) >= count, (len(rows), count)
    return rows[:count]


def test_every_named_group_rationale_is_individual(committed_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert named_group_rationale_problems(committed_record) == []


def test_the_named_group_rationale_check_fires_on_a_duplicate(fresh_record) -> None:
    """The non-vacuity leg: the check is observed firing on a planted duplicate."""
    record = copy.deepcopy(fresh_record)
    first, second = _judged_named_group_rows(record, 2)
    second["judgement"]["rationale"] = first["judgement"]["rationale"]
    problems = named_group_rationale_problems(record)
    assert problems, problems
    assert any(
        problem.startswith("DUPLICATE_RATIONALE: ")
        and first["path"] in problem
        and second["path"] in problem
        for problem in problems
    ), problems


def test_the_named_group_rationale_check_fires_on_a_short_rationale(fresh_record) -> None:
    """The second non-vacuity leg: one character under the floor is enough to fire."""
    record = copy.deepcopy(fresh_record)
    (row,) = _judged_named_group_rows(record, 1)
    row["judgement"]["rationale"] = "x" * (NAMED_GROUP_RATIONALE_FLOOR - 1)
    problems = named_group_rationale_problems(record)
    assert problems == [f"RATIONALE_TOO_SHORT: {row['path']}"], problems


def test_bulk_group_rationales_are_not_inspected(fresh_record) -> None:
    """A shared bulk-group template is J8-sanctioned, so the check must not reach those rows."""
    record = copy.deepcopy(fresh_record)
    template = _judged_named_group_rows(record, 1)[0]["judgement"]
    bulk = [row for row in record["rows"] if row["group"] not in m.NAMED_GROUPS][:2]
    assert len(bulk) == 2, len(bulk)
    for row in bulk:
        row["judgement"] = copy.deepcopy(template)
        row["judgement"]["path"] = row["path"]
        row["judgement"]["rationale"] = "one shared bulk template"
    assert named_group_rationale_problems(record) == []


# =============================================================================================
# Plan 20-07 Task 1: a divergent row's rationale quotes identifiers out of its ORIGIN blob
# (D20-08, J1, J9, T-20-66).
#
# RED commit: `rationale_identifier_problems` below deliberately inspects nothing, so the three
# planted legs fail on their own assertions rather than on a collection error -- the evidence
# that they are sensitive to the behaviour and not merely to an import. The clean leg fails for
# a second reason: no judged row is divergent yet, so it would otherwise pass vacuously.
# =============================================================================================

DIVERGENT_PRESENCE_CLASSES: Final[frozenset[str]] = frozenset({"TRACKED_DIFF", "UNTRACKED_DIFF"})
PLANTED_ABSENT_IDENTIFIER: Final[str] = "zz_identifier_absent_from_origin"
_BACKTICKED: Final[re.Pattern[str]] = re.compile(r"`([^`\n]+)`")


def _origin_blob_text(blob: str) -> str:
    """The production reader: origin bytes through the four-verb reader, never a file on disk."""
    return demo1a_git_reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode(
        "utf-8", errors="replace"
    )


def _record_vocabulary(record: dict) -> frozenset[str]:
    """This record's own vocabulary. A rationale may backtick any of these without making a claim
    about the judged blob's contents, so they are never looked for in the blob."""
    return frozenset(
        {
            *m.TECHNICAL_STATES,
            *m.FINAL_STATES,
            *m.PRESENCE_CLASSES,
            *m.AUTHORITY_BASES,
            *m.NAMED_GROUPS,
            *(row["group"] for row in record.get("rows", [])),
            *(clause for clause, _description in m.CHARTER_CLAUSES),
        }
    )


def rationale_identifier_problems(record: dict, read_origin_text) -> list[str]:
    """Every backticked identifier a divergent row's rationale quotes that its origin blob does
    not carry, and every divergent row quoting no checkable identifier at all.

    Why it exists: 19 of the evaluator group's 30 paths have a same-path file in this working
    tree and 4 of those differ from origin (D20-03). A judgement written from the twin instead
    of from `ee9aa25545:<path>` passes the schema, the citation resolution and the individuality
    check unchanged -- the citation carries the origin blob id whatever bytes the author read.
    An identifier that exists only in the twin is the one trace of that mistake a machine can
    see, so a divergent row must quote at least one name, and every name it quotes must be
    findable in the origin blob's own text (D20-08, J1, J9).

    `read_origin_text(blob) -> str` is `_origin_blob_text` in production; the legs inject theirs.

    Never inspected, because they are not names taken out of the judged blob: a token carrying a
    `/` or any whitespace (a path or a phrase), and a token that is one of this record's own
    vocabulary words. Rows that are not divergent are not inspected either -- an `ABSENT`,
    `TRACKED_SAME` or `UNTRACKED_SAME` path has no differing twin to be confused with.
    """
    vocabulary = _record_vocabulary(record)
    problems: list[str] = []
    for row in record.get("rows", []):
        if row.get("presence_class") not in DIVERGENT_PRESENCE_CLASSES:
            continue
        judgement = row.get("judgement")
        if not isinstance(judgement, dict):
            continue
        checkable = [
            token
            for token in _BACKTICKED.findall(judgement["rationale"])
            if "/" not in token
            and not any(character.isspace() for character in token)
            and token not in vocabulary
        ]
        if not checkable:
            problems.append(f"MISSING_ORIGIN_IDENTIFIER: {row['path']}")
            continue
        origin_text = read_origin_text(row["origin_blob"])
        for token in checkable:
            if token not in origin_text:
                problems.append(f"IDENTIFIER_NOT_IN_ORIGIN: {row['path']}: {token}")
    return sorted(problems)


def _planted_divergent_row(record: dict) -> dict:
    """Make exactly one judged row divergent in a deepcopy, every other judged row non-divergent.

    Normalising first is deliberate. 20-06 lost two controls to a selection that depended on
    which rows a wave happened to judge; after this normalisation every judged row carries the
    same presence class, so which one is taken carries no property, and no later wave can arm or
    disarm these legs by judging more rows.
    """
    judged = [row for row in record["rows"] if row["judgement"] is not None]
    assert judged, "no judged row, so these legs would prove nothing"
    for row in judged:
        row["presence_class"] = "ABSENT"
    judged[0]["presence_class"] = "UNTRACKED_DIFF"
    return judged[0]


def test_every_backticked_identifier_in_a_divergent_row_rationale_appears_in_its_origin_blob(
    committed_record,
) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    divergent = [
        row
        for row in committed_record["rows"]
        if row["judgement"] is not None and row["presence_class"] in DIVERGENT_PRESENCE_CLASSES
    ]
    assert divergent, "no judged row is divergent, so this sweep would pass vacuously"
    assert rationale_identifier_problems(committed_record, _origin_blob_text) == []


def test_the_identifier_check_fires_on_a_planted_absent_identifier(fresh_record) -> None:
    """Non-vacuity, both arms at once: the name the blob carries is accepted, and the one it does
    not carry is reported against the path that quoted it."""
    record = copy.deepcopy(fresh_record)
    row = _planted_divergent_row(record)
    row["judgement"]["rationale"] = (
        f"Quotes one name the blob carries, `evaluate_rule`, and one it cannot, "
        f"`{PLANTED_ABSENT_IDENTIFIER}`."
    )
    problems = rationale_identifier_problems(record, lambda _blob: "def evaluate_rule() -> None:")
    assert problems == [
        f"IDENTIFIER_NOT_IN_ORIGIN: {row['path']}: {PLANTED_ABSENT_IDENTIFIER}"
    ], problems


def test_the_identifier_check_requires_an_origin_identifier_on_divergent_rows(
    fresh_record,
) -> None:
    """A rationale about a divergent blob that names nothing in it cannot be checked at all, and
    an uncheckable rationale is what a judgement written from the twin would leave behind."""
    record = copy.deepcopy(fresh_record)
    row = _planted_divergent_row(record)
    row["judgement"]["rationale"] = (
        "A rationale quoting no identifier at all, which is how a judgement written from the "
        "working-tree twin reads once the names it borrowed have been paraphrased away."
    )
    problems = rationale_identifier_problems(record, lambda _blob: "def evaluate_rule() -> None:")
    assert problems == [f"MISSING_ORIGIN_IDENTIFIER: {row['path']}"], problems


def test_the_identifier_check_skips_vocabulary_paths_and_non_divergent_rows(fresh_record) -> None:
    """The reader is injected to return nothing, so any token the check inspected would come back
    as absent. Only `MISSING` does, which is what proves all eight tokens were skipped."""
    record = copy.deepcopy(fresh_record)
    row = _planted_divergent_row(record)
    row["judgement"]["rationale"] = (
        "Vocabulary and paths only: `adapt`, `blocked-pending-authority`, `UNTRACKED_DIFF`, "
        "`CANDIDATE_OR_DRAFT_REGISTRY`, `evaluator-registry-or-family`, `fail-closed-handling`, "
        "`registry/test_quality_rules.json`, `two words`."
    )
    assert rationale_identifier_problems(record, lambda _blob: "") == [
        f"MISSING_ORIGIN_IDENTIFIER: {row['path']}"
    ]

    untouched = copy.deepcopy(fresh_record)
    other = _planted_divergent_row(untouched)
    other["presence_class"] = "UNTRACKED_SAME"
    other["judgement"]["rationale"] += f" Planted: `{PLANTED_ABSENT_IDENTIFIER}`."
    assert rationale_identifier_problems(untouched, lambda _blob: "") == []


# =============================================================================================
# Plan 20-08 Task 1: origin/main's AA4 authority records (D20-05, J1, J5, J7, T-20-73, T-20-74).
#
# D20-05's live case sits here. `aa4_d7_one_run_execution_authorization_issued_002.json` says of
# itself `"status": "ISSUED_ACTIVE_NOT_CONSUMED"`, while this branch's own structured record at
# `schemas/aa4_one_run_authorization.json` reads that same authorization id as `expired` with
# `consumed` false. The row records origin's word verbatim, labels it non-authoritative, and
# cites the governing record beside it. Nothing here corrects origin's text: the disagreement is
# the finding, and an artifact's self-described status is never read as authority held here.
#
# RED commit: `authority_status_quote_problems` below deliberately inspects nothing, so the
# planted leg fails on its own assertion rather than on a collection error -- the evidence that
# it is sensitive to the behaviour and not merely to an import. The three committed-record legs
# fail for a second reason: no `aa4-authority-record` row carries a judgement yet.
# =============================================================================================

AA4_AUTHORITY_GROUP: Final[str] = "aa4-authority-record"
ISSUED_001_PATH: Final[str] = (
    "contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued.json"
)
ISSUED_002_PATH: Final[str] = (
    "contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json"
)
GOVERNING_AUTHORIZATION_PATH: Final[str] = "schemas/aa4_one_run_authorization.json"
GOVERNING_AUTHORIZATION_BLOB: Final[str] = "3877ed47b716deae1d6da04ccdbee04698034576"
GOVERNED_RUN_ID: Final[str] = "AA4-BLUTO-ONE-RUN-002"
ISSUED_STATUS_TEXT: Final[str] = "ISSUED_ACTIVE_NOT_CONSUMED"
NON_AUTHORITATIVE_LABEL: Final[str] = "non-authoritative"
PLANTED_STATUS_VALUE: Final[str] = "ZZ_PLANTED_STATUS_VALUE"


def authority_status_quote_problems(record: dict) -> list[str]:
    """Every judged authority row quoting one of its own origin status values unlabelled.

    Returns `UNLABELLED_STATUS_QUOTE: <path>: <value>` for any row in group
    `aa4-authority-record` whose rationale contains one of that row's own
    `origin_status_fields` values without also carrying the phrase `non-authoritative`
    (case-insensitive), sorted.

    Why it exists: the schema records `origin_status_authority` `NON_AUTHORITATIVE` on the row,
    but a rationale is prose, and prose that repeats `PUBLISHED` or `ISSUED_ACTIVE_NOT_CONSUMED`
    without saying whose word it is reads as a live fact about this branch. D20-05 requires the
    text verbatim *and* labelled; this is the labelling half, which no schema can check.

    Test-local by design: a property of how the judgements were authored, not of the builder.
    """
    problems: list[str] = []
    for row in record.get("rows", []):
        if row.get("group") != AA4_AUTHORITY_GROUP:
            continue
        judgement = row.get("judgement")
        if not isinstance(judgement, dict):
            continue
        rationale = judgement["rationale"]
        labelled = NON_AUTHORITATIVE_LABEL in rationale.lower()
        for value in (row.get("origin_status_fields") or {}).values():
            if not isinstance(value, str) or value not in rationale:
                continue
            if not labelled:
                problems.append(f"UNLABELLED_STATUS_QUOTE: {row['path']}: {value}")
    return sorted(problems)


def _planted_authority_row(record: dict) -> dict:
    """Make exactly one judged row an authority row carrying a planted status, in a deepcopy.

    Normalising every judged row out of the group first is deliberate, for the reason
    `_planted_divergent_row` records: after it, which row is taken carries no property, so no
    later wave can arm or disarm this leg by judging more rows.
    """
    judged = [row for row in record["rows"] if row["judgement"] is not None]
    assert judged, "no judged row, so this leg would prove nothing"
    for row in judged:
        row["group"] = "other"
        row["origin_status_fields"] = {}
    planted = judged[0]
    planted["group"] = AA4_AUTHORITY_GROUP
    planted["origin_status_fields"] = {"status": PLANTED_STATUS_VALUE}
    return planted


def test_the_issued_002_row_cites_the_governing_expired_record_beside_its_status(
    committed_record,
) -> None:
    """D20-05's live case, end to end: origin's own status text on the row, the governing record
    read from this branch's committed objects, and the two recorded side by side."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    row = next(r for r in committed_record["rows"] if r["path"] == ISSUED_002_PATH)
    assert row["origin_status_fields"] == {"status": ISSUED_STATUS_TEXT}
    assert row["origin_status_authority"] == "NON_AUTHORITATIVE"
    judgement = row["judgement"]
    assert judgement is not None, f"{ISSUED_002_PATH} carries no judgement"

    cited = [
        citation
        for citation in judgement["citations"]
        if citation["role"] == "governing-record"
        and citation["path"] == GOVERNING_AUTHORIZATION_PATH
    ]
    assert len(cited) == 1, judgement["citations"]
    assert cited[0]["commit"] == BRANCH_MEASUREMENT_COMMIT
    assert cited[0]["blob"] == GOVERNING_AUTHORIZATION_BLOB

    governing = json.loads(_origin_blob_text(cited[0]["blob"]))
    assert governing["authorization_id"] == GOVERNED_RUN_ID
    assert governing["status"] == "expired"
    assert governing["consumed"] is False

    assert ISSUED_STATUS_TEXT in judgement["rationale"]
    assert NON_AUTHORITATIVE_LABEL in judgement["rationale"].lower()
    assert row["outcome"]["final_state"] not in ("reuse", "adapt")


def test_both_issued_authorization_rows_cite_a_governing_record(committed_record) -> None:
    """Neither issued authorization may resolve to a usable state, and each carries a citation
    to the record that governs it here rather than resting on its own status text."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    for path in (ISSUED_001_PATH, ISSUED_002_PATH):
        row = next(r for r in committed_record["rows"] if r["path"] == path)
        judgement = row["judgement"]
        assert judgement is not None, f"{path} carries no judgement"
        assert any(
            citation["role"] == "governing-record" for citation in judgement["citations"]
        ), path
        assert judgement["depends_on_unheld_authority"] is True, path
        assert row["outcome"]["final_state"] not in ("reuse", "adapt"), path


def test_every_quoted_origin_status_is_labelled_non_authoritative(committed_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    quoting = [
        row
        for row in committed_record["rows"]
        if row["group"] == AA4_AUTHORITY_GROUP
        and isinstance(row["judgement"], dict)
        and any(
            isinstance(value, str) and value in row["judgement"]["rationale"]
            for value in (row["origin_status_fields"] or {}).values()
        )
    ]
    assert quoting, "no judged authority row quotes its own status, so this sweep is vacuous"
    assert authority_status_quote_problems(committed_record) == []


def test_the_status_quote_check_fires_on_an_unlabelled_quote(fresh_record) -> None:
    """Non-vacuity, both arms at once: the unlabelled quote is reported against the path that
    made it, and adding the label -- and nothing else -- clears it."""
    record = copy.deepcopy(fresh_record)
    row = _planted_authority_row(record)
    row["judgement"]["rationale"] = (
        f"The artifact says of itself {PLANTED_STATUS_VALUE}, quoted here with no label at all."
    )
    assert authority_status_quote_problems(record) == [
        f"UNLABELLED_STATUS_QUOTE: {row['path']}: {PLANTED_STATUS_VALUE}"
    ]

    row["judgement"]["rationale"] += " That is the artifact's own word and is non-authoritative."
    assert authority_status_quote_problems(record) == []


# =============================================================================================
# Plan 20-08 Task 2: every row in RECON-01's five named groups is judged (D20-07, T-20-77).
#
# RECON-01 names five groups and requires each of their artifacts classified. The record can be
# internally consistent, schema-valid and fully cited while a named-group row still carries a
# null judgement, and `judged_count` on its own cannot say which rows those are -- 289 rows are
# judged eventually, but only these 101 are owed a judgement by RECON-01's own text.
#
# RED commit: `named_group_completeness_problems` below deliberately inspects nothing, so the
# planted leg fails on its own assertion rather than on a collection error. The clean leg fails
# for a second reason: 87 of the 101 named-group rows are judged when it is first written.
# =============================================================================================

NAMED_GROUP_ROW_COUNT: Final[int] = 101


def named_group_completeness_problems(record: dict) -> list[str]:
    """Every row in one of RECON-01's five named groups that carries no judgement.

    Returns `UNJUDGED_NAMED_GROUP_ROW: <path>`, sorted. Rows outside `m.NAMED_GROUPS` are not
    inspected: the other 188 rows are judged by plans 20-09 and 20-10, and a check that failed
    on them here would be a check on the phase's schedule rather than on RECON-01's text.

    Test-local by design, for the reason `named_group_rationale_problems` records: this is a
    property of how the judgements were authored, not of the builder.
    """
    return sorted(
        f"UNJUDGED_NAMED_GROUP_ROW: {row['path']}"
        for row in record.get("rows", [])
        if row.get("group") in m.NAMED_GROUPS and row.get("judgement") is None
    )


def test_every_named_group_row_is_judged(committed_record) -> None:
    """The five named groups hold exactly 101 rows -- 11 + 22 + 30 + 2 + 36 -- and every one of
    them carries a judgement."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    named = [row for row in committed_record["rows"] if row["group"] in m.NAMED_GROUPS]
    assert len(named) == NAMED_GROUP_ROW_COUNT, len(named)
    assert sum(GROUP_COUNTS[group] for group in m.NAMED_GROUPS) == NAMED_GROUP_ROW_COUNT

    judged = [row for row in named if row["judgement"] is not None]
    assert len(judged) == NAMED_GROUP_ROW_COUNT, (
        len(judged),
        sorted(row["path"] for row in named if row["judgement"] is None)[:5],
    )
    assert named_group_completeness_problems(committed_record) == []


def test_the_named_group_completeness_check_fires_on_a_missing_judgement(fresh_record) -> None:
    """Non-vacuity. The assertion is on the difference the planting makes, not on the absolute
    result, so the leg stays honest whether or not every named-group row is judged yet."""
    record = copy.deepcopy(fresh_record)
    (row,) = _judged_named_group_rows(record, 1)
    before = set(named_group_completeness_problems(record))

    row["judgement"] = None
    after = set(named_group_completeness_problems(record))

    assert after - before == {f"UNJUDGED_NAMED_GROUP_ROW: {row['path']}"}, (before, after)


# =============================================================================================
# Plan 20-09 Task 1: no collision rationale describes this branch's file (D20-08, J9, T-20-84).
#
# 22 of this wave's 63 rows have a same-path file in this working tree, and the `other` group
# holds the worst of them: `src/hayes_verify/aa4_live_runtime.py` is 52 lines at `ee9aa25545`
# and 809 lines here -- a different file at the same path. Phase 18 classified this branch's AA4
# modules and that classification stays accepted; a Phase 20 row is a statement about origin's
# committed blob and about nothing else (D20-08, J9).
#
# The identifier check added by plan 20-07 catches a rationale that borrows a name from the twin.
# It cannot catch the opposite slip: prose that correctly quotes origin and then drifts into
# describing the file on disk. The trace that slip leaves is a phrase naming the working tree
# rather than the commit, so the five phrases below are refused outright on any row that has a
# same-path file to be confused with. A row with no twin is never inspected: an `ABSENT` or
# `TRACKED_SAME` path has nothing at that path for the prose to be describing instead.
#
# RED commit: `collision_phrasing_problems` below deliberately inspects nothing, so the two
# planted legs fail on their own assertions rather than on a collection error -- the evidence
# that they are sensitive to the behaviour and not merely to an import. The clean leg fails for
# a second reason: none of the six worst collision rows carries a judgement yet.
# =============================================================================================

COLLISION_PRESENCE_CLASSES: Final[frozenset[str]] = frozenset(
    {"TRACKED_DIFF", "UNTRACKED_SAME", "UNTRACKED_DIFF"}
)
BRANCH_FILE_PHRASES: Final[tuple[str, ...]] = (
    "this branch's copy",
    "this branch's version",
    "our copy",
    "local copy",
    "the working copy",
)

# The six rows this check exists for: origin's small AA4 scaffolds and their tests, each sharing
# a path with a tracked file of this branch that Phase 18 already classified.
WORST_COLLISION_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/aa4_live_runtime.py",
    "src/hayes_verify/aa4_real_evidence.py",
    "src/hayes_verify/aa4_run_orchestration.py",
    "tests/test_aa4_live_runtime.py",
    "tests/test_aa4_real_evidence.py",
    "tests/test_aa4_run_orchestration.py",
)


def collision_phrasing_problems(record: dict) -> list[str]:
    """Every judged collision row whose own text describes the file on disk at its path.

    Returns `COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: <path>: <phrase>`, sorted, matched
    case-insensitively over both of the judgement's free-text fields.

    Inspected: rows whose presence class is `TRACKED_DIFF`, `UNTRACKED_SAME` or
    `UNTRACKED_DIFF` -- the three classes that mean a file exists at this path in the working
    tree and could be described in place of the origin blob. `ABSENT` and `TRACKED_SAME` rows
    are never inspected: the first has nothing at that path at all, and the second has bytes
    that are the origin blob's, so neither can carry the confusion this check exists for.

    Test-local, for the reason `named_group_rationale_problems` records: this is a property of
    how a judgement was authored, not of the builder.
    """
    problems: list[str] = []
    for row in record.get("rows", []):
        if row.get("presence_class") not in COLLISION_PRESENCE_CLASSES:
            continue
        judgement = row.get("judgement")
        if not isinstance(judgement, dict):
            continue
        text = " ".join(
            str(judgement.get(field) or "") for field in m.RULING_CLAIM_FIELDS
        ).lower()
        problems.extend(
            f"COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: {row['path']}: {phrase}"
            for phrase in BRANCH_FILE_PHRASES
            if phrase in text
        )
    return sorted(problems)


def _planted_collision_row(record: dict) -> dict:
    """Make exactly one judged row a collision row in a deepcopy, every other judged row not.

    Normalising first is 20-06's lesson and 20-07's pattern: after it every judged row carries
    the same presence class, so which one is taken carries no property, and no later wave can
    arm or disarm these legs by judging more rows.
    """
    judged = [row for row in record["rows"] if row["judgement"] is not None]
    assert len(judged) >= 3, "fewer than three judged rows, so these legs would prove nothing"
    for row in judged:
        row["presence_class"] = "ABSENT"
    judged[0]["presence_class"] = "TRACKED_DIFF"
    return judged[0]


def test_no_collision_rationale_describes_this_branch_file(committed_record) -> None:
    """The committed record carries no such phrase, and the six rows the check exists for are
    judged and are collision rows -- otherwise the sweep would be silent about exactly them."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    judged = {
        row["path"]: row for row in committed_record["rows"] if row["judgement"] is not None
    }
    assert [path for path in WORST_COLLISION_PATHS if path not in judged] == [], (
        "the worst collision rows carry no judgement, so this sweep would say nothing about them"
    )
    assert [
        path
        for path in WORST_COLLISION_PATHS
        if judged[path]["presence_class"] not in COLLISION_PRESENCE_CLASSES
    ] == []
    assert collision_phrasing_problems(committed_record) == []


@pytest.mark.parametrize("phrase", BRANCH_FILE_PHRASES)
def test_the_collision_phrasing_check_fires_on_a_planted_phrase(fresh_record, phrase) -> None:
    """Non-vacuity, once per phrase, and case-insensitively: the planted wording is reported
    against the path whose rationale carried it."""
    record = copy.deepcopy(fresh_record)
    row = _planted_collision_row(record)
    row["judgement"]["rationale"] = (
        f"Judged from {phrase.capitalize()} on disk rather than from the committed blob."
    )
    assert collision_phrasing_problems(record) == [
        f"COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: {row['path']}: {phrase}"
    ]


def test_the_collision_phrasing_check_skips_absent_and_tracked_same_rows(fresh_record) -> None:
    """The same wording is planted on three rows at once. Only the collision row is reported,
    which is what proves the other two classes were skipped rather than merely clean."""
    record = copy.deepcopy(fresh_record)
    collision = _planted_collision_row(record)
    judged = [row for row in record["rows"] if row["judgement"] is not None]
    absent, tracked_same = judged[1], judged[2]
    tracked_same["presence_class"] = "TRACKED_SAME"
    for row in (collision, absent, tracked_same):
        row["judgement"]["rationale"] = (
            "Planted wording: judged from our copy on disk rather than from the commit."
        )
    assert collision_phrasing_problems(record) == [
        f"COLLISION_RATIONALE_DESCRIBES_BRANCH_FILE: {collision['path']}: our copy"
    ]


# ---------------------------------------------------------------------------------------------
# Completion and the close record (plan 20-10; T-20-90, T-20-91, T-20-92, T-20-96)
# ---------------------------------------------------------------------------------------------

CLOSE_MEASUREMENTS_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "20-read-only-reconciliation-of-origin-main"
    / "20-CLOSE-MEASUREMENTS.md"
)

# The nine root figures section A must carry, each compared against the committed record.
SECTION_A_KEYS: Final[tuple[str, ...]] = (
    "population_count",
    "change_counts",
    "presence_class_counts",
    "group_counts",
    "authority_basis_counts",
    "final_state_counts",
    "judged_count",
    "record_status",
    "judgement_review_state",
)

_SECTION_A_LINE: Final[re.Pattern[str]] = re.compile(r"^([a-z_]+): (.+)$")


def completion_problems(record: dict) -> list[str]:
    """Every population path left unjudged, and every root count that does not tally its rows.

    Returns `UNJUDGED_PATH: <path>` for each row carrying no judgement, and
    `COUNT_MISMATCH: <field>` for each root field whose value disagrees with the rows it
    summarises. Test-local, for the reason `named_group_rationale_problems` and
    `collision_phrasing_problems` are: this is a property of the committed artifact, and it has
    to be computable from the record alone rather than by re-running the derivation that wrote
    it -- a check that recomputed the counts from the builder would agree with itself.
    """
    rows = record.get("rows", [])
    problems = [f"UNJUDGED_PATH: {row['path']}" for row in rows if row.get("judgement") is None]
    judged = [row for row in rows if row.get("judgement") is not None]
    unjudged = sorted(row["path"] for row in rows if row.get("judgement") is None)
    if record.get("judged_count") != len(judged):
        problems.append("COUNT_MISMATCH: judged_count")
    if record.get("population_count") != len(rows):
        problems.append("COUNT_MISMATCH: population_count")
    if sorted(record.get("unjudged_paths", [])) != unjudged:
        problems.append("COUNT_MISMATCH: unjudged_paths")
    if sum(record.get("final_state_counts", {}).values()) != len(judged):
        problems.append("COUNT_MISMATCH: final_state_counts")
    for field in ("change_counts", "presence_class_counts", "group_counts"):
        if sum(record.get(field, {}).values()) != len(rows):
            problems.append(f"COUNT_MISMATCH: {field}")
    return sorted(problems)


def test_the_committed_record_is_complete_with_every_population_path_judged(
    committed_record,
) -> None:
    """The phase's terminal pin: 289 rows, 289 judged, nothing unjudged, status COMPLETE.

    `judgement_review_state` is asserted in the same test deliberately. COMPLETE is a statement
    about how much judging was done and never about whether a developer has looked at any of it,
    and those two are easiest to conflate at exactly the moment the record completes.
    """
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert len(committed_record["rows"]) == POPULATION_COUNT
    assert committed_record["judged_count"] == POPULATION_COUNT
    assert committed_record["unjudged_paths"] == []
    assert committed_record["record_status"] == "COMPLETE"
    assert (
        committed_record["judgement_review_state"] == "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"
    )
    assert completion_problems(committed_record) == []


def _unjudge_one_row(record: dict) -> dict:
    """Strip the judgement from one row of a deepcopy, leaving every root count and the status.

    Every row of a complete record is judged, so taking the first selects on no property at all
    here -- which is the condition 20-06 and 20-09 required before any control picks a row by
    position, and it is asserted rather than assumed. The mutation deliberately leaves
    `record_status`, `judged_count` and `unjudged_paths` alone: a record that repaired its own
    counts would not be the record these checks exist to catch.
    """
    rows = record["rows"]
    assert all(row["judgement"] is not None for row in rows), (
        "a row is already unjudged, so this mutation would not be the only contradiction"
    )
    row = rows[0]
    row["judgement"] = None
    row["outcome"] = None
    return row


def test_the_completion_check_fires_on_a_removed_judgement(fresh_record) -> None:
    """Non-vacuity for T-20-90: a path dropped from the judged set is reported by its own path,
    and every count that drop falsifies is reported by name."""
    record = copy.deepcopy(fresh_record)
    row = _unjudge_one_row(record)
    assert record["record_status"] == "COMPLETE"
    assert completion_problems(record) == [
        "COUNT_MISMATCH: final_state_counts",
        "COUNT_MISMATCH: judged_count",
        "COUNT_MISMATCH: unjudged_paths",
        f"UNJUDGED_PATH: {row['path']}",
    ]


def test_every_final_state_count_is_a_declared_state_and_sums_to_the_population(
    committed_record,
) -> None:
    """T-20-92. A count over an undeclared state, or one that does not sum to the population,
    is a tally of something other than the rows."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    final_counts = committed_record["final_state_counts"]
    undeclared = sorted(set(final_counts) - set(m.FINAL_STATES))
    assert undeclared == [], undeclared
    assert sum(final_counts.values()) == POPULATION_COUNT
    presence = committed_record["presence_class_counts"]
    assert sorted(set(presence) - set(m.PRESENCE_CLASSES)) == []
    assert sum(presence.values()) == POPULATION_COUNT


def test_the_writer_refuses_a_complete_record_with_an_unjudged_row(
    fresh_record, population, tmp_path
) -> None:
    """T-20-91 at the writer rather than at the schema.

    The schema conditional catches a `COMPLETE` record whose `unjudged_paths` is populated. It
    cannot catch a row that loses its judgement while every root field still says nothing is
    missing, because each field is individually valid; only the semantic check sees that the
    fields and the rows no longer describe the same record.
    """
    record = copy.deepcopy(fresh_record)
    _unjudge_one_row(record)
    output = tmp_path / "refused.json"
    with pytest.raises(m.ReconciliationInvalidError):
        m.write_record(record, output_path=output, population=population)
    assert not output.exists()
    assert not output.with_name(output.name + ".tmp").exists()


def close_measurements_section_a(text: str) -> dict:
    """Section A's figures, parsed from its `key: value` lines, each value read as JSON.

    Reading the value as JSON rather than as a string is what makes the comparison meaningful:
    a figure is compared as the value it denotes, so reordered mapping keys agree and a changed
    digit does not.
    """
    lines = text.splitlines()
    headings = [index for index, line in enumerate(lines) if line.startswith("## A.")]
    assert headings, "20-CLOSE-MEASUREMENTS.md carries no section A heading"
    body = lines[headings[0] + 1 :]
    following = [index for index, line in enumerate(body) if line.startswith("## ")]
    if following:
        body = body[: following[0]]
    figures: dict = {}
    for line in body:
        match = _SECTION_A_LINE.match(line.strip())
        if match is None or match.group(1) not in SECTION_A_KEYS:
            continue
        figures[match.group(1)] = json.loads(match.group(2))
    return figures


def section_a_problems(record: dict, figures: dict) -> list[str]:
    """Every section A figure missing from the close record, and every one that differs."""
    problems: list[str] = []
    for key in SECTION_A_KEYS:
        if key not in figures:
            problems.append(f"SECTION_A_MISSING: {key}")
        elif figures[key] != record[key]:
            problems.append(f"SECTION_A_DIFFERS: {key}")
    return sorted(problems)


def test_the_close_measurements_section_a_matches_the_record(committed_record) -> None:
    """The mutation-ledger parsing precedent applied to the close record: section A is parsed and
    every figure compared with the committed record, so a retyped figure cannot stand."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert CLOSE_MEASUREMENTS_PATH.is_file(), (
        f"the close measurements are absent at {CLOSE_MEASUREMENTS_PATH}"
    )
    figures = close_measurements_section_a(
        CLOSE_MEASUREMENTS_PATH.read_text(encoding="utf-8")
    )
    assert section_a_problems(committed_record, figures) == []


def test_the_close_measurements_check_fires_on_a_retyped_figure(committed_record) -> None:
    """Non-vacuity for T-20-96, both arms: a figure altered in a copy of the section text is
    reported as differing, and a figure dropped from it is reported as missing."""
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert CLOSE_MEASUREMENTS_PATH.is_file(), (
        f"the close measurements are absent at {CLOSE_MEASUREMENTS_PATH}"
    )
    text = CLOSE_MEASUREMENTS_PATH.read_text(encoding="utf-8")
    retyped = text.replace(
        f"judged_count: {committed_record['judged_count']}",
        f"judged_count: {committed_record['judged_count'] - 1}",
    )
    assert retyped != text, "no judged_count line was found in section A to alter"
    assert section_a_problems(
        committed_record, close_measurements_section_a(retyped)
    ) == ["SECTION_A_DIFFERS: judged_count"]
    dropped = "\n".join(
        line
        for line in text.splitlines()
        if not line.strip().startswith("record_status:")
    )
    assert section_a_problems(
        committed_record, close_measurements_section_a(dropped)
    ) == ["SECTION_A_MISSING: record_status"]


# ---------------------------------------------------------------------------------------------
# CR-01, U-01, WR-02: the repository-root confinement guard and the argument-resolved inputs
# ---------------------------------------------------------------------------------------------


def test_the_record_builder_refuses_a_root_git_does_not_call_its_own_toplevel(tmp_path) -> None:
    """Without the guard the builder *succeeds* here: the fixed `--basetemp` puts `tmp_path`
    inside this repository, so git resolves the objects from the enclosing tree and only the
    workspace root differs -- a record about a tree nobody audited. `build_record` must refuse
    before any tree walk, i.e. before `enumerate_population` runs."""
    with pytest.raises(m.ReconciliationRefusedError, match="REPOSITORY_ROOT_UNCONFIRMED"):
        m.build_record(repository_root=tmp_path)


def test_the_writer_refuses_a_root_git_does_not_call_its_own_toplevel(
    fresh_record, population, tmp_path
) -> None:
    """The same refusal on the writer, using the already-valid committed record and population --
    isolating the assertion to the writer's own guard rather than to a second builder failure."""
    with pytest.raises(m.ReconciliationRefusedError, match="REPOSITORY_ROOT_UNCONFIRMED"):
        m.write_record(
            fresh_record,
            output_path=tmp_path / "refused.json",
            population=population,
            repository_root=tmp_path,
        )


def test_every_authored_input_is_resolved_under_the_given_repository_root(tmp_path) -> None:
    """`authored_input_paths` and `default_output_paths` resolve from the argument, not from the
    module constant -- so nothing moved for this repository's own root, and a foreign root's
    authored inputs and default outputs are all resolved under that root."""
    own_inputs = m.authored_input_paths(REPO_ROOT)
    assert own_inputs == {
        "group_rules": m.GROUP_RULES_PATH,
        "narrative": m.NARRATIVE_PATH,
        "judgements_dir": m.JUDGEMENTS_DIR,
    }
    foreign_inputs = m.authored_input_paths(tmp_path)
    for path in foreign_inputs.values():
        assert Path(path).resolve().is_relative_to(tmp_path.resolve()), path

    own_outputs = m.default_output_paths(REPO_ROOT)
    assert own_outputs == {"record": m.RECORD_PATH, "markdown": m.MARKDOWN_PATH}
    foreign_outputs = m.default_output_paths(tmp_path)
    for path in foreign_outputs.values():
        assert Path(path).resolve().is_relative_to(tmp_path.resolve()), path


# =============================================================================================
# Plan 20-14 Task 1/2: every judged row's rationale, individually (T-20-95, T-20-87, the 140-row
# sampling hole; 20-VALIDATION.md § Sampling Adequacy exit condition 2).
#
# `named_group_rationale_problems` above answers "is a NAMED_GROUPS rationale unique and long
# enough" -- 101 of the 289 rows. It was never meant to answer "is *every* rationale unique and
# long enough", and outside NAMED_GROUPS nothing does: 20-VALIDATION.md measured 140 of 289 rows
# (48.4%) reached by no authoring-quality assertion at all -- generated-output (101 of 125),
# script (20 of 29) and other (19 of 34). `every_row_rationale_problems` is that wider check.
#
# GREEN commit (plan 20-14 Task 2): `every_row_rationale_problems` inspects every judged row's
# `rationale`, whatever its group -- the one-line difference from `named_group_rationale_problems`
# (which `continue`s past any row outside `m.NAMED_GROUPS`) that is the whole point. Both checks
# stay in the file: they answer different questions, and `::test_bulk_group_rationales_are_not_
# inspected` still records that the *named-group* check does not reach a bulk row, even though
# the all-rows check now does.
#
# Deliberately scoped to `rationale` only, never `authority_dependency_reason`: measured
# 2026-09-16, 142 rows carry an `authority_dependency_reason` and only 82 of those are distinct,
# with one text shared by 53 rows. Neither D20-07 nor J8 requires that field to be individual,
# and a check that went red on committed content would be a new defect, not a closure.
# =============================================================================================

EVERY_ROW_RATIONALE_FLOOR: Final[int] = 80  # same floor as NAMED_GROUP_RATIONALE_FLOOR above --
# a floor, not a target. Today's minimum rationale length is 474, clearing it by 394 characters.


def every_row_rationale_problems(record: dict) -> list[str]:
    """Every judged row's rationale shared with another row, or shorter than the floor.

    Reaches **every** judged row, with no group filter -- unlike `named_group_rationale_problems`
    above, which is deliberately scoped to `m.NAMED_GROUPS`. That one-line difference is what
    closes T-20-95, T-20-87 and the 140 rows `20-VALIDATION.md` § Sampling Adequacy measured as
    reached by no authoring-quality assertion at all
    (`::test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips` is the leg
    that proves it fires on a row the named-group check cannot see).

    Reads `rationale` only. Deliberately does **not** read `authority_dependency_reason`: 142
    rows carry one and only 82 are distinct, with one text shared by 53 rows by design (see the
    section comment above) -- a check that went red on committed content would be a new defect,
    not a closure.

    J8 still permits a bulk group to share a group-level template with the row's own path
    substituted: because the substituted path differs per row, the resulting rationale texts
    differ too, so this check does not forbid what J8 permits
    (`::test_the_all_rows_check_does_not_forbid_what_J8_permits` is the boundary leg).

    Returns `DUPLICATE_RATIONALE: <comma-separated sorted paths>` for each rationale text carried
    by more than one judged row, and `RATIONALE_TOO_SHORT: <path>` for each judged row whose
    rationale is under `EVERY_ROW_RATIONALE_FLOOR`, sorted.

    Test-local by design, for the same reason `named_group_rationale_problems`,
    `collision_phrasing_problems` and `completion_problems` are: a property of how the
    judgements were authored, not of the builder.
    """
    paths_by_rationale: dict[str, list[str]] = {}
    problems: list[str] = []
    for row in _judged_rows(record):
        rationale = row["judgement"]["rationale"]
        paths_by_rationale.setdefault(rationale, []).append(row["path"])
        if len(rationale) < EVERY_ROW_RATIONALE_FLOOR:
            problems.append(f"RATIONALE_TOO_SHORT: {row['path']}")
    for shared in paths_by_rationale.values():
        if len(shared) > 1:
            problems.append("DUPLICATE_RATIONALE: " + ", ".join(sorted(shared)))
    return sorted(problems)


def _judged_rows(record: dict) -> list[dict]:
    """Every row in `record` carrying a judgement, whatever its group."""
    return [row for row in record.get("rows", []) if isinstance(row.get("judgement"), dict)]


def test_every_row_rationale_is_individual(committed_record, fresh_record) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert every_row_rationale_problems(committed_record) == []
    assert every_row_rationale_problems(fresh_record) == []


def test_the_all_rows_rationale_check_fires_on_a_duplicate(fresh_record) -> None:
    """The non-vacuity leg: whatever the two rows' groups, a shared rationale is reported."""
    record = copy.deepcopy(fresh_record)
    first, second = _judged_rows(record)[:2]
    second["judgement"]["rationale"] = first["judgement"]["rationale"]
    problems = every_row_rationale_problems(record)
    assert problems, problems
    assert any(
        problem.startswith("DUPLICATE_RATIONALE: ")
        and first["path"] in problem
        and second["path"] in problem
        for problem in problems
    ), problems


def test_the_all_rows_rationale_check_fires_on_a_short_rationale(fresh_record) -> None:
    """The second non-vacuity leg: one character under the floor is enough to fire, whatever the
    row's group."""
    record = copy.deepcopy(fresh_record)
    row = _judged_rows(record)[0]
    row["judgement"]["rationale"] = "x" * (EVERY_ROW_RATIONALE_FLOOR - 1)
    problems = every_row_rationale_problems(record)
    assert problems == [f"RATIONALE_TOO_SHORT: {row['path']}"], problems


def test_the_all_rows_rationale_check_reaches_rows_the_named_group_check_skips(
    fresh_record,
) -> None:
    """The increment, made an assertion (T-20-95, T-20-87, the 140-row hole).

    Two judged rows whose group is not in `m.NAMED_GROUPS`, given one identical rationale, are
    invisible to `named_group_rationale_problems` -- which `continue`s past any row outside
    `NAMED_GROUPS` -- and visible to `every_row_rationale_problems`. The candidates are selected
    on the property (group not in `NAMED_GROUPS`), not on position, and that selection is itself
    asserted before the plant.
    """
    record = copy.deepcopy(fresh_record)
    outside = [row for row in _judged_rows(record) if row["group"] not in m.NAMED_GROUPS]
    assert len(outside) >= 2, len(outside)
    first, second = outside[0], outside[1]
    assert first["group"] not in m.NAMED_GROUPS, first["group"]
    assert second["group"] not in m.NAMED_GROUPS, second["group"]
    second["judgement"]["rationale"] = first["judgement"]["rationale"]
    assert named_group_rationale_problems(record) == []
    problems = every_row_rationale_problems(record)
    assert any(
        problem.startswith("DUPLICATE_RATIONALE: ")
        and first["path"] in problem
        and second["path"] in problem
        for problem in problems
    ), problems


def test_the_all_rows_check_does_not_forbid_what_J8_permits(fresh_record) -> None:
    """The boundary: a group-level template with each row's own path substituted stays distinct.

    Built by taking one bulk row's rationale (a generated-output row, whose rationale already
    names its own path) and substituting a second bulk row's path in place of the first row's own
    path -- exactly the pattern J8 sanctions. The two resulting rationale texts differ only by
    the substituted path, so neither is a duplicate of the other, and both clear the floor.
    """
    record = copy.deepcopy(fresh_record)
    bulk = [row for row in _judged_rows(record) if row["group"] not in m.NAMED_GROUPS]
    template_row = next(row for row in bulk if row["path"] in row["judgement"]["rationale"])
    target_row = next(
        row for row in bulk if row is not template_row and row["path"] != template_row["path"]
    )
    substituted = template_row["judgement"]["rationale"].replace(
        template_row["path"], target_row["path"]
    )
    assert substituted != template_row["judgement"]["rationale"], "substitution had no effect"
    target_row["judgement"]["rationale"] = substituted
    assert every_row_rationale_problems(record) == []


# ---------------------------------------------------------------------------------------------
# Plan 20-14 Task 1: `final_state_counts` pinned to literals (F-7, T-20-130).
#
# `test_every_final_state_count_is_a_declared_state_and_sums_to_the_population` above asserts
# only declared-state membership and that the counts sum to 289 -- both of which a judgement
# flipped from one final state to another preserves. `presence_class_counts`, `group_counts` and
# `authority_basis_counts` all carry `==`-to-literal pins already; `final_state_counts` did not.
# Measured directly (plan 20-14 Task 1, replayed outside pytest and quoted verbatim in the
# SUMMARY): flipping one judged row's `outcome.final_state` from `reference-only` to `adapt` and
# re-tallying `final_state_counts` the way `_semantic_contradictions` does trips none of the five
# existing count assertions checked. This pin, compared `==` to literals rather than merely
# validated for shape, is what closes that gap.
# ---------------------------------------------------------------------------------------------

FINAL_STATE_COUNTS: Final[dict] = {
    "reuse": 0,
    "adapt": 41,
    "reference-only": 225,
    "not-relevant": 11,
    "blocked-pending-authority": 12,
}


def _final_state_tally(record: dict) -> dict:
    """A tally of the rows' own `outcome.final_state`, independent of the stored root field, so
    the pin is checked against the rows themselves and not only against the field that summarises
    them."""
    tally = dict.fromkeys(m.FINAL_STATES, 0)
    for row in record.get("rows", []):
        outcome = row.get("outcome")
        if outcome is not None:
            tally[outcome["final_state"]] += 1
    return tally


def test_the_final_state_counts_are_the_pinned_measurement(
    committed_record, fresh_record
) -> None:
    assert committed_record is not None, (
        f"the committed record is absent at {m.RECORD_PATH} -- it has not been written yet"
    )
    assert committed_record["final_state_counts"] == FINAL_STATE_COUNTS
    assert fresh_record["final_state_counts"] == FINAL_STATE_COUNTS
    assert _final_state_tally(committed_record) == FINAL_STATE_COUNTS
    assert _final_state_tally(fresh_record) == FINAL_STATE_COUNTS


def test_the_final_state_count_pin_fires_on_a_flipped_judgement(fresh_record) -> None:
    """Non-vacuity for F-7: states, in its own assertions, exactly the property the old check
    could not see. The old check's two assertions (declared-state membership, sum to 289) still
    hold after the flip; only the `==`-to-literal pin sees it."""
    record = copy.deepcopy(fresh_record)
    row = next(
        r for r in _judged_rows(record) if r["outcome"]["final_state"] == "reference-only"
    )
    row["outcome"] = dict(row["outcome"], final_state="adapt")
    tally = _final_state_tally(record)
    assert tally != FINAL_STATE_COUNTS
    assert sorted(set(tally)) == sorted(m.FINAL_STATES)
    assert sum(tally.values()) == POPULATION_COUNT
