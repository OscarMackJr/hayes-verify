"""PACKAGE-01's control battery: the confined, atomic assessment-package writer.

Every refusal assertion below asserts the *exact* refusal code via
`pytest.raises(writer.PackageSealRefusedError)` plus `exc.value.code == writer.<CODE>` -- never a
bare `pytest.raises`, never a disjunction over codes. The junction/symlink construction below
mirrors `tests/test_demo0_report.py::
test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` (junction
first, symlink fallback for the *escape* leg's precedent) but the cycle/hop/dangling legs each
require one specific link kind, so `_make_junction`/`_make_symlink` fail loudly (`pytest.fail`,
never a silent skip) rather than falling back or skipping past a missing capability -- a
silently-skipped refusal test is itself a vacuous control.

Per this plan's `<measured_ground_truth>`: a **2-hop** traversal of a two-node cycle pair is a
legitimate path to a real directory inside the root (a *positive* control); the cycle refusal is
measured to fire from **3 hops**, and is asserted again at 40 hops.
"""

from __future__ import annotations

import ast
import json
import os
from pathlib import Path

import pytest

from hayes_verify import demo1a_assessment_package_writer as writer
from hayes_verify import demo1a_contracts

_GOLDEN_PACKAGE_PATH = (
    Path(__file__).resolve().parent
    / "fixtures"
    / "demo1a"
    / "golden"
    / "phase21-sweep-coverage"
    / "package.json"
)


def _valid_package() -> dict:
    """A fresh, schema-valid package dict, loaded anew each call so no test mutates another's
    copy."""
    return json.loads(_GOLDEN_PACKAGE_PATH.read_text(encoding="utf-8"))


def _make_junction(target: Path, link: Path) -> None:
    """`_winapi.CreateJunction(target, link)`, failing loudly -- junctions need no elevation,
    measured twice in this plan's `<measured_ground_truth>`."""
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except Exception as exc:  # noqa: BLE001 -- reported via pytest.fail, never swallowed
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")


def _make_symlink(target: Path, link: Path) -> None:
    """`os.symlink(target, link, target_is_directory=True)`, failing loudly on `OSError` -- a
    silently-skipped symlink-cycle test would itself be a vacuous control (this plan's
    `<the_chosen_mechanism>`, symlink-privilege decision)."""
    try:
        os.symlink(target, link, target_is_directory=True)
    except OSError as exc:
        pytest.fail(
            f"could not create a symlink {link} -> {target}: {exc!r} -- the symlink leg of "
            "PACKAGE-01 is unproven on this account"
        )


def _teardown(link: Path, kind: str) -> None:
    """`os.unlink` for a symlink, `os.rmdir` for a junction -- `test_demo0_report.py`'s own
    teardown branch."""
    if kind == "symlink":
        os.unlink(link)
    else:
        os.rmdir(link)


def _two_node_cycle(root: Path, *, kind: str) -> tuple[Path, Path]:
    """Two real directories under `root`, `node_a` and `node_b`, each holding a link named
    `link` pointing at the other -- a genuine two-node cycle. Appending `"link"` once from
    `node_a` reaches `node_b`; appending it again from `node_b` reaches back to `node_a` (a real
    directory, 2 hops); a third `"link"` re-enters `node_b`, whose identity is already visited (3
    hops, `PATH_LINK_CYCLE`)."""
    node_a = root / "node_a"
    node_b = root / "node_b"
    node_a.mkdir()
    node_b.mkdir()
    link_a = node_a / "link"
    link_b = node_b / "link"
    if kind == "junction":
        _make_junction(node_b, link_a)
        _make_junction(node_a, link_b)
    else:
        _make_symlink(node_b, link_a)
        _make_symlink(node_a, link_b)
    return link_a, link_b


def _hop_segments(hops: int) -> tuple[str, ...]:
    """`("node_a",)` plus `hops` repetitions of `"link"` -- see `_two_node_cycle`'s docstring for
    why each `"link"` segment is one hop."""
    return ("node_a",) + ("link",) * hops


def test_the_reparse_link_predicate_sees_a_junction_and_a_symlink(tmp_path: Path) -> None:
    """Measured fact 2: `os.path.islink()` is `False` for a junction, so a predicate keyed on it
    alone would be vacuous for the junction leg. `_is_reparse_link` must see both kinds."""
    target_dir = tmp_path / "target"
    target_dir.mkdir()
    plain_dir = tmp_path / "plain"
    plain_dir.mkdir()
    regular_file = tmp_path / "regular.txt"
    regular_file.write_bytes(b"x")

    junction = tmp_path / "junction_link"
    _make_junction(target_dir, junction)
    try:
        assert writer._is_reparse_link(junction) is True
    finally:
        _teardown(junction, "junction")

    symlink = tmp_path / "symlink_link"
    _make_symlink(target_dir, symlink)
    try:
        assert writer._is_reparse_link(symlink) is True
    finally:
        _teardown(symlink, "symlink")

    assert writer._is_reparse_link(plain_dir) is False
    assert writer._is_reparse_link(regular_file) is False


@pytest.mark.parametrize(
    "bad_segment",
    ["", ".", "..", "a/b", "a\\b", "C:\\Windows"],
    ids=["empty", "dot", "dotdot", "forward-slash", "backslash", "drive-absolute"],
)
def test_a_traversal_segment_is_refused_before_any_filesystem_call(
    tmp_path: Path, bad_segment: str
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(_valid_package(), segments=(bad_segment,), root=root)
    assert excinfo.value.code == writer.PATH_TRAVERSAL_SEGMENT
    assert list(root.iterdir()) == []


def test_a_junction_escape_to_a_case_variant_sibling_is_refused_as_path_outside_root(
    tmp_path: Path,
) -> None:
    """The `.parents`-membership check, not a string-prefix test: `<root>SIBLING` textually
    extends `root`'s own name, so a naive `normcase().startswith()` confinement would wrongly
    admit it -- asserted below as the leg proving `.parents` membership does work the prefix test
    would not."""
    root = tmp_path / "confined_root"
    root.mkdir()
    sibling = tmp_path / (root.name + "SIBLING")
    sibling.mkdir()

    assert os.path.normcase(str(sibling)).startswith(os.path.normcase(str(root))) is True

    link = root / "escape"
    _make_junction(sibling, link)
    try:
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            writer.seal_package(
                _valid_package(), segments=("escape", "package.json"), root=root
            )
        assert excinfo.value.code == writer.PATH_OUTSIDE_ROOT
    finally:
        _teardown(link, "junction")


@pytest.mark.parametrize("hops", [3, 40], ids=["three-hops", "forty-hops"])
def test_a_junction_cycle_is_refused_as_path_link_cycle(tmp_path: Path, hops: int) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    link_a, link_b = _two_node_cycle(root, kind="junction")
    try:
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            writer.seal_package(
                _valid_package(),
                segments=_hop_segments(hops) + ("package.json",),
                root=root,
            )
        assert excinfo.value.code == writer.PATH_LINK_CYCLE
    finally:
        _teardown(link_a, "junction")
        _teardown(link_b, "junction")


@pytest.mark.parametrize("hops", [3, 40], ids=["three-hops", "forty-hops"])
def test_a_symlink_cycle_is_refused_as_path_link_cycle(tmp_path: Path, hops: int) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    link_a, link_b = _two_node_cycle(root, kind="symlink")
    try:
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            writer.seal_package(
                _valid_package(),
                segments=_hop_segments(hops) + ("package.json",),
                root=root,
            )
        assert excinfo.value.code == writer.PATH_LINK_CYCLE
    finally:
        _teardown(link_a, "symlink")
        _teardown(link_b, "symlink")


def test_a_two_hop_traversal_of_a_cycle_pair_is_accepted(tmp_path: Path) -> None:
    """The positive control: the cycle refusal is not a blanket link ban. Two hops through the
    same `a -> b -> a` pair land on `node_a`, a real directory inside the root, and the seal
    succeeds."""
    root = tmp_path / "confined_root"
    root.mkdir()
    link_a, link_b = _two_node_cycle(root, kind="junction")
    try:
        result = writer.seal_package(
            _valid_package(), segments=_hop_segments(2) + ("package.json",), root=root
        )
        assert result["written"] is True
        assert (root / "node_a" / "package.json").is_file()
    finally:
        _teardown(link_a, "junction")
        _teardown(link_b, "junction")


def test_a_non_cyclic_link_inside_the_root_is_accepted(tmp_path: Path) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    real_target = root / "real_target"
    real_target.mkdir()
    link = root / "link_in"
    _make_junction(real_target, link)
    try:
        result = writer.seal_package(
            _valid_package(), segments=("link_in", "package.json"), root=root
        )
        assert result["written"] is True
        assert (real_target / "package.json").is_file()
    finally:
        _teardown(link, "junction")


def test_the_hop_limit_fires_when_lowered_below_a_legitimate_traversal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    real_target = root / "real_target"
    real_target.mkdir()
    link = root / "link_in"
    _make_junction(real_target, link)
    try:
        monkeypatch.setattr(writer, "_MAX_LINK_HOPS", 0, raising=True)
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            writer.seal_package(
                _valid_package(), segments=("link_in", "package.json"), root=root
            )
        assert excinfo.value.code == writer.PATH_LINK_HOP_LIMIT

        monkeypatch.setattr(writer, "_MAX_LINK_HOPS", 8, raising=True)
        result = writer.seal_package(
            _valid_package(), segments=("link_in", "package.json"), root=root
        )
        assert result["written"] is True
    finally:
        _teardown(link, "junction")


def test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable(
    tmp_path: Path,
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    link = root / "self_link"
    _make_symlink(link, link)
    try:
        with pytest.raises(writer.PackageSealRefusedError) as excinfo:
            writer.seal_package(
                _valid_package(), segments=("self_link", "package.json"), root=root
            )
        assert excinfo.value.code == writer.PATH_LINK_UNRESOLVABLE
    finally:
        os.unlink(link)


def test_the_seal_writes_canonical_bytes_and_returns_their_digest(tmp_path: Path) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    package = _valid_package()
    result = writer.seal_package(package, segments=("package.json",), root=root)
    written = (root / "package.json").read_bytes()
    assert written == demo1a_contracts.canonical_json_bytes(package)
    assert result["package_sha256"] == demo1a_contracts.document_sha256(package)


def test_the_written_bytes_carry_no_carriage_return_and_end_with_one_lf(tmp_path: Path) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    writer.seal_package(_valid_package(), segments=("package.json",), root=root)
    data = (root / "package.json").read_bytes()
    assert b"\r" not in data
    assert data.endswith(b"\n")
    assert not data.endswith(b"\n\n")


def test_a_schema_invalid_package_is_refused_before_the_filesystem_is_touched(
    tmp_path: Path,
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    package = _valid_package()
    del package["schema_version"]
    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(package, segments=("package.json",), root=root)
    assert excinfo.value.code == writer.PACKAGE_SCHEMA_INVALID
    assert list(root.iterdir()) == []


def test_a_failed_replace_leaves_no_partial_package_and_no_tmp_sibling(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()

    def _raise_replace(*_args: object, **_kwargs: object) -> None:
        raise OSError("simulated replace failure")

    monkeypatch.setattr(writer.os, "replace", _raise_replace)

    with pytest.raises(OSError):
        writer.seal_package(_valid_package(), segments=("package.json",), root=root)

    remaining = list(root.rglob("*"))
    assert remaining == [], remaining


def test_a_second_seal_of_the_same_relative_path_is_refused_as_package_already_sealed(
    tmp_path: Path,
) -> None:
    root = tmp_path / "confined_root"
    root.mkdir()
    package = _valid_package()
    first = writer.seal_package(package, segments=("package.json",), root=root)
    assert first["written"] is True
    written_bytes = (root / "package.json").read_bytes()

    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(package, segments=("package.json",), root=root)
    assert excinfo.value.code == writer.PACKAGE_ALREADY_SEALED
    assert (root / "package.json").read_bytes() == written_bytes


def test_the_refusal_code_cardinality_pin_rejects_a_short_and_a_long_tuple() -> None:
    """Mirrors `test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table` --
    `_require_refusal_cardinality` must raise for a tuple one short and one long, and return
    quietly for the real tuple."""
    assert issubclass(writer.SealRefusalCardinalityError, ValueError)

    short = writer.SEAL_REFUSAL_CODES[:-1]
    with pytest.raises(writer.SealRefusalCardinalityError) as short_error:
        writer._require_refusal_cardinality("SHORT", short, len(writer.SEAL_REFUSAL_CODES))
    assert "6" in str(short_error.value) and "7" in str(short_error.value)

    long = writer.SEAL_REFUSAL_CODES + (writer.SEAL_REFUSAL_CODES[0],)
    with pytest.raises(writer.SealRefusalCardinalityError) as long_error:
        writer._require_refusal_cardinality("LONG", long, len(writer.SEAL_REFUSAL_CODES))
    assert "8" in str(long_error.value) and "7" in str(long_error.value)

    assert (
        writer._require_refusal_cardinality(
            "SEAL_REFUSAL_CODES", writer.SEAL_REFUSAL_CODES, len(writer.SEAL_REFUSAL_CODES)
        )
        is None
    )


def test_the_writer_module_carries_no_bare_assert() -> None:
    """IN-06, mirroring `test_no_phase_twenty_five_module_carries_a_bare_assert`: an `assert`
    statement is stripped under an optimised interpreter, so a load-bearing invariant written as
    one is not enforced at all."""
    tree = ast.parse(Path(writer.__file__).read_text(encoding="utf-8"))
    offenders = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    assert offenders == [], offenders
