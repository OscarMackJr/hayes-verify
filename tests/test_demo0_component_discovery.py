"""Pin `src/hayes_verify/demo0_component_discovery.py`'s declare/discover/pin shape both ways --
narrowed and widened drift, ambiguity, folded-into-sibling, and a failed search -- so the
component inventory never silently reports a wrong answer for lack of a test that could catch it.

Plan `15-06` Task 3. Each test names the gate it is: `::test_all_seventeen_declared_components_
resolve_to_a_declared_status` (the sum-to-17 coverage gate), `::test_the_component_discovery_pin_
is_not_vacuous` (the four-leg drift gate: narrowed, widened, moved, matched-pair),
`::test_a_signature_matching_two_paths_is_ambiguous_not_a_vacuous_first_match` (T-15-12),
`::test_a_failed_search_is_unresolved_and_never_absent` (T-15-48),
`::test_a_zero_match_search_records_what_it_searched_for` (T-15-13),
`::test_every_search_space_is_non_empty_before_a_zero_match_is_reported` (T-15-49),
`::test_the_declared_table_is_not_derived_from_a_discovery_pass` (T-15-46).
"""

from __future__ import annotations

import inspect
from pathlib import Path

from hayes_verify import demo0_component_discovery

_REPO_ROOT: Path = Path(__file__).resolve().parents[1]


def test_all_seventeen_declared_components_resolve_to_a_declared_status() -> None:
    """T-15-49's coverage half, and the primary positive-path gate. `len(...) == 17` and the
    `spec_item` values are exactly `1..17` with no gap or repeat -- a table that silently lost an
    entry must fail loudly here, not report 16 clean results. The `sum(status_counts.values()) ==
    17` assertion is what catches a component silently skipped rather than resolved: a status
    outside `COMPONENT_STATUSES`, or a component dropped from the results tuple entirely, both
    break this sum."""
    assert len(demo0_component_discovery.DECLARED_COMPONENTS) == 17
    spec_items = tuple(c.spec_item for c in demo0_component_discovery.DECLARED_COMPONENTS)
    assert spec_items == tuple(range(1, 18)), spec_items

    result = demo0_component_discovery.discover_all_components(repository_root=_REPO_ROOT)
    assert len(result["components"]) == 17
    for component in result["components"]:
        assert component["status"] in demo0_component_discovery.COMPONENT_STATUSES, component
    assert sum(result["status_counts"].values()) == 17, result["status_counts"]


def test_the_component_discovery_pin_is_not_vacuous() -> None:
    """T-15-47's enforcing check, in its own adjacent function per this repository's house rule
    (`tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_discovery_pin_is_not_
    vacuous` is the template). Four legs, driving `component_discovery_drift` over synthetic dicts
    and touching no filesystem: a narrowed *discovered* map reports exactly the dropped name
    missing and nothing unexpected; a widened one reports exactly the added name unexpected and
    nothing missing; a same-names-different-path map reports the component in `moved` with both
    paths and empty `missing`/`unexpected`; a matched-pair map reports all three empty -- the leg
    proving the comparison is not an always-fails detector."""
    expected = {"alpha": "path/alpha.py", "beta": "path/beta.py", "gamma": "path/gamma.py"}

    narrowed = {"alpha": "path/alpha.py", "beta": "path/beta.py"}
    missing, unexpected, moved = demo0_component_discovery.component_discovery_drift(
        narrowed, expected
    )
    assert missing == frozenset({"gamma"}), sorted(missing)
    assert unexpected == frozenset(), sorted(unexpected)
    assert moved == {}, moved

    widened = dict(expected, delta="path/delta.py")
    missing, unexpected, moved = demo0_component_discovery.component_discovery_drift(
        widened, expected
    )
    assert missing == frozenset(), sorted(missing)
    assert unexpected == frozenset({"delta"}), sorted(unexpected)
    assert moved == {}, moved

    moved_map = {"alpha": "path/alpha.py", "beta": "path/moved_beta.py", "gamma": "path/gamma.py"}
    missing, unexpected, moved = demo0_component_discovery.component_discovery_drift(
        moved_map, expected
    )
    assert missing == frozenset(), sorted(missing)
    assert unexpected == frozenset(), sorted(unexpected)
    assert moved == {"beta": ("path/beta.py", "path/moved_beta.py")}, moved

    missing, unexpected, moved = demo0_component_discovery.component_discovery_drift(
        dict(expected), expected
    )
    assert (missing, unexpected, moved) == (frozenset(), frozenset(), {})


def test_a_signature_matching_two_paths_is_ambiguous_not_a_vacuous_first_match() -> None:
    """T-15-12's enforcing check, and the `signature_ambiguous` arm's own non-vacuity leg. Without
    this leg the ambiguity arm is unoccupied by the real 17-component table and therefore
    unfalsifiable -- the same vacuity shape as the `ACTIVATED` partition in plan `15-02`. A
    deliberately loose `filename` glob against `schemas/*.schema.json` (16 real files measured in
    this tree, all matching) drives `discover_component` to the ambiguous arm rather than a silent
    first match."""
    declaration = demo0_component_discovery.ComponentDeclaration(
        spec_item=-1,
        spec_phrase="synthetic ambiguous component (test-only, not one of the 17)",
        signature_kind="filename",
        signature=demo0_component_discovery.Signature(
            filename_glob="*.schema.json", filename_dirs=("schemas",)
        ),
        cardinality="one",
        declared_paths=(),
        folded_into=None,
        notes="synthetic, exercises the signature_ambiguous arm against the real tree",
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.SIGNATURE_AMBIGUOUS
    assert len(result["discovered_paths"]) >= 2, result["discovered_paths"]


def test_a_failed_search_is_unresolved_and_never_absent(monkeypatch) -> None:
    """T-15-48's enforcing check -- the Claude's-Discretion ruling made falsifiable. Monkeypatches
    one resolver to raise `OSError` and confirms `discover_component` converts the raise into
    `search_error` + `status == "unresolved"`, never `"absent"`."""

    def _raise(_signature, _repository_root):
        raise OSError("synthetic read failure for T-15-48")

    monkeypatch.setitem(demo0_component_discovery._RESOLVERS, "module_symbol", _raise)

    declaration = next(
        decl
        for decl in demo0_component_discovery.DECLARED_COMPONENTS
        if decl.signature_kind == "module_symbol"
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.UNRESOLVED
    assert result["search_error"], "search_error must be a non-empty string on a failed search"
    assert result["status"] != demo0_component_discovery.ABSENT


def test_a_zero_match_search_records_what_it_searched_for() -> None:
    """T-15-13's enforcing check. SC4's "genuinely absent rather than assumed" has no executable
    meaning if an absence carries no record of the search. For every real result whose status is
    `absent`, `search_commands` must be non-empty. Component 9 (AA4 live evaluator) is absent on
    the real tree (see `15-COMPONENT-INVENTORY.md` § 1), so this arm is exercised without needing
    a synthetic fallback -- but the fallback is written anyway, matching the plan's own
    instruction, so the test keeps exercising the arm even if the real tree ever changes."""
    result = demo0_component_discovery.discover_all_components(repository_root=_REPO_ROOT)
    absent_results = [
        c for c in result["components"] if c["status"] == demo0_component_discovery.ABSENT
    ]

    if not absent_results:
        declaration = demo0_component_discovery.ComponentDeclaration(
            spec_item=-2,
            spec_phrase="synthetic unmatchable component (test-only, not one of the 17)",
            signature_kind="filename",
            signature=demo0_component_discovery.Signature(
                filename_glob="*.this-extension-matches-nothing-anywhere",
                filename_dirs=("schemas",),
            ),
            cardinality="one",
            declared_paths=(),
            folded_into=None,
            notes="synthetic, exercises the absent arm's own non-vacuity leg",
        )
        synthetic = demo0_component_discovery.discover_component(
            declaration, repository_root=_REPO_ROOT
        )
        assert synthetic["status"] == demo0_component_discovery.ABSENT
        absent_results = [synthetic]

    for row in absent_results:
        assert row["search_commands"], (
            f"component {row['spec_item']} recorded absent with no search_commands"
        )


def test_every_search_space_is_non_empty_before_a_zero_match_is_reported() -> None:
    """T-15-49's enforcing check, plus the per-resolver house vacuous-derivation guard Task 2
    requires. Drives each declared component's own resolver directly against the real tree and
    asserts it returns a non-empty `search_commands` with no `search_error` -- the internal
    `assert files, "... -- vacuous derivation"` guards inside every `_resolve_*` function would
    themselves raise `AssertionError` (failing this test) if any resolver's enumerated search
    space were empty while still trying to report a zero-match result."""
    for declaration in demo0_component_discovery.DECLARED_COMPONENTS:
        resolver = demo0_component_discovery._RESOLVERS[declaration.signature_kind]
        paths, search_error, search_commands = resolver(declaration.signature, _REPO_ROOT)
        assert search_error is None, f"component {declaration.spec_item}: {search_error}"
        assert search_commands, f"component {declaration.spec_item} recorded no search_commands"
        del paths  # not asserted here -- discover_component's own status logic covers this


def test_the_declared_table_is_not_derived_from_a_discovery_pass() -> None:
    """T-15-46's enforcing check. A table generated from a first discovery run would pin a
    derivation to itself, proving nothing (`tests/test_portfolio_enforced_claim_gate.py`'s own
    words for the identical discipline). Structural check: the module source, from its own top
    down to the `DECLARED_COMPONENTS` assignment, must contain no call to `discover_component`,
    `discover_all_components`, or any `_resolve_*` function."""
    source = inspect.getsource(demo0_component_discovery)
    marker = "DECLARED_COMPONENTS: Final[tuple[ComponentDeclaration, ...]] = ("
    assert marker in source, "the DECLARED_COMPONENTS assignment's literal text drifted"
    prefix = source[: source.index(marker)]

    forbidden_calls = (
        "discover_component(",
        "discover_all_components(",
        "_resolve_module_symbol(",
        "_resolve_schema_id(",
        "_resolve_registry_key(",
        "_resolve_directory_shape(",
        "_resolve_file_content(",
        "_resolve_filename(",
        "_resolve_source_token(",
    )
    for call in forbidden_calls:
        assert call not in prefix, (
            f"found a call to {call} above the DECLARED_COMPONENTS assignment"
        )
