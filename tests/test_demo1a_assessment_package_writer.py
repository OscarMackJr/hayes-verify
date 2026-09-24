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
import sys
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
    """"Replace" is the historical name for the publish step, kept because T-26-13 in
    `26-02-PLAN.md` cites this test by name. The publish step is now `os.link` (plan 26-07), so
    the simulated failure is injected there: the seal must refuse `PACKAGE_WRITE_FAILED` and leave
    nothing at all under the root."""
    root = tmp_path / "confined_root"
    root.mkdir()

    def _raise_link(*_args: object, **_kwargs: object) -> None:
        raise PermissionError("simulated publish failure")

    monkeypatch.setattr(writer.os, "link", _raise_link)

    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(_valid_package(), segments=("package.json",), root=root)
    assert excinfo.value.code == writer.PACKAGE_WRITE_FAILED

    remaining = list(root.rglob("*"))
    assert remaining == [], remaining


def test_a_planted_hard_link_at_the_old_temporary_name_is_never_written_through(
    tmp_path: Path,
) -> None:
    """CR-02: a hard link planted at the old, predictable `package.json.tmp` name must never be
    opened for writing. The file it shares an inode with, outside the root, keeps its bytes."""
    root = tmp_path / "confined_root"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    victim = outside / "victim.txt"
    victim.write_bytes(b"ORIGINAL")
    planted = root / "package.json.tmp"
    os.link(victim, planted)
    try:
        package = _valid_package()
        writer.seal_package(package, segments=("package.json",), root=root)

        assert victim.read_bytes() == b"ORIGINAL"
        assert (root / "package.json").read_bytes() == demo1a_contracts.canonical_json_bytes(
            package
        )
        assert planted.exists()
        assert planted.read_bytes() == b"ORIGINAL"
        assert sorted(entry.name for entry in root.iterdir()) == [
            "package.json",
            "package.json.tmp",
        ]
    finally:
        for leftover in (planted, root / "package.json"):
            if leftover.exists() and os.path.samefile(leftover, victim):
                os.unlink(leftover)


def test_a_planted_file_symlink_at_the_old_temporary_name_is_never_written_through(
    tmp_path: Path,
) -> None:
    """CR-02, symlink leg: a file symlink planted at `package.json.tmp` must never be followed,
    and the published `package.json` must be a regular file, never the planted symlink moved
    into place."""
    root = tmp_path / "confined_root"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    victim = outside / "victim.txt"
    victim.write_bytes(b"ORIGINAL")
    planted = root / "package.json.tmp"
    try:
        os.symlink(victim, planted)
    except OSError as exc:
        pytest.fail(f"could not create a file symlink {planted} -> {victim}: {exc!r}")
    try:
        writer.seal_package(_valid_package(), segments=("package.json",), root=root)

        assert victim.read_bytes() == b"ORIGINAL"
        published = root / "package.json"
        assert not published.is_symlink()
        assert published.is_file()
    finally:
        for leftover in (planted, root / "package.json"):
            if leftover.is_symlink():
                os.unlink(leftover)


def test_a_package_sealed_concurrently_after_the_existence_check_is_never_overwritten(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-01: `seal_package`'s own `canonical_json_bytes` call runs strictly after its
    `target.exists()` fast path and before publishing, so a competing package written from inside
    that call lands in the window. Publishing must fail atomically as `PACKAGE_ALREADY_SEALED`,
    keeping the competing bytes and leaving no temporary residue.

    The hook fires only when the direct caller is `seal_package` itself: measured in plan 26-07,
    the semantic validator reaches `canonical_json_bytes` through `document_sha256` *before* the
    existence check, so a first-call hook would land ahead of the fast path and pass vacuously."""
    root = tmp_path / "confined_root"
    root.mkdir()
    target = root / "package.json"
    real_canonical_json_bytes = writer.demo1a_contracts.canonical_json_bytes
    fired: list[int] = []

    def _competing_then_real(document: dict) -> bytes:
        if not fired and sys._getframe(1).f_code is writer.seal_package.__code__:
            target.write_bytes(b"COMPETING")
            fired.append(1)
        return real_canonical_json_bytes(document)

    monkeypatch.setattr(writer.demo1a_contracts, "canonical_json_bytes", _competing_then_real)

    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(_valid_package(), segments=("package.json",), root=root)
    assert fired == [1]
    assert excinfo.value.code == writer.PACKAGE_ALREADY_SEALED
    assert target.read_bytes() == b"COMPETING"
    assert sorted(entry.name for entry in root.iterdir()) == ["package.json"]


def test_the_temporary_file_is_fsynced_before_it_is_published(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """IN-02: the temporary file's bytes reach the disk before the package name exists."""
    root = tmp_path / "confined_root"
    root.mkdir()
    events: list[str] = []
    real_fsync = writer.os.fsync
    real_link = writer.os.link

    def _recording_fsync(fd: int) -> None:
        events.append("fsync")
        real_fsync(fd)

    def _recording_link(*args: object, **kwargs: object) -> None:
        events.append("link")
        real_link(*args, **kwargs)

    monkeypatch.setattr(writer.os, "fsync", _recording_fsync)
    monkeypatch.setattr(writer.os, "link", _recording_link)

    result = writer.seal_package(_valid_package(), segments=("package.json",), root=root)
    assert result["written"] is True
    assert events == ["fsync", "link"]


def test_an_intermediate_segment_that_is_a_regular_file_is_refused_as_package_write_failed(
    tmp_path: Path,
) -> None:
    """WR-04, writer half: a filesystem failure while sealing is a named refusal, never an
    escaping `OSError`."""
    root = tmp_path / "confined_root"
    root.mkdir()
    (root / "blocker").write_bytes(b"not a directory")

    with pytest.raises(writer.PackageSealRefusedError) as excinfo:
        writer.seal_package(_valid_package(), segments=("blocker", "package.json"), root=root)
    assert excinfo.value.code == writer.PACKAGE_WRITE_FAILED
    assert sorted(entry.name for entry in root.iterdir()) == ["blocker"]


def test_a_cleanup_failure_after_publishing_is_reported_as_residue_not_refusal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A temporary name that cannot be removed after a successful publish neither masks the
    success nor vanishes silently: the result names it, root-relative, under
    `temporary_residue`."""
    root = tmp_path / "confined_root"
    root.mkdir()
    real_unlink = writer.os.unlink

    def _refusing_unlink(path: object, *args: object, **kwargs: object) -> None:
        if os.path.basename(os.fspath(path)).startswith(".package-"):
            raise PermissionError(f"simulated cleanup failure for {path}")
        real_unlink(path, *args, **kwargs)

    monkeypatch.setattr(writer.os, "unlink", _refusing_unlink)

    package = _valid_package()
    result = writer.seal_package(package, segments=("package.json",), root=root)
    monkeypatch.undo()

    assert result["written"] is True
    assert (root / "package.json").read_bytes() == demo1a_contracts.canonical_json_bytes(package)
    leftovers = [entry for entry in root.iterdir() if entry.name.startswith(".package-")]
    assert len(leftovers) == 1, leftovers
    assert result.get("temporary_residue") == leftovers[0].relative_to(root).as_posix()


def test_the_seal_refusal_vocabulary_is_exactly_eight_codes() -> None:
    """The vocabulary widened from seven to eight by `PACKAGE_WRITE_FAILED` (plan 26-07); the
    raise-based pin moves with it."""
    assert writer.PACKAGE_WRITE_FAILED == "PACKAGE_WRITE_FAILED"
    assert writer.PACKAGE_WRITE_FAILED in writer.SEAL_REFUSAL_CODES
    assert len(writer.SEAL_REFUSAL_CODES) == 8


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
    assert "7" in str(short_error.value) and "8" in str(short_error.value)

    long = writer.SEAL_REFUSAL_CODES + (writer.SEAL_REFUSAL_CODES[0],)
    with pytest.raises(writer.SealRefusalCardinalityError) as long_error:
        writer._require_refusal_cardinality("LONG", long, len(writer.SEAL_REFUSAL_CODES))
    assert "9" in str(long_error.value) and "8" in str(long_error.value)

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
