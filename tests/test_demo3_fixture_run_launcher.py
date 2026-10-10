"""Phase 37 plan 06, task 1: the launcher command and the checks beside it (D37-12, R37-P1).

The launcher lives outside the `demo3_*` layer because the certified resolver reaches the
subprocess module through the git reader. These tests pin four things: its import reach (no
test-only top, no network-capable reach beyond the resolver's own, and the entry's closure still
reaching neither), what it may spell, its argument surface (no applicability can be supplied) and
its in-process behaviour under real authority. Every output directory is under `tmp_path`; no
test passes a directory inside this repository, and the real `evidence/` tree is only read.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_fixture_run_launcher.py
"""

from __future__ import annotations

import ast
import copy
import hashlib
import importlib.util
import json
import os
import re
from pathlib import Path

import demo3_applicability_seam as seam
import demo3_design_gate as gate
import demo3_field_measurement as measurement
import demo3_fixture_run_corpus as corpus
import demo3_fixture_run_hygiene as hygiene
import pytest
import test_demo1a_applicability_resolution as builders
import test_demo1a_profile_boundaries as boundaries
import test_demo2_layer_confinement as confinement
import test_demo3_seam_isolation as seam_isolation
from jsonschema import Draft202012Validator
from test_aa4_launcher_purity import import_closure
from test_demo1a_readonly_proof import _throwaway_git

import hayes_verify.demo1a_applicability_resolution as resolution
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.demo3_fixture_run as entry
import hayes_verify.fixture_package_launcher as launcher

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = REPO_ROOT / "src" / "hayes_verify"
LAUNCHER_PATH = SRC / "fixture_package_launcher.py"
LAUNCHER_MODULE = "hayes_verify.fixture_package_launcher"
ENTRY_PATH = SRC / "demo3_fixture_run.py"
ENTRY_MODULE = "hayes_verify.demo3_fixture_run"
RESOLVER_PATH = SRC / "demo1a_applicability_resolution.py"
RESOLVER_MODULE = "hayes_verify.demo1a_applicability_resolution"
CLEAN = str(corpus.CLEAN_DIRECTORY)
CONTROL_IDS = tuple(binding[0] for binding in collectors.CONTROL_BINDINGS)
EXPECTED_OPTIONS = {"-h", "--help", "--fixture-dir", "--out-dir", "--ems-repository-root"}
SEAM_MODULE_FRAGMENT = "demo3_" + "applicability_seam"
RESOLVER_NAME = "resolve_real_applicability"
BANNED_NAMES = ("CONTROL" + "_OUTCOMES", "RESOLVED" + "_OUTCOMES", "UNRESOLVED" + "_OUTCOMES")
PACKAGE_SCHEMA = REPO_ROOT / entry.PACKAGE_SCHEMA_RELATIVE_PATH

_JUNCTIONS: list[Path] = []


# ---------------------------------------------------------------------------------------------
# Shared fixtures and helpers
# ---------------------------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def _remove_junctions():
    yield
    while _JUNCTIONS:
        link = _JUNCTIONS.pop()
        try:
            os.rmdir(link)
        except OSError:
            pass


@pytest.fixture(scope="module")
def helper_records() -> list[dict]:
    """The unstamped real resolver records, one per profile control, resolved once."""
    profile = measurement.approved_profile(repository_root=measurement.REPO_ROOT)
    return gate.real_applicability_records(profile)


def _use_cached_resolution(patch: pytest.MonkeyPatch, records: list[dict]) -> None:
    """Make the certified resolver answer from `records`; the launcher code still runs."""
    by_id = {record["control_id"]: record for record in records}

    def cached(control_id, *, ems_commit, ems_repository_root, target_classification=None):
        return copy.deepcopy(by_id[control_id])

    patch.setattr(resolution, "resolve_control_applicability", cached)


def _fresh(tmp_path: Path, name: str) -> Path:
    directory = tmp_path / name
    directory.mkdir()
    return directory


def _argv(fixture: str, out: Path, *extra: str) -> list[str]:
    return ["--fixture-dir", fixture, "--out-dir", str(out), *extra]


def _run(capsys: pytest.CaptureFixture, argv: list[str]) -> tuple[int, str, str]:
    capsys.readouterr()
    status = launcher.main(argv)
    captured = capsys.readouterr()
    return status, captured.out, captured.err


def _refusal_of(err: str) -> object:
    lines = err.splitlines()
    assert len(lines) == 1, err
    parsed = json.loads(lines[0])
    assert set(parsed) == {"refusal"}, parsed
    return parsed["refusal"]


def _listing(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def _make_junction(target: Path, link: Path) -> None:
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    _JUNCTIONS.append(link)


def _package_sources(out: Path) -> list[object]:
    document = json.loads((out / entry.PACKAGE_FILE_NAME).read_bytes().decode("utf-8"))
    return [item["evaluator_output"]["applicability_source"] for item in document["controls"]]


# ---------------------------------------------------------------------------------------------
# Static helpers (each takes source text or a path, so a planted copy can be handed to it)
# ---------------------------------------------------------------------------------------------


def _is_resolver_call(node: object) -> bool:
    if not isinstance(node, ast.Call):
        return False
    func = node.func
    if isinstance(func, ast.Name):
        return func.id == RESOLVER_NAME
    return (
        isinstance(func, ast.Subscript)
        and isinstance(func.value, ast.Call)
        and getattr(func.value.func, "id", None) == "globals"
        and isinstance(func.slice, ast.Constant)
        and func.slice.value == RESOLVER_NAME
    )


def applicability_binding_problems(source: str) -> list[str]:
    """In `main`, the `applicability_records` keyword of the one `run_fixture` call must be a name
    bound from the resolver call and from nothing else."""
    tree = ast.parse(source)
    main = next(
        (n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main"), None
    )
    if main is None:
        return ["no main function"]
    bound: set[str] = set()
    problems: list[str] = []
    for node in ast.walk(main):
        if isinstance(node, ast.Assign) and _is_resolver_call(node.value):
            bound.update(t.id for t in node.targets if isinstance(t, ast.Name))
    for node in ast.walk(main):
        if isinstance(node, ast.Assign) and not _is_resolver_call(node.value):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in bound:
                    problems.append(f"{target.id} is also bound from something else")
    runs = [
        n
        for n in ast.walk(main)
        if isinstance(n, ast.Call) and getattr(n.func, "attr", None) == "run_fixture"
    ]
    if len(runs) != 1:
        problems.append(f"{len(runs)} run_fixture calls in main")
    for call in runs:
        keywords = [k for k in call.keywords if k.arg == "applicability_records"]
        if len(keywords) != 1:
            problems.append("the applicability_records keyword is missing or repeated")
        elif not (isinstance(keywords[0].value, ast.Name) and keywords[0].value.id in bound):
            problems.append("the applicability_records keyword is not the resolver's result")
    return problems


def _direct_import_tops(source: str) -> set[str]:
    tops: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            tops.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            tops.add((node.module or "").split(".")[0])
    return tops


def launcher_network_problems(path: Path, module_name: str) -> list[str]:
    """The forbidden tops of the closure must equal the resolver's own; no direct forbidden
    import; no forbidden dynamic call site in the module itself."""
    forbidden = confinement.FORBIDDEN_TOPS
    tops, dynamic = import_closure(path, module_name)
    resolver_tops, _ = import_closure(RESOLVER_PATH, RESOLVER_MODULE)
    problems: list[str] = []
    if tops & forbidden != resolver_tops & forbidden:
        problems.append(f"forbidden reach {sorted(tops & forbidden)} differs from the resolver's")
    direct = _direct_import_tops(path.read_text(encoding="utf-8")) & forbidden
    if direct:
        problems.append(f"direct forbidden imports {sorted(direct)}")
    own = [call for site, call in dynamic if site == module_name]
    if set(own) & confinement.FORBIDDEN_DYNAMIC:
        problems.append(f"forbidden dynamic calls {own}")
    return problems


def _spelled_modules(source: str) -> set[str]:
    spelled: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            spelled.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            spelled.add(node.module or "")
            spelled.update(f"{node.module}.{alias.name}" for alias in node.names)
            spelled.update(alias.name for alias in node.names)
    return spelled


def entry_reach_problems(path: Path, module_name: str) -> list[str]:
    """The entry names neither the launcher nor the resolver, and its closure holds no network
    capable top (a transitive reach to the resolver would bring the subprocess module in)."""
    source = path.read_text(encoding="utf-8")
    problems: list[str] = []
    for spelled in sorted(_spelled_modules(source)):
        tail = spelled.rsplit(".", 1)[-1]
        if tail in {"fixture_package_launcher", "demo1a_applicability_resolution"}:
            problems.append(f"imports {spelled}")
    problems.extend(confinement.network_reach_problems([(path, module_name)]))
    return problems


def spelling_problems(source: str) -> list[str]:
    """String constants equal to an outcome token, the banned collection names, a bare assert."""
    tokens = set(evaluators.OUTCOME_TOKENS)
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if node.value in tokens or node.value in BANNED_NAMES:
                problems.append(f"{node.lineno}: constant {node.value}")
        elif isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            problems.append(f"{node.lineno}: name {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in BANNED_NAMES:
            problems.append(f"{node.lineno}: attribute {node.attr}")
        elif isinstance(node, ast.Assert):
            problems.append(f"{node.lineno}: bare assert")
    return problems


def _planted_copy(tmp_path: Path, name: str, source_path: Path, appendix: str) -> Path:
    text = source_path.read_text(encoding="utf-8") + appendix
    path = tmp_path / name
    path.write_bytes(text.encode("utf-8"))
    return path


# ---------------------------------------------------------------------------------------------
# Closure and spelling
# ---------------------------------------------------------------------------------------------


def test_the_launcher_closure_reaches_no_seam_top(tmp_path: Path) -> None:
    sources = [(LAUNCHER_PATH, LAUNCHER_MODULE)]
    assert seam_isolation.seam_reach_problems(sources) == []
    tops, _dynamic = import_closure(LAUNCHER_PATH, LAUNCHER_MODULE)
    assert "subprocess" in tops, sorted(tops)
    widened = seam_isolation.TEST_ONLY_TOPS | seam_isolation.TRANSITIVE_WIDENING
    assert seam_isolation.seam_reach_problems(sources, widened), "the by-design reach is real"
    assert not tops & seam_isolation.TEST_ONLY_TOPS, sorted(tops)

    planted = seam_isolation._plant(tmp_path, seam_isolation.PLANTS["direct"], "planted_launcher")
    problems = seam_isolation.seam_reach_problems(planted)
    assert problems, "a planted seam import must be reported"
    assert seam_isolation.EXPECTED_HIT["direct"] in problems[0], problems
    appendix = "\n\ndef _planted():\n    " + seam_isolation.IMP + SEAM_MODULE_FRAGMENT + "\n"
    copy_path = _planted_copy(tmp_path, "launcher_copy.py", LAUNCHER_PATH, appendix)
    assert seam_isolation.seam_reach_problems([(copy_path, "planted.launcher_copy")])


def test_the_launcher_adds_no_network_capable_reach_beyond_the_resolver(tmp_path: Path) -> None:
    assert launcher_network_problems(LAUNCHER_PATH, LAUNCHER_MODULE) == []
    resolver_tops, _ = import_closure(RESOLVER_PATH, RESOLVER_MODULE)
    assert resolver_tops & confinement.FORBIDDEN_TOPS, "the resolver's own reach is real"
    launcher_tops, _ = import_closure(LAUNCHER_PATH, LAUNCHER_MODULE)
    assert launcher_tops & confinement.FORBIDDEN_TOPS == resolver_tops & confinement.FORBIDDEN_TOPS
    assert _direct_import_tops(LAUNCHER_PATH.read_text(encoding="utf-8")).isdisjoint(
        confinement.FORBIDDEN_TOPS
    )

    appendix = "\n\ndef _planted():\n    im" + "port " + "sock" + "et\n"
    planted = _planted_copy(tmp_path, "launcher_socket.py", LAUNCHER_PATH, appendix)
    problems = launcher_network_problems(planted, "planted.launcher_socket")
    assert problems
    assert any("socket" in problem for problem in problems), problems


def test_the_entry_closure_does_not_reach_the_launcher_or_the_resolver(tmp_path: Path) -> None:
    assert entry_reach_problems(ENTRY_PATH, ENTRY_MODULE) == []
    assert confinement.network_reach_problems([(ENTRY_PATH, ENTRY_MODULE)]) == []
    assert any(path == ENTRY_PATH for path, _ in confinement.layer_modules())

    for name, appendix in (
        (
            "launcher",
            "\n\ndef _planted():\n    from hayes_verify import fixture_package_launcher\n",
        ),
        (
            "resolver",
            "\n\ndef _planted():\n    from hayes_verify import demo1a_applicability_resolution\n",
        ),
    ):
        planted = _planted_copy(tmp_path, f"entry_{name}.py", ENTRY_PATH, appendix)
        problems = entry_reach_problems(planted, f"planted.entry_{name}")
        assert problems, name
        assert any(name in problem for problem in problems), problems


def test_the_launcher_spells_no_marker_outcome_token_or_profile_path(tmp_path: Path) -> None:
    source = LAUNCHER_PATH.read_text(encoding="utf-8")
    assert seam_isolation.marker_problems([LAUNCHER_PATH]) == []
    assert seam_isolation.name_spelling_problems([LAUNCHER_PATH]) == []
    assert spelling_problems(source) == []
    assert boundaries._approved_path_consumption_offences(source) == []
    assert not boundaries._consumes_a_profile(source)

    marker = "TEST_ONLY_" + "SEAM"
    planted_marker = _planted_copy(
        tmp_path, "launcher_marker.py", LAUNCHER_PATH, f'\nX = "{marker}"\n'
    )
    assert seam_isolation.marker_problems([planted_marker])
    token = repr(evaluators.OUTCOME_TOKENS[0])
    planted_token = _planted_copy(tmp_path, "launcher_token.py", LAUNCHER_PATH, f"\nX = {token}\n")
    assert spelling_problems(planted_token.read_text(encoding="utf-8"))
    banned = BANNED_NAMES[0]
    planted_name = _planted_copy(tmp_path, "launcher_name.py", LAUNCHER_PATH, f"\nX = {banned}\n")
    assert spelling_problems(planted_name.read_text(encoding="utf-8"))
    planted_assert = _planted_copy(tmp_path, "launcher_assert.py", LAUNCHER_PATH, "\nassert True\n")
    assert spelling_problems(planted_assert.read_text(encoding="utf-8"))
    path_token = boundaries._APPROVED_PROFILE_TOKEN
    planted_path = _planted_copy(
        tmp_path, "launcher_path.py", LAUNCHER_PATH, f'\nopen("{path_token}")\n'
    )
    assert boundaries._approved_path_consumption_offences(
        planted_path.read_text(encoding="utf-8")
    )


# ---------------------------------------------------------------------------------------------
# Argument surface and stamping
# ---------------------------------------------------------------------------------------------


def test_the_launcher_accepts_no_applicability_argument(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    options = {s for action in launcher.build_parser()._actions for s in action.option_strings}
    assert options == EXPECTED_OPTIONS, sorted(options)

    out = _fresh(tmp_path, "out")
    for extra in (["--applicability", "x"], ["--stamp", "x"], ["x"]):
        capsys.readouterr()
        with pytest.raises(SystemExit) as raised:
            launcher.main(_argv(CLEAN, out, *extra))
        assert raised.value.code == 2, extra
        assert capsys.readouterr().out == "", extra
        assert _listing(out) == [], extra

    source = LAUNCHER_PATH.read_text(encoding="utf-8")
    assert applicability_binding_problems(source) == []
    swapped = source.replace(
        "applicability_records=records,", "applicability_records=args.fixture_dir,"
    )
    assert swapped != source, "the planted binding must differ from the real source"
    assert applicability_binding_problems(swapped), "an argument-bound keyword must be reported"
    planted = tmp_path / "launcher_bound_to_args.py"
    planted.write_bytes(swapped.encode("utf-8"))
    assert applicability_binding_problems(planted.read_text(encoding="utf-8"))


def test_the_launcher_stamps_ems_authority_and_changes_nothing_else(
    helper_records: list[dict],
) -> None:
    expected = seam.ems_authority_records(helper_records)
    found = launcher.resolve_real_applicability(ems_repository_root=measurement.EMS_ROOT)
    assert tuple(found) == CONTROL_IDS
    assert set(expected) == set(CONTROL_IDS)
    assert found == expected
    raw_by_id = {record["control_id"]: record for record in helper_records}
    for control_id, record in found.items():
        assert record["applicability_source"] == evaluators.EMS_AUTHORITY, control_id
        rest = {k: v for k, v in record.items() if k != "applicability_source"}
        assert rest == raw_by_id[control_id], control_id


# ---------------------------------------------------------------------------------------------
# In-process command behaviour
# ---------------------------------------------------------------------------------------------


def test_the_launcher_main_writes_the_package_into_tmp_path(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    out = _fresh(tmp_path, "out")
    status, stdout, stderr = _run(capsys, _argv(CLEAN, out))
    assert status == launcher.EXIT_OK
    assert stderr == ""
    assert _listing(out) == [entry.PACKAGE_FILE_NAME]
    data = (out / entry.PACKAGE_FILE_NAME).read_bytes()
    schema = json.loads(PACKAGE_SCHEMA.read_bytes().decode("utf-8"))
    document = json.loads(data.decode("utf-8"))
    assert list(Draft202012Validator(schema).iter_errors(document)) == []
    lines = stdout.splitlines()
    assert len(lines) == 1, stdout
    printed = json.loads(lines[0])
    assert set(printed) == {"byte_count", "file_name", "record_kind", "sha256"}, printed
    assert printed["byte_count"] == len(data)
    assert printed["file_name"] == entry.PACKAGE_FILE_NAME
    assert printed["record_kind"] == entry.PACKAGE_KIND
    for spelling in (str(tmp_path), tmp_path.as_posix(), str(REPO_ROOT), REPO_ROOT.as_posix()):
        assert spelling not in stdout
    assert set(_package_sources(out)) <= {evaluators.EMS_AUTHORITY, None}


def test_the_launcher_refuses_and_writes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture, helper_records: list[dict]
) -> None:
    assert (launcher.EXIT_OK, launcher.EXIT_REFUSED) == (0, 2)
    before = hygiene.real_evidence_state()
    empty_ems = _fresh(tmp_path, "empty_ems")
    no_manifest = _fresh(tmp_path, "no_manifest")
    seen: list[tuple[str, int, str, str, list[str]]] = []

    def check(label: str, argv: list[str], watched: Path) -> None:
        listing = _listing(watched)
        status, stdout, stderr = _run(capsys, argv)
        seen.append((label, status, stdout, _refusal_of(stderr), _listing(watched)))
        assert _listing(watched) == listing, label

    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, helper_records)
        absent = tmp_path / "absent"
        check("absent", _argv(CLEAN, absent), tmp_path)
        assert not absent.exists()

        sealed = _fresh(tmp_path, "sealed")
        status, _stdout, _stderr = _run(capsys, _argv(CLEAN, sealed))
        assert status == launcher.EXIT_OK
        package = (sealed / entry.PACKAGE_FILE_NAME).read_bytes()
        check("twice", _argv(CLEAN, sealed), sealed)
        assert (sealed / entry.PACKAGE_FILE_NAME).read_bytes() == package

        no_manifest_out = _fresh(tmp_path, "no_manifest_out")
        check("manifest", _argv(str(no_manifest), no_manifest_out), no_manifest_out)

    ems_out = _fresh(tmp_path, "ems_out")
    check("ems", _argv(CLEAN, ems_out, "--ems-repository-root", str(empty_ems)), ems_out)

    expected = [
        ("absent", entry.OUTPUT_ROOT_ABSENT),
        ("twice", "PACKAGE_ALREADY_SEALED"),
        ("manifest", entry.FIXTURE_MANIFEST_UNUSABLE),
        ("ems", launcher.EMS_AUTHORITY_UNREADABLE),
    ]
    assert [(label, code) for label, _s, _o, code, _l in seen] == expected
    for label, status, stdout, _code, _listing_after in seen:
        assert status == launcher.EXIT_REFUSED, label
        assert stdout == "", label
    assert _listing(ems_out) == [] and _listing(no_manifest_out) == []
    assert hygiene.real_evidence_state() == before


# ---------------------------------------------------------------------------------------------
# Load-bearing legs
# ---------------------------------------------------------------------------------------------


def test_the_ems_authority_refusal_is_load_bearing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
) -> None:
    empty_ems = _fresh(tmp_path, "empty_ems")
    refused = (launcher.EXIT_REFUSED, "", launcher.EMS_AUTHORITY_UNREADABLE)
    argv = _argv(CLEAN, _fresh(tmp_path, "armed"), "--ems-repository-root", str(empty_ems))
    status, stdout, stderr = _run(capsys, argv)
    assert (status, stdout, _refusal_of(stderr)) == refused

    stamped = seam.ems_authority_records(helper_records)

    def unchecked(*, ems_repository_root):
        return copy.deepcopy(stamped)

    monkeypatch.setattr(launcher, RESOLVER_NAME, unchecked)
    disarmed_out = _fresh(tmp_path, "disarmed")
    argv = _argv(CLEAN, disarmed_out, "--ems-repository-root", str(empty_ems))
    status, _stdout, stderr = _run(capsys, argv)
    assert status == launcher.EXIT_OK and stderr == ""
    assert _listing(disarmed_out) == [entry.PACKAGE_FILE_NAME]

    monkeypatch.undo()
    argv = _argv(CLEAN, _fresh(tmp_path, "restored"), "--ems-repository-root", str(empty_ems))
    status, stdout, stderr = _run(capsys, argv)
    assert (status, stdout, _refusal_of(stderr)) == refused


def test_a_refused_output_location_resolves_nothing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
) -> None:
    calls = {"count": 0}
    real = launcher.resolve_real_applicability

    def spy(*, ems_repository_root):
        calls["count"] += 1
        return real(ems_repository_root=ems_repository_root)

    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, helper_records)
        monkeypatch.setattr(launcher, RESOLVER_NAME, spy)
        no_manifest = _fresh(tmp_path, "no_manifest")

        absent = tmp_path / "absent"
        status, stdout, stderr = _run(capsys, _argv(CLEAN, absent))
        assert (status, stdout, calls["count"]) == (launcher.EXIT_REFUSED, "", 0)
        assert _refusal_of(stderr) == "OUTPUT_ROOT_ABSENT"

        target = _fresh(tmp_path, "link_target")
        link = tmp_path / "link"
        _make_junction(target, link)
        status, stdout, stderr = _run(capsys, _argv(CLEAN, link))
        assert (status, stdout, calls["count"]) == (launcher.EXIT_REFUSED, "", 0)
        assert _refusal_of(stderr) == "OUTPUT_ROOT_IS_A_LINK"

        empty = _fresh(tmp_path, "empty")
        status, _stdout, stderr = _run(capsys, _argv(str(no_manifest), empty))
        assert (status, calls["count"]) == (launcher.EXIT_REFUSED, 1)
        assert _refusal_of(stderr) == entry.FIXTURE_MANIFEST_UNUSABLE

        # Leg: only the launcher's own pre-check is disarmed; the entry's private check stands.
        with monkeypatch.context() as disarm:
            disarm.setattr(entry, "output_refusal", lambda **kwargs: None)
            second_absent = tmp_path / "second_absent"
            before = calls["count"]
            status, stdout, stderr = _run(capsys, _argv(CLEAN, second_absent))
            assert (status, stdout) == (launcher.EXIT_REFUSED, "")
            assert calls["count"] == before + 1, "the resolver was reached with the pre-check off"
            assert _refusal_of(stderr) == "OUTPUT_ROOT_ABSENT"
            assert not second_absent.exists()
        assert launcher.resolve_real_applicability is spy
        third_absent = tmp_path / "third_absent"
        before = calls["count"]
        status, stdout, stderr = _run(capsys, _argv(CLEAN, third_absent))
        assert (status, stdout, calls["count"]) == (launcher.EXIT_REFUSED, "", before)
        assert _refusal_of(stderr) == "OUTPUT_ROOT_ABSENT"
        assert not third_absent.exists()


def test_the_argument_surface_refusal_is_load_bearing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
) -> None:
    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, helper_records)
        extra = ["--applicability", "x"]
        capsys.readouterr()
        with pytest.raises(SystemExit) as armed:
            launcher.main(_argv(CLEAN, _fresh(tmp_path, "armed"), *extra))
        assert armed.value.code == 2

        real_build = launcher.build_parser

        def widened():
            parser = real_build()
            parser.add_argument("--applicability")
            return parser

        monkeypatch.setattr(launcher, "build_parser", widened)
        disarmed_out = _fresh(tmp_path, "disarmed")
        status, _stdout, stderr = _run(capsys, _argv(CLEAN, disarmed_out, *extra))
        assert status == launcher.EXIT_OK and stderr == ""
        assert set(_package_sources(disarmed_out)) <= {evaluators.EMS_AUTHORITY, None}

        monkeypatch.undo()
        capsys.readouterr()
        with pytest.raises(SystemExit) as restored:
            launcher.main(_argv(CLEAN, _fresh(tmp_path, "restored"), *extra))
        assert restored.value.code == 2


def test_the_stamp_is_load_bearing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
) -> None:
    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, helper_records)
        first = _fresh(tmp_path, "first")
        status, _stdout, stderr = _run(capsys, _argv(CLEAN, first))
        assert status == launcher.EXIT_OK and stderr == ""

        monkeypatch.setattr(launcher, "_stamped", lambda record: dict(record))
        second = _fresh(tmp_path, "second")
        status, stdout, stderr = _run(capsys, _argv(CLEAN, second))
        assert (status, stdout) == (launcher.EXIT_REFUSED, "")
        assert _refusal_of(stderr) == entry.APPLICABILITY_STAMPS_NOT_UNIFORM
        assert _listing(second) == []

        monkeypatch.undo()
        third = _fresh(tmp_path, "third")
        status, _stdout, stderr = _run(capsys, _argv(CLEAN, third))
        assert status == launcher.EXIT_OK and stderr == ""
        assert _listing(third) == [entry.PACKAGE_FILE_NAME]


def test_the_launcher_command_is_importable_as_a_module() -> None:
    spec = importlib.util.find_spec("hayes_verify.fixture_package_launcher")
    assert spec is not None and spec.origin is not None
    assert Path(spec.origin).resolve() == LAUNCHER_PATH.resolve()
    assert (REPO_ROOT / "src") in Path(spec.origin).resolve().parents
    text = LAUNCHER_PATH.read_text(encoding="utf-8")
    assert text.rstrip("\n").endswith('if __name__ == "__main__":\n    raise SystemExit(main())')
    assert launcher.MODULE_NAME == "fixture_package_launcher"


# ---------------------------------------------------------------------------------------------
# CR37-W8 (plan 37-10): the launcher's own protected-tree refusal, through `main`
# ---------------------------------------------------------------------------------------------

FAKE_ROOT_FILES = (
    entry.DESIGN_RECORD_RELATIVE_PATH,
    entry.DESIGN_RULING_RELATIVE_PATH,
    entry.CRITERIA_RECORD_RELATIVE_PATH,
    entry.PACKAGE_SCHEMA_RELATIVE_PATH,
    entry.TEST_ONLY_SCHEMA_RELATIVE_PATH,
)


def _fake_launcher_root(case: Path) -> Path:
    """A repository root of its own under `case`, holding copies of the five bound files."""
    root = case / "root"
    for relative in FAKE_ROOT_FILES:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / relative).read_bytes())
    return root


def _share_spelling(path: Path, host: str = "localhost") -> Path:
    text = str(path)
    if len(text) < 3 or text[1] != ":" or text[2] != "\\":
        raise ValueError(f"not an absolute drive-letter path: {text}")
    return Path("\\\\" + host + "\\" + text[0] + "$" + text[2:])


def _share_reachable(path: Path) -> bool:
    try:
        return _share_spelling(path).is_dir()
    except (OSError, ValueError):
        return False


def test_the_launcher_refuses_a_protected_tree_under_its_own_root(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
) -> None:
    before = hygiene.real_evidence_state()
    calls = {"count": 0}
    real = launcher.resolve_real_applicability

    def spy(*, ems_repository_root):
        calls["count"] += 1
        return real(ems_repository_root=ems_repository_root)

    ems = str(measurement.EMS_ROOT)
    reachable = _share_reachable(_fresh(tmp_path, "probe"))
    print("SHARE_FORM observed" if reachable else "SHARE_FORM unreachable")

    def prepare(name: str, present: bool) -> tuple[Path, Path, Path]:
        case = _fresh(tmp_path, name)
        root = _fake_launcher_root(case)
        out = root / "evidence" / "x"
        if present:
            out.mkdir(parents=True)
        monkeypatch.setattr(launcher, "REPOSITORY_ROOT", root)
        return case, root, out

    def once(case: Path, output: Path) -> tuple[int, str, str, bool, int]:
        listing = _listing(case)
        start = calls["count"]
        status, stdout, stderr = _run(capsys, _argv(CLEAN, output, "--ems-repository-root", ems))
        return status, stdout, stderr, _listing(case) == listing, calls["count"] - start

    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, helper_records)
        monkeypatch.setattr(launcher, RESOLVER_NAME, spy)
        plans = [("absent", False, False), ("present", True, False)]
        if reachable:
            plans += [("share_absent", False, True), ("share_present", True, True)]
        readings = []
        for label, present, shared in plans:
            case, _root, out = prepare(label, present)
            readings.append((label, *once(case, _share_spelling(out) if shared else out)))

        leg_case, _leg_root, leg_out = prepare("leg_one", True)
        with monkeypatch.context() as pre_check_off:
            pre_check_off.setattr(entry, "output_refusal", lambda **_keywords: None)
            leg_one = once(leg_case, leg_out)

        armed_case, _armed_root, armed_out = prepare("leg_two_armed", True)
        armed = once(armed_case, armed_out)
        open_case, open_root, open_out = prepare("leg_two", True)
        with monkeypatch.context() as predicate_off:
            predicate_off.setattr(entry, "_output_outside_protected_trees", lambda *_a, **_k: True)
            leg_two = once(open_case, open_out)
        written = (open_root / "evidence" / "x" / entry.PACKAGE_FILE_NAME).is_file()
        restored_case, _restored_root, restored_out = prepare("leg_two_restored", True)
        restored = once(restored_case, restored_out)

    for label, status, stdout, stderr, unchanged, spied in readings:
        assert status == launcher.EXIT_REFUSED, f"PLANT_ACCEPTED {label} status {status}"
        assert stdout == "", (label, stdout)
        refusal = _refusal_of(stderr)
        assert refusal == "OUTPUT_UNDER_PROTECTED_TREE", f"PLANT_ACCEPTED {label} {refusal}"
        assert unchanged, label
        assert spied == 0, (label, spied)

    status, stdout, stderr, unchanged, spied = leg_one
    assert (status, stdout, spied) == (launcher.EXIT_REFUSED, "", 1), leg_one
    assert _refusal_of(stderr) == "OUTPUT_UNDER_PROTECTED_TREE"
    assert unchanged

    for reading in (armed, restored):
        assert reading[0] == launcher.EXIT_REFUSED, reading
        assert _refusal_of(reading[2]) == "OUTPUT_UNDER_PROTECTED_TREE"
        assert reading[3] and reading[4] == 0, reading
    assert leg_two[0] == launcher.EXIT_OK and leg_two[2] == "", leg_two
    assert written
    assert hygiene.real_evidence_state() == before


# ---------------------------------------------------------------------------------------------
# CR37-C2 (plan 37-10): the launcher accepts only the bound authority document
# ---------------------------------------------------------------------------------------------

COUNTS_RECORD = REPO_ROOT / "docs" / "demo3" / "EXPECTED_COUNTS_POST_CRITERIA.json"
GOLDEN_PACKAGE = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"
FORGED_BYTES = b'{"forged": true}\n'
NOT_BOUND = "EMS_AUTHORITY_NOT_BOUND"


def _applicability_basis() -> dict:
    return json.loads(COUNTS_RECORD.read_bytes().decode("utf-8"))["applicability_basis"]


def _bound_blob() -> str:
    return _applicability_basis()["authority_blob"]


def _replace_ref(repo: Path, replaced: str, replacement: str, base: Path) -> None:
    _throwaway_git(repo, "update-ref", f"refs/replace/{replaced}", replacement, tmp_path=base)


def _store_blob(repo: Path, base: Path, name: str, content: bytes) -> str:
    scratch = base / f"{name}.bin"
    scratch.write_bytes(content)
    return _throwaway_git(repo, "hash-object", "-w", "--", str(scratch), tmp_path=base)


def _genuine_authority_bytes() -> bytes:
    return resolution.reader.read_blob_bytes(_bound_blob(), repository_root=measurement.EMS_ROOT)


@pytest.fixture(scope="module")
def forged_repositories(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Path]:
    """Four scratch repositories under a temporary directory; none is the real EMS checkout.
    A: the reviewer's. B: the bound blob id named, the blob replaced. C: A plus the genuine blob
    stored unreferenced. D: a replaced pin over a tree that holds the genuine blob."""
    base = tmp_path_factory.mktemp("forged")
    pin = resolution.CONFIRMED_EMS_PIN
    genuine = _genuine_authority_bytes()
    found: dict[str, Path] = {}

    repo, commit = builders._throwaway_repository_with_registry_blob(
        base, name="forgedA", content=FORGED_BYTES
    )
    _replace_ref(repo, pin, commit, base)
    found["A"] = repo

    repo, commit = builders._throwaway_repository_with_registry_entry(
        base, name="forgedB", mode="100644", object_type="blob", object_id=_bound_blob()
    )
    forged = _store_blob(repo, base, "forgedB-blob", FORGED_BYTES)
    _replace_ref(repo, pin, commit, base)
    _replace_ref(repo, _bound_blob(), forged, base)
    found["B"] = repo

    repo, commit = builders._throwaway_repository_with_registry_blob(
        base, name="forgedC", content=FORGED_BYTES
    )
    _replace_ref(repo, pin, commit, base)
    _store_blob(repo, base, "forgedC-genuine", genuine)
    found["C"] = repo

    repo, commit = builders._throwaway_repository_with_registry_blob(
        base, name="genuineD", content=genuine
    )
    _replace_ref(repo, pin, commit, base)
    found["D"] = repo
    return found


@pytest.fixture(scope="module")
def unchecked_records(forged_repositories: dict[str, Path]) -> dict[str, dict]:
    """The stamped records the resolver gives for each scratch repository, before any check."""
    found: dict[str, dict] = {}
    for name, repo in forged_repositories.items():
        found[name] = {
            control_id: launcher._stamped(
                resolution.resolve_control_applicability(
                    control_id,
                    ems_commit=resolution.CONFIRMED_EMS_PIN,
                    ems_repository_root=repo,
                    target_classification=None,
                )
            )
            for control_id in CONTROL_IDS
        }
    return found


def _main_reading(
    capsys: pytest.CaptureFixture, tmp_path: Path, name: str, repo: Path
) -> tuple[int, str, str, Path]:
    out = _fresh(tmp_path, name)
    status, stdout, stderr = _run(capsys, _argv(CLEAN, out, "--ems-repository-root", str(repo)))
    return status, stdout, stderr, out


def test_a_forged_ems_repository_is_refused_before_the_entry_runs(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    forged_repositories: dict[str, Path],
) -> None:
    before = hygiene.real_evidence_state()
    control_repo, control_commit = builders._throwaway_repository_with_registry_blob(
        tmp_path, name="controlA", content=FORGED_BYTES
    )
    assert control_commit != resolution.CONFIRMED_EMS_PIN
    status, stdout, stderr, _out = _main_reading(capsys, tmp_path, "control_out", control_repo)
    assert (status, stdout, _refusal_of(stderr)) == (
        launcher.EXIT_REFUSED,
        "",
        launcher.EMS_AUTHORITY_UNREADABLE,
    )

    calls = {"count": 0}
    real_run = entry.run_fixture

    def counting(**keywords):
        calls["count"] += 1
        return real_run(**keywords)

    monkeypatch.setattr(entry, "run_fixture", counting)
    readings: dict[str, tuple] = {}
    for name in ("A", "B", "C"):
        start = calls["count"]
        status, stdout, stderr, out = _main_reading(
            capsys, tmp_path, f"forged_{name}", forged_repositories[name]
        )
        readings[name] = (status, stdout, stderr, _listing(out), calls["count"] - start)

    statuses = {name: (found[0], found[3]) for name, found in readings.items()}
    expected = {name: (launcher.EXIT_REFUSED, []) for name in readings}
    assert statuses == expected, f"PLANT_ACCEPTED {statuses}"
    assert launcher.EMS_AUTHORITY_NOT_BOUND == NOT_BOUND
    for name, (_status, stdout, stderr, listing, spied) in readings.items():
        assert stdout == "", name
        assert _refusal_of(stderr) == NOT_BOUND, name
        assert listing == [], name
        assert spied == 0, name
    assert hygiene.real_evidence_state() == before


def _half_table(
    forged_repositories: dict[str, Path], unchecked: dict[str, dict], helper_records: list[dict]
) -> dict[str, tuple[bool, bool]]:
    table = {
        name: (
            launcher._citations_bound(unchecked[name]),
            launcher._authority_bytes_bound(ems_repository_root=forged_repositories[name]),
        )
        for name in ("A", "B", "C", "D")
    }
    table["real"] = (
        launcher._citations_bound(seam.ems_authority_records(helper_records)),
        launcher._authority_bytes_bound(ems_repository_root=measurement.EMS_ROOT),
    )
    return table


def test_the_citation_binding_is_load_bearing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    helper_records: list[dict],
    forged_repositories: dict[str, Path],
    unchecked_records: dict[str, dict],
) -> None:
    repo = forged_repositories["C"]
    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, list(unchecked_records["C"].values()))
        armed = _main_reading(capsys, tmp_path, "armed", repo)
        assert armed[0] == launcher.EXIT_REFUSED, f"PLANT_ACCEPTED armed status {armed[0]}"
        assert _listing(armed[3]) == []
        assert _refusal_of(armed[2]) == NOT_BOUND

        monkeypatch.setattr(launcher, "_citations_bound", lambda _stamped: True, raising=False)
        disarmed = _main_reading(capsys, tmp_path, "disarmed", repo)
        written = (disarmed[3] / entry.PACKAGE_FILE_NAME).read_bytes()
        monkeypatch.undo()
        restored = _main_reading(capsys, tmp_path, "restored", repo)
    print("LEG CITATION", armed[0], disarmed[0], restored[0], _listing(restored[3]))

    assert disarmed[0] == launcher.EXIT_OK and disarmed[2] == "", disarmed[:3]
    assert _bound_blob().encode("utf-8") not in written
    assert restored[0] == launcher.EXIT_REFUSED and _refusal_of(restored[2]) == NOT_BOUND
    assert _listing(restored[3]) == []

    table = _half_table(forged_repositories, unchecked_records, helper_records)
    print("HALF TABLE", table)
    assert table == {
        "A": (False, False),
        "B": (True, False),
        "C": (False, True),
        "D": (True, True),
        "real": (True, True),
    }, table


def test_the_authority_content_binding_is_load_bearing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    forged_repositories: dict[str, Path],
    unchecked_records: dict[str, dict],
) -> None:
    repo = forged_repositories["B"]
    with pytest.MonkeyPatch.context() as cached:
        _use_cached_resolution(cached, list(unchecked_records["B"].values()))
        armed = _main_reading(capsys, tmp_path, "armed", repo)
        assert armed[0] == launcher.EXIT_REFUSED, f"PLANT_ACCEPTED armed status {armed[0]}"
        assert _listing(armed[3]) == []
        assert _refusal_of(armed[2]) == NOT_BOUND

        monkeypatch.setattr(
            launcher, "_authority_bytes_bound", lambda *, ems_repository_root: True, raising=False
        )
        disarmed = _main_reading(capsys, tmp_path, "disarmed", repo)
        written = (disarmed[3] / entry.PACKAGE_FILE_NAME).read_bytes()
        monkeypatch.undo()
        restored = _main_reading(capsys, tmp_path, "restored", repo)
    print("LEG CONTENT", armed[0], disarmed[0], restored[0], _listing(restored[3]))

    assert disarmed[0] == launcher.EXIT_OK and disarmed[2] == "", disarmed[:3]
    assert _bound_blob().encode("utf-8") in written
    assert restored[0] == launcher.EXIT_REFUSED and _refusal_of(restored[2]) == NOT_BOUND
    assert _listing(restored[3]) == []


def forty_hex_constants(source: str) -> list[str]:
    return [
        node.value
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and re.fullmatch(r"[0-9a-f]{40}", node.value)
    ]


def test_the_bound_authority_blob_is_the_committed_basis(
    tmp_path: Path, helper_records: list[dict]
) -> None:
    basis = _applicability_basis()
    assert launcher.BOUND_AUTHORITY_BLOB == basis["authority_blob"]
    assert resolution.CONFIRMED_EMS_PIN == basis["ems_pin"]
    assert resolution.EMS_APPLICABILITY_AUTHORITY_PATH == basis["authority_path"]
    for record in helper_records:
        (citation,) = record["applicability_rule_citations"]
        assert citation["blob"] == launcher.BOUND_AUTHORITY_BLOB, record["control_id"]

    source = LAUNCHER_PATH.read_text(encoding="utf-8")
    assert forty_hex_constants(source) == [launcher.BOUND_AUTHORITY_BLOB]
    other = "0" * 40
    assert other != launcher.BOUND_AUTHORITY_BLOB
    appendix = f'\nOTHER = "{other}"\n'
    planted = _planted_copy(tmp_path, "launcher_two_blobs.py", LAUNCHER_PATH, appendix)
    assert len(forty_hex_constants(planted.read_text(encoding="utf-8"))) == 2

    empty_id = hashlib.sha1(b"blob 0" + bytes(1)).hexdigest()
    assert launcher._git_blob_id(b"") == empty_id
    assert launcher._git_blob_id(_genuine_authority_bytes()) == launcher.BOUND_AUTHORITY_BLOB


def test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden(
    tmp_path: Path, capsys: pytest.CaptureFixture, forged_repositories: dict[str, Path]
) -> None:
    repo = forged_repositories["D"]
    status, stdout, stderr, out = _main_reading(capsys, tmp_path, "replaced", repo)
    assert (status, stderr) == (launcher.EXIT_OK, "")
    assert _listing(out) == [entry.PACKAGE_FILE_NAME]
    written = (out / entry.PACKAGE_FILE_NAME).read_bytes()
    golden = GOLDEN_PACKAGE.read_bytes()
    assert written == golden
    assert hashlib.sha256(written).hexdigest() == hashlib.sha256(golden).hexdigest()
    printed = json.loads(stdout.splitlines()[0])
    assert printed["sha256"] == hashlib.sha256(golden).hexdigest()
    print("REPOSITORY D", hashlib.sha256(written).hexdigest(), len(written))
