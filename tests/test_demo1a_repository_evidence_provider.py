"""ACQUIRE-01, ACQUIRE-03: the repository-evidence provider seam's own test file -- one
schema-valid, `fixture:`-marked record per declared evidence path found at the contracted commit,
and a declared path absent at that commit reported rather than dropped (T-24-72).

Every fixture repository driven here is built at test time from the recipe plan 24-03 committed at
`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`, replayed under
`tmp_path` through `test_demo1a_target_resolution._build_fixture_repository`, imported by basename.
This plan creates no new fixture file.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_repository_evidence_provider.py
"""

from __future__ import annotations

import ast
import hashlib
import inspect
import socket
import sys
import types
from pathlib import Path
from typing import Final

import aa4_suite_netblock
import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import FIRST_PARTY, import_closure
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers
from test_demo1a_platform_evidence_provider import (
    _JOINT_CONCLUSION,
    _NETWORK_CAPABLE_MODULES,
    _doc_of,
    _flat,
    _missing_gap_phrases,
    _named_docstrings_of,
    _unattributed_conclusions,
)
from test_demo1a_target_resolution import (
    FIXTURE_REPOSITORY_NAME,
    _build_fixture_repository,
    _recipe_entry,
)

from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_repository_evidence_provider as provider

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_FIXED_RECORDED_AT_UTC: Final[str] = "2026-09-20T00:00:00Z"
_PROVIDER_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_repository_evidence_provider"
_PROVIDER_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_repository_evidence_provider.py"
)


# ---------------------------------------------------------------------------------------------
# Task 1 -- the seam's positive path, and a declared-but-absent path reported not dropped
# ---------------------------------------------------------------------------------------------


def test_the_seam_returns_one_record_per_declared_evidence_path(tmp_path: Path) -> None:
    """The positive path: one schema-valid record per declared evidence path at the contracted
    commit, in sorted path order, ids running from `REPOSITORY_EVIDENCE_RECORD_ID_START`, every
    `source` carrying the `fixture:` marker and naming the repository and the path."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    acquisition_paths = tuple(entry["evidence_paths"])

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=acquisition_paths,
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()

    assert result["read_error"] is None
    assert result["missing_paths"] == ()
    assert len(result["records"]) == len(acquisition_paths)
    assert [record["evidence_record_id"] for record in result["records"]] == [
        f"EV-{provider.REPOSITORY_EVIDENCE_RECORD_ID_START + offset:04d}"
        for offset in range(len(acquisition_paths))
    ]
    for record, path in zip(result["records"], sorted(acquisition_paths), strict=True):
        assert record["source"] == f"fixture:{FIXTURE_REPOSITORY_NAME}/{path}"
        assert record["evidence_source_class"] == provider.REPOSITORY_EVIDENCE_SOURCE_CLASS
        assert record["acquisition_method"] == provider.REPOSITORY_ACQUISITION_METHOD
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "evidence_record", record
        )
        assert errors == [], errors


def test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped(
    tmp_path: Path,
) -> None:
    """T-24-72: a declared evidence path the recipe never commits is reported through
    `missing_paths` with `read_error` still `None`, and the record count is one lower -- never
    silently dropped, which is how an acquisition gap becomes an evaluation conclusion in a later
    phase."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    real_paths = tuple(entry["evidence_paths"])
    absent_path = "NEVER-COMMITTED.md"
    assert absent_path not in real_paths

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=(*real_paths, absent_path),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()

    assert result["read_error"] is None
    assert result["missing_paths"] == (absent_path,)
    assert len(result["records"]) == len(real_paths)


# ---------------------------------------------------------------------------------------------
# Task 2 -- the contracted-SHA proof, the digest recomputation proof, and the seam controls
# ---------------------------------------------------------------------------------------------


def _digest_tree(root: Path) -> dict[str, str]:
    """A sorted mapping of every file under `root` -- `.git` included -- to its bytes digest, the
    same shape `test_demo1a_target_resolution._digest_tree` uses for its own write-nothing
    proof."""
    return {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def _zero_argument_offenders(module: object) -> list[str]:
    """Every public class defined directly on `module` whose `__call__` takes a parameter list
    other than exactly `("self",)`. Restricted to classes `module` itself defines -- via
    `__module__` equality against `module.__name__` -- so an imported class carried through the
    module's own namespace is never mistaken for one this module defines."""
    offenders: list[str] = []
    for name, obj in vars(module).items():
        if name.startswith("_") or not isinstance(obj, type):
            continue
        if obj.__module__ != getattr(module, "__name__", None):
            continue
        if "__call__" not in obj.__dict__:
            continue
        params = tuple(inspect.signature(obj.__dict__["__call__"]).parameters)
        if params != ("self",):
            offenders.append(name)
    return offenders


def test_every_repository_seam_call_signature_is_zero_argument() -> None:
    """T-24-73: every `__call__` this module declares takes only `self`. A seam typed
    `(path: Path)` would pass an import-closure check while holding full filesystem capability
    (the measured "probe R1" defect class) -- the zero-argument contract, not the import
    allowlist, is what makes the consuming orchestrator's purity claim true."""
    assert _zero_argument_offenders(provider) == []


def test_the_zero_argument_seam_check_fires_on_a_planted_one_argument_seam() -> None:
    """Non-vacuity leg for the check above: a throwaway class whose `__call__` takes a second
    parameter, run through the identical computation, is reported."""

    class PlantedSeam:
        def __call__(self, repository_root: object) -> object:
            return repository_root

    PlantedSeam.__module__ = "planted_module"
    fake_module = types.ModuleType("planted_module")
    fake_module.PlantedSeam = PlantedSeam  # type: ignore[attr-defined]
    assert _zero_argument_offenders(fake_module) == ["PlantedSeam"]


def test_the_provider_reads_the_contracted_commit_and_not_the_working_tree(
    tmp_path: Path,
) -> None:
    """T-24-70, ACQUIRE-01: the record's digest is unchanged, and still equals the committed
    blob's digest, after the working-tree copy of an acquired path is made to disagree with it --
    proof that a verb allowlist alone does not establish "at the contracted SHA", only a read
    addressed by commit does.

    `_build_fixture_repository` builds every commit through pure plumbing (`hash-object`,
    `mktree`, `commit-tree`), so the throwaway repository carries no checked-out working tree at
    all until this test plants one file by hand; `_throwaway_git`'s own docstring is explicit that
    no checkout, reset, restore, clean or stash verb is ever used against a throwaway built by
    that helper family, so materialising a working tree through git was never available. The plant
    below is therefore a plain filesystem write under `tmp_path`, never a git command -- and a
    planted file whose bytes differ from the committed blob's *is* the "working tree disagrees
    with the contracted commit" condition this proof needs; no pre-existing checkout is required
    for that disagreement to exist. The committed bytes are read independently through
    `demo1a_git_reader`, never from the filesystem, so the two sides of the comparison cannot
    share a source.
    """
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    target_path = min(entry["evidence_paths"])

    inventory = reader.walk_blobs(shas[-1], repository_root=repo)
    _mode, blob_sha = inventory[target_path]
    committed_bytes = reader.read_blob_bytes(blob_sha, repository_root=repo)

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=(target_path,),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    before_result = source()
    assert before_result["read_error"] is None
    before_digest = before_result["records"][0]["content_sha256"]
    assert before_digest == hashlib.sha256(committed_bytes).hexdigest()

    planted_bytes = committed_bytes + b"\nPLANTED WORKING-TREE EDIT, NEVER COMMITTED\n"
    working_tree_path = repo / target_path
    working_tree_path.parent.mkdir(parents=True, exist_ok=True)
    working_tree_path.write_bytes(planted_bytes)
    # The proof cannot pass by coincidence: the working tree and the contracted commit genuinely
    # disagree at this path before the second acquisition runs.
    assert working_tree_path.read_bytes() != committed_bytes

    after_result = source()
    assert after_result["read_error"] is None
    after_digest = after_result["records"][0]["content_sha256"]

    assert after_digest == before_digest
    assert after_digest == hashlib.sha256(committed_bytes).hexdigest()
    assert after_digest != hashlib.sha256(planted_bytes).hexdigest()


def test_the_repository_envelope_reports_the_commit_it_read(tmp_path: Path) -> None:
    """D24-10: the envelope names the commit every read in it was addressed by, and the member
    tracks the binding rather than restating a constant.

    The test above proves the seam reads the commit it was constructed with and not a working
    tree; it cannot say *which* commit that was to anyone downstream. The consuming orchestrator
    is pure and its seams are zero-argument, so this member is the only route by which the commit
    can cross the seam at all -- and without it the orchestrator could not tell evidence read at
    the contracted commit from evidence read at any other, which is the gap D24-10 ruled a
    governed stop.

    Both arms use the same repository, so what differs between them is the binding and nothing
    else. The second arm is the one that makes this a measurement: bound to the root commit, the
    member reports the root commit, and the records are the root commit's -- `README.md` alone,
    with the head commit's three other declared paths reported missing.
    """
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    acquisition_paths = tuple(entry["evidence_paths"])
    assert len(shas) >= 2 and shas[0] != shas[-1], shas

    def _envelope_at(commit: str) -> dict:
        return provider.RepositoryEvidenceSource(
            repository_root=repo,
            commit_sha=commit,
            repository_name=FIXTURE_REPOSITORY_NAME,
            acquisition_paths=acquisition_paths,
            recorded_at_utc=_FIXED_RECORDED_AT_UTC,
        )()

    head_envelope = _envelope_at(shas[-1])
    assert head_envelope["read_error"] is None
    assert head_envelope["commit_sha"] == shas[-1]
    assert head_envelope["missing_paths"] == ()
    assert len(head_envelope["records"]) == len(acquisition_paths)

    root_envelope = _envelope_at(shas[0])
    assert root_envelope["read_error"] is None
    assert root_envelope["commit_sha"] == shas[0]
    assert root_envelope["commit_sha"] != head_envelope["commit_sha"]

    root_inventory = reader.walk_blobs(shas[0], repository_root=repo)
    present = tuple(sorted(path for path in acquisition_paths if path in root_inventory))
    assert present, "the root commit carries none of the declared paths; the arm would be vacuous"
    assert len(root_envelope["records"]) == len(present)
    assert root_envelope["missing_paths"] == tuple(
        sorted(path for path in acquisition_paths if path not in root_inventory)
    )


def test_the_envelope_reports_its_commit_on_the_read_failure_path(tmp_path: Path) -> None:
    """D24-10, the half that matters most: a classified read failure names its commit too.

    An envelope carrying no record at all is exactly where a reader most needs to know which
    commit produced nothing, and it is the shape a stub is most likely to write without the
    member. The value is reported verbatim -- the object name the seam was handed, not a
    normalised or resolved form -- so the second arm's malformed abbreviation appears exactly as
    the caller spelled it. The seam holds no capability to resolve it into anything else, and
    inventing one would be the read the consuming orchestrator's purity claim forbids.
    """
    not_a_repo = tmp_path / "not_a_repository"
    not_a_repo.mkdir()
    forty_hex_but_absent = "0" * 40

    absent = provider.RepositoryEvidenceSource(
        repository_root=not_a_repo,
        commit_sha=forty_hex_but_absent,
        repository_name="whatever",
        acquisition_paths=("README.md",),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )()
    assert absent["read_error"] is not None
    assert absent["records"] == ()
    assert absent["commit_sha"] == forty_hex_but_absent

    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    abbreviated = shas[-1][:7]
    malformed = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=abbreviated,
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=("README.md",),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )()
    assert malformed["read_error"] is not None
    assert malformed["records"] == ()
    assert malformed["commit_sha"] == abbreviated
    assert malformed["commit_sha"] != shas[-1]


def test_the_record_digest_is_recomputed_from_the_blob_bytes(tmp_path: Path) -> None:
    """T-24-71, ACQUIRE-03: every record's digest equals an independent recomputation from the
    committed blob bytes (positive half), and `build_repository_evidence_record` handed
    substituted bytes produces a different digest (negative half) -- proof the builder hashes its
    input rather than looking anything up."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    acquisition_paths = tuple(entry["evidence_paths"])

    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=acquisition_paths,
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()
    assert result["read_error"] is None

    inventory = reader.walk_blobs(shas[-1], repository_root=repo)
    for record, path in zip(result["records"], sorted(acquisition_paths), strict=True):
        _mode, blob_sha = inventory[path]
        expected = hashlib.sha256(
            reader.read_blob_bytes(blob_sha, repository_root=repo)
        ).hexdigest()
        assert record["content_sha256"] == expected

    real_bytes = b"real committed bytes"
    substituted_bytes = b"substituted bytes, never committed"
    real_record = provider.build_repository_evidence_record(
        repository_name=FIXTURE_REPOSITORY_NAME,
        path="README.md",
        blob_bytes=real_bytes,
        evidence_record_id="EV-9001",
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    substituted_record = provider.build_repository_evidence_record(
        repository_name=FIXTURE_REPOSITORY_NAME,
        path="README.md",
        blob_bytes=substituted_bytes,
        evidence_record_id="EV-9001",
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    assert real_record["content_sha256"] != substituted_record["content_sha256"]
    assert real_record["content_sha256"] == hashlib.sha256(real_bytes).hexdigest()
    assert substituted_record["content_sha256"] == hashlib.sha256(substituted_bytes).hexdigest()


def test_the_seam_classifies_a_reader_failure_instead_of_raising(tmp_path: Path) -> None:
    """T-24-79, D-05: a reader failure is classified through `read_error`, never raised through
    the seam -- a provider exception reaching a pure orchestrator is the D-05 defect class. Covers
    both the not-a-repository path and the malformed-commit path; the second is also T-24-78's
    reachability proof, showing `_require_object_name`'s argument guard is reached before any
    argv is built."""
    not_a_repo = tmp_path / "not_a_repository"
    not_a_repo.mkdir()
    forty_hex_but_absent = "0" * 40

    source = provider.RepositoryEvidenceSource(
        repository_root=not_a_repo,
        commit_sha=forty_hex_but_absent,
        repository_name="whatever",
        acquisition_paths=("README.md",),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()
    assert result["records"] == ()
    assert result["missing_paths"] == ()
    assert result["read_error"] is not None
    assert "GitReadError" in result["read_error"]

    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    malformed_source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1][:7],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=("README.md",),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    malformed_result = malformed_source()
    assert malformed_result["records"] == ()
    assert malformed_result["missing_paths"] == ()
    assert malformed_result["read_error"] is not None
    assert "MalformedObjectNameError" in malformed_result["read_error"]


def test_a_malformed_construction_argument_is_refused(tmp_path: Path) -> None:
    """The precondition error is a real control, not a declaration: a non-`Path` repository root,
    a non-`str` commit and a non-sequence path list each raise
    `RepositoryEvidencePreconditionError` at construction. Raised rather than classified because a
    malformed construction argument is a caller defect, not a governance condition a fixture
    repository's own content could produce."""
    valid = {
        "repository_root": tmp_path,
        "commit_sha": "0" * 40,
        "repository_name": FIXTURE_REPOSITORY_NAME,
        "acquisition_paths": ("README.md",),
        "recorded_at_utc": _FIXED_RECORDED_AT_UTC,
    }
    for field, bad_value in (
        ("repository_root", str(tmp_path)),
        ("commit_sha", 40),
        ("acquisition_paths", "README.md"),
    ):
        with pytest.raises(provider.RepositoryEvidencePreconditionError) as exc_info:
            provider.RepositoryEvidenceSource(**{**valid, field: bad_value})
        assert field in str(exc_info.value)

    # The positive half, so the guard is not simply refusing everything.
    assert provider.RepositoryEvidenceSource(**valid) is not None


def test_the_record_id_start_is_resolved_from_the_module_global_at_call_time(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`REPOSITORY_EVIDENCE_RECORD_ID_START` is read from the module global when the seam is
    called, never bound as a default argument at `def` time (the W2 lesson) -- proven by rebinding
    the global **after** the seam is constructed and observing the ids move. The explicit argument
    still wins over the global, which is what keeps plan 24-07 able to allocate its own range."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    assert source()["records"][0]["evidence_record_id"] == "EV-0001"

    monkeypatch.setattr(provider, "REPOSITORY_EVIDENCE_RECORD_ID_START", 500)
    assert source()["records"][0]["evidence_record_id"] == "EV-0500"

    explicit = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
        evidence_record_id_start=7,
    )
    assert explicit()["records"][0]["evidence_record_id"] == "EV-0007"


def test_the_provider_reaches_only_the_declared_verb(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """T-24-80: the verb set an acquisition actually reaches equals `REPOSITORY_REACHED_GIT_VERBS`
    -- recorded by wrapping the reader's own `_run_git`, not read from a declaration -- and that
    set is a subset of the reader's four-verb allowlist. This module declares no allowlist of its
    own (D24-07)."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )

    recorded: list[str] = []
    real_run_git = reader._run_git

    def _recording_run_git(verb: str, *args: str, repository_root: Path):
        recorded.append(verb)
        return real_run_git(verb, *args, repository_root=repository_root)

    monkeypatch.setattr(reader, "_run_git", _recording_run_git)
    # Cleared immediately before the call under measurement, so no other call in this test can
    # contribute to the recorded set.
    recorded.clear()

    result = source()

    assert result["read_error"] is None
    assert recorded, "the recorder observed no git call at all -- the proof would be vacuous"
    assert set(recorded) == set(provider.REPOSITORY_REACHED_GIT_VERBS)
    assert provider.REPOSITORY_REACHED_GIT_VERBS <= reader.ALLOWED_GIT_VERBS


def test_the_acquisition_writes_nothing_to_the_fixture_repository(tmp_path: Path) -> None:
    """T-24-77 (CR-01): a "read-only" acquisition is proven not to mutate the fixture repository's
    git directory, established for this module's own call pattern rather than inherited as prose.
    A verb allowlist alone is not a read-only claim."""
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )

    # Run once first, so git's own first-read caching is not mistaken for a write by the
    # before/after comparison below.
    assert source()["read_error"] is None

    before = _digest_tree(repo)
    assert before, "the digest covered no file at all -- the proof would be vacuous"
    assert any(name.startswith(".git") for name in before)
    assert source()["read_error"] is None
    after = _digest_tree(repo)

    assert before == after


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """Every control in `CAPABILITY_CONTROL_GATES` resolves to a real attribute (or, for a dotted
    `Class.method` entry, a real bound method) of the provider module, and every gate a real
    top-level `def` in this file, found with `ast`; a planted pair whose gate does not exist is
    reported by the same computation."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _resolves(dotted: str) -> bool:
        target: object = provider
        for part in dotted.split("."):
            target = getattr(target, part, None)
            if target is None:
                return False
        return True

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (_resolves(control) and name in defined)
        ]

    assert len(provider.CAPABILITY_CONTROL_GATES) == 4
    assert _missing(provider.CAPABILITY_CONTROL_GATES) == []
    planted = (
        (
            "RepositoryEvidenceSource.__call__",
            "test_a_planted_gate_that_does_not_exist_in_this_file",
        ),
    )
    assert _missing(planted) == list(planted)


# ---------------------------------------------------------------------------------------------
# Task 3 -- the no-network controls, each named for the channel it actually covers
# ---------------------------------------------------------------------------------------------

# This module's closure is NOT the platform provider's. It reaches `hayes_verify.demo1a_git_reader`,
# which imports `subprocess` -- and, transitively, `os`, `re` and `dataclasses` -- because that
# reader is the sanctioned four-verb subprocess reader for this whole namespace. The set below is
# the closure measured in this tree, declared so the assertion against it is a real gate: any new
# import, network-capable or not, appears here as a failure rather than passing unnoticed.
REPOSITORY_PROVIDER_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "typing",
        "hashlib",
        "pathlib",
        "hayes_verify",
        "re",
        "os",
        "subprocess",
        "dataclasses",
    }
)

# The declared network-capable set is imported from the platform seam's own test file rather than
# re-declared, so there is one such list in this phase and not two that can drift. `subprocess` is
# a member of it because the platform seam reaches no subprocess at all; this module legitimately
# does, through the sanctioned reader alone (measured: the raw intersection of this module's
# closure with that set is exactly `{"subprocess"}`). The intersection asserted below is therefore
# taken with `subprocess` withheld -- withheld, never waived: that channel is bounded by
# `test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader`, which makes
# a stronger statement about it than an intersection check could.
_NETWORK_CAPABLE_EXCEPT_SUBPROCESS: Final[frozenset[str]] = _NETWORK_CAPABLE_MODULES - frozenset(
    {"subprocess"}
)

# T-24-74: the only subprocess channel this module's closure may reach.
SANCTIONED_SUBPROCESS_READERS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_git_reader"}
)


def test_the_repository_provider_import_closure_carries_no_network_capable_import() -> None:
    """T-24-75: the transitive closure is a subset of `REPOSITORY_PROVIDER_ALLOWED_IMPORTS`, and
    its intersection with the declared network-capable set -- `subprocess` withheld for the reason
    the comment above that constant states -- is empty.

    What this proves: no network-capable module is reachable through this module's imports. What
    it does not prove: it does not see an injected `Path`-typed seam (that is
    `test_every_repository_seam_call_signature_is_zero_argument`'s job), it does not see an
    in-process socket opened at call time (that is the network block's job), and it deliberately
    does not forbid `subprocess`, which this module does reach -- bounding that channel is the
    sanctioned-reader test's job, not this one's. The three controls are joint, and no one of them
    establishes "no network call is possible" alone."""
    tops, _dynamic = import_closure(_PROVIDER_SOURCE_PATH, _PROVIDER_MODULE_NAME)
    assert tops <= REPOSITORY_PROVIDER_ALLOWED_IMPORTS, (
        tops - REPOSITORY_PROVIDER_ALLOWED_IMPORTS
    )
    network_hits = tops & _NETWORK_CAPABLE_EXCEPT_SUBPROCESS
    assert not network_hits, network_hits
    # The withheld member is stated, not assumed: if this module ever stopped reaching subprocess,
    # the carve-out above would be dead weight and this assertion says so.
    assert "subprocess" in tops


def test_the_import_closure_check_fires_on_a_planted_network_import(tmp_path: Path) -> None:
    """Non-vacuity leg for the check above: a throwaway module importing one network-capable
    member, run through the same `import_closure` entry and the same withheld set, reports a
    non-empty intersection. Built from fragments at call time so this file's own source never
    carries the injected import as a real one."""
    network_module = "url" + "lib"
    planted = tmp_path / "planted_network_import.py"
    planted.write_text("import " + network_module + "\n", encoding="utf-8")

    tops, _dynamic = import_closure(planted, "planted_network_import")
    assert tops & _NETWORK_CAPABLE_EXCEPT_SUBPROCESS
    assert not (tops <= REPOSITORY_PROVIDER_ALLOWED_IMPORTS)


def test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-24-74: every first-party module this closure reaches is scanned for a direct `subprocess`
    import, and only `hayes_verify.demo1a_git_reader` is permitted to carry one. This is the
    control that bounds the subprocess channel the import-closure check deliberately does not
    forbid. The shared entry is imported from `tests/test_demo0_summary.py`, never
    reimplemented."""
    assert_reach_only_sanctioned_subprocess_readers(
        _PROVIDER_SOURCE_PATH,
        _PROVIDER_MODULE_NAME,
        monkeypatch,
        sanctioned=SANCTIONED_SUBPROCESS_READERS,
    )


def test_the_sanctioned_reader_proof_fires_when_the_reader_is_not_sanctioned(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Non-vacuity leg for the check above: the identical call with an empty sanctioned set must
    raise, naming the reader it found. Without this leg, a closure that reached no subprocess at
    all -- or a helper that silently scanned nothing -- would pass the check above for the wrong
    reason."""
    with pytest.raises(AssertionError, match="demo1a_git_reader"):
        assert_reach_only_sanctioned_subprocess_readers(
            _PROVIDER_SOURCE_PATH,
            _PROVIDER_MODULE_NAME,
            monkeypatch,
            sanctioned=frozenset(),
        )


def test_the_purity_analyser_is_the_launcher_gates_analyser() -> None:
    """A future "fix" that pastes a local copy of the analyser rather than importing it must fail
    this test loudly, rather than silently substituting an unproved analyser for the one already
    proved non-vacuous against nine violator fixtures (T-1-19 / T-1-22's failure class)."""
    assert import_closure is test_aa4_launcher_purity.import_closure


def test_the_network_block_is_installed_in_this_run() -> None:
    """Without this, `test_the_repository_provider_acquires_under_the_network_block` below would
    be vacuous. Run with the suite netblock plugin loaded; must fail (never skip) when it is not.

    Under a plugin load, the plugin identity (`tests.aa4_suite_netblock`) installed the block, not
    the `aa4_suite_netblock` identity this file imports -- a different module *object*, so its
    raised exception is a different class object even though it is defined identically
    (`tests/aa4_suite_netblock.py`'s own docstring, CR-G03). `NetworkAccessBlockedError` subclasses
    `OSError` precisely so a caller need not know which identity is active; this test therefore
    catches `OSError`, following `tests/test_aa4_suite_offline.py`'s own precedent for this case,
    as `tests/test_demo1a_platform_evidence_provider.py`'s identically-named test does."""
    assert aa4_suite_netblock._is_installed() is True
    with pytest.raises(OSError):
        socket.create_connection(("127.0.0.1", 9))


def test_the_repository_provider_acquires_under_the_network_block(tmp_path: Path) -> None:
    """T-24-76: a full acquisition completes with `read_error` of `None` while the in-process
    socket block is installed, so the acquisition path opens no in-process socket. This proves the
    in-process channel only: the subprocess channel this module legitimately reaches is covered by
    the sanctioned-reader proof above, and the import channel by the closure proof -- neither is
    established by this test."""
    assert aa4_suite_netblock._is_installed() is True
    entry = _recipe_entry(FIXTURE_REPOSITORY_NAME)
    repo, shas = _build_fixture_repository(tmp_path, FIXTURE_REPOSITORY_NAME)
    source = provider.RepositoryEvidenceSource(
        repository_root=repo,
        commit_sha=shas[-1],
        repository_name=FIXTURE_REPOSITORY_NAME,
        acquisition_paths=tuple(entry["evidence_paths"]),
        recorded_at_utc=_FIXED_RECORDED_AT_UTC,
    )
    result = source()
    assert result["read_error"] is None
    assert len(result["records"]) == len(entry["evidence_paths"])


# ---------------------------------------------------------------------------------------------
# T-24-55 -- the enforcing check for what the three no-network proofs *claim*
# ---------------------------------------------------------------------------------------------
#
# T-24-55's threat is an overclaim: presenting any one of the proofs above as alone establishing
# the joint conclusion. The row named `test_the_network_block_is_installed_in_this_run` as its
# mitigation -- a sound non-vacuity check for the socket half, but one that reads no docstring and
# cannot detect an overclaim. Under CLAUDE.md § Threat models the row therefore named no check
# that enforces the threat it states, and the invariant held by care alone. This is that check,
# for this seam's three controls.
#
# **The helpers are imported, never reimplemented** (T-24-110's discipline). `_flat`, `_doc_of`,
# `_named_docstrings_of`, `_unattributed_conclusions` and `_missing_gap_phrases` are the platform
# seam's own, so there is one such detector in this phase and not two that can drift apart -- and
# the drift would always be in the direction of passing. Arm 5 of the gate asserts the object
# identity, so a later local copy pasted in to "fix" an import fails loudly.
#
# What differs here is only the declared wording, because this seam's claim genuinely differs: it
# rests on three controls, not two, and the third exists because this module *does* reach
# `subprocess` through the sanctioned four-verb reader.

_REPOSITORY_IMPORT_CLOSURE_GAP_PHRASES: Final[tuple[str, ...]] = (
    "it does not see an injected `Path`-typed seam",
    "test_every_repository_seam_call_signature_is_zero_argument",
    "it does not see an in-process socket opened at call time",
    "it deliberately does not forbid `subprocess`",
    "The three controls are joint",
)
_SANCTIONED_READER_GAP_PHRASES: Final[tuple[str, ...]] = (
    "the control that bounds the subprocess channel",
    "only `hayes_verify.demo1a_git_reader` is permitted",
)
_REPOSITORY_NETWORK_BLOCK_GAP_PHRASES: Final[tuple[str, ...]] = (
    "This proves the in-process channel only",
    "covered by the sanctioned-reader proof above",
    "neither is established by this test",
)

# The other half the import-closure control's docstring names, resolved to a real function object
# by the gate rather than merely found as a string.
_REPOSITORY_CITED_OTHER_HALVES: Final[tuple[str, ...]] = (
    "test_every_repository_seam_call_signature_is_zero_argument",
)


def test_all_three_repository_no_network_proofs_state_a_joint_claim_and_name_their_gaps() -> None:
    """T-24-55's enforcing check for this seam, the counterpart of
    `tests/test_demo1a_platform_evidence_provider.py::
    test_both_platform_no_network_proofs_state_a_joint_claim_and_name_their_gaps`.

    Five arms.

    1. **No overclaim.** The governed docstrings are *derived*, never hand-listed: every docstring
       the provider module carries and every docstring this test module carries, this gate's own
       included. Any that states `_JOINT_CONCLUSION` must attribute it jointly in the same
       docstring.
    2. **Each control names its own gap.** The import-closure proof must still say it sees neither
       an injected `Path`-typed seam nor an in-process socket opened at call time, and that it
       deliberately does not forbid `subprocess`; the sanctioned-reader proof must still say it is
       what bounds that subprocess channel; the network-block proof must still say it proves the
       in-process channel only and that neither other channel is established by it. Those
       sentences are what make the trio's claim joint rather than three separate assertions of the
       same conclusion.
    3. **The other half resolves.** The name the import-closure docstring cites is looked up in
       this module's `globals()` and must be a real callable, not a plausible string.
    4. **The three-control shape is still factually true.** Every docstring here rests on this
       module genuinely reaching `subprocess` through the sanctioned reader -- that is *why* there
       are three controls rather than the platform seam's two, and why the intersection check
       withholds exactly one member. If the closure stopped reaching `subprocess`, or the
       sanctioned set widened, the wording pinned in arm 2 would be describing a structure that no
       longer exists.
    5. **The detectors are the platform seam's own objects**, never a local copy.

    **Stated limit, the same one the platform gate states.** This reads declared wording: it
    reports the conclusion stated with no joint attribution anywhere in the same docstring, and it
    pins the exact gap sentences the three controls carry today. An overclaim written in wholly
    different words is outside it. What it forbids is the shape T-24-55 names.
    """
    governed = tuple(
        _named_docstrings_of(provider) + _named_docstrings_of(sys.modules[__name__])
    )
    stating = [name for name, doc in governed if _JOINT_CONCLUSION in _flat(doc)]
    assert len(stating) >= 2, (
        "fewer than two governed docstrings state the conclusion at all, so arm 1 would be "
        f"near-vacuous: {stating}"
    )
    unattributed = _unattributed_conclusions(governed)
    assert unattributed == [], (
        "docstring(s) state the conclusion while attributing it to nothing but themselves, which "
        f"is T-24-55's overclaim shape: {unattributed}"
    )

    missing = _missing_gap_phrases(
        (
            (
                test_the_repository_provider_import_closure_carries_no_network_capable_import,
                _REPOSITORY_IMPORT_CLOSURE_GAP_PHRASES,
            ),
            (
                test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader,
                _SANCTIONED_READER_GAP_PHRASES,
            ),
            (
                test_the_repository_provider_acquires_under_the_network_block,
                _REPOSITORY_NETWORK_BLOCK_GAP_PHRASES,
            ),
        )
    )
    assert missing == [], (
        "a no-network control's docstring no longer names the channel it does not cover, so its "
        f"third of the joint claim now reads as the whole of it: {missing}"
    )

    for cited in _REPOSITORY_CITED_OTHER_HALVES:
        assert callable(globals().get(cited)), (
            f"a no-network docstring names {cited} as the other half of this claim, and this "
            "module defines no such function"
        )

    tops, _dynamic = import_closure(_PROVIDER_SOURCE_PATH, _PROVIDER_MODULE_NAME)
    assert "subprocess" in tops, (
        "every no-network docstring here is written around this module reaching `subprocess` "
        "through the sanctioned reader. It no longer does, so the three-control account -- and "
        "the withheld member of the intersection check -- describes a structure that is gone"
    )
    assert SANCTIONED_SUBPROCESS_READERS == frozenset({"hayes_verify.demo1a_git_reader"}), (
        "the sanctioned-reader docstring says only `hayes_verify.demo1a_git_reader` may carry a "
        f"subprocess import; the sanctioned set now says {sorted(SANCTIONED_SUBPROCESS_READERS)}"
    )
    assert _NETWORK_CAPABLE_EXCEPT_SUBPROCESS == _NETWORK_CAPABLE_MODULES - frozenset(
        {"subprocess"}
    )

    import test_demo1a_platform_evidence_provider as platform_tests

    assert _unattributed_conclusions is platform_tests._unattributed_conclusions
    assert _missing_gap_phrases is platform_tests._missing_gap_phrases
    assert _named_docstrings_of is platform_tests._named_docstrings_of
    assert _doc_of is platform_tests._doc_of
    assert _flat is platform_tests._flat


def test_the_repository_no_network_wording_gate_fires_on_a_planted_overclaim() -> None:
    """The non-vacuity leg for the gate above, mandatory: without it, a helper that reported
    nothing whatever would read exactly like a clean result.

    Both reporting functions are driven over throwaway objects while the same functions are run
    over the real docstrings on the same call and report nothing -- one function, two inputs,
    opposite answers. No committed docstring is edited.

    Every planted sentence is joined from fragments at call time, so this file's own source never
    carries the overclaiming wording contiguously: this file is on
    `tests/test_demo1a_phase_governance.py`'s scanned surface and on the repository-wide credential
    sweep's, and a contiguous copy here would be an overclaim living in the tree rather than a
    fixture.
    """
    honest = (("demo1a_repository_evidence_provider", _doc_of(provider)),)
    assert _unattributed_conclusions(honest) == []

    planted_overclaim = "This proof " + "alone establishes that " + _JOINT_CONCLUSION + "."
    assert _JOINT_CONCLUSION in _flat(planted_overclaim)
    assert _unattributed_conclusions((("planted", planted_overclaim),)) == ["planted"]

    # The same sentence with a joint attribution restored is not reported: the rule asks for the
    # attribution, and is not simply refusing every docstring that states the conclusion.
    attributed = planted_overclaim + " Properly: the claim is joint, carried by the three."
    assert _unattributed_conclusions((("attributed", attributed),)) == []

    def planted_control() -> None:
        """Proves no network-capable module is reachable through this module's own imports."""

    assert _missing_gap_phrases(((planted_control, _SANCTIONED_READER_GAP_PHRASES),)) == [
        f"planted_control::{phrase}" for phrase in _SANCTIONED_READER_GAP_PHRASES
    ]
    sanctioned_control = (
        test_the_repository_provider_reaches_subprocess_only_through_the_four_verb_reader
    )
    assert _missing_gap_phrases(((sanctioned_control, _SANCTIONED_READER_GAP_PHRASES),)) == []
