"""Pin the criteria digest against drift, prove the pre-registration commit is status-free, prove
the unperformed-ruling cap sits above the all-satisfied arm, and pin the two section 10
reconciliations against `hayes_verify.demo0_runtime_gap_matrix` (Phase 18 plan 18-03, D18-09,
D18-10, D18-11, D18-12).

Imports `test_demo0_execution_path_reconciliation` by basename (`tests/` is on `sys.path`) and
reuses its `assert_no_network_reach` -- never a copy, per this repository's "helpers are imported,
not copied" convention. Plans 18-04 and 18-05 extend this same file; helpers stay at module level
and are named so a later plan can add beside them without renaming anything.

No test in this file names, publishes, activates, or rules on anything. No test drives a network
call or a live git fetch/clone/pull/push/ls-remote -- every run of this file loads
`-p tests.aa4_suite_netblock`, so any socket attempt fails regardless.
"""

from __future__ import annotations

import ast
import dataclasses
import hashlib
import inspect
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
import test_demo0_execution_path_reconciliation as recon

from hayes_verify import demo0_component_discovery, demo0_git_reader
from hayes_verify import demo0_component_reuse_matrix as reuse_matrix
from hayes_verify import demo0_runtime_gap_matrix as m

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SPEC_PATH: Final[Path] = REPO_ROOT / m.SPEC_FILENAME
RECONCILIATION_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "18-aa4-reuse-runtime-gap-classification"
    / "18-RECONCILIATION-DECISIONS.md"
)

_TOPLEVEL_NETWORK_FIXTURE = purity.FIXTURES / "violator_toplevel_network.py"
_TRANSITIVE_FIRST_PARTY_FIXTURE = purity.FIXTURES / "violator_transitive_first_party.py"

# The Phase 15 pin (interfaces block, measured this session): all 17 components' status vector,
# in spec_item order. Component 9 (index 8) is the genuinely absent "AA4 live evaluator".
_PHASE_15_STATUS_VECTOR: Final[tuple[str, ...]] = (
    "found",
    "found",
    "folded-into-sibling",
    "found",
    "found",
    "found",
    "found",
    "found",
    "absent",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
    "found",
)


# ---------------------------------------------------------------------------------------------
# Module-level helpers (D18-11).
# ---------------------------------------------------------------------------------------------


def _mutated_criteria(field: str, value: object) -> tuple[m.GapCriterion, ...]:
    """A copy of `RUNTIME_GAP_CRITERIA` with the first criterion's `field` replaced by `value`.
    Never mutates the module's own tuple -- `dataclasses.replace` returns a new instance."""
    first = dataclasses.replace(m.RUNTIME_GAP_CRITERIA[0], **{field: value})
    return (first,) + m.RUNTIME_GAP_CRITERIA[1:]


def _digest_over(criteria: tuple[m.GapCriterion, ...]) -> str:
    """The same canonical-JSON-then-SHA-256 recipe `criteria_digest` uses, applied to a caller-
    supplied `criteria` tuple instead of the module's own `RUNTIME_GAP_CRITERIA` -- the mechanism
    both the non-vacuity legs below and `observe_digest_red` need."""
    payload = {
        "section_ten_gaps": [dataclasses.asdict(gap) for gap in m.SECTION_TEN_GAPS],
        "runtime_gap_criteria": [dataclasses.asdict(criterion) for criterion in criteria],
        "criterion_outcomes": list(m.CRITERION_OUTCOMES),
        "gap_statuses": list(m.GAP_STATUSES),
        "gap_status_rule": [dict(arm) for arm in m.GAP_STATUS_RULE],
    }
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def observe_digest_red() -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the digest drift
    check fire on a genuinely mutated criteria tuple, without catching the resulting exception."""
    mutated = _mutated_criteria("question", "a deliberately different question")
    recomputed = _digest_over(mutated)
    assert recomputed == m.RUNTIME_GAP_CRITERIA_DIGEST


def _parse_reconciliation_record() -> dict:
    """Extracts the gap-list section's three-four-three counts and the wording section's two
    terms from the committed record, via the record's own bolded-label lines."""
    text = RECONCILIATION_RECORD_PATH.read_text(encoding="utf-8")
    counts = {
        "handoff_md_line_24": int(
            re.search(r"\*\*handoff\.md line 24 count:\*\*\s*(\d+)", text).group(1)
        ),
        "roadmap_phase_6_criterion_3": int(
            re.search(r"\*\*ROADMAP Phase 6 criterion 3 count:\*\*\s*(\d+)", text).group(1)
        ),
        "spec_section_10": int(
            re.search(r"\*\*Spec section 10 count:\*\*\s*(\d+)", text).group(1)
        ),
    }
    spec_word = re.search(r"\*\*Spec word:\*\*\s*(\w+)", text).group(1)
    requirement_word = re.search(r"\*\*Requirement documents word:\*\*\s*(\w+)", text).group(1)
    return {"counts": counts, "spec_word": spec_word, "requirement_word": requirement_word}


# ---------------------------------------------------------------------------------------------
# D18-11: the criteria digest pins the pre-registered criteria, with a RED-observed non-vacuity
# leg.
# ---------------------------------------------------------------------------------------------


def test_the_criteria_digest_pins_the_pre_registered_criteria() -> None:
    assert m.criteria_digest() == m.RUNTIME_GAP_CRITERIA_DIGEST

    for field, value in (
        ("question", "a deliberately different question"),
        ("checkable_form", "a deliberately different checkable form"),
        ("fact_name", "a_deliberately_different_fact_name"),
    ):
        mutated = _mutated_criteria(field, value)
        recomputed = _digest_over(mutated)
        assert recomputed != m.RUNTIME_GAP_CRITERIA_DIGEST, (
            f"mutating {field!r} did not move the digest -- the pin is vacuous"
        )


# ---------------------------------------------------------------------------------------------
# D18-11 step 1: the pre-registration commit derives no status.
# ---------------------------------------------------------------------------------------------


# The nine declared criteria, hand-typed from plan 18-03's own committed module and SUMMARY, read
# from a literal here rather than from the module -- so a later edit to the module's criteria
# block (forbidden by override 16) would show up as a mismatch against this independent record,
# not merely against the module's own digest.
_EXPECTED_CRITERIA: Final[tuple[tuple[str, str, str, str], ...]] = (
    (
        "G1-C1",
        (
            "does any launcher path check an authorization record before producing a "
            "credential or token?"
        ),
        (
            "walk src/hayes_verify/aa4_github_app_launcher.py's functions for a path that "
            "reads or checks an authorization record and only then returns or builds a "
            "credential or token value"
        ),
        "launcher_validates_authorization_before_credential",
    ),
    (
        "G1-C2",
        "does any launcher path produce a credential or token at all?",
        (
            "search src/hayes_verify/aa4_github_app_launcher.py's public surface for a "
            "function that returns a credential value or a token value under any input"
        ),
        "launcher_produces_a_credential_or_token",
    ),
    (
        "G1-C3",
        "is the authorization record such a path would consult itself admitted authority?",
        (
            "classify the authorization record src/hayes_verify/aa4_github_app_launcher.py "
            "would need to consult (schemas/aa4_one_run_authorization.json) through "
            "demo0_source_classifier and read its admission"
        ),
        "consulted_authorization_record_is_admitted_authority",
    ),
    (
        "G2-C1",
        (
            "is there a representation carrying two or more distinct typed sources in one "
            "record or binding?"
        ),
        (
            "search the AA4 surface for a single record or binding type whose fields hold "
            "two or more distinctly-typed evidence or authorization sources at once"
        ),
        "representation_carries_two_or_more_typed_sources",
    ),
    (
        "G2-C2",
        "does it distinguish those sources by type rather than collapsing them?",
        (
            "check whether the representation found for G2-C1 keeps its typed sources "
            "distinguishable (for example a tagged union or distinct fields) rather than "
            "merging them into one untyped value"
        ),
        "representation_distinguishes_sources_by_type",
    ),
    (
        "G2-C3",
        (
            "is it reachable from inside the AA4 governed surface rather than only from a "
            "Phase 7 adapter outside it?"
        ),
        (
            "classify the carrier path found for G2-C1/G2-C2 against the AA4 governed-surface "
            "prefixes (aa4_* modules, schemas/aa4_*, generated/aa4/, tests/test_aa4_*)"
        ),
        "representation_reachable_from_aa4_governed_surface",
    ),
    (
        "G3-C1",
        "is a blocked run persisted as a sealed record by a single writer?",
        (
            "read the result of "
            "tests/test_aa4_run_orchestration_purity.py::"
            "test_sink_module_is_the_only_writer_in_phase_four"
        ),
        "blocked_run_sealed_by_a_single_writer",
    ),
    (
        "G3-C2",
        (
            "is the persistence fail-closed, that is, is there any path on which a blocked "
            "run produces no record or an inferred pass?"
        ),
        (
            "walk src/hayes_verify/aa4_run_orchestration.py and "
            "src/hayes_verify/aa4_run_record_sink.py for a return path that reaches a "
            "blocked outcome without a corresponding sealed-record write"
        ),
        "blocked_run_persistence_is_fail_closed",
    ),
    (
        "G3-C3",
        (
            "is the persistence complete, that is, does its declared scope cover every "
            "blocked-run case section 10 contemplates?"
        ),
        f"read D4-15's scope ruling at {m.D4_15_RECORD_PATH}",
        "blocked_run_persistence_scope_is_complete",
    ),
)


def test_the_pre_registered_criteria_are_unchanged_since_their_own_commit() -> None:
    """Renamed from `test_the_pre_registration_commit_derives_no_status` (plan 18-04, as that
    test's own docstring anticipated). Plan 18-04 has now added `main`, `derive_gap_status`,
    `write_runtime_gap_matrix` and `build_runtime_gap_matrix` -- deriving status is this plan's
    entire job. What must still hold is that the pre-registered criteria themselves are
    byte-unchanged since their own commit: the digest still pins them, and their declared ids,
    questions, checkable forms and fact names are exactly what plan 18-03's own SUMMARY recorded,
    read from a hand-typed expected list here rather than from the module."""
    assert m.criteria_digest() == m.RUNTIME_GAP_CRITERIA_DIGEST

    actual = tuple(
        (criterion.criterion_id, criterion.question, criterion.checkable_form, criterion.fact_name)
        for criterion in m.RUNTIME_GAP_CRITERIA
    )
    assert actual == _EXPECTED_CRITERIA


# ---------------------------------------------------------------------------------------------
# D18-10: every gap phrase is copied character for character from section 10, in its own order.
# ---------------------------------------------------------------------------------------------


def test_every_gap_phrase_is_verbatim_from_section_ten() -> None:
    spec_text = SPEC_PATH.read_text(encoding="utf-8")
    positions = []
    for gap in m.SECTION_TEN_GAPS:
        index = spec_text.find(gap.phrase)
        assert index != -1, f"gap {gap.gap_number}'s phrase is not in the spec: {gap.phrase!r}"
        positions.append(index)
    assert positions == sorted(positions), positions


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 adjacency: criterion ids are namespaced per gap and unique.
# ---------------------------------------------------------------------------------------------


def test_criterion_ids_are_namespaced_per_gap_and_unique() -> None:
    """Ids are unique, each carries its own gap's namespace prefix, and no two gaps share an id --
    so a criterion whose evidence lands on a carrier another gap's criterion also names (none does
    in this pre-registration; the namespace guard holds regardless) can never collide on an id."""
    ids = [criterion.criterion_id for criterion in m.RUNTIME_GAP_CRITERIA]
    assert len(set(ids)) == len(ids), ids

    for criterion in m.RUNTIME_GAP_CRITERIA:
        assert criterion.criterion_id.startswith(f"G{criterion.gap_number}-"), criterion

    by_gap: dict[int, set[str]] = {}
    for criterion in m.RUNTIME_GAP_CRITERIA:
        by_gap.setdefault(criterion.gap_number, set()).add(criterion.criterion_id)
    gap_numbers = sorted(by_gap)
    for left_index, left in enumerate(gap_numbers):
        for right in gap_numbers[left_index + 1 :]:
            assert by_gap[left].isdisjoint(by_gap[right]), (left, right, by_gap)


# ---------------------------------------------------------------------------------------------
# D18-12: the unperformed-ruling cap sits above the all-satisfied arm.
# ---------------------------------------------------------------------------------------------


def test_the_unperformed_ruling_cap_sits_above_the_all_satisfied_arm() -> None:
    """This ordering is what stops an agent's silence about D4-15 from being read as a favourable
    answer: if `RULING_OPEN_CAPS_AT_PARTIAL` sat below `ALL_SATISFIED`, a gap 3 outcome vector
    carrying `OPEN_PENDING_UNPERFORMED_RULING` alongside two `SATISFIED` outcomes could reach
    `RESOLVED`, silently turning an unperformed developer ruling into a favourable status."""
    arms = list(m.GAP_STATUS_RULE_ARMS)
    assert arms.index("RULING_OPEN_CAPS_AT_PARTIAL") < arms.index("ALL_SATISFIED")
    assert tuple(arm["arm"] for arm in m.GAP_STATUS_RULE) == m.GAP_STATUS_RULE_ARMS
    assert "OPEN_PENDING_UNPERFORMED_RULING" in m.CRITERION_OUTCOMES


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 empty: the outcome vector contract is declared.
# ---------------------------------------------------------------------------------------------


def test_the_outcome_vector_contract_is_declared() -> None:
    """`CRITERION_OUTCOMES` contains no value meaning "absent" or "skipped", so an empty evidence
    set has `NOT_SATISFIED` as its only available outcome -- a criterion is never silently dropped
    from its gap's outcome vector. The rule's own declared contract text confirms the same
    length/refusal shape plan 18-04 must satisfy."""
    for outcome in m.CRITERION_OUTCOMES:
        lowered = outcome.lower()
        assert not any(word in lowered for word in ("absent", "skip", "missing", "none"))

    source = inspect.getsource(m)
    assert "an outcome vector's length always equals its gap's declared criterion count" in (
        source.lower()
    )
    assert "resolves to not_satisfied" in source.lower()
    assert "a refusal, never a status" in source.lower()


# ---------------------------------------------------------------------------------------------
# D18-09/D18-10: the reconciliation record agrees with the module's own declarations, both ways.
# ---------------------------------------------------------------------------------------------


def test_the_reconciliation_record_matches_the_declared_reconciliations() -> None:
    parsed = _parse_reconciliation_record()
    assert parsed["counts"] == m.GAP_LIST_RECONCILIATION["counts"]
    assert parsed["spec_word"] == m.WORDING_RECONCILIATION["spec_word"]
    assert parsed["requirement_word"] == m.WORDING_RECONCILIATION["requirement_documents_word"]

    # Both directions: dict equality above requires identical key sets and values, so a record
    # claiming a count the module's constants do not, or a constant the record omits, both fail.
    record_text = RECONCILIATION_RECORD_PATH.read_text(encoding="utf-8")
    assert "## R1" in record_text
    assert "## R2" in record_text
    assert "## R3" in record_text
    assert "## Pre-registration baseline" in record_text


# ---------------------------------------------------------------------------------------------
# Discovery-token non-perturbation guard (this phase's own single most likely regression).
# ---------------------------------------------------------------------------------------------


def test_the_gap_matrix_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    statuses = tuple(component["status"] for component in live["components"])
    assert statuses == _PHASE_15_STATUS_VECTOR

    component_9 = live["components"][8]
    assert component_9["status"] == demo0_component_discovery.ABSENT
    assert component_9["discovered_paths"] == ()


# ---------------------------------------------------------------------------------------------
# D17-16-style no-contact proof.
# ---------------------------------------------------------------------------------------------


def test_no_network_import_in_the_runtime_gap_matrix_module(monkeypatch) -> None:
    module_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_runtime_gap_matrix.py"
    module_name = "hayes_verify.demo0_runtime_gap_matrix"

    recon.assert_no_network_reach(module_path, module_name, monkeypatch)

    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TOPLEVEL_NETWORK_FIXTURE, "fixtures.violator_toplevel_network", monkeypatch
        )
    with pytest.raises(AssertionError):
        recon.assert_no_network_reach(
            _TRANSITIVE_FIRST_PARTY_FIXTURE,
            "fixtures.violator_transitive_first_party",
            monkeypatch,
        )


# ---------------------------------------------------------------------------------------------
# Plan 18-04 Task 2 additions begin here.
# ---------------------------------------------------------------------------------------------

_RUNTIME_GAP_MATRIX_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_runtime_gap_matrix.json"
)


def _load_runtime_gap_matrix() -> dict:
    return json.loads(_RUNTIME_GAP_MATRIX_PATH.read_text(encoding="utf-8"))


def observe_roadmap_evidence_red() -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the D18-13 refusal
    fire against the real September roadmap document, without catching the resulting exception."""
    ref = f"{m.ROADMAP_DOCUMENT_PATH}:102"
    m.evidence_citation(ref, kind="source_line", repository_root=REPO_ROOT)


# ---------------------------------------------------------------------------------------------
# D18-13, REUSE-02's own required check: an evidence-role citation pointing at the roadmap is
# refused, RED-observed via `observe_roadmap_evidence_red` before this assertion is believed.
# ---------------------------------------------------------------------------------------------


def test_an_evidence_citation_pointing_at_the_roadmap_is_refused() -> None:
    ref = f"{m.ROADMAP_DOCUMENT_PATH}:102"
    with pytest.raises(m.RuntimeGapMatrixRefusedError, match="not admitted authority"):
        m.evidence_citation(ref, kind="source_line", repository_root=REPO_ROOT)

    # Positive control: the same ref in a named_in role is accepted and carries its
    # classification, never raising.
    positive = m.named_in_citation(ref, repository_root=REPO_ROOT)
    assert positive["role"] == "named_in"
    assert positive["classification"] in ("CANDIDATE", "UNRESOLVED")
    assert positive["authority_admitted"] is False


def test_the_evidence_allowlist_is_structural_not_a_filename_denylist(tmp_path) -> None:
    # The untracked governing spec: refused in an evidence role, accepted in a criteria_source
    # role.
    spec_ref = f"{m.SPEC_FILENAME}:{m.SPEC_SECTION_TEN_LINES}"
    with pytest.raises(m.RuntimeGapMatrixRefusedError):
        m.evidence_citation(spec_ref, kind="spec_section", repository_root=REPO_ROOT)
    criteria_sourced = m.criteria_source_citation(spec_ref, repository_root=REPO_ROOT)
    assert criteria_sourced["classification"] in ("CANDIDATE", "UNRESOLVED")

    # A tracked, PUBLISHED path is accepted in all three roles.
    tracked_ref = "schemas/aa4_one_run_authorization.json"
    evidence = m.evidence_citation(
        tracked_ref, kind=m.ARTIFACT_PATH_CITATION_KIND, repository_root=REPO_ROOT
    )
    assert evidence["classification"] == "PUBLISHED"
    criteria_sourced_tracked = m.criteria_source_citation(tracked_ref, repository_root=REPO_ROOT)
    assert criteria_sourced_tracked["classification"] == "PUBLISHED"
    named_in_tracked = m.named_in_citation(tracked_ref, repository_root=REPO_ROOT)
    assert named_in_tracked["classification"] == "PUBLISHED"

    # A synthetic untracked file, created under tmp_path in its own scratch git repository, is
    # also refused in an evidence role -- the refusal is driven by classification, never by any
    # particular filename.
    scratch_repo = tmp_path / "scratch_repo"
    scratch_repo.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=scratch_repo, check=True)
    synthetic_name = "synthetic_untracked_file.txt"
    (scratch_repo / synthetic_name).write_text("synthetic", encoding="utf-8")
    with pytest.raises(m.RuntimeGapMatrixRefusedError):
        m.evidence_citation(
            synthetic_name, kind=m.ARTIFACT_PATH_CITATION_KIND, repository_root=scratch_repo
        )

    evidence_citation_source = inspect.getsource(m.evidence_citation)
    assert m.ROADMAP_DOCUMENT_PATH not in evidence_citation_source


def test_no_status_cites_the_roadmap_as_its_source() -> None:
    record = _load_runtime_gap_matrix()
    for gap in record["gaps"]:
        for criterion in gap["criteria"]:
            for citation in criterion["citations"]:
                if citation["role"] != "evidence":
                    continue
                assert citation["authority_admitted"] is True
                assert "Roadmap_2026-09-09" not in citation["ref"]
                assert "handoff.md" not in citation["ref"]


# ---------------------------------------------------------------------------------------------
# D18-11 step 2: every gap's status equals the rule applied to its own recorded vector.
# ---------------------------------------------------------------------------------------------


def test_every_gap_status_equals_the_rule_applied_to_its_own_vector() -> None:
    record = _load_runtime_gap_matrix()
    for gap in record["gaps"]:
        outcomes = tuple(criterion["outcome"] for criterion in gap["criteria"])
        recomputed = m.derive_gap_status(outcomes)
        assert recomputed["status"] == gap["status"]
        assert recomputed["arm"] == gap["status_arm"]


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 empty: a short vector is refused; an empty evidence set resolves NOT_SATISFIED.
# ---------------------------------------------------------------------------------------------


def test_a_short_vector_is_refused(monkeypatch) -> None:
    monkeypatch.delitem(m._FACT_FUNCTIONS, "G3-C3")
    with pytest.raises(KeyError):
        m.gap_outcome_vector(3, repository_root=REPO_ROOT)

    record = _load_runtime_gap_matrix()
    record["gaps"][2]["criteria"] = record["gaps"][2]["criteria"][:-1]
    problems = m._semantic_contradictions(record)
    assert any("differs from its declared count" in problem for problem in problems)


def test_an_empty_evidence_set_resolves_not_satisfied(tmp_path) -> None:
    scratch_repo = tmp_path / "scratch_repo"
    launcher_dir = scratch_repo / "src" / "hayes_verify"
    launcher_dir.mkdir(parents=True)
    (launcher_dir / "aa4_github_app_launcher.py").write_text(
        "def build_github_app_binding():\n    return {}\n", encoding="utf-8", newline="\n"
    )
    subprocess.run(["git", "init", "-q"], cwd=scratch_repo, check=True)
    # This repository's own ambient core.autocrlf can otherwise leave the working-tree copy
    # reading SOURCE_TRACKED_BUT_MODIFIED immediately after commit (a measured pitfall of this
    # tree, see MEMORY: "autocrlf LF-normalise needs index refresh") -- disabled for this
    # throwaway scratch repository only, never for the real repository.
    subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=scratch_repo, check=True)
    subprocess.run(["git", "add", "-A"], cwd=scratch_repo, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.email=demo0-scratch@example.invalid",
            "-c",
            "user.name=demo0-scratch",
            "commit",
            "-q",
            "-m",
            "seed",
        ],
        cwd=scratch_repo,
        check=True,
    )

    result = m.launcher_validates_authorization_before_credential(repository_root=scratch_repo)
    assert result["outcome"] == "NOT_SATISFIED"
    assert result["reason"]


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 adjacency: two gaps' criterion vectors are disjoint.
# ---------------------------------------------------------------------------------------------


def test_two_gaps_sharing_a_carrier_keep_disjoint_vectors() -> None:
    ids_by_gap: dict[int, set[str]] = {}
    for criterion in m.RUNTIME_GAP_CRITERIA:
        ids_by_gap.setdefault(criterion.gap_number, set()).add(criterion.criterion_id)
    gap_numbers = sorted(ids_by_gap)
    for left_index, left in enumerate(gap_numbers):
        for right in gap_numbers[left_index + 1 :]:
            assert ids_by_gap[left].isdisjoint(ids_by_gap[right])
    union_size = len({criterion_id for ids in ids_by_gap.values() for criterion_id in ids})
    assert union_size == sum(len(ids) for ids in ids_by_gap.values())

    record = _load_runtime_gap_matrix()
    carrier_files_by_gap: dict[int, set[str]] = {}
    vector_by_gap: dict[int, tuple] = {}
    for gap in record["gaps"]:
        files: set[str] = set()
        for criterion in gap["criteria"]:
            for citation in criterion["citations"]:
                if citation["kind"] == m.ARTIFACT_PATH_CITATION_KIND:
                    files.add(citation["ref"])
                elif "::" in citation["ref"]:
                    files.add(citation["ref"].split("::")[0])
        carrier_files_by_gap[gap["gap_number"]] = files
        vector_by_gap[gap["gap_number"]] = tuple(
            criterion["outcome"] for criterion in gap["criteria"]
        )

    for left in (1, 2, 3):
        for right in (1, 2, 3):
            if left < right and carrier_files_by_gap[left] & carrier_files_by_gap[right]:
                assert vector_by_gap[left] != vector_by_gap[right]


# ---------------------------------------------------------------------------------------------
# Edge REUSE-02 ordering: the matrix is reproducible and deterministically ordered.
# ---------------------------------------------------------------------------------------------


def test_the_matrix_is_reproducible_and_deterministically_ordered() -> None:
    first = m.build_runtime_gap_matrix(repository_root=REPO_ROOT)
    second = m.build_runtime_gap_matrix(repository_root=REPO_ROOT)
    assert first == second
    assert json.dumps(first, sort_keys=False) == json.dumps(second, sort_keys=False)

    assert [gap["gap_number"] for gap in first["gaps"]] == [1, 2, 3]
    for gap in first["gaps"]:
        declared_ids = [
            criterion.criterion_id
            for criterion in m.RUNTIME_GAP_CRITERIA
            if criterion.gap_number == gap["gap_number"]
        ]
        assert [criterion["criterion_id"] for criterion in gap["criteria"]] == declared_ids
        for criterion in gap["criteria"]:
            refs = [
                (citation["role"], citation["kind"], citation["ref"])
                for citation in criterion["citations"]
            ]
            assert refs == sorted(refs)


# ---------------------------------------------------------------------------------------------
# D18-12: gap 3 names the unperformed ruling without supplying one; an open ruling outcome can
# never reach RESOLVED.
# ---------------------------------------------------------------------------------------------


def test_gap_three_names_the_unperformed_ruling_without_supplying_one() -> None:
    ruling = m.unperformed_ruling_record(repository_root=REPO_ROOT)
    assert ruling["ruling_id"] == "D4-15"
    assert ruling["record_path"] == m.D4_15_RECORD_PATH
    assert ruling["ruling_status"] == "NOT_PERFORMED"
    assert ruling["re_presented_at"] == "Phase 6 GATE-02"
    assert "developer" in ruling["who_may_give_it"]

    record_path = REPO_ROOT / m.D4_15_RECORD_PATH
    text = record_path.read_text(encoding="utf-8")
    assert "RULING NOT PERFORMED" in text

    record = _load_runtime_gap_matrix()
    dumped = json.dumps(record).lower()
    assert "ruling given" not in dumped
    assert "ruling performed" not in dumped
    assert record["gaps"][2]["unperformed_ruling"]["ruling_status"] == "NOT_PERFORMED"


def test_an_open_ruling_outcome_can_never_reach_resolved() -> None:
    with_open = ("SATISFIED", "SATISFIED", "OPEN_PENDING_UNPERFORMED_RULING")
    derived_with_open = m.derive_gap_status(with_open)
    assert derived_with_open["status"] == "PARTIALLY_RESOLVED"
    assert derived_with_open["arm"] == "RULING_OPEN_CAPS_AT_PARTIAL"

    all_satisfied = ("SATISFIED", "SATISFIED", "SATISFIED")
    derived_all_satisfied = m.derive_gap_status(all_satisfied)
    assert derived_all_satisfied["status"] == "RESOLVED"
    assert derived_all_satisfied["arm"] == "ALL_SATISFIED"


# ---------------------------------------------------------------------------------------------
# D18-16: the absent candidate contracts are named but never fetched.
# ---------------------------------------------------------------------------------------------


def test_the_absent_candidate_contracts_are_named_but_not_fetched() -> None:
    records = m.absent_candidate_contract_records(repository_root=REPO_ROOT)
    assert len(records) == 2
    for record in records:
        assert record["classification"] == "UNRESOLVED"
        assert record["fetched"] is False
        assert record["not_fetched_reason"]
        assert record["named_in"]["role"] == "named_in"
        assert record["bearing_on_gaps"] == [1, 2]
        assert record["measured_at"]

    module_source = inspect.getsource(m).lower()
    for token in ("http", "urllib", "requests", "curl"):
        assert token not in module_source


# ---------------------------------------------------------------------------------------------
# Plan 18-05 Task 3 additions begin here (REUSE-03, D18-15/D18-16).
# ---------------------------------------------------------------------------------------------

CHECKPOINT_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "18-aa4-reuse-runtime-gap-classification"
    / "18-CHECKPOINT-D18-15.md"
)

_REUSE_MATRIX_PATH: Final[Path] = (
    REPO_ROOT / "generated" / "demo" / "demo_0_component_reuse_matrix.json"
)


def _load_component_reuse_matrix() -> dict:
    return json.loads(_REUSE_MATRIX_PATH.read_text(encoding="utf-8"))


def _citation_target_path(kind: str, ref: str) -> str:
    """The file-path half of a citation ref -- reuses `m._citation_path_for` (this module's own
    `test`/`source_line`/`spec_section`/`artifact_path` kinds) and falls back to `ref` unchanged
    for any kind it does not recognise (the reuse matrix uses the same kind vocabulary, but this
    keeps the helper honest about only ever narrowing a path, never guessing one)."""
    try:
        return m._citation_path_for(kind, ref)
    except m.RuntimeGapMatrixInvalidError:
        return ref


def test_published_candidate_separation_holds_across_the_derived_aa4_surface() -> None:
    """REUSE-03's own required check (D18-15, ruled 2026-09-12 -- see
    `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CHECKPOINT-D18-15.md`,
    `## Developer ruling (verbatim)`). The developer's ruling was a selection between two
    orchestrator-presented options, recorded there as such: Q1 kept D18-15's named adversary
    (`generated/aa4/d2-reviewer-authority-preparation/
    ems_aa4_release_approver_authority_1.0.0.candidate.json`), never substituting the
    `schemas/` path; Q2 AMENDED D18-15's invariant from "every member must classify `CANDIDATE`"
    to "no member is admitted as published authority" (`authority_admitted == False` for every
    member). This test asserts the amended wording -- never the original "must classify
    CANDIDATE" text, which the named adversary itself does not satisfy (it measures
    `UNRESOLVED`)."""
    assert CHECKPOINT_RECORD_PATH.is_file()
    ruling_text = CHECKPOINT_RECORD_PATH.read_text(encoding="utf-8")
    assert "RULING NOT PERFORMED" not in ruling_text.split("## Developer ruling (verbatim)")[1]

    derived = m.derive_aa4_candidate_surface(repository_root=REPO_ROOT)
    derived_paths = tuple(member["path"] for member in derived)
    assert derived_paths == m.DECLARED_AA4_CANDIDATE_SURFACE

    missing, unexpected = m.candidate_surface_drift(
        derived_paths, m.DECLARED_AA4_CANDIDATE_SURFACE
    )
    assert (missing, unexpected) == ((), ())

    for member in derived:
        assert member["authority_admitted"] is False

    # The developer's ruled adversary is a member, carrying its own real measured classification
    # -- never asserted to classify CANDIDATE, per the amended invariant.
    adversary_path = (
        "generated/aa4/d2-reviewer-authority-preparation/"
        "ems_aa4_release_approver_authority_1.0.0.candidate.json"
    )
    adversary = next(member for member in derived if member["path"] == adversary_path)
    assert adversary["classification"] == "UNRESOLVED"
    assert adversary["reason"] == "SOURCE_PATH_GITIGNORED"
    assert adversary["authority_admitted"] is False

    member_paths = {member["path"] for member in derived}

    # No member is cited as ADMITTED authority anywhere in either committed matrix -- REUSE-03's
    # own substance ("no AA4 candidate or proposed artifact is classified as published
    # authority"), never merely "no citation of any kind" (the reuse matrix, by D18-14's own
    # design, legitimately cites a CANDIDATE/UNRESOLVED carrier in an `evidence`-role citation
    # without that citation being admitted -- component 2, "reviewer authority", does exactly
    # this for both surface members it names).
    gap_record = _load_runtime_gap_matrix()
    for gap in gap_record["gaps"]:
        for criterion in gap["criteria"]:
            for citation in criterion["citations"]:
                if citation.get("authority_admitted") is not True:
                    continue
                cited_path = _citation_target_path(citation["kind"], citation["ref"])
                assert cited_path not in member_paths

    reuse_record = _load_component_reuse_matrix()
    for component in reuse_record["components"]:
        for citation in component.get("citations", []):
            if citation.get("authority_admitted") is not True:
                continue
            cited_path = _citation_target_path(citation["kind"], citation["ref"])
            assert cited_path not in member_paths
        superseded_by = component.get("superseded_by")
        if superseded_by:
            assert superseded_by not in member_paths


def test_published_candidate_surface_pin_fails_on_drift_in_both_directions() -> None:
    """Non-vacuity: `candidate_surface_drift` is a both-directions comparison, never a subset
    check. The removal arm is RED-observed and recorded in `18-RED-OBSERVATIONS.md` (§ D18-15) --
    the traceback pasted there comes from exactly this arm, run directly rather than under
    pytest, per `observe_candidate_surface_drift_red` below."""
    derived_paths = tuple(
        member["path"] for member in m.derive_aa4_candidate_surface(repository_root=REPO_ROOT)
    )

    # The real pair: no drift.
    missing, unexpected = m.candidate_surface_drift(
        derived_paths, m.DECLARED_AA4_CANDIDATE_SURFACE
    )
    assert (missing, unexpected) == ((), ())

    # "The declared list minus one member" (plan-mandated mutation): the removed member is still
    # present in the real derived surface, so it is reported `unexpected` -- a member that
    # disappears from the declaration without disappearing from the tree is drift, not a subset.
    shrunk_declared = m.DECLARED_AA4_CANDIDATE_SURFACE[1:]
    missing, unexpected = m.candidate_surface_drift(derived_paths, shrunk_declared)
    assert missing == ()
    assert unexpected == (m.DECLARED_AA4_CANDIDATE_SURFACE[0],)

    # The complementary direction: a declared member that vanishes from the derived surface (the
    # candidate "disappears", D18-15's own wording) is reported `missing`, never silently dropped.
    removed = m.DECLARED_AA4_CANDIDATE_SURFACE[0]
    missing, unexpected = m.candidate_surface_drift(
        tuple(p for p in derived_paths if p != removed), m.DECLARED_AA4_CANDIDATE_SURFACE
    )
    assert missing == (removed,)
    assert unexpected == ()

    # "The derived set plus a synthetic member" (plan-mandated mutation, D18-15's "a candidate
    # appears"): an in-memory-only path string, never written to disk -- `candidate_surface_drift`
    # is a pure path-string comparison and performs no filesystem I/O, so no synthetic
    # `*.candidate.json` fixture is created anywhere, under `tmp_path` or otherwise.
    synthetic = "generated/aa4/synthetic-not-a-real-file.candidate.json"
    missing, unexpected = m.candidate_surface_drift(
        derived_paths + (synthetic,), m.DECLARED_AA4_CANDIDATE_SURFACE
    )
    assert missing == ()
    assert unexpected == (synthetic,)


def observe_candidate_surface_drift_red() -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the candidate
    surface pin fire on a genuinely shrunk declared list, without catching the resulting
    exception. The traceback's final line is pasted into `18-RED-OBSERVATIONS.md`."""
    derived_paths = tuple(
        member["path"] for member in m.derive_aa4_candidate_surface(repository_root=REPO_ROOT)
    )
    shrunk_declared = m.DECLARED_AA4_CANDIDATE_SURFACE[1:]
    missing, unexpected = m.candidate_surface_drift(derived_paths, shrunk_declared)
    assert (missing, unexpected) == ((), ()), (
        f"candidate surface drifted after removing {m.DECLARED_AA4_CANDIDATE_SURFACE[0]!r} from "
        f"the declared list: missing={missing!r} unexpected={unexpected!r}"
    )


def test_published_candidate_separation_is_not_vacuous() -> None:
    """The derived surface is non-empty; it contains at least one `CANDIDATE` member and at least
    one `UNRESOLVED` member, so neither arm of the admission check passes by absence -- this
    phase's own Critical Finding is that a `*.candidate.json` filename is not itself a
    classification, and this surface's own members prove both real classifications are reachable
    without relying on that filename convention. Every AA4-governed-surface path OUTSIDE the
    declared surface classifies `PUBLISHED` or `ACTIVATED`, so the split is a partition of the AA4
    surface, never a hand-picked subset. Measured totals are asserted, not merely booleans, so a
    future drift reads as a number."""
    derived = m.derive_aa4_candidate_surface(repository_root=REPO_ROOT)
    assert len(derived) > 0, "the derived AA4 candidate surface is empty"

    classifications = {member["classification"] for member in derived}
    assert "CANDIDATE" in classifications, (
        f"no CANDIDATE member in a surface of {len(derived)}: {sorted(classifications)}"
    )
    assert "UNRESOLVED" in classifications, (
        f"no UNRESOLVED member in a surface of {len(derived)}: {sorted(classifications)}"
    )
    assert len(derived) == 5, f"expected exactly 5 measured members, found {len(derived)}"

    declared_set = frozenset(m.DECLARED_AA4_CANDIDATE_SURFACE)
    outside_count = 0
    non_partition: list[tuple[str, str]] = []
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(REPO_ROOT).as_posix()
        if not rel.startswith(m.AA4_SURFACE_PREFIXES):
            continue
        if rel in declared_set:
            continue
        outside_count += 1
        classified = m._classify_repository_path(rel, repository_root=REPO_ROOT)
        if classified["classification"] not in ("PUBLISHED", "ACTIVATED"):
            non_partition.append((rel, classified["classification"]))

    assert outside_count > 0, "no AA4-governed-surface path outside the declared surface at all"
    assert non_partition == [], (
        f"{len(non_partition)} of {outside_count} AA4-surface paths outside the declared "
        f"candidate surface are not PUBLISHED/ACTIVATED: {non_partition}"
    )


# ---------------------------------------------------------------------------------------------
# Plan 18-09 additions begin here (gap-closure: 18-REVIEW.md WR-01..WR-05, IN-01, and the
# 18-CLOSE-MEASUREMENTS.md section C6 G2-C1 reason/facts mismatch). Each test's docstring names
# the review finding it closes.
# ---------------------------------------------------------------------------------------------


def test_a_disclaiming_docstring_is_never_read_as_authorization_evidence() -> None:
    """Closes WR-01. `_function_code_text_excluding_comments_and_docstrings` must exclude a
    docstring's own text, so a function whose docstring merely disclaims an authorization check
    is never read as evidence that its code performs one; a function whose CODE (not a docstring)
    references both concepts still yields a hit."""
    disclaiming_source = (
        "def maybe_validate():\n"
        '    """Does NOT validate authorization before returning a token."""\n'
        "    return {}\n"
    )
    tree = ast.parse(disclaiming_source)
    func = tree.body[0]
    body_text = m._function_code_text_excluding_comments_and_docstrings(
        disclaiming_source, func
    ).lower()
    assert "authoriz" not in body_text
    assert "credential" not in body_text
    assert "token" not in body_text

    doing_source = (
        "def really_validates():\n"
        "    authorization_record = get_authorization()\n"
        "    return {'token': authorization_record}\n"
    )
    tree2 = ast.parse(doing_source)
    func2 = tree2.body[0]
    body_text2 = m._function_code_text_excluding_comments_and_docstrings(
        doing_source, func2
    ).lower()
    assert "authoriz" in body_text2
    assert "token" in body_text2


def test_a_credential_dict_returned_through_a_variable_is_detected() -> None:
    """Closes WR-02. `_returned_credential_value_keys` resolves a bare `return <name>` back to a
    dict literal assigned to that name -- a credential dict returned through a variable is
    detected; a function returning an unrelated variable yields nothing."""
    via_variable = "def issue():\n    cred = {'token': 'x'}\n    return cred\n"
    assert m._returned_credential_value_keys(via_variable) == ("token",)

    unrelated = (
        "def issue():\n"
        "    other = {'token': 'x'}\n"
        "    result = {'status': 'ok'}\n"
        "    return result\n"
    )
    assert m._returned_credential_value_keys(unrelated) == ()


def test_only_a_top_level_test_function_is_collectable(tmp_path) -> None:
    """Closes WR-04. `_test_is_collectable` searches `tree.body` only: the same name defined only
    inside another function, and only as a class method, both report not collectable; defined at
    module level it reports collectable."""
    nested = tmp_path / "test_nested.py"
    nested.write_text(
        "def outer():\n    def test_inner():\n        pass\n    return test_inner\n",
        encoding="utf-8",
    )
    assert m._test_is_collectable(nested, "test_inner") is False

    method = tmp_path / "test_method.py"
    method.write_text(
        "class TestThing:\n    def test_method_case(self):\n        pass\n",
        encoding="utf-8",
    )
    assert m._test_is_collectable(method, "test_method_case") is False

    top_level = tmp_path / "test_top.py"
    top_level.write_text("def test_top_level():\n    pass\n", encoding="utf-8")
    assert m._test_is_collectable(top_level, "test_top_level") is True


def test_an_annotation_only_typed_source_is_not_counted_as_combined() -> None:
    """Closes WR-05 (G2-C1 discovery-shared logic). A synthetic module whose combining function
    names one typed source only in a parameter annotation, and reaches a second typed source only
    through a same-module callee's own return annotation, reports exactly the second -- never the
    annotation-only one."""
    synthetic_source = (
        "from typing import NamedTuple\n\n"
        "class SourceA(NamedTuple):\n"
        "    value: str\n\n"
        "class SourceB(NamedTuple):\n"
        "    value: str\n\n"
        "def make_b() -> SourceB:\n"
        "    return SourceB(value='x')\n\n"
        "def combiner(a: SourceA):\n"
        "    b = make_b()\n"
        "    return b\n"
    )
    tree = ast.parse(synthetic_source)
    typed_source_classes = m._typed_source_classes(tree)
    assert typed_source_classes == ("SourceA", "SourceB")
    module_functions = m._module_top_level_functions(tree)
    combiner = module_functions["combiner"]
    combined_in = m._typed_sources_combined_in_function(
        combiner, typed_source_classes, module_functions
    )
    assert combined_in == ("SourceB",)


def test_a_discarded_call_result_is_not_counted_as_combined() -> None:
    """Closes GC-WR-02 (G2-C1/G2-C2's shared logic, also used by G2-C3's discovery step).
    `_typed_sources_combined_in_function` previously credited a same-module callee's
    return-annotation class whenever the callee was merely CALLED, never checking that the call's
    result was captured, inspected, or combined with anything. A bare expression statement
    `make_c()` whose result is discarded must not credit `SourceC`; the same call, captured by an
    assignment, must. `SourceA` is referenced directly in the body (not via the callee-indirection
    path this test targets) so both directions can be asserted against the same fixed baseline."""
    discarding_source = (
        "from typing import NamedTuple\n\n"
        "class SourceA(NamedTuple):\n"
        "    value: str\n\n"
        "class SourceC(NamedTuple):\n"
        "    value: str\n\n"
        "def make_c() -> SourceC:\n"
        "    return SourceC(value='x')\n\n"
        "def combiner():\n"
        "    exact_type_check = SourceA\n"
        "    make_c()\n"
        "    return exact_type_check\n"
    )
    tree = ast.parse(discarding_source)
    typed_source_classes = m._typed_source_classes(tree)
    assert typed_source_classes == ("SourceA", "SourceC")
    module_functions = m._module_top_level_functions(tree)
    combiner = module_functions["combiner"]
    combined_in = m._typed_sources_combined_in_function(
        combiner, typed_source_classes, module_functions
    )
    assert combined_in == ("SourceA",)

    capturing_source = discarding_source.replace("    make_c()\n", "    captured = make_c()\n")
    tree2 = ast.parse(capturing_source)
    typed_source_classes2 = m._typed_source_classes(tree2)
    module_functions2 = m._module_top_level_functions(tree2)
    combiner2 = module_functions2["combiner"]
    combined_in2 = m._typed_sources_combined_in_function(
        combiner2, typed_source_classes2, module_functions2
    )
    assert combined_in2 == ("SourceA", "SourceC")


def test_a_branch_reaching_the_sink_is_not_an_unpersisted_path() -> None:
    """Closes WR-05 (G3-C2). A synthetic `seal_blocked_run` whose every not-reached assignment
    shares its own branch body with a sink call yields no records; moving the sink call into the
    sibling branch yields one -- the coarser "whole enclosing if statement" rule this plan's own
    measurement records as wrong would find the sibling's sink call and wrongly report none."""
    same_branch = (
        "def seal_blocked_run():\n"
        "    if condition:\n"
        "        gate5_outcome_value = 'NOT_REACHED'\n"
        "        sink_result = _call_record_sink(record_sink, record)\n"
        "    else:\n"
        "        gate5_outcome_value = 'PASSED'\n"
    )
    assert m._unpersisted_blocked_run_paths(same_branch) == ()

    sibling_branch = (
        "def seal_blocked_run():\n"
        "    if condition:\n"
        "        gate5_outcome_value = 'NOT_REACHED'\n"
        "    else:\n"
        "        sink_result = _call_record_sink(record_sink, record)\n"
    )
    records = m._unpersisted_blocked_run_paths(sibling_branch)
    assert len(records) == 1
    assert records[0]["variable"] == "gate5_outcome_value"


def _assert_reason_names_exactly_combined_in(result: dict) -> None:
    combined = set(result["facts"]["combined_in"])
    reason = result["reason"]
    for name in combined:
        assert name in reason, (name, reason)
    for name in result["facts"]["typed_source_classes"]:
        if name in combined:
            continue
        assert name not in reason, (name, reason, combined)


def test_the_combined_typed_sources_reason_names_exactly_its_own_facts(tmp_path) -> None:
    """Closes the 18-CLOSE-MEASUREMENTS.md section C6 mismatch. Every typed-source class name
    appearing in G2-C1's `reason` string is a member of its own `facts["combined_in"]`, and every
    member appears in the reason -- asserted against the real repository and against a synthetic
    module whose combined pair differs, so this cannot pass by coincidence."""
    real_result = m.representation_carries_two_or_more_typed_sources(repository_root=REPO_ROOT)
    assert real_result["facts"]["combined_in"] == ["FrozenTargetBinding", "LiveEnvironmentSource"]
    _assert_reason_names_exactly_combined_in(real_result)

    scratch_repo = tmp_path / "scratch_repo"
    src_dir = scratch_repo / "src" / "hayes_verify"
    src_dir.mkdir(parents=True)
    (src_dir / "aa4_live_runtime.py").write_text(
        "from typing import NamedTuple\n\n"
        "class AlphaSource(NamedTuple):\n"
        "    value: str\n\n"
        "class BetaSource(NamedTuple):\n"
        "    value: str\n\n"
        "def build_ctrl039_runtime_binding(alpha, beta):\n"
        "    a = AlphaSource(value=alpha)\n"
        "    b = BetaSource(value=beta)\n"
        "    return {'a': a, 'b': b}\n",
        encoding="utf-8",
        newline="\n",
    )
    subprocess.run(["git", "init", "-q"], cwd=scratch_repo, check=True)
    subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=scratch_repo, check=True)
    subprocess.run(["git", "add", "-A"], cwd=scratch_repo, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.email=demo0-scratch@example.invalid",
            "-c",
            "user.name=demo0-scratch",
            "commit",
            "-q",
            "-m",
            "seed",
        ],
        cwd=scratch_repo,
        check=True,
    )
    synthetic_result = m.representation_carries_two_or_more_typed_sources(
        repository_root=scratch_repo
    )
    assert synthetic_result["facts"]["combined_in"] == ["AlphaSource", "BetaSource"]
    _assert_reason_names_exactly_combined_in(synthetic_result)


def _ast_ann_assign_segment(tree: ast.Module, source: str, name: str) -> str | None:
    node = next(
        (
            n
            for n in tree.body
            if isinstance(n, ast.AnnAssign)
            and isinstance(n.target, ast.Name)
            and n.target.id == name
        ),
        None,
    )
    if node is None:
        return None
    return ast.get_source_segment(source, node)


def test_the_pre_registration_commit_carries_the_frozen_yardstick_byte_for_byte() -> None:
    """Closes WR-03. `CRITERIA_PRE_REGISTRATION_COMMIT` resolves through
    `demo0_git_reader.read_blob_bytes_at` -- the sanctioned route, whose verb allowlist admits
    `cat-file` and does not admit `log` -- and the `ast` source segments of the five frozen
    declarations in that blob equal the current module's own, byte for byte. This is the
    executable enforcement of the phase's frozen-yardstick invariant: it fails if the
    pre-registered block drifts from the commit that pre-registered it, in either direction."""
    blob = demo0_git_reader.read_blob_bytes_at(
        m.CRITERIA_PRE_REGISTRATION_COMMIT,
        "src/hayes_verify/demo0_runtime_gap_matrix.py",
        repository_root=REPO_ROOT,
    )
    assert blob is not None
    historical_source = blob.decode("utf-8")
    historical_tree = ast.parse(historical_source)

    current_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_runtime_gap_matrix.py"
    current_source = current_path.read_text(encoding="utf-8")
    current_tree = ast.parse(current_source)

    for name in (
        "RUNTIME_GAP_CRITERIA",
        "GAP_STATUS_RULE",
        "GAP_STATUS_RULE_ARMS",
        "GAP_STATUSES",
        "RUNTIME_GAP_CRITERIA_DIGEST",
    ):
        historical_segment = _ast_ann_assign_segment(historical_tree, historical_source, name)
        current_segment = _ast_ann_assign_segment(current_tree, current_source, name)
        assert historical_segment is not None, name
        assert historical_segment == current_segment, name

    record = _load_runtime_gap_matrix()
    assert record["criteria_pre_registration_commit"] == m.CRITERIA_PRE_REGISTRATION_COMMIT


def test_the_aa4_surface_prefixes_match_the_component_reuse_matrix_module() -> None:
    """Closes IN-01. Both modules declare an identical `AA4_SURFACE_PREFIXES` tuple; pinned equal
    here so a future edit to one (for example, adding a fifth AA4 surface prefix) cannot silently
    leave the other module's governed-surface classification out of sync with its sibling."""
    assert m.AA4_SURFACE_PREFIXES == reuse_matrix.AA4_SURFACE_PREFIXES, (
        "hayes_verify.demo0_runtime_gap_matrix.AA4_SURFACE_PREFIXES diverged from "
        "hayes_verify.demo0_component_reuse_matrix.AA4_SURFACE_PREFIXES"
    )


def _write_counterfactual_tree(scratch_repo: Path) -> None:
    """Builds the plan's own eight-file counterfactual tree, following
    `test_an_empty_evidence_set_resolves_not_satisfied`'s scratch-git-repository idiom exactly,
    including `core.autocrlf false` for this throwaway repository only. The authorization schema
    is written but deliberately left untracked, so it classifies as not-admitted authority. The
    fixture copy of the D4-15 record carries no ruling language of any kind and, in particular,
    not the not-performed literal the real criterion reads -- nothing here supplies or implies a
    ruling on D4-15; the real record at `.planning/phases/04-run-orchestration/04-09-SUMMARY.md`
    is never touched."""
    src_dir = scratch_repo / "src" / "hayes_verify"
    src_dir.mkdir(parents=True)
    tests_dir = scratch_repo / "tests"
    tests_dir.mkdir(parents=True)
    schema_dir = scratch_repo / "schemas"
    schema_dir.mkdir(parents=True)
    summary_dir = scratch_repo / ".planning" / "phases" / "04-run-orchestration"
    summary_dir.mkdir(parents=True)

    (src_dir / "aa4_github_app_launcher.py").write_text(
        "def check_before_issuing():\n"
        "    authorization_state = True\n"
        "    credential_hint = 'token'\n"
        "    return {\n"
        "        'authorization_state': authorization_state,\n"
        "        'credential_hint': credential_hint,\n"
        "    }\n"
        "\n\n"
        "def issue_credential():\n"
        "    cred = {'token': 'abc123'}\n"
        "    return cred\n",
        encoding="utf-8",
        newline="\n",
    )
    (schema_dir / "aa4_one_run_authorization.json").write_text(
        "{}\n", encoding="utf-8", newline="\n"
    )
    (src_dir / "aa4_live_runtime.py").write_text(
        "from typing import NamedTuple\n\n"
        "class LoneSource(NamedTuple):\n"
        "    value: str\n\n"
        "def build_ctrl039_runtime_binding(source: LoneSource):\n"
        "    detail = {'value': source.value}\n"
        "    return detail\n",
        encoding="utf-8",
        newline="\n",
    )
    (src_dir / "stream_adapter_counterfactual.py").write_text(
        "from typing import NamedTuple\n\n"
        "class AlphaSource(NamedTuple):\n"
        "    value: str\n\n"
        "class BetaSource(NamedTuple):\n"
        "    value: str\n\n"
        "def combine(alpha, beta):\n"
        "    a = AlphaSource(value=alpha)\n"
        "    b = BetaSource(value=beta)\n"
        "    return {'a': a, 'b': b}\n",
        encoding="utf-8",
        newline="\n",
    )
    (tests_dir / "test_aa4_run_orchestration_purity.py").write_text(
        "def test_sink_module_is_the_only_writer_in_phase_four():\n    assert True\n",
        encoding="utf-8",
        newline="\n",
    )
    (src_dir / "aa4_run_orchestration.py").write_text(
        "def seal_blocked_run():\n    return {'state': 'BLOCKED'}\n",
        encoding="utf-8",
        newline="\n",
    )
    (tests_dir / "test_d8_closure_checkpoint_d4_15.py").write_text(
        "def test_the_real_phase_six_summary_records_no_ruling_on_this_judgement():\n"
        "    assert True\n",
        encoding="utf-8",
        newline="\n",
    )
    (summary_dir / "04-09-SUMMARY.md").write_text(
        "# Counterfactual fixture -- not a real governance record\n",
        encoding="utf-8",
        newline="\n",
    )

    subprocess.run(["git", "init", "-q"], cwd=scratch_repo, check=True)
    # See MEMORY: "autocrlf LF-normalise needs index refresh" -- disabled for this throwaway
    # scratch repository only, never for the real repository.
    subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=scratch_repo, check=True)
    tracked_relpaths = [
        "src/hayes_verify/aa4_github_app_launcher.py",
        "src/hayes_verify/aa4_live_runtime.py",
        "src/hayes_verify/stream_adapter_counterfactual.py",
        "src/hayes_verify/aa4_run_orchestration.py",
        "tests/test_aa4_run_orchestration_purity.py",
        "tests/test_d8_closure_checkpoint_d4_15.py",
        ".planning/phases/04-run-orchestration/04-09-SUMMARY.md",
    ]
    subprocess.run(["git", "add", *tracked_relpaths], cwd=scratch_repo, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.email=demo0-scratch@example.invalid",
            "-c",
            "user.name=demo0-scratch",
            "commit",
            "-q",
            "-m",
            "counterfactual seed",
        ],
        cwd=scratch_repo,
        check=True,
    )


def test_every_fact_function_reaches_its_opposite_outcome_on_a_counterfactual_tree(
    tmp_path,
) -> None:
    """The systematic form of the single check CR-1's `M18-28` introduced: every one of the nine
    declared criteria is proved able to reach its opposite outcome from repository state, not
    merely from a forced outcome value -- the class of defect that let CR-1's tautology survive
    twenty-seven mutants. Against the real repository every criterion reports its recorded
    outcome; against one scratch repository built to contradict each criterion, every criterion
    reports a different outcome. The fixture copy of the D4-15 record exists only inside this
    throwaway `tmp_path` directory, the real record is never written, and nothing here supplies
    or implies a ruling on D4-15."""
    real_outcomes = {
        criterion.criterion_id: m.criterion_outcome(criterion, repository_root=REPO_ROOT)[
            "outcome"
        ]
        for criterion in m.RUNTIME_GAP_CRITERIA
    }
    expected_real = {
        "G1-C1": "NOT_SATISFIED",
        "G1-C2": "NOT_SATISFIED",
        "G1-C3": "SATISFIED",
        "G2-C1": "SATISFIED",
        "G2-C2": "SATISFIED",
        "G2-C3": "SATISFIED",
        "G3-C1": "SATISFIED",
        "G3-C2": "NOT_SATISFIED",
        "G3-C3": "OPEN_PENDING_UNPERFORMED_RULING",
    }
    assert real_outcomes == expected_real

    scratch_repo = tmp_path / "scratch_repo"
    _write_counterfactual_tree(scratch_repo)

    counterfactual_outcomes = {
        criterion.criterion_id: m.criterion_outcome(criterion, repository_root=scratch_repo)[
            "outcome"
        ]
        for criterion in m.RUNTIME_GAP_CRITERIA
    }
    expected_counterfactual = {
        "G1-C1": "SATISFIED",
        "G1-C2": "SATISFIED",
        "G1-C3": "NOT_SATISFIED",
        "G2-C1": "NOT_SATISFIED",
        "G2-C2": "NOT_SATISFIED",
        "G2-C3": "NOT_SATISFIED",
        "G3-C1": "NOT_SATISFIED",
        "G3-C2": "SATISFIED",
        "G3-C3": "NOT_SATISFIED",
    }
    assert counterfactual_outcomes == expected_counterfactual

    for criterion_id, real_outcome in real_outcomes.items():
        assert counterfactual_outcomes[criterion_id] != real_outcome, criterion_id

    scratch_summary = (
        scratch_repo / ".planning" / "phases" / "04-run-orchestration" / "04-09-SUMMARY.md"
    )
    assert "RULING NOT PERFORMED" not in scratch_summary.read_text(encoding="utf-8")
    real_summary = REPO_ROOT / m.D4_15_RECORD_PATH
    assert "RULING NOT PERFORMED" in real_summary.read_text(encoding="utf-8")
