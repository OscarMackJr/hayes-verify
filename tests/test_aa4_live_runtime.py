"""Behavioural fixture suite for `aa4_live_runtime.build_ctrl039_runtime_binding`.

Proves every governed-stop path RUNTIME-01 through RUNTIME-06 must take, plus D2-03 (scoped
worktree-drift detection) and D-11 (could-not-verify outranks verified-and-failed). Every
asserted record is validated against `schemas/aa4_governed_result.schema.json` before any field
assertion -- `_build`, below, validates before returning, so this is true by construction rather
than by remembering.

Every provider in this file is a module-local closure returning a plain dict literal, and no
mocking library is used. **The one exception** is `test_frozen_binding_matches_target_tuple`,
which injects the real `hayes_verify.aa4_git_object_provider.GitObjectSnapshotProvider` to read
this repository's own committed blob through local, read-only git plumbing -- no network call, no
`gh` CLI, no GitHub App use, and no access to any repository other than this one.

Per D2-04, that same test is the phase's single permitted occurrence of the literal target tuple
and reviewer identity of record -- see that test's own docstring for the values themselves. Every
other test builds its inputs from `_fixture_snapshot(**overrides)`, whose defaults carry
obviously-synthetic values -- this is what makes "round-trip" checkable: a mechanism test proves
the runtime reports whatever the provider handed it, not one particular value. Plan 02-05's
`test_target_literals_confined_to_the_artifact_and_the_single_pinning_test` reads this file
with `ast` and enforces the boundary as a permanent gate.
"""

import inspect
import json
import re
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify.aa4_git_object_provider import GitObjectSnapshotProvider
from hayes_verify.aa4_live_runtime import (
    ALL_REASON_CODES,
    CHECK_NAMES,
    PRIMARY_REASON_PRECEDENCE,
    RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD,
    RUNTIME_BINDING_ARTIFACT_UNPARSABLE,
    RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
    RUNTIME_EVIDENCE_REQUEST_MALFORMED,
    RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
    RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED,
    RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
    RUNTIME_GIT_OBJECT_RESULT_MALFORMED,
    RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED,
    RUNTIME_OPERATOR_IDENTITY_MALFORMED,
    RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE,
    RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
    RUNTIME_PROVENANCE_MALFORMED,
    RUNTIME_SUPPLIED_REVISION_MALFORMED,
    RUNTIME_TARGET_REVISION_MISMATCH,
    TARGET_TUPLE_FIELDS,
    EvidenceRequest,
    FrozenTargetBinding,
    LiveEnvironmentSource,
    _is_well_formed_registry_identity,
    _is_well_formed_repository_identity,
    _is_well_formed_reviewer_identity,
    _is_well_formed_revision,
    _is_well_formed_scope,
    build_ctrl039_runtime_binding,
    build_evidence_request,
    build_live_environment_source,
    describe_frozen_target_binding,
    describe_live_environment_source,
    reconstruct_frozen_target_binding,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "aa4_governed_result.schema.json"


def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8-sig"))
    return Draft202012Validator(schema)


def _fixture_target(**overrides) -> dict:
    base = {
        "repository_registry_identity": "REPO-999",
        "repository_identity": "example-org/example-repo",
        "immutable_repository_revision": "a" * 40,
        "scope": "FIXTURE_SCOPE",
    }
    base.update(overrides)
    return base


def _fixture_snapshot(**overrides) -> dict:
    base = {
        "artifact_path": "schemas/aa4_ctrl039_target_binding.json",
        "artifact_source_ref": "HEAD",
        "head_revision": "b" * 40,
        "committed_blob_present": True,
        "committed_blob_parsed": {
            "artifact_id": "FIXTURE-ARTIFACT-1.0.0",
            "schema_version": "1.0.0",
            "target": _fixture_target(),
            "reviewer_identity": "fixture-reviewer",
        },
        "committed_blob_parse_error": None,
        "worktree_matches_head": True,
    }
    base.update(overrides)
    return base


def _provider(snapshot):
    return lambda: snapshot


def _operator(login):
    return lambda: {"github_login": login}


def _raising_provider(exc):
    def _raise():
        raise exc

    return _raise


def _compliant_provenance(**overrides) -> dict:
    base = {
        "collector": None,
        "collector_version": None,
        "repository_commit_sha": None,
        "collected_at_utc": None,
        "command_or_method": None,
    }
    base.update(overrides)
    return base


def _build(**overrides) -> dict:
    params = {
        "git_object_provider": _provider(_fixture_snapshot()),
        "operator_identity_provider": _operator("fixture-operator"),
        "live_environment_source": build_live_environment_source(),
        "evidence_request": build_evidence_request("GET", "/repos/example-org/example-repo"),
        "supplied_revision": "a" * 40,
        "provenance": _compliant_provenance(),
    }
    params.update(overrides)
    result = build_ctrl039_runtime_binding(**params)
    _validator().validate(result)
    return result


def _codes(result: dict) -> list:
    return [reason["code"] for reason in result["reasons"]]


def _check(result: dict, name: str) -> dict:
    for check in result["checks"]:
        if check["check"] == name:
            return check
    raise AssertionError(f"no check named {name!r} in {result['checks']!r}")


# ---- Task 1: scaffold, compliant control, the single pinning test, drift detection -------------


def test_compliant_inputs_yield_ready_static():
    """The non-vacuity control for every BLOCKED test below: without this, an implementation that
    blocked unconditionally would satisfy them all."""
    result = _build()
    assert result["state"] == "READY_STATIC"
    assert result["primary_reason"] is None
    assert result["reasons"] == []
    assert [check["check"] for check in result["checks"]] == list(CHECK_NAMES)
    assert all(check["verdict"] == "PASS" for check in result["checks"])


def test_reconstruction_reports_whatever_is_committed():
    """The round-trip proof, and the reason the binding-artifact schema is deliberately
    shape-only: reconstruction reports whatever the provider handed it, never a default, never
    the other snapshot's values, and never the tuple of record."""
    target_one = _fixture_target(
        repository_registry_identity="REPO-100",
        repository_identity="alpha-org/alpha-repo",
        immutable_repository_revision="c" * 40,
        scope="ALPHA_SCOPE",
    )
    target_two = _fixture_target(
        repository_registry_identity="REPO-200",
        repository_identity="beta-org/beta-repo",
        immutable_repository_revision="d" * 40,
        scope="BETA_SCOPE",
    )
    snapshot_one = _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE-ONE",
            "schema_version": "1.0.0",
            "target": target_one,
            "reviewer_identity": "reviewer-one",
        }
    )
    snapshot_two = _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE-TWO",
            "schema_version": "1.0.0",
            "target": target_two,
            "reviewer_identity": "reviewer-two",
        }
    )

    binding_one, codes_one, _detail_one = reconstruct_frozen_target_binding(
        _provider(snapshot_one)
    )
    binding_two, codes_two, _detail_two = reconstruct_frozen_target_binding(
        _provider(snapshot_two)
    )

    assert codes_one == []
    assert codes_two == []
    assert binding_one.repository_registry_identity == "REPO-100"
    assert binding_one.repository_identity == "alpha-org/alpha-repo"
    assert binding_one.immutable_repository_revision == "c" * 40
    assert binding_one.scope == "ALPHA_SCOPE"
    assert binding_one.reviewer_identity == "reviewer-one"

    assert binding_two.repository_registry_identity == "REPO-200"
    assert binding_two.repository_identity == "beta-org/beta-repo"
    assert binding_two.immutable_repository_revision == "d" * 40
    assert binding_two.scope == "BETA_SCOPE"
    assert binding_two.reviewer_identity == "reviewer-two"

    # Never each other's values, and never a default.
    assert binding_one.repository_identity != binding_two.repository_identity
    assert binding_one.reviewer_identity != binding_two.reviewer_identity


def test_frozen_binding_matches_target_tuple():
    """THE SINGLE PINNING TEST (D2-04).

    This is the phase's only permitted occurrence of the literal target values. Its removal is
    forbidden. It asserts the binding reconstructed from THIS repository's own committed blob, at
    HEAD, through the real `GitObjectSnapshotProvider` -- no stub -- equals the tuple of record.
    Plan 02-05's `test_target_literals_confined_to_the_artifact_and_the_single_pinning_test`
    enforces, as a permanent AST gate, that no other test in this file names these values.
    """
    provider = GitObjectSnapshotProvider()
    binding, codes, _detail = reconstruct_frozen_target_binding(provider)

    assert codes == []
    assert binding is not None
    assert binding.repository_registry_identity == "REPO-001"
    assert binding.repository_identity == "OscarMackJr/bluto"
    assert binding.immutable_repository_revision == "7d3e12a2f7804041efd2840268f4d3d46f4266f9"
    assert binding.scope == "CONTROLLED_NON_PRODUCTION"
    assert binding.reviewer_identity == "jo2082"
    # The executable statement that the value came from committed Git objects, not the working
    # tree.
    assert binding.binding_source_ref == "HEAD"


def test_artifact_absent_from_head_blocks():
    snapshot = _fixture_snapshot(committed_blob_present=False, committed_blob_parsed=None)
    result = _build(git_object_provider=_provider(snapshot))
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD
    assert _check(result, "tuple_reconstruction")["verdict"] == "FAIL"


def test_artifact_drift_between_head_and_worktree_blocks():
    """D2-03, drift half: `git status --porcelain -- <path>` returns empty output at exit 0 for a
    clean tracked file, for a nonexistent path, and for a gitignored path alike -- measured
    directly against this repository. The provider therefore pairs it with
    `git cat-file -e HEAD:<path>` as a separate existence check, and the runtime reads the two
    results as separate fields (`committed_blob_present` and `worktree_matches_head`).

    This test constructs the drift condition as a stub snapshot dict with `worktree_matches_head`
    set False. It must not, and does not, edit the real artifact on disk -- doing so would leave
    the worktree dirty for every later plan and would be indistinguishable, to plan 02-06's
    preservation attestation, from the tampering this check exists to catch.
    """
    snapshot = _fixture_snapshot(worktree_matches_head=False)
    result = _build(git_object_provider=_provider(snapshot))
    assert result["state"] == "BLOCKED"
    assert RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT in _codes(result)
    # HEAD is the source of record: reconstruction still reports the committed values even when
    # drift is detected.
    binding_detail = result["detail"]["binding"]
    assert binding_detail["reconstructed"] is True
    assert binding_detail["binding_source_ref"] == "HEAD"


def test_unrelated_repository_dirt_is_not_a_stop():
    """D2-03, the other half -- the reason the design is a control rather than laxity. This
    worktree permanently carries seven modified tracked paths and roughly 248 untracked paths of
    unrelated Wave 2D work, so a whole-repository cleanliness gate would be unpassable, and an
    unpassable gate is not a control. Only the binding artifact's own drift matters."""
    snapshot = _fixture_snapshot(worktree_matches_head=True)
    result = _build(git_object_provider=_provider(snapshot))
    assert result["state"] == "READY_STATIC"
    assert RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT not in _codes(result)


def _mutate_parse_error(_snapshot):
    return _fixture_snapshot(
        committed_blob_parsed=None,
        committed_blob_parse_error="JSONDecodeError",
    )


def _mutate_not_a_dict(_snapshot):
    return _fixture_snapshot(committed_blob_parsed="not-a-dict")


def _mutate_no_target(_snapshot):
    return _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE",
            "schema_version": "1.0.0",
            "reviewer_identity": "fixture-reviewer",
        }
    )


def _mutate_target_missing_field(_snapshot):
    target = _fixture_target()
    del target["scope"]
    return _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE",
            "schema_version": "1.0.0",
            "target": target,
            "reviewer_identity": "fixture-reviewer",
        }
    )


def _mutate_empty_revision(_snapshot):
    target = _fixture_target(immutable_repository_revision="")
    return _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE",
            "schema_version": "1.0.0",
            "target": target,
            "reviewer_identity": "fixture-reviewer",
        }
    )


def _mutate_no_reviewer(_snapshot):
    return _fixture_snapshot(
        committed_blob_parsed={
            "artifact_id": "FIXTURE",
            "schema_version": "1.0.0",
            "target": _fixture_target(),
        }
    )


@pytest.mark.parametrize(
    "mutate",
    [
        _mutate_parse_error,
        _mutate_not_a_dict,
        _mutate_no_target,
        _mutate_target_missing_field,
        _mutate_empty_revision,
        _mutate_no_reviewer,
    ],
)
def test_unparsable_artifact_blocks(mutate):
    snapshot = mutate(_fixture_snapshot())
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == [RUNTIME_BINDING_ARTIFACT_UNPARSABLE]
    # Never a partially-filled binding.
    assert binding is None

    result = _build(git_object_provider=_provider(snapshot))
    assert result["state"] == "BLOCKED"
    assert RUNTIME_BINDING_ARTIFACT_UNPARSABLE in _codes(result)


# ---- CR-01 regression: whitespace-only COMMITTED fields ----------------------------------------
#
# The parametrization above covers "" for a committed field, and the supplied-revision suite
# covers "   " -- but no test covered a whitespace-only *committed* field, and that asymmetry is
# exactly how plan 02-04's D-11 fix stopped one line short. `reconstruct_frozen_target_binding`
# kept a bare-truthiness guard, so "   " reconstructed cleanly and every downstream check then
# compared against a value that is not a value.


_WHITESPACE_VALUES = ("   ", "\t", "\n", " \t\n ")


def _committed_blob(target: dict, reviewer_identity: str) -> dict:
    return {
        "artifact_id": "FIXTURE",
        "schema_version": "1.0.0",
        "target": target,
        "reviewer_identity": reviewer_identity,
    }


@pytest.mark.parametrize("field", list(TARGET_TUPLE_FIELDS))
@pytest.mark.parametrize("blank", _WHITESPACE_VALUES)
def test_whitespace_only_committed_target_field_is_unparsable(field, blank):
    """Every committed tuple field, not just the revision: a value that strips to nothing is
    could-not-verify (tier 1), never a reconstructed binding."""
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(
            _fixture_target(**{field: blank}), "fixture-reviewer"
        )
    )
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == [RUNTIME_BINDING_ARTIFACT_UNPARSABLE]
    assert binding is None

    result = _build(git_object_provider=_provider(snapshot))
    assert result["state"] == "BLOCKED"
    assert RUNTIME_BINDING_ARTIFACT_UNPARSABLE in _codes(result)


@pytest.mark.parametrize("blank", _WHITESPACE_VALUES)
def test_whitespace_only_committed_reviewer_identity_is_unparsable(blank):
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(_fixture_target(), blank)
    )
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == [RUNTIME_BINDING_ARTIFACT_UNPARSABLE]
    assert binding is None


@pytest.mark.parametrize("blank", _WHITESPACE_VALUES)
def test_whitespace_reviewer_identity_cannot_yield_a_verified_non_collision(blank):
    """The worst measured consequence of CR-01, and the reason it is a blocker rather than a
    tidiness issue.

    With a whitespace-only committed reviewer identity, the old guard reconstructed a binding and
    `_check_identity_collision` then evaluated `login.strip().casefold() == ""`, which nothing
    non-blank equals. The operator here *is* the reviewer of record, so the correct outcome is a
    governed stop; the defect recorded `identity_collision: PASS` and `state: READY_STATIC` -- a
    verified non-collision for a binding whose reviewer of record is unknown. That is the RUNTIME-06
    / D2-14 control silently defeated, and it inverts D-11's precedence exactly as Phase 1's
    Finding A did.
    """
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(_fixture_target(), blank)
    )
    result = _build(
        git_object_provider=_provider(snapshot),
        operator_identity_provider=_operator("fixture-reviewer"),
    )
    assert result["state"] == "BLOCKED"
    assert RUNTIME_BINDING_ARTIFACT_UNPARSABLE in _codes(result)
    assert _check(result, "identity_collision")["verdict"] != "PASS"


@pytest.mark.parametrize("blank", _WHITESPACE_VALUES)
def test_whitespace_committed_revision_is_unparsable_not_a_verified_mismatch(blank):
    """The mirror image: could-not-verify recorded as verified-and-failed.

    A whitespace-only *committed* revision made the comparison report
    `RUNTIME_TARGET_REVISION_MISMATCH` -- a tier-2 claim that "the supplied revision does not match
    the frozen binding's revision" -- when the frozen binding had no usable revision to compare.
    """
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(
            _fixture_target(immutable_repository_revision=blank), "fixture-reviewer"
        )
    )
    result = _build(git_object_provider=_provider(snapshot), supplied_revision="a" * 40)
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == RUNTIME_BINDING_ARTIFACT_UNPARSABLE
    assert RUNTIME_TARGET_REVISION_MISMATCH not in _codes(result)


def test_no_blank_committed_field_ever_reaches_ready_static():
    """The standing invariant behind the four tests above, asserted as a sweep rather than as a
    list of cases, so a future field added to `TARGET_TUPLE_FIELDS` is covered on the day it is
    added rather than the day someone remembers to extend a parametrization."""
    for blank in _WHITESPACE_VALUES:
        cases = [_committed_blob(_fixture_target(), blank)]
        cases += [
            _committed_blob(_fixture_target(**{field: blank}), "fixture-reviewer")
            for field in TARGET_TUPLE_FIELDS
        ]
        for parsed in cases:
            result = _build(
                git_object_provider=_provider(_fixture_snapshot(committed_blob_parsed=parsed)),
                operator_identity_provider=_operator("fixture-reviewer"),
            )
            assert result["state"] != "READY_STATIC"
            assert _check(result, "identity_collision")["verdict"] != "PASS"


# ---- WR-04 regression: the artifact's own schema, enforced on the reconstruction path ----------
#
# Nothing under `src/` referenced `aa4_ctrl039_target_binding.schema.json`, so every value
# constraint it carries was inert at runtime -- enforced only by one test against one hardcoded
# path, while `GitObjectSnapshotProvider(artifact_path=...)` accepts any path. That is the root
# cause that made CR-01 reachable: `.strip()` stops a blank value, but not "not-a-sha".


BINDING_SCHEMA = REPO_ROOT / "schemas" / "aa4_ctrl039_target_binding.schema.json"

_CONSTRAINT_CORPUS = (
    "",
    " ",
    "   ",
    "a",
    "A",
    "AB",
    "A1",
    "A_B",
    "A-B",
    "aB",
    "REPO-001",
    "REPO-999",
    "REPO-1",
    "REPO-0001",
    "repo-001",
    "REPO-ABC",
    "example-org/example-repo",
    "a/b",
    "/b",
    "a/",
    "a//b",
    "-bad/x",
    "a b/c",
    "a" * 39,
    "a" * 40,
    "a" * 41,
    "A" * 40,
    "f0e1d2c3b4a5" + "0" * 28,
    "not-a-sha",
    "fixture-reviewer",
    "bad_underscore",
    "FIXTURE_SCOPE",
    "lowercase scope",
    # Python's `$` matches before a trailing newline, so these separate `re.fullmatch` from
    # `re.match` as the oracle. With `re.match` the oracle would call them valid while the
    # predicates reject them, and the equivalence assertion would fail on a case where the
    # runtime is the stricter of the two.
    "REPO-001\n",
    "a" * 40 + "\n",
    "fixture-reviewer\n",
    "FIXTURE_SCOPE\n",
    "example-org/example-repo\n",
)


def _schema_patterns() -> dict:
    schema = json.loads(BINDING_SCHEMA.read_text(encoding="utf-8-sig"))
    target = schema["properties"]["target"]["properties"]
    return {
        "repository_registry_identity": target["repository_registry_identity"]["pattern"],
        "repository_identity": target["repository_identity"]["pattern"],
        "immutable_repository_revision": target["immutable_repository_revision"]["pattern"],
        "scope": target["scope"]["pattern"],
        "reviewer_identity": schema["properties"]["reviewer_identity"]["pattern"],
    }


def test_runtime_value_constraints_match_the_schema():
    """The anti-drift gate named in the module comment beside the predicates.

    The runtime restates the schema's constraints as pure predicates, because its import closure
    is exactly `__future__` + `typing` and can reach neither `jsonschema` nor `re`. Restating a
    constraint invites drift, so this asserts *equivalence* over a corpus rather than merely that
    both exist: for every field and every candidate, the predicate and the schema's own regex must
    agree. A change to either side that the other does not follow fails here.
    """
    patterns = _schema_patterns()
    predicates = {
        "repository_registry_identity": _is_well_formed_registry_identity,
        "repository_identity": _is_well_formed_repository_identity,
        "immutable_repository_revision": _is_well_formed_revision,
        "scope": _is_well_formed_scope,
        "reviewer_identity": _is_well_formed_reviewer_identity,
    }
    assert set(patterns) == set(predicates)

    for field, pattern in patterns.items():
        for candidate in _CONSTRAINT_CORPUS:
            expected = re.fullmatch(pattern, candidate) is not None
            assert predicates[field](candidate) is expected, (
                f"{field}: predicate and schema pattern {pattern!r} disagree on {candidate!r}"
            )

    # Non-vacuity: the corpus must actually exercise both verdicts for every field, or the
    # equivalence above could hold trivially.
    for field, pattern in patterns.items():
        verdicts = {re.fullmatch(pattern, c) is not None for c in _CONSTRAINT_CORPUS}
        assert verdicts == {True, False}, f"{field}: corpus does not exercise both verdicts"


@pytest.mark.parametrize("blank", ["", " ", "   ", "\t", "\n", " \t\n "])
def test_value_predicates_reject_whitespace(blank):
    """The discriminating gate for CR-01's whitespace property.

    CR-01's fix put `.strip()` on the presence guards. WR-04 then added value predicates that
    already reject whitespace on all five fields, which makes `.strip()` defence in depth rather
    than the control -- reverting it alone now leaves the suite green. Per CLAUDE.md a control must
    name the check that would fail if it regressed, so the property is asserted here of the
    predicates directly, where it is genuinely enforced.
    """
    for predicate in (
        _is_well_formed_registry_identity,
        _is_well_formed_repository_identity,
        _is_well_formed_revision,
        _is_well_formed_scope,
        _is_well_formed_reviewer_identity,
    ):
        assert predicate(blank) is False


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("repository_registry_identity", "NOT-A-REGISTRY-ID"),
        ("repository_registry_identity", "REPO-1"),
        ("repository_identity", "no-slash"),
        ("repository_identity", "a b/c"),
        ("immutable_repository_revision", "not-a-sha"),
        ("immutable_repository_revision", "A" * 40),
        ("immutable_repository_revision", "a" * 39),
        ("scope", "lowercase scope"),
        ("scope", "A"),
    ],
)
def test_schema_violating_committed_target_value_is_unparsable(field, value):
    """A committed value that is present and non-blank but violates the artifact's own schema is
    could-not-verify, not a reconstructed binding."""
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(
            _fixture_target(**{field: value}), "fixture-reviewer"
        )
    )
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == [RUNTIME_BINDING_ARTIFACT_UNPARSABLE]
    assert binding is None


@pytest.mark.parametrize("value", ["bad_underscore", "a" * 40, "not a login"])
def test_schema_violating_committed_reviewer_identity_is_unparsable(value):
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(_fixture_target(), value)
    )
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == [RUNTIME_BINDING_ARTIFACT_UNPARSABLE]
    assert binding is None


# ---- Task 2: RUNTIME-02 / RUNTIME-03 -- distinct constructs, no dispatch, no tuple parameter ----


def test_binding_and_live_source_are_not_interchangeable():
    """The fixture half of ROADMAP criterion 2."""
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(_fixture_snapshot()))
    assert codes == []
    live_source = build_live_environment_source()

    # 1. A binding where a live source is expected is refused by name.
    refusal_one = describe_live_environment_source(binding)
    assert refusal_one["refusal_code"] == RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED
    assert refusal_one["accepted"] is False

    # 2. A live source where a binding is expected is refused by name.
    refusal_two = describe_frozen_target_binding(live_source)
    assert refusal_two["refusal_code"] == RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED
    assert refusal_two["accepted"] is False

    # 3. Non-vacuity: each is accepted in its own right.
    assert describe_frozen_target_binding(binding)["accepted"] is True
    assert describe_live_environment_source(live_source)["accepted"] is True

    # 4. No shared field name.
    assert set(FrozenTargetBinding._fields) & set(LiveEnvironmentSource._fields) == set()


def test_binding_and_live_source_share_no_mutable_state():
    """The 'no shared mutable state' half of criterion 2, stated executably."""
    binding_one, _codes_one, _detail_one = reconstruct_frozen_target_binding(
        _provider(_fixture_snapshot())
    )
    binding_two, _codes_two, _detail_two = reconstruct_frozen_target_binding(
        _provider(_fixture_snapshot())
    )
    live_one = build_live_environment_source()
    live_two = build_live_environment_source()

    for value in (binding_one, live_one):
        assert not hasattr(value, "__dict__")
        with pytest.raises(AttributeError):
            value.__setattr__("injected", "value")

    def _mutable_members(instance):
        return [member for member in instance if isinstance(member, (list, dict, set))]

    assert _mutable_members(binding_one) == []
    assert _mutable_members(binding_two) == []
    assert _mutable_members(live_one) == []
    assert _mutable_members(live_two) == []

    binding_one_ids = {id(member) for member in binding_one}
    binding_two_ids = {id(member) for member in binding_two}
    assert binding_one_ids.isdisjoint(binding_two_ids) or all(
        isinstance(member, (str, bool, tuple)) for member in binding_one
    )

    live_one_ids = {id(member) for member in live_one}
    live_two_ids = {id(member) for member in live_two}
    assert live_one_ids.isdisjoint(live_two_ids) or all(
        isinstance(member, (str, bool, tuple)) for member in live_one
    )


def test_passing_a_binding_as_the_live_source_blocks_by_name():
    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(_fixture_snapshot()))
    assert codes == []
    result = _build(live_environment_source=binding)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED in _codes(result)
    assert _check(result, "request_method")["verdict"] == "FAIL"


@pytest.mark.parametrize("method", ["GET", "POST", "get", "DELETE", "PUT", "PATCH"])
def test_dispatcher_is_never_invoked(method):
    """No dispatcher is invoked on any evidence-request method path, including the accepted
    `GET` path -- the case a refusal-only test would miss. This is the executable form of D2-09's
    'the capability does not exist rather than being guarded'."""

    def _dispatcher(_request):
        pytest.fail(f"dispatcher must never be invoked for method {method!r}")

    live_source = build_live_environment_source(dispatcher=_dispatcher)
    _build(
        live_environment_source=live_source,
        evidence_request=build_evidence_request(method, "/repos/example-org/example-repo"),
    )


def test_build_function_signature_has_no_tuple_parameter():
    """RUNTIME-03's structural half: the target tuple cannot enter from a caller, so the only
    route left is the provider seam."""
    _TUPLE_BEARING_PARAMETER_NAMES = (
        "repository_registry_identity",
        "repository_identity",
        "immutable_repository_revision",
        "scope",
        "reviewer_identity",
        "target",
        "target_tuple",
        "binding",
        "frozen_binding",
    )
    signature = inspect.signature(build_ctrl039_runtime_binding)
    parameter_names = list(signature.parameters)
    assert parameter_names == [
        "git_object_provider",
        "operator_identity_provider",
        "live_environment_source",
        "evidence_request",
        "supplied_revision",
        "provenance",
    ]
    assert all(
        parameter.kind is inspect.Parameter.KEYWORD_ONLY
        for parameter in signature.parameters.values()
    )
    assert set(parameter_names).isdisjoint(set(_TUPLE_BEARING_PARAMETER_NAMES))


def test_supplied_revision_is_compared_never_adopted():
    """The second half of RUNTIME-03: a caller-supplied revision is a thing to be checked, never
    a thing to be believed."""
    snapshot = _fixture_snapshot()
    result = _build(git_object_provider=_provider(snapshot), supplied_revision="f" * 40)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_TARGET_REVISION_MISMATCH in _codes(result)

    binding, codes, _detail = reconstruct_frozen_target_binding(_provider(snapshot))
    assert codes == []
    assert binding.immutable_repository_revision == snapshot["committed_blob_parsed"]["target"][
        "immutable_repository_revision"
    ]
    assert binding.immutable_repository_revision != "f" * 40


# ---- Task 3: RUNTIME-04, RUNTIME-05, RUNTIME-06, and the precedence invariant -------------------


def test_revision_mismatch_blocks_with_named_reason():
    snapshot = _fixture_snapshot()
    committed_revision = snapshot["committed_blob_parsed"]["target"][
        "immutable_repository_revision"
    ]

    mismatched = _build(git_object_provider=_provider(snapshot), supplied_revision="e" * 40)
    assert mismatched["state"] == "BLOCKED"
    assert mismatched["primary_reason"] == RUNTIME_TARGET_REVISION_MISMATCH
    assert _check(mismatched, "revision_match")["verdict"] == "FAIL"
    reason = next(
        r for r in mismatched["reasons"] if r["code"] == RUNTIME_TARGET_REVISION_MISMATCH
    )
    assert json.dumps(reason["detail"]).lower().count(committed_revision.lower()) == 0

    matching = _build(git_object_provider=_provider(snapshot), supplied_revision=committed_revision)
    assert matching["state"] == "READY_STATIC"
    assert _check(matching, "revision_match")["verdict"] == "PASS"


@pytest.mark.parametrize("bad_revision", [None, "", "   ", 0, [], {}])
def test_malformed_supplied_revision_is_its_own_code(bad_revision):
    result = _build(supplied_revision=bad_revision)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_SUPPLIED_REVISION_MALFORMED in _codes(result)
    assert RUNTIME_TARGET_REVISION_MISMATCH not in _codes(result)


@pytest.mark.parametrize("method", ["POST", "PUT", "DELETE", "PATCH", "HEAD", "get"])
def test_non_get_request_rejected(method):
    """`src/hayes_verify/pilots/github_collectors.py` never passes `-X` to `gh api`, so its
    GET-only behaviour is implicit and nothing in that file enforces it structurally; this check
    is real enforcement built on a request object this phase owns (D2-10), not a delegation to a
    constraint that does not exist."""
    result = _build(evidence_request=build_evidence_request(method, "/repos/example-org/x"))
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED
    assert _check(result, "request_method")["verdict"] == "FAIL"

    control = _build(evidence_request=build_evidence_request("GET", "/repos/example-org/x"))
    assert control["state"] == "READY_STATIC"
    assert _check(control, "request_method")["verdict"] == "PASS"


@pytest.mark.parametrize(
    "malformed_request",
    [
        {"method": "GET", "path": "/x"},
        ("GET", "/x"),
        EvidenceRequest(method=1, path="/x"),
        EvidenceRequest(method="GET", path=""),
        None,
        # WR-05: whitespace-only method or path. Pre-fix, a blank method recorded a tier-2
        # METHOD_REFUSED -- "not on the permitted-methods allowlist" -- for input that is
        # malformed, not refused. The METHOD_REFUSED assertion below is what pins that tier.
        EvidenceRequest(method="   ", path="/x"),
        EvidenceRequest(method="\t", path="/x"),
        EvidenceRequest(method="\n", path="/x"),
        EvidenceRequest(method="GET", path="   "),
        EvidenceRequest(method="GET", path="\t"),
    ],
)
def test_malformed_evidence_request_is_its_own_code(malformed_request):
    result = _build(evidence_request=malformed_request)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_EVIDENCE_REQUEST_MALFORMED in _codes(result)
    assert RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED not in _codes(result)


@pytest.mark.parametrize("blank", ["   ", "\t", "\n", " \t\n "])
def test_blank_evidence_request_path_never_reaches_ready_static(blank):
    """The other half of WR-05, which the parametrization above cannot express.

    A blank *path* did not merely land in the wrong tier -- it produced no stop at all:
    `EvidenceRequest("GET", "   ")` reached READY_STATIC with `primary_reason: None`, a definite
    PASS on a request carrying no path.
    """
    result = _build(evidence_request=EvidenceRequest(method="GET", path=blank))
    assert result["state"] != "READY_STATIC"
    assert result["primary_reason"] == RUNTIME_EVIDENCE_REQUEST_MALFORMED
    assert _check(result, "request_method")["verdict"] != "PASS"


def test_record_never_discloses_frozen_values_the_caller_did_not_supply():
    """T-2-30's true invariant, stated as something a gate can fail on.

    The register claimed check details "record outcomes and comparison rules, never the compared
    values". The security audit measured that false: `revision_match.supplied_revision` echoes the
    caller's own supplied revision verbatim, so on a live `READY_STATIC` record -- where supplied
    equals frozen -- the frozen revision appears in the record. Both gates the register named miss
    it by construction: the mismatch test inspects a reason detail that is unreachable when
    `reasons == []`.

    Echoing the caller's own input back is not disclosure, and it is load-bearing audit evidence,
    so it stays. The invariant that is genuinely true and worth enforcing is the narrower one:
    the record discloses nothing *from the frozen binding* that the caller did not already supply.
    Proven by making supplied and frozen differ, then asserting no frozen value survives into the
    serialised record.

    All five frozen fields are given distinctive values the caller never supplies. An earlier
    version of this test asserted only two of them, and `repository_identity` was *structurally*
    undetectable besides -- `_build`'s default request path `/repos/example-org/example-repo`
    contains `_fixture_target`'s own repository identity, so the caller supplied it and no
    disclosure could ever have been observed. A docstring claiming a whole-binding invariant over
    assertions covering two fields is the same overclaim this project exists to refuse, so the
    request path below is deliberately unrelated to the frozen tuple.
    """
    frozen = {
        "repository_registry_identity": "REPO-777",
        "repository_identity": "frozen-org/frozen-repo",
        "immutable_repository_revision": "e" * 40,
        "scope": "FROZEN_SCOPE",
    }
    frozen_reviewer = "frozen-reviewer-of-record"
    supplied_revision = "d" * 40
    snapshot = _fixture_snapshot(
        committed_blob_parsed=_committed_blob(_fixture_target(**frozen), frozen_reviewer)
    )
    result = _build(
        git_object_provider=_provider(snapshot),
        supplied_revision=supplied_revision,
        # Deliberately shares no substring with the frozen tuple.
        evidence_request=build_evidence_request("GET", "/unrelated/audit/path"),
    )
    serialised = json.dumps(result)

    for field, value in frozen.items():
        assert value not in serialised, f"frozen {field} disclosed in the governed record"
    assert frozen_reviewer not in serialised, "reviewer of record disclosed in the governed record"

    # Non-vacuity: the caller's own supplied value IS present. Without this the assertions above
    # would also hold for an empty record, or for one that dropped its detail dicts entirely.
    assert supplied_revision in serialised
    assert result["state"] == "BLOCKED"
    assert RUNTIME_TARGET_REVISION_MISMATCH in _codes(result)


@pytest.mark.parametrize("method", ["   GET", "GET ", " GET "])
def test_padded_method_is_refused_not_malformed(method):
    """The tier boundary WR-05's fix draws, asserted from the other side.

    A padded method strips to something non-empty, so it IS a supplied method -- just not the
    permitted one, exactly as lowercase "get" is. It must stay a tier-2 verified refusal, or the
    `.strip()` above would have widened MALFORMED to swallow a genuine refusal.
    """
    result = _build(evidence_request=EvidenceRequest(method=method, path="/x"))
    assert result["state"] == "BLOCKED"
    assert RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED in _codes(result)
    assert RUNTIME_EVIDENCE_REQUEST_MALFORMED not in _codes(result)


@pytest.mark.parametrize(
    ("operator_login", "expect_collision"),
    [
        ("fixture-reviewer", True),
        ("FIXTURE-REVIEWER", True),
        ("  fixture-reviewer  ", True),
        ("  FIXTURE-REVIEWER  ", True),
        # Non-vacuity control -- a distinct operator identity must not collide, reported as its
        # own passing parametrization so pytest's own count proves this test is not vacuous.
        ("someone-else", False),
    ],
)
def test_operator_reviewer_collision_blocks(operator_login, expect_collision):
    result = _build(operator_identity_provider=_operator(operator_login))
    dumped = json.dumps(result)
    assert "fixture-reviewer" not in dumped.lower()
    if expect_collision:
        assert result["state"] == "BLOCKED"
        assert result["primary_reason"] == RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION
        assert _check(result, "identity_collision")["verdict"] == "FAIL"
    else:
        assert result["state"] == "READY_STATIC"
        assert _check(result, "identity_collision")["verdict"] == "PASS"


def test_operator_reviewer_identities_never_appear_verbatim_in_record():
    """Neither identity string appears verbatim in the serialized record, in every collision
    case."""
    for operator_login in (
        "fixture-reviewer",
        "FIXTURE-REVIEWER",
        "  fixture-reviewer  ",
    ):
        result = _build(operator_identity_provider=_operator(operator_login))
        dumped = json.dumps(result)
        assert "fixture-reviewer" not in dumped
        assert operator_login not in dumped


@pytest.mark.parametrize(
    "operator_result",
    [
        {},
        {"github_login": None},
        {"github_login": ""},
        {"github_login": "   "},
        {"github_login": 42},
        {"github_login": ["fixture-reviewer"]},
    ],
)
def test_absent_operator_identity_is_could_not_verify_not_a_pass(operator_result):
    """The D2-14 case, and the direct descendant of Phase 1's Finding A."""
    result = _build(operator_identity_provider=lambda: operator_result)
    assert result["state"] != "READY_STATIC"
    assert result["primary_reason"] == RUNTIME_OPERATOR_IDENTITY_MALFORMED
    assert RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION not in _codes(result)

    malformed_index = PRIMARY_REASON_PRECEDENCE.index(RUNTIME_OPERATOR_IDENTITY_MALFORMED)
    verified_and_failed = (
        RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
        RUNTIME_TARGET_REVISION_MISMATCH,
        RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
        RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
    )
    for code in verified_and_failed:
        assert malformed_index < PRIMARY_REASON_PRECEDENCE.index(code)


def test_git_object_provider_exception_is_converted():
    result = _build(git_object_provider=_raising_provider(RuntimeError("boom")))
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE
    reason = next(
        r for r in result["reasons"] if r["code"] == RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE
    )
    binding_detail = reason["detail"].get("binding", reason["detail"].get("tuple_reconstruction"))
    assert binding_detail is not None
    assert binding_detail.get("provider_exception_type") == "RuntimeError"


def test_operator_identity_provider_exception_is_converted():
    result = _build(operator_identity_provider=_raising_provider(RuntimeError("boom")))
    assert result["state"] == "BLOCKED"
    assert result["primary_reason"] == RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE


@pytest.mark.parametrize("bad_result", ["not-a-dict", ["a", "list"], 42])
def test_git_object_provider_non_dict_is_malformed(bad_result):
    result = _build(git_object_provider=lambda: bad_result)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_GIT_OBJECT_RESULT_MALFORMED in _codes(result)


@pytest.mark.parametrize("bad_result", ["not-a-dict", ["a", "list"], 42])
def test_operator_identity_provider_non_dict_is_malformed(bad_result):
    result = _build(operator_identity_provider=lambda: bad_result)
    assert result["state"] == "BLOCKED"
    assert RUNTIME_OPERATOR_IDENTITY_MALFORMED in _codes(result)


def test_primary_reason_precedence_is_frozen():
    could_not_verify_group = PRIMARY_REASON_PRECEDENCE[:10]
    verified_and_failed_group = PRIMARY_REASON_PRECEDENCE[10:]

    assert len(PRIMARY_REASON_PRECEDENCE) == len(set(PRIMARY_REASON_PRECEDENCE))
    assert could_not_verify_group == (
        RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
        RUNTIME_OPERATOR_IDENTITY_PROVIDER_UNAVAILABLE,
        RUNTIME_GIT_OBJECT_RESULT_MALFORMED,
        RUNTIME_OPERATOR_IDENTITY_MALFORMED,
        RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD,
        RUNTIME_BINDING_ARTIFACT_UNPARSABLE,
        RUNTIME_LIVE_SOURCE_SUBSTITUTION_REFUSED,
        RUNTIME_EVIDENCE_REQUEST_MALFORMED,
        RUNTIME_SUPPLIED_REVISION_MALFORMED,
        RUNTIME_PROVENANCE_MALFORMED,
    )
    assert verified_and_failed_group == (
        RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
        RUNTIME_TARGET_REVISION_MISMATCH,
        RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
        RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
    )
    assert set(ALL_REASON_CODES) - set(PRIMARY_REASON_PRECEDENCE) == {
        RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED
    }
    for code in ALL_REASON_CODES:
        assert isinstance(code, str)
        assert code.startswith("RUNTIME_")


def test_simultaneous_stops_resolve_by_precedence():
    """The ordering invariant exercised end to end rather than only asserted about a constant."""
    snapshot = _fixture_snapshot(committed_blob_present=False, committed_blob_parsed=None)
    result = _build(
        git_object_provider=_provider(snapshot),
        operator_identity_provider=lambda: {"github_login": ""},
        evidence_request=build_evidence_request("POST", "/x"),
        supplied_revision="mismatch-value-that-is-forty-characters!",
    )
    assert result["state"] == "BLOCKED"
    codes = _codes(result)
    assert len(codes) >= 3

    verified_and_failed = (
        RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT,
        RUNTIME_TARGET_REVISION_MISMATCH,
        RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED,
        RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION,
    )
    assert result["primary_reason"] not in verified_and_failed

    present_indices = [PRIMARY_REASON_PRECEDENCE.index(code) for code in codes]
    assert present_indices == sorted(present_indices)
