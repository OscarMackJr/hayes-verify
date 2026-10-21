"""Phase 42 plan 02: store-root refusals, load-bearing legs, required roots and SC3 no-new-file.

* Every test that reaches a write path passes a fake repository under `tmp_path` as
  `repository_root`, so a broken refusal can never write into the real tree. A test against the
  real repository root calls `store_root_refusal` only (D42-04).
* Every junction or symlink a test makes is registered and removed by the autouse `_remove_links`
  fixture, which hands `_LINKS` to `_remove_registered_links`; a junction into the real tree is made
  under the test's own `tmp_path` and is never written through, listed or walked (T-42-20).
* The refusal rows are the pre-registered measurement of the plan. A differing row is a developer
  stop, never a reason to tune the module or the expected row. `<junction to root>/docs` is
  accepted as ruled (R42-06, "Accept as ruled, pin it").
* A disarm leg rebinds one predicate on the store module through the `monkeypatch` fixture
  parameter, shows what follows, undoes the rebinding and shows the refusal again.

Spellings are copied from the demo3 fixture-run seal tests, never imported.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_store.py
"""

from __future__ import annotations

import ast
import copy
import inspect
import itertools
import os
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST

import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES

REPO_ROOT = Path(__file__).resolve().parent.parent
HAYES_COMMIT: Final[str] = "0123456789abcdef0123456789abcdef01234567"
FIXTURE_CORPUS_SHA256: Final[str] = "c" * 64

PROTECTED: Final[str] = "STORE_ROOT_UNDER_PROTECTED_TREE"
PLANNING: Final[str] = "STORE_ROOT_UNDER_PLANNING"
REPOSITORY_ROOT: Final[str] = "STORE_ROOT_IS_REPOSITORY_ROOT"
ABSENT: Final[str] = "STORE_ROOT_ABSENT"
LINK: Final[str] = "STORE_ROOT_IS_A_LINK"
EXPECTED_ROOT_CODES: Final[tuple[str, ...]] = (PROTECTED, PLANNING, REPOSITORY_ROOT, ABSENT, LINK)
EXPECTED_WRITE_CODES: Final[tuple[str, ...]] = (
    "STORE_RECORD_EXISTS",
    "STORE_WRITE_FAILED",
    "STORE_RUN_ABSENT",
    "STORE_LOG_NOT_INTACT",
    "STORE_TRANSITION_ILLEGAL",
    "STORE_SEQUENCE_TAKEN",
    "STORE_JOURNAL_NOT_INTACT",
    "STORE_JOURNAL_SEQUENCE_TAKEN",
)
PRUNED_TOP_LEVEL: Final[frozenset[str]] = frozenset(
    {".git", ".venv", ".pytest-temp", ".pytest_cache"}
)
PRUNED_EVERYWHERE: Final[str] = "__pycache__"

_UNIQUE = itertools.count()
_LINKS: list[Path] = []


# ---------------------------------------------------------------------------------------------
# Link registry and teardown (T-42-20, Pitfall 7)
# ---------------------------------------------------------------------------------------------


def _remove_registered_links(registry: list[Path]) -> None:
    """Remove every registered link that still exists with `os.rmdir`, which removes a junction
    or a directory symlink and never its target, then empty the registry."""
    try:
        for link in registry:
            if os.path.lexists(link):
                os.rmdir(link)
    finally:
        registry.clear()


@pytest.fixture(autouse=True)
def _remove_links():
    yield
    _remove_registered_links(_LINKS)


def _make_junction(target: Path, link: Path, *, registry: list[Path]) -> Path:
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    registry.append(link)
    return link


def _make_symlink(target: Path, link: Path, *, registry: list[Path]) -> Path | None:
    """A directory symlink, or None when this machine cannot create one (the case is skipped)."""
    try:
        os.symlink(target, link, target_is_directory=True)
    except OSError:
        return None
    registry.append(link)
    return link


# ---------------------------------------------------------------------------------------------
# Fake repositories, spellings and listings
# ---------------------------------------------------------------------------------------------


def _case(tmp_path: Path) -> Path:
    case = tmp_path / f"case{next(_UNIQUE)}"
    case.mkdir()
    return case


def _fake_repository(tmp_path: Path, *, present: bool) -> Path:
    """A repository root of its own under `tmp_path`, with an empty `.git/` (WR42-02) and `docs/`,
    and with `evidence/`, `generated/` and `.planning/` when `present`. Nothing here is the real
    tree."""
    root = _case(tmp_path) / "root"
    (root / "docs").mkdir(parents=True)
    (root / ".git").mkdir()
    if present:
        for name in ("evidence", "generated", ".planning"):
            (root / name).mkdir()
    return root


def _v_nested(root: Path, present: bool):
    out = root / "evidence" / "demo1a_runs" / "x"
    if present:
        out.mkdir(parents=True, exist_ok=True)
    return out, None


def _v_equal_evidence(root: Path, present: bool):
    out = root / "evidence"
    if present:
        out.mkdir(parents=True, exist_ok=True)
    return out, None


def _v_equal_generated(root: Path, present: bool):
    out = root / "generated"
    if present:
        out.mkdir(parents=True, exist_ok=True)
    return out, None


def _v_nested_generated(root: Path, present: bool):
    out = root / "generated" / "wave" / "x"
    if present:
        out.mkdir(parents=True, exist_ok=True)
    return out, None


def _v_relative_nested(root: Path, present: bool):
    if present:
        (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True, exist_ok=True)
    return Path("evidence/demo1a_runs/x"), root


def _v_relative_equal(root: Path, present: bool):
    if present:
        (root / "generated").mkdir(parents=True, exist_ok=True)
    return Path("generated"), root


def _v_dotdot_absolute(root: Path, present: bool):
    if present:
        (root / "evidence" / "x").mkdir(parents=True, exist_ok=True)
    return root / "docs" / ".." / "evidence" / "x", None


def _v_dotdot_relative(root: Path, present: bool):
    if present:
        (root / "generated" / "x").mkdir(parents=True, exist_ok=True)
    return Path("docs/../generated/x"), root


def _v_case_nested(root: Path, present: bool):
    if present:
        (root / "evidence" / "x").mkdir(parents=True, exist_ok=True)
    return root / "EVIDENCE" / "x", None


def _v_case_equal(root: Path, present: bool):
    if present:
        (root / "generated").mkdir(parents=True, exist_ok=True)
    return root / "Generated", None


PROTECTED_VARIANTS = {
    "nested": _v_nested,
    "equal_evidence": _v_equal_evidence,
    "equal_generated": _v_equal_generated,
    "nested_generated": _v_nested_generated,
    "relative_nested": _v_relative_nested,
    "relative_equal": _v_relative_equal,
    "dotdot_absolute": _v_dotdot_absolute,
    "dotdot_relative": _v_dotdot_relative,
    "case_nested": _v_case_nested,
    "case_equal": _v_case_equal,
}


def _share_spelling(path: Path, host: str = "localhost") -> Path:
    """The administrative share spelling of an absolute drive-letter path."""
    text = str(path)
    if len(text) < 3 or text[1] != ":" or text[2] != "\\":
        raise ValueError(f"not an absolute drive-letter path: {text}")
    return Path("\\\\" + host + "\\" + text[0] + "$" + text[2:])


def _extended_share_spelling(path: Path, host: str = "localhost") -> Path:
    """The extended `\\\\?\\UNC\\` spelling of the same share path."""
    return Path("\\\\?\\UNC\\" + str(_share_spelling(path, host))[2:])


def share_form_reachable(path: Path) -> bool:
    """Whether the localhost share spelling of `path` is an existing directory."""
    try:
        return _share_spelling(path).is_dir()
    except (OSError, ValueError):
        return False


def _share_variant(*segments: str, host: str = "localhost", extended: bool = False):
    def build(root: Path, present: bool) -> Path:
        (root / "evidence").mkdir(parents=True, exist_ok=True)
        (root / "generated").mkdir(parents=True, exist_ok=True)
        plain = root.joinpath(*segments)
        if present:
            plain.mkdir(parents=True, exist_ok=True)
        if extended:
            return _extended_share_spelling(plain, host)
        return _share_spelling(plain, host)

    return build


SHARE_VARIANTS = {
    "nested": _share_variant("evidence", "demo1a_runs", "x"),
    "equal_evidence": _share_variant("evidence"),
    "equal_generated": _share_variant("generated"),
    "nested_generated": _share_variant("generated", "wave", "x"),
    "case_nested": _share_variant("EVIDENCE", "x"),
    "loopback_address": _share_variant("evidence", "demo1a_runs", "x", host="127.0.0.1"),
    "extended_share": _share_variant("evidence", "demo1a_runs", "x", extended=True),
}


def _refusal(store_root: object, repository_root: object) -> str | None:
    return store.store_root_refusal(store_root=store_root, repository_root=repository_root)


def _refusal_from(store_root: object, repository_root: object, chdir_to: Path | None) -> str | None:
    if chdir_to is None:
        return _refusal(store_root, repository_root)
    with pytest.MonkeyPatch.context() as working_directory:
        working_directory.chdir(chdir_to)
        return _refusal(store_root, repository_root)


def _rglob_listing(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def _repository_listing(root: Path) -> list[str]:
    """Every directory, file and link under `root`, pruning the top-level `.git`, `.venv`,
    `.pytest-temp` and `.pytest_cache` and every `__pycache__`; links are never followed."""
    found: list[str] = []
    for current, directories, files in os.walk(root):
        base = Path(current)
        if base == root:
            directories[:] = [name for name in directories if name not in PRUNED_TOP_LEVEL]
        directories[:] = [name for name in directories if name != PRUNED_EVERYWHERE]
        for name in sorted(directories + files):
            full = base / name
            kind = "link" if (full.is_symlink() or full.is_junction()) else "entry"
            found.append(f"{kind}:{full.relative_to(root).as_posix()}")
    return sorted(found)


def _real_protected_state() -> list[tuple[str, int, int]]:
    """(relative path, size, mtime_ns) of every file under the real `evidence/` and `generated/`."""
    state: list[tuple[str, int, int]] = []
    for name in ("evidence", "generated"):
        for current, _directories, files in os.walk(REPO_ROOT / name):
            for file_name in files:
                full = Path(current) / file_name
                found = full.lstat()
                relative = full.relative_to(REPO_ROOT).as_posix()
                state.append((relative, found.st_size, found.st_mtime_ns))
    return sorted(state)


def _real_trees_are_plain_directories() -> bool:
    return all(
        (REPO_ROOT / name).is_dir()
        and not (REPO_ROOT / name).is_symlink()
        and not (REPO_ROOT / name).is_junction()
        for name in ("evidence", "generated", ".planning")
    )


def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)


def _authorization() -> dict:
    return copy.deepcopy(VALID_AUTHORIZATION)


def _manifest() -> dict:
    return chain.manifest_for(
        _request(),
        _authorization(),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )


# ---------------------------------------------------------------------------------------------
# Required roots, codes
# ---------------------------------------------------------------------------------------------

PUBLIC_FUNCTIONS: Final[tuple[str, ...]] = (
    "store_root_refusal",
    "submit_request",
    "append_event",
    "read_run",
    "read_journal",
)


def test_the_roots_are_required_keyword_arguments(tmp_path: Path) -> None:
    for function_name in PUBLIC_FUNCTIONS:
        parameters = inspect.signature(getattr(store, function_name)).parameters
        for root_name in ("store_root", "repository_root"):
            parameter = parameters[root_name]
            assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, (function_name, root_name)
            assert parameter.default is inspect.Parameter.empty, (function_name, root_name)
    with pytest.raises(TypeError):
        store.store_root_refusal(store_root=tmp_path)
    with pytest.raises(TypeError):
        store.read_journal(store_root=tmp_path)


# Round-2 ruling R2-WR42-03: the manifest writer is private, and keeps both roots required.
PRIVATE_ROOTED_FUNCTIONS: Final[tuple[str, ...]] = ("_write_manifest",)


def test_the_private_manifest_writer_keeps_required_root_arguments() -> None:
    for function_name in PRIVATE_ROOTED_FUNCTIONS:
        parameters = inspect.signature(getattr(store, function_name)).parameters
        for root_name in ("store_root", "repository_root"):
            parameter = parameters[root_name]
            assert parameter.kind is inspect.Parameter.KEYWORD_ONLY, (function_name, root_name)
            assert parameter.default is inspect.Parameter.empty, (function_name, root_name)


def test_write_manifest_is_not_public() -> None:
    """R2-WR42-03 / T-42-47: no public `write_manifest`, and `submit_request` is the only public
    function of the store whose source reaches `_write_manifest` (by AST over the module)."""
    assert not hasattr(store, "write_manifest")
    tree = ast.parse(Path(store.__file__).read_text(encoding="utf-8"))
    public = [
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and not node.name.startswith("_")
    ]
    assert {node.name for node in public} >= set(PUBLIC_FUNCTIONS)
    reaching = {
        node.name
        for node in public
        for inner in ast.walk(node)
        if isinstance(inner, ast.Name) and inner.id == "_write_manifest"
    }
    assert reaching == {"submit_request"}, sorted(reaching)


def _module_bindings(tree: ast.Module) -> dict[str, list[ast.AST]]:
    """Each module-level name and the nodes that bind it: a def or class, or an assignment's
    value (an alias, a lambda or any other expression)."""
    bindings: dict[str, list[ast.AST]] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bindings.setdefault(node.name, []).append(node)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name):
                        bindings.setdefault(name.id, []).append(node.value)
    return bindings


def public_names_reaching(tree: ast.Module, target: str) -> set[str]:
    """R3-WR42-03: the public module-level names (no leading underscore) from which `target` is
    reachable over the in-module reference graph. A def, class, lambda or assigned value has an
    edge to every module-level name it loads, and to every module-level name a string constant
    in it spells exactly (a `globals()[...]` lookup)."""
    bindings = _module_bindings(tree)
    edges: dict[str, set[str]] = {}
    for name, nodes in bindings.items():
        referenced: set[str] = set()
        for node in nodes:
            for inner in ast.walk(node):
                if isinstance(inner, ast.Name) and inner.id in bindings:
                    referenced.add(inner.id)
                elif isinstance(inner, ast.Constant) and inner.value in bindings:
                    referenced.add(inner.value)
        edges[name] = referenced
    reaching: set[str] = set()
    for start in bindings:
        if start.startswith("_"):
            continue
        seen = {start}
        pending = [start]
        while pending:
            for following in edges.get(pending.pop(), set()) - seen:
                seen.add(following)
                pending.append(following)
        if target in seen - {start}:
            reaching.add(start)
    return reaching


_MANIFEST_WRITER: Final[str] = "_write_manifest"
PUBLIC_REACH_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("public_alias", "publish_manifest = " + _MANIFEST_WRITER + "\n"),
    (
        "public_lambda",
        "publish_manifest = lambda m, **r: " + _MANIFEST_WRITER + "(m, **r)\n",
    ),
    (
        "public_def_through_private_relay",
        "def _relay(manifest, **roots):\n"
        "    return " + _MANIFEST_WRITER + "(manifest, **roots)\n"
        "\n\n"
        "def publish_manifest(manifest, **roots):\n"
        "    return _relay(manifest, **roots)\n",
    ),
)


def test_only_submit_request_reaches_the_manifest_writer() -> None:
    """R3-WR42-03 (round-3 ruling Q3): every public module-level name of the store, resolved
    through in-module aliases, lambdas and calls, and only `submit_request` reaches
    `_write_manifest`."""
    tree = ast.parse(Path(store.__file__).read_text(encoding="utf-8"))
    assert public_names_reaching(tree, _MANIFEST_WRITER) == {"submit_request"}


@pytest.mark.parametrize(
    ("name", "appended"), PUBLIC_REACH_PLANTS, ids=[plant[0] for plant in PUBLIC_REACH_PLANTS]
)
def test_the_public_reach_check_fires_on_planted_modules(name: str, appended: str) -> None:
    """Each planted public route to `_write_manifest`, appended to the real store's text, is
    reported by its public name."""
    text = Path(store.__file__).read_text(encoding="utf-8") + "\n\n" + appended
    reaching = public_names_reaching(ast.parse(text), _MANIFEST_WRITER)
    assert reaching == {"publish_manifest", "submit_request"}, (name, sorted(reaching))


def test_store_codes_equal_their_names_and_carry_no_outcome_token() -> None:
    assert store.ROOT_REFUSAL_CODES == EXPECTED_ROOT_CODES
    codes = EXPECTED_ROOT_CODES + EXPECTED_WRITE_CODES
    assert len(set(codes)) == len(codes) == 13
    for code in codes:
        assert getattr(store, code) == code, code
        assert code.startswith("STORE_"), code
        assert code not in CONTROL_OUTCOMES, code
    assert set(store.WRITE_REFUSAL_CODES) == set(EXPECTED_WRITE_CODES)
    assert store.SUBMISSION_RUN_OPENED == "RUN_OPENED"
    assert store.SUBMISSION_JOURNALED == "REQUEST_JOURNALED"
    for value in (store.SUBMISSION_RUN_OPENED, store.SUBMISSION_JOURNALED):
        assert value not in CONTROL_OUTCOMES, value


# ---------------------------------------------------------------------------------------------
# Refusal rows: the fake repository
# ---------------------------------------------------------------------------------------------


def test_store_root_refusals_on_every_spelling(tmp_path: Path) -> None:
    rows: list[tuple[str, str | None, str | None]] = []
    for label, variant in PROTECTED_VARIANTS.items():
        for present in (False, True):
            root = _fake_repository(tmp_path, present=present)
            store_root, chdir_to = variant(root, present)
            found = _refusal_from(store_root, root, chdir_to)
            rows.append((f"{label} present={present}", found, PROTECTED))

    root = _fake_repository(tmp_path, present=True)
    (root / ".planning" / "phases" / "x").mkdir(parents=True)
    rows.append((".planning", _refusal(root / ".planning", root), PLANNING))
    rows.append(
        (".planning/phases/x", _refusal(root / ".planning" / "phases" / "x", root), PLANNING)
    )
    rows.append((".PLANNING/x", _refusal(root / ".PLANNING" / "x", root), PLANNING))
    rows.append(("relative .planning/x", _refusal_from(Path(".planning/x"), root, root), PLANNING))
    rows.append(("root", _refusal(root, root), REPOSITORY_ROOT))
    rows.append(("docs/..", _refusal(root / "docs" / "..", root), REPOSITORY_ROOT))
    rows.append(("relative .", _refusal_from(Path("."), root, root), REPOSITORY_ROOT))

    case = root.parent
    ordinary = case / "ordinary"
    ordinary.mkdir()
    to_evidence = _make_junction(root / "evidence", case / "j_evidence", registry=_LINKS)
    to_planning = _make_junction(root / ".planning", case / "j_planning", registry=_LINKS)
    to_root = _make_junction(root, case / "j_root", registry=_LINKS)
    to_ordinary = _make_junction(ordinary, case / "j_ordinary", registry=_LINKS)
    rows.append(("junction -> evidence", _refusal(to_evidence, root), PROTECTED))
    rows.append(("junction -> .planning", _refusal(to_planning, root), PLANNING))
    rows.append(("junction -> root", _refusal(to_root, root), REPOSITORY_ROOT))
    rows.append(("<junction>/evidence", _refusal(to_root / "evidence", root), PROTECTED))
    rows.append(("<junction>/generated", _refusal(to_root / "generated", root), PROTECTED))
    rows.append(("<junction>/.planning", _refusal(to_root / ".planning", root), PLANNING))
    # R42-06 ("Accept as ruled, pin it"): only the final component is link-checked (D42-01).
    rows.append(("<junction>/docs", _refusal(to_root / "docs", root), None))
    rows.append(("junction -> ordinary", _refusal(to_ordinary, root), LINK))
    symlink = _make_symlink(ordinary, case / "s_ordinary", registry=_LINKS)
    if symlink is not None:
        rows.append(("symlink -> ordinary", _refusal(symlink, root), LINK))

    rows.append(("absent", _refusal(root / "absent", root), ABSENT))
    rows.append(("evidence_notes absent", _refusal(root / "evidence_notes", root), ABSENT))
    (root / "evidence_notes").mkdir()
    outside = case / "outside"
    outside.mkdir()
    rows.append(("docs", _refusal(root / "docs", root), None))
    rows.append(("evidence_notes present", _refusal(root / "evidence_notes", root), None))
    rows.append(("outside the fake repository", _refusal(outside, root), None))
    rows.append(("store_root 42", _refusal(42, root), PROTECTED))
    rows.append(("repository_root None", _refusal(root / "docs", None), PROTECTED))

    mismatches = [row for row in rows if row[1] != row[2]]
    assert mismatches == [], mismatches
    assert len(rows) >= 42, len(rows)


# ---------------------------------------------------------------------------------------------
# Refusal rows: the real repository root, through `store_root_refusal` only (D42-04)
# ---------------------------------------------------------------------------------------------


def test_store_root_refusals_against_the_real_repository_root() -> None:
    rows = (
        ("evidence", REPO_ROOT / "evidence", PROTECTED),
        ("generated", REPO_ROOT / "generated", PROTECTED),
        ("evidence/demo1a_runs", REPO_ROOT / "evidence" / "demo1a_runs", PROTECTED),
        ("EVIDENCE", REPO_ROOT / "EVIDENCE", PROTECTED),
        (".planning", REPO_ROOT / ".planning", PLANNING),
        ("root", REPO_ROOT, REPOSITORY_ROOT),
        # R42-05 ("Keep D42-01 as ruled"): roots under src/, tests/ and .git/ are accepted.
        ("src", REPO_ROOT / "src", None),
        ("tests", REPO_ROOT / "tests", None),
        (".git", REPO_ROOT / ".git", None),
    )
    found = [(label, _refusal(path, REPO_ROOT), expected) for label, path, expected in rows]
    mismatches = [row for row in found if row[1] != row[2]]
    assert mismatches == [], mismatches


def test_a_repository_root_that_is_not_a_repository_refuses(tmp_path: Path) -> None:
    # WR42-02 (review ruling Q3): a repository root that is not an existing directory holding
    # `.git` refuses with STORE_ROOT_UNDER_PROTECTED_TREE. Real-tree rows read only.
    assert (REPO_ROOT / ".git").is_dir()
    absent_root = Path(REPO_ROOT.anchor) / "does" / "not" / "exist"
    assert not absent_root.exists()
    rows: list[tuple[str, str | None, str | None]] = [
        ("real, absent", _refusal(REPO_ROOT / "evidence", absent_root), PROTECTED),
        ("real, src", _refusal(REPO_ROOT / "evidence", REPO_ROOT / "src"), PROTECTED),
        ("real, a file", _refusal(REPO_ROOT / "evidence", REPO_ROOT / "CLAUDE.md"), PROTECTED),
        ("real, the repository", _refusal(REPO_ROOT / "src", REPO_ROOT), None),
    ]
    root = _fake_repository(tmp_path, present=True)
    outside = root.parent / "outside"
    outside.mkdir()
    rows.append(("fake with .git/", _refusal(outside, root), None))
    without = _case(tmp_path) / "without"
    (without / "docs").mkdir(parents=True)
    rows.append(("fake without .git", _refusal(outside, without), PROTECTED))
    worktree_form = _case(tmp_path) / "worktree"
    worktree_form.mkdir()
    (worktree_form / ".git").write_bytes(b"gitdir: stand-in\n")
    rows.append(("fake with a .git file", _refusal(outside, worktree_form), None))
    rows.append(("fake, docs/ as root", _refusal(outside, root / "docs"), PROTECTED))
    mismatches = [row for row in rows if row[1] != row[2]]
    assert mismatches == [], mismatches


def test_the_repository_root_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    root = _fake_repository(tmp_path, present=True)
    (root / "evidence" / "x").mkdir()
    store_root, repository_root = root / "evidence" / "x", root / "docs"
    before = _refusal(store_root, repository_root)
    monkeypatch.setattr(store, "_is_repository_root", lambda *_a, **_k: True)
    disarmed = _refusal(store_root, repository_root)
    monkeypatch.undo()
    restored = _refusal(store_root, repository_root)
    assert (before, disarmed, restored) == (PROTECTED, None, PROTECTED)
    listing = _rglob_listing(root)
    with pytest.raises(store.StoreRefusedError) as raised:
        store._write_manifest(_manifest(), store_root=store_root, repository_root=repository_root)
    assert raised.value.code == PROTECTED
    assert _rglob_listing(root) == listing


def test_junction_relative_and_share_spellings_are_refused_against_the_real_root(
    tmp_path: Path,
) -> None:
    before = _real_protected_state()
    assert _real_trees_are_plain_directories()
    case = _case(tmp_path)
    rows: list[tuple[str, str | None, str | None]] = []

    to_evidence = _make_junction(REPO_ROOT / "evidence", case / "j_evidence", registry=_LINKS)
    to_generated = _make_junction(REPO_ROOT / "generated", case / "j_generated", registry=_LINKS)
    to_planning = _make_junction(REPO_ROOT / ".planning", case / "j_planning", registry=_LINKS)
    to_root = _make_junction(REPO_ROOT, case / "j_root", registry=_LINKS)
    to_docs = _make_junction(REPO_ROOT / "docs", case / "j_docs", registry=_LINKS)
    rows.append(("junction -> evidence", _refusal(to_evidence, REPO_ROOT), PROTECTED))
    rows.append(("junction -> generated", _refusal(to_generated, REPO_ROOT), PROTECTED))
    rows.append(("junction -> .planning", _refusal(to_planning, REPO_ROOT), PLANNING))
    rows.append(("junction -> root", _refusal(to_root, REPO_ROOT), REPOSITORY_ROOT))
    rows.append(("<junction>/evidence", _refusal(to_root / "evidence", REPO_ROOT), PROTECTED))
    rows.append(("<junction>/.planning", _refusal(to_root / ".planning", REPO_ROOT), PLANNING))
    # R42-06 ("Accept as ruled, pin it"), against the real root, read-only.
    rows.append(("<junction>/docs", _refusal(to_root / "docs", REPO_ROOT), None))
    rows.append(("junction -> docs", _refusal(to_docs, REPO_ROOT), LINK))

    relative_rows = (
        ("evidence", PROTECTED),
        ("evidence/demo1a_runs/x", PROTECTED),
        ("docs/../generated/x", PROTECTED),
        ("EVIDENCE/x", PROTECTED),
        (".planning", PLANNING),
        (".planning/x", PLANNING),
        (".", REPOSITORY_ROOT),
        ("docs/..", REPOSITORY_ROOT),
        ("docs", None),
        ("tests", None),
    )
    with pytest.MonkeyPatch.context() as working_directory:
        working_directory.chdir(REPO_ROOT)
        for text, expected in relative_rows:
            rows.append((f"relative {text}", _refusal(Path(text), REPO_ROOT), expected))

    reachable = share_form_reachable(REPO_ROOT)
    print("SHARE_FORM observed" if reachable else "SHARE_FORM unreachable")
    for name in ("evidence", "generated", ".planning", "docs", "tests"):
        plain = REPO_ROOT / name
        rows.append((f"share {name}", _refusal(_share_spelling(plain), REPO_ROOT), PROTECTED))
        extended = _extended_share_spelling(plain)
        rows.append((f"extended share {name}", _refusal(extended, REPO_ROOT), PROTECTED))
    rows.append(("share root", _refusal(_share_spelling(REPO_ROOT), REPO_ROOT), PROTECTED))
    if reachable:
        # Identity through a share-spelled repository root needs the share to be reachable.
        shared_root = _share_spelling(REPO_ROOT)
        rows.append(
            ("shared repository root", _refusal(REPO_ROOT / "evidence", shared_root), PROTECTED)
        )

    mismatches = [row for row in rows if row[1] != row[2]]
    assert mismatches == [], mismatches
    assert _real_protected_state() == before
    assert _real_trees_are_plain_directories()


def test_a_share_spelling_of_a_protected_tree_is_refused(tmp_path: Path) -> None:
    reachable = share_form_reachable(_case(tmp_path))
    print("SHARE_FORM observed" if reachable else "SHARE_FORM unreachable")
    rows: list[tuple[str, str | None]] = []
    for label, variant in SHARE_VARIANTS.items():
        for present in (True, False):
            root = _fake_repository(tmp_path, present=False)
            rows.append((f"{label} present={present}", _refusal(variant(root, present), root)))
    root = _fake_repository(tmp_path, present=True)
    ordinary = root.parent / "ordinary"
    ordinary.mkdir()
    rows.append(("ordinary directory", _refusal(_share_spelling(ordinary), root)))
    if reachable:
        (root / "evidence" / "demo1a_runs" / "x").mkdir(parents=True)
        shared_root = _share_spelling(root)
        found = _refusal(root / "evidence" / "demo1a_runs" / "x", shared_root)
        rows.append(("shared repository root", found))
    refused = [row for row in rows if row[1] != PROTECTED]
    assert refused == [], refused


# ---------------------------------------------------------------------------------------------
# Load-bearing legs (in-memory disarm, rule 11)
# ---------------------------------------------------------------------------------------------


def _drive_store_root_under_protected_tree(tmp_path: Path) -> str | None:
    root = _fake_repository(tmp_path, present=True)
    (root / "evidence" / "x").mkdir()
    return _refusal(root / "evidence" / "x", root)


def _drive_store_root_under_planning(tmp_path: Path) -> str | None:
    root = _fake_repository(tmp_path, present=True)
    (root / ".planning" / "x").mkdir()
    return _refusal(root / ".planning" / "x", root)


def _drive_store_root_is_repository_root(tmp_path: Path) -> str | None:
    root = _fake_repository(tmp_path, present=True)
    return _refusal(root, root)


def _drive_store_root_absent(tmp_path: Path) -> str | None:
    root = _fake_repository(tmp_path, present=True)
    return _refusal(root / "absent", root)


def _drive_store_root_is_a_link(tmp_path: Path) -> str | None:
    root = _fake_repository(tmp_path, present=True)
    ordinary = root.parent / "ordinary"
    ordinary.mkdir()
    link = _make_junction(ordinary, root.parent / "link", registry=_LINKS)
    return _refusal(link, root)


ROOT_LEGS: Final[tuple] = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in store._ROOT_CHECKS
)


def leg_problems(legs: tuple, declared: set) -> dict:
    """What is wrong with a leg table: positions with no leg, legs naming no declared position,
    positions with two legs, and drivers not named `_drive_<code lower>`."""
    keys = [(code, predicate) for code, predicate, _driver in legs]
    return {
        "unlegged": sorted(declared - set(keys)),
        "undeclared": sorted(set(keys) - declared),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
        "misnamed": sorted(
            code for code, _predicate, driver in legs if driver.__name__ != "_drive_" + code.lower()
        ),
    }


def _clean_of_problems(problems: dict) -> bool:
    return all(not found for found in problems.values())


@pytest.mark.parametrize(
    ("code", "predicate_name", "driver"), ROOT_LEGS, ids=[leg[0] for leg in ROOT_LEGS]
)
def test_each_root_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in store._ROOT_CHECKS
    assert callable(getattr(store, predicate_name)), predicate_name
    before = driver(tmp_path)
    monkeypatch.setattr(store, predicate_name, lambda *_a, **_k: True)
    follow_on = driver(tmp_path)
    monkeypatch.undo()
    restored = driver(tmp_path)
    assert before == code, (before, code)
    assert follow_on != code, (follow_on, code)
    assert restored == code, (restored, code)


def test_every_root_code_has_exactly_one_leg(tmp_path: Path) -> None:
    declared = set(store._ROOT_CHECKS)
    problems = leg_problems(ROOT_LEGS, declared)
    assert _clean_of_problems(problems), problems
    assert len(ROOT_LEGS) == 5
    assert [code for code, _predicate, _driver in ROOT_LEGS] == list(EXPECTED_ROOT_CODES)
    assert [driver(tmp_path) for _code, _predicate, driver in ROOT_LEGS] == list(
        EXPECTED_ROOT_CODES
    )
    duplicated = leg_problems(ROOT_LEGS + (ROOT_LEGS[0],), declared)
    assert duplicated["duplicated"] == [(ROOT_LEGS[0][0], ROOT_LEGS[0][1])], duplicated
    missing = leg_problems(ROOT_LEGS[1:], declared)
    assert missing["unlegged"] == [(ROOT_LEGS[0][0], ROOT_LEGS[0][1])], missing
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)


# ---------------------------------------------------------------------------------------------
# Refusal before creation, malformed run ids
# ---------------------------------------------------------------------------------------------


def _refused_roots(tmp_path: Path) -> tuple[tuple[str, Path, Path], ...]:
    root = _fake_repository(tmp_path, present=True)
    (root / "evidence" / "store").mkdir()
    (root / ".planning" / "store").mkdir()
    ordinary = root.parent / "ordinary"
    ordinary.mkdir()
    link = _make_junction(ordinary, root.parent / "link", registry=_LINKS)
    return (
        (PROTECTED, root / "evidence" / "store", root),
        (PLANNING, root / ".planning" / "store", root),
        (REPOSITORY_ROOT, root, root),
        (ABSENT, root.parent / "absent", root),
        (LINK, link, root),
    )


def _call_every_public_write_and_read(store_root: Path, repository_root: Path) -> list:
    roots = {"store_root": store_root, "repository_root": repository_root}
    run_id = _manifest()["run_id"]
    calls = (
        lambda: store.submit_request(
            _request(),
            _authorization(),
            consumed_ids=frozenset(),
            now=NOW,
            hayes_code_commit=HAYES_COMMIT,
            fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
            **roots,
        ),
        lambda: store._write_manifest(_manifest(), **roots),
        lambda: store.append_event(
            run_id=run_id, entered_state=lifecycle.RECEIVED, entered_at_utc=NOW, **roots
        ),
        lambda: store.read_run(run_id=run_id, **roots),
        lambda: store.read_journal(**roots),
    )
    codes = []
    for call in calls:
        with pytest.raises(store.StoreRefusedError) as raised:
            call()
        codes.append(raised.value.code)
    return codes


def test_every_root_refusal_fires_before_anything_is_created(tmp_path: Path) -> None:
    refused = _refused_roots(tmp_path)
    before = _rglob_listing(tmp_path)
    for code, store_root, repository_root in refused:
        codes = _call_every_public_write_and_read(store_root, repository_root)
        assert codes == [code] * 5, (code, codes)
    assert _rglob_listing(tmp_path) == before
    assert not (refused[3][1]).exists()


MALFORMED_RUN_IDS: Final[tuple[object, ...]] = (
    "../evidence",
    "SVC-" + "g" * 64,
    "SVC-" + "A" * 64,
    "SVC-" + "a" * 63,
    "svc-" + "a" * 64,
    "SVC-" + "a" * 64 + "/x",
    42,
    None,
)


def test_a_malformed_run_id_is_refused_before_any_path_is_built(tmp_path: Path) -> None:
    repository = _fake_repository(tmp_path, present=True)
    store_root = repository.parent / "store"
    store_root.mkdir()
    roots = {"store_root": store_root, "repository_root": repository}
    before = _rglob_listing(tmp_path)
    for run_id in MALFORMED_RUN_IDS:
        with pytest.raises(ValueError):
            store.append_event(
                run_id=run_id, entered_state=lifecycle.RECEIVED, entered_at_utc=NOW, **roots
            )
        with pytest.raises(ValueError):
            store.read_run(run_id=run_id, **roots)
    assert _rglob_listing(tmp_path) == before


# ---------------------------------------------------------------------------------------------
# Link teardown (T-42-20, T-42-42)
# ---------------------------------------------------------------------------------------------


def test_the_link_teardown_removes_every_registered_link_and_only_the_link(
    tmp_path: Path,
) -> None:
    case = _case(tmp_path)
    target = case / "target"
    target.mkdir()
    payload = b"kept bytes\n"
    (target / "kept.txt").write_bytes(payload)
    registry: list[Path] = []
    throwaway: list[Path] = []
    junction = _make_junction(target, case / "junction", registry=registry)
    _LINKS.append(junction)
    symlink = _make_symlink(target, case / "symlink", registry=registry)
    if symlink is not None:
        _LINKS.append(symlink)
    kept = _make_junction(target, case / "kept_junction", registry=throwaway)
    _LINKS.append(kept)
    made = list(registry)
    assert len(made) == (2 if symlink is not None else 1)

    _remove_registered_links(registry)

    assert registry == []
    for link in made:
        assert not os.path.lexists(link), link
    assert target.is_dir()
    assert (target / "kept.txt").read_bytes() == payload
    assert os.path.lexists(kept)
    _remove_registered_links(throwaway)
    assert not os.path.lexists(kept)
    assert throwaway == []
    assert (target / "kept.txt").read_bytes() == payload

    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    fixtures = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_remove_links"
    ]
    assert len(fixtures) == 1
    calls = [
        node
        for node in ast.walk(fixtures[0])
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_remove_registered_links"
    ]
    assert len(calls) == 1
    assert len(calls[0].args) == 1 and not calls[0].keywords
    assert isinstance(calls[0].args[0], ast.Name) and calls[0].args[0].id == "_LINKS"


# ---------------------------------------------------------------------------------------------
# SC3 / LIFE-04: no new file in the repository
# ---------------------------------------------------------------------------------------------


def test_a_store_test_run_leaves_no_new_file_in_the_repository(tmp_path: Path) -> None:
    before = _repository_listing(REPO_ROOT)
    protected_before = _real_protected_state()

    for name, expected in (
        ("evidence", PROTECTED),
        ("generated", PROTECTED),
        (".planning", PLANNING),
    ):
        assert _refusal(REPO_ROOT / name, REPO_ROOT) == expected, name
    assert _refusal(REPO_ROOT, REPO_ROOT) == REPOSITORY_ROOT

    repository = _fake_repository(tmp_path, present=True)
    store_root = repository.parent / "store"
    store_root.mkdir()
    roots = {"store_root": store_root, "repository_root": repository}
    opened = store.submit_request(
        _request(),
        _authorization(),
        consumed_ids=frozenset(),
        now=NOW,
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
        **roots,
    )
    assert opened == (store.SUBMISSION_RUN_OPENED, _manifest()["run_id"])
    with pytest.raises(store.StoreRefusedError) as raised:
        store._write_manifest(_manifest(), **roots)
    assert raised.value.code == "STORE_RECORD_EXISTS"
    refused_request = _request()
    refused_request["unexpected_field"] = "x"
    journaled = store.submit_request(
        refused_request,
        _authorization(),
        consumed_ids=frozenset(),
        now=NOW,
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
        **roots,
    )
    assert journaled[0] == store.SUBMISSION_JOURNALED
    run_id = opened[1]
    store.append_event(run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=NOW, **roots)
    manifest, events = store.read_run(run_id=run_id, **roots)
    assert [name for name, _data in events] == [
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
        "0004-CONSUMED.json",
    ]
    assert chain.verify_chain(manifest, events) == ()
    entries = store.read_journal(**roots)
    assert [name for name, _data in entries] == [journaled[1]]

    assert _repository_listing(REPO_ROOT) == before
    assert _real_protected_state() == protected_before


def test_the_repository_listing_reports_a_planted_file(tmp_path: Path) -> None:
    stand_in = _case(tmp_path) / "repository"
    for directory in (
        ".git",
        ".venv",
        ".pytest-temp",
        ".pytest_cache",
        "src/__pycache__",
        "docs",
        "src/nested/.git",
    ):
        (stand_in / directory).mkdir(parents=True)
    before = _repository_listing(stand_in)
    planted_visible = ("src/new_module.py", "docs/new_note.md", "src/nested/.git/inner.txt")
    planted_hidden = (
        ".git/hidden.txt",
        ".venv/hidden.txt",
        ".pytest-temp/hidden.txt",
        ".pytest_cache/hidden.txt",
        "src/__pycache__/hidden.pyc",
    )
    for relative in planted_visible + planted_hidden:
        (stand_in / relative).write_bytes(b"planted\n")
    after = _repository_listing(stand_in)
    added = sorted(set(after) - set(before))
    assert added == sorted(f"entry:{relative}" for relative in planted_visible), added


# ---------------------------------------------------------------------------------------------
# CR42-01 (review ruling Q1, "Reuse STORE_ROOT_IS_A_LINK"): a link below the store root
# ---------------------------------------------------------------------------------------------

BELOW_ROOT_COMPONENTS: Final[tuple[str, ...]] = ("runs", "run", "events", "journal")


def _target_snapshot(root: Path) -> list[tuple[str, bytes | None]]:
    """Every path under `root` with its bytes, None for a directory; links are never followed."""
    state: list[tuple[str, bytes | None]] = []
    for current, directories, files in os.walk(root):
        base = Path(current)
        for name in directories:
            state.append(((base / name).relative_to(root).as_posix(), None))
        for name in files:
            full = base / name
            state.append((full.relative_to(root).as_posix(), full.read_bytes()))
    return sorted(state, key=lambda item: item[0])


def _copy_tree(source: Path, destination: Path) -> None:
    """Copy the plain directory `source` into the existing directory `destination`, by bytes."""
    for path in sorted(source.rglob("*")):
        copied = destination / path.relative_to(source)
        if path.is_dir():
            copied.mkdir(parents=True, exist_ok=True)
        else:
            copied.write_bytes(path.read_bytes())


def _planted_link_store(tmp_path: Path, component: str) -> tuple[Path, Path, str, Path]:
    """A store whose `component` is a junction into the fake repository's `evidence/planted`.

    The junction target holds a byte copy of what the plain component holds in a store that opened
    one run and journaled one refusal. Returns `(store_root, repository, run_id, target)`; the
    junction is registered for the autouse teardown.
    """
    repository = _fake_repository(tmp_path, present=True)
    source = repository.parent / "source"
    source.mkdir()
    source_roots = {"store_root": source, "repository_root": repository}
    submitted = {
        "consumed_ids": frozenset(),
        "now": NOW,
        "hayes_code_commit": HAYES_COMMIT,
        "fixture_corpus_sha256": FIXTURE_CORPUS_SHA256,
    }
    opened = store.submit_request(_request(), _authorization(), **submitted, **source_roots)
    journaled = store.submit_request(42, _authorization(), **submitted, **source_roots)
    assert opened[0] == store.SUBMISSION_RUN_OPENED
    assert journaled[0] == store.SUBMISSION_JOURNALED
    run_id = opened[1]
    store_root = repository.parent / "store"
    store_root.mkdir()
    target = repository / "evidence" / "planted"
    target.mkdir()
    if component == "runs":
        _copy_tree(source / "runs", target)
        _make_junction(target, store_root / "runs", registry=_LINKS)
    elif component == "run":
        (store_root / "runs").mkdir()
        _copy_tree(source / "runs" / run_id, target)
        _make_junction(target, store_root / "runs" / run_id, registry=_LINKS)
    elif component == "events":
        run_directory = store_root / "runs" / run_id
        run_directory.mkdir(parents=True)
        manifest = (source / "runs" / run_id / "manifest.json").read_bytes()
        (run_directory / "manifest.json").write_bytes(manifest)
        _copy_tree(source / "runs" / run_id / "events", target)
        _make_junction(target, run_directory / "events", registry=_LINKS)
    else:
        _copy_tree(source / "journal", target)
        _make_junction(target, store_root / "journal", registry=_LINKS)
    return store_root, repository, run_id, target


def _code_of(call) -> str:
    try:
        call()
    except store.StoreRefusedError as refused:
        return refused.code
    return "NOT_REFUSED"


def _read_outcome(store_root: Path, repository: Path, run_id: str, component: str) -> str:
    roots = {"store_root": store_root, "repository_root": repository}
    if component == "journal":
        return _code_of(lambda: store.read_journal(**roots))
    return _code_of(lambda: store.read_run(run_id=run_id, **roots))


@pytest.mark.parametrize("component", BELOW_ROOT_COMPONENTS)
def test_a_link_below_the_store_root_is_refused_on_every_path(
    tmp_path: Path, component: str
) -> None:
    store_root, repository, run_id, target = _planted_link_store(tmp_path, component)
    roots = {"store_root": store_root, "repository_root": repository}
    submitted = {
        "consumed_ids": frozenset(),
        "now": NOW,
        "hayes_code_commit": HAYES_COMMIT,
        "fixture_corpus_sha256": FIXTURE_CORPUS_SHA256,
    }
    before = _target_snapshot(target)
    assert before != []
    assert store.store_root_refusal(**roots) is None
    calls = {
        "read_journal": lambda: store.read_journal(**roots),
        "submit_refused": lambda: store.submit_request(42, _authorization(), **submitted, **roots),
    }
    if component != "journal":
        calls = {
            "read_run": lambda: store.read_run(run_id=run_id, **roots),
            "append_event": lambda: store.append_event(
                run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=NOW, **roots
            ),
            "_write_manifest": lambda: store._write_manifest(_manifest(), **roots),
            "submit_accepted": lambda: store.submit_request(
                _request(), _authorization(), **submitted, **roots
            ),
        }
    found = {label: _code_of(call) for label, call in calls.items()}
    assert found == {label: LINK for label in calls}, found
    assert _target_snapshot(target) == before
    assert not any(name.startswith(".record-") for name, _data in _target_snapshot(target))


@pytest.mark.parametrize("component", BELOW_ROOT_COMPONENTS)
def test_the_link_below_root_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, component: str
) -> None:
    store_root, repository, run_id, target = _planted_link_store(tmp_path, component)
    before_state = _target_snapshot(target)
    before = _read_outcome(store_root, repository, run_id, component)
    monkeypatch.setattr(store, "_link_free", lambda *_a, **_k: True)
    disarmed = _read_outcome(store_root, repository, run_id, component)
    monkeypatch.undo()
    restored = _read_outcome(store_root, repository, run_id, component)
    assert (before, disarmed, restored) == (LINK, "NOT_REFUSED", LINK)
    assert _target_snapshot(target) == before_state
