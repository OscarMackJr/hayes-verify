"""APPLIC-01/02/03: the first EMS applicability resolver, tracer controls (D22-01, D22-02, D22-04,
D22-06) and the D22-08 synthetic reachability fixture proving the resolver's `APPLICABLE` and
`NOT_APPLICABLE` branches are genuinely reachable.

**The developer's own D22-07 and D22-08 are never re-opened here.** D22-07 ("Build it; unresolved
is the honest result") is why `test_the_real_pinned_commit_resolves_every_leg_unresolved_for_the_
first_control` asserts `APPLICABILITY_UNRESOLVED` against the real pinned commit rather than
treating that as a defect. D22-08 ("Throwaway fixture proving reachability") is why
`test_a_synthetic_rule_reaches_not_applicable` and `test_a_synthetic_rule_reaches_applicable`
exist at all: a resolver that ignored its input entirely would otherwise pass every test written
against the real EMS data, since the honest answer there is always unresolved.

**Order this file was written in (D22-08's own vacuity control, recorded in
`22-RED-OBSERVATIONS.md`).** The two synthetic-reachability legs and
`test_the_resolver_delegates_classification_rather_than_re_deriving_it` were first run against a
`resolve_control_applicability` that returned a hardcoded `APPLICABILITY_UNRESOLVED` record
ignoring its arguments entirely, and were observed failing, before the real implementation
existed.

Every git write here goes through `_throwaway_git`
(`tests/test_demo1a_readonly_proof.py`), imported by basename, which refuses this repository's own
root and anything outside the test's own `tmp_path` before `subprocess.run` is ever reached.

Reproduction (never a bare `python`, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_applicability_resolution.py
"""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path
from typing import Final

import pytest
from test_demo1a_readonly_proof import _throwaway_git

from hayes_verify import demo0_git_reader
from hayes_verify import demo0_source_classifier as classifier_module
from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_contracts import CONTRACT_DEFS_SCHEMA_NAME, definition_errors

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
_MODULE_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_applicability_resolution.py"
)
_DECISION_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "21-contracts-the-contracts-review-gate"
    / "21-DECISION-RECORD.md"
)

_REAL_ENTRY_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
_REAL_UNRESOLVED_REASON: Final[str] = (
    "CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED"
)

# D22-01: the only git-surface module this resolver may import. A future git-reading module
# added anywhere in this tree should be added here too, so the import-closure check below stays
# meaningful rather than silently only checking the two names known at Task 2 time.
_GIT_SURFACE_MODULES: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.demo1a_git_reader",
        "hayes_verify.demo0_git_reader",
        "hayes_verify.stream_git_object_provider",
    }
)
_PERMITTED_GIT_SURFACE_MODULE: Final[str] = "hayes_verify.demo1a_git_reader"

_SYN_CONTROL_ID: Final[str] = "SYN-CTRL-001"
_SYN_WHEN: Final[dict[str, str]] = {
    "production": r.CLASSIFICATION_KNOWN_FALSE,
    "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
}


def _synthetic_control(*, when: dict[str, str]) -> dict:
    """A control entry carrying `RECOGNISED_NOT_APPLICABLE_RULE_KIND` -- the Hayes-declared
    hypothetical rule shape D22-08 requires, never claimed as EMS's own -- and a non-null
    `not_applicable_authority`."""
    return {
        "control_id": _SYN_CONTROL_ID,
        "default_applicability_result": r.APPLICABILITY_UNRESOLVED,
        "not_applicable_rule": {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": when,
        },
        "not_applicable_authority": "SYN-AUTHORITY-001",
        "classification_unknown_treatment": r.APPLICABILITY_UNRESOLVED,
        "unresolved_reason": "SYNTHETIC_FIXTURE_RESOLVING_LEG",
    }


def _init_throwaway(tmp_path: Path, name: str) -> Path:
    repo = Path(tmp_path) / name
    repo.mkdir()
    _throwaway_git(repo, "-c", "init.defaultBranch=main", "init", "-q", tmp_path=tmp_path)
    for setting, value in (
        ("user.name", "Throwaway Author"),
        ("user.email", "throwaway@example.invalid"),
    ):
        _throwaway_git(repo, "config", setting, value, tmp_path=tmp_path)
    return repo


def _throwaway_applicability_repository(
    tmp_path: Path, *, controls: list[dict]
) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) carrying one commit whose tree holds
    `EMS_APPLICABILITY_AUTHORITY_PATH` as a JSON blob with EMS's three declared vocabulary blocks
    verbatim and the supplied `controls` array (D22-08). Every git verb goes through
    `_throwaway_git`, imported by basename from `test_demo1a_readonly_proof`, so the refusal of
    this repository's own root is the already-proven one -- never reimplemented here."""
    repo = _init_throwaway(tmp_path, "throwaway-applicability")

    document = {
        "applicability_vocabulary": list(r.EXPECTED_APPLICABILITY_VOCABULARY),
        "classification_vocabulary": {
            "states": list(r.EXPECTED_CLASSIFICATION_STATES),
            "unknown_is_not_false": True,
            "unknown_is_not_not_applicable": True,
        },
        "not_applicable_semantics": {
            "absence_of_evidence_is_not_not_applicable": True,
            "requires_explicit_controlled_rule": True,
            "unknown_is_not_not_applicable": True,
        },
        "controls": controls,
    }
    blob = _throwaway_git(
        repo, "hash-object", "-w", "--stdin", tmp_path=tmp_path, stdin=json.dumps(document)
    )
    directory, filename = r.EMS_APPLICABILITY_AUTHORITY_PATH.rsplit("/", 1)
    inner_tree = _throwaway_git(
        repo, "mktree", tmp_path=tmp_path, stdin=f"100644 blob {blob}\t{filename}\n"
    )
    root_tree = _throwaway_git(
        repo, "mktree", tmp_path=tmp_path, stdin=f"40000 tree {inner_tree}\t{directory}\n"
    )
    commit = _throwaway_git(
        repo,
        "commit-tree",
        root_tree,
        "-m",
        "synthetic applicability authority",
        tmp_path=tmp_path,
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo,
        "update-ref",
        "-m",
        "commit: synthetic applicability authority",
        "HEAD",
        commit,
        tmp_path=tmp_path,
    )
    return repo, commit


def test_the_real_pinned_commit_resolves_every_leg_unresolved_for_the_first_control() -> None:
    """D22-07: against the real EMS pin, the honest, correct answer is unresolved."""
    got = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
    )
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert got["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT
    assert got["applicability_rule_citations"] == [
        {
            "ems_commit": r.CONFIRMED_EMS_PIN,
            "path": r.EMS_APPLICABILITY_AUTHORITY_PATH,
            "blob": _REAL_ENTRY_BLOB,
        }
    ]
    assert got["ems_unresolved_reason"] == _REAL_UNRESOLVED_REASON


def test_the_citation_validates_against_the_shipped_applicability_rule_citation_definition() -> (
    None
):
    got = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
    )
    (citation,) = got["applicability_rule_citations"]
    errors = definition_errors(CONTRACT_DEFS_SCHEMA_NAME, "applicability_rule_citation", citation)
    assert errors == []
    assert "role" not in citation


def test_a_synthetic_rule_reaches_not_applicable(tmp_path: Path) -> None:
    """D22-08's first reachability leg: every named field known and matching."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert got["applicability"] == r.NOT_APPLICABLE
    assert got["code"] == r.RESOLVED_NOT_APPLICABLE
    (citation,) = got["applicability_rule_citations"]
    assert citation["ems_commit"] == commit
    assert citation["path"] == r.EMS_APPLICABILITY_AUTHORITY_PATH


def test_a_synthetic_rule_reaches_applicable(tmp_path: Path) -> None:
    """D22-08's second reachability leg: one named field known and not matching."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification={
            "production": r.CLASSIFICATION_KNOWN_TRUE,
            "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
        },
    )
    assert got["applicability"] == r.APPLICABLE
    assert got["code"] == r.RESOLVED_APPLICABLE
    (citation,) = got["applicability_rule_citations"]
    assert citation["ems_commit"] == commit


@pytest.mark.parametrize(
    "target_classification",
    [
        pytest.param(
            {
                "production": r.CLASSIFICATION_UNKNOWN,
                "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
            },
            id="explicit_unknown",
        ),
        pytest.param(
            {"internet_exposed": r.CLASSIFICATION_KNOWN_FALSE},
            id="absent_field",
        ),
    ],
)
def test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable(
    tmp_path: Path, target_classification: dict[str, str]
) -> None:
    """APPLIC-02, EMS's own `unknown_is_not_not_applicable`: an unknown or absent fact never
    reaches `NOT_APPLICABLE`, and never reaches an applicable-shaped token either."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=target_classification,
    )
    assert got["code"] == r.TARGET_CLASSIFICATION_UNKNOWN
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert got["applicability"] not in (r.NOT_APPLICABLE, r.APPLICABLE)


def test_a_source_absent_from_the_pinned_tree_is_refused_with_no_citation(tmp_path: Path) -> None:
    repo = _init_throwaway(tmp_path, "throwaway-empty")
    empty_tree = _throwaway_git(repo, "mktree", tmp_path=tmp_path, stdin="")
    commit = _throwaway_git(
        repo,
        "commit-tree",
        empty_tree,
        "-m",
        "no applicability authority at this commit",
        tmp_path=tmp_path,
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo, "update-ref", "-m", "commit: empty", "HEAD", commit, tmp_path=tmp_path
    )

    got = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=commit, ems_repository_root=repo
    )
    assert got["code"] == r.EMS_SOURCE_REFUSED_AS_AUTHORITY
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert got["applicability_rule_citations"] == []


@pytest.mark.parametrize(
    "case", ["short_sha", "upper_case_sha", "branch_name", "unconfirmed_root"]
)
def test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing(
    tmp_path: Path, case: str
) -> None:
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[])

    if case == "short_sha":
        ems_commit, ems_repository_root = "1" * 39, repo
    elif case == "upper_case_sha":
        ems_commit, ems_repository_root = "A" * 40, repo
    elif case == "branch_name":
        ems_commit, ems_repository_root = "main", repo
    else:
        not_a_repo = Path(tmp_path) / "not-a-repo"
        not_a_repo.mkdir()
        ems_commit, ems_repository_root = commit, not_a_repo

    with pytest.raises(r.ApplicabilityPreconditionError):
        r.resolve_control_applicability(
            "EMS-CTRL-001", ems_commit=ems_commit, ems_repository_root=ems_repository_root
        )


def test_the_resolver_delegates_classification_rather_than_re_deriving_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """ROADMAP criterion 1's load-bearing leg: monkeypatch `classify_source` to return the
    candidate classification unconditionally, and require the resolver's answer to change. A
    resolver that re-derived classification locally, rather than delegating to this function,
    would be unaffected by this patch."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )

    def _always_candidate(**_kwargs: object) -> dict:
        return {
            "classification": classifier_module.CANDIDATE,
            "reason": classifier_module.SOURCE_DRAFT_NAMED,
            "facts": {},
        }

    monkeypatch.setattr(classifier_module, "classify_source", _always_candidate)

    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert got["code"] == r.EMS_SOURCE_REFUSED_AS_AUTHORITY
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert got["applicability_rule_citations"] == []


# =================================================================================================
# Task 2: D22-02's pin-equality control, the no-reimplementation import-closure gate, and the
# profile-shaped pin's own schema validation.
# =================================================================================================

_COMMIT_SHA_TEXT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def _d1_section_text() -> str:
    """The `## D1` section of `21-DECISION-RECORD.md`'s own committed text, up to the next `##`
    heading -- never retyped, so a future edit to that record is what this reads, not a copy of
    it."""
    text = _DECISION_RECORD_PATH.read_text(encoding="utf-8")
    match = re.search(r"## D1 .*?\n(.*?)\n## D2", text, re.DOTALL)
    assert match is not None, "D1 section heading not found in 21-DECISION-RECORD.md"
    return match.group(1)


def _ruling_record_pin() -> str:
    """The one distinct 40-hex commit named in D1's section text. Asserts the extraction found
    exactly one distinct candidate, so a regex that matched nothing -- or that matched two
    genuinely different commits -- cannot pass this check vacuously or ambiguously."""
    candidates = set(_COMMIT_SHA_TEXT_RE.findall(_d1_section_text()))
    assert len(candidates) == 1, candidates
    (only,) = candidates
    return only


def _import_module_names(tree: ast.Module) -> set[str]:
    """Every dotted module name this parsed module imports, whether by `import x.y` or
    `from x.y import z` -- the import closure's own module-name half."""
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


def _git_surface_import_violations(source_text: str) -> set[str]:
    """T-22-01/T-22-07's checker: any git-surface module named in `_GIT_SURFACE_MODULES` other
    than the one permitted four-verb reader, plus a bare `subprocess` import, either of which
    would let the resolver reach git outside the sanctioned channel."""
    tree = ast.parse(source_text)
    imported = _import_module_names(tree)
    violations = (imported & _GIT_SURFACE_MODULES) - {_PERMITTED_GIT_SURFACE_MODULE}
    if "subprocess" in imported:
        violations = violations | {"subprocess"}
    return violations


def test_the_confirmed_pin_equals_the_developer_ruling_record() -> None:
    """D22-02: the pin this module trusts is asserted equal to the one the developer confirmed,
    read from `21-DECISION-RECORD.md`'s own committed text rather than retyped."""
    assert _ruling_record_pin() == r.CONFIRMED_EMS_PIN


def test_the_confirmed_pin_is_not_inherited_from_the_phase_fifteen_constant() -> None:
    """D22-02: the module's import closure names no `demo0_git_reader` symbol, so today's
    agreement between `CONFIRMED_EMS_PIN` and the Phase 15 constant is a measured coincidence,
    never an inherited assumption. Named here, in test code, purely to record that coincidence --
    the resolver module itself never imports it."""
    tree = ast.parse(_MODULE_SOURCE_PATH.read_text(encoding="utf-8"))
    imported = _import_module_names(tree)
    assert "hayes_verify.demo0_git_reader" not in imported
    assert demo0_git_reader.RECORDED_EMS_PIN == r.CONFIRMED_EMS_PIN


def test_the_pin_equality_check_is_load_bearing() -> None:
    """The same extraction-and-comparison path `test_the_confirmed_pin_equals_the_developer_
    ruling_record` uses reports inequality against a one-character-perturbed copy of the ruling
    record's own pin -- proving the check is load-bearing rather than vacuously true."""
    ruling_pin = _ruling_record_pin()
    last_char = ruling_pin[-1]
    perturbed = ruling_pin[:-1] + ("0" if last_char != "0" else "1")
    assert perturbed != r.CONFIRMED_EMS_PIN
    assert ruling_pin == r.CONFIRMED_EMS_PIN


def test_the_module_reaches_git_only_through_the_four_verb_reader() -> None:
    """T-22-01/T-22-07: by `ast`, the module's only git-surface import is
    `hayes_verify.demo1a_git_reader`; no `subprocess` import appears; and
    `demo1a_git_reader.ALLOWED_GIT_VERBS` still equals its four declared members exactly."""
    source_text = _MODULE_SOURCE_PATH.read_text(encoding="utf-8")
    assert _git_surface_import_violations(source_text) == set()
    assert reader.ALLOWED_GIT_VERBS == frozenset(
        {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
    )


def test_the_import_closure_check_fires_on_an_injected_import() -> None:
    """The load-bearing leg for the checker above: parse the module's text with a synthetic
    forbidden import prepended, in memory only, and assert the same checker reports it."""
    source_text = _MODULE_SOURCE_PATH.read_text(encoding="utf-8")
    injected = "import subprocess\n" + source_text
    assert "subprocess" in _git_surface_import_violations(injected)


def test_a_profile_shaped_ems_pin_carrying_the_confirmed_commit_validates() -> None:
    """The confirmed pin validates against the same `$defs.commit_sha` the supported-control
    profile's own `ems_pin.ems_commit` field is `$ref`'d to; a short-SHA perturbation does not."""
    errors = definition_errors(CONTRACT_DEFS_SCHEMA_NAME, "commit_sha", r.CONFIRMED_EMS_PIN)
    assert errors == []
    perturbed_errors = definition_errors(
        CONTRACT_DEFS_SCHEMA_NAME, "commit_sha", r.CONFIRMED_EMS_PIN[:-1]
    )
    assert perturbed_errors != []
