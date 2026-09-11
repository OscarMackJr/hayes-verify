"""Decision-table battery, draft-matcher pin, and the read-failure/absence split for the Phase 15
four-state publication classifier (D15-06, D15-07, D15-09, D15-11).

`src/hayes_verify/demo0_source_classifier.py` already exists when this file is written (Task 1 of
this plan); every test here proves a control the module's own docstring claims actually fires,
rather than reading as a description of intent -- this repository's own CLAUDE.md rule ("a
mitigation must name what enforces it").

Positive checks and their non-vacuity legs are separate, adjacent functions -- never one function
with two halves -- following `tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_
discovery_pin_is_not_vacuous`'s house convention, so a red run's failing test name alone says
which direction broke. This is why the Task 3 `ACTIVATED`-emptiness test and its reachability
pairing are two separate functions, never one.

Every test that touches `../ems` calls `demo0_git_reader.path_git_state` for its facts, never a
hard-coded boolean tuple for a real file -- a hard-coded tuple would make the "against the real
tree" claim untrue. `_EMS_ROOT` is resolved from `Path(__file__).resolve().parents[1]`, never a
bare relative path -- the Bash-cwd-persistence anti-pattern CLAUDE.md names is exactly this
failure mode applied to a test file's own module-level constants.

Threat-model coverage: T-15-08 (`is_draft_named`), T-15-09 (row 1 vs row 2 precedence), T-15-07
(`ACTIVATED` branch), T-15-23 (row 3, gitignored), T-15-24 (classifier purity, enforced at Task 1
by a grep gate on this file's sibling module), T-15-25 (decision-table row collapse).
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo0_git_reader
from hayes_verify import demo0_source_classifier as c
from hayes_verify.demo0_git_reader import path_git_state

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_EMS_ROOT: Final[Path] = (_REPOSITORY_ROOT / "../ems").resolve()
_HAYES_ROOT: Final[Path] = _REPOSITORY_ROOT

# The seven decision-table rows, as (facts, expected_classification, expected_reason) triples --
# one hand-built synthetic input per row, in the plan's own table order. Row 1 dominates every
# other predicate, so its non-row-1 fields are set to values that would otherwise land elsewhere,
# proving the precedence rather than merely the branch.
_DECISION_TABLE_ROWS: Final[tuple[tuple[dict, str, str], ...]] = (
    (
        {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": True,
        },
        c.UNRESOLVED,
        c.SOURCE_READ_FAILED,
    ),
    (
        {
            "exists": False,
            "tracked": False,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        },
        c.UNRESOLVED,
        c.SOURCE_PATH_ABSENT,
    ),
    (
        {
            "exists": True,
            "tracked": False,
            "modified": False,
            "ignored": True,
            "draft_named": False,
            "read_failed": False,
        },
        c.UNRESOLVED,
        c.SOURCE_PATH_GITIGNORED,
    ),
    (
        {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": True,
            "read_failed": False,
        },
        c.CANDIDATE,
        c.SOURCE_DRAFT_NAMED,
    ),
    (
        {
            "exists": True,
            "tracked": False,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        },
        c.CANDIDATE,
        c.SOURCE_UNTRACKED,
    ),
    (
        {
            "exists": True,
            "tracked": True,
            "modified": True,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        },
        c.CANDIDATE,
        c.SOURCE_TRACKED_BUT_MODIFIED,
    ),
    (
        {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        },
        c.PUBLISHED,
        c.SOURCE_COMMITTED_AND_CLEAN,
    ),
)


def _predicted_classification_from_measured_facts(git_state: dict, *, draft_named: bool) -> str:
    """An independent restatement of the seven-row decision table -- never a call into
    `classify_source`/`classify_from_git_state`, the module under test -- so a comparison against
    it is not tautological. Used by the two live-tree tests below whose expected classification is
    "whatever the table predicts from today's measurement," not a fixed literal that would go
    stale the moment the cited file's own git state changes."""
    if git_state["provider_error"] is not None:
        return c.UNRESOLVED
    if not git_state["exists"]:
        return c.UNRESOLVED
    if git_state["ignored"]:
        return c.UNRESOLVED
    if draft_named:
        return c.CANDIDATE
    if not git_state["tracked"]:
        return c.CANDIDATE
    if git_state["modified"]:
        return c.CANDIDATE
    return c.PUBLISHED


def test_every_decision_table_row_lands_in_its_own_classification_and_reason():
    """A battery of seven hand-built synthetic input tuples, one per row, driving
    `classify_source` directly. T-15-25: the seven observed `reason` values must also be seven
    **distinct** strings -- a table whose rows collapsed onto a shared reason would still pass a
    per-row assertion but would violate AUTH-02's "never conflated" requirement."""
    observed_reasons: list[str] = []
    for facts, expected_classification, expected_reason in _DECISION_TABLE_ROWS:
        result = c.classify_source(**facts)
        assert result["classification"] == expected_classification, (
            f"facts {facts} classified {result['classification']!r}, expected "
            f"{expected_classification!r}"
        )
        assert result["reason"] == expected_reason, (
            f"facts {facts} carried reason {result['reason']!r}, expected {expected_reason!r}"
        )
        observed_reasons.append(result["reason"])

    assert len(set(observed_reasons)) == 7, (
        f"decision-table rows collapsed onto fewer than seven distinct reasons: {observed_reasons}"
    )


def test_draft_naming_beats_the_git_clean_rule():
    """Both directions, so a row-4 branch deleted from the classifier fails here rather than
    passing silently. D15-07: draft-naming overrides the git-clean rule, which is the only way
    `../ems/config/license_compliance_policy.draft.yaml` -- tracked and clean, so `PUBLISHED` by
    git alone -- lands `CANDIDATE`."""
    row_4_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": True,
        "read_failed": False,
    }
    draft_result = c.classify_source(**row_4_facts)
    assert draft_result["classification"] == c.CANDIDATE
    assert draft_result["reason"] == c.SOURCE_DRAFT_NAMED

    clean_facts = dict(row_4_facts, draft_named=False)
    clean_result = c.classify_source(**clean_facts)
    assert clean_result["classification"] == c.PUBLISHED
    assert clean_result["reason"] == c.SOURCE_COMMITTED_AND_CLEAN


def test_the_draft_matcher_demotes_the_real_ems_collision_by_name():
    """D15-07's own explicit requirement to pin the filename. Proves both halves: the file really
    is tracked and clean (so `PUBLISHED` by git alone) and really is demoted by the draft-naming
    rule to `CANDIDATE`/`SOURCE_DRAFT_NAMED`."""
    assert c.is_draft_named("license_compliance_policy.draft.yaml") is True

    if not _EMS_ROOT.exists():
        pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

    path = "config/license_compliance_policy.draft.yaml"
    git_state = path_git_state(path, repository_root=_EMS_ROOT)
    if git_state["provider_error"] is not None:
        pytest.skip(f"../ems read failed for {path}: {git_state['provider_error']}")

    # PUBLISHED by git alone: tracked and clean.
    assert git_state["tracked"] is True
    assert git_state["modified"] is False

    result = c.classify_from_git_state(path, git_state)
    assert result["classification"] == c.CANDIDATE
    assert result["reason"] == c.SOURCE_DRAFT_NAMED


def test_the_draft_matcher_does_not_fire_on_unrelated_names():
    """The non-vacuity leg, its own adjacent function. A matcher loosened to a bare `"draft" in
    name` substring check fails here."""
    for negative in ("drafting_notes.yaml", "draftsman.py", "redraft.md", "policy.yaml"):
        assert c.is_draft_named(negative) is False, f"{negative} incorrectly matched as draft-named"

    for positive in ("draft_policy.yaml", "registry_v1_8_draft.json"):
        assert c.is_draft_named(positive) is True, (
            f"{positive} incorrectly did not match draft-named"
        )


def test_the_draft_matcher_catches_hyphenated_draft_forms():
    """WR-10: `_DRAFT_NAME_RE` must also catch hyphenated draft forms -- `policy_draft-v2.json`,
    `policy-draft.yaml`, `policy.draft-1.yaml` -- not only the underscore/dot forms the pre-WR-10
    pattern caught. The non-vacuity legs from the two prior tests are repeated here so a matcher
    loosened to a bare substring check still fails on this function alone."""
    for positive in (
        "registry/policy_draft-v2.json",
        "config/policy-draft.yaml",
        "x/policy.draft-1.yaml",
    ):
        assert c.is_draft_named(positive) is True, (
            f"{positive} incorrectly did not match draft-named (WR-10 hyphenated form)"
        )

    for negative in ("overdraft.yaml", "drafting.json", "draftsman.md", "draft/policy.yaml"):
        assert c.is_draft_named(negative) is False, (
            f"{negative} incorrectly matched as draft-named"
        )


def test_a_read_failure_and_a_missing_path_are_both_unresolved_with_distinct_reasons():
    """The Claude's-Discretion item made executable. A third leg asserts `read_failed` wins even
    when `exists=False`, proving row 1's precedence over row 2 -- the ordering that keeps "could
    not read `../ems`" from being recorded as "this source does not exist"."""
    read_failed_result = c.classify_source(
        exists=True,
        tracked=True,
        modified=False,
        ignored=False,
        draft_named=False,
        read_failed=True,
    )
    assert read_failed_result["classification"] == c.UNRESOLVED
    assert read_failed_result["reason"] == c.SOURCE_READ_FAILED

    absent_result = c.classify_source(
        exists=False,
        tracked=False,
        modified=False,
        ignored=False,
        draft_named=False,
        read_failed=False,
    )
    assert absent_result["classification"] == c.UNRESOLVED
    assert absent_result["reason"] == c.SOURCE_PATH_ABSENT

    assert read_failed_result["reason"] != absent_result["reason"]

    # Row 1 outranks row 2: a read failure wins even when exists is also False.
    both_result = c.classify_source(
        exists=False,
        tracked=False,
        modified=False,
        ignored=False,
        draft_named=False,
        read_failed=True,
    )
    assert both_result["classification"] == c.UNRESOLVED
    assert both_result["reason"] == c.SOURCE_READ_FAILED


def test_a_gitignored_path_is_unresolved_not_candidate():
    """D15-11's own stated rationale that conflating "unknown" with "candidate" is what the
    fourth state exists to prevent."""
    result = c.classify_source(
        exists=True,
        tracked=False,
        modified=False,
        ignored=True,
        draft_named=False,
        read_failed=False,
    )
    assert result["classification"] == c.UNRESOLVED
    assert result["reason"] == c.SOURCE_PATH_GITIGNORED
    assert result["classification"] != c.CANDIDATE


_CLASSIFY_SOURCE_PUBLISHED_BASELINE: Final[dict] = {
    "exists": True,
    "tracked": True,
    "modified": False,
    "ignored": False,
    "draft_named": False,
    "read_failed": False,
}


def test_an_unmeasured_git_fact_is_a_read_failure_not_published():
    """WR-01: `classify_from_git_state` must treat an absent, `None`, or non-`bool` git fact as a
    read failure, never coerce it into a measured `False` (or, worse, a measured `True`) that could
    read as `PUBLISHED`. Exercises `exists`, `tracked`, `modified`, `ignored` and `provider_error`
    each in turn, plus a full genuinely-published baseline proving the function is not simply
    hard-wired to always return `UNRESOLVED`.

    GC-WR-07 (extended in place, name kept): `classify_source` is public, and its own docstring
    invites direct synthetic callers, not only the `classify_from_git_state` adapter WR-01 already
    closed. For each of the six `classify_source` facts in turn, that one fact is set to `None`,
    then `0`, then `"yes"`, with the other five held at the PUBLISHED baseline
    (`exists=True, tracked=True, modified=False, ignored=False, draft_named=False,
    read_failed=False`) -- every one of the eighteen calls must return `UNRESOLVED` /
    `SOURCE_READ_FAILED`, never a guess. On the unfixed code, `modified=None` gives `PUBLISHED`,
    and `exists=None` gives `UNRESOLVED` with the wrong reason, `SOURCE_PATH_ABSENT` (a `None`
    read as falsy, not as unmeasured)."""
    baseline = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    baseline_result = c.classify_from_git_state("registry/control_catalog.yaml", baseline)
    assert baseline_result["classification"] == c.PUBLISHED, (
        f"the non-vacuity baseline itself did not classify PUBLISHED: {baseline_result}"
    )

    for fact in ("exists", "tracked", "modified", "ignored"):
        # Leg 1 -- the key is entirely absent from the git-state dict.
        absent_key_state = dict(baseline)
        del absent_key_state[fact]
        absent_result = c.classify_from_git_state("registry/control_catalog.yaml", absent_key_state)
        assert absent_result["classification"] == c.UNRESOLVED, (
            f"git_state missing {fact!r} entirely classified {absent_result['classification']!r}, "
            f"expected UNRESOLVED: {absent_result}"
        )
        assert absent_result["reason"] == c.SOURCE_READ_FAILED

        # Leg 2 -- the key is present but None.
        none_value_state = dict(baseline, **{fact: None})
        none_result = c.classify_from_git_state("registry/control_catalog.yaml", none_value_state)
        assert none_result["classification"] == c.UNRESOLVED, (
            f"git_state[{fact!r}]=None classified {none_result['classification']!r}, expected "
            f"UNRESOLVED: {none_result}"
        )
        assert none_result["reason"] == c.SOURCE_READ_FAILED

        # Leg 3 -- the key is present but not a bool.
        non_bool_state = dict(baseline, **{fact: "yes"})
        non_bool_result = c.classify_from_git_state(
            "registry/control_catalog.yaml", non_bool_state
        )
        assert non_bool_result["classification"] == c.UNRESOLVED, (
            f"git_state[{fact!r}]='yes' classified {non_bool_result['classification']!r}, "
            f"expected UNRESOLVED: {non_bool_result}"
        )
        assert non_bool_result["reason"] == c.SOURCE_READ_FAILED

    # provider_error itself: absent key, and a non-None value both mean read-failed (the existing
    # semantics), so only "absent" is a new leg here -- "present and truthy" already read failed.
    absent_provider_error_state = dict(baseline)
    del absent_provider_error_state["provider_error"]
    absent_provider_error_result = c.classify_from_git_state(
        "registry/control_catalog.yaml", absent_provider_error_state
    )
    assert absent_provider_error_result["classification"] == c.UNRESOLVED
    assert absent_provider_error_result["reason"] == c.SOURCE_READ_FAILED

    # GC-WR-07: classify_source itself, driven directly (not through the classify_from_git_state
    # adapter), must refuse an unmeasured fact the same way. Every one of the six facts, in turn,
    # is set to None, then 0, then "yes", with the other five held at the PUBLISHED baseline.
    baseline_published = c.classify_source(**_CLASSIFY_SOURCE_PUBLISHED_BASELINE)
    assert baseline_published["classification"] == c.PUBLISHED, (
        f"the classify_source baseline itself did not classify PUBLISHED: {baseline_published}"
    )

    for unmeasured_fact in (
        "exists",
        "tracked",
        "modified",
        "ignored",
        "draft_named",
        "read_failed",
    ):
        for bogus_value in (None, 0, "yes"):
            perturbed = dict(_CLASSIFY_SOURCE_PUBLISHED_BASELINE, **{unmeasured_fact: bogus_value})
            perturbed_result = c.classify_source(**perturbed)
            assert perturbed_result["classification"] == c.UNRESOLVED, (
                f"classify_source({unmeasured_fact}={bogus_value!r}) classified "
                f"{perturbed_result['classification']!r}, expected UNRESOLVED: {perturbed_result}"
            )
            assert perturbed_result["reason"] == c.SOURCE_READ_FAILED, (
                f"classify_source({unmeasured_fact}={bogus_value!r}) carried reason "
                f"{perturbed_result['reason']!r}, expected SOURCE_READ_FAILED: {perturbed_result}"
            )


def test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms():
    """GC-WR-06 (WR-10 residual): the pre-fix matcher requires `draft` to be followed immediately
    by `_`, `.`, `-` or the end of the basename, so a numbered (`_draft2`), plural (`_drafts`) or
    versioned (`_draftv2`) form is missed entirely -- each carries AUTH-02's literal `_draft`
    token. `policy_draftv.json` (a bare trailing `v` with no digits) is pinned as a negative: this
    plan decides a bare trailing `v` is not itself a version suffix. `draft/policy.yaml` stays
    negative because `is_draft_named` matches on the basename only, and its basename
    (`policy.yaml`) carries no draft token at all."""
    for positive in (
        "registry_v1_8_draft2.json",
        "policy_draft2.yaml",
        "policy_drafts.json",
        "policy_draftv2.json",
        "policy.DRAFT.yaml",
        "policy_Draft_2.json",
    ):
        assert c.is_draft_named(positive) is True, (
            f"{positive} incorrectly did not match draft-named (GC-WR-06)"
        )

    for negative in (
        "drafting.json",
        "draftsman.md",
        "overdraft.yaml",
        "redraft.md",
        "policy_draftv.json",
        "draft/policy.yaml",
    ):
        assert c.is_draft_named(negative) is False, (
            f"{negative} incorrectly matched as draft-named (GC-WR-06 false-positive guard)"
        )


def test_the_two_live_tracked_and_modified_ems_registries_classify_candidate():
    """Drives the real tree for the two live D15-02 divergence cases named in CONTEXT.md. Does
    **not** assert the reason unconditionally -- if either file has since been committed in
    `../ems` it will legitimately be `PUBLISHED` -- instead asserts the classification equals what
    the row table predicts from that file's own measured `path_git_state`."""
    if not _EMS_ROOT.exists():
        pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

    for path in ("registry/adjudication_rules.json", "registry/policy_decisions.json"):
        git_state = path_git_state(path, repository_root=_EMS_ROOT)
        if git_state["provider_error"] is not None:
            pytest.skip(f"../ems read failed for {path}: {git_state['provider_error']}")

        expected = _predicted_classification_from_measured_facts(
            git_state, draft_named=c.is_draft_named(path)
        )
        result = c.classify_from_git_state(path, git_state)
        assert result["classification"] == expected, (
            f"{path} classified {result['classification']!r}, expected {expected!r} from "
            f"measured facts {git_state}"
        )


def test_the_two_untracked_ems_onboarding_files_classify_candidate():
    """D15-10's RED fixtures; plan `15-03` depends on them classifying `CANDIDATE`, so pin that
    here. Same "track the tree, not a plan-time snapshot" shape as the tracked-and-modified test
    above."""
    if not _EMS_ROOT.exists():
        pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

    for path in (
        "registry/real_repository_onboarding_pilot_authority.json",
        "registry/real_repository_onboarding_pilot_execution_prerequisites.json",
    ):
        git_state = path_git_state(path, repository_root=_EMS_ROOT)
        if git_state["provider_error"] is not None:
            pytest.skip(f"../ems read failed for {path}: {git_state['provider_error']}")

        expected = _predicted_classification_from_measured_facts(
            git_state, draft_named=c.is_draft_named(path)
        )
        result = c.classify_from_git_state(path, git_state)
        assert result["classification"] == expected, (
            f"{path} classified {result['classification']!r}, expected {expected!r} from "
            f"measured facts {git_state}"
        )


# -------------------------------------------------------------------------------------------
# Task 3: the ACTIVATED partition -- empty over the real ledger, AND provably reachable
# -------------------------------------------------------------------------------------------

# Nine EMS-side paths (CONTEXT.md § "EMS-side sources, with their measured publication state")
# plus the two Hayes-side registry paths CONTEXT.md measures (D15-09's real source ledger).
_REAL_SOURCE_LEDGER_PATHS: Final[tuple[tuple[str, Path], ...]] = (
    ("registry/control_catalog.yaml", _EMS_ROOT),
    ("registry/wave2d/scope.json", _EMS_ROOT),
    ("registry/control_scope_registry.yaml", _EMS_ROOT),
    ("registry/archive_assessment_applicability_authority.json", _EMS_ROOT),
    ("registry/adjudication_rules.json", _EMS_ROOT),
    ("registry/policy_decisions.json", _EMS_ROOT),
    ("registry/real_repository_onboarding_pilot_authority.json", _EMS_ROOT),
    ("registry/real_repository_onboarding_pilot_execution_prerequisites.json", _EMS_ROOT),
    ("config/license_compliance_policy.draft.yaml", _EMS_ROOT),
    ("registry/wave2d_evaluator_registry_v1_5.json", _HAYES_ROOT),
    ("registry/wave2d_evaluator_registry_v1_8_draft.json", _HAYES_ROOT),
)


def test_the_activated_partition_is_empty_over_the_real_source_ledger():
    """D15-09: no path in the real EMS/Hayes source ledger classifies `ACTIVATED` today. This
    test is meaningless alone -- nothing in the real ledger below can trigger `ACTIVATED` either
    way, so a classifier with its `ACTIVATED` branch entirely deleted would pass this test
    identically to a correct one. Its pairing,
    `test_the_classifier_can_reach_activated_given_a_published_activation_record`, is what proves
    the classifier is not structurally incapable of the state (15-RESEARCH.md Pitfall 3) -- delete
    one without the other and the deletion goes unnoticed."""
    assert _REAL_SOURCE_LEDGER_PATHS, "real source ledger derivation is empty -- vacuous derivation"

    if not _EMS_ROOT.exists():
        pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

    for path, repository_root in _REAL_SOURCE_LEDGER_PATHS:
        git_state = path_git_state(path, repository_root=repository_root)
        result = c.classify_from_git_state(path, git_state, activation_record=None)
        assert result["classification"] != c.ACTIVATED, (
            f"{path} classified ACTIVATED with no activation record supplied: {result}"
        )


def test_the_classifier_can_reach_activated_given_a_published_activation_record():
    """The non-vacuity leg `test_the_activated_partition_is_empty_over_the_real_source_ledger` is
    worthless without. Migrated to the CR-06/D15-19 API: a synthetic `activation_record` bound to
    this call's own `source_path`, with a genuinely `PUBLISHED` `activation_record_git_state`,
    reaches `ACTIVATED` for a source that git facts alone would already classify `PUBLISHED`
    (D15-19 option C). Degrading any one of the binding, the record's own git state, or a read
    failure on the source itself all fail back to a non-`ACTIVATED` result -- proving the predicate
    is neither too loose (any dict credited) nor bypassable by row 1's own precedence."""
    base_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    source_path = "registry/control_catalog.yaml"
    valid_record = {
        "activation_record_path": "generated/demo/activation_record.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": source_path,
    }

    positive = c.classify_source(
        **base_facts,
        activation_record=valid_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert positive["classification"] == c.ACTIVATED
    assert positive["reason"] == c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD

    # Degradation leg 1 -- missing activation_record_path falls back to PUBLISHED.
    missing_record_path = dict(valid_record)
    missing_record_path["activation_record_path"] = ""
    degraded_1 = c.classify_source(
        **base_facts,
        activation_record=missing_record_path,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert degraded_1["classification"] == c.PUBLISHED
    assert degraded_1["classification"] != c.ACTIVATED

    # Degradation leg 2 -- missing activated_source_path falls back to PUBLISHED (it no longer
    # matches this call's own source_path either).
    missing_target_path = dict(valid_record)
    missing_target_path["activated_source_path"] = ""
    degraded_2 = c.classify_source(
        **base_facts,
        activation_record=missing_target_path,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert degraded_2["classification"] == c.PUBLISHED
    assert degraded_2["classification"] != c.ACTIVATED

    # Degradation leg 3 -- a record whose own git state is untracked falls back to PUBLISHED. This
    # is the new meaning of "candidate-sourced" (D15-06/T-15-122): whether the record is published
    # is derived from its own measured git state, never its self-declared record_classification, so
    # the degradation now lives in the record's own git facts rather than in a self-declared field.
    record_own_state_untracked = {
        "exists": True,
        "tracked": False,
        "modified": False,
        "ignored": False,
        "provider_error": None,
        "path": "generated/demo/activation_record.json",
    }
    degraded_3 = c.classify_source(
        **base_facts,
        activation_record=valid_record,
        source_path=source_path,
        activation_record_git_state=record_own_state_untracked,
    )
    assert degraded_3["classification"] != c.ACTIVATED
    assert degraded_3["classification"] == c.PUBLISHED

    # Row 1's precedence over the activation branch: a read failure on the source itself still
    # wins even alongside a valid, validly-bound, validly-published activation record.
    failed_read_facts = dict(base_facts, read_failed=True)
    unresolved_result = c.classify_source(
        **failed_read_facts,
        activation_record=valid_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert unresolved_result["classification"] == c.UNRESOLVED
    assert unresolved_result["reason"] == c.SOURCE_READ_FAILED


# -------------------------------------------------------------------------------------------
# 15-REVIEW.md CR-06: the activation record is bound to the path it classifies, its
# "published" fact is derived from its own git state (never self-declared), and its placement
# relative to the CANDIDATE rows is exactly D15-19 (15-CONTEXT.md).
# -------------------------------------------------------------------------------------------

def _record_own_published_git_state(path: str) -> dict:
    """A record's own path reads PUBLISHED by git alone: tracked, clean, exists, not ignored, not
    draft-named -- with `"path"` echoing the exact path this state was measured for, matching
    `demo0_git_reader.path_git_state`'s own GC-WR-02-prerequisite echo (plan `15-20`).
    `published_activation_record`'s new `record_git_state.get("path") != activation_record_path`
    refusal (GC-WR-02, this plan) requires that binding, so every call site now builds its own
    state from its own `activation_record_path` through this helper rather than sharing one
    hard-coded dict with no `"path"` key at all."""
    return {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
        "path": path,
    }


def test_an_activation_record_for_another_path_never_activates_this_one():
    """T-15-121. A published activation record naming a path other than the one being classified
    must never activate this one -- path binding, not mere presence of a valid-shaped record."""
    record_for_another_path = {
        "activation_record_path": "generated/demo/activation_record.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": "registry/other.json",
    }

    published_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    mismatched = c.classify_source(
        **published_facts,
        activation_record=record_for_another_path,
        source_path="registry/control_catalog.yaml",
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert mismatched["classification"] != c.ACTIVATED, (
        f"a record naming registry/other.json activated registry/control_catalog.yaml: "
        f"{mismatched}"
    )
    assert mismatched["classification"] == c.PUBLISHED

    draft_git_state = {
        "exists": True,
        "tracked": False,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    draft_result = c.classify_from_git_state(
        "config/foo.draft.yaml",
        draft_git_state,
        activation_record=record_for_another_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert draft_result["classification"] == c.CANDIDATE
    assert draft_result["reason"] == c.SOURCE_DRAFT_NAMED


def test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record():
    """T-15-123. D15-11: absence and gitignore outrank even a validly-bound, validly-published
    activation record -- an activation record can never resurrect an unresolvable path."""
    record_for_this_path = {
        "activation_record_path": "generated/demo/activation_record.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": "registry/control_catalog.yaml",
    }

    absent_result = c.classify_source(
        exists=False,
        tracked=False,
        modified=False,
        ignored=False,
        draft_named=False,
        read_failed=False,
        activation_record=record_for_this_path,
        source_path="registry/control_catalog.yaml",
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert absent_result["classification"] == c.UNRESOLVED
    assert absent_result["reason"] == c.SOURCE_PATH_ABSENT

    ignored_result = c.classify_source(
        exists=True,
        tracked=False,
        modified=False,
        ignored=True,
        draft_named=False,
        read_failed=False,
        activation_record=record_for_this_path,
        source_path="registry/control_catalog.yaml",
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert ignored_result["classification"] == c.UNRESOLVED
    assert ignored_result["reason"] == c.SOURCE_PATH_GITIGNORED


def test_a_self_attested_activation_record_is_not_published_authority():
    """T-15-122. D15-06: `PUBLISHED` is a git fact, never a self-declaration. A record whose own
    `record_classification` says `PUBLISHED` but whose own path's *measured* git state is
    untracked, absent, or read-failed must never yield `ACTIVATED` -- and conversely a record
    that never carries `record_classification` at all still activates, given a genuinely
    PUBLISHED own git state, proving the key is not consulted either way."""
    published_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    source_path = "registry/control_catalog.yaml"

    self_attested_but_untracked = {
        "activation_record_path": "generated/demo/activation_record.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": source_path,
    }
    untracked_own_state = {
        "exists": True,
        "tracked": False,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    untracked_result = c.classify_source(
        **published_facts,
        activation_record=self_attested_but_untracked,
        source_path=source_path,
        activation_record_git_state=untracked_own_state,
    )
    assert untracked_result["classification"] != c.ACTIVATED
    assert untracked_result["classification"] == c.PUBLISHED

    absent_own_state = {
        "exists": False,
        "tracked": False,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    absent_result = c.classify_source(
        **published_facts,
        activation_record=self_attested_but_untracked,
        source_path=source_path,
        activation_record_git_state=absent_own_state,
    )
    assert absent_result["classification"] != c.ACTIVATED

    read_failed_own_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": "simulated read failure",
    }
    read_failed_result = c.classify_source(
        **published_facts,
        activation_record=self_attested_but_untracked,
        source_path=source_path,
        activation_record_git_state=read_failed_own_state,
    )
    assert read_failed_result["classification"] != c.ACTIVATED

    # The converse leg: no record_classification key at all, but the record's OWN path
    # genuinely reads PUBLISHED -- still activates, proving the self-declared key is never
    # consulted in either direction.
    no_self_declaration = {
        "activation_record_path": "generated/demo/activation_record.json",
        "activated_source_path": source_path,
    }
    activates_result = c.classify_source(
        **published_facts,
        activation_record=no_self_declaration,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert activates_result["classification"] == c.ACTIVATED
    assert activates_result["reason"] == c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD


def test_activation_precedence_matches_the_recorded_d15_19_ruling():
    """D15-19 (`15-CONTEXT.md`): a published activation record activates only what would
    otherwise classify `PUBLISHED`. None of the three `CANDIDATE` rows -- draft-named,
    untracked, tracked-but-modified -- may ever be raised to `ACTIVATED`, however validly the
    record names and publishes itself."""
    source_path = "registry/control_catalog.yaml"
    bound_record = {
        "activation_record_path": "generated/demo/activation_record.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": source_path,
    }

    draft_named_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": True,
        "read_failed": False,
    }
    draft_result = c.classify_source(
        **draft_named_facts,
        activation_record=bound_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert draft_result["classification"] == c.CANDIDATE
    assert draft_result["reason"] == c.SOURCE_DRAFT_NAMED

    untracked_facts = {
        "exists": True,
        "tracked": False,
        "modified": False,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    untracked_result = c.classify_source(
        **untracked_facts,
        activation_record=bound_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert untracked_result["classification"] == c.CANDIDATE
    assert untracked_result["reason"] == c.SOURCE_UNTRACKED

    modified_facts = {
        "exists": True,
        "tracked": True,
        "modified": True,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    modified_result = c.classify_source(
        **modified_facts,
        activation_record=bound_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert modified_result["classification"] == c.CANDIDATE
    assert modified_result["reason"] == c.SOURCE_TRACKED_BUT_MODIFIED

    published_facts = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "draft_named": False,
        "read_failed": False,
    }
    published_result = c.classify_source(
        **published_facts,
        activation_record=bound_record,
        source_path=source_path,
        activation_record_git_state=_record_own_published_git_state(
            "generated/demo/activation_record.json"
        ),
    )
    assert published_result["classification"] == c.ACTIVATED
    assert published_result["reason"] == c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD


# -------------------------------------------------------------------------------------------
# GC-WR-02 (pure layer): published_activation_record binds the record to its own confined path
# and its own measured git state, never a caller-fabricated one. D15-19's placement is
# re-verified above; nothing here changes it -- these three refusals fire strictly before
# published_activation_record ever reaches its own classify_from_git_state("published?") check.
# -------------------------------------------------------------------------------------------


# GC2-WR-01: every spelling of the source's own path that this platform or git resolves to the
# same file -- one leg per spelling named in 15-REVIEW-GAPCLOSURE-2.md's GC2-WR-01, plus the
# original exact-spelling leg. "title case" and "full upper case" are still repository-relative
# and still canonical in form (is_canonical_repository_path does not itself judge case) -- they
# are refused only by the separate casefold self-naming comparison.
_SELF_NAMING_SPELLINGS: Final[tuple[tuple[str, str], ...]] = (
    ("exact", "registry/control_catalog.yaml"),
    ("leading dot-slash", "./registry/control_catalog.yaml"),
    ("doubled separator", "registry//control_catalog.yaml"),
    ("interior dot segment", "registry/./control_catalog.yaml"),
    ("backslash separator", "registry\\control_catalog.yaml"),
    ("title case", "Registry/Control_Catalog.yaml"),
    ("full upper case", "REGISTRY/CONTROL_CATALOG.YAML"),
    ("trailing separator", "registry/control_catalog.yaml/"),
    ("trailing dot on the last segment", "registry/control_catalog.yaml."),
)


def test_an_activation_record_naming_itself_never_activates():
    """T-15-333 / GC2-WR-01. A record whose own `activation_record_path` names the same file as
    the `source_path` it claims to activate must never reach `ACTIVATED` -- a file cannot be its
    own activation authority, under any spelling of its own path or any letter case (self-naming
    is compared with `str.casefold()`, since this platform resolves paths case-insensitively). On
    the unfixed predicate, only the exact-spelling leg is refused (a raw string-equality check);
    every alternate spelling below reaches `ACTIVATED` instead, and the row falls back to
    `PUBLISHED`, which is what the source's own git facts already say on their own."""
    source_path = "registry/control_catalog.yaml"
    source_git_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    for label, spelling in _SELF_NAMING_SPELLINGS:
        self_naming_record = {
            "activation_record_path": spelling,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=self_naming_record,
            activation_record_git_state=_record_own_published_git_state(spelling),
        )
        assert result["classification"] != c.ACTIVATED, (
            f"self-naming spelling {label} ({spelling!r}) reached ACTIVATED as its own "
            f"activation record: {result}"
        )
        assert result["classification"] == c.PUBLISHED, (label, spelling, result)
        assert result["reason"] == c.SOURCE_COMMITTED_AND_CLEAN, (label, spelling, result)


# GC2-WR-01: a record naming a DIFFERENT file than the source, whose own path is not already in
# canonical form. None of these equal the source path, so the pre-fix self-naming check never
# fires for them -- only canonicalisation refuses them.
_NON_CANONICAL_RECORD_SPELLINGS: Final[tuple[tuple[str, str], ...]] = (
    ("leading dot-slash", "./records/activation.json"),
    ("doubled separator", "records//activation.json"),
    ("interior dot segment", "records/./activation.json"),
    ("backslash", "records\\activation.json"),
    ("trailing separator", "records/activation.json/"),
    ("trailing dot", "records/activation.json."),
    ("trailing space", "records/activation.json "),
    ("colon stream suffix", "records/activation.json:stream"),
    ("short-name first segment", "RECORD~1/activation.json"),
)


def test_a_non_canonical_activation_record_path_never_activates():
    """GC2-WR-01. A record naming a *different* file than the source it claims to activate must
    still be refused when its own `activation_record_path` is not already in canonical form --
    refuse, not normalise (developer ruling 2026-09-10, verbatim "Refuse, don't normalise
    (Recommended)", `.planning/STATE.md` section Decisions, entry "Round-3 planner choices
    confirmed"). On the unfixed predicate, nothing canonicalises `activation_record_path` at all,
    and none of these spellings equals the source path either (this record names a different
    file), so every leg reaches `ACTIVATED`.

    It also carries a source-side leg: canonical-or-refuse applies to `source_path` too (the
    ruling's "canonicalise both paths"), so even a properly bound, canonical record naming a
    non-canonical spelling of the source as its `activated_source_path` -- where that same
    non-canonical spelling is also the path actually being classified -- is refused."""
    source_path = "registry/control_catalog.yaml"
    source_git_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    for label, spelling in _NON_CANONICAL_RECORD_SPELLINGS:
        record = {
            "activation_record_path": spelling,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=record,
            activation_record_git_state=_record_own_published_git_state(spelling),
        )
        assert result["classification"] != c.ACTIVATED, (
            f"non-canonical record path spelling {label} ({spelling!r}) reached ACTIVATED: "
            f"{result}"
        )
        assert result["classification"] == c.PUBLISHED, (label, spelling, result)
        assert result["reason"] == c.SOURCE_COMMITTED_AND_CLEAN, (label, spelling, result)

    # Source-side leg: both the record's claimed activated_source_path and the path actually
    # being classified are the SAME non-canonical spelling.
    non_canonical_source = "./registry/control_catalog.yaml"
    bound_record = {
        "activation_record_path": "records/activation.json",
        "record_classification": c.PUBLISHED,
        "activated_source_path": non_canonical_source,
    }
    source_side_result = c.classify_from_git_state(
        non_canonical_source,
        source_git_state,
        activation_record=bound_record,
        activation_record_git_state=_record_own_published_git_state("records/activation.json"),
    )
    assert source_side_result["classification"] != c.ACTIVATED, (
        f"a non-canonical source_path spelling reached ACTIVATED: {source_side_result}"
    )
    assert source_side_result["classification"] == c.PUBLISHED, source_side_result
    assert source_side_result["reason"] == c.SOURCE_COMMITTED_AND_CLEAN, source_side_result


# GC2-WR-01 false-positive control: canonical record paths, not the source (compared
# case-insensitively), must still activate -- the new refusal is not a blanket refusal.
_CANONICAL_RECORD_POSITIVE_CONTROL: Final[tuple[tuple[str, str], ...]] = (
    ("title case, canonical", "Records/Activation.json"),
    ("lower case, canonical", "records/activation.json"),
    ("leading-dot directory, canonical", ".github/activation.json"),
)


def test_a_canonical_record_path_in_another_case_still_activates():
    """GC2-WR-01 false-positive control. A record whose own path is already canonical, and is not
    the source (compared case-insensitively), still activates a committed, clean source bound to
    it -- the new refusal is not a blanket refusal of every alternate spelling, only the ones that
    resolve to the same file as the source or are not in canonical form at all. Must pass both
    before and after the fix -- this test's own legs never touch the self-naming or
    canonicalisation refusals."""
    source_path = "registry/control_catalog.yaml"
    source_git_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    for label, record_path in _CANONICAL_RECORD_POSITIVE_CONTROL:
        record = {
            "activation_record_path": record_path,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=record,
            activation_record_git_state=_record_own_published_git_state(record_path),
        )
        assert result["classification"] == c.ACTIVATED, (label, record_path, result)
        assert result["reason"] == c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD, (
            label,
            record_path,
            result,
        )


# GC2-WR-01: is_canonical_repository_path's own pinned table. Covers every non-canonical spelling
# named above as False, every canonical form named above as True, plus a `..`-escaping, absolute,
# and drive-anchored path (already refused by is_repository_relative_path, re-asserted here), and
# a non-str / empty / NUL-carrying path as False.
_CANONICAL_REPOSITORY_PATH_TABLE: Final[tuple[tuple[object, bool], ...]] = (
    ("registry/control_catalog.yaml", True),
    ("records/activation.json", True),
    ("Records/Activation.json", True),
    (".github/activation.json", True),
    ("a.json", True),
    ("./registry/control_catalog.yaml", False),
    ("registry//control_catalog.yaml", False),
    ("registry/./control_catalog.yaml", False),
    ("registry\\control_catalog.yaml", False),
    ("registry/control_catalog.yaml/", False),
    ("registry/control_catalog.yaml.", False),
    ("records/activation.json ", False),
    ("records/activation.json:stream", False),
    ("RECORD~1/activation.json", False),
    ("registry/../control_catalog.yaml", False),
    ("/abs/path.json", False),
    ("C:/abs/path.json", False),
    (None, False),
    (123, False),
    ("", False),
    ("a\x00b.json", False),
)


def test_the_canonical_repository_path_predicate_is_pinned():
    """GC2-WR-01. `is_canonical_repository_path` is a new API this plan adds, so a pre-fix
    behavioural RED does not exist for it (an `AttributeError` on a missing symbol is never
    recorded as a RED, per the binding overrides) -- Task 1 Step D instead records the neutralised
    control: with the classifier's own `is_canonical_repository_path` module attribute
    monkeypatched to `is_repository_relative_path`, this same table fails, because
    `is_repository_relative_path` accepts every non-canonical-but-still-relative spelling this
    table refuses."""
    for candidate, expected in _CANONICAL_REPOSITORY_PATH_TABLE:
        assert c.is_canonical_repository_path(candidate) is expected, (candidate, expected)


def test_an_activation_record_path_outside_the_repository_never_activates():
    """T-15-334. `activation_record_path` was never checked for repository-relativity
    (`published_activation_record`'s own review-cited residual, GC-WR-02), unlike WR-08's reader.
    A `..`-escaping path, a POSIX-absolute path, a Windows drive anchor, a UNC root, and a NUL byte
    must all be refused -- never reaching `ACTIVATED` -- even when the record is otherwise validly
    bound and its self-reported git state is PUBLISHED-shaped."""
    source_path = "registry/control_catalog.yaml"
    source_git_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    for escaping_path in (
        "../../outside.json",
        "/abs/record.json",
        "C:/record.json",
        "\\\\server\\share\\r.json",
        "a\x00b.json",
    ):
        record = {
            "activation_record_path": escaping_path,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=record,
            activation_record_git_state=_record_own_published_git_state(escaping_path),
        )
        assert result["classification"] != c.ACTIVATED, (
            f"escaping record path {escaping_path!r} reached ACTIVATED: {result}"
        )
        assert result["classification"] == c.PUBLISHED, (
            f"escaping record path {escaping_path!r} did not fall back to PUBLISHED: {result}"
        )


def test_an_activation_record_git_state_measured_for_another_path_never_activates():
    """T-15-335. A git state that is not measured for the record's own `activation_record_path` --
    either carrying no `"path"` key at all (the reviewer's original CR-06 probe shape,
    `gc_probe_a.py`) or carrying a different path's -- is not that record's own git fact, and must
    never activate the source it claims to bind."""
    source_path = "registry/control_catalog.yaml"
    source_git_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    record_path = "no/such/record.json"
    record = {
        "activation_record_path": record_path,
        "record_classification": c.PUBLISHED,
        "activated_source_path": source_path,
    }

    no_path_key_state = {
        "exists": True,
        "tracked": True,
        "modified": False,
        "ignored": False,
        "provider_error": None,
    }
    no_path_result = c.classify_from_git_state(
        source_path,
        source_git_state,
        activation_record=record,
        activation_record_git_state=no_path_key_state,
    )
    assert no_path_result["classification"] != c.ACTIVATED, (
        f"a record git state carrying no 'path' key at all reached ACTIVATED: {no_path_result}"
    )
    assert no_path_result["classification"] == c.PUBLISHED

    other_path_state = dict(no_path_key_state, path="some/other.json")
    other_path_result = c.classify_from_git_state(
        source_path,
        source_git_state,
        activation_record=record,
        activation_record_git_state=other_path_state,
    )
    assert other_path_result["classification"] != c.ACTIVATED, (
        f"a record git state measured for 'some/other.json' activated {record_path!r}: "
        f"{other_path_result}"
    )
    assert other_path_result["classification"] == c.PUBLISHED


# The agreement table backing test_the_classifier_and_reader_agree_on_repository_relative_paths --
# relative files/nested paths, `..` at the start/middle/via a backslash, a leading `/` and `\`, a
# drive anchor and a UNC root, and the empty string / None / 123 / a NUL byte / "./a".
_REPOSITORY_RELATIVE_PATH_TABLE: Final[tuple[object, ...]] = (
    "registry/control_catalog.yaml",
    "a/b/c.json",
    "../outside.json",
    "a/../b.json",
    "a\\..\\b.json",
    "/abs/path.json",
    "\\abs\\path.json",
    "C:/abs/path.json",
    "\\\\server\\share\\path.json",
    "",
    None,
    123,
    "a\x00b.json",
    "./a",
)


def test_the_classifier_and_reader_agree_on_repository_relative_paths():
    """GC-WR-02 pure-layer drift guard, T-15-334. `is_repository_relative_path` is declared a
    pure copy of `demo0_git_reader._path_is_repository_relative` as left by plan `15-20`'s
    GC-IN-01 NUL-byte refusal; this table proves the copy has not drifted, across 14 inputs.
    Because `is_repository_relative_path` is new in this plan, a pre-fix RED here would be an
    `AttributeError` on a missing symbol, not a behavioural failure -- Step D instead
    monkeypatches the new function to always return `True` and observes this test fail."""
    for candidate in _REPOSITORY_RELATIVE_PATH_TABLE:
        classifier_result = c.is_repository_relative_path(candidate)
        reader_result = demo0_git_reader._path_is_repository_relative(candidate)
        assert classifier_result == reader_result, (
            f"{candidate!r} disagreed between classifier ({classifier_result}) and reader "
            f"({reader_result})"
        )


# -------------------------------------------------------------------------------------------
# Plan 15-03, Task 1: AUTH-02's RED-first mandate -- eligibility_authority_admission
# -------------------------------------------------------------------------------------------


def test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible():
    """AUTH-02's second half, driven against D15-10's two real untracked EMS onboarding files --
    a real candidate source offering a real authority definition, not a staged fixture. This test
    is written against the *final* intended behaviour of `eligibility_authority_admission`, not
    against the permissive stand-in Task 1 leaves in place; it is expected to FAIL while that
    stand-in is the only implementation, and that failure is the RED capture
    `15-RED-OBSERVATIONS.md` records verbatim."""
    if not _EMS_ROOT.exists():
        pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

    for path in (
        "registry/real_repository_onboarding_pilot_authority.json",
        "registry/real_repository_onboarding_pilot_execution_prerequisites.json",
    ):
        git_state = path_git_state(path, repository_root=_EMS_ROOT)
        if git_state["provider_error"] is not None:
            pytest.skip(f"../ems read failed for {path}: {git_state['provider_error']}")

        classified = c.classify_from_git_state(path, git_state)
        assert classified["classification"] == c.CANDIDATE, (
            f"{path} classified {classified['classification']!r}, expected CANDIDATE -- D15-10's "
            "fixture is no longer a candidate source, this test's premise no longer holds"
        )

        admission = c.eligibility_authority_admission(
            classified["classification"], source_path=path
        )
        assert admission["admitted"] is False, (
            f"{path} was admitted as eligibility authority despite classifying CANDIDATE: "
            f"{admission}"
        )
        assert isinstance(admission["refusal_reason"], str) and admission["refusal_reason"], (
            f"{path} carried no non-empty refusal_reason: {admission}"
        )
        assert path in admission["refusal_reason"], (
            f"{path}'s refusal_reason does not name the source path: {admission}"
        )


def test_an_unresolved_source_is_refused_with_its_own_distinct_reason():
    """D15-11: an UNRESOLVED source is refused too, with its own distinct reason from the
    CANDIDATE arm. Conflating the two would violate D15-11's own stated reason for existing."""
    path = "registry/some_unresolved_source.json"
    candidate_admission = c.eligibility_authority_admission(c.CANDIDATE, source_path=path)
    unresolved_admission = c.eligibility_authority_admission(c.UNRESOLVED, source_path=path)

    assert candidate_admission["admitted"] is False
    assert unresolved_admission["admitted"] is False
    assert candidate_admission["refusal_reason"] != unresolved_admission["refusal_reason"]
    assert path in candidate_admission["refusal_reason"]
    assert path in unresolved_admission["refusal_reason"]
    assert candidate_admission["refusal_reason"].startswith(c.AUTHORITY_REFUSED_CANDIDATE_SOURCE)
    assert unresolved_admission["refusal_reason"].startswith(
        c.AUTHORITY_REFUSED_UNRESOLVED_SOURCE
    )


def test_a_published_source_is_admitted_so_the_gate_is_not_an_always_refuse_detector():
    """The non-vacuity leg, its own adjacent function. Without it a gate hard-wired to
    `admitted=False` would satisfy every other test in this plan."""
    path = "registry/control_catalog.yaml"
    for classification in (c.PUBLISHED, c.ACTIVATED):
        admission = c.eligibility_authority_admission(classification, source_path=path)
        assert admission["admitted"] is True, (
            f"{classification} was refused instead of admitted: {admission}"
        )
        assert admission["refusal_reason"] is None


def test_an_unknown_classification_value_is_refused_not_admitted():
    """`"PROVISIONAL"` and `"APPROVED"` are the real EMS-side `classification_status` values D15-06
    keeps as a separate field; this test pins that they can never be mistaken for a publication
    classification and admitted by accident."""
    path = "registry/control_catalog.yaml"
    for bogus in ("PROVISIONAL", "APPROVED", "", None):
        admission = c.eligibility_authority_admission(bogus, source_path=path)
        assert admission["admitted"] is False, f"{bogus!r} was admitted: {admission}"
        assert admission["refusal_reason"].startswith(
            c.AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION
        )
        assert path in admission["refusal_reason"]


def test_the_admission_gate_reads_its_admissible_set_from_the_declared_constant(monkeypatch):
    """If the function carried a duplicated inline literal instead of reading
    `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`, this test could not fire -- which is exactly what it
    exists to detect."""
    monkeypatch.setattr(c, "ADMISSIBLE_AUTHORITY_CLASSIFICATIONS", frozenset())
    admission = c.eligibility_authority_admission(c.PUBLISHED, source_path="registry/x.json")
    assert admission["admitted"] is False, (
        f"PUBLISHED was still admitted after ADMISSIBLE_AUTHORITY_CLASSIFICATIONS was emptied -- "
        f"the function is not reading the declared constant: {admission}"
    )


def test_the_admission_gate_refuses_an_unnamed_or_non_string_source():
    """WR-02: an empty, whitespace-only, `None`, or non-`str` `source_path` must be refused with
    `AUTHORITY_REFUSED_UNNAMED_SOURCE` rather than admitted (an empty path is silently admissible
    today) -- and a non-`str` or unhashable `classification` must be refused with
    `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION` rather than raising `TypeError` from `in
    frozenset`."""
    for bogus_path in ("", "   ", None, 5):
        admission = c.eligibility_authority_admission(c.PUBLISHED, source_path=bogus_path)
        assert admission["admitted"] is False, (
            f"source_path={bogus_path!r} with classification PUBLISHED was admitted: {admission}"
        )
        assert admission["refusal_reason"].startswith(c.AUTHORITY_REFUSED_UNNAMED_SOURCE), (
            f"source_path={bogus_path!r} was refused for the wrong reason: {admission}"
        )

    valid_path = "registry/control_catalog.yaml"
    for bogus_classification in (["PUBLISHED"], None, 1):
        admission = c.eligibility_authority_admission(
            bogus_classification, source_path=valid_path
        )
        assert admission["admitted"] is False, (
            f"classification={bogus_classification!r} was admitted: {admission}"
        )
        assert admission["refusal_reason"].startswith(
            c.AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION
        ), f"classification={bogus_classification!r} was refused for the wrong reason: {admission}"
