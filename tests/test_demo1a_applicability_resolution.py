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
import collections
import copy
import hashlib
import itertools
import json
import re
from collections.abc import Callable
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
# Plan 22-06 (CR-01): the one recognised authority shape, Hayes-declared and hypothetical like the
# rule kind. A bare string -- the fixture's authority before 22-06 -- now refuses as unrecognised.
_SYN_AUTHORITY: Final[dict[str, str]] = {
    "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
    "authority_ref": "SYN-AUTHORITY-001",
}


def _synthetic_control(*, when: dict[str, str]) -> dict:
    """A control entry carrying `RECOGNISED_NOT_APPLICABLE_RULE_KIND` -- the Hayes-declared
    hypothetical rule shape D22-08 requires, never claimed as EMS's own -- and a
    `not_applicable_authority` in the one recognised shape, `_SYN_AUTHORITY` (plan 22-06)."""
    return {
        "control_id": _SYN_CONTROL_ID,
        "default_applicability_result": r.APPLICABILITY_UNRESOLVED,
        "not_applicable_rule": {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": when,
        },
        "not_applicable_authority": dict(_SYN_AUTHORITY),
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


# A monotonic counter, so a test that builds several throwaway repositories under the same
# `tmp_path` (the precedence proof, the resolution-code sweep) never collides two `mkdir`s on the
# same directory name.
_REPO_NAME_COUNTER: Final = itertools.count()

# A sentinel meaning "delete this key from the document" for `document_overrides` below --
# distinct from a supplied value of `None`, which is itself a value a perturbed document can
# legitimately carry.
_OMIT: Final[object] = object()


def _valid_document(*, controls: list[dict]) -> dict:
    """EMS's three declared vocabulary blocks, verbatim (D22-08), plus the supplied `controls`
    array -- the same document shape `_throwaway_applicability_repository` writes to a git blob,
    built here in memory with no repository at all for a direct call to `applicability_refusal` or
    `ems_semantics_problems`. Kept as the one place this shape is spelled, so a low-level unit test
    and an end-to-end test through a throwaway repository never drift apart."""
    return {
        "applicability_vocabulary": list(r.EXPECTED_APPLICABILITY_VOCABULARY),
        "classification_vocabulary": {
            # Plan 22-06 (WR-01, WR-07): the declared field list, as the real document carries it.
            "fields": list(_EMS_PREREQUISITE_FIELD_NAMES),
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


def _throwaway_repository_with_registry_blob(
    tmp_path: Path, *, name: str, content: bytes
) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) carrying one commit whose tree holds
    `EMS_APPLICABILITY_AUTHORITY_PATH` as a blob with exactly `content` as its bytes -- valid JSON,
    malformed JSON, or bytes that are not valid UTF-8 at all. The blob is written from a scratch
    file under `tmp_path`, read by `git hash-object -w --`, rather than through `_throwaway_git`'s
    `stdin` parameter: `stdin` is typed `str` and is encoded with a strict `.encode("utf-8")`
    inside that helper, so every python `str` it carries always round-trips to valid UTF-8 bytes --
    it cannot carry genuinely invalid UTF-8. Writing a plain scratch file is not a git operation
    and needs no `_throwaway_git` wrapper; only the `hash-object` invocation that reads it does,
    and that one goes through `_throwaway_git` exactly like every other git write here."""
    repo = _init_throwaway(tmp_path, name)
    scratch = Path(tmp_path) / f"{name}-registry-blob.bin"
    scratch.write_bytes(content)
    blob = _throwaway_git(repo, "hash-object", "-w", "--", str(scratch), tmp_path=tmp_path)
    directory, filename = r.EMS_APPLICABILITY_AUTHORITY_PATH.rsplit("/", 1)
    inner_tree = _throwaway_git(
        repo, "mktree", tmp_path=tmp_path, stdin=f"100644 blob {blob}\t{filename}\n"
    )
    root_tree = _throwaway_git(
        repo, "mktree", tmp_path=tmp_path, stdin=f"40000 tree {inner_tree}\t{directory}\n"
    )
    commit = _throwaway_git(
        repo, "commit-tree", root_tree, "-m", f"{name} registry blob", tmp_path=tmp_path
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(
        repo, "update-ref", "-m", f"commit: {name}", "HEAD", commit, tmp_path=tmp_path
    )
    return repo, commit


def _throwaway_empty_repository(tmp_path: Path, *, name: str) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) with an empty tree at its one commit -- the
    registry path is absent entirely."""
    repo = _init_throwaway(tmp_path, name)
    empty_tree = _throwaway_git(repo, "mktree", tmp_path=tmp_path, stdin="")
    commit = _throwaway_git(
        repo, "commit-tree", empty_tree, "-m", f"{name} empty tree", tmp_path=tmp_path
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(repo, "update-ref", "-m", f"commit: {name}", "HEAD", commit, tmp_path=tmp_path)
    return repo, commit


def _throwaway_applicability_repository(
    tmp_path: Path, *, controls: list[dict], document_overrides: dict[str, object] | None = None
) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) carrying one commit whose tree holds
    `EMS_APPLICABILITY_AUTHORITY_PATH` as a JSON blob with EMS's three declared vocabulary blocks
    verbatim and the supplied `controls` array (D22-08), unless `document_overrides` replaces or
    (via the `_OMIT` sentinel) removes a top-level key -- plan 22-02's semantics-block legs use
    this to perturb exactly one declared block at a time. Every git verb goes through
    `_throwaway_git`, imported by basename from `test_demo1a_readonly_proof`, so the refusal of
    this repository's own root is the already-proven one -- never reimplemented here."""
    document = _valid_document(controls=controls)
    for key, value in (document_overrides or {}).items():
        if value is _OMIT:
            document.pop(key, None)
        else:
            document[key] = value
    content = json.dumps(document).encode("utf-8")
    name = f"throwaway-applicability-{next(_REPO_NAME_COUNTER)}"
    return _throwaway_repository_with_registry_blob(tmp_path, name=name, content=content)


def _throwaway_repository_with_registry_entry(
    tmp_path: Path,
    *,
    name: str,
    mode: str,
    object_type: str,
    object_id: str | None = None,
    content: bytes | None = None,
) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) whose one commit holds a `registry` tree
    with one entry at `EMS_APPLICABILITY_AUTHORITY_PATH`'s file name, of the given tree-entry
    `mode` and `object_type` (plan 22-07, WR-04 and WR-05). The entry names `object_id` as given
    -- a synthetic id that may be absent from the store (override 4) -- or, when `content` is
    supplied instead, the blob `git hash-object -w` writes for those bytes. The `registry` tree is
    built with `mktree --missing`, so the object it names need not exist. Every git verb goes
    through `_throwaway_git`."""
    assert (object_id is None) != (content is None), "supply exactly one of object_id, content"
    repo = _init_throwaway(tmp_path, name)
    if content is not None:
        scratch = Path(tmp_path) / f"{name}-registry-entry.bin"
        scratch.write_bytes(content)
        object_id = _throwaway_git(repo, "hash-object", "-w", "--", str(scratch), tmp_path=tmp_path)
    directory, filename = r.EMS_APPLICABILITY_AUTHORITY_PATH.rsplit("/", 1)
    inner_tree = _throwaway_git(
        repo,
        "mktree",
        "--missing",
        tmp_path=tmp_path,
        stdin=f"{mode} {object_type} {object_id}\t{filename}\n",
    )
    root_tree = _throwaway_git(
        repo, "mktree", tmp_path=tmp_path, stdin=f"40000 tree {inner_tree}\t{directory}\n"
    )
    commit = _throwaway_git(
        repo, "commit-tree", root_tree, "-m", f"{name} registry entry", tmp_path=tmp_path
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(repo, "update-ref", "-m", f"commit: {name}", "HEAD", commit, tmp_path=tmp_path)
    return repo, commit


def _throwaway_repository_with_missing_registry_tree(
    tmp_path: Path, *, name: str, tree_id: str
) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` (T-1-11) whose one commit's root tree names a
    `registry` subtree by the synthetic `tree_id`, absent from the store (plan 22-07, WR-04). The
    root tree is built with `mktree --missing`; the commit and its root tree both exist, so the
    pin resolves and only the walk below the root fails. Every git verb goes through
    `_throwaway_git`."""
    repo = _init_throwaway(tmp_path, name)
    directory = r.EMS_APPLICABILITY_AUTHORITY_PATH.split("/", 1)[0]
    root_tree = _throwaway_git(
        repo,
        "mktree",
        "--missing",
        tmp_path=tmp_path,
        stdin=f"40000 tree {tree_id}\t{directory}\n",
    )
    commit = _throwaway_git(
        repo, "commit-tree", root_tree, "-m", f"{name} missing subtree", tmp_path=tmp_path
    )
    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(repo, "update-ref", "-m", f"commit: {name}", "HEAD", commit, tmp_path=tmp_path)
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


def _d1_section_text(text: str) -> str:
    """The `## D1` section of a ruling record's text, up to the next `##` heading. The caller
    passes `21-DECISION-RECORD.md`'s own committed text -- never retyped, so a future edit to that
    record is what this reads, not a copy of it -- or, in the load-bearing leg, a perturbed
    in-memory copy of it (plan 22-08, WR-06)."""
    match = re.search(r"## D1 .*?\n(.*?)\n## D2", text, re.DOTALL)
    assert match is not None, "D1 section heading not found in 21-DECISION-RECORD.md"
    return match.group(1)


def _ruling_record_pin(text: str) -> str:
    """The one distinct 40-hex commit named in the D1 section of `text`. Asserts the extraction
    found exactly one distinct candidate, so a regex that matched nothing -- or that matched two
    genuinely different commits -- cannot pass this check vacuously or ambiguously."""
    candidates = set(_COMMIT_SHA_TEXT_RE.findall(_d1_section_text(text)))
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
    assert _ruling_record_pin(_DECISION_RECORD_PATH.read_text(encoding="utf-8")) == (
        r.CONFIRMED_EMS_PIN
    )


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
    """WR-06, T-22-06, T-22-78: the pin comparison of `test_the_confirmed_pin_equals_the_developer_
    ruling_record` is load-bearing. An in-memory copy of `21-DECISION-RECORD.md`'s committed text
    whose D1 pin is perturbed by one character is fed through the same `_d1_section_text` and
    `_ruling_record_pin`: the perturbed commit is what they extract, and the gate's equality is
    false -- the wrong answer an extraction that ignored the record would never give. A copy whose
    D1 section carries a second distinct commit trips the extraction's one-candidate assertion.
    Before plan 22-08 this leg asserted `perturbed != CONFIRMED_EMS_PIN`, true by construction,
    and never ran the extraction on the perturbed value."""
    text = _DECISION_RECORD_PATH.read_text(encoding="utf-8")
    assert _ruling_record_pin(text) == r.CONFIRMED_EMS_PIN
    section = _d1_section_text(text)
    pin = r.CONFIRMED_EMS_PIN
    assert pin in section
    perturbed_pin = pin[:-1] + ("0" if pin[-1] != "0" else "1")
    perturbed_text = text.replace(section, section.replace(pin, perturbed_pin), 1)
    extracted = _ruling_record_pin(perturbed_text)
    assert extracted == perturbed_pin
    assert (extracted == r.CONFIRMED_EMS_PIN) is False
    second_commit = "e" * 40
    assert second_commit != pin
    two_commit_text = text.replace(section, section + "\n" + second_commit, 1)
    with pytest.raises(AssertionError) as excinfo:
        _ruling_record_pin(two_commit_text)
    assert second_commit in str(excinfo.value)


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


# =================================================================================================
# Plan 22-02 Task 1: the structural and rule-side refusal codes -- unreadable document, absent
# control entry, unrecognised rule shape, absent not-applicable authority.
# =================================================================================================

_SCHEMA_ROOT: Final[Path] = REPO_ROOT / "schemas"
_TARGET_CONTRACT_SCHEMA_PATH: Final[Path] = _SCHEMA_ROOT / "demo1a_target_contract.schema.json"

# EMS's eight declared classification-prerequisite field names (22-CONTEXT.md D22-07's measured
# basis). None of these may ever appear in the C1-approved target contract schema (D22-07, Pitfall
# 5) -- the contract is not re-opened to make applicability resolve.
_EMS_PREREQUISITE_FIELD_NAMES: Final[tuple[str, ...]] = (
    "production",
    "internet_exposed",
    "contains_customer_data",
    "ai_enabled",
    "owner",
    "tier",
    "service_criticality",
    "data_classification",
)


@pytest.mark.parametrize(
    "content",
    [
        pytest.param(b"\xff\xfe\x00\x01 not valid utf-8 at all \x80\x81\xc0", id="not_valid_utf8"),
        pytest.param(b'{ "controls": [ not valid json here', id="not_valid_json"),
    ],
)
def test_an_unreadable_registry_document_refuses_with_one_citation(
    tmp_path: Path, content: bytes
) -> None:
    """The source was admitted and read, so it is cited even though it could not be parsed."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="throwaway-unreadable", content=content
    )
    got = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=commit, ems_repository_root=repo
    )
    assert got["code"] == r.EMS_SOURCE_DOCUMENT_UNREADABLE
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    (citation,) = got["applicability_rule_citations"]
    assert citation["ems_commit"] == commit
    assert citation["path"] == r.EMS_APPLICABILITY_AUTHORITY_PATH


def test_a_control_entry_absent_from_the_document_refuses_with_one_citation(
    tmp_path: Path,
) -> None:
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[])
    got = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=commit, ems_repository_root=repo
    )
    assert got["code"] == r.EMS_CONTROL_ENTRY_ABSENT
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    (citation,) = got["applicability_rule_citations"]
    assert citation["ems_commit"] == commit


_UNRECOGNISED_RULE_SHAPES: Final[tuple[tuple[str, object], ...]] = (
    (
        "json_logic_shaped",
        {
            "and": [
                {"==": [{"var": "production"}, False]},
                {"==": [{"var": "internet_exposed"}, False]},
            ]
        },
    ),
    ("expression_string_shaped", "production == false and internet_exposed == false"),
    ("bare_list_shaped", ["production", "internet_exposed"]),
    (
        "near_miss_rule_kind",
        {
            "rule_kind": "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V2",
            "when": {
                "production": "KNOWN_FALSE",
                "internet_exposed": "KNOWN_FALSE",
            },
        },
    ),
    # Plan 22-06 (CR-02): the recognised `rule_kind` and a recognised `when`, plus extra keys that
    # the committed module silently dropped. The first is 22-REVIEW.md's reproduction, verbatim.
    (
        "extra_keys_unless_and_match",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "unless": {"contains_customer_data": "KNOWN_TRUE"},
            "match": "any",
        },
    ),
    (
        "extra_key_unless",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "unless": {"contains_customer_data": "KNOWN_TRUE"},
        },
    ),
    (
        "extra_key_match_any",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "match": "any",
        },
    ),
    (
        "extra_key_negate",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "negate": True,
        },
    ),
    (
        "extra_key_empty_name",
        {"rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND, "when": dict(_SYN_WHEN), "": "x"},
    ),
    (
        "extra_key_null_valued",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "unless": None,
        },
    ),
    (
        "extra_key_when_v2",
        {
            "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
            "when": dict(_SYN_WHEN),
            "when_v2": {"production": "KNOWN_TRUE"},
        },
    ),
)


@pytest.mark.parametrize(
    "rule",
    [pytest.param(shape, id=case_id) for case_id, shape in _UNRECOGNISED_RULE_SHAPES],
)
def test_an_unrecognised_rule_shape_refuses_rather_than_guessing(
    tmp_path: Path, rule: object
) -> None:
    """D22-08's never-guess rule: a JSON-logic-shaped mapping, an expression string, a bare list
    and a mapping whose `rule_kind` is a near-miss spelling of the recognised one are all refused,
    never interpreted by convention. Plan 22-06 (CR-02) adds seven correctly-kinded rules carrying
    a key other than `rule_kind` and `when`, each of which the committed module used to resolve."""
    entry = _synthetic_control(when=_SYN_WHEN)
    entry["not_applicable_rule"] = rule
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[entry])
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert got["code"] == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED


def test_a_recognised_rule_with_no_authority_refuses_even_when_classification_resolves(
    tmp_path: Path,
) -> None:
    entry = _synthetic_control(when=_SYN_WHEN)
    entry["not_applicable_authority"] = None
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[entry])
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert got["code"] == r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED


def test_the_document_unreadable_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-06: the module's own `_document_readable` holds the unreadable-document refusal. For a
    document that could not be parsed at all the real module reports
    `EMS_SOURCE_DOCUMENT_UNREADABLE`; with `_document_readable` neutralised in the module, the same
    call interprets the missing document's semantics and gives the wrong answer
    `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`. Since plan 22-10 (GC-IN-01) an unparsed document
    is the private `r._UNREADABLE_DOCUMENT` sentinel, because a parsed `None` is readable JSON."""
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_document_readable",
        entry=_synthetic_control(when=_SYN_WHEN),
        document=r._UNREADABLE_DOCUMENT,
    )
    assert real == r.EMS_SOURCE_DOCUMENT_UNREADABLE
    assert neutralised == r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED


def test_the_entry_absent_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-06: the module's own `_control_entry_present` holds the entry-absent refusal. For a
    document with no matching control entry the real module reports `EMS_CONTROL_ENTRY_ABSENT`;
    with `_control_entry_present` neutralised in the module, the same call hands the missing entry
    to the entry half and gives the wrong answer `EMS_CONTROL_ENTRY_MALFORMED`."""
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_control_entry_present",
        entry=None,
        document=_valid_document(controls=[]),
    )
    assert real == r.EMS_CONTROL_ENTRY_ABSENT
    assert neutralised == r.EMS_CONTROL_ENTRY_MALFORMED


def test_the_rule_shape_recognition_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-06: the module's own `_rule_kind_recognised` holds the near-miss `rule_kind` refusal.
    For an otherwise resolving entry whose `rule_kind` is a near-miss spelling of the recognised
    one the real module reports `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`; with
    `_rule_kind_recognised` neutralised in the module, the same call gives the wrong answer `None`
    -- the unrecognised rule resolves."""
    entry = _synthetic_control(when=_SYN_WHEN)
    entry["not_applicable_rule"] = {
        "rule_kind": "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V2",
        "when": dict(_SYN_WHEN),
    }
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_rule_kind_recognised",
        entry=entry,
        document=_valid_document(controls=[entry]),
    )
    assert real == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    assert neutralised is None


def test_the_not_applicable_authority_absent_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-06: the module's own `_not_applicable_authority_present` holds the authority-absent
    refusal. For a recognised rule whose authority is `null` the real module reports
    `EMS_NOT_APPLICABLE_AUTHORITY_ABSENT`; with `_not_applicable_authority_present` neutralised in
    the module, the same call hands the `null` authority to recognition and gives the wrong answer
    `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`."""
    entry = _synthetic_control(when=_SYN_WHEN)
    entry["not_applicable_authority"] = None
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_not_applicable_authority_present",
        entry=entry,
        document=_valid_document(controls=[entry]),
    )
    assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT
    assert neutralised == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED


def test_no_classification_field_is_added_to_the_target_contract_schema() -> None:
    """D22-07/Pitfall 5's executable guard: the C1-approved target contract is not re-opened. The
    shipped schema still carries exactly its five top-level properties, `additionalProperties:
    false`, and none of the eight EMS prerequisite field names appears anywhere in its text."""
    text = _TARGET_CONTRACT_SCHEMA_PATH.read_text(encoding="utf-8")
    document = json.loads(text)
    assert set(document["properties"]) == {
        "schema_version",
        "contract_kind",
        "authority_domain",
        "target_id",
        "repository",
    }
    assert document["additionalProperties"] is False
    for field in _EMS_PREREQUISITE_FIELD_NAMES:
        assert field not in text


# =================================================================================================
# Plan 22-02 Task 2: the EMS-declared-semantics gate -- the three vocabulary blocks verified before
# any control entry is interpreted, and the default-applicability refusal.
# =================================================================================================

_VALID_NOT_APPLICABLE_SEMANTICS: Final[dict[str, bool]] = {
    "absence_of_evidence_is_not_not_applicable": True,
    "requires_explicit_controlled_rule": True,
    "unknown_is_not_not_applicable": True,
}
_VALID_CLASSIFICATION_VOCABULARY: Final[dict[str, object]] = {
    # Plan 22-06 (WR-07): `fields` is part of the exact key set, matching the real document.
    "fields": list(_EMS_PREREQUISITE_FIELD_NAMES),
    "states": ["KNOWN_TRUE", "KNOWN_FALSE", "UNKNOWN"],
    "unknown_is_not_false": True,
    "unknown_is_not_not_applicable": True,
}


def _with(base: dict, **changes: object) -> dict:
    """A shallow copy of `base` with each change applied; `_OMIT` deletes the key instead."""
    copy = dict(base)
    for key, value in changes.items():
        if value is _OMIT:
            copy.pop(key, None)
        else:
            copy[key] = value
    return copy


def _resolve_perturbed(
    tmp_path: Path, *, entry: dict | None = None, **document_overrides: object
) -> dict:
    """Resolve `_SYN_CONTROL_ID` end to end, through a throwaway repository, against a document
    that would otherwise reach `NOT_APPLICABLE` -- a resolving rule, a confirmed authority and a
    fully known, matching target classification -- with exactly the supplied perturbation. A leg
    that still sees `NOT_APPLICABLE` here has observed its check doing nothing."""
    control = entry if entry is not None else _synthetic_control(when=_SYN_WHEN)
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[control], document_overrides=document_overrides
    )
    return r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )


def test_the_unperturbed_semantics_fixture_reaches_not_applicable(tmp_path: Path) -> None:
    """The control for every leg below: with no perturbation at all, `_resolve_perturbed`'s
    document genuinely resolves, so a refusal observed in a perturbed leg is caused by the
    perturbation and nothing else."""
    got = _resolve_perturbed(tmp_path)
    assert got["code"] == r.RESOLVED_NOT_APPLICABLE
    assert got["applicability"] == r.NOT_APPLICABLE


@pytest.mark.parametrize(
    "vocabulary",
    [
        pytest.param(_OMIT, id="absent"),
        pytest.param(None, id="null"),
        pytest.param(["APPLICABLE", "NOT_APPLICABLE"], id="unresolved_token_dropped"),
        pytest.param(
            ["NOT_APPLICABLE", "APPLICABLE", "APPLICABILITY_UNRESOLVED"], id="reordered"
        ),
        pytest.param(
            ["APPLICABLE", "NOT_APPLICABLE", "APPLICABILITY_UNRESOLVED", "PARTIALLY_APPLICABLE"],
            id="extra_token",
        ),
        pytest.param("APPLICABLE,NOT_APPLICABLE,APPLICABILITY_UNRESOLVED", id="string_not_list"),
    ],
)
def test_an_unrecognised_applicability_vocabulary_refuses_before_any_entry_is_read(
    tmp_path: Path, vocabulary: object
) -> None:
    got = _resolve_perturbed(tmp_path, applicability_vocabulary=vocabulary)
    assert got["code"] == r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED
    (citation,) = got["applicability_rule_citations"]
    assert citation["path"] == r.EMS_APPLICABILITY_AUTHORITY_PATH


@pytest.mark.parametrize(
    "semantics",
    [
        pytest.param(_OMIT, id="absent"),
        pytest.param(None, id="null"),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, absence_of_evidence_is_not_not_applicable=False),
            id="absence_of_evidence_flag_false",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=False),
            id="explicit_rule_flag_false",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, unknown_is_not_not_applicable=False),
            id="unknown_flag_false",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=_OMIT),
            id="explicit_rule_flag_absent",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule="true"),
            id="flag_as_string",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=1),
            id="flag_as_integer",
        ),
        pytest.param(
            _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=None),
            id="flag_as_null",
        ),
    ],
)
def test_unrecognised_not_applicable_semantics_refuse(tmp_path: Path, semantics: object) -> None:
    """Including `classify_source`'s row-0 discipline: a string, an integer or `None` standing in
    for one of EMS's boolean flags is unmeasured and refuses -- never coerced by truthiness."""
    got = _resolve_perturbed(tmp_path, not_applicable_semantics=semantics)
    assert got["code"] == r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED


@pytest.mark.parametrize(
    "vocabulary",
    [
        pytest.param(_OMIT, id="absent"),
        pytest.param(None, id="null"),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, states=["KNOWN_TRUE", "KNOWN_FALSE"]),
            id="unknown_state_dropped",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, states=["TRUE", "FALSE", "UNKNOWN"]),
            id="states_renamed",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=False),
            id="unknown_is_false",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_not_applicable=False),
            id="unknown_is_not_applicable",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false="true"),
            id="flag_as_string",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=1),
            id="flag_as_integer",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, states=_OMIT),
            id="states_absent",
        ),
        # Plan 22-06 (WR-07): the exact key set, and a well-formed `fields` list.
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_false_for=["production"]),
            id="extra_flag",
        ),
        pytest.param(_with(_VALID_CLASSIFICATION_VOCABULARY, fields=_OMIT), id="fields_absent"),
        pytest.param(_with(_VALID_CLASSIFICATION_VOCABULARY, fields=[]), id="fields_empty"),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, fields=",".join(_EMS_PREREQUISITE_FIELD_NAMES)),
            id="fields_not_a_list",
        ),
        pytest.param(
            _with(_VALID_CLASSIFICATION_VOCABULARY, fields=[*_EMS_PREREQUISITE_FIELD_NAMES, ""]),
            id="field_name_empty",
        ),
        pytest.param(
            _with(
                _VALID_CLASSIFICATION_VOCABULARY,
                fields=[*_EMS_PREREQUISITE_FIELD_NAMES, " owner_group"],
            ),
            id="field_name_unstripped",
        ),
        pytest.param(
            _with(
                _VALID_CLASSIFICATION_VOCABULARY,
                fields=[*_EMS_PREREQUISITE_FIELD_NAMES, "production"],
            ),
            id="field_names_duplicated",
        ),
    ],
)
def test_an_unrecognised_classification_vocabulary_refuses(
    tmp_path: Path, vocabulary: object
) -> None:
    got = _resolve_perturbed(tmp_path, classification_vocabulary=vocabulary)
    assert got["code"] == r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED


@pytest.mark.parametrize(
    "default",
    [
        pytest.param("NOT_APPLICABLE", id="not_applicable_token"),
        pytest.param("APPLICABLE", id="applicable_token"),
        pytest.param(_OMIT, id="absent"),
        pytest.param(None, id="null"),
        pytest.param("applicability_unresolved", id="near_miss_case"),
    ],
)
def test_a_control_default_other_than_unresolved_refuses(tmp_path: Path, default: object) -> None:
    """T-22-16: a document cannot make a fall-through read as an answer. The entry otherwise
    carries a resolving rule and a confirmed authority, and the target classification matches, so
    only the declared default stands between this document and `NOT_APPLICABLE`."""
    entry = _with(_synthetic_control(when=_SYN_WHEN), default_applicability_result=default)
    got = _resolve_perturbed(tmp_path, entry=entry)
    assert got["code"] == r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED


def _always_passes(_value: object) -> bool:
    """The default neutralised form of a one-argument check predicate: it always passes."""
    return True


def _load_bearing_pair(
    monkeypatch: pytest.MonkeyPatch,
    predicate_name: str,
    *,
    entry: dict,
    document: dict,
    replacement: Callable[..., bool] = _always_passes,
    target_classification: dict[str, str] = _SYN_WHEN,
) -> tuple[str | None, str | None]:
    """The real `applicability_refusal` answer for `entry`/`document`, then the same call with the
    named check predicate neutralised in memory (monkeypatched to always pass) -- never an edit to
    a committed file (T-22-23). `raising=True` makes a renamed predicate fail loudly here instead
    of silently neutralising nothing. Plan 22-06 added the keyword-only `replacement`, for a
    predicate of more than one argument, and `target_classification`, for a leg whose input needs
    a target other than `_SYN_WHEN`; both default to exactly what this helper did before."""
    real = r.applicability_refusal(
        entry, document=document, target_classification=dict(target_classification)
    )
    monkeypatch.setattr(r, predicate_name, replacement, raising=True)
    neutralised = r.applicability_refusal(
        entry, document=document, target_classification=dict(target_classification)
    )
    return real, neutralised


def test_the_applicability_vocabulary_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    document["applicability_vocabulary"] = ["APPLICABLE", "NOT_APPLICABLE"]
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_applicability_vocabulary_recognised", entry=entry, document=document
    )
    assert real == r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED
    assert neutralised is None  # the wrong answer: the document resolves anyway


def test_the_not_applicable_semantics_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    document["not_applicable_semantics"] = _with(
        _VALID_NOT_APPLICABLE_SEMANTICS, unknown_is_not_not_applicable=False
    )
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_not_applicable_semantics_recognised", entry=entry, document=document
    )
    assert real == r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED
    assert neutralised is None


def test_the_classification_vocabulary_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    document["classification_vocabulary"] = _with(
        _VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=False
    )
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_classification_vocabulary_recognised", entry=entry, document=document
    )
    assert real == r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
    assert neutralised is None


def test_the_control_default_applicability_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    entry = _with(_synthetic_control(when=_SYN_WHEN), default_applicability_result="NOT_APPLICABLE")
    document = _valid_document(controls=[entry])
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_control_default_applicability_recognised", entry=entry, document=document
    )
    assert real == r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    assert neutralised is None


def _truthiness_reading(value: object) -> bool:
    """The flag check this module deliberately does not use: Python's own truthiness."""
    return bool(value)


def test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-06: the row-0 discipline's own load-bearing leg. The module's own `_is_exactly_true`
    holds it. For a `not_applicable_semantics` flag standing in as the string `"true"` or the
    integer `1`, the real `ems_semantics_problems` reports
    `EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED`; with `_is_exactly_true` replaced in the module by
    a truthiness reading, the same call gives the wrong answer `[]` for both."""
    documents = []
    for stand_in in ("true", 1):
        document = _valid_document(controls=[])
        document["not_applicable_semantics"] = _with(
            _VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=stand_in
        )
        documents.append(document)
    real = [r.ems_semantics_problems(document) for document in documents]
    monkeypatch.setattr(r, "_is_exactly_true", _truthiness_reading, raising=True)
    neutralised = [r.ems_semantics_problems(document) for document in documents]
    assert real == [[r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED]] * 2
    assert neutralised == [[], []]


def test_the_semantics_problems_are_reported_in_tuple_order() -> None:
    """`ems_semantics_problems` lists every tripped block in `RESOLUTION_CODES` order, so the first
    member it returns is the one first-match-wins reports."""
    document = {"controls": []}
    problems = r.ems_semantics_problems(document)
    assert problems == [
        r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,
        r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED,
        r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED,
    ]
    assert problems == sorted(problems, key=r.RESOLUTION_CODES.index)
    assert r.ems_semantics_problems(_valid_document(controls=[])) == []


def test_the_real_pinned_document_passes_every_declared_semantics_check() -> None:
    """T-22-15: the four checks above are written against the shape EMS actually has at the pin,
    not a shape this repository imagined -- the real document trips none of them, and the
    real-data answer for the first control is unchanged (D22-07)."""
    blobs = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    raw = reader.read_blob_bytes(
        blobs[r.EMS_APPLICABILITY_AUTHORITY_PATH][1], repository_root=EMS_ROOT
    )
    document = json.loads(raw.decode("utf-8"))
    assert r.ems_semantics_problems(document) == []
    controls = document["controls"]
    assert len(controls) == 80
    assert all(r._control_default_applicability_recognised(entry) for entry in controls)


# =================================================================================================
# Plan 22-02 Task 3: the precedence proof, the capability-control binding, the observed-codes
# equality gate, the eleven-and-two terminal partition, and D22-08's re-exercise after expansion.
# =================================================================================================


def _other_control_id_entry(**changes: object) -> dict:
    """The synthetic control under a different `control_id`, so a document can carry an entry
    (with its own latent causes) while the requested `_SYN_CONTROL_ID` is absent from it."""
    return _with(_synthetic_control(when=_SYN_WHEN), control_id="SYN-CTRL-NOT-REQUESTED", **changes)


def test_the_refusal_precedence_is_first_match_wins(tmp_path: Path) -> None:
    """T-22-19, D22-04: one synthetic document trips four causes at once -- an unrecognised
    applicability vocabulary, the requested control entry absent, a `null` rule and a `null`
    authority (the last two carried by the only entry present, under another id). The reported
    code is the first `RESOLUTION_CODES` names; removing that cause reports the next, one at a time
    down the chain, and the observed sequence equals the tuple's own order for those members."""
    null_rule_null_authority = {"not_applicable_rule": None, "not_applicable_authority": None}
    chain: list[tuple[dict, dict[str, object]]] = [
        (
            _other_control_id_entry(**null_rule_null_authority),
            {"applicability_vocabulary": ["APPLICABLE", "NOT_APPLICABLE"]},
        ),
        (_other_control_id_entry(**null_rule_null_authority), {}),
        (_with(_synthetic_control(when=_SYN_WHEN), **null_rule_null_authority), {}),
        (_with(_synthetic_control(when=_SYN_WHEN), not_applicable_authority=None), {}),
        (_synthetic_control(when=_SYN_WHEN), {}),
    ]
    observed: list[str] = []
    for entry, overrides in chain:
        repo, commit = _throwaway_applicability_repository(
            tmp_path, controls=[entry], document_overrides=overrides
        )
        got = r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=dict(_SYN_WHEN),
        )
        observed.append(got["code"])

    four_causes = [
        r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,
        r.EMS_CONTROL_ENTRY_ABSENT,
        r.EMS_NOT_APPLICABLE_RULE_ABSENT,
        r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT,
    ]
    assert observed == [*four_causes, r.RESOLVED_NOT_APPLICABLE]
    assert four_causes == sorted(four_causes, key=r.RESOLUTION_CODES.index)
    assert len(set(four_causes)) == 4


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """`CAPABILITY_CONTROL_GATES` names eight `(control, gate)` pairs. Every control must be a real
    attribute of `demo1a_applicability_resolution`, and every gate a real top-level test `def` in
    this file, parsed with `ast` rather than by substring search -- the
    `tests/test_demo1a_git_reader.py` precedent. The control names are compared by `==`, so a
    control quietly dropped from the declaration fails here rather than disappearing. Plan 22-05
    added `resolve_every_control`, gated by its never-empty sweep test (CR-05); plan 22-06 added
    `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`, gated by the unrecognised-authority test
    (CR-01); plan 22-08 added `uncited_resolutions`, gated by the not-authority-shaped citation
    test (WR-02). Plan 22-11 re-pointed the authority-kind gate to the leg that reads the kind
    (GC-WR-01)."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    gates = r.CAPABILITY_CONTROL_GATES
    assert tuple(control for control, _gate in gates) == (
        "applicability_refusal",
        "ems_semantics_problems",
        "RECOGNISED_NOT_APPLICABLE_RULE_KIND",
        "ApplicabilityPreconditionError",
        "RESOLUTION_CODES",
        "resolve_every_control",
        # Plan 22-06 (CR-01): the Hayes-declared hypothetical authority shape.
        "RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND",
        # Plan 22-08 (WR-02): the D22-06 citation gate, which now reads every citation.
        "uncited_resolutions",
    )
    for control, gate in gates:
        assert hasattr(r, control), (control, gate)
        assert gate in defined, (control, gate)


def _entry_scenario(
    *, target: dict[str, str] | None = None, **entry_changes: object
) -> tuple[dict, dict[str, str] | None, dict[str, object]]:
    return _with(_synthetic_control(when=_SYN_WHEN), **entry_changes), target, {}


def _document_scenario(**overrides: object) -> tuple[dict, dict[str, str] | None, dict]:
    return _synthetic_control(when=_SYN_WHEN), dict(_SYN_WHEN), overrides


# One end-to-end scenario per way a resolution can end. The scenario ids are labels only: which
# code each scenario produces is observed from the resolver, never asserted from this table, so
# the observed-codes gate below cannot pass by restating what it checks.
_SWEEP_DOCUMENT_SCENARIOS: Final[tuple[tuple[str, tuple[dict, dict | None, dict]], ...]] = (
    ("vocabulary_absent", _document_scenario(applicability_vocabulary=_OMIT)),
    ("semantics_absent", _document_scenario(not_applicable_semantics=_OMIT)),
    ("classification_vocabulary_absent", _document_scenario(classification_vocabulary=_OMIT)),
    (
        "requested_entry_absent",
        (_with(_synthetic_control(when=_SYN_WHEN), control_id="SYN-OTHER"), dict(_SYN_WHEN), {}),
    ),
    (
        "declared_default_not_applicable",
        _entry_scenario(target=dict(_SYN_WHEN), default_applicability_result="NOT_APPLICABLE"),
    ),
    ("rule_null", _entry_scenario(target=dict(_SYN_WHEN), not_applicable_rule=None)),
    ("rule_expression_string", _entry_scenario(target=dict(_SYN_WHEN), not_applicable_rule="x")),
    ("authority_null", _entry_scenario(target=dict(_SYN_WHEN), not_applicable_authority=None)),
    # Plan 22-06 (CR-01): a non-null authority outside the one recognised shape.
    (
        "authority_unrecognised",
        _entry_scenario(target=dict(_SYN_WHEN), not_applicable_authority="null"),
    ),
    ("target_classification_unknown", _entry_scenario(target=None)),
    ("every_fact_known_and_matching", _entry_scenario(target=dict(_SYN_WHEN))),
    (
        "one_fact_known_and_not_matching",
        _entry_scenario(
            target={
                "production": r.CLASSIFICATION_KNOWN_TRUE,
                "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
            }
        ),
    ),
)


def _sweep_every_resolution_scenario(base: Path) -> dict[str, dict]:
    """The shared end-to-end helper: every scenario above, plus an empty tree and an unparseable
    registry blob, each through its own throwaway repository under `base` and the real
    `resolve_control_applicability`. Returns scenario id -> resolution record."""
    records: dict[str, dict] = {}
    repo, commit = _throwaway_empty_repository(base, name="sweep-empty-tree")
    records["registry_path_absent"] = r.resolve_control_applicability(
        _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo
    )
    repo, commit = _throwaway_repository_with_registry_blob(
        base, name="sweep-unparseable", content=b"{ not json"
    )
    records["registry_blob_unparseable"] = r.resolve_control_applicability(
        _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo
    )
    for scenario_id, (entry, target, overrides) in _SWEEP_DOCUMENT_SCENARIOS:
        repo, commit = _throwaway_applicability_repository(
            base, controls=[entry], document_overrides=overrides
        )
        records[scenario_id] = r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target,
        )
    # Plan 22-05 (CR-03, CR-04): one scenario each for the two entry-selection codes it added, so
    # the observed-codes gate observes both. Labels only, like every scenario id above.
    repo, commit = _throwaway_applicability_repository(
        base, controls=[_synthetic_control(when=_SYN_WHEN), _synthetic_control(when=_SYN_WHEN)]
    )
    records["control_entry_ambiguous"] = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    repo, commit = _throwaway_applicability_repository(base, controls=["garbage"])
    records["control_entry_malformed"] = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )[0]
    return records


@pytest.fixture(scope="module")
def swept_records(tmp_path_factory: pytest.TempPathFactory) -> dict[str, dict]:
    return _sweep_every_resolution_scenario(tmp_path_factory.mktemp("resolution-sweep"))


def _observed_code_gate_problems(
    declared: tuple[str, ...], observed: set[str]
) -> dict[str, list[str]]:
    """What the observed-codes equality gate reports: declared codes no scenario produced, and
    produced codes the tuple does not declare. Both empty is the only passing state."""
    return {
        "declared_but_never_observed": [code for code in declared if code not in observed],
        "observed_but_undeclared": sorted(observed - set(declared)),
    }


def test_every_declared_resolution_code_is_observed_by_a_named_leg(
    swept_records: dict[str, dict],
) -> None:
    """T-22-18, D22-04: the set of codes the end-to-end sweep observes equals `RESOLUTION_CODES`
    exactly -- neither a declared code that never fires nor an undeclared code that does. The
    observed set is asserted non-empty first, so a sweep that recorded nothing cannot pass by
    comparing two empty sets. Each member is also driven by its own named leg above; this gate is
    what fails if a member is declared that no leg reaches."""
    observed = {record["code"] for record in swept_records.values()}
    assert observed, "the sweep observed no resolution code at all"
    assert _observed_code_gate_problems(r.RESOLUTION_CODES, observed) == {
        "declared_but_never_observed": [],
        "observed_but_undeclared": [],
    }
    assert observed == set(r.RESOLUTION_CODES)


def test_the_observed_code_gate_fires_on_an_unreachable_declared_code(
    swept_records: dict[str, dict],
) -> None:
    """The gate's load-bearing leg: against the same real sweep, an in-memory copy of
    `RESOLUTION_CODES` with one unreachable member appended is reported, and so is a tuple with a
    real member removed -- never an edit to the committed module."""
    observed = {record["code"] for record in swept_records.values()}
    unreachable = "EMS_DELIBERATELY_UNREACHABLE_CODE"
    widened = (*r.RESOLUTION_CODES, unreachable)
    assert _observed_code_gate_problems(widened, observed)["declared_but_never_observed"] == [
        unreachable
    ]
    narrowed = tuple(code for code in r.RESOLUTION_CODES if code != r.EMS_CONTROL_ENTRY_ABSENT)
    assert _observed_code_gate_problems(narrowed, observed)["observed_but_undeclared"] == [
        r.EMS_CONTROL_ENTRY_ABSENT
    ]


def test_every_refusal_member_carries_a_terminal_unresolved_applicability(
    swept_records: dict[str, dict],
) -> None:
    """T-22-16, APPLIC-02: every refusal member ends `APPLICABILITY_UNRESOLVED`, and only the two
    resolving members end anything else. The partition is taken from observed records, and its
    sizes are asserted as eleven and two, so a tuple that silently grew fails here. The
    `declared_default_not_applicable` scenario is the direct evidence that the refusal terminal is
    this module's own constant and not a value read out of the document. Plan 22-05 moved the
    figure from eleven to thirteen with its two entry-selection codes (CR-03, CR-04); T-22-16's
    "eleven-and-two" in 22-02-PLAN.md is superseded by 22-05's T-22-53, not edited. Plan 22-06's
    unrecognised-authority code (CR-01) moved it to fourteen."""
    unresolved = {
        record["code"]
        for record in swept_records.values()
        if record["applicability"] == r.APPLICABILITY_UNRESOLVED
    }
    answered = {
        record["code"]
        for record in swept_records.values()
        if record["applicability"] != r.APPLICABILITY_UNRESOLVED
    }
    assert not unresolved & answered
    assert unresolved | answered == set(r.RESOLUTION_CODES)
    # Plan 22-06 (CR-01): the unrecognised-authority code makes fourteen refusal members.
    assert (len(unresolved), len(answered)) == (14, 2)
    assert answered == {r.RESOLVED_NOT_APPLICABLE, r.RESOLVED_APPLICABLE}
    assert r.RESOLUTION_CODES[-2:] == (r.RESOLVED_NOT_APPLICABLE, r.RESOLVED_APPLICABLE)
    for record in swept_records.values():
        if record["code"] == r.RESOLVED_NOT_APPLICABLE:
            assert record["applicability"] == r.NOT_APPLICABLE
        elif record["code"] == r.RESOLVED_APPLICABLE:
            assert record["applicability"] == r.APPLICABLE
    declared_default = swept_records["declared_default_not_applicable"]
    assert declared_default["code"] == r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    assert declared_default["applicability"] == r.APPLICABILITY_UNRESOLVED


def test_the_expanded_tuple_still_reaches_both_resolving_branches(tmp_path: Path) -> None:
    """T-22-21, D22-08 re-exercised after the expansion to thirteen members: the synthetic fixture
    still reaches `NOT_APPLICABLE` and `APPLICABLE`, so the new refusals did not turn the resolver
    constant. Plan 22-05's two entry-selection codes (CR-03, CR-04) made the tuple fifteen, and
    plan 22-06's unrecognised-authority code (CR-01) makes it sixteen."""
    # Plan 22-06 (CR-01): the unrecognised-authority code makes the tuple sixteen.
    assert len(r.RESOLUTION_CODES) == len(set(r.RESOLUTION_CODES)) == 16
    outcomes = []
    for target in (
        dict(_SYN_WHEN),
        {
            "production": r.CLASSIFICATION_KNOWN_TRUE,
            "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
        },
    ):
        repo, commit = _throwaway_applicability_repository(
            tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
        )
        got = r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target,
        )
        outcomes.append((got["code"], got["applicability"]))
    assert outcomes == [
        (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE),
        (r.RESOLVED_APPLICABLE, r.APPLICABLE),
    ]


# =================================================================================================
# Plan 22-03 Task 1: the eighty-control sweep, and the varying-field witness that proves it read
# each entry rather than returning a constant.
# =================================================================================================

# The measured distribution of EMS's own `required_non_repository_authority` across the eighty
# entries at the confirmed pin (22-03-PLAN.md pre-registered facts; orchestrator-measured from the
# pinned git objects before dispatch). A change here is a re-measurement under override 13, never a
# value to tune toward.
_MEASURED_AUTHORITY_DISTRIBUTION: Final[dict[str, int]] = {
    "ORGANIZATION": 27,
    "REPOSITORY_CONTENT_ONLY": 27,
    "EMS": 10,
    "PLATFORM": 8,
    "SERVICE": 6,
    "APPLICATION": 2,
}


def _real_authority_document() -> dict:
    """The authority document at the confirmed pin, read in the test through the reader's own
    verbs -- so a value the test compares against is EMS's, never retyped from the module."""
    blobs = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    raw = reader.read_blob_bytes(
        blobs[r.EMS_APPLICABILITY_AUTHORITY_PATH][1], repository_root=EMS_ROOT
    )
    return json.loads(raw.decode("utf-8"))


def _supported_shaped_tokens() -> frozenset[str]:
    """Every token of the shipped `$defs.control_outcome` enum, read from the schema file itself
    rather than written out here, so a token added to that enum later is covered automatically."""
    defs_schema = json.loads(
        (_SCHEMA_ROOT / "demo1a_contract_defs.schema.json").read_text(encoding="utf-8")
    )
    tokens = frozenset(defs_schema["$defs"]["control_outcome"]["enum"])
    assert tokens, "the shipped control_outcome enum is empty"
    return tokens


def _authority_distribution_problems(records: tuple[dict, ...]) -> list[str]:
    """What the non-vacuity witness reports over a sweep: a single-valued authority field (which a
    constant-returning resolver produces), and any difference from the measured distribution.
    Empty is the only passing state."""
    counted = dict(
        collections.Counter(
            record["ems_required_non_repository_authority"] for record in records
        )
    )
    problems: list[str] = []
    if len(counted) <= 1:
        problems.append(f"authority field is single-valued: {counted!r}")
    if counted != _MEASURED_AUTHORITY_DISTRIBUTION:
        problems.append(f"authority distribution differs: {counted!r}")
    return problems


@pytest.fixture(scope="module")
def real_sweep() -> tuple[dict, ...]:
    """One whole-population sweep of the real pinned commit, shared by the read-only tests below."""
    return r.resolve_every_control(ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT)


def test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable(
    real_sweep: tuple[dict, ...],
) -> None:
    """T-22-27, APPLIC-02, D22-07: all eighty real controls resolve, every one to the unresolved
    token, and none to `NOT_APPLICABLE` or to any token of the shipped `$defs.control_outcome`
    enum. The record count and control ids are asserted first, so an empty sweep cannot pass."""
    assert len(real_sweep) == 80
    assert [record["control_id"] for record in real_sweep] == [
        f"EMS-CTRL-{number:03d}" for number in range(1, 81)
    ]
    states = {record["applicability"] for record in real_sweep}
    assert states == {r.APPLICABILITY_UNRESOLVED}
    supported_shaped = _supported_shaped_tokens()
    assert r.NOT_APPLICABLE in supported_shaped
    assert not states & supported_shaped
    assert all(record["applicability"] != r.NOT_APPLICABLE for record in real_sweep)
    codes = {record["code"] for record in real_sweep}
    assert not codes & {r.RESOLVED_NOT_APPLICABLE, r.RESOLVED_APPLICABLE}


def test_the_eighty_resolutions_carry_the_measured_authority_distribution(
    real_sweep: tuple[dict, ...],
) -> None:
    """T-22-26, APPLIC-01: the eighty records carry EMS's own `required_non_repository_authority`
    in the measured six-way split. More than one distinct value is asserted before the comparison,
    so a single-valued result cannot pass by coincidence."""
    distinct = {record["ems_required_non_repository_authority"] for record in real_sweep}
    assert len(distinct) > 1, distinct
    assert _authority_distribution_problems(real_sweep) == []


def test_the_authority_distribution_witness_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-22-26's load-bearing leg: with the per-element resolution neutralised in memory so every
    element resolves as the document's first entry, the same distribution check reports the
    sweep. No committed file is edited; `raising=True` makes a renamed target fail this leg
    instead of silently neutralising nothing. Plan 22-05 re-targeted this leg from
    `_matching_control_entry` to `_resolve_entry` (T-22-54): the sweep now resolves each element
    in hand and no longer calls the lookup, so the old target would have disarmed the leg."""
    real_resolve_entry = r._resolve_entry

    def _first_entry(_element: object, *, document: dict, **kwargs: object) -> dict:
        return real_resolve_entry(document["controls"][0], document=document, **kwargs)

    monkeypatch.setattr(r, "_resolve_entry", _first_entry, raising=True)
    neutralised = r.resolve_every_control(
        ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
    )
    assert len(neutralised) == 80
    assert {record["applicability"] for record in neutralised} == {r.APPLICABILITY_UNRESOLVED}
    problems = _authority_distribution_problems(neutralised)
    assert any("single-valued" in problem for problem in problems), problems
    assert any("differs" in problem for problem in problems), problems


def test_every_resolution_carries_the_ems_unresolved_reason_verbatim(
    real_sweep: tuple[dict, ...],
) -> None:
    """Every record's `ems_unresolved_reason` equals the entry's own `unresolved_reason`, read from
    the document in this test rather than retyped, and the document declares exactly one."""
    document = _real_authority_document()
    declared = {entry["control_id"]: entry["unresolved_reason"] for entry in document["controls"]}
    assert len(set(declared.values())) == 1
    assert len(real_sweep) == len(declared) == 80
    for record in real_sweep:
        assert record["ems_unresolved_reason"] == declared[record["control_id"]]


def test_the_sweep_and_the_single_control_entry_point_agree(
    real_sweep: tuple[dict, ...],
) -> None:
    """The factored per-control decision is the same one the single-control entry point makes:
    for sampled control ids, the two records are equal field for field."""
    by_id = {record["control_id"]: record for record in real_sweep}
    for control_id in ("EMS-CTRL-001", "EMS-CTRL-040", "EMS-CTRL-080"):
        single = r.resolve_control_applicability(
            control_id, ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
        )
        assert single == by_id[control_id]
        assert single["ems_required_non_repository_authority"] is not None


def test_the_sweep_walks_the_tree_once_and_reads_the_blob_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-22-31: counting spies on the reader's own `walk_blobs` and `read_blob_bytes` observe one
    call each for all eighty resolutions -- not eighty of each."""
    calls = {"walk_blobs": 0, "read_blob_bytes": 0}
    real_walk, real_read = reader.walk_blobs, reader.read_blob_bytes

    def _counting_walk(*args: object, **kwargs: object) -> dict:
        calls["walk_blobs"] += 1
        return real_walk(*args, **kwargs)

    def _counting_read(*args: object, **kwargs: object) -> bytes:
        calls["read_blob_bytes"] += 1
        return real_read(*args, **kwargs)

    monkeypatch.setattr(reader, "walk_blobs", _counting_walk, raising=True)
    monkeypatch.setattr(reader, "read_blob_bytes", _counting_read, raising=True)
    records = r.resolve_every_control(ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT)
    assert len(records) == 80
    assert calls == {"walk_blobs": 1, "read_blob_bytes": 1}


# =================================================================================================
# Plan 22-03 Task 2: citations -- the shipped three-key shape, the non-empty rule, D22-06's
# planted-removal leg, and the blob re-resolved by an independent tree walk.
# =================================================================================================

_EXPECTED_CITATION_KEYS: Final[frozenset[str]] = frozenset({"ems_commit", "path", "blob"})


def test_every_real_resolution_carries_exactly_one_citation_naming_the_read_blob(
    real_sweep: tuple[dict, ...],
) -> None:
    """APPLIC-03, D22-06: each of the eighty records carries exactly one citation, with exactly the
    three keys D21-02 fixed and no `role`, naming the measured commit, path and blob."""
    assert len(real_sweep) == 80
    for record in real_sweep:
        (citation,) = record["applicability_rule_citations"]
        assert set(citation) == _EXPECTED_CITATION_KEYS
        assert "role" not in citation
        assert citation == {
            "ems_commit": r.CONFIRMED_EMS_PIN,
            "path": r.EMS_APPLICABILITY_AUTHORITY_PATH,
            "blob": _REAL_ENTRY_BLOB,
        }


def test_every_citation_validates_against_the_shipped_definition(
    real_sweep: tuple[dict, ...],
) -> None:
    """T-22-28: every citation validates against the shipped `$defs.applicability_rule_citation`
    with zero errors. The number of citations checked is asserted to be eighty, so a sweep that
    validated none cannot pass."""
    citations = [
        citation for record in real_sweep for citation in record["applicability_rule_citations"]
    ]
    assert len(citations) == 80
    errors = [
        error
        for citation in citations
        for error in definition_errors(
            CONTRACT_DEFS_SCHEMA_NAME, "applicability_rule_citation", citation
        )
    ]
    assert errors == []


def test_the_citation_blob_is_confirmed_by_an_independent_tree_walk(
    real_sweep: tuple[dict, ...],
) -> None:
    """T-22-28: each cited blob equals the blob id a fresh `walk_blobs` of the cited commit
    resolves for the cited path -- never read back out of the record being checked. The fresh
    walks are memoised per commit in this test only, and each distinct commit is walked afresh."""
    fresh_walks: dict[str, dict[str, tuple[str, str]]] = {}
    checked = 0
    for record in real_sweep:
        for citation in record["applicability_rule_citations"]:
            commit = citation["ems_commit"]
            if commit not in fresh_walks:
                fresh_walks[commit] = reader.walk_blobs(commit, repository_root=EMS_ROOT)
            _mode, independent_blob = fresh_walks[commit][citation["path"]]
            assert citation["blob"] == independent_blob, record["control_id"]
            checked += 1
    assert checked == 80


def test_a_resolution_with_its_citation_removed_is_reported_uncited(
    real_sweep: tuple[dict, ...],
) -> None:
    """D22-06's planted-removal leg: the real sweep reports nothing uncited; a deep copy with one
    record's citation stripped reports exactly that record."""
    assert r.uncited_resolutions(real_sweep) == ()
    planted = copy.deepcopy(real_sweep)
    planted[17]["applicability_rule_citations"] = []
    reported = r.uncited_resolutions(planted)
    assert [record["control_id"] for record in reported] == ["EMS-CTRL-018"]
    assert real_sweep[17]["applicability_rule_citations"] != []


def test_the_uncited_check_does_not_report_a_source_that_was_never_read(tmp_path: Path) -> None:
    """A resolution refused before admission read nothing, carries zero citations, and is not
    reported: an unread source is correctly uncited, not a defect. The sweep over the same
    refused source returns one record of its own, uncited for the same reason -- plan 22-05
    replaced the empty tuple this test used to pin, which was CR-05's ambiguity."""
    repo, commit = _throwaway_empty_repository(tmp_path, name="never-read")
    refused = r.resolve_control_applicability(
        "EMS-CTRL-001", ems_commit=commit, ems_repository_root=repo
    )
    assert refused["code"] == r.EMS_SOURCE_REFUSED_AS_AUTHORITY
    assert refused["applicability_rule_citations"] == []
    assert r.uncited_resolutions([refused]) == ()
    swept = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    assert [
        (record["code"], record["control_id"], record["applicability_rule_citations"])
        for record in swept
    ] == [(r.EMS_SOURCE_REFUSED_AS_AUTHORITY, None, [])]
    assert r.uncited_resolutions(swept) == ()


def test_the_uncited_partition_is_derived_from_the_declared_code_tuple() -> None:
    """T-22-29: the read and unread partitions are disjoint and together equal
    `set(RESOLUTION_CODES)`, so a code added later cannot fall outside both halves."""
    read, unread = r.SOURCE_READ_CODES, r.SOURCE_UNREAD_CODES
    assert read and unread
    assert not read & unread
    assert read | unread == set(r.RESOLUTION_CODES)
    assert unread == {r.EMS_SOURCE_REFUSED_AS_AUTHORITY}


# =================================================================================================
# Plan 22-03 Task 3: the control catalog is never applicability authority, its declared lineage is
# recorded as measured, and D22-08's synthetic fixture is re-exercised after the population work.
# =================================================================================================

_CATALOG_CONSTANT_NAME: Final[str] = "EMS_CONTROL_CATALOG_PATH"

# Measured from the pinned commit's committed objects on 2026-09-18 (22-03-PLAN.md pre-registered
# facts, re-measured by the orchestrator before dispatch). Neither value is Hayes' to change.
_DECLARED_CATALOG_SHA256: Final[str] = (
    "edd9b7c346159201f6d1444d69f439882cb771b4f576ed97969d90c1a4ccdaa7"
)
_MEASURED_CATALOG_SHA256: Final[str] = (
    "12bb1a9d2476e4b0208ff51f9296f51462395f01af8d0543ad3c7eae9f039477"
)
_MEASURED_CATALOG_BLOB: Final[str] = "03c9faa44af37860fe268a74bcb4468e8bfd34c4"
_MEASURED_CATALOG_SIZE: Final[int] = 31763


def _catalog_ast_references(source_text: str) -> list[int]:
    """The line numbers at which the module's text reaches the catalog path: any load of the
    catalog constant's name, or any string constant equal to the path other than the one value
    the constant's own definition assigns. Empty is the only passing state."""
    tree = ast.parse(source_text)
    definition_values: set[int] = set()
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == _CATALOG_CONSTANT_NAME
            and node.value is not None
        ):
            definition_values.add(id(node.value))
    assert len(definition_values) == 1, "the catalog constant is not defined exactly once"
    lines: list[int] = []
    for node in ast.walk(tree):
        loads_constant = (
            isinstance(node, ast.Name)
            and node.id == _CATALOG_CONSTANT_NAME
            and isinstance(node.ctx, ast.Load)
        )
        spells_path = (
            isinstance(node, ast.Constant)
            and node.value == r.EMS_CONTROL_CATALOG_PATH
            and id(node) not in definition_values
        )
        if loads_constant or spells_path:
            lines.append(node.lineno)
    return sorted(lines)


def _catalog_behaviour_problems(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The behavioural half: run the whole-population sweep with a spy on the reader's own
    `read_blob_bytes`, and report any citation naming the catalog path and any read of the catalog
    blob, whose id is resolved independently through a fresh `walk_blobs`. Empty is the only
    passing state; a computed path string the `ast` half cannot see still shows up here."""
    catalog_blob = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)[
        r.EMS_CONTROL_CATALOG_PATH
    ][1]
    read_blobs: list[str] = []
    real_read = reader.read_blob_bytes

    def _recording_read(blob: str, **kwargs: object) -> bytes:
        read_blobs.append(blob)
        return real_read(blob, **kwargs)

    monkeypatch.setattr(reader, "read_blob_bytes", _recording_read, raising=True)
    records = r.resolve_every_control(ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT)
    assert len(records) == 80
    assert read_blobs, "the sweep read no blob at all"
    problems = [
        f"{record['control_id']} cites the catalog"
        for record in records
        for citation in record["applicability_rule_citations"]
        if citation.get("path") == r.EMS_CONTROL_CATALOG_PATH
    ]
    if catalog_blob in read_blobs:
        problems.append("the sweep read the catalog blob")
    return problems


def test_the_control_catalog_is_never_read_as_applicability_authority(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-22-30: `registry/control_catalog.yaml` is declared in order to be refused. By `ast`, the
    module never loads the constant and never spells the path outside its definition; and
    behaviourally, no citation across the eighty names it and the sweep never reads its blob.
    Both halves are asserted, so an `ast`-only check cannot pass a module that reached the path by
    a computed string."""
    assert r.EMS_CONTROL_CATALOG_PATH == "registry/control_catalog.yaml"
    assert _catalog_behaviour_problems(monkeypatch) == []
    assert _catalog_ast_references(_MODULE_SOURCE_PATH.read_text(encoding="utf-8")) == []


def test_the_catalog_read_ban_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """The load-bearing leg for both halves above. A catalog-reading variant of the sweep is
    monkeypatched in memory: it reads the catalog blob and cites it. The behavioural half reports
    both. Separately, the `ast` half reports a load of the constant injected into the module's
    text in memory. No committed file is edited."""
    real_sweep_fn = r.resolve_every_control

    def _catalog_reading_sweep(**kwargs: object) -> tuple[dict, ...]:
        records = real_sweep_fn(**kwargs)
        blob = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)[
            r.EMS_CONTROL_CATALOG_PATH
        ][1]
        reader.read_blob_bytes(blob, repository_root=EMS_ROOT)
        catalog_citation = {
            "ems_commit": r.CONFIRMED_EMS_PIN,
            "path": r.EMS_CONTROL_CATALOG_PATH,
            "blob": blob,
        }
        for record in records:
            record["applicability_rule_citations"].append(dict(catalog_citation))
        return records

    monkeypatch.setattr(r, "resolve_every_control", _catalog_reading_sweep, raising=True)
    problems = _catalog_behaviour_problems(monkeypatch)
    assert "the sweep read the catalog blob" in problems
    assert "EMS-CTRL-001 cites the catalog" in problems

    injected = (
        _MODULE_SOURCE_PATH.read_text(encoding="utf-8")
        + "\n_PATH = EMS_CONTROL_CATALOG_PATH\n"
    )
    assert _catalog_ast_references(injected) != []


def test_the_declared_catalog_lineage_is_recorded_as_measured() -> None:
    """T-22-35: EMS's own authority document declares the catalog in
    `source_lineage.catalog_reference` with `required_for_deterministic_compilation: false`, so EMS
    itself does not require it for this decision. Its declared sha256 does not match the sha256 of
    the catalog blob actually at the pin.

    That mismatch is the measured state of EMS's own committed data at this pin. It is neither
    Hayes' defect nor Hayes' to repair: `../ems` is read-only. Both digests are pinned here as
    measured. A future change in either direction is a re-measurement to be recorded under
    override 13, never a failure to be tuned away."""
    blobs = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    document = _real_authority_document()
    reference = document["source_lineage"]["catalog_reference"]
    assert reference["relative_path"] == r.EMS_CONTROL_CATALOG_PATH
    assert reference["required_for_deterministic_compilation"] is False
    assert reference["sha256"] == _DECLARED_CATALOG_SHA256

    _mode, catalog_blob = blobs[r.EMS_CONTROL_CATALOG_PATH]
    assert catalog_blob == _MEASURED_CATALOG_BLOB
    catalog_bytes = reader.read_blob_bytes(catalog_blob, repository_root=EMS_ROOT)
    assert len(catalog_bytes) == _MEASURED_CATALOG_SIZE
    assert hashlib.sha256(catalog_bytes).hexdigest() == _MEASURED_CATALOG_SHA256
    assert reference["sha256"] != hashlib.sha256(catalog_bytes).hexdigest()


def test_the_population_work_did_not_turn_the_resolver_constant(tmp_path: Path) -> None:
    """T-22-26, D22-08 re-exercised after the sweep and citation work. One synthetic document holds
    two controls, and one whole-population sweep drives the first to `NOT_APPLICABLE` and the
    second to `APPLICABLE`. Each record is cited and none is reported uncited. The single-control
    entry point reaches both branches too."""
    second_id = "SYN-CTRL-002"
    second = _with(
        _synthetic_control(when={"production": r.CLASSIFICATION_KNOWN_TRUE}),
        control_id=second_id,
    )
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN), second]
    )
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert [(g["control_id"], g["code"], g["applicability"]) for g in swept] == [
        (_SYN_CONTROL_ID, r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE),
        (second_id, r.RESOLVED_APPLICABLE, r.APPLICABLE),
    ]
    assert r.uncited_resolutions(swept) == ()
    for control_id, expected in (
        (_SYN_CONTROL_ID, r.NOT_APPLICABLE),
        (second_id, r.APPLICABLE),
    ):
        single = r.resolve_control_applicability(
            control_id,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=dict(_SYN_WHEN),
        )
        assert single["applicability"] == expected



# =================================================================================================
# Plan 22-04 Task 2: the D22-05 origin/main record, asserted equal to the family Phase 20 itself
# measured, and the D22-08 phase-close reachability re-exercise.
# =================================================================================================

_PHASE_TWENTY_TABLE_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "20-read-only-reconciliation-of-origin-main"
    / "20-06-SUMMARY.md"
)
_ORIGIN_MAIN_RECORD_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "22-ems-classification-applicability-resolution"
    / "22-ORIGIN-MAIN-ROWS.md"
)
_FAMILY_CLAUSE_PREFIX: Final[str] = "classification-and-applicability /"

# Pre-registered by the planner and re-measured by the orchestrator before dispatch (2026-09-18):
# exactly six rows of Phase 20's committed table carry this family's clause.
_MEASURED_FAMILY_ROW_COUNT: Final[int] = 6


def _table_cells(line: str) -> list[str]:
    """The cells of one Markdown table row, stripped, with the outer empty cells dropped."""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _unmark(cell: str) -> str:
    """A cell's text with Markdown code and bold markers removed."""
    return cell.replace("`", "").replace("**", "").strip()


def _phase_twenty_family(summary_text: str) -> dict[str, tuple[str, str]]:
    """Path -> (technical, final) for every row of Phase 20's committed tables whose clause column
    begins with the classification-and-applicability family. The column layout is Path, Technical,
    Final, Clause / relation, deciding fact, in every one of that document's J11 tables."""
    family: dict[str, tuple[str, str]] = {}
    for line in summary_text.splitlines():
        if not line.startswith("| `"):
            continue
        cells = _table_cells(line)
        if len(cells) < 5 or not cells[3].startswith(_FAMILY_CLAUSE_PREFIX):
            continue
        path = _unmark(cells[0])
        assert path not in family, f"duplicate Phase 20 row: {path}"
        family[path] = (_unmark(cells[1]), _unmark(cells[2]))
    return family


def _recorded_rows(record_text: str) -> dict[str, tuple[str, str, str]]:
    """Path -> (technical, final, reason) for every row of the D22-05 record's table."""
    rows: dict[str, tuple[str, str, str]] = {}
    for line in record_text.splitlines():
        if not line.startswith("| `"):
            continue
        cells = _table_cells(line)
        assert len(cells) == 4, f"a record row does not carry four cells: {line}"
        path = _unmark(cells[0])
        assert path not in rows, f"duplicate record row: {path}"
        rows[path] = (_unmark(cells[1]), _unmark(cells[2]), cells[3].strip())
    return rows


def _origin_main_record_problems(record_text: str, summary_text: str) -> list[str]:
    """Every way the record departs from Phase 20's own measured family: a row omitted, a row
    invented, or a state recorded other than as measured (the final state is the disposition, so a
    technical state written into the final column is caught here)."""
    family = _phase_twenty_family(summary_text)
    recorded = _recorded_rows(record_text)
    problems = [f"omitted from the record: {p}" for p in sorted(family) if p not in recorded]
    problems += [f"invented by the record: {p}" for p in sorted(recorded) if p not in family]
    for path in sorted(set(family) & set(recorded)):
        technical, final, _reason = recorded[path]
        if (technical, final) != family[path]:
            problems.append(f"{path}: recorded {(technical, final)}, measured {family[path]}")
    return problems


def test_the_origin_main_record_names_every_classification_and_applicability_row() -> None:
    """T-22-41, D22-05: the record names exactly the family Phase 20's own committed table
    measured -- neither a row omitted nor a row invented -- with each row's technical and final
    states as measured. The parsed count is asserted first, so a parse that found nothing cannot
    make an empty record pass."""
    summary_text = _PHASE_TWENTY_TABLE_PATH.read_text(encoding="utf-8")
    family = _phase_twenty_family(summary_text)
    assert len(family) == _MEASURED_FAMILY_ROW_COUNT, sorted(family)

    record_text = _ORIGIN_MAIN_RECORD_PATH.read_text(encoding="utf-8")
    assert set(_recorded_rows(record_text)) == set(family)
    assert _origin_main_record_problems(record_text, summary_text) == []


def test_the_origin_main_record_equality_check_fires_on_an_omitted_row() -> None:
    """The load-bearing leg for the test above, against an in-memory copy of the record with one
    real row removed. No committed document is edited."""
    summary_text = _PHASE_TWENTY_TABLE_PATH.read_text(encoding="utf-8")
    record_text = _ORIGIN_MAIN_RECORD_PATH.read_text(encoding="utf-8")
    withheld = "schemas/classification_snapshot.schema.json"
    lines = record_text.splitlines()
    kept = [line for line in lines if not line.startswith(f"| `{withheld}`")]
    assert len(kept) == len(lines) - 1
    assert _origin_main_record_problems("\n".join(kept), summary_text) == [
        f"omitted from the record: {withheld}"
    ]

    # And a technical state written where the final state belongs is caught too.
    blocked = "onboarding_applicability.py"
    relabelled = record_text.replace(
        f"| `{blocked}` | adapt | blocked-pending-authority |",
        f"| `{blocked}` | adapt | adapt |",
    )
    assert relabelled != record_text
    assert _origin_main_record_problems(relabelled, summary_text) == [
        f"{blocked}: recorded ('adapt', 'adapt'), measured ('adapt', 'blocked-pending-authority')"
    ]


def test_every_recorded_origin_main_row_carries_a_non_empty_reason() -> None:
    """T-22-41: every recorded row says why it was not drawn on, and there are six of them, so a
    record of zero rows cannot pass."""
    recorded = _recorded_rows(_ORIGIN_MAIN_RECORD_PATH.read_text(encoding="utf-8"))
    assert len(recorded) == _MEASURED_FAMILY_ROW_COUNT, sorted(recorded)
    empty = [path for path, (_technical, _final, reason) in recorded.items() if not reason]
    assert empty == [], empty


def _origin_main_draws(text: str, paths: list[str]) -> list[str]:
    """Every recorded path, or its module basename, that appears in `text`."""
    needles = sorted(set(paths) | {Path(path).name.split(".")[0] for path in paths})
    return [needle for needle in needles if needle in text]


def test_no_shipped_demo1a_module_draws_on_an_origin_main_row() -> None:
    """T-22-43, D22-05 operationally: no shipped `src/hayes_verify/demo1a_*.py` module names any of
    the six recorded paths or their module basenames. The same helper is observed firing on an
    injected reference, so a clean result is not a helper that can report nothing."""
    paths = sorted(_recorded_rows(_ORIGIN_MAIN_RECORD_PATH.read_text(encoding="utf-8")))
    assert len(paths) == _MEASURED_FAMILY_ROW_COUNT
    modules = sorted((REPO_ROOT / "src" / "hayes_verify").glob("demo1a_*.py"))
    assert _MODULE_SOURCE_PATH in modules, "the module scan surface does not reach the resolver"

    draws: dict[str, list[str]] = {}
    for module in modules:
        found = _origin_main_draws(module.read_text(encoding="utf-8"), paths)
        if found:
            draws[module.name] = found
    assert draws == {}, draws

    source = _MODULE_SOURCE_PATH.read_text(encoding="utf-8")
    injected = source + "\nimport onboarding_classification\n"
    assert _origin_main_draws(injected, paths) == ["onboarding_classification"]


def test_the_phase_closes_with_both_resolving_branches_still_reachable(tmp_path: Path) -> None:
    """T-22-44, the developer's D22-08 re-exercised one final time at phase close: the synthetic
    fixture still drives the resolver to `NOT_APPLICABLE` and to `APPLICABLE`, through both the
    single-control entry point and the whole-population sweep, each outcome cited."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    outcomes = []
    for target in (
        dict(_SYN_WHEN),
        {
            "production": r.CLASSIFICATION_KNOWN_TRUE,
            "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
        },
    ):
        single = r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target,
        )
        (swept,) = r.resolve_every_control(
            ems_commit=commit, ems_repository_root=repo, target_classification=target
        )
        assert swept == single
        assert r.uncited_resolutions((single,)) == ()
        # Plan 22-11 (GC-WR-04): each resolved record names the Hayes-hypothetical shapes applied.
        assert single["resolution_basis"] == _expected_resolution_basis()
        outcomes.append((single["code"], single["applicability"]))
    assert outcomes == [
        (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE),
        (r.RESOLVED_APPLICABLE, r.APPLICABLE),
    ]


# =================================================================================================
# Plan 22-05 (gap closure): 22-REVIEW.md CR-03 (a duplicated `control_id`), CR-04 (a malformed
# element of `controls`, or a malformed requested id) and CR-05 (a sweep that returned an empty
# tuple). Every record must be about one identified entry, and a sweep is never empty.
# =================================================================================================

_DUPLICATED_ID: Final[str] = "SYN-1"
_UNIQUE_OTHER_ID: Final[str] = "SYN-OTHER"
_WELL_FORMED_ID: Final[str] = "SYN-OK"


def _resolving_entry(control_id: object) -> dict:
    """The synthetic control under `control_id`: it resolves `NOT_APPLICABLE` under the matching
    target whenever its id is accepted as its own."""
    return _with(_synthetic_control(when=_SYN_WHEN), control_id=control_id)


def _id_less_resolving_entry() -> dict:
    """The synthetic control with its `control_id` key deleted, so nothing identifies it."""
    return _with(_synthetic_control(when=_SYN_WHEN), control_id=_OMIT)


# CR-03's four entry shapes: A resolves, B carries a `null` rule and a `null` authority, C alone
# resolves `APPLICABLE` under the matching target, and `other` is a unique resolving entry.
_DUPLICATE_ENTRY_BUILDERS: Final[dict[str, Callable[[], dict]]] = {
    "A": lambda: _resolving_entry(_DUPLICATED_ID),
    "B": lambda: _with(
        _resolving_entry(_DUPLICATED_ID), not_applicable_rule=None, not_applicable_authority=None
    ),
    "C": lambda: _with(
        _synthetic_control(when={"production": r.CLASSIFICATION_KNOWN_TRUE}),
        control_id=_DUPLICATED_ID,
    ),
    "other": lambda: _resolving_entry(_UNIQUE_OTHER_ID),
}


@pytest.mark.parametrize(
    "layout",
    [
        pytest.param(("A", "B"), id="a_then_b"),
        pytest.param(("B", "A"), id="b_then_a"),
        pytest.param(("A", "C"), id="a_then_c"),
        pytest.param(("A", "A", "A"), id="three_copies"),
        pytest.param(("B", "other", "A"), id="non_adjacent"),
    ],
)
def test_duplicate_control_ids_refuse_as_ambiguous_in_both_entry_points(
    tmp_path: Path, layout: tuple[str, ...]
) -> None:
    """CR-03, T-22-49: two or more well-formed entries sharing one `control_id` cannot be told
    apart by that id, so every record carrying it refuses `EMS_CONTROL_ENTRY_AMBIGUOUS` in the
    sweep, and the single call for that id returns a record equal to each. `a_then_b` is the
    orchestrator's reproduction; before plan 22-05 all three records were
    `RESOLVED_NOT_APPLICABLE`, taken from the first entry, and `b_then_a` flipped the answer."""
    controls = [_DUPLICATE_ENTRY_BUILDERS[letter]() for letter in layout]
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert len(swept) == len(controls)
    duplicated = [record for record in swept if record["control_id"] == _DUPLICATED_ID]
    assert len(duplicated) == sum(letter != "other" for letter in layout)
    for record in duplicated:
        assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, record["code"]
        assert record["code"] == r.EMS_CONTROL_ENTRY_AMBIGUOUS, record["code"]
        assert len(record["applicability_rule_citations"]) == 1
        assert record["ems_unresolved_reason"] is None
        assert record["ems_required_non_repository_authority"] is None
    single = r.resolve_control_applicability(
        _DUPLICATED_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    for record in duplicated:
        assert single == record
    if "other" in layout:
        (other,) = [record for record in swept if record["control_id"] == _UNIQUE_OTHER_ID]
        assert other["code"] == r.RESOLVED_NOT_APPLICABLE


def test_the_review_malformed_entries_reproduction_refuses_as_malformed(tmp_path: Path) -> None:
    """CR-04, T-22-50: the orchestrator's reproduction, exactly. Each of the four elements
    identifies no control, so each yields its own `EMS_CONTROL_ENTRY_MALFORMED` record with
    `control_id` `None` -- before plan 22-05 all four were `RESOLVED_NOT_APPLICABLE`, borrowed from
    the id-less resolving entry."""
    controls = ["garbage", 42, None, _id_less_resolving_entry()]
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert len(swept) == 4
    for position, record in enumerate(swept):
        assert record["control_id"] is None, (position, record)
        assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, (position, record["code"])
        assert record["code"] == r.EMS_CONTROL_ENTRY_MALFORMED, (position, record["code"])
        assert len(record["applicability_rule_citations"]) == 1, position
    assert r.uncited_resolutions(swept) == ()


def _malformed_element_kinds() -> list[tuple[str, object]]:
    """The nineteen element kinds of 22-05-PLAN.md's CR-04 enumeration, each labelled. Every
    mapping kind that has an id slot is built from `_synthetic_control`, so it would resolve if its
    id were accepted."""
    return [
        ("string_garbage", "garbage"),
        ("string_empty", ""),
        ("number_42", 42),
        ("number_0", 0),
        ("number_1_5", 1.5),
        ("true", True),
        ("false", False),
        ("null", None),
        ("empty_list", []),
        ("list_of_one", [1]),
        ("empty_mapping", {}),
        ("null_id", _resolving_entry(None)),
        ("id_less_resolving_entry", _id_less_resolving_entry()),
        ("id_empty_string", _resolving_entry("")),
        ("id_integer_one", _resolving_entry(1)),
        ("id_true", _resolving_entry(True)),
        ("id_float_one", _resolving_entry(1.0)),
        ("id_list", _resolving_entry(["x"])),
        ("id_mapping", _resolving_entry({})),
    ]


def test_every_malformed_element_kind_refuses_as_malformed(tmp_path: Path) -> None:
    """CR-04, T-22-50: one document, a well-formed resolving `SYN-OK` first and then all nineteen
    malformed kinds. `SYN-OK` is the unaffected control and still resolves; every malformed kind
    yields its own `EMS_CONTROL_ENTRY_MALFORMED` record with `control_id` `None`, asserted by
    position with the kind named, and no record but `SYN-OK`'s carries `NOT_APPLICABLE`."""
    kinds = _malformed_element_kinds()
    assert len(kinds) == 19
    controls = [_resolving_entry(_WELL_FORMED_ID), *(element for _label, element in kinds)]
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert len(swept) == 20
    well_formed, *malformed = swept
    assert well_formed["control_id"] == _WELL_FORMED_ID
    assert well_formed["code"] == r.RESOLVED_NOT_APPLICABLE
    observed = [
        (label, record["control_id"], record["applicability"], record["code"])
        for (label, _element), record in zip(kinds, malformed, strict=True)
    ]
    assert [row[:3] for row in observed] == [
        (label, None, r.APPLICABILITY_UNRESOLVED) for label, _element in kinds
    ], observed
    for (label, _element), record in zip(kinds, malformed, strict=True):
        assert record["code"] == r.EMS_CONTROL_ENTRY_MALFORMED, (label, record["code"])
        assert len(record["applicability_rule_citations"]) == 1, label
    assert [
        record["control_id"] for record in swept if record["applicability"] == r.NOT_APPLICABLE
    ] == [_WELL_FORMED_ID]


@pytest.mark.parametrize(
    "requested",
    [
        pytest.param(None, id="none"),
        pytest.param("", id="empty_string"),
        pytest.param(1, id="integer_one"),
        pytest.param(True, id="boolean_true"),
        pytest.param(1.0, id="float_one"),
        pytest.param(["x"], id="list_value"),
        pytest.param({}, id="mapping_value"),
    ],
)
def test_a_requested_control_id_that_is_not_a_non_empty_string_raises(
    tmp_path: Path, requested: object
) -> None:
    """CR-04, T-22-51: a requested `control_id` that is not a non-empty string cannot identify a
    control, so it is the caller's own argument failing -- `ApplicabilityPreconditionError`, never
    a lookup. The document holds `SYN-OK`, an id-less resolving entry and an integer-id resolving
    entry: before plan 22-05, `None` matched the id-less entry and `1`, `True` and `1.0` matched
    the integer id, each resolving `NOT_APPLICABLE`."""
    controls = [
        _resolving_entry(_WELL_FORMED_ID),
        _id_less_resolving_entry(),
        _resolving_entry(1),
    ]
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    try:
        got = r.resolve_control_applicability(
            requested,  # type: ignore[arg-type]
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=dict(_SYN_WHEN),
        )
    except r.ApplicabilityPreconditionError as exc:
        assert "control_id" in str(exc)
    else:
        pytest.fail(
            f"requested {requested!r} resolved to {got['code']} / {got['applicability']}"
            " instead of raising"
        )


def _population_document_bytes(**overrides: object) -> bytes:
    """A valid document's bytes with each top-level key replaced, or deleted via `_OMIT`."""
    document = _valid_document(controls=[])
    for key, value in overrides.items():
        if value is _OMIT:
            document.pop(key, None)
        else:
            document[key] = value
    return json.dumps(document).encode("utf-8")


_UNRECOGNISED_VOCABULARY: Final[list[str]] = ["APPLICABLE", "NOT_APPLICABLE"]

# The twenty admitted shapes of 22-05-PLAN.md's CR-05 enumeration: every document read from an
# admitted source that has no enumerable population. `unparseable`, `controls_empty`,
# `controls_not_list` and `bad_semantics_and_no_controls` are the orchestrator's reproduction.
_NO_POPULATION_SHAPES: Final[list[tuple[str, bytes]]] = [
    ("unparseable", b"{ not json"),
    ("not_utf8", b"\xff\xfe{}"),
    ("json_null", b"null"),
    ("json_number", b"42"),
    ("json_string", b'"x"'),
    ("json_list", b"[]"),
    ("json_empty_mapping", b"{}"),
    ("controls_absent", _population_document_bytes(controls=_OMIT)),
    ("controls_null", _population_document_bytes(controls=None)),
    ("controls_not_list", _population_document_bytes(controls={"a": 1})),
    ("controls_string", _population_document_bytes(controls="x")),
    ("controls_zero", _population_document_bytes(controls=0)),
    ("controls_empty", _population_document_bytes(controls=[])),
    *(
        (
            f"bad_vocabulary_{label}",
            _population_document_bytes(
                applicability_vocabulary=_UNRECOGNISED_VOCABULARY, controls=value
            ),
        )
        for label, value in (
            ("controls_absent", _OMIT),
            ("controls_null", None),
            ("controls_not_list", {"a": 1}),
            ("controls_string", "x"),
            ("controls_zero", 0),
            ("controls_empty", []),
        )
    ),
    ("bad_semantics_and_no_controls", b'{"controls": null}'),
]


@pytest.mark.parametrize(
    "content",
    [pytest.param(content, id=shape_id) for shape_id, content in _NO_POPULATION_SHAPES],
)
def test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal(
    tmp_path: Path, content: bytes
) -> None:
    """CR-05, T-22-52, D22-06: a source that was admitted and read, but holds no enumerable
    population, sweeps to exactly one record -- never `()`, which a count cannot tell apart from
    "nothing to resolve". That record carries the code the single call reports for the same
    commit, `control_id` `None`, no passthrough and exactly the one citation naming what was read,
    so `uncited_resolutions` is silent over it and reports it the moment the citation is stripped.
    Before plan 22-05 every one of these twenty shapes swept to `()`."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="no-population", content=content
    )
    swept = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo
    )
    assert len(swept) == 1, swept
    (record,) = swept
    assert record["control_id"] is None
    assert record["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert record["code"] == single["code"]
    assert record["ems_unresolved_reason"] is None
    assert record["ems_required_non_repository_authority"] is None
    (citation,) = record["applicability_rule_citations"]
    assert citation["ems_commit"] == commit
    assert citation["path"] == r.EMS_APPLICABILITY_AUTHORITY_PATH
    assert re.fullmatch(r"[0-9a-f]{40}", citation["blob"])
    assert record["applicability_rule_citations"] == single["applicability_rule_citations"]
    assert r.uncited_resolutions(swept) == ()
    stripped = copy.deepcopy(swept)
    stripped[0]["applicability_rule_citations"] = []
    assert r.uncited_resolutions(stripped) == tuple(stripped)


def test_a_sweep_over_a_refused_source_returns_one_uncited_refusal(tmp_path: Path) -> None:
    """CR-05, T-22-52: a source refused before admission read nothing, so its one record carries
    `EMS_SOURCE_REFUSED_AS_AUTHORITY`, `control_id` `None` and no citation, and is correctly not
    reported uncited. Before plan 22-05 this sweep was `()`."""
    repo, commit = _throwaway_empty_repository(tmp_path, name="refused-population")
    swept = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    assert len(swept) == 1, swept
    (record,) = swept
    assert record["code"] == r.EMS_SOURCE_REFUSED_AS_AUTHORITY
    assert record["applicability"] == r.APPLICABILITY_UNRESOLVED
    assert record["control_id"] is None
    assert record["applicability_rule_citations"] == []
    assert r.uncited_resolutions(swept) == ()


# Plan 22-05 Task 2: one load-bearing leg per new refusal, in `_load_bearing_pair`'s shape -- the
# real module's answer first, then the named predicate neutralised in memory with `raising=True`,
# then the neutralised module's answer. Each leg installs its stand-in into the module; none
# defines a stand-in it never installs (the shape WR-06 found).


def _sweep_codes(repo: Path, commit: str) -> list[tuple[str | None, str]]:
    """`(control_id, code)` for every record of one sweep under the matching target."""
    return [
        (record["control_id"], record["code"])
        for record in r.resolve_every_control(
            ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
        )
    ]


def test_the_control_entry_well_formedness_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-04, T-22-50: over one resolving entry with no `control_id`, the real module refuses
    `EMS_CONTROL_ENTRY_MALFORMED`. With `_control_entry_well_formed` neutralised to always pass,
    the same sweep gives the wrong answer `RESOLVED_NOT_APPLICABLE` for an entry nothing
    identifies -- so the check is what makes the difference."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_id_less_resolving_entry()]
    )
    real = _sweep_codes(repo, commit)
    monkeypatch.setattr(r, "_control_entry_well_formed", lambda _entry: True, raising=True)
    neutralised = _sweep_codes(repo, commit)
    assert real == [(None, r.EMS_CONTROL_ENTRY_MALFORMED)]
    assert neutralised == [(None, r.RESOLVED_NOT_APPLICABLE)]


def test_the_control_id_sharing_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-03, T-22-49: over `[A, B]` sharing one id, the real module refuses both as
    `EMS_CONTROL_ENTRY_AMBIGUOUS`. With `_control_id_shared` neutralised to always report "not
    shared", the same sweep gives each entry its own contradictory answer under one id --
    `RESOLVED_NOT_APPLICABLE` then `EMS_NOT_APPLICABLE_RULE_ABSENT` -- so the check is what makes
    the difference."""
    controls = [_DUPLICATE_ENTRY_BUILDERS["A"](), _DUPLICATE_ENTRY_BUILDERS["B"]()]
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    real = _sweep_codes(repo, commit)
    monkeypatch.setattr(r, "_control_id_shared", lambda _entry, _document: False, raising=True)
    neutralised = _sweep_codes(repo, commit)
    assert real == [
        (_DUPLICATED_ID, r.EMS_CONTROL_ENTRY_AMBIGUOUS),
        (_DUPLICATED_ID, r.EMS_CONTROL_ENTRY_AMBIGUOUS),
    ]
    assert neutralised == [
        (_DUPLICATED_ID, r.RESOLVED_NOT_APPLICABLE),
        (_DUPLICATED_ID, r.EMS_NOT_APPLICABLE_RULE_ABSENT),
    ]


def test_the_requested_control_id_precondition_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-04, T-22-51: over a document holding an id-less resolving entry, the real module raises
    `ApplicabilityPreconditionError` for a requested `control_id` of `None`. With `_is_control_id`
    neutralised to always pass, the same request matches the id-less entry and gives the wrong
    answer `RESOLVED_NOT_APPLICABLE` -- so the check is what makes the difference. Plan 22-08
    inlined the two requests, which a nested helper used to make, so the stand-in guard
    (`test_no_load_bearing_leg_defines_a_stand_in_it_never_installs`) holds without an exemption;
    the requests and assertions are unchanged."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_id_less_resolving_entry()]
    )
    with pytest.raises(r.ApplicabilityPreconditionError):
        r.resolve_control_applicability(
            None,  # type: ignore[arg-type]
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=dict(_SYN_WHEN),
        )
    monkeypatch.setattr(r, "_is_control_id", lambda _value: True, raising=True)
    neutralised = r.resolve_control_applicability(
        None,  # type: ignore[arg-type]
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert (neutralised["control_id"], neutralised["code"]) == (None, r.RESOLVED_NOT_APPLICABLE)


def test_the_population_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-05, T-22-52: over an unparseable registry blob, the real module sweeps to one cited
    `EMS_SOURCE_DOCUMENT_UNREADABLE` record. With `_enumerable_controls` neutralised to return an
    empty list, the same sweep gives the wrong answer `()` -- indistinguishable from nothing to
    resolve -- so the population refusal is what makes the difference."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="population-leg", content=b"{ not json"
    )
    real = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    monkeypatch.setattr(r, "_enumerable_controls", lambda _document: [], raising=True)
    neutralised = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    assert [
        (record["control_id"], record["code"], len(record["applicability_rule_citations"]))
        for record in real
    ] == [(None, r.EMS_SOURCE_DOCUMENT_UNREADABLE, 1)]
    assert neutralised == ()


# =================================================================================================
# Plan 22-06 (gap closure): 22-REVIEW.md CR-01 (any non-null authority applied a rule), CR-02 (a
# correctly-kinded rule's extra keys silently dropped), WR-01 (a rule keyed on `UNKNOWN` or on an
# undeclared field) and WR-07 (a `classification_vocabulary` that ignored extra keys). Each value is
# read only in the one shape this module declares; everything else refuses by name.
# =================================================================================================

# The twenty-six non-null authority values of 22-06-PLAN.md's CR-01 walk, covering every JSON
# type. The first seven are 22-REVIEW.md's own reproductions: `""`, `false`, `0`, `[]`, `{}`,
# `"null"` and `"  \n"`. Before plan 22-06 every one of them was accepted as authority.
_NON_NULL_AUTHORITY_VALUES: Final[tuple[object, ...]] = (
    "",
    False,
    0,
    [],
    {},
    "null",
    "  \n",
    True,
    1,
    -1,
    0.0,
    2.5,
    " ",
    "\n",
    "\t",
    "\u0000",
    "NULL",
    "None",
    "false",
    "0",
    "SYN-AUTH",
    " SYN-AUTH",
    "SYN\nAUTH",
    [None],
    ["SYN-AUTH"],
    {"a": 1},
)


@pytest.mark.parametrize(
    "target_classification",
    [
        pytest.param(dict(_SYN_WHEN), id="known_and_matching"),
        pytest.param(
            {
                "production": r.CLASSIFICATION_KNOWN_TRUE,
                "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
            },
            id="known_and_mismatching",
        ),
        pytest.param(
            {
                "production": r.CLASSIFICATION_UNKNOWN,
                "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
            },
            id="unknown_fact",
        ),
    ],
)
def test_an_unrecognised_not_applicable_authority_refuses(
    tmp_path: Path, target_classification: dict[str, str]
) -> None:
    """CR-01, T-22-59: one document, twenty-six resolving controls `SYN-AUTH-01`..`SYN-AUTH-26`,
    each carrying one non-null authority value outside the one recognised shape. Every record
    refuses `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` whether the target matches, mismatches or
    is unknown -- the authority gate precedes the target check. Before plan 22-06 the matching
    target gave `RESOLVED_NOT_APPLICABLE` and the mismatching one `RESOLVED_APPLICABLE` for all
    twenty-six, and the unknown fact `TARGET_CLASSIFICATION_UNKNOWN`, the wrong reason."""
    controls = [
        _with(
            _synthetic_control(when=_SYN_WHEN),
            control_id=f"SYN-AUTH-{number:02d}",
            not_applicable_authority=value,
        )
        for number, value in enumerate(_NON_NULL_AUTHORITY_VALUES, start=1)
    ]
    assert len(controls) == 26
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=controls)
    swept = r.resolve_every_control(
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=target_classification,
    )
    assert len(swept) == 26
    pairs = list(zip(_NON_NULL_AUTHORITY_VALUES, swept, strict=True))
    answered = [
        (value, record["code"])
        for value, record in pairs
        if record["applicability"] != r.APPLICABILITY_UNRESOLVED
    ]
    assert answered == [], answered
    wrong_reason = [
        (value, record["code"])
        for value, record in pairs
        if record["code"] != r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    ]
    assert wrong_reason == [], wrong_reason


@pytest.mark.parametrize(
    ("when", "target_classification"),
    [
        pytest.param(
            {"production": r.CLASSIFICATION_UNKNOWN},
            {"production": r.CLASSIFICATION_KNOWN_TRUE},
            id="when_unknown_state",
        ),
        pytest.param(
            {"": r.CLASSIFICATION_KNOWN_FALSE},
            {"": r.CLASSIFICATION_KNOWN_FALSE},
            id="when_empty_field_name",
        ),
        pytest.param(
            {"production\n": r.CLASSIFICATION_KNOWN_FALSE},
            {"production\n": r.CLASSIFICATION_KNOWN_FALSE},
            id="when_unstripped_field_name",
        ),
        pytest.param(
            {"not_a_field": r.CLASSIFICATION_KNOWN_FALSE},
            {"not_a_field": r.CLASSIFICATION_KNOWN_FALSE},
            id="when_undeclared_field",
        ),
    ],
)
def test_a_rule_naming_an_unknown_state_or_an_undeclared_field_is_unrecognised(
    tmp_path: Path, when: dict[str, str], target_classification: dict[str, str]
) -> None:
    """WR-01, T-22-61: a rule may read only field names the document itself declares in
    `classification_vocabulary.fields`, and only in a known state. A `when` keyed on `UNKNOWN` can
    never match a known target, and a `when` keyed on `""`, `"production\n"` or an undeclared
    name reads a fact EMS never declared. Each refuses `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`;
    before plan 22-06 each resolved whenever the target supplied that exact key."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=when)]
    )
    got = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(target_classification),
    )
    assert got["applicability"] == r.APPLICABILITY_UNRESOLVED, got["code"]
    assert got["code"] == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED, got["code"]


# Plan 22-06 Task 2: one load-bearing leg per new recogniser, in `_load_bearing_pair`'s shape -- the
# real module's answer first, then the named predicate neutralised in memory with `raising=True`,
# then the neutralised module's answer -- and the provenance guard on both hypothetical kinds. Each
# leg installs its stand-in into the module; none defines a stand-in it never installs.

# 22-REVIEW.md CR-02's reproduction rule, verbatim: the recognised kind and `when`, plus an `unless`
# and a `match` the committed module silently dropped.
_REVIEW_EXTRA_KEY_RULE: Final[object] = dict(_UNRECOGNISED_RULE_SHAPES)[
    "extra_keys_unless_and_match"
]


def test_the_not_applicable_authority_recognition_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """CR-01, T-22-59: over a resolving entry whose authority is `""`, the real module refuses
    `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`. With `_not_applicable_authority_recognised`
    neutralised to always pass, the same entry gives the wrong answer `None` -- it resolves, an
    empty string standing as the authority to apply the rule."""
    entry = _with(_synthetic_control(when=_SYN_WHEN), not_applicable_authority="")
    document = _valid_document(controls=[entry])
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_not_applicable_authority_recognised", entry=entry, document=document
    )
    assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    assert neutralised is None


def test_the_rule_key_set_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """CR-02, T-22-60, T-22-63: over the review's `unless`/`match` rule, the real module refuses
    `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`. With `_rule_keys_recognised` neutralised to
    always pass, the same entry gives the wrong answer `None` -- it resolves with both extra keys
    silently dropped, exactly as the module did before plan 22-06."""
    entry = _with(
        _synthetic_control(when=_SYN_WHEN),
        not_applicable_rule=copy.deepcopy(_REVIEW_EXTRA_KEY_RULE),
    )
    document = _valid_document(controls=[entry])
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_rule_keys_recognised", entry=entry, document=document
    )
    assert real == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    assert neutralised is None


def test_the_known_state_check_on_a_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-01, T-22-61: over a rule `{"production": "UNKNOWN"}` and a target `production`
    `KNOWN_TRUE`, the real module refuses `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`. With
    `_rule_when_recognised` neutralised to always pass, the same entry gives the wrong answer
    `None` -- a rule that can never match resolves, and the record would read `APPLICABLE`."""
    entry = _synthetic_control(when={"production": r.CLASSIFICATION_UNKNOWN})
    document = _valid_document(controls=[entry])
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_rule_when_recognised",
        entry=entry,
        document=document,
        target_classification={"production": r.CLASSIFICATION_KNOWN_TRUE},
    )
    assert real == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    assert neutralised is None


def test_the_declared_field_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-01, T-22-61: over a rule keyed on `not_a_field`, which the document never declares, and a
    target supplying exactly that key, the real module refuses
    `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`. With `_rule_fields_declared` neutralised to
    always pass, the same entry gives the wrong answer `None` -- the rule reads a fact EMS never
    declared. The target keyword is what makes this observable: through `_SYN_WHEN` the neutralised
    answer would be `TARGET_CLASSIFICATION_UNKNOWN` instead."""
    when = {"not_a_field": r.CLASSIFICATION_KNOWN_FALSE}
    entry = _synthetic_control(when=when)
    document = _valid_document(controls=[entry])
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_rule_fields_declared",
        entry=entry,
        document=document,
        replacement=lambda _when, _document: True,
        target_classification=dict(when),
    )
    assert real == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    assert neutralised is None


def test_the_classification_vocabulary_key_set_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-07, T-22-62: over a `classification_vocabulary` carrying the review's extra
    `unknown_is_false_for` flag, the real module refuses
    `EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED`. With
    `_classification_vocabulary_keys_recognised` neutralised to always pass, the same document
    gives the wrong answer `None` -- a new EMS flag about unknown facts passes unnoticed."""
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    document["classification_vocabulary"] = _with(
        _VALID_CLASSIFICATION_VOCABULARY, unknown_is_false_for=["production"]
    )
    real, neutralised = _load_bearing_pair(
        monkeypatch,
        "_classification_vocabulary_keys_recognised",
        entry=entry,
        document=document,
    )
    assert real == r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
    assert neutralised is None


def test_the_classification_fields_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-07, T-22-62: over a `classification_vocabulary` whose `fields` is `[]`, the real module
    refuses `EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED`. With `_classification_fields_recognised`
    neutralised to always pass, the same document gives the wrong answer
    `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` -- the malformed vocabulary is accepted and the
    refusal moves to the entry, because no name is declared once the empty list is accepted."""
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    document["classification_vocabulary"] = _with(_VALID_CLASSIFICATION_VOCABULARY, fields=[])
    real, neutralised = _load_bearing_pair(
        monkeypatch, "_classification_fields_recognised", entry=entry, document=document
    )
    assert real == r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED
    assert neutralised == r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED


def test_the_recognised_kinds_are_labelled_hypothetical_and_absent_from_the_pinned_document() -> (
    None
):
    """T-22-64, the executable form of the prohibition against claiming either Hayes-declared shape
    is EMS's: both recognised kinds carry the `HAYES_HYPOTHETICAL_` prefix, and neither string's
    UTF-8 bytes occur anywhere in the real authority blob at the confirmed pin, read through the
    reader's own verbs exactly as `_real_authority_document` reads it."""
    kinds = (r.RECOGNISED_NOT_APPLICABLE_RULE_KIND, r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND)
    for kind in kinds:
        assert kind.startswith("HAYES_HYPOTHETICAL_"), kind
    blobs = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    raw = reader.read_blob_bytes(
        blobs[r.EMS_APPLICABILITY_AUTHORITY_PATH][1], repository_root=EMS_ROOT
    )
    assert raw, "the pinned authority blob read as empty"
    for kind in kinds:
        assert kind.encode("utf-8") not in raw, kind


# =================================================================================================
# Plan 22-07 (gap closure): 22-REVIEW.md WR-03 (an unhashable or malformed target, and a deeply
# nested registry blob, raised exceptions the module never promised), WR-04 (a git read failing
# after the precondition escaped raw or read as a content refusal) and WR-05 (a symlink or gitlink
# at the authority path was admitted or crashed). Every missing object id below is synthetic
# (override 4); every object is built inside a throwaway repository through `_throwaway_git`.
# =================================================================================================

_SYNTHETIC_MISSING_BLOB: Final[str] = "deadbeef" * 5
_SYNTHETIC_MISSING_TREE: Final[str] = "feedface" * 5
_SYNTHETIC_GITLINK_COMMIT: Final[str] = "c0ffee00" * 5

# WR-03's eight malformed targets. `list_value` is the orchestrator's reproduction, verbatim.
_MALFORMED_TARGETS: Final[list[tuple[str, object]]] = [
    ("list_value", {"production": ["KNOWN_FALSE"], "internet_exposed": "KNOWN_FALSE"}),
    (
        "mapping_value",
        {"production": {"state": "KNOWN_FALSE"}, "internet_exposed": "KNOWN_FALSE"},
    ),
    ("integer_value", {"production": 0, "internet_exposed": "KNOWN_FALSE"}),
    ("null_value", {"production": None, "internet_exposed": "KNOWN_FALSE"}),
    ("out_of_vocabulary_state", {"production": "MAYBE", "internet_exposed": "KNOWN_FALSE"}),
    ("non_string_key", {**_SYN_WHEN, 1: "KNOWN_FALSE"}),
    ("whole_target_a_list", [["production", "KNOWN_FALSE"], ["internet_exposed", "KNOWN_FALSE"]]),
    ("whole_target_a_string", "KNOWN_FALSE"),
]


def _outcome_summary(got: object) -> object:
    """A compact view of what an entry point returned, for a failure message: `(code,
    applicability, citation count)` for one record, a list of `(control_id, code, citation count)`
    for a sweep."""
    if isinstance(got, dict):
        return (got["code"], got["applicability"], len(got["applicability_rule_citations"]))
    if isinstance(got, tuple):
        return [
            (record["control_id"], record["code"], len(record["applicability_rule_citations"]))
            for record in got
        ]
    return got


def _precondition_error_from(
    call: Callable[[], object], *, label: str
) -> r.ApplicabilityPreconditionError:
    """The `ApplicabilityPreconditionError` `call` raises. A returned record fails with that
    record's code in the message, so the committed module's wrong answer is what a RED shows; any
    other exception propagates unchanged, so a raw `TypeError` or `GitReadError` is quoted too."""
    try:
        got = call()
    except r.ApplicabilityPreconditionError as exc:
        return exc
    pytest.fail(f"{label} returned {_outcome_summary(got)!r} instead of raising")


def _both_entry_points(
    repo: Path, commit: str, *, target_classification: object = None
) -> dict[str, Callable[[], object]]:
    """The single-control call for `_SYN_CONTROL_ID` and the sweep, over one pin and one target."""
    return {
        "resolve_control_applicability": lambda: r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target_classification,  # type: ignore[arg-type]
        ),
        "resolve_every_control": lambda: r.resolve_every_control(
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target_classification,  # type: ignore[arg-type]
        ),
    }


@pytest.mark.parametrize(
    "target",
    [pytest.param(value, id=label) for label, value in _MALFORMED_TARGETS],
)
def test_a_malformed_target_classification_raises_the_precondition_error(
    tmp_path: Path, target: object
) -> None:
    """WR-03, T-22-68: a `target_classification` that is not `None` or a mapping from string field
    names to one of `EXPECTED_CLASSIFICATION_STATES` is the caller's own argument failing, so both
    entry points raise `ApplicabilityPreconditionError` naming it, against a resolving synthetic
    repository. Before plan 22-07 the list and mapping values raised a bare `TypeError` and aborted
    the sweep; the other six failed closed or were silently ignored."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    for label, call in _both_entry_points(
        repo, commit, target_classification=copy.deepcopy(target)
    ).items():
        exc = _precondition_error_from(call, label=label)
        assert "target_classification" in str(exc), (label, str(exc))


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(["KNOWN_FALSE"], id="list_value"),
        pytest.param({"state": "KNOWN_FALSE"}, id="mapping_value"),
    ],
)
def test_the_pure_walk_treats_a_non_string_fact_as_unknown(value: object) -> None:
    """WR-03, T-22-68: `applicability_refusal` stays callable directly with arbitrary input, and a
    fact that is not a string is not a known state -- `TARGET_CLASSIFICATION_UNKNOWN`, never an
    unhashable-type `TypeError` out of a set membership test."""
    entry = _synthetic_control(when=_SYN_WHEN)
    got = r.applicability_refusal(
        entry,
        document=_valid_document(controls=[entry]),
        target_classification={"production": value, "internet_exposed": "KNOWN_FALSE"},
    )
    assert got == r.TARGET_CLASSIFICATION_UNKNOWN


@pytest.mark.parametrize(
    "depth", [pytest.param(5000, id="5000"), pytest.param(100000, id="100000")]
)
def test_a_deeply_nested_registry_document_refuses_as_unreadable(
    tmp_path: Path, depth: int
) -> None:
    """WR-03, T-22-69: a registry blob of `depth` nested brackets exceeds the parser's recursion
    limit. The bytes were read, so both entry points refuse `EMS_SOURCE_DOCUMENT_UNREADABLE` with
    the one citation naming them -- never a `RecursionError` escaping the resolver."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name=f"nested-{depth}", content=b"[" * depth + b"]" * depth
    )
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo
    )
    assert _outcome_summary(single) == (
        r.EMS_SOURCE_DOCUMENT_UNREADABLE,
        r.APPLICABILITY_UNRESOLVED,
        1,
    )
    swept = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    assert _outcome_summary(swept) == [(None, r.EMS_SOURCE_DOCUMENT_UNREADABLE, 1)]


def _read_failure_repository(tmp_path: Path, kind: str) -> tuple[Path, str]:
    """WR-04's two partly unreadable repositories: an authority entry naming an absent blob, or a
    root tree naming an absent `registry` subtree. In both the commit and its root tree exist."""
    if kind == "blob_object_missing":
        return _throwaway_repository_with_registry_entry(
            tmp_path,
            name="missing-blob",
            mode="100644",
            object_type="blob",
            object_id=_SYNTHETIC_MISSING_BLOB,
        )
    return _throwaway_repository_with_missing_registry_tree(
        tmp_path, name="missing-subtree", tree_id=_SYNTHETIC_MISSING_TREE
    )


@pytest.mark.parametrize("kind", ["blob_object_missing", "subtree_object_missing"])
def test_a_git_read_failure_after_the_precondition_raises_rather_than_refusing(
    tmp_path: Path, kind: str
) -> None:
    """WR-04, T-22-70: the pin resolved, so a git read that then fails is not EMS content. Both
    entry points raise `ApplicabilityPreconditionError` chained to the underlying `GitReadError`.
    `blob_object_missing` is the orchestrator's reproduction: before plan 22-07 it escaped as a
    raw `GitReadError`, and `subtree_object_missing` returned the same uncited
    `EMS_SOURCE_REFUSED_AS_AUTHORITY` record as an absent path."""
    repo, commit = _read_failure_repository(tmp_path, kind)
    for label, call in _both_entry_points(
        repo, commit, target_classification=dict(_SYN_WHEN)
    ).items():
        exc = _precondition_error_from(call, label=label)
        assert isinstance(exc.__cause__, reader.GitReadError), (label, repr(exc.__cause__))


def _non_regular_entry_repository(tmp_path: Path, kind: str) -> tuple[Path, str]:
    """WR-05's two non-regular entries at the authority path: a symlink whose link-target bytes are
    a resolving synthetic document, or a gitlink naming a synthetic commit."""
    if kind == "symlink_120000":
        document = _valid_document(controls=[_synthetic_control(when=_SYN_WHEN)])
        return _throwaway_repository_with_registry_entry(
            tmp_path,
            name="symlink-entry",
            mode="120000",
            object_type="blob",
            content=json.dumps(document).encode("utf-8"),
        )
    return _throwaway_repository_with_registry_entry(
        tmp_path,
        name="gitlink-entry",
        mode="160000",
        object_type="commit",
        object_id=_SYNTHETIC_GITLINK_COMMIT,
    )


def _counting_blob_reads(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """A counting spy on the reader's own `read_blob_bytes`, installed with `raising=True` exactly
    as `test_the_sweep_walks_the_tree_once_and_reads_the_blob_once` installs it."""
    calls = {"read_blob_bytes": 0}
    real_read = reader.read_blob_bytes

    def _counting_read(*args: object, **kwargs: object) -> bytes:
        calls["read_blob_bytes"] += 1
        return real_read(*args, **kwargs)

    monkeypatch.setattr(reader, "read_blob_bytes", _counting_read, raising=True)
    return calls


@pytest.mark.parametrize("kind", ["symlink_120000", "gitlink_160000"])
def test_a_non_regular_tree_entry_at_the_authority_path_is_refused_as_authority(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str
) -> None:
    """WR-05, T-22-71: only a regular file at the authority path is what a checkout of the pinned
    commit holds there. A symlink or a gitlink is classified exactly as an absent path: both entry
    points refuse `EMS_SOURCE_REFUSED_AS_AUTHORITY` with no citation, and nothing is read.
    `symlink_120000` is the orchestrator's reproduction: before plan 22-07 it resolved
    `RESOLVED_NOT_APPLICABLE` from its link-target bytes, and the gitlink raised `GitReadError`."""
    repo, commit = _non_regular_entry_repository(tmp_path, kind)
    calls = _counting_blob_reads(monkeypatch)
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert _outcome_summary(single) == (
        r.EMS_SOURCE_REFUSED_AS_AUTHORITY,
        r.APPLICABILITY_UNRESOLVED,
        0,
    )
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert _outcome_summary(swept) == [(None, r.EMS_SOURCE_REFUSED_AS_AUTHORITY, 0)]
    assert calls == {"read_blob_bytes": 0}


def test_an_executable_regular_file_at_the_authority_path_is_admitted(tmp_path: Path) -> None:
    """WR-05, T-22-71's unaffected control: the resolving synthetic document at mode `100755` is a
    regular file, so it is admitted, read and resolves `RESOLVED_NOT_APPLICABLE` from both entry
    points exactly as it does at `100644`."""
    document = _valid_document(controls=[_synthetic_control(when=_SYN_WHEN)])
    repo, commit = _throwaway_repository_with_registry_entry(
        tmp_path,
        name="executable-entry",
        mode="100755",
        object_type="blob",
        content=json.dumps(document).encode("utf-8"),
    )
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert _outcome_summary(single) == (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE, 1)
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert _outcome_summary(swept) == [(_SYN_CONTROL_ID, r.RESOLVED_NOT_APPLICABLE, 1)]


# Plan 22-07 Task 2: one load-bearing leg per new raise or refusal -- the real module's answer
# first, then the named attribute neutralised in memory with `raising=True`, then the neutralised
# module's answer. Where the wrong answer is an exception, `pytest.raises` names its exact class.
# Each leg installs its stand-in into the module; none defines a stand-in it never installs.


def _single_code(repo: Path, commit: str, *, target_classification: object) -> tuple:
    """`(code, applicability, citation count)` of the single-control call for `_SYN_CONTROL_ID`."""
    return _outcome_summary(
        r.resolve_control_applicability(
            _SYN_CONTROL_ID,
            ems_commit=commit,
            ems_repository_root=repo,
            target_classification=target_classification,  # type: ignore[arg-type]
        )
    )


def test_the_target_classification_precondition_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-03, T-22-68: over a resolving document and a target naming the out-of-vocabulary state
    `"MAYBE"`, the real module raises `ApplicabilityPreconditionError`. With
    `_target_classification_well_formed` neutralised to always pass, the same call gives the wrong
    answer `TARGET_CLASSIFICATION_UNKNOWN` -- a malformed caller argument reported as though it
    were EMS content refusing."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    target = {"production": "MAYBE", "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE}
    with pytest.raises(r.ApplicabilityPreconditionError):
        _single_code(repo, commit, target_classification=dict(target))
    monkeypatch.setattr(r, "_target_classification_well_formed", _always_passes, raising=True)
    neutralised = _single_code(repo, commit, target_classification=dict(target))
    assert neutralised == (r.TARGET_CLASSIFICATION_UNKNOWN, r.APPLICABILITY_UNRESOLVED, 1)


def test_the_pure_walk_fact_type_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-03, T-22-68: called directly with a list-valued `production` fact, the real
    `applicability_refusal` returns `TARGET_CLASSIFICATION_UNKNOWN`. With `_target_fact_known`
    restored to the bare set-membership test it replaced, the same call raises the unhashable-type
    `TypeError` the review reproduced."""
    entry = _synthetic_control(when=_SYN_WHEN)
    document = _valid_document(controls=[entry])
    target = {"production": ["KNOWN_FALSE"], "internet_exposed": "KNOWN_FALSE"}
    real = r.applicability_refusal(
        entry, document=document, target_classification=copy.deepcopy(target)
    )
    assert real == r.TARGET_CLASSIFICATION_UNKNOWN
    monkeypatch.setattr(
        r,
        "_target_fact_known",
        lambda state: state in r._KNOWN_CLASSIFICATION_STATES,
        raising=True,
    )
    with pytest.raises(TypeError):
        r.applicability_refusal(
            entry, document=document, target_classification=copy.deepcopy(target)
        )


def test_the_document_parse_catch_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-03, T-22-69: over a registry blob of 5000 nested brackets, the real module refuses
    `EMS_SOURCE_DOCUMENT_UNREADABLE` with one citation. With `_DOCUMENT_PARSE_FAILURES` narrowed to
    the two exceptions the module caught before plan 22-07, the same call lets `RecursionError`
    escape the resolver."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="nested-leg", content=b"[" * 5000 + b"]" * 5000
    )
    real = _single_code(repo, commit, target_classification=None)
    assert real == (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.APPLICABILITY_UNRESOLVED, 1)
    monkeypatch.setattr(
        r,
        "_DOCUMENT_PARSE_FAILURES",
        (UnicodeDecodeError, json.JSONDecodeError),
        raising=True,
    )
    with pytest.raises(RecursionError):
        _single_code(repo, commit, target_classification=None)


def test_the_read_failure_raise_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-04, T-22-70: over a root tree naming an absent `registry` subtree, the real module raises
    `ApplicabilityPreconditionError`. With `_source_read_failed` neutralised to always report "not
    a read failure", the same call gives the wrong answer: an uncited
    `EMS_SOURCE_REFUSED_AS_AUTHORITY` record, indistinguishable from an absent path."""
    repo, commit = _throwaway_repository_with_missing_registry_tree(
        tmp_path, name="missing-subtree-leg", tree_id=_SYNTHETIC_MISSING_TREE
    )
    with pytest.raises(r.ApplicabilityPreconditionError):
        _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    monkeypatch.setattr(r, "_source_read_failed", lambda _source: False, raising=True)
    neutralised = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert neutralised == (r.EMS_SOURCE_REFUSED_AS_AUTHORITY, r.APPLICABILITY_UNRESOLVED, 0)


def test_the_blob_read_wrap_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-04, T-22-70: over an authority entry naming an absent blob, the real module raises
    `ApplicabilityPreconditionError` chained to a `GitReadError`. With `_read_source_bytes` replaced
    by the reader's unwrapped read, the same call lets the raw `GitReadError` escape -- the module's
    behaviour before plan 22-07."""
    repo, commit = _read_failure_repository(tmp_path, "blob_object_missing")
    with pytest.raises(r.ApplicabilityPreconditionError) as excinfo:
        _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert isinstance(excinfo.value.__cause__, reader.GitReadError)
    monkeypatch.setattr(
        r,
        "_read_source_bytes",
        lambda blob, *, repository_root: reader.read_blob_bytes(
            blob, repository_root=repository_root
        ),
        raising=True,
    )
    with pytest.raises(reader.GitReadError) as raw:
        _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert not isinstance(raw.value, r.ApplicabilityPreconditionError)


def test_the_regular_file_mode_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-05, T-22-71: over a symlink at the authority path whose link-target bytes are a resolving
    synthetic document, the real module refuses `EMS_SOURCE_REFUSED_AS_AUTHORITY` with no citation.
    With `_regular_file_entry` neutralised to always pass, the same call gives the wrong answer
    `RESOLVED_NOT_APPLICABLE`, read from bytes a checkout would not hold at that path."""
    repo, commit = _non_regular_entry_repository(tmp_path, "symlink_120000")
    real = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert real == (r.EMS_SOURCE_REFUSED_AS_AUTHORITY, r.APPLICABILITY_UNRESOLVED, 0)
    monkeypatch.setattr(r, "_regular_file_entry", _always_passes, raising=True)
    neutralised = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert neutralised == (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE, 1)


# =================================================================================================
# Plan 22-08 (gap closure): 22-REVIEW.md WR-02 -- `uncited_resolutions` counted a read record's
# citations without reading them, so `[{}]`, `[None]`, `["x"]` and a catalog-path citation all
# passed as cited (D22-06). Every commit and blob id below is synthetic (override 4).
# =================================================================================================

_WR02_VALID_CITATION: Final[dict[str, str]] = {
    "ems_commit": "a" * 40,
    "path": r.EMS_APPLICABILITY_AUTHORITY_PATH,
    "blob": "b" * 40,
}

# The fifteen malformed or misdirected citation lists of 22-08-PLAN.md's WR-02 enumeration. The
# first four ids are the review's reproduction, verbatim.
_WR02_NOT_AUTHORITY_SHAPED: Final[list[tuple[str, list]]] = [
    ("empty_mapping", [{}]),
    ("null_element", [None]),
    ("bare_string", ["x"]),
    ("catalog_path_only", [{"path": "registry/control_catalog.yaml"}]),
    ("integer_element", [1]),
    ("empty_list_element", [[]]),
    ("full_shape_catalog_path", [{**_WR02_VALID_CITATION, "path": r.EMS_CONTROL_CATALOG_PATH}]),
    ("full_shape_other_registry_path", [{**_WR02_VALID_CITATION, "path": "registry/other.json"}]),
    (
        "blob_missing",
        [{key: value for key, value in _WR02_VALID_CITATION.items() if key != "blob"}],
    ),
    ("extra_role_key", [{**_WR02_VALID_CITATION, "role": "x"}]),
    ("upper_case_commit", [{**_WR02_VALID_CITATION, "ems_commit": "A" * 40}]),
    ("commit_39_hex", [{**_WR02_VALID_CITATION, "ems_commit": "a" * 39}]),
    ("blob_null", [{**_WR02_VALID_CITATION, "blob": None}]),
    ("valid_then_empty_mapping", [dict(_WR02_VALID_CITATION), {}]),
    ("empty_mapping_then_valid", [{}, dict(_WR02_VALID_CITATION)]),
]


def _wr02_read_records(citations: object) -> list[dict]:
    """The same citation list on the two read codes of the planner's scope walk: a resolving
    `RESOLVED_NOT_APPLICABLE` record and an `EMS_NOT_APPLICABLE_RULE_ABSENT` refusal. Each record
    gets its own deep copy, so one cannot alias the other."""
    return [
        {
            "code": r.RESOLVED_NOT_APPLICABLE,
            "applicability": r.NOT_APPLICABLE,
            "applicability_rule_citations": copy.deepcopy(citations),
        },
        {
            "code": r.EMS_NOT_APPLICABLE_RULE_ABSENT,
            "applicability": r.APPLICABILITY_UNRESOLVED,
            "applicability_rule_citations": copy.deepcopy(citations),
        },
    ]


@pytest.mark.parametrize(
    "citations",
    [pytest.param(citations, id=case_id) for case_id, citations in _WR02_NOT_AUTHORITY_SHAPED],
)
def test_a_citation_that_is_not_the_authority_shape_is_reported_uncited(citations: list) -> None:
    """WR-02, D22-06, T-22-76: a record that read its source is cited only when every citation it
    carries is a mapping of exactly `ems_commit`, `path` and `blob`, with a 40-lowercase-hex
    commit and blob and the authority path. Each of these fifteen lists, on both read codes, is
    reported uncited. Before plan 22-08 every one of them passed as cited."""
    records = _wr02_read_records(citations)
    reported = r.uncited_resolutions(records)
    assert reported == tuple(records), [record["code"] for record in reported]


def test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition(
    tmp_path: Path, real_sweep: tuple[dict, ...]
) -> None:
    """WR-02, T-22-76: the gate a consumer calls is at least as strict as the shipped contract.
    Over the fifteen lists above, the one valid list, the eighty real records and one synthetic
    population record, every record `uncited_resolutions` does not report carries citations that
    each validate against `$defs.applicability_rule_citation` with zero errors and name
    `EMS_APPLICABILITY_AUTHORITY_PATH`. At least eighty-two records must be accepted first, so this
    cannot pass by accepting nothing."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="wr02-population", content=_population_document_bytes(controls=[])
    )
    (population_record,) = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
    candidates: list[dict] = [
        record
        for _case_id, citations in _WR02_NOT_AUTHORITY_SHAPED
        for record in _wr02_read_records(citations)
    ]
    candidates.append(_wr02_read_records([dict(_WR02_VALID_CITATION)])[0])
    candidates.extend(real_sweep)
    candidates.append(population_record)
    reported_ids = {id(record) for record in r.uncited_resolutions(candidates)}
    accepted = [record for record in candidates if id(record) not in reported_ids]
    assert len(accepted) >= 82, len(accepted)
    problems = [
        (record["code"], citation)
        for record in accepted
        for citation in record["applicability_rule_citations"]
        if not isinstance(citation, dict)
        or definition_errors(CONTRACT_DEFS_SCHEMA_NAME, "applicability_rule_citation", citation)
        or citation.get("path") != r.EMS_APPLICABILITY_AUTHORITY_PATH
    ]
    assert problems == []


def test_the_citation_shape_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR-02, T-22-76: the module's own `_citation_well_formed` holds the D22-06 citation gate. A
    read record carrying `[{}]` is reported uncited by the real module; with
    `_citation_well_formed` neutralised in the module, the same call gives the wrong answer `()` --
    the empty mapping passes as a citation, the module's behaviour before plan 22-08."""
    (record, _) = _wr02_read_records([{}])
    assert r.uncited_resolutions([record]) == (record,)
    monkeypatch.setattr(r, "_citation_well_formed", _always_passes, raising=True)
    assert r.uncited_resolutions([record]) == ()


# =================================================================================================
# Plan 22-08 (gap closure): 22-REVIEW.md WR-06 -- a structural guard against a load-bearing leg
# defining a stand-in it never installs into the module, the shape four of WR-06's six legs had.
# =================================================================================================

# The only calls that install a nested function into the module: an attribute call named
# `setattr` (`monkeypatch.setattr`), and `_load_bearing_pair`, which installs its `replacement`
# with `monkeypatch.setattr(r, ..., raising=True)` itself. A helper that installs by another route
# is admitted here, and nowhere else, with a planted case of its own.
_INSTALLING_CALLS: Final[tuple[tuple[str, str], ...]] = (
    ("attribute", "setattr"),
    ("name", "_load_bearing_pair"),
)


def _is_installing_call(call: ast.Call) -> bool:
    """`call` is one of `_INSTALLING_CALLS`."""
    func = call.func
    if isinstance(func, ast.Attribute):
        return ("attribute", func.attr) in _INSTALLING_CALLS
    if isinstance(func, ast.Name):
        return ("name", func.id) in _INSTALLING_CALLS
    return False


def _load_bearing_legs(tree: ast.Module) -> list[ast.FunctionDef]:
    """Every top-level function whose name ends `_is_load_bearing`."""
    return [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.endswith("_is_load_bearing")
    ]


def _uninstalled_stand_ins(source_text: str) -> list[tuple[str, str]]:
    """`(leg, nested function)` for every nested function a load-bearing leg defines and never
    passes, by name, as a positional or keyword argument of an installing call inside that leg."""
    found: list[tuple[str, str]] = []
    for leg in _load_bearing_legs(ast.parse(source_text)):
        nested = [
            node.name
            for node in ast.walk(leg)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node is not leg
        ]
        installed = {
            argument.id
            for call in ast.walk(leg)
            if isinstance(call, ast.Call) and _is_installing_call(call)
            for argument in [*call.args, *(keyword.value for keyword in call.keywords)]
            if isinstance(argument, ast.Name)
        }
        found.extend((leg.name, name) for name in nested if name not in installed)
    return found


def test_no_load_bearing_leg_defines_a_stand_in_it_never_installs() -> None:
    """WR-06, T-22-79: no top-level `_is_load_bearing` leg in this file defines a nested function
    it never installs into the module through one of `_INSTALLING_CALLS` -- the only place a new
    installing helper may be admitted. Stated limit: this sees the nested-stand-in shape only, not
    a tautological local expression, so the truthiness and pin legs are held by their own rewrites.
    At least twenty-nine legs are scanned, so the guard cannot pass by finding none."""
    source_text = Path(__file__).resolve().read_text(encoding="utf-8")
    assert len(_load_bearing_legs(ast.parse(source_text))) >= 29
    assert _uninstalled_stand_ins(source_text) == []


def test_the_stand_in_guard_fires_on_a_planted_leg() -> None:
    """T-22-79's non-vacuity leg: of three planted legs, exactly the one defining a stand-in it
    never installs is reported; the one installing through `monkeypatch.setattr` and the one
    passing its nested function to `_load_bearing_pair` as `replacement=` are not. The planted
    source is assembled from fragments here, so this file never carries a violating leg."""
    suffix = "_is_" + "load_bearing"
    nested = ["    def _neutralised(value):", "        return True"]
    planted = "\n".join(
        [
            f"def test_planted_stand_in{suffix}(monkeypatch):",
            *nested,
            "    assert _neutralised(1)",
            "",
            f"def test_planted_setattr{suffix}(monkeypatch):",
            *nested,
            '    monkeypatch.setattr(r, "_x", _neutralised, raising=True)',
            "",
            f"def test_planted_pair{suffix}(monkeypatch):",
            *nested,
            '    _load_bearing_pair(monkeypatch, "_x", entry={}, document={},',
            "                       replacement=_neutralised)",
            "",
        ]
    )
    assert len(_load_bearing_legs(ast.parse(planted))) == 3
    assert _uninstalled_stand_ins(planted) == [
        ("test_planted_stand_in" + suffix, "_neutralised")
    ]


# =================================================================================================
# Plan 22-09 (gap closure): 22-REVIEW.md IN-01 -- the precedence proof walked four refusal members
# of fourteen. `test_the_refusal_precedence_is_first_match_wins` stays exactly as the review found
# it; the stage chain below proves the rest of the declared order beside it (D22-04).
# =================================================================================================

# The declared order as precedence stages: `RESOLUTION_CODES` minus its last member, each exclusive
# group one stage. `RESOLVED_APPLICABLE` is the resolving answer's other branch, not a precedence
# member; the reachability legs hold it.
_PRECEDENCE_STAGES: Final[tuple[tuple[str, ...], ...]] = (
    (r.EMS_SOURCE_REFUSED_AS_AUTHORITY,),
    (r.EMS_SOURCE_DOCUMENT_UNREADABLE,),
    (r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,),
    (r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED,),
    (r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED,),
    (r.EMS_CONTROL_ENTRY_ABSENT, r.EMS_CONTROL_ENTRY_MALFORMED, r.EMS_CONTROL_ENTRY_AMBIGUOUS),
    (r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED,),
    (r.EMS_NOT_APPLICABLE_RULE_ABSENT, r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED),
    (r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT, r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED),
    (r.TARGET_CLASSIFICATION_UNKNOWN,),
    (r.RESOLVED_NOT_APPLICABLE,),
)

# The only members no single input can cause together: each group answers one question.
_EXCLUSIVE_GROUPS: Final[tuple[tuple[str, ...], ...]] = (
    # How many well-formed entries carry this id: none, an element with no usable id, two or more.
    (r.EMS_CONTROL_ENTRY_ABSENT, r.EMS_CONTROL_ENTRY_MALFORMED, r.EMS_CONTROL_ENTRY_AMBIGUOUS),
    # Is the rule `null`.
    (r.EMS_NOT_APPLICABLE_RULE_ABSENT, r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED),
    # Is the authority `null`.
    (r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT, r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED),
)


def _adjacent_stage_pairs() -> list[tuple[str, str]]:
    """Every member of each stage paired with every member of the next, in table order: nineteen
    pairs, 1+1+1+1+3+3+2+4+2+1."""
    return [
        (first, second)
        for stage, next_stage in itertools.pairwise(_PRECEDENCE_STAGES)
        for first in stage
        for second in next_stage
    ]


def _peel_entry(**changes: object) -> dict:
    """The resolving synthetic control with each change applied; `_OMIT` deletes the key."""
    return _with(_synthetic_control(when=_SYN_WHEN), **changes)


def _peel_document(*controls: dict, **blocks: object) -> dict:
    """`_valid_document` over `controls`, with each named top-level block replaced."""
    document = _valid_document(controls=list(controls))
    document.update(blocks)
    return document


def _peel_unrecognised_rule() -> dict:
    """A non-null rule outside the one recognised shape: a near-miss `rule_kind`."""
    return {"rule_kind": "SYN_UNRECOGNISED_RULE_KIND", "when": dict(_SYN_WHEN)}


def _peel_bad_vocabulary() -> list[str]:
    return ["APPLICABLE", "NOT_APPLICABLE"]


def _peel_bad_semantics() -> dict:
    return _with(_VALID_NOT_APPLICABLE_SEMANTICS, unknown_is_not_not_applicable=False)


def _peel_bad_classification() -> dict:
    return _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=False)


# A target whose one fact the synthetic rule reads is `UNKNOWN`.
_PEEL_UNKNOWN_TARGET: Final[dict[str, str]] = {
    **_SYN_WHEN,
    "production": r.CLASSIFICATION_UNKNOWN,
}
_PEEL_BAD_DEFAULT: Final[str] = r.NOT_APPLICABLE
# A bare string: no longer the recognised authority shape since plan 22-06 (CR-01).
_PEEL_BAD_AUTHORITY: Final[str] = "SYN-AUTHORITY-001"
_PEEL_OTHER_ID: Final[str] = "SYN-CTRL-NOT-REQUESTED"


def _walked_code(document: dict, target: dict[str, str] | None = None) -> str:
    """The code the pure walk reports for `_SYN_CONTROL_ID` in `document`, the entry chosen by the
    module's own `_matching_control_entry` exactly as the single-control entry point chooses it.
    Where the walk returns `None`, the module's own record builder names the resolving code."""
    supplied = dict(_SYN_WHEN if target is None else target)
    entry = r._matching_control_entry(document, _SYN_CONTROL_ID)
    code = r.applicability_refusal(entry, document=document, target_classification=supplied)
    if code is not None:
        return code
    # Plan 22-11 (GC-WR-05): the builder's `document` keyword is required.
    record = r._entry_resolution_record(
        entry,
        None,
        control_id=_SYN_CONTROL_ID,
        document=document,
        citation=dict(_WR02_VALID_CITATION),
        target_classification=supplied,
    )
    return record["code"]


def _memory_peel(
    first: dict,
    second: dict,
    *,
    first_target: dict[str, str] | None = None,
    second_target: dict[str, str] | None = None,
) -> Callable[[Path], tuple[str, str]]:
    """An in-memory peel: the code for the document carrying both causes, then for the document
    with the first cause removed."""

    def observe(_tmp_path: Path) -> tuple[str, str]:
        return _walked_code(first, first_target), _walked_code(second, second_target)

    return observe


def _peel_name() -> str:
    return f"peel-{next(_REPO_NAME_COUNTER)}"


def _single_call_code(repo: Path, commit: str) -> str:
    return r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )["code"]


def _swept_code(repo: Path, commit: str) -> str:
    """The sweep's codes joined by `+`: one element, one code."""
    records = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    return "+".join(str(record["code"]) for record in records)


def _peel_source_refused_to_unreadable(tmp_path: Path) -> tuple[str, str]:
    """Row 1: bytes that do not parse, at the authority path as a symlink, then as a regular
    file."""
    codes = []
    for mode in ("120000", "100644"):
        repo, commit = _throwaway_repository_with_registry_entry(
            tmp_path, name=_peel_name(), mode=mode, object_type="blob", content=b"{ not json"
        )
        codes.append(_single_call_code(repo, commit))
    return codes[0], codes[1]


def _peel_unreadable_to_vocabulary(tmp_path: Path) -> tuple[str, str]:
    """Row 2: a document with an unrecognised vocabulary plus one stray trailing character, then
    the same bytes without it."""
    document = _peel_document(_peel_entry(), applicability_vocabulary=_peel_bad_vocabulary())
    content = json.dumps(document).encode("utf-8")
    codes = []
    for raw in (content + b"x", content):
        repo, commit = _throwaway_repository_with_registry_blob(
            tmp_path, name=_peel_name(), content=raw
        )
        codes.append(_single_call_code(repo, commit))
    return codes[0], codes[1]


def _swept_peel(
    tmp_path: Path, steps: tuple[tuple[dict, dict[str, object]], tuple[dict, dict[str, object]]]
) -> tuple[str, str]:
    """Rows 6 and 9: each step's one element swept through `resolve_every_control`, whose
    per-element path is the only one that can report the malformed member."""
    codes = []
    for element, overrides in steps:
        repo, commit = _throwaway_applicability_repository(
            tmp_path, controls=[element], document_overrides=overrides
        )
        codes.append(_swept_code(repo, commit))
    return codes[0], codes[1]


def _peel_classification_to_malformed(tmp_path: Path) -> tuple[str, str]:
    """Row 6: an unrecognised classification vocabulary and one id-less element; fix the
    vocabulary."""
    element = _peel_entry(control_id=_OMIT)
    bad = {"classification_vocabulary": _peel_bad_classification()}
    return _swept_peel(tmp_path, ((element, bad), (element, {})))


def _peel_malformed_to_default(tmp_path: Path) -> tuple[str, str]:
    """Row 9: one id-less element with an unrecognised default; give it an id."""
    idless = _peel_entry(control_id=_OMIT, default_applicability_result=_PEEL_BAD_DEFAULT)
    named = _peel_entry(default_applicability_result=_PEEL_BAD_DEFAULT)
    return _swept_peel(tmp_path, ((idless, {}), (named, {})))


_PEEL_INPUTS: Final[dict[tuple[str, str], Callable[[Path], tuple[str, str]]]] = {
    (r.EMS_SOURCE_REFUSED_AS_AUTHORITY, r.EMS_SOURCE_DOCUMENT_UNREADABLE): (
        _peel_source_refused_to_unreadable
    ),
    (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED): (
        _peel_unreadable_to_vocabulary
    ),
    (r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED, r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED): (
        _memory_peel(
            _peel_document(
                _peel_entry(),
                applicability_vocabulary=_peel_bad_vocabulary(),
                not_applicable_semantics=_peel_bad_semantics(),
            ),
            _peel_document(_peel_entry(), not_applicable_semantics=_peel_bad_semantics()),
        )
    ),
    (r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED, r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED): (
        _memory_peel(
            _peel_document(
                _peel_entry(),
                not_applicable_semantics=_peel_bad_semantics(),
                classification_vocabulary=_peel_bad_classification(),
            ),
            _peel_document(_peel_entry(), classification_vocabulary=_peel_bad_classification()),
        )
    ),
    (r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED, r.EMS_CONTROL_ENTRY_ABSENT): _memory_peel(
        _peel_document(
            _peel_entry(control_id=_PEEL_OTHER_ID),
            classification_vocabulary=_peel_bad_classification(),
        ),
        _peel_document(_peel_entry(control_id=_PEEL_OTHER_ID)),
    ),
    (r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED, r.EMS_CONTROL_ENTRY_MALFORMED): (
        _peel_classification_to_malformed
    ),
    (r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED, r.EMS_CONTROL_ENTRY_AMBIGUOUS): _memory_peel(
        _peel_document(
            _peel_entry(), _peel_entry(), classification_vocabulary=_peel_bad_classification()
        ),
        _peel_document(_peel_entry(), _peel_entry()),
    ),
    (r.EMS_CONTROL_ENTRY_ABSENT, r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED): _memory_peel(
        _peel_document(
            _peel_entry(control_id=_PEEL_OTHER_ID, default_applicability_result=_PEEL_BAD_DEFAULT)
        ),
        _peel_document(_peel_entry(default_applicability_result=_PEEL_BAD_DEFAULT)),
    ),
    (r.EMS_CONTROL_ENTRY_MALFORMED, r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED): (
        _peel_malformed_to_default
    ),
    (r.EMS_CONTROL_ENTRY_AMBIGUOUS, r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED): (
        _memory_peel(
            _peel_document(
                _peel_entry(default_applicability_result=_PEEL_BAD_DEFAULT),
                _peel_entry(default_applicability_result=_PEEL_BAD_DEFAULT),
            ),
            _peel_document(_peel_entry(default_applicability_result=_PEEL_BAD_DEFAULT)),
        )
    ),
    (r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED, r.EMS_NOT_APPLICABLE_RULE_ABSENT): (
        _memory_peel(
            _peel_document(
                _peel_entry(
                    default_applicability_result=_PEEL_BAD_DEFAULT, not_applicable_rule=None
                )
            ),
            _peel_document(_peel_entry(not_applicable_rule=None)),
        )
    ),
    (
        r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED,
        r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED,
    ): _memory_peel(
        _peel_document(
            _peel_entry(
                default_applicability_result=_PEEL_BAD_DEFAULT,
                not_applicable_rule=_peel_unrecognised_rule(),
            )
        ),
        _peel_document(_peel_entry(not_applicable_rule=_peel_unrecognised_rule())),
    ),
    (r.EMS_NOT_APPLICABLE_RULE_ABSENT, r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT): _memory_peel(
        _peel_document(_peel_entry(not_applicable_rule=None, not_applicable_authority=None)),
        _peel_document(_peel_entry(not_applicable_authority=None)),
    ),
    (r.EMS_NOT_APPLICABLE_RULE_ABSENT, r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED): (
        _memory_peel(
            _peel_document(
                _peel_entry(
                    not_applicable_rule=None, not_applicable_authority=_PEEL_BAD_AUTHORITY
                )
            ),
            _peel_document(_peel_entry(not_applicable_authority=_PEEL_BAD_AUTHORITY)),
        )
    ),
    (r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED, r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT): (
        _memory_peel(
            _peel_document(
                _peel_entry(
                    not_applicable_rule=_peel_unrecognised_rule(), not_applicable_authority=None
                )
            ),
            _peel_document(_peel_entry(not_applicable_authority=None)),
        )
    ),
    (r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED, r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED): (
        _memory_peel(
            _peel_document(
                _peel_entry(
                    not_applicable_rule=_peel_unrecognised_rule(),
                    not_applicable_authority=_PEEL_BAD_AUTHORITY,
                )
            ),
            _peel_document(_peel_entry(not_applicable_authority=_PEEL_BAD_AUTHORITY)),
        )
    ),
    (r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT, r.TARGET_CLASSIFICATION_UNKNOWN): _memory_peel(
        _peel_document(_peel_entry(not_applicable_authority=None)),
        _peel_document(_peel_entry()),
        first_target=_PEEL_UNKNOWN_TARGET,
        second_target=_PEEL_UNKNOWN_TARGET,
    ),
    (r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED, r.TARGET_CLASSIFICATION_UNKNOWN): _memory_peel(
        _peel_document(_peel_entry(not_applicable_authority="null")),
        _peel_document(_peel_entry()),
        first_target=_PEEL_UNKNOWN_TARGET,
        second_target=_PEEL_UNKNOWN_TARGET,
    ),
    (r.TARGET_CLASSIFICATION_UNKNOWN, r.RESOLVED_NOT_APPLICABLE): _memory_peel(
        _peel_document(_peel_entry()),
        _peel_document(_peel_entry()),
        first_target=_PEEL_UNKNOWN_TARGET,
        second_target=_SYN_WHEN,
    ),
}


def _stage_pair_problems(
    pairs: list[tuple[str, str]], tmp_path: Path
) -> list[tuple[tuple[str, str], tuple[str, str]]]:
    """`(pair, observed)` for every pair whose peel does not observe exactly `pair`, in order.
    Empty is the only passing state."""
    problems = []
    for pair in pairs:
        observed = _PEEL_INPUTS[pair](tmp_path)
        if observed != pair:
            problems.append((pair, observed))
    return problems


def _authority_presence_before_rule_shape(
    entry: object, *, document: object, target_classification: dict[str, str] | None
) -> str | None:
    """A reorder of `_entry_refusal` that checks authority presence before rule-shape recognition,
    assembled from the module's own predicates and otherwise identical. The old four-member proof
    walks rule-absent then authority-absent and never an unrecognised rule with a `null`
    authority, so it passes against this."""
    if not r._control_entry_well_formed(entry):
        return r.EMS_CONTROL_ENTRY_MALFORMED
    if r._control_id_shared(entry, document):
        return r.EMS_CONTROL_ENTRY_AMBIGUOUS
    if not r._control_default_applicability_recognised(entry):
        return r.EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    if not r._not_applicable_rule_present(entry):
        return r.EMS_NOT_APPLICABLE_RULE_ABSENT
    if not r._not_applicable_authority_present(entry):
        return r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT
    when = r._recognised_rule_when(entry)
    if when is None or not r._rule_fields_declared(when, document):
        return r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED
    if not r._not_applicable_authority_recognised(entry.get("not_applicable_authority")):
        return r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    supplied = target_classification if isinstance(target_classification, dict) else {}
    for field in when:
        if not r._target_fact_known(supplied.get(field, r.CLASSIFICATION_UNKNOWN)):
            return r.TARGET_CLASSIFICATION_UNKNOWN
    return None


def test_the_precedence_stage_table_matches_the_declared_code_tuple() -> None:
    """IN-01, T-22-84, T-22-85: the flattened stage table is `RESOLUTION_CODES` minus its last
    member, in order; its multi-member stages are exactly the three declared exclusive groups; and
    the peel inputs cover exactly the nineteen adjacent-stage pairs. A code added to the tuple
    later, or a convenient exemption, fails here."""
    flattened = tuple(code for stage in _PRECEDENCE_STAGES for code in stage)
    assert flattened == r.RESOLUTION_CODES[:-1]
    assert tuple(stage for stage in _PRECEDENCE_STAGES if len(stage) > 1) == _EXCLUSIVE_GROUPS
    pairs = _adjacent_stage_pairs()
    assert len(pairs) == len(set(pairs)) == 19
    assert set(_PEEL_INPUTS) == set(pairs)


@pytest.mark.parametrize(
    ("first", "second"),
    [
        pytest.param(first, second, id=f"row{row:02d}-{first}-{second}")
        for row, (first, second) in enumerate(_adjacent_stage_pairs(), start=1)
    ],
)
def test_every_adjacent_precedence_stage_is_observed_in_order(
    tmp_path: Path, first: str, second: str
) -> None:
    """IN-01, T-22-83, D22-04: one input carrying both causes reports the earlier member, and
    removing that one cause reports the later. Rows 1, 2, 6 and 9 run through throwaway
    repositories; the other fifteen through the pure walk `applicability_refusal`."""
    assert first != second
    observed = _PEEL_INPUTS[(first, second)](tmp_path)
    assert observed == (first, second)


def test_the_stage_chain_fires_on_an_installed_reorder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """IN-01, T-22-83: the chain reports nothing against the committed order, then, with the
    authority-presence-first reorder installed into the module, reports exactly row 15 -- an
    unrecognised rule with a `null` authority, now reported for the authority. The old four-member
    proof passes against the same reorder (22-RED-OBSERVATIONS.md, 22-09 Task 1)."""
    pairs = _adjacent_stage_pairs()
    assert _stage_pair_problems(pairs, tmp_path) == []
    monkeypatch.setattr(r, "_entry_refusal", _authority_presence_before_rule_shape, raising=True)
    row_15 = (r.EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED, r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT)
    assert _stage_pair_problems(pairs, tmp_path) == [
        (row_15, (r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT, r.EMS_NOT_APPLICABLE_AUTHORITY_ABSENT))
    ]


# =================================================================================================
# Plan 22-10 (round-2 gap closure): 22-REVIEW-GAPCLOSURE.md GC-CR-01 (a repeated JSON member name
# read last-wins; round-1 IN-02 in full, with its `NaN`/`Infinity` half), GC-IN-01 (a `null`
# registry document misread as unparseable), GC-WR-02 (an unhashable record `code` raising inside
# the D22-06 audit gate) and GC-WR-03 (an unread code exempting an answered record).
# =================================================================================================


class _Members:
    """A JSON object held as explicit member pairs, in order, so a member name may repeat -- a
    shape a Python `dict` cannot hold (plan 22-10, GC-CR-01)."""

    def __init__(self, *pairs: tuple[str, object]) -> None:
        self.pairs = pairs


class _RawToken:
    """A JSON token written verbatim, such as `NaN`, which `json.dumps` would never emit for a
    string (plan 22-10, round-1 IN-02's second half)."""

    def __init__(self, text: str) -> None:
        self.text = text


def _json_text(value: object) -> str:
    """`value` as JSON text: `_Members` member by member (a repeated name kept), `_RawToken`
    verbatim, a `dict` or `list` recursively, and every scalar through `json.dumps`."""
    if isinstance(value, _RawToken):
        return value.text
    if isinstance(value, list):
        return "[" + ", ".join(_json_text(item) for item in value) + "]"
    if isinstance(value, (_Members, dict)):
        pairs = value.pairs if isinstance(value, _Members) else tuple(value.items())
        members = (f"{json.dumps(name)}: {_json_text(member)}" for name, member in pairs)
        return "{" + ", ".join(members) + "}"
    return json.dumps(value)


def _repeat(mapping: dict, name: str, first: object) -> _Members:
    """`mapping`'s members in order, with `name` preceded by an extra `(name, first)` member. The
    last value is the mapping's own, so a last-wins reader reads the resolving document."""
    assert name in mapping, name
    pairs: list[tuple[str, object]] = []
    for key, value in mapping.items():
        if key == name:
            pairs.append((name, first))
        pairs.append((key, value))
    return _Members(*pairs)


def _gc_control(**changes: object) -> dict:
    """The resolving synthetic control (`_SYN_WHEN`), with `_with`'s changes applied."""
    return _with(_synthetic_control(when=dict(_SYN_WHEN)), **changes)


def _gc_rule(**changes: object) -> dict:
    """The resolving control's recognised rule mapping, with `_with`'s changes applied."""
    return _with(_gc_control()["not_applicable_rule"], **changes)


def _gc_document(*controls: object, **root: object) -> dict:
    """`_valid_document` over `controls` (the resolving control when none is given), with each
    `root` member set -- appended when it is new, so a repetition can be planted on it."""
    document = _valid_document(controls=list(controls) or [_gc_control()])  # type: ignore[arg-type]
    document.update(root)
    return document


def _gc_bytes(document: object) -> bytes:
    return _json_text(document).encode("utf-8")


# The twenty-nine planted repetitions of 22-10-PLAN.md's GC-CR-01 enumeration: `(case_id,
# requested_id, repeated_name, raw_bytes)`. Every object the module reads, and four it never reads.
_REPEATED_MEMBER_CASES: Final[list[tuple[str, str, str, bytes]]] = [
    (
        "root_applicability_vocabulary",
        _SYN_CONTROL_ID,
        "applicability_vocabulary",
        _gc_bytes(
            _repeat(_gc_document(), "applicability_vocabulary", ["APPLICABLE", "NOT_APPLICABLE"])
        ),
    ),
    (
        "root_not_applicable_semantics",
        _SYN_CONTROL_ID,
        "not_applicable_semantics",
        _gc_bytes(
            _repeat(
                _gc_document(),
                "not_applicable_semantics",
                _with(_VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=False),
            )
        ),
    ),
    (
        "root_classification_vocabulary",
        _SYN_CONTROL_ID,
        "classification_vocabulary",
        _gc_bytes(
            _repeat(
                _gc_document(),
                "classification_vocabulary",
                _with(_VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=False),
            )
        ),
    ),
    (
        "root_controls",
        _SYN_CONTROL_ID,
        "controls",
        _gc_bytes(
            _repeat(_gc_document(), "controls", [_gc_control(not_applicable_rule=None)])
        ),
    ),
    *(
        (
            f"semantics_{flag}",
            _SYN_CONTROL_ID,
            flag,
            _gc_bytes(
                _gc_document(
                    not_applicable_semantics=_repeat(
                        _VALID_NOT_APPLICABLE_SEMANTICS, flag, False
                    )
                )
            ),
        )
        for flag in r.EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS
    ),
    *(
        (
            f"classification_{name}",
            _SYN_CONTROL_ID,
            name,
            _gc_bytes(
                _gc_document(
                    classification_vocabulary=_repeat(
                        _VALID_CLASSIFICATION_VOCABULARY, name, first
                    )
                )
            ),
        )
        for name, first in (
            ("unknown_is_not_false", False),
            ("unknown_is_not_not_applicable", False),
            ("states", ["KNOWN_TRUE"]),
            ("fields", ["tier"]),
        )
    ),
    *(
        (
            case_id,
            _SYN_CONTROL_ID,
            name,
            _gc_bytes(_gc_document(_repeat(control, name, first))),
        )
        for case_id, name, first, control in (
            ("control_id_absent_first", "control_id", "SYN-CTRL-OTHER", _gc_control()),
            ("control_id_null_first", "control_id", None, _gc_control()),
            (
                "control_default_applicability_result",
                "default_applicability_result",
                "NOT_APPLICABLE",
                _gc_control(),
            ),
            ("control_not_applicable_rule", "not_applicable_rule", None, _gc_control()),
            (
                "control_not_applicable_authority",
                "not_applicable_authority",
                None,
                _gc_control(),
            ),
            ("control_unresolved_reason", "unresolved_reason", "SYN-FIRST", _gc_control()),
            (
                "control_required_non_repository_authority",
                "required_non_repository_authority",
                "SYN-FIRST",
                _gc_control(required_non_repository_authority="SYN-SECOND"),
            ),
            (
                "control_unread_member",
                "classification_unknown_treatment",
                "SYN-FIRST",
                _gc_control(),
            ),
        )
    ),
    (
        "control_id_shared_first",
        "SYN-CTRL-002",
        "control_id",
        _gc_bytes(
            _gc_document(
                _gc_control(not_applicable_rule=None),
                _repeat(_gc_control(control_id="SYN-CTRL-002"), "control_id", _SYN_CONTROL_ID),
            )
        ),
    ),
    (
        "rule_kind",
        _SYN_CONTROL_ID,
        "rule_kind",
        _gc_bytes(
            _gc_document(
                _gc_control(
                    not_applicable_rule=_repeat(
                        _gc_rule(), "rule_kind", "SYN_UNRECOGNISED_RULE_KIND"
                    )
                )
            )
        ),
    ),
    (
        "rule_when",
        _SYN_CONTROL_ID,
        "when",
        _gc_bytes(
            _gc_document(
                _gc_control(
                    not_applicable_rule=_repeat(_gc_rule(), "when", {"production": "KNOWN_TRUE"})
                )
            )
        ),
    ),
    *(
        (
            case_id,
            _SYN_CONTROL_ID,
            "production",
            _gc_bytes(
                _gc_document(
                    _gc_control(
                        not_applicable_rule=_gc_rule(
                            when=_repeat(dict(_SYN_WHEN), "production", first)
                        )
                    )
                )
            ),
        )
        for case_id, first in (
            ("when_field_known_true_first", "KNOWN_TRUE"),
            ("when_field_unknown_first", "UNKNOWN"),
        )
    ),
    *(
        (
            f"authority_{name.removeprefix('authority_')}",
            _SYN_CONTROL_ID,
            name,
            _gc_bytes(
                _gc_document(
                    _gc_control(not_applicable_authority=_repeat(dict(_SYN_AUTHORITY), name, first))
                )
            ),
        )
        for name, first in (("authority_kind", "EMS_AUTHORITY_V1"), ("authority_ref", ""))
    ),
    (
        "unread_root_member",
        _SYN_CONTROL_ID,
        "status",
        _gc_bytes(_repeat(_gc_document(status="SYN-SECOND"), "status", "SYN-FIRST")),
    ),
    (
        "unread_nested_object",
        _SYN_CONTROL_ID,
        "relative_path",
        _gc_bytes(
            _gc_document(
                source_lineage={
                    "catalog_reference": _repeat(
                        {"relative_path": "SYN-SECOND"}, "relative_path", "SYN-FIRST"
                    )
                }
            )
        ),
    ),
    (
        "unread_object_inside_a_control",
        _SYN_CONTROL_ID,
        "k",
        _gc_bytes(
            _gc_document(_gc_control(catalog_scope=_repeat({"k": "SYN-SECOND"}, "k", "SYN-FIRST")))
        ),
    ),
]


@pytest.mark.parametrize(
    ("requested_id", "repeated_name", "raw"),
    [
        pytest.param(requested_id, repeated_name, raw, id=case_id)
        for case_id, requested_id, repeated_name, raw in _REPEATED_MEMBER_CASES
    ],
)
def test_a_repeated_member_name_at_any_depth_refuses_as_unreadable(
    tmp_path: Path, requested_id: str, repeated_name: str, raw: bytes
) -> None:
    """GC-CR-01, T-22-90: a registry blob in which any JSON object, at any depth, repeats a member
    name has no single reading, so both entry points refuse `EMS_SOURCE_DOCUMENT_UNREADABLE` with
    the one citation naming the bytes that were read. The orchestrator's row 1 is
    `control_not_applicable_authority` and its row 2 `semantics_requires_explicit_controlled_rule`;
    the review's rows 1-4 are `control_not_applicable_authority`, `rule_when`,
    `control_id_shared_first` and `semantics_absence_of_evidence_is_not_not_applicable`. The
    committed module before plan 22-10 read every one of the twenty-nine last-wins and resolved it
    `RESOLVED_NOT_APPLICABLE`. The standard library's lenient reader accepts every one of these
    byte strings, so the refusal is never a malformed fixture."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="repeated-member", content=raw
    )
    single = r.resolve_control_applicability(
        requested_id,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert _outcome_summary(single) == (
        r.EMS_SOURCE_DOCUMENT_UNREADABLE,
        r.APPLICABILITY_UNRESOLVED,
        1,
    )
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert _outcome_summary(swept) == [(None, r.EMS_SOURCE_DOCUMENT_UNREADABLE, 1)]
    json.loads(raw.decode("utf-8"))
    assert raw.count(f"{json.dumps(repeated_name)}:".encode()) >= 2


# Round-1 IN-02's second half: the three non-standard constants, each the value of an unread member
# of the resolving synthetic control.
_NON_STANDARD_CONSTANT_CASES: Final[list[tuple[str, str, bytes]]] = [
    (
        case_id,
        token,
        _gc_bytes(_gc_document(_gc_control(archive_evidence_capability=_RawToken(token)))),
    )
    for case_id, token in (
        ("constant_nan", "NaN"),
        ("constant_infinity", "Infinity"),
        ("constant_negative_infinity", "-Infinity"),
    )
]


@pytest.mark.parametrize(
    ("token", "raw"),
    [pytest.param(token, raw, id=case_id) for case_id, token, raw in _NON_STANDARD_CONSTANT_CASES],
)
def test_a_non_standard_json_constant_refuses_as_unreadable(
    tmp_path: Path, token: str, raw: bytes
) -> None:
    """Round-1 IN-02's second half, T-22-91: RFC 8259 JSON has no `NaN`, `Infinity` or `-Infinity`
    token, so a strict EMS validator rejects a document carrying one. Both entry points refuse it
    `EMS_SOURCE_DOCUMENT_UNREADABLE` with one citation. The committed module before plan 22-10
    accepted each one, as the value of an unread control member, and resolved
    `RESOLVED_NOT_APPLICABLE`."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="non-standard-constant", content=raw
    )
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert _outcome_summary(single) == (
        r.EMS_SOURCE_DOCUMENT_UNREADABLE,
        r.APPLICABILITY_UNRESOLVED,
        1,
    )
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert _outcome_summary(swept) == [(None, r.EMS_SOURCE_DOCUMENT_UNREADABLE, 1)]
    assert token.encode("utf-8") in raw


def test_a_json_null_registry_document_is_read_rather_than_unreadable(tmp_path: Path) -> None:
    """GC-IN-01, T-22-93: the bytes `null` are valid JSON, so the document was read; it is a
    non-mapping document exactly as `{}` and `42` are, and both entry points refuse
    `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`. The committed module before plan 22-10 used the
    parsed `None` as its parse-failure sentinel too, and so reported
    `EMS_SOURCE_DOCUMENT_UNREADABLE`."""
    summaries: dict[str, tuple[object, object]] = {}
    for label, content in (("null", b"null"), ("empty_mapping", b"{}")):
        repo, commit = _throwaway_repository_with_registry_blob(
            tmp_path, name=f"json-{label}-document", content=content
        )
        single = r.resolve_control_applicability(
            _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo
        )
        swept = r.resolve_every_control(ems_commit=commit, ems_repository_root=repo)
        summaries[label] = (_outcome_summary(single), _outcome_summary(swept))
    single_null, swept_null = summaries["null"]
    assert single_null == (
        r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,
        r.APPLICABILITY_UNRESOLVED,
        1,
    )
    assert swept_null == [(None, r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED, 1)]
    assert summaries["null"] == summaries["empty_mapping"]


@pytest.mark.parametrize(
    "code",
    [
        pytest.param([], id="list_empty"),
        pytest.param({}, id="mapping_empty"),
        pytest.param([r.EMS_SOURCE_REFUSED_AS_AUTHORITY], id="list_of_unread_code"),
        pytest.param({r.EMS_SOURCE_REFUSED_AS_AUTHORITY}, id="set_of_unread_code"),
    ],
)
def test_an_unhashable_record_code_is_reported_rather_than_raising(code: object) -> None:
    """GC-WR-02, T-22-94: a record whose `code` is a list or a mapping is reported, never a
    `TypeError: unhashable type` that aborts the whole audit (the committed module before plan
    22-10 raised on `list_empty`, `mapping_empty` and `list_of_unread_code`). Each corrupt record
    sits after a cited read record and a genuine source-refused record, and exactly it is reported.
    `set_of_unread_code` is the measured-unaffected control: `frozenset.__contains__` converts a
    `set` argument to a temporary `frozenset` for lookup, so a set code never raised and was
    already reported -- it passes before and after the fix, pre-registered."""
    cited = {
        "code": r.RESOLVED_NOT_APPLICABLE,
        "applicability": r.NOT_APPLICABLE,
        "applicability_rule_citations": [dict(_WR02_VALID_CITATION)],
    }
    refused = {
        "code": r.EMS_SOURCE_REFUSED_AS_AUTHORITY,
        "applicability": r.APPLICABILITY_UNRESOLVED,
        "applicability_rule_citations": [],
    }
    bad = {"code": code, "applicability": r.NOT_APPLICABLE, "applicability_rule_citations": []}
    assert r.uncited_resolutions([cited, refused, bad]) == (bad,)


@pytest.mark.parametrize(
    "applicability",
    [
        pytest.param(r.NOT_APPLICABLE, id="not_applicable"),
        pytest.param(r.APPLICABLE, id="applicable"),
        pytest.param(_OMIT, id="applicability_missing"),
        pytest.param(None, id="applicability_null"),
        pytest.param("MAYBE", id="applicability_out_of_vocabulary"),
    ],
)
def test_an_unread_code_record_that_is_not_unresolved_is_reported(applicability: object) -> None:
    """GC-WR-03, T-22-95: a zero-citation record whose `code` says the source was never read is
    exempt only when its applicability is exactly `APPLICABILITY_UNRESOLVED` -- the only shape
    `_source_refused_record` builds. One claiming `NOT_APPLICABLE`, `APPLICABLE`, `null`, an
    out-of-vocabulary value or no applicability at all is reported, so the gate is a genuine
    superset of D21-02's `minItems: 1` rule. The committed module before plan 22-10 exempted all
    five and returned `()`. The same record carrying `APPLICABILITY_UNRESOLVED` is the unaffected
    control, and is not reported."""
    base = {
        "control_id": "SYN-1",
        "code": r.EMS_SOURCE_REFUSED_AS_AUTHORITY,
        "applicability_rule_citations": [],
    }
    record = dict(base) if applicability is _OMIT else {**base, "applicability": applicability}
    assert r.uncited_resolutions([record]) == (record,)
    unresolved = {**base, "applicability": r.APPLICABILITY_UNRESOLVED}
    assert r.uncited_resolutions([unresolved]) == ()


def _strict_parse_measurement(text: str) -> tuple[object, list[str], list[str], int]:
    """`text` parsed by a test-local strict reader: the document, every member name some object
    repeats, every non-standard constant token, and the count of objects seen. Independent of the
    module's own reader, so it can measure the real blob without trusting it."""
    repeated: list[str] = []
    constants: list[str] = []
    objects: list[int] = []

    def record_object(pairs: list[tuple[str, object]]) -> dict:
        objects.append(1)
        names = [name for name, _value in pairs]
        repeated.extend(sorted({name for name in names if names.count(name) > 1}))
        return dict(pairs)

    def record_constant(token: str) -> float:
        constants.append(token)
        return float(token)

    parsed = json.loads(text, object_pairs_hook=record_object, parse_constant=record_constant)
    return parsed, repeated, constants, len(objects)


def test_the_real_pinned_blob_has_no_repeated_member_or_non_standard_constant() -> None:
    """T-22-92, D22-07: the real pinned authority blob, read through the reader's own verbs exactly
    as `_real_authority_document` reads it, carries no repeated member name and no non-standard
    constant in any of its at least eighty-seven objects, so the strict reader of plan 22-10 reads
    it as the identical document and D22-07's eighty unresolved controls are unchanged. A
    measurement of unaffected data: it passes against the committed module before plan 22-10 too,
    pre-registered."""
    blobs = reader.walk_blobs(r.CONFIRMED_EMS_PIN, repository_root=EMS_ROOT)
    blob = blobs[r.EMS_APPLICABILITY_AUTHORITY_PATH][1]
    assert blob == _REAL_ENTRY_BLOB
    raw = reader.read_blob_bytes(blob, repository_root=EMS_ROOT)
    text = raw.decode("utf-8")
    parsed, repeated, constants, objects = _strict_parse_measurement(text)
    assert repeated == []
    assert constants == []
    assert objects >= 87
    assert parsed == json.loads(text)
    assert r._parse_document(raw) == parsed


# Plan 22-10 Task 2: the five load-bearing legs. Each computes the real module's answer first, then
# installs the neutralised check into the module with `raising=True` and asserts the wrong answer.
# Every neutralised form is a builtin or a lambda, so no leg defines a nested stand-in.


def _gc_case_bytes(case_id: str) -> bytes:
    """The raw bytes of one named item of `_REPEATED_MEMBER_CASES` or
    `_NON_STANDARD_CONSTANT_CASES`."""
    for entry in [*_REPEATED_MEMBER_CASES, *_NON_STANDARD_CONSTANT_CASES]:
        if entry[0] == case_id:
            return entry[-1]
    raise AssertionError(case_id)


def test_the_repeated_member_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """GC-CR-01, T-22-90: over the orchestrator's row 1 (`control_not_applicable_authority`: a
    `null` authority, then the recognised one) the real module refuses
    `EMS_SOURCE_DOCUMENT_UNREADABLE`. With `_refuse_duplicate_members` rebound to `dict` -- the
    last-wins reader the module used before plan 22-10 -- the same call gives the wrong answer
    `RESOLVED_NOT_APPLICABLE`."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="repeated-leg", content=_gc_case_bytes("control_not_applicable_authority")
    )
    real = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert real == (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.APPLICABILITY_UNRESOLVED, 1)
    monkeypatch.setattr(r, "_refuse_duplicate_members", dict, raising=True)
    neutralised = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert neutralised == (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE, 1)


def test_the_non_standard_constant_refusal_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Round-1 IN-02, T-22-91: over the `constant_nan` document the real module refuses
    `EMS_SOURCE_DOCUMENT_UNREADABLE`. With `_refuse_non_standard_constant` rebound to `float` --
    the standard library's own lenient reading of the token -- the same call gives the wrong answer
    `RESOLVED_NOT_APPLICABLE`."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="constant-leg", content=_gc_case_bytes("constant_nan")
    )
    real = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert real == (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.APPLICABILITY_UNRESOLVED, 1)
    monkeypatch.setattr(r, "_refuse_non_standard_constant", float, raising=True)
    neutralised = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert neutralised == (r.RESOLVED_NOT_APPLICABLE, r.NOT_APPLICABLE, 1)


def test_the_parse_failure_sentinel_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """GC-IN-01, T-22-93: over the registry blob `null` the real module reads a non-mapping
    document and refuses `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`. With `_document_readable`
    restored to `document is not None` -- the parsed `None` doubling as the parse-failure sentinel,
    as before plan 22-10 -- the same call gives the wrong answer
    `EMS_SOURCE_DOCUMENT_UNREADABLE`."""
    repo, commit = _throwaway_repository_with_registry_blob(
        tmp_path, name="sentinel-leg", content=b"null"
    )
    real = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert real == (r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED, r.APPLICABILITY_UNRESOLVED, 1)
    monkeypatch.setattr(
        r, "_document_readable", lambda document: document is not None, raising=True
    )
    neutralised = _single_code(repo, commit, target_classification=dict(_SYN_WHEN))
    assert neutralised == (r.EMS_SOURCE_DOCUMENT_UNREADABLE, r.APPLICABILITY_UNRESOLVED, 1)


def test_the_unread_code_type_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """GC-WR-02, T-22-94: a record whose `code` is `[]` is reported by the real module. With
    `_code_is_source_unread` restored to bare membership in `SOURCE_UNREAD_CODES`, as before plan
    22-10, the same call gives the wrong answer: `TypeError: unhashable type`, aborting the
    audit."""
    record = {"code": [], "applicability": r.NOT_APPLICABLE, "applicability_rule_citations": []}
    assert r.uncited_resolutions([record]) == (record,)
    monkeypatch.setattr(
        r, "_code_is_source_unread", lambda code: code in r.SOURCE_UNREAD_CODES, raising=True
    )
    with pytest.raises(TypeError):
        r.uncited_resolutions([record])


def test_the_unread_record_applicability_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """GC-WR-03, T-22-95: a zero-citation record carrying the unread code and `NOT_APPLICABLE` is
    reported by the real module. With `_is_unresolved_applicability` neutralised to always pass --
    the code alone deciding the exemption, as before plan 22-10 -- the same call gives the wrong
    answer `()`."""
    record = {
        "control_id": "SYN-1",
        "code": r.EMS_SOURCE_REFUSED_AS_AUTHORITY,
        "applicability": r.NOT_APPLICABLE,
        "applicability_rule_citations": [],
    }
    assert r.uncited_resolutions([record]) == (record,)
    monkeypatch.setattr(r, "_is_unresolved_applicability", _always_passes, raising=True)
    assert r.uncited_resolutions([record]) == ()


# =================================================================================================
# Plan 22-11 (round-2 gap closure): 22-REVIEW-GAPCLOSURE.md GC-WR-01 (each clause of the
# not-applicable-authority recogniser deletable with every test green, and the kind's named gate
# never comparing the kind), GC-WR-04 (a resolved record naming only EMS, never the Hayes-declared
# hypothetical shapes that granted it) and GC-WR-05 (passthrough attributed to a shared or id-less
# element under a document-level refusal).
# =================================================================================================

_K: Final[str] = r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND

# The first seven are 22-11's mapping-shaped authority values, verbatim from 22-11-PLAN.md's table.
# Each reaches the kind, ref or key-set clause, which none of `_NON_NULL_AUTHORITY_VALUES` does. The
# last three are plan 22-12's non-empty, stripped, non-printable refs (GC2-WR-02, T-22-109), the
# only values that reach the ref clause's printable conjunct. `kind_only` is killed by no
# single-clause mutant -- only by deleting two clauses together -- and stays here as a refusal
# regression value.
_MAPPING_SHAPED_AUTHORITY_VALUES: Final[tuple[tuple[str, dict[str, object]], ...]] = (
    ("wrong_kind", {"authority_kind": "EMS_AUTHORITY_V1", "authority_ref": "x"}),
    (
        "rule_kind_as_authority_kind",
        {"authority_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND, "authority_ref": "x"},
    ),
    ("empty_ref", {"authority_kind": _K, "authority_ref": ""}),
    ("unstripped_ref", {"authority_kind": _K, "authority_ref": " x"}),
    ("integer_ref", {"authority_kind": _K, "authority_ref": 7}),
    ("kind_only", {"authority_kind": _K}),
    ("extra_scope_key", {"authority_kind": _K, "authority_ref": "x", "scope": "all"}),
    ("newline_in_ref", {"authority_kind": _K, "authority_ref": "x\ny"}),
    ("nul_in_ref", {"authority_kind": _K, "authority_ref": "x\x00y"}),
    ("line_separator_in_ref", {"authority_kind": _K, "authority_ref": "x\u2028y"}),
)

# The two record keys that carry an entry's own declaration through.
_PASSTHROUGH_KEYS: Final[tuple[str, str]] = (
    "ems_unresolved_reason",
    "ems_required_non_repository_authority",
)

# The seven keys every record carries since plan 22-11: the six existing ones plus
# `resolution_basis` (GC-WR-04).
_EXPECTED_RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "control_id",
        "applicability",
        "code",
        "applicability_rule_citations",
        *_PASSTHROUGH_KEYS,
        "resolution_basis",
    }
)

_APPLICABLE_TARGET: Final[dict[str, str]] = {
    "production": r.CLASSIFICATION_KNOWN_TRUE,
    "internet_exposed": r.CLASSIFICATION_KNOWN_FALSE,
}


def _expected_resolution_basis() -> dict[str, str]:
    """The basis a resolving synthetic record carries: both Hayes-declared hypothetical kinds and
    `_SYN_AUTHORITY`'s own ref."""
    return {
        "rule_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND,
        "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
        "authority_ref": _SYN_AUTHORITY["authority_ref"],
    }


@pytest.mark.parametrize(
    "authority",
    [pytest.param(value, id=label) for label, value in _MAPPING_SHAPED_AUTHORITY_VALUES],
)
def test_a_mapping_authority_outside_the_recognised_shape_refuses(
    tmp_path: Path, authority: dict[str, object]
) -> None:
    """GC-WR-01, T-22-100: a mapping-shaped authority outside the one recognised shape refuses
    `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED` through both entry points under the matching
    target. The committed recogniser already refuses each; the finding was that deleting its kind,
    ref or key-set clause left every test green. T-22-109: the ten values kill the four in-memory
    mutants as measured -- `no_kind_check` 2 (`wrong_kind`, `rule_kind_as_authority_kind`),
    `no_ref_check` 6 (the six ref values), `no_keyset_check` 1 (`extra_scope_key`) and
    `ref_without_printable` 3 (the three non-printable refs, GC2-WR-02)."""
    control = _with(_synthetic_control(when=_SYN_WHEN), not_applicable_authority=authority)
    repo, commit = _throwaway_applicability_repository(tmp_path, controls=[control])
    expected = (r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED, r.APPLICABILITY_UNRESOLVED, 1)
    assert _single_code(repo, commit, target_classification=dict(_SYN_WHEN)) == expected
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert [(record["control_id"], _outcome_summary(record)) for record in swept] == [
        (_SYN_CONTROL_ID, expected)
    ]


def _authority_walk(authority: object) -> str | None:
    """The pure walk's answer for the resolving synthetic entry carrying `authority`."""
    entry = _with(_synthetic_control(when=_SYN_WHEN), not_applicable_authority=authority)
    return r.applicability_refusal(
        entry, document=_valid_document(controls=[entry]), target_classification=dict(_SYN_WHEN)
    )


def _authority_clause_pair(
    monkeypatch: pytest.MonkeyPatch, predicate_name: str, *, authority: dict[str, object]
) -> tuple[str | None, str | None]:
    """`_load_bearing_pair` over the resolving synthetic entry carrying `authority`."""
    entry = _with(_synthetic_control(when=_SYN_WHEN), not_applicable_authority=authority)
    return _load_bearing_pair(
        monkeypatch, predicate_name, entry=entry, document=_valid_document(controls=[entry])
    )


def test_the_authority_kind_clause_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """GC-WR-01, T-22-100, T-22-101: over a resolving entry whose authority names the kind
    `"EMS_AUTHORITY_V1"`, the real module refuses `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`.
    With `_authority_kind_recognised` neutralised to always pass, the same entry gives the wrong
    answer `None` -- it resolves. The reviewer: under `no_kind_check`,
    `{"authority_kind": "EMS_REAL_AUTHORITY_V1", ...}` resolves. The recognised control, built
    here from `r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` and walked first, unpatched, resolves.
    This is the gate `CAPABILITY_CONTROL_GATES` names for that constant (plan 22-11)."""
    control = _authority_walk(
        {
            "authority_kind": r.RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND,
            "authority_ref": "SYN-AUTHORITY-001",
        }
    )
    real, neutralised = _authority_clause_pair(
        monkeypatch,
        "_authority_kind_recognised",
        authority={"authority_kind": "EMS_AUTHORITY_V1", "authority_ref": "SYN-AUTHORITY-001"},
    )
    assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    assert neutralised is None
    assert control is None


def test_the_authority_ref_clause_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """GC-WR-01, T-22-100: over a resolving entry whose authority ref is `" x"`, the real module
    refuses `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`. With `_authority_ref_recognised`
    neutralised to always pass, the same entry gives the wrong answer `None`. The recognised
    control, walked first and unpatched, resolves."""
    control = _authority_walk({"authority_kind": _K, "authority_ref": "SYN-AUTHORITY-001"})
    real, neutralised = _authority_clause_pair(
        monkeypatch,
        "_authority_ref_recognised",
        authority={"authority_kind": _K, "authority_ref": " x"},
    )
    assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    assert neutralised is None
    assert control is None


def test_the_authority_key_set_clause_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """GC-WR-01, T-22-100: over a resolving entry whose authority carries an extra `scope` key, the
    real module refuses `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`. With
    `_authority_keys_recognised` neutralised to always pass, the same entry gives the wrong answer
    `None` -- the extra key silently dropped. The recognised control, walked first and unpatched,
    resolves."""
    control = _authority_walk({"authority_kind": _K, "authority_ref": "SYN-AUTHORITY-001"})
    real, neutralised = _authority_clause_pair(
        monkeypatch,
        "_authority_keys_recognised",
        authority={"authority_kind": _K, "authority_ref": "SYN-AUTHORITY-001", "scope": "all"},
    )
    assert real == r.EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED
    assert neutralised is None
    assert control is None


def _top_level_function(tree: ast.Module, name: str) -> ast.FunctionDef:
    (found,) = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    return found


def _reads_the_authority_kind(function: ast.FunctionDef) -> tuple[bool, bool]:
    """`(reads the constant by attribute, names the kind predicate)` for one function's body."""
    nodes = list(ast.walk(function))
    by_attribute = any(
        isinstance(node, ast.Attribute) and node.attr == "RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND"
        for node in nodes
    )
    names_predicate = any(
        isinstance(node, ast.Constant) and node.value == "_authority_kind_recognised"
        for node in nodes
    )
    return by_attribute, names_predicate


def test_the_authority_kind_control_is_gated_by_the_leg_that_reads_the_kind() -> None:
    """GC-WR-01, T-22-101: `CAPABILITY_CONTROL_GATES` binds
    `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` to the leg that reads that constant by attribute and
    neutralises `_authority_kind_recognised`. The gate the review found,
    `test_an_unrecognised_not_applicable_authority_refuses`, does neither -- the check observed
    firing on the old binding."""
    gate = dict(r.CAPABILITY_CONTROL_GATES)["RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND"]
    assert gate == "test_the_authority_kind_clause_is_load_bearing"
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    assert _reads_the_authority_kind(_top_level_function(tree, gate)) == (True, True)
    old_gate = _top_level_function(tree, "test_an_unrecognised_not_applicable_authority_refuses")
    assert _reads_the_authority_kind(old_gate) == (False, False)


@pytest.mark.parametrize(
    ("target", "code"),
    [
        pytest.param(dict(_SYN_WHEN), r.RESOLVED_NOT_APPLICABLE, id="not_applicable"),
        pytest.param(dict(_APPLICABLE_TARGET), r.RESOLVED_APPLICABLE, id="applicable"),
    ],
)
def test_a_resolved_record_names_the_hayes_hypothetical_shapes_it_applied(
    tmp_path: Path, target: dict[str, str], code: str
) -> None:
    """GC-WR-04, T-22-102: a resolving record, through both entry points and on both branches,
    names the Hayes-declared hypothetical rule and authority shapes that granted it in
    `resolution_basis`, beside -- never inside -- the three-key D22-06 citation. Before plan 22-11
    the record carried only an EMS citation."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    single = r.resolve_control_applicability(
        _SYN_CONTROL_ID, ems_commit=commit, ems_repository_root=repo, target_classification=target
    )
    assert single["code"] == code, single
    assert r.RECOGNISED_NOT_APPLICABLE_RULE_KIND in json.dumps(single), single
    assert single["resolution_basis"] == _expected_resolution_basis()
    (swept,) = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=target
    )
    assert swept == single
    (citation,) = single["applicability_rule_citations"]
    assert set(citation) == {"ems_commit", "path", "blob"}


def test_every_record_carries_exactly_the_seven_record_keys(
    swept_records: dict[str, dict], real_sweep: tuple[dict, ...]
) -> None:
    """GC-WR-04, T-22-102: every one of the sixteen scenario records and the eighty real records
    carries exactly the seven record keys. A resolving record carries the expected basis; every
    refusal record, and so every real record (D22-07), carries `None`."""
    records = [*swept_records.values(), *real_sweep]
    assert len(records) >= 96
    wrong_keys = [
        (record["code"], sorted(set(record) ^ _EXPECTED_RECORD_KEYS))
        for record in records
        if set(record) != _EXPECTED_RECORD_KEYS
    ]
    assert wrong_keys == []
    resolving = {r.RESOLVED_NOT_APPLICABLE, r.RESOLVED_APPLICABLE}
    for record in records:
        expected = _expected_resolution_basis() if record["code"] in resolving else None
        assert record["resolution_basis"] == expected, record


def _gc_wr05_controls() -> list[object]:
    """GC-WR-05's five elements: two well-formed entries sharing `_DUPLICATED_ID`, an id-less
    resolving entry, a non-mapping element, and a unique entry."""
    return [
        _with(
            _resolving_entry(_DUPLICATED_ID),
            unresolved_reason="SYN-FIRST",
            required_non_repository_authority="EMS",
        ),
        _with(
            _resolving_entry(_DUPLICATED_ID),
            unresolved_reason="SYN-SECOND",
            required_non_repository_authority="ORGANIZATION",
        ),
        _id_less_resolving_entry(),
        "garbage",
        _with(
            _resolving_entry(_UNIQUE_OTHER_ID),
            unresolved_reason="SYN-OTHER",
            required_non_repository_authority="PLATFORM",
        ),
    ]


def _passthrough(record: dict) -> tuple[object, object]:
    return tuple(record[key] for key in _PASSTHROUGH_KEYS)  # type: ignore[return-value]


@pytest.mark.parametrize(
    ("overrides", "code"),
    [
        pytest.param(
            {"applicability_vocabulary": ["APPLICABLE", "NOT_APPLICABLE"]},
            r.EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED,
            id="applicability_vocabulary",
        ),
        pytest.param(
            {
                "not_applicable_semantics": _with(
                    _VALID_NOT_APPLICABLE_SEMANTICS, requires_explicit_controlled_rule=False
                )
            },
            r.EMS_NOT_APPLICABLE_SEMANTICS_UNRECOGNISED,
            id="not_applicable_semantics",
        ),
        pytest.param(
            {
                "classification_vocabulary": _with(
                    _VALID_CLASSIFICATION_VOCABULARY, unknown_is_not_false=False
                )
            },
            r.EMS_CLASSIFICATION_VOCABULARY_UNRECOGNISED,
            id="classification_vocabulary",
        ),
    ],
)
def test_a_document_refusal_attributes_no_passthrough_to_a_shared_or_id_less_element(
    tmp_path: Path, overrides: dict[str, object], code: str
) -> None:
    """GC-WR-05, T-22-104: under a document-level refusal, the two elements sharing
    `_DUPLICATED_ID` and the id-less element carry no passthrough -- no identified control made
    their declarations -- and the single call for `_DUPLICATED_ID` equals both of its sweep
    records. Before plan 22-11 they carried `SYN-FIRST`/`EMS`, `SYN-SECOND`/`ORGANIZATION` and the
    id-less entry's own reason, and the single call equalled only the first. The unique
    `_UNIQUE_OTHER_ID` keeps its passthrough: that residue is round-1 IN-03, deliberately open."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=_gc_wr05_controls(), document_overrides=overrides
    )
    swept = r.resolve_every_control(
        ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
    )
    assert len(swept) == 5
    assert [_passthrough(record) for record in swept[:4]] == [(None, None)] * 4
    assert [(record["code"], len(record["applicability_rule_citations"])) for record in swept] == [
        (code, 1)
    ] * 5
    single = r.resolve_control_applicability(
        _DUPLICATED_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert single == swept[0]
    assert single == swept[1]
    other = r.resolve_control_applicability(
        _UNIQUE_OTHER_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert other == swept[4]
    assert _passthrough(other) == ("SYN-OTHER", "PLATFORM")


# Plan 22-11 Task 2: the provenance and attribution legs. Each computes the real module's answer
# first, then installs the neutralised check into the module with `raising=True` and asserts the
# wrong answer. Every neutralised form is a lambda, so no leg defines a nested stand-in.


def _passthrough_projection(repo: Path, commit: str) -> list[tuple[object, ...]]:
    """The sweep under the matching target, projected to `(control_id, ems_unresolved_reason,
    ems_required_non_repository_authority)`."""
    return [
        (record["control_id"], *_passthrough(record))
        for record in r.resolve_every_control(
            ems_commit=commit, ems_repository_root=repo, target_classification=dict(_SYN_WHEN)
        )
    ]


def test_the_resolution_basis_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """GC-WR-04, T-22-102: the real module's resolving record names the Hayes-declared hypothetical
    shapes in `resolution_basis`. With `_resolution_basis` neutralised to return `None` -- the
    module's behaviour before plan 22-11, a resolved record pointing only at EMS -- the same call
    gives the wrong answer: `resolution_basis` `None` and no `HAYES_HYPOTHETICAL_` anywhere in
    it."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path, controls=[_synthetic_control(when=_SYN_WHEN)]
    )
    real = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert real["resolution_basis"] == _expected_resolution_basis()
    assert "HAYES_HYPOTHETICAL_" in json.dumps(real["resolution_basis"])
    monkeypatch.setattr(r, "_resolution_basis", lambda _entry: None, raising=True)
    neutralised = r.resolve_control_applicability(
        _SYN_CONTROL_ID,
        ems_commit=commit,
        ems_repository_root=repo,
        target_classification=dict(_SYN_WHEN),
    )
    assert neutralised["resolution_basis"] is None
    assert "HAYES_HYPOTHETICAL_" not in json.dumps(neutralised["resolution_basis"])


def test_the_entry_attributability_check_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """GC-WR-05, T-22-104: under the unrecognised applicability vocabulary, the real module's sweep
    passes nothing through from the two elements sharing `_DUPLICATED_ID`. With
    `_entry_attributable` neutralised to always pass -- attribution decided by the code alone, as
    before plan 22-11 -- the same sweep gives the wrong answer: each duplicate carries its own
    `SYN-FIRST`/`EMS` and `SYN-SECOND`/`ORGANIZATION`, declarations no identified control made."""
    repo, commit = _throwaway_applicability_repository(
        tmp_path,
        controls=_gc_wr05_controls()[:2],
        document_overrides={"applicability_vocabulary": list(_UNRECOGNISED_VOCABULARY)},
    )
    assert _passthrough_projection(repo, commit) == [(_DUPLICATED_ID, None, None)] * 2
    monkeypatch.setattr(r, "_entry_attributable", lambda _entry, _document: True, raising=True)
    assert _passthrough_projection(repo, commit) == [
        (_DUPLICATED_ID, "SYN-FIRST", "EMS"),
        (_DUPLICATED_ID, "SYN-SECOND", "ORGANIZATION"),
    ]
