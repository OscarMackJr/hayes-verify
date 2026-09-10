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
import os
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
    asserts it returns a non-empty `search_commands` with no `search_error` -- every `_resolve_*`
    function returns an explicit `SEARCH_SPACE_EMPTY`-prefixed `search_error` (checked, not
    asserted, so it survives `-O`) if its own enumerated search space is empty; a non-`None`
    `search_error` here would mean the real tree's search space collapsed to empty, which this
    test would catch immediately (WR-09 / T-15-183)."""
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


# ---- WR-09 (gap-closure plan 15-14): read failures are unresolved, never absent, never a crash ---


def test_an_unreadable_symbol_file_is_unresolved_not_absent(monkeypatch) -> None:
    """T-15-181's enforcing check. `_defines_symbol` on a path whose read raises `OSError` must
    propagate the exception -- not swallow it and report "does not define" -- so a component whose
    canonical file happens to be unreadable is never silently recorded `absent`. Only the one
    target path is made to fail; every other file this run touches reads normally, so the fixture
    proves the propagation, not a blanket outage."""
    target = (_REPO_ROOT / "src" / "hayes_verify" / "orchestration.py").resolve()
    original_read_text = Path.read_text

    def _flaky_read_text(self, *args, **kwargs):
        if self.resolve() == target:
            raise OSError("synthetic unreadable file for WR-09")
        return original_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _flaky_read_text)

    declaration = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 2
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.UNRESOLVED
    assert result["search_error"], "search_error must be a non-empty string on a failed read"
    assert result["status"] != demo0_component_discovery.ABSENT


def test_a_non_utf8_file_is_unresolved_not_a_crash(tmp_path, monkeypatch) -> None:
    """T-15-182's enforcing check, two legs. Leg A mirrors
    `test_a_failed_search_is_unresolved_and_never_absent`'s existing `_RESOLVERS` monkeypatch, but
    raises `UnicodeDecodeError` instead of `OSError`, proving `discover_component`'s own catch
    widened beyond `OSError`. Leg B drives a real non-UTF-8 file through the `source_token`
    resolver against a synthetic `tmp_path` tree, so the propagation is proven against an actual
    decode failure, not only a monkeypatched one."""

    def _raise(_signature, _repository_root):
        raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "synthetic invalid byte for WR-09")

    monkeypatch.setitem(demo0_component_discovery._RESOLVERS, "schema_id", _raise)
    declaration = next(
        decl
        for decl in demo0_component_discovery.DECLARED_COMPONENTS
        if decl.signature_kind == "schema_id"
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.UNRESOLVED
    assert result["search_error"], "search_error must be a non-empty string on a decode failure"
    assert result["status"] != demo0_component_discovery.ABSENT

    src_dir = tmp_path / "src" / "hayes_verify"
    src_dir.mkdir(parents=True)
    (src_dir / "bad_encoding.py").write_bytes(b"\xff\xfe marker in bytes that are not utf-8")
    synthetic = demo0_component_discovery.ComponentDeclaration(
        spec_item=-3,
        spec_phrase="synthetic non-utf8 component (test-only, not one of the 17)",
        signature_kind="source_token",
        signature=demo0_component_discovery.Signature(
            token="marker", token_dirs=("src/hayes_verify",)
        ),
        cardinality="one",
        declared_paths=(),
        folded_into=None,
        notes="synthetic, exercises the non-utf8 read-failure arm against a scratch tree",
    )
    synthetic_result = demo0_component_discovery.discover_component(
        synthetic, repository_root=tmp_path
    )
    assert synthetic_result["status"] == demo0_component_discovery.UNRESOLVED
    assert synthetic_result["search_error"], "search_error must be set on a real decode failure"
    assert synthetic_result["status"] != demo0_component_discovery.ABSENT


def test_an_unreadable_folded_sibling_is_unresolved_not_absent(monkeypatch) -> None:
    """T-15-181's second enforcing check. Component 3 (onboarding/current-policy applicability)
    folds into component 2 (orchestration). Component 2's own resolution reads
    `orchestration.py` once (to confirm it defines the symbol); the folded-sibling check reads it
    again to test for the folded token. Only that *second* read is made to fail, so the sibling's
    own resolution still succeeds and the failure is isolated to the folded-sibling check itself."""
    target = (_REPO_ROOT / "src" / "hayes_verify" / "orchestration.py").resolve()
    original_read_text = Path.read_text
    calls = {"n": 0}

    def _flaky_read_text(self, *args, **kwargs):
        if self.resolve() == target:
            calls["n"] += 1
            if calls["n"] > 1:
                raise OSError("synthetic unreadable sibling for WR-09")
        return original_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _flaky_read_text)

    declaration = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 3
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.UNRESOLVED
    assert result["search_error"], "search_error must name the unreadable sibling"
    assert "orchestration.py" in result["search_error"]
    assert result["status"] != demo0_component_discovery.ABSENT


def test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved(
    monkeypatch,
) -> None:
    """GC-WR-03 leg 1's enforcing check (15-REVIEW-GAPCLOSURE.md). Component 3 (onboarding/
    current-policy applicability) folds into component 2 (orchestration). Before this fix, the
    fold branch only proceeds into the token check when the sibling's own status is `found` or
    `moved`; anything else -- including a sibling that is itself `unresolved` or
    `signature_ambiguous` -- silently falls through to `absent`, exactly the read-failure-as-
    absence collapse D15-11 and the Claude's-Discretion ruling in `15-CONTEXT.md` forbid. Two
    legs, both driving component 3's own discovery, neither touching component 3's own primary
    search (its `source_token` resolver already excludes `orchestration.py` from its own reads).

    Leg (a): `Path.read_text` raises `OSError` on every read of `orchestration.py`, so component
    2's own resolution (which reads `orchestration.py` to confirm it defines `run_evaluation`)
    itself fails and reports `unresolved`.

    Leg (b): a wrapper around `discover_component` intercepts only the recursive call for spec
    item 2 and fabricates a `signature_ambiguous` result, delegating to the real function for
    every other call -- including the outer call this test itself makes for spec item 3.
    """
    declaration_3 = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 3
    )

    # Leg (a): the sibling's own search fails outright (OSError on every orchestration.py read).
    target = (_REPO_ROOT / "src" / "hayes_verify" / "orchestration.py").resolve()
    original_read_text = Path.read_text

    def _always_raise(self, *args, **kwargs):
        if self.resolve() == target:
            raise OSError("synthetic unreadable sibling for GC-WR-03 leg (a)")
        return original_read_text(self, *args, **kwargs)

    with monkeypatch.context() as m:
        m.setattr(Path, "read_text", _always_raise)
        result_a = demo0_component_discovery.discover_component(
            declaration_3, repository_root=_REPO_ROOT
        )
    assert result_a["status"] == demo0_component_discovery.UNRESOLVED, result_a
    assert result_a["search_error"], "search_error must name the unresolved sibling"
    assert "spec item 2" in result_a["search_error"], result_a["search_error"]
    assert "unresolved" in result_a["search_error"], result_a["search_error"]
    assert result_a["status"] != demo0_component_discovery.ABSENT

    # Leg (b): the sibling's own search succeeds, but its result is signature_ambiguous.
    original_discover_component = demo0_component_discovery.discover_component

    def _ambiguous_for_spec_item_two(decl, *, repository_root):
        real_result = original_discover_component(decl, repository_root=repository_root)
        if decl.spec_item == 2:
            return dict(
                real_result,
                status=demo0_component_discovery.SIGNATURE_AMBIGUOUS,
                search_error=None,
            )
        return real_result

    with monkeypatch.context() as m:
        m.setattr(demo0_component_discovery, "discover_component", _ambiguous_for_spec_item_two)
        result_b = demo0_component_discovery.discover_component(
            declaration_3, repository_root=_REPO_ROOT
        )
    assert result_b["status"] == demo0_component_discovery.UNRESOLVED, result_b
    assert result_b["search_error"], "search_error must name the ambiguous sibling"
    assert "spec item 2" in result_b["search_error"], result_b["search_error"]
    assert "signature_ambiguous" in result_b["search_error"], result_b["search_error"]
    assert result_b["status"] != demo0_component_discovery.ABSENT



def test_an_unreadable_directory_makes_the_search_unresolved_not_absent(
    tmp_path, monkeypatch
) -> None:
    """GC-WR-03 leg 2's enforcing check (15-REVIEW-GAPCLOSURE.md). `pathlib.rglob` silently skips
    an unreadable subdirectory on this platform rather than raising -- so a component whose only
    candidate sits inside one reads `absent` with `search_error: None`, the exact shape
    `gc_probe_a.py`'s WR-09 residual probe measured for component 15. `_walk_files` (`os.walk`
    with `onerror=_reraise_walk_error`) must raise instead, so the failure reaches
    `discover_component`'s own `except (OSError, ValueError)` handler and reports `unresolved`.
    Two legs, both against a synthetic `tmp_path` tree, `os.scandir` monkeypatched to deny a
    directory named `locked` -- never a real permission bit, never the repository tree.

    Leg (a): component 15 (AA4 authority candidates, `filename` signature) against a tree whose
    only `*.candidate.json` candidate sits inside `generated/locked/`. The same tree with the
    monkeypatch removed gives a non-`absent` result -- the non-vacuity leg proving the fixture
    itself is not unmatchable regardless of the walker.

    Leg (b): component 4 (evaluator registry, `module_symbol` signature, reached via
    `_python_files`) against a tree whose only real candidate sits beside a denied
    `src/hayes_verify/locked/` subdirectory -- proving the same raising behaviour reaches
    `_python_files`'s own call site, not only `_resolve_filename`'s.
    """
    original_scandir = os.scandir

    def _deny_locked_scandir(path=".", *args, **kwargs):
        if Path(str(path)).name == "locked":
            raise PermissionError(13, "synthetic access denied for GC-WR-03 leg 2", str(path))
        return original_scandir(path, *args, **kwargs)

    # Leg (a): filename signature, candidate hidden inside generated/locked/.
    generated = tmp_path / "generated"
    (generated / "locked").mkdir(parents=True)
    (generated / "ok.txt").write_text("x", encoding="utf-8")
    (generated / "locked" / "x.candidate.json").write_text("{}", encoding="utf-8")

    declaration_15 = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 15
    )

    with monkeypatch.context() as m:
        m.setattr(os, "scandir", _deny_locked_scandir)
        denied_result = demo0_component_discovery.discover_component(
            declaration_15, repository_root=tmp_path
        )
    assert denied_result["status"] == demo0_component_discovery.UNRESOLVED, denied_result
    assert denied_result["search_error"], "search_error must name the denied directory"
    assert "PermissionError" in denied_result["search_error"], denied_result["search_error"]
    assert denied_result["status"] != demo0_component_discovery.ABSENT

    readable_result = demo0_component_discovery.discover_component(
        declaration_15, repository_root=tmp_path
    )
    assert readable_result["status"] != demo0_component_discovery.ABSENT, readable_result
    assert readable_result["discovered_paths"], readable_result

    # Leg (b): module_symbol signature, via _python_files, denied src/hayes_verify/locked/.
    src_dir = tmp_path / "src" / "hayes_verify"
    (src_dir / "locked").mkdir(parents=True)
    (src_dir / "ok_mod.py").write_text("class EvaluatorRegistry:\n    pass\n", encoding="utf-8")
    (src_dir / "locked" / "other.py").write_text("x = 1\n", encoding="utf-8")

    declaration_4 = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 4
    )

    with monkeypatch.context() as m:
        m.setattr(os, "scandir", _deny_locked_scandir)
        module_symbol_result = demo0_component_discovery.discover_component(
            declaration_4, repository_root=tmp_path
        )
    assert module_symbol_result["status"] == demo0_component_discovery.UNRESOLVED, (
        module_symbol_result
    )
    assert module_symbol_result["search_error"], "search_error must name the denied directory"
    assert module_symbol_result["status"] != demo0_component_discovery.ABSENT


def test_an_empty_search_space_is_unresolved_even_without_assertions(monkeypatch) -> None:
    """T-15-183's enforcing check. With `_python_files` monkeypatched to enumerate nothing, the
    `module_symbol` resolver's internal `assert files, "..."` guard would (on current code) raise
    `AssertionError`, which `discover_component` does not catch -- crashing the build, not
    reporting `unresolved`. After the fix the resolver returns an explicit
    `SEARCH_SPACE_EMPTY`-prefixed `search_error` instead of asserting, so this holds even when
    assertions are stripped under `-O`."""
    monkeypatch.setattr(demo0_component_discovery, "_python_files", lambda base: ())

    declaration = next(
        decl for decl in demo0_component_discovery.DECLARED_COMPONENTS if decl.spec_item == 4
    )
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
    assert result["status"] == demo0_component_discovery.UNRESOLVED
    assert result["search_error"], "search_error must be set when the search space is empty"
    assert result["search_error"].startswith(demo0_component_discovery.SEARCH_SPACE_EMPTY), (
        result["search_error"]
    )
