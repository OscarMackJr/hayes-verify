"""RECON-03's adoption gate: the set is empty, and every form of provenance is checked (D20-09).

Phase 20 adopts nothing from `origin/main`. It builds the gate that Phases 22 and later must pass
through, and it proves the gate works by driving every refusal code with a planted adoption under
`tmp_path` -- never by writing a file into this repository.

**Why a planted fixture rather than a real adoption.** D20-09 says Phase 20 copies nothing. A test
that proved the check works by adopting something would violate the very decision the check exists
to enforce. Every planted workspace below lives under `tmp_path`; `repository_root` still points at
this repository, because the source blobs must be recomputed from real committed objects, but
`workspace_root` is the throwaway tree. Nothing under `src/`, `tests/`, `schemas/` or
`tests/fixtures/` is created, moved or deleted by this file (T-1-11).

**`git hash-object` is invoked here, and only here.** D20-18 records the developer's ruling that
`git_blob_id` -- a subprocess-free SHA-1 over git's own `blob <len>\\0` framing -- is permitted in
shipped code over `demo1a_`-namespace files, because it adds no git verb and serves RECON-03's
adoption gate rather than D20-17's presence class. `demo1a_git_reader`'s allowlist stays pinned `==`
its four verbs and no shipped module invokes `hash-object`.
`test_the_git_blob_id_function_agrees_with_git_hash_object` is the pin the ruling names, and it may
shell out to git because it is test code -- the same latitude D20-17 already grants.

Reproduction (never a bare interpreter, T-1-28: a sibling worktree shadows `hayes_verify`):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_adoption_manifest.py
"""

from __future__ import annotations

import copy
import json
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
from jsonschema import Draft202012Validator
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers

from hayes_verify import demo1a_adoption_manifest as m
from hayes_verify import demo1a_reconciliation as recon
from hayes_verify.demo1a_git_reader import walk_blobs

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"

# The origin path every planted adoption below adopts. Pre-registered by the planner on
# 2026-09-15 and re-confirmed by the orchestrator from the origin blob's own import closure: it
# carries neither a first-party nor a `subprocess` import, so it is the one origin `.py` path a
# `reuse` or `adapt` judgement is not mechanically refused for (D20-04). Nothing here judges it.
ADOPTABLE_SOURCE_PATH: Final[str] = "src/hayes_verify/evaluator_registry.py"

# An origin JSON path used for the byte-copy leg. Measured: 1010 bytes, zero CR, so converting it
# to CRLF and normalising back reproduces the committed blob exactly.
ORIGIN_SCHEMA_PATH: Final[str] = "schemas/assessment_plan.schema.json"

# The planted destinations. Both are `demo1a_` paths, as D20-11 requires, and neither exists in
# this repository -- they are created under `tmp_path` and nowhere else.
CODE_DESTINATION: Final[str] = "src/hayes_verify/demo1a_evaluator_registry.py"
TEST_DESTINATION: Final[str] = "tests/test_demo1a_evaluator_registry.py"
ADOPTION_TEST_NAME: Final[str] = "test_the_adopted_registry_loads"
ADOPTION_TEST: Final[str] = f"{TEST_DESTINATION}::{ADOPTION_TEST_NAME}"

# A 40-hex object name that is not the source blob: structurally valid, so only the recomputation
# against committed objects can reject it.
WRONG_BLOB: Final[str] = "0" * 40

# A `demo1a_` path this plan creates, so it is guaranteed absent at the origin commit.
PATH_ABSENT_AT_ORIGIN: Final[str] = "src/hayes_verify/demo1a_adoption_manifest.py"

# Destinations the schema's `destination_path` pattern must reject (D20-11): two origin population
# paths that would collide with a protected untracked twin, and one origin test path.
COLLIDING_DESTINATIONS: Final[tuple[str, ...]] = (
    "src/hayes_verify/onboarding_applicability.py",
    "src/hayes_verify/evaluator_registry.py",
    "tests/test_onboarding_plan.py",
)

# The three final states that must NOT admit an adoption, plus the absent case (D20-05).
NON_REUSABLE_FINAL_STATES: Final[tuple[str | None, ...]] = (
    "reference-only",
    "not-relevant",
    "blocked-pending-authority",
    None,
)


# ---------------------------------------------------------------------------------------------
# Module-scoped fixtures: the real record's origin blob ids and final states (one build, once)
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def fresh_record() -> dict:
    """One build for the whole module. `build_record` walks two commits and the read-only proof,
    so rebuilding it per test would dominate this file's runtime."""
    return recon.build_record(repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def origin_blob_ids(fresh_record) -> frozenset:
    """Every origin blob id in the 289-path population -- the set an unregistered byte copy is
    matched against."""
    return frozenset(row["origin_blob"] for row in fresh_record["rows"])


@pytest.fixture(scope="module")
def population_paths(fresh_record) -> frozenset:
    """Every population path -- the set the widened scan exempts from being hashed or read for
    classification (D20-08, D20-18). Built the same way `build_adoption_gate` builds it, so a
    test's exemption set can never describe a different population than the real one."""
    return frozenset(row["path"] for row in fresh_record["rows"])


@pytest.fixture(scope="module")
def real_final_states(fresh_record) -> dict:
    """Each population path's derived final state, or None where the row is unjudged."""
    return {
        row["path"]: (None if row["outcome"] is None else row["outcome"]["final_state"])
        for row in fresh_record["rows"]
    }


@pytest.fixture(scope="module")
def origin_blobs() -> dict:
    """The origin commit's blob map, walked once. Used to recompute a planted entry's correct
    source blob at test time rather than hard-coding one into this file."""
    return walk_blobs(ORIGIN_MAIN_COMMIT, repository_root=REPO_ROOT)


@pytest.fixture(scope="module")
def committed_manifest() -> dict:
    return json.loads(m.MANIFEST_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------------------------
# Planting helpers. Everything they create lives under `tmp_path`.
# ---------------------------------------------------------------------------------------------


def _entry(
    *,
    source_path: str = ADOPTABLE_SOURCE_PATH,
    source_blob: str = WRONG_BLOB,
    destination_path: str = CODE_DESTINATION,
    destination_kind: str = "code",
    adoption_test: str = ADOPTION_TEST,
    final_state: str = "adapt",
) -> dict:
    return {
        "source_commit": ORIGIN_MAIN_COMMIT,
        "source_path": source_path,
        "source_blob": source_blob,
        "destination_path": destination_path,
        "destination_kind": destination_kind,
        "deviations": ["Imports rewritten for the demo1a namespace."],
        "adoption_test": adoption_test,
        "reconciliation_final_state": final_state,
    }


def _manifest(entries: list[dict]) -> dict:
    return {
        "schema_version": "1.0.0",
        "source_commit": ORIGIN_MAIN_COMMIT,
        "entries": entries,
    }


def _write(root: Path, relative: str, text: str) -> Path:
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def _plant_code_destination(root: Path, entry: dict | None, *, header: bool = True) -> None:
    """The adopted code file, carrying the header its entry implies unless asked not to."""
    lines = []
    if header and entry is not None:
        lines.append(m.format_adoption_header(entry))
    lines.append('"""A planted adoption, created under tmp_path only."""')
    lines.append("REGISTRY = {}")
    _write(root, CODE_DESTINATION, "\n".join(lines) + "\n")


def _plant_adoption_test(root: Path, *, name: str = ADOPTION_TEST_NAME) -> None:
    _write(root, TEST_DESTINATION, f"def {name}() -> None:\n    assert True\n")


def _plant(
    tmp_path: Path,
    *,
    source_blob: str = WRONG_BLOB,
    final_state: str | None = "adapt",
    header: bool = True,
    header_entry: dict | None = None,
    entries: list[dict] | None = None,
) -> tuple[dict, dict]:
    """Build a throwaway workspace holding one adopted code file and its test, and return the
    manifest and the final-state map that drive the check."""
    entry = _entry(source_blob=source_blob)
    manifest = _manifest(entries if entries is not None else [entry])
    _plant_code_destination(tmp_path, header_entry if header_entry is not None else entry,
                            header=header)
    _plant_adoption_test(tmp_path)
    states = {} if final_state is None else {ADOPTABLE_SOURCE_PATH: final_state}
    return manifest, states


def _check(
    tmp_path: Path,
    manifest: dict,
    states: dict,
    origin_ids: frozenset,
    population_paths: frozenset,
) -> list[str]:
    return m.check_adoption_provenance(
        repository_root=REPO_ROOT,
        workspace_root=tmp_path,
        manifest=manifest,
        origin_blob_ids=origin_ids,
        final_states=states,
        normalise=recon.normalise_line_endings,
        population_paths=population_paths,
    )


def _codes(problems: list[str]) -> list[str]:
    return [problem.split(":", 1)[0] for problem in problems]


# ---------------------------------------------------------------------------------------------
# D20-09: the adoption set is empty, and a named test fails the moment it is not
# ---------------------------------------------------------------------------------------------


def test_the_adoption_set_is_empty_and_stays_empty(
    committed_manifest, origin_blob_ids, population_paths, real_final_states
) -> None:
    """Measured this session: `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` holds zero entries, and
    the provenance check over this repository reports no problem. Phase 20 classifies
    `origin/main` and builds RECON-03's gate; it copies nothing (D20-09). Adoption belongs to
    Phase 22 and later, after Phase 21 freezes the contracts.

    This test fails the moment an entry appears, an adoption header appears on a `demo1a_` file,
    or a `demo1a_` file's normalised bytes equal an origin population blob -- without this
    docstring having been rewritten to record what was adopted and under what authority.
    """
    assert committed_manifest["entries"] == [], committed_manifest["entries"]
    assert committed_manifest["source_commit"] == ORIGIN_MAIN_COMMIT

    problems = m.check_adoption_provenance(
        repository_root=REPO_ROOT,
        workspace_root=REPO_ROOT,
        manifest=committed_manifest,
        origin_blob_ids=origin_blob_ids,
        final_states=real_final_states,
        normalise=recon.normalise_line_endings,
        population_paths=population_paths,
    )
    assert problems == [], problems

    # The scan surface is non-empty, so the clean result above is not a vacuous pass over nothing.
    scanned = [
        path
        for glob in m.ADOPTION_SCAN_GLOBS + m.ADOPTION_COLLISION_SCAN_GLOBS
        for path in REPO_ROOT.glob(glob)
        if path.is_file()
    ]
    assert scanned, "the adoption scan globs matched no file -- this check would pass vacuously"


def test_the_committed_manifest_validates_against_its_schema(committed_manifest) -> None:
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors = sorted(
        Draft202012Validator(schema).iter_errors(committed_manifest),
        key=lambda error: list(error.path),
    )
    assert not errors, [f"{error.json_path}: {error.message}" for error in errors[:3]]
    assert m.load_manifest(m.MANIFEST_PATH) == committed_manifest


# ---------------------------------------------------------------------------------------------
# T-20-36: the source blob is recomputed from committed objects
# ---------------------------------------------------------------------------------------------


def test_a_planted_adoption_with_a_wrong_blob_is_refused(
    tmp_path, origin_blob_ids, population_paths
) -> None:
    """The RED control this gate's whole claim rests on, recorded verbatim in
    `20-RED-OBSERVATIONS.md`. Exactly one problem: the header agrees with its entry, the
    destination exists, the named test is defined and the source is classified `adapt`, so
    nothing else can fire."""
    manifest, states = _plant(tmp_path)
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert len(problems) == 1, problems
    assert problems[0].startswith("SOURCE_BLOB_MISMATCH"), problems[0]
    assert ADOPTABLE_SOURCE_PATH in problems[0]


def test_a_planted_adoption_with_the_correct_blob_passes(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """The non-vacuity leg. Without it, every refusal above could be the check refusing every
    adoption rather than refusing a mismatched one. The correct blob is recomputed at test time
    through `walk_blobs`, never hard-coded here."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    assert correct != WRONG_BLOB
    manifest, states = _plant(tmp_path, source_blob=correct)
    assert _check(tmp_path, manifest, states, origin_blob_ids, population_paths) == []


# ---------------------------------------------------------------------------------------------
# T-20-41: only a row classified `reuse` or `adapt` may be adopted (D20-05)
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("final_state", NON_REUSABLE_FINAL_STATES)
def test_an_adoption_of_a_source_not_classified_reusable_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs, final_state: str | None
) -> None:
    """D20-05 says Phase 22's adoption scope is read from the precedence predicate. A
    `blocked-pending-authority` row is included deliberately: it is exactly the row whose
    technical state might have been favourable and whose authority override outranks it. An
    unjudged row (final state absent) is refused too -- no classification is not a permissive
    classification."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    manifest, states = _plant(tmp_path, source_blob=correct, final_state=final_state)
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert _codes(problems) == ["SOURCE_NOT_CLASSIFIED_REUSABLE"], problems
    assert ADOPTABLE_SOURCE_PATH in problems[0]


# ---------------------------------------------------------------------------------------------
# T-20-37: the header, the manifest and the on-disk file set must all agree (D20-12)
# ---------------------------------------------------------------------------------------------


def test_an_unregistered_adoption_header_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """A `demo1a_` code file claiming origin provenance that the manifest does not know about.
    The manifest is empty, so the file's header is the only thing that can be reported."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    _plant_code_destination(tmp_path, _entry(source_blob=correct))
    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert _codes(problems) == ["UNREGISTERED_ADOPTION_HEADER"], problems
    assert CODE_DESTINATION in problems[0]


def test_a_header_that_disagrees_with_its_entry_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """The entry is correct in every respect; only the header's `source_blob` differs. So the
    single problem reported is the disagreement itself, not a blob mismatch against git."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    manifest, states = _plant(
        tmp_path,
        source_blob=correct,
        header_entry=_entry(source_blob=WRONG_BLOB),
    )
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert _codes(problems) == ["HEADER_DISAGREES_WITH_ENTRY"], problems
    assert CODE_DESTINATION in problems[0]


def test_a_code_adoption_without_a_header_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """A `code` destination carries a header; a `json` destination cannot, and is manifest-only.
    This is the code half of that discretion decision."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    manifest, states = _plant(tmp_path, source_blob=correct, header=False)
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert _codes(problems) == ["HEADER_MISSING"], problems
    assert CODE_DESTINATION in problems[0]


# ---------------------------------------------------------------------------------------------
# T-20-38: a silent byte copy of an origin JSON or schema, with no entry at all
# ---------------------------------------------------------------------------------------------


def test_an_unregistered_byte_copy_of_an_origin_blob_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """The adjacency RECON-03 would otherwise miss: a JSON or schema file carries no header, so
    only its bytes can give it away. Written with CRLF endings, as `core.autocrlf=true` would
    produce here, and caught anyway because the scan normalises before hashing (D20-17's rule
    applied to a different question)."""
    from hayes_verify.demo1a_git_reader import read_blob_bytes

    origin_bytes = read_blob_bytes(
        origin_blobs[ORIGIN_SCHEMA_PATH][1], repository_root=REPO_ROOT
    )
    assert b"\r\n" not in origin_bytes, "the chosen origin blob must be LF-only for this test"
    copied = tmp_path / "schemas" / "demo1a_copy.schema.json"
    copied.parent.mkdir(parents=True, exist_ok=True)
    copied.write_bytes(origin_bytes.replace(b"\n", b"\r\n"))

    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert _codes(problems) == ["UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB"], problems
    assert "schemas/demo1a_copy.schema.json" in problems[0]

    # Non-vacuity: a `demo1a_` file whose bytes are NOT an origin blob is not reported.
    copied.write_bytes(b"{}\n")
    assert _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths) == []


# ---------------------------------------------------------------------------------------------
# T-20-38 gap closure (D20-19, ruled `widen` 2026-09-16): the byte-copy and header scan widens
# from the four `demo1a_` namespaces to `src/hayes_verify/*.py`, `tests/test_*.py` and
# `schemas/*.json`, and exempts every population path so no untracked origin twin is ever hashed
# (D20-08, D20-18).
# ---------------------------------------------------------------------------------------------

WIDER_COPY_DESTINATIONS: Final[tuple[str, ...]] = (
    "src/hayes_verify/onboarding_applicability_copy.py",
    "tests/test_an_adopted_copy.py",
    "schemas/an_adopted_copy.json",
)

# A real population path outside the `demo1a_` namespace that also carries a protected untracked
# Wave 2D twin on disk in this repository -- one of the 14 the wider globs newly reach, 7 of which
# have such a twin (measured 2026-09-16, `20-12-PLAN.md`).
POPULATION_PATH_WITH_TWIN: Final[str] = "src/hayes_verify/evaluator_registry.py"


def _origin_schema_bytes(origin_blobs: dict) -> bytes:
    """LF-only bytes of a real origin population blob, read through the git reader -- never from
    disk. Reused across the wider-pass tests below."""
    from hayes_verify.demo1a_git_reader import read_blob_bytes

    origin_bytes = read_blob_bytes(
        origin_blobs[ORIGIN_SCHEMA_PATH][1], repository_root=REPO_ROOT
    )
    assert b"\r\n" not in origin_bytes, "the chosen origin blob must be LF-only for this test"
    return origin_bytes


@pytest.mark.parametrize("destination", WIDER_COPY_DESTINATIONS)
def test_an_unregistered_byte_copy_outside_the_demo1a_namespace_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs, destination: str
) -> None:
    """T-20-38, widened (D20-19): an unregistered byte copy of an origin population blob is
    reported at a non-`demo1a_` `src/hayes_verify/*.py`, `tests/test_*.py` or `schemas/*.json`
    path -- not only inside the four namespaces D20-11 reserves, which is all today's scan
    reaches."""
    copied = tmp_path / destination
    copied.parent.mkdir(parents=True, exist_ok=True)
    copied.write_bytes(_origin_schema_bytes(origin_blobs))

    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert len(problems) == 1, problems
    assert problems[0].startswith("UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB: "), problems[0]
    assert destination in problems[0]


def test_a_byte_copy_at_a_path_outside_both_glob_sets_is_not_reported(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """The boundary leg: the widened surface is the declared one, not "everything". A copy at a
    `docs/` path -- outside both `ADOPTION_SCAN_GLOBS` and `ADOPTION_COLLISION_SCAN_GLOBS` -- is
    T-20-115's registered `accept` residual, not a defect this test is meant to catch."""
    copied = tmp_path / "docs" / "an_adopted_copy.json"
    copied.parent.mkdir(parents=True, exist_ok=True)
    copied.write_bytes(_origin_schema_bytes(origin_blobs))

    assert _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths) == []


def test_the_byte_copy_scan_never_reaches_a_population_path(
    tmp_path, origin_blob_ids, population_paths, origin_blobs, monkeypatch
) -> None:
    """The enforcing check for D20-08 and for the developer's own D20-18 condition that
    `git_blob_id` "never touches an untracked origin twin" -- upgraded here from a property of
    glob scope into a named test. Plants the bytes at a population path that also matches the
    wider globs and carries a protected untracked Wave 2D twin on disk in this repository, and
    proves the exemption is the reason nothing is reported -- not a coincidence of the surface --
    by recording every `git_blob_id` call and asserting the planted file's byte length never
    appears among them. Removing the exemption must fail this test."""
    from hayes_verify.demo1a_git_reader import read_blob_bytes

    origin_bytes = read_blob_bytes(
        origin_blobs[POPULATION_PATH_WITH_TWIN][1], repository_root=REPO_ROOT
    )
    copied = tmp_path / POPULATION_PATH_WITH_TWIN
    copied.parent.mkdir(parents=True, exist_ok=True)
    copied.write_bytes(origin_bytes)

    recorded_lengths: list[int] = []
    original_git_blob_id = m.git_blob_id

    def _recording_git_blob_id(data: bytes) -> str:
        recorded_lengths.append(len(data))
        return original_git_blob_id(data)

    monkeypatch.setattr(m, "git_blob_id", _recording_git_blob_id)

    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert problems == [], problems
    assert len(origin_bytes) not in recorded_lengths, recorded_lengths


def test_an_unregistered_adoption_header_outside_the_demo1a_namespace_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """The header leg of the wider pass: a code file carrying a provenance header, at a
    non-`demo1a_` `tests/test_*.py` path, that no manifest entry knows about."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    destination = "tests/test_an_adopted_copy.py"
    entry = _entry(source_blob=correct, destination_path=destination)
    lines = [
        m.format_adoption_header(entry),
        "def test_placeholder() -> None:",
        "    assert True",
    ]
    target = tmp_path / destination
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert _codes(problems) == ["UNREGISTERED_ADOPTION_HEADER"], problems
    assert destination in problems[0]


def test_the_two_scan_surfaces_are_the_declared_glob_tuples() -> None:
    """T-20-110: the scan surface must not silently narrow back or widen into an unclaimed
    surface. Pinned `==` rather than by containment."""
    assert m.ADOPTION_SCAN_GLOBS == (
        "src/hayes_verify/demo1a_*.py",
        "tests/test_demo1a_*.py",
        "schemas/demo1a_*.schema.json",
        "tests/fixtures/demo1a/**/*",
    )
    assert m.ADOPTION_COLLISION_SCAN_GLOBS == (
        "src/hayes_verify/*.py",
        "tests/test_*.py",
        "schemas/*.json",
    )


def test_a_file_reached_by_both_glob_sets_is_reported_once(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """A file matching both `ADOPTION_SCAN_GLOBS` and `ADOPTION_COLLISION_SCAN_GLOBS` (any
    `demo1a_`-prefixed `.py` file under `src/hayes_verify/`) is reported once, not twice."""
    destination = "src/hayes_verify/demo1a_a_copy.py"
    copied = tmp_path / destination
    copied.parent.mkdir(parents=True, exist_ok=True)
    copied.write_bytes(_origin_schema_bytes(origin_blobs))

    problems = _check(tmp_path, _manifest([]), {}, origin_blob_ids, population_paths)
    assert len(problems) == 1, problems
    assert destination in problems[0]


# ---------------------------------------------------------------------------------------------
# T-20-40 / T-20-39: every adoption names its own test, at its own destination
# ---------------------------------------------------------------------------------------------


def test_an_adoption_whose_named_test_is_not_defined_is_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """RECON-03 requires each adopted artifact to have its own test. A named test that does not
    exist is the failure mode a string field invites, so the check resolves it with `ast`."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    manifest, states = _plant(tmp_path, source_blob=correct)
    _plant_adoption_test(tmp_path, name="test_something_else_entirely")
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert _codes(problems) == ["ADOPTION_TEST_NOT_DEFINED"], problems
    assert ADOPTION_TEST_NAME in problems[0]


def test_a_source_path_absent_at_the_origin_commit_is_refused(
    tmp_path, origin_blob_ids, population_paths
) -> None:
    """A path that is not in the origin tree at all. The entry is otherwise well formed, so only
    the recomputation against committed objects can report it."""
    entry = _entry(source_path=PATH_ABSENT_AT_ORIGIN)
    manifest = _manifest([entry])
    _plant_code_destination(tmp_path, entry)
    _plant_adoption_test(tmp_path)
    states = {PATH_ABSENT_AT_ORIGIN: "adapt"}
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert _codes(problems) == ["SOURCE_PATH_ABSENT_AT_COMMIT"], problems
    assert PATH_ABSENT_AT_ORIGIN in problems[0]


def test_two_entries_with_one_destination_are_refused(
    tmp_path, origin_blob_ids, population_paths, origin_blobs
) -> None:
    """Two adoptions landing at one path: the second silently overwrites the first, and both
    entries then describe a file only one of them produced."""
    correct = origin_blobs[ADOPTABLE_SOURCE_PATH][1]
    first = _entry(source_blob=correct)
    second = _entry(source_blob=correct, source_path=ORIGIN_SCHEMA_PATH)
    manifest = _manifest([first, second])
    _plant_code_destination(tmp_path, first)
    _plant_adoption_test(tmp_path)
    states = {ADOPTABLE_SOURCE_PATH: "adapt", ORIGIN_SCHEMA_PATH: "adapt"}
    problems = _check(tmp_path, manifest, states, origin_blob_ids, population_paths)
    assert "DUPLICATE_DESTINATION" in _codes(problems), problems
    assert any(CODE_DESTINATION in problem for problem in problems)


# ---------------------------------------------------------------------------------------------
# T-20-39: the schema confines every destination to the `demo1a_` namespace (D20-11)
# ---------------------------------------------------------------------------------------------


def _schema_errors(manifest: dict) -> list[str]:
    schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    return [
        f"{error.json_path}: {error.message}"
        for error in Draft202012Validator(schema).iter_errors(manifest)
    ]


@pytest.mark.parametrize("destination", COLLIDING_DESTINATIONS)
def test_a_destination_outside_the_demo1a_namespace_is_rejected_by_the_schema(
    destination: str,
) -> None:
    """D20-11: an adoption lands at a new `demo1a_` path so it can never collide with one of the
    48 untracked Wave 2D twins or the 19 tracked different-content paths."""
    assert _schema_errors(_manifest([_entry(destination_path=destination)])), destination

    # Non-vacuity, three ways: the namespace pattern accepts every destination kind D20-11 names,
    # so the rejections above are the pattern discriminating rather than refusing everything.
    for allowed, kind in (
        (CODE_DESTINATION, "code"),
        ("schemas/demo1a_thing.schema.json", "json"),
        ("tests/fixtures/demo1a/sample.json", "json"),
    ):
        entry = _entry(destination_path=allowed, destination_kind=kind)
        assert _schema_errors(_manifest([entry])) == [], allowed


def test_the_schema_rejects_a_malformed_entry() -> None:
    """The remaining structural rules, each with the mutation that must fire it: a missing
    adoption test, an adoption test that is not a `demo1a_` test function, a source commit that is
    not the pinned origin SHA, a `code` kind at a non-`.py` destination, and an unknown key."""
    base = _entry(source_blob=WRONG_BLOB)

    without_test = copy.deepcopy(base)
    del without_test["adoption_test"]
    assert _schema_errors(_manifest([without_test]))

    stray_test = copy.deepcopy(base)
    stray_test["adoption_test"] = "tests/test_onboarding_plan.py::test_x"
    assert _schema_errors(_manifest([stray_test]))

    other_commit = copy.deepcopy(base)
    other_commit["source_commit"] = WRONG_BLOB
    assert _schema_errors(_manifest([other_commit]))

    wrong_kind = copy.deepcopy(base)
    wrong_kind["destination_path"] = "schemas/demo1a_thing.schema.json"
    assert _schema_errors(_manifest([wrong_kind])), "code kind must require a .py destination"

    unknown = copy.deepcopy(base)
    unknown["surprise"] = 1
    assert "surprise" in " | ".join(_schema_errors(_manifest([unknown])))

    root_unknown = _manifest([])
    root_unknown["surprise"] = 1
    assert "surprise" in " | ".join(_schema_errors(root_unknown))


def test_a_schema_invalid_manifest_is_refused_by_the_check(
    tmp_path, origin_blob_ids, population_paths
) -> None:
    """The check validates before it resolves anything, so a malformed manifest produces one
    schema problem rather than a cascade of downstream ones."""
    manifest = _manifest([_entry(destination_path=COLLIDING_DESTINATIONS[0])])
    problems = _check(tmp_path, manifest, {}, origin_blob_ids, population_paths)
    assert _codes(problems) == ["MANIFEST_SCHEMA_INVALID"], problems


# ---------------------------------------------------------------------------------------------
# D20-18: the blob-id function agrees with git's own, and is not a git verb
# ---------------------------------------------------------------------------------------------


def test_the_git_blob_id_function_agrees_with_git_hash_object(tmp_path) -> None:
    """The pin D20-18 names. `git hash-object` is run here, from test code, against files under
    `tmp_path` -- never through a shipped module, and never against this repository's own tree.

    `--no-filters` is what makes the comparison meaningful under `core.autocrlf=true`: without
    it git would apply the CRLF filter and hash something other than the bytes on disk, while
    `git_blob_id` hashes exactly the bytes it is handed.
    """
    # The multi-byte payload's non-ASCII characters are built with `chr()`, never written as
    # source literals: `tests/test_lint_line_length_regression.py` pins every swept `.py` file as
    # tab-free and single-width, and a literal wide character here would make this file itself an
    # offender in that sweep. Same reason that file builds its own fullwidth control with `chr()`.
    wide_character = chr(0x4E2D)
    accented_character = chr(0xE9)
    payloads = (
        b"",
        b"alpha\n",
        b"alpha\r\nbeta\r\n",
        b"\x00\x01\x02binary\xff",
        (f"unicode {accented_character}{wide_character}\n" * 40).encode("utf-8"),
    )
    for index, payload in enumerate(payloads):
        target = tmp_path / f"payload_{index}.bin"
        target.write_bytes(payload)
        expected = subprocess.run(
            ["git", "--no-optional-locks", "hash-object", "--no-filters", "--", str(target)],
            capture_output=True,
            check=True,
        ).stdout.decode("utf-8").strip()
        assert m.git_blob_id(payload) == expected, payload[:20]

    # The empty blob's well-known object id, written out so a wholesale reimplementation that
    # happened to agree with a broken `hash-object` invocation would still be caught.
    assert m.git_blob_id(b"") == "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"


def test_the_header_round_trips_and_is_read_from_the_first_lines_only() -> None:
    """`format_adoption_header` and `parse_adoption_header` are a cross-phase contract: Phase 22
    writes headers this phase's parser must read. The five-line window is deliberate -- a header
    is a header only at the top of a file, so a constant or a docstring mentioning the prefix
    further down is not mistaken for a provenance claim."""
    entry = _entry(source_blob=WRONG_BLOB)
    header = m.format_adoption_header(entry)
    assert header.startswith(m.ADOPTION_HEADER_PREFIX)
    assert "\n" not in header

    parsed = m.parse_adoption_header(header + "\nrest of the file\n")
    assert parsed == {
        "manifest": m.MANIFEST_RELATIVE_PATH,
        "source_commit": ORIGIN_MAIN_COMMIT,
        "source_path": ADOPTABLE_SOURCE_PATH,
        "source_blob": WRONG_BLOB,
    }

    assert m.parse_adoption_header("no header here\n") is None
    buried = "\n".join(["filler"] * 5 + [header])
    assert m.parse_adoption_header(buried) is None


# ---------------------------------------------------------------------------------------------
# T-20-48 / T-20-45: the check writes nothing, and reaches subprocess only through the reader
# ---------------------------------------------------------------------------------------------


def test_the_adoption_check_writes_nothing(
    committed_manifest, origin_blob_ids, population_paths, real_final_states
) -> None:
    """T-1-11. Running the gate over this repository must leave the working tree exactly as it
    found it -- the manifest's own bytes included."""

    def _porcelain() -> str:
        return subprocess.run(
            ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "status", "--porcelain"],
            capture_output=True,
            check=True,
        ).stdout.decode("utf-8")

    before_status = _porcelain()
    before_bytes = m.MANIFEST_PATH.read_bytes()

    m.check_adoption_provenance(
        repository_root=REPO_ROOT,
        workspace_root=REPO_ROOT,
        manifest=committed_manifest,
        origin_blob_ids=origin_blob_ids,
        final_states=real_final_states,
        normalise=recon.normalise_line_endings,
        population_paths=population_paths,
    )

    assert _porcelain() == before_status
    assert m.MANIFEST_PATH.read_bytes() == before_bytes


def test_the_adoption_module_reaches_subprocess_only_through_the_git_reader(monkeypatch) -> None:
    sanctioned = frozenset({"hayes_verify.demo1a_git_reader"})
    source = REPO_ROOT / "src" / "hayes_verify" / "demo1a_adoption_manifest.py"
    assert_reach_only_sanctioned_subprocess_readers(
        source, "hayes_verify.demo1a_adoption_manifest", monkeypatch, sanctioned=sanctioned
    )


def test_the_adoption_reach_check_fires_on_a_network_violator(monkeypatch) -> None:
    """The non-vacuity leg: the proof above must be capable of failing."""
    fixture = purity.FIXTURES / "violator_toplevel_network.py"
    with pytest.raises(AssertionError, match="network imports present"):
        assert_reach_only_sanctioned_subprocess_readers(
            fixture,
            "fixtures.violator_toplevel_network",
            monkeypatch,
            sanctioned=frozenset({"hayes_verify.demo1a_git_reader"}),
        )


def test_the_adoption_module_does_not_import_the_reconciliation_module() -> None:
    """The dependency runs one way only: `demo1a_reconciliation` calls into this module, never
    the reverse. A cycle here would make the adoption gate depend on the record whose own
    contents the gate is meant to constrain."""
    import ast as ast_module

    source = REPO_ROOT / "src" / "hayes_verify" / "demo1a_adoption_manifest.py"
    tree = ast_module.parse(source.read_text(encoding="utf-8"))
    imported: set[str] = set()
    for node in ast_module.walk(tree):
        if isinstance(node, ast_module.Import):
            imported.update(alias.name for alias in node.names)
        elif isinstance(node, ast_module.ImportFrom) and node.module:
            imported.add(node.module)
    assert "hayes_verify.demo1a_reconciliation" not in imported, sorted(imported)
    assert not any(name.endswith("demo1a_reconciliation") for name in imported), sorted(imported)

    # Non-vacuity: the extractor does see this module's real first-party import.
    assert "hayes_verify.demo1a_git_reader" in imported, sorted(imported)


def test_every_named_enforcing_test_is_defined_in_this_file() -> None:
    """`ADOPTION_ENFORCING_TESTS` is cited in the reconciliation record's `adoption_gate` block,
    so a renamed or deleted test here must not be able to leave a dangling citation behind."""
    import ast as ast_module

    own = Path(__file__).resolve()
    tree = ast_module.parse(own.read_text(encoding="utf-8"))
    defined = {
        node.name for node in tree.body if isinstance(node, ast_module.FunctionDef)
    }
    assert m.ADOPTION_ENFORCING_TESTS, "the enforcing-test tuple is empty"
    for citation in m.ADOPTION_ENFORCING_TESTS:
        file_part, separator, name = citation.partition("::")
        assert separator, citation
        assert file_part == own.relative_to(REPO_ROOT).as_posix(), citation
        assert name in defined, citation
