"""Phase 46 closing review packet (46-05): quote and derived blocks, read at a commit by code.

Not a test file. The packet is prepared by an agent and rules on nothing. Every passage it quotes
is sliced by code from a committed source, between a start and an end marker that each occur
exactly once, and every list it derives is recomputed from a committed source by a named locator.
Both kinds of block are fenced by marker lines, so that the wording sweeps read only the
agent-prepared text (`scannable_text`). Nothing here paraphrases, shortens or annotates a quote.

`subprocess` is used only to run read-only `git` verbs (`show`, `log`, `ls-tree`, `ls-files`,
`rev-parse`, `grep`, `cat-file`) as argument lists, and, from K on, one isolated (`-I`) run of the
venv interpreter over K's own tree (WR46R3-02); it is the only process-capable import, and nothing
here is network-capable.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v6_closing_packet as p; print(p.render_review_packet(repository_root=p.REPO_ROOT))"
"""

from __future__ import annotations

import fnmatch
import functools
import hashlib
import json
import re
import subprocess
import tempfile
import unicodedata
from collections.abc import Callable
from pathlib import Path
from typing import Final, NamedTuple, TypeVar

import demo3_run_request_builder as builder
import v6_closing_gate as g

from hayes_verify import (
    run_service_entry,
    run_service_lifecycle,
    run_service_request,
    run_service_terminal,
)

REPO_ROOT: Final[Path] = g.REPO_ROOT

# The src modules a `py` locator may name, bound by static import; nothing is imported by name.
PY_MODULES: Final[dict[str, object]] = {
    "hayes_verify.run_service_entry": run_service_entry,
    "hayes_verify.run_service_lifecycle": run_service_lifecycle,
    "hayes_verify.run_service_request": run_service_request,
    "hayes_verify.run_service_terminal": run_service_terminal,
}


class QuoteMarkerError(ValueError):
    """A start or end marker that does not occur exactly once, or a source holding a CR."""


class LocatorError(ValueError):
    """A locator that does not parse, or names something it may not read."""


# ---------------------------------------------------------------------------------------------
# Read-only git
# ---------------------------------------------------------------------------------------------


def _run_git(root: str, *args: str) -> tuple[int, bytes]:
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", root, *args],
        capture_output=True,
        check=False,
        timeout=120,
    )
    return completed.returncode, completed.stdout


# IN46-04 / IN46R2-05: only calls whose answer is fixed by their arguments are cached: each names
# a full commit or an object id, never HEAD, a branch or the working tree.
_git: Final = functools.cache(_run_git)

# IN46-04 / IN46R2-05: HEAD, the index, the ledger and working-tree bytes are read once per
# top-level call (`snapshot`) and forgotten when it returns, so that one render or one check sees
# one HEAD and one working tree, and no later call sees a stale one.
_SNAPSHOTS: Final[list[dict[tuple[str, ...], object]]] = []
_T = TypeVar("_T")


def _live(key: tuple[str, ...], compute: Callable[[], _T]) -> _T:
    if not _SNAPSHOTS:
        return compute()
    memo = _SNAPSHOTS[-1]
    if key not in memo:
        memo[key] = compute()
    return memo[key]  # type: ignore[return-value]


def snapshot(function: Callable[..., _T]) -> Callable[..., _T]:
    """Run `function` with its live reads memoised for the length of the outermost call."""

    @functools.wraps(function)
    def wrapper(*args: object, **kwargs: object) -> _T:
        if _SNAPSHOTS:
            return function(*args, **kwargs)
        _SNAPSHOTS.append({})
        try:
            return function(*args, **kwargs)
        finally:
            _SNAPSHOTS.clear()

    return wrapper


def _git_out(root: Path, *args: str) -> bytes:
    code, out = _git(str(root), *args)
    if code != 0:
        raise OSError(f"git {args[0]} exited {code}")
    return out


def head_commit(root: Path) -> str:
    """HEAD as a full commit, read afresh on every top-level call (never cached across calls)."""

    def read() -> str:
        code, out = _run_git(str(root), "rev-parse", "--verify", "HEAD^{commit}")
        if code != 0:
            raise OSError(f"git rev-parse exited {code}")
        return out.decode("ascii").strip()

    return _live(("head", str(root)), read)


def _fixed(root: Path, commit: str) -> str:
    """`commit` as a full commit: HEAD is resolved afresh, so that no cached call names it."""
    return head_commit(root) if commit == "HEAD" else commit


def blob_at(root: Path, commit: str, path: str) -> bytes:
    """The bytes of `path` as committed at `commit`."""
    return _git_out(root, "cat-file", "blob", f"{_fixed(root, commit)}:{path}")


def short(commit: str) -> str:
    return commit[:10]


def evaluation_commit(root: Path) -> str | None:
    """CR46R2-01: K once the ledger on disk records it (`g.freeze_commit`), else None. Before K
    the packet is evaluated over the working tree, which a test holds equal to HEAD; from K on
    it is evaluated at K alone, so that no later commit or working-tree edit outside the frozen
    surface moves it."""
    def read() -> str | None:
        return g.freeze_commit((root / g.LEDGER_RELATIVE_PATH).read_bytes().decode("utf-8"))

    return _live(("evaluation", str(root)), read)


def earliest_commit_holding(
    root: Path, path: str, marker: str, at: str | None = None
) -> str:
    """The earliest commit reachable from `at` (HEAD when None) whose blob of `path` holds
    `marker` (`git log -S`), full hex."""
    found = _git_out(
        root, "log", f"-S{marker}", "--format=%H", "--reverse", at or head_commit(root), "--",
        path,
    ).decode("ascii").split()
    if not found:
        raise QuoteMarkerError(f"no commit holds {marker!r} in {path}")
    return found[0]


def tracked_paths(root: Path, commit: str, prefix: str) -> tuple[str, ...]:
    out = _git_out(root, "ls-tree", "-r", "--name-only", _fixed(root, commit), "--", prefix)
    return tuple(out.decode("utf-8").split("\n")[:-1])


# ---------------------------------------------------------------------------------------------
# Content ids (CR46R2-01): a source is cited by the git object id of its content, never by the
# commit that last touched it, so a packet can cite a file of the very commit that holds both.
# ---------------------------------------------------------------------------------------------

_TREE_MODE: Final[str] = "40000"
_FILE_MODES: Final[tuple[str, ...]] = ("100644", "100755")


def blob_id(data: bytes) -> str:
    """git's blob id of `data`: the id `git add` gives these exact bytes."""
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data, usedforsecurity=False).hexdigest()


def tree_id(entries: dict[str, tuple[str, str]]) -> str:
    """git's tree id over `entries` (path relative to the tree -> (mode, blob id))."""
    rows: list[tuple[str, str, str]] = []
    nested: dict[str, dict[str, tuple[str, str]]] = {}
    for name, (mode, ident) in entries.items():
        head, separator, rest = name.partition("/")
        if separator:
            nested.setdefault(head, {})[rest] = (mode, ident)
        else:
            rows.append((name, mode, ident))
    rows += [(name, _TREE_MODE, tree_id(inner)) for name, inner in nested.items()]
    rows.sort(key=lambda row: (row[0] + ("/" if row[1] == _TREE_MODE else "")).encode("utf-8"))
    body = b"".join(
        f"{mode} {name}".encode() + b"\0" + bytes.fromhex(ident) for name, mode, ident in rows
    )
    header = b"tree " + str(len(body)).encode("ascii") + b"\0"
    return hashlib.sha1(header + body, usedforsecurity=False).hexdigest()


def working_bytes(root: Path, path: str) -> bytes:
    """The working-tree bytes of the tracked file `path` (never cached across calls)."""
    return (root / path).read_bytes()


def _working_blob_id(root: Path, path: str) -> str:
    return _live(("blob", str(root), path), lambda: blob_id(working_bytes(root, path)))


def _index(root: Path) -> tuple[tuple[str, str, str], ...]:
    """Every index entry as (path, mode, stage), in index order (`git ls-files -s`)."""

    def read() -> tuple[tuple[str, str, str], ...]:
        code, out = _run_git(str(root), "ls-files", "-s", "-z")
        if code != 0:
            raise OSError(f"git ls-files exited {code}")
        entries: list[tuple[str, str, str]] = []
        for record in out.decode("utf-8").split("\0")[:-1]:
            meta, _, name = record.partition("\t")
            mode, _index_id, stage = meta.split(" ")
            entries.append((name, mode, stage))
        return tuple(entries)

    return _live(("index", str(root)), read)


def index_modes(root: Path, path: str) -> dict[str, str]:
    """Each tracked file at or under `path` -> its mode, in index order. A link, a submodule or
    an unmerged entry raises."""
    prefix = path.rstrip("/") + "/"
    modes: dict[str, str] = {}
    for name, mode, stage in _index(root):
        if name != path and not name.startswith(prefix):
            continue
        if stage != "0" or mode not in _FILE_MODES:
            raise LocatorError(f"{name}: mode {mode} stage {stage} is not a tracked file")
        modes[name] = mode
    if not modes:
        raise LocatorError(f"{path}: nothing tracked")
    return modes


def content_id(root: Path, path: str, at: str | None) -> str:
    """The object id of `path` (a blob, or a tree for a directory): at the commit `at`, or, when
    `at` is None, of the working tree's content, computed as git computes it."""
    if at is not None:
        return _git_out(root, "rev-parse", "--verify", f"{at}:{path}").decode("ascii").strip()
    modes = index_modes(root, path)
    if list(modes) == [path]:
        return _working_blob_id(root, path)
    prefix = path.rstrip("/") + "/"
    under = {
        name[len(prefix):]: (mode, _working_blob_id(root, name))
        for name, mode in modes.items()
        if name.startswith(prefix)
    }
    if len(under) != len(modes):
        raise LocatorError(f"{path}: not a tracked file or directory")
    return tree_id(under)


def content_bytes(root: Path, path: str, at: str | None) -> bytes:
    """The bytes of the tracked file `path`: its blob at `at`, or its working bytes."""
    if at is not None:
        return blob_at(root, at, path)
    if list(index_modes(root, path)) != [path]:
        raise LocatorError(f"{path}: not a tracked file")
    return working_bytes(root, path)


def listing(root: Path, path: str, at: str | None) -> tuple[str, ...]:
    """The tracked paths under `path`: in the tree at `at`, or in the index."""
    if at is not None:
        return tracked_paths(root, at, path)
    return tuple(index_modes(root, path))


def head_binding_problem(root: Path, path: str, at: str | None) -> str | None:
    """Before K: `path` differs from HEAD, so a citation of its working content would cite
    nothing committed. From K on the citation is of K's own object, and this is None."""
    if at is not None:
        return None
    if content_id(root, path, None) != content_id(root, path, head_commit(root)):
        return f"{path} differs from HEAD"
    return None


# ---------------------------------------------------------------------------------------------
# Code values at K (WR46R3-02): from K on, a `py` or `gate` value is read from K's own tree, never
# from the imported module, so that a later edit of the code moves no value. K's blobs under
# FROZEN_TREE_PATHS are written, each checked against its object id, to a temporary directory
# outside the repository, and one isolated (`-I`) run of the venv interpreter imports the modules
# from that tree alone and reports their constants.
# ---------------------------------------------------------------------------------------------

FROZEN_TREE_PATHS: Final[tuple[str, ...]] = ("src", "tests", "schemas", "docs")
GATE_MODULE: Final[str] = "v6_closing_gate"
GATE_NAMES: Final[tuple[str, ...]] = (
    "ITEM_IDS",
    "QUESTIONS",
    "OFFERED_OPTIONS",
    "OPTION_DESCRIPTIONS",
    "ITEM_HEADERS",
    "MULTI_SELECT",
)
FROZEN_REPORT_PREFIX: Final[str] = "FROZEN-REPORT "
# Run as `<venv python> -I -B -c FROZEN_PROGRAM <tree> <module names> <gate names>`.
FROZEN_PROGRAM: Final[str] = r"""
import importlib, json, re, sys
from pathlib import Path
tree = Path(sys.argv[1])
sys.path[:0] = [str(tree / "src"), str(tree / "tests")]
def enc(value):
    if isinstance(value, bool) or value is None:
        return {"other": type(value).__name__}
    if isinstance(value, (int, str)):
        return {"scalar": value}
    if isinstance(value, (list, tuple)):
        return {"seq": type(value).__name__, "items": [str(item) for item in value]}
    return {"other": type(value).__name__}
def length(value):
    try:
        return len(value)
    except TypeError:
        return None
report = {"files": {}, "py": {}}
for name in json.loads(sys.argv[2]):
    module = importlib.import_module(name)
    report["files"][name] = str(Path(module.__file__).resolve())
    report["py"][name] = {
        attribute: {"value": enc(getattr(module, attribute)),
                    "len": length(getattr(module, attribute))}
        for attribute in dir(module) if re.fullmatch(r"[A-Z][A-Z0-9_]*", attribute)
    }
gate = importlib.import_module("v6_closing_gate")
report["files"]["v6_closing_gate"] = str(Path(gate.__file__).resolve())
report["gate"] = {name: getattr(gate, name) for name in json.loads(sys.argv[3])}
report["loaded"] = sorted({str(Path(module.__file__).resolve()) for module in
                           list(sys.modules.values()) if getattr(module, "__file__", None)})
print("FROZEN-REPORT " + json.dumps(report))
"""


def interpreter(root: Path) -> Path:
    """The venv interpreter of `root` (T-1-28), never a bare one."""
    return root / ".venv" / "Scripts" / "python.exe"


def _cat_blobs(root: Path, idents: list[str]) -> dict[str, bytes]:
    """The bytes of each blob in `idents` (`git cat-file --batch`), read by object id alone."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(root), "cat-file", "--batch"],
        input="".join(f"{ident}\n" for ident in idents).encode("ascii"),
        capture_output=True,
        check=False,
        timeout=120,
    )
    if completed.returncode != 0:
        raise OSError(f"git cat-file exited {completed.returncode}")
    out, offset, found = completed.stdout, 0, {}
    for ident in idents:
        end = out.index(b"\n", offset)
        header = out[offset:end].decode("ascii").split(" ")
        if len(header) != 3 or header[0] != ident or header[1] != "blob":
            raise LocatorError(f"git cat-file did not return blob {short(ident)}")
        start = end + 1
        found[ident] = out[start:start + int(header[2])]
        offset = start + int(header[2]) + 1
    return found


# IN46R4-02: the frozen tree and report take a full commit id alone, never HEAD, a branch or a
# short id, so that no cached call names something that moves.
FULL_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def _full_commit(commit: str) -> str:
    if not FULL_COMMIT_RE.fullmatch(commit):
        raise LocatorError(f"{commit!r} is not a full commit id")
    return commit


def write_frozen_tree(root: Path, commit: str, target: Path) -> int:
    """Write every file of `commit` under FROZEN_TREE_PATHS into `target`, each one's bytes
    checked against its blob id; the number written. A link or a submodule raises."""
    commit = _full_commit(commit)
    listed = _git_out(root, "ls-tree", "-r", "-z", commit, "--", *FROZEN_TREE_PATHS)
    entries: list[tuple[str, str]] = []
    for record in listed.decode("utf-8").split("\0")[:-1]:
        meta, _, name = record.partition("\t")
        mode, kind, ident = meta.split(" ")
        if kind != "blob" or mode not in _FILE_MODES:
            raise LocatorError(f"{name}: mode {mode} at {short(commit)} is not a file")
        entries.append((name, ident))
    blobs = _cat_blobs(root, sorted({ident for _, ident in entries}))
    for name, ident in entries:
        data = blobs[ident]
        if blob_id(data) != ident:
            raise LocatorError(f"{name}: the bytes read are not blob {short(ident)}")
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return len(entries)


def _module_path(name: str) -> str:
    return GATE_PATH if name == GATE_MODULE else "src/" + name.replace(".", "/") + ".py"


def frozen_binding_problems(report: dict[str, object], root: Path) -> list[str]:
    """WR46R3-02: a module of the report not imported from its path in the tree of K, or any
    module imported from this repository's own `src` or `tests`."""
    tree = Path(str(report["tree"]))
    files: dict[str, str] = report["files"]  # type: ignore[assignment]
    problems = [
        f"{name}: imported from {files.get(name)}, not from {_module_path(name)} in the tree of K"
        for name in (*sorted(PY_MODULES), GATE_MODULE)
        if files.get(name) is None or Path(files[name]) != tree / _module_path(name)
    ]
    live = [(root / part).resolve() for part in FROZEN_TREE_PATHS]
    loaded: list[str] = report["loaded"]  # type: ignore[assignment]
    problems.extend(
        f"{file}: imported from this repository, not from the tree of K"
        for file in loaded
        if any(Path(file).is_relative_to(base) for base in live)
    )
    return problems


def build_frozen_report(root: Path, commit: str) -> dict[str, object]:
    """The constants of the PY_MODULES and the GATE_NAMES of the gate module, as imported from
    the tree of `commit` in an isolated subprocess; raises when the binding does not hold."""
    with tempfile.TemporaryDirectory(prefix="v6-frozen-") as scratch:
        tree = Path(scratch).resolve()
        write_frozen_tree(root, commit, tree)
        # IN46R4-03: not `cwd=tree`, which CreateProcess refuses past MAX_PATH; `-I` keeps the
        # working directory off `sys.path`, and the drive root holds none of this repository's
        # files, so a relative read at import fails closed rather than reading the repository.
        completed = subprocess.run(
            [str(interpreter(root)), "-I", "-B", "-c", FROZEN_PROGRAM, str(tree),
             json.dumps(sorted(PY_MODULES)), json.dumps(GATE_NAMES)],
            cwd=tree.anchor,
            capture_output=True,
            check=False,
            timeout=300,
        )
    lines = completed.stdout.decode("utf-8").splitlines()
    found = [line for line in lines if line.startswith(FROZEN_REPORT_PREFIX)]
    if completed.returncode != 0 or len(found) != 1:
        tail = completed.stderr.decode("utf-8", "replace").strip().splitlines()[-1:]
        raise LocatorError(f"the tree of {short(commit)} did not import: {tail}")
    report: dict[str, object] = json.loads(found[0].removeprefix(FROZEN_REPORT_PREFIX))
    report["tree"] = str(tree)
    bound = frozen_binding_problems(report, root)
    if bound:
        raise LocatorError("; ".join(bound))
    return report


@functools.cache
def _frozen_report_at(root: Path, commit: str) -> dict[str, object]:
    return build_frozen_report(root, commit)


def frozen_report(root: Path, commit: str) -> dict[str, object]:
    """`build_frozen_report`, once per full commit (fixed by its arguments, IN46R2-05); any other
    revision is refused before the cache is reached (IN46R4-02)."""
    return _frozen_report_at(root, _full_commit(commit))


def frozen_value(root: Path, at: str, module_name: str, name: str, count: bool) -> object:
    """The constant `name` of `module_name` (its length when `count`) in the tree of K."""
    entry = frozen_report(root, at)["py"][module_name].get(name)  # type: ignore[index]
    if entry is None:
        raise LocatorError(f"{module_name}.{name} is not a constant at {short(at)}")
    if count:
        if entry["len"] is None:
            raise LocatorError(f"{module_name}.{name} has no length at {short(at)}")
        return entry["len"]
    value = entry["value"]
    if "scalar" in value:
        return value["scalar"]
    if "seq" in value:
        return tuple(value["items"]) if value["seq"] == "tuple" else list(value["items"])
    raise LocatorError(f"{module_name}.{name} is a {value['other']} at {short(at)}")


# ---------------------------------------------------------------------------------------------
# Quote slicing (the Phase 38 shape, with the CR refusal inside the slicer)
# ---------------------------------------------------------------------------------------------


def _matching(lines: list[str], marker: str) -> list[int]:
    return [index for index, line in enumerate(lines) if line.startswith(marker)]


# End markers that are not line prefixes (46-06): ONE_LINE ends the quote after its start line,
# so a table row is quoted alone; PARAGRAPH ends it before the first blank line after its start.
ONE_LINE: Final[str] = "\n"
PARAGRAPH: Final[str] = "\n\n"
# An end marker `through(marker)` keeps the one line starting with `marker`, for a section that a
# later commit extended (the quote then ends at the same line at its commit and at HEAD).
_THROUGH: Final[str] = "\n+"


def through(marker: str) -> str:
    return _THROUGH + marker


def slice_quote(source_text: str, start: str, end: str | None) -> str:
    """The lines from the one line starting with `start` up to, not including, the one line
    starting with `end` after it (to the end when `end` is None, the start line alone when `end`
    is ONE_LINE, up to the next blank line when `end` is PARAGRAPH), trailing blank lines
    removed. A source holding a CR is refused."""
    if "\r" in source_text:
        raise QuoteMarkerError("the source holds a carriage return")
    lines = source_text.split("\n")
    starts = _matching(lines, start)
    if len(starts) != 1:
        raise QuoteMarkerError(f"start marker {start!r} occurs {len(starts)} times")
    first = starts[0]
    stop = len(lines)
    if end == ONE_LINE:
        stop = first + 1
    elif end == PARAGRAPH:
        blanks = [index for index in range(first + 1, len(lines)) if not lines[index].strip()]
        stop = blanks[0] if blanks else len(lines)
    elif end is not None:
        marker = end.removeprefix(_THROUGH)
        ends = _matching(lines, marker)
        if len(ends) != 1:
            raise QuoteMarkerError(f"end marker {marker!r} occurs {len(ends)} times")
        if ends[0] < first or (ends[0] == first and marker == end):
            raise QuoteMarkerError(f"end marker {marker!r} does not follow {start!r}")
        stop = ends[0] + (1 if marker != end else 0)
    kept = lines[first:stop]
    while kept and not kept[-1].strip():
        kept.pop()
    return "\n".join(kept)


def start_line(source_text: str, start: str) -> int:
    """The one-based line of the one line starting with `start`."""
    starts = _matching(source_text.split("\n"), start)
    if len(starts) != 1:
        raise QuoteMarkerError(f"start marker {start!r} occurs {len(starts)} times")
    return starts[0] + 1


def _decoded(raw: bytes) -> str:
    if b"\r" in raw:
        raise QuoteMarkerError("the source holds a carriage return")
    return raw.decode("utf-8")


# ---------------------------------------------------------------------------------------------
# Locators (shared by derived blocks and, from Task 2, FIG lines)
# ---------------------------------------------------------------------------------------------

LOCATOR_KINDS: Final[tuple[str, ...]] = (
    "py",
    "json",
    "regex",
    "glob",
    "blob_sha256",
    "blob_bytes",
)
# Kinds for derived blocks only, never for a FIG line (46-06): `regex_ids` gives the distinct
# matches in numeric order; `present` gives each TOKEN_SEPARATOR-joined token of the locator that
# occurs verbatim in the source, in locator order.
DERIVED_KINDS: Final[tuple[str, ...]] = ("regex_ids", "present", "gate")
TOKEN_SEPARATOR: Final[str] = " ; "
_NUMBER_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]+")
_PY_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(
    r"^(len\()?([a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)+)\.([A-Z][A-Z0-9_]*)(\)?)$"
)
_JSON_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(
    r"^(len\()?([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*|\[[0-9]+\])*)(\)?)$"
)
_JSON_STEP_RE: Final[re.Pattern[str]] = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)|\[([0-9]+)\]")


def _bound_problem(module: object, path: str, root: Path) -> str | None:
    """WR46-06 (T-1-28): the imported module's file is `path` in this repository, so that a
    shadowing copy of the package cannot vouch for values read from another tree."""
    file = getattr(module, "__file__", None)
    if not isinstance(file, str) or Path(file).resolve() != (root / path).resolve():
        return f"{path}: the imported module's file is {file}, not this repository's"
    return None


def _py_value(
    locator: str, path: str, root: Path = REPO_ROOT, at: str | None = None
) -> object:
    match = _PY_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(4)):
        raise LocatorError(f"py locator does not parse: {locator!r}")
    module_name, name = match.group(2), match.group(3)
    if module_name not in PY_MODULES:
        raise LocatorError(f"py locator names an unlisted module: {module_name}")
    if path != "src/" + module_name.replace(".", "/") + ".py":
        raise LocatorError(f"py locator module {module_name} is not {path}")
    if at is not None:
        # WR46R3-02: from K on, read from K's own tree, never from the imported module.
        return frozen_value(root, at, module_name, name, bool(match.group(1)))
    bound = _bound_problem(PY_MODULES[module_name], path, root)
    if bound is not None:
        raise LocatorError(bound)
    value = _py_attribute(PY_MODULES[module_name], module_name, name, locator)
    return len(value) if match.group(1) else value


def _py_attribute(module: object, module_name: str, name: str, locator: str) -> object:
    """WR46R6-01: a cited name the module does not define (a later rename or removal) is a
    LocatorError, which every caller turns into a problem, never an AttributeError escaping them."""
    if not hasattr(module, name):
        raise LocatorError(f"py locator {locator}: {module_name} defines no {name}")
    return getattr(module, name)


GATE_PATH: Final[str] = "tests/v6_closing_gate.py"
GATE_FIELDS: Final[tuple[str, ...]] = ("QUESTION", "OPTIONS", "ASK")
_GATE_LOCATOR_RE: Final[re.Pattern[str]] = re.compile(r"^([A-Z]+)\[([A-Z0-9_]+)\]$")


def gate_value(
    locator: str, path: str, *, repository_root: Path = REPO_ROOT, at: str | None = None
) -> list[str]:
    """The pinned texts of one gate item, read from the gate module (46-06): `QUESTION[<item>]`
    is its question; `OPTIONS[<item>]` its labels with their descriptions, in order;
    `ASK[<item>]` the header, the multiSelect flag, the question and the options of its
    AskUserQuestion entry. Before K the imported module must be this repository's file
    (WR46-06); from K on the texts are read from K's own tree (WR46R3-02)."""
    match = _GATE_LOCATOR_RE.match(locator)
    if match is None or match.group(1) not in GATE_FIELDS:
        raise LocatorError(f"gate locator does not parse: {locator!r}")
    if path != GATE_PATH:
        raise LocatorError(f"gate locator path {path} is not {GATE_PATH}")
    if at is None:
        bound = _bound_problem(g, GATE_PATH, repository_root)
        if bound is not None:
            raise LocatorError(bound)
        texts: dict[str, object] = {name: getattr(g, name) for name in GATE_NAMES}
    else:
        texts = frozen_report(repository_root, at)["gate"]  # type: ignore[assignment]
    ids, questions = texts["ITEM_IDS"], texts["QUESTIONS"]
    offered, descriptions = texts["OFFERED_OPTIONS"], texts["OPTION_DESCRIPTIONS"]
    headers, multi = texts["ITEM_HEADERS"], texts["MULTI_SELECT"]
    field, item = match.groups()
    if item not in ids:  # type: ignore[operator]
        raise LocatorError(f"gate locator names an unknown item: {item}")
    options = [f"{label} -- {descriptions[item][label]}"  # type: ignore[index]
               for label in offered[item]]  # type: ignore[index]
    if field == "QUESTION":
        return [questions[item]]  # type: ignore[index]
    if field == "OPTIONS":
        return options
    return [
        f"header: {headers[item]}",  # type: ignore[index]
        f"multiSelect: {'true' if multi[item] else 'false'}",  # type: ignore[index]
        f"question: {questions[item]}",  # type: ignore[index]
        *(f"option: {line}" for line in options),
    ]


def _json_value(locator: str, text: str) -> object:
    match = _JSON_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(3)):
        raise LocatorError(f"json locator does not parse: {locator!r}")
    value: object = json.loads(text)
    for key, index in _JSON_STEP_RE.findall(match.group(2)):
        value = value[int(index)] if index else value[key]  # type: ignore[index]
    return len(value) if match.group(1) else value  # type: ignore[arg-type]


def locate(
    kind: str, locator: str, path: str, at: str | None, *, repository_root: Path
) -> object:
    """The value a locator names in `path`: at the commit `at`, or over the working tree when
    `at` is None (CR46R2-01). `regex` gives every match (group one when the pattern has a group),
    `glob` every tracked path under `path`; `py` and `gate` read an attribute of an imported
    module bound to this repository's file before K, and of K's own tree from K on."""
    if kind not in LOCATOR_KINDS and kind not in DERIVED_KINDS:
        raise LocatorError(f"unknown locator kind: {kind}")
    if kind == "py":
        return _py_value(locator, path, repository_root, at)
    if kind == "gate":
        return gate_value(locator, path, repository_root=repository_root, at=at)
    if kind == "glob":
        return [
            name
            for name in listing(repository_root, path, at)
            if fnmatch.fnmatchcase(name, locator)
        ]
    raw = content_bytes(repository_root, path, at)
    if kind == "blob_bytes":
        return len(raw)
    if kind == "blob_sha256":
        return hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    if kind == "json":
        return _json_value(locator, text)
    if kind == "present":
        return [token for token in locator.split(TOKEN_SEPARATOR) if token in text]
    found = re.findall(locator, text, re.MULTILINE)
    if kind == "regex_ids":
        return sorted(set(found), key=lambda item: [int(n) for n in _NUMBER_RE.findall(item)])
    return found


# ---------------------------------------------------------------------------------------------
# Quote and derived blocks
# ---------------------------------------------------------------------------------------------

QUOTE_BEGIN_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Quoted verbatim from (\S+) at ([0-9a-f]{10}) line ([0-9]+) "
    r"\(quote ([A-Za-z0-9_-]+)\):\*\*$"
)
QUOTE_END_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*End of quote ([A-Za-z0-9_-]+)\.\*\*$")
DERIVED_BEGIN_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Derived from (\S+) at ([0-9a-f]{10}) by ([a-z0-9_]+):(.+) "
    r"\(derived ([A-Za-z0-9_-]+)\):\*\*$"
)
DERIVED_END_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*End of derived ([A-Za-z0-9_-]+)\.\*\*$"
)


# quote id -> (path, start marker, end marker or None); filled by 46-05 Task 3 and 46-06.
QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {}
# quote id -> the full commit a quote is sliced at, when it is not the earliest commit holding its
# start marker (46-06: CLAUDE.md is quoted at the v6.0 opening commit, D46-09).
QUOTE_COMMITS: Final[dict[str, str]] = {}


def quote_commit(
    quote_id: str, path: str, start: str, *, repository_root: Path, at: str | None = None
) -> str:
    """The commit a quote is sliced at: its pinned commit, else the earliest holding `start`
    that is reachable from `at` (HEAD when None)."""
    pinned = QUOTE_COMMITS.get(quote_id)
    if pinned is not None:
        return pinned
    return earliest_commit_holding(repository_root, path, start, at)


class Block(NamedTuple):
    """One fenced block: its kind (`quote` or `derived`), id, path, `commit` (ten hex: the commit
    a quote is sliced at, or the object id a derived block cites, CR46R2-01), the quoted start
    line (quote) or `kind:locator` (derived), and its lines including both markers."""

    kind: str
    ident: str
    path: str
    commit: str
    where: str
    lines: list[str]


def _body(text: str) -> list[str]:
    return [">" if line == "" else "> " + line for line in text.split("\n")]


def quote_lines(quote_id: str, path: str, commit: str, line: int, text: str) -> list[str]:
    return [
        f"**Quoted verbatim from {path} at {short(commit)} line {line} (quote {quote_id}):**",
        *_body(text),
        f"**End of quote {quote_id}.**",
    ]


def derived_lines(
    derived_id: str, path: str, ident: str, kind: str, locator: str, items: list[str]
) -> list[str]:
    return [
        f"**Derived from {path} at {short(ident)} by {kind}:{locator} (derived {derived_id}):**",
        *_body("\n".join(items)),
        f"**End of derived {derived_id}.**",
    ]


@snapshot
def quote_block(
    quote_id: str, path: str, start: str, end: str | None, *, repository_root: Path
) -> list[str]:
    """The quote, sliced at the earliest commit holding `start` (or its pinned commit), its line
    computed there."""
    at = evaluation_commit(repository_root)
    commit = quote_commit(quote_id, path, start, repository_root=repository_root, at=at)
    source = _decoded(blob_at(repository_root, commit, path))
    text = slice_quote(source, start, end)
    return quote_lines(quote_id, path, commit, start_line(source, start), text)


def derived_items(value: object) -> list[str]:
    if not isinstance(value, (list, tuple)):
        raise LocatorError("a derived block needs a list")
    return [str(item) for item in value]


@snapshot
def derived_block(
    derived_id: str, path: str, kind: str, locator: str, *, repository_root: Path
) -> list[str]:
    """The list a locator names in `path` at the evaluation point, citing the object id of the
    content it was read from (CR46R2-01)."""
    at = evaluation_commit(repository_root)
    ident = content_id(repository_root, path, at)
    value = locate(kind, locator, path, at, repository_root=repository_root)
    return derived_lines(derived_id, path, ident, kind, locator, derived_items(value))


def _begin(line: str) -> tuple[str, re.Match[str]] | None:
    for kind, pattern in (("quote", QUOTE_BEGIN_RE), ("derived", DERIVED_BEGIN_RE)):
        match = pattern.match(line)
        if match:
            return kind, match
    return None


def _end(kind: str, line: str) -> re.Match[str] | None:
    return (QUOTE_END_RE if kind == "quote" else DERIVED_END_RE).match(line)


def _any_end(line: str) -> bool:
    return QUOTE_END_RE.match(line) is not None or DERIVED_END_RE.match(line) is not None


def unquote(block_lines: list[str]) -> str:
    """The body of a block; raises `QuoteMarkerError` when the block is malformed."""
    begun = _begin(block_lines[0]) if block_lines else None
    if begun is None:
        raise QuoteMarkerError("block has no begin marker")
    kind, match = begun
    ident = match.group(4) if kind == "quote" else match.group(5)
    end = _end(kind, block_lines[-1])
    if end is None or end.group(1) != ident:
        raise QuoteMarkerError("block is not fenced by matching marker lines")
    inner: list[str] = []
    for line in block_lines[1:-1]:
        if line == ">":
            inner.append("")
        elif line.startswith("> "):
            inner.append(line[2:])
        else:
            raise QuoteMarkerError(f"line outside the block prefix: {line!r}")
    return "\n".join(inner)


ORPHAN_END_PROBLEM: Final[str] = "end marker outside a block: {line}"


def find_quote_blocks(text: str) -> list[Block]:
    """Every quote and derived block, in order. An unclosed block raises, and so does an end
    marker outside any block (WR46R2-02: the number sweep skips marker lines)."""
    blocks: list[Block] = []
    current: list[str] | None = None
    kind = ""
    match: re.Match[str] | None = None
    for line in text.split("\n"):
        if current is None:
            begun = _begin(line)
            if begun:
                kind, match = begun
                current = [line]
            elif _any_end(line):
                raise QuoteMarkerError(ORPHAN_END_PROBLEM.format(line=line))
            continue
        assert match is not None
        ident = match.group(4) if kind == "quote" else match.group(5)
        if line.startswith(">"):
            current.append(line)
            continue
        if _end(kind, line):
            current.append(line)
            where = match.group(3) if kind == "quote" else f"{match.group(3)}:{match.group(4)}"
            blocks.append(Block(kind, ident, match.group(1), match.group(2), where, current))
            current = None
            continue
        raise QuoteMarkerError(f"{kind} {ident} is not closed before {line!r}")
    if current is not None:
        raise QuoteMarkerError(f"{kind} block is not closed")
    return blocks


def _strip_blocks(text: str, *, keep_markers: bool) -> str:
    """`text` without the body lines of quote and derived blocks. A line inside a block that does
    not start with `>` and is not an end marker is kept, so an unclosed block hides nothing."""
    kept: list[str] = []
    inside = False
    for line in text.split("\n"):
        if not inside:
            if _begin(line):
                inside = True
                if keep_markers:
                    kept.append(line)
            else:
                kept.append(line)
        elif _any_end(line):
            inside = False
            if keep_markers:
                kept.append(line)
        elif not line.startswith(">"):
            inside = False
            kept.append(line)
    return "\n".join(kept)


def scannable_text(text: str) -> str:
    """The packet with the body of every quote and derived block removed (marker lines stay): the
    agent-prepared text, which every sweep reads."""
    return _strip_blocks(text, keep_markers=True)


def text_without_blocks(text: str) -> str:
    """The packet with every block removed, marker lines included."""
    return _strip_blocks(text, keep_markers=False)


@snapshot
def block_problems(
    text: str,
    *,
    repository_root: Path,
    quotes: dict[str, tuple[str, str, str | None]] | None = None,
) -> list[str]:
    """One problem per block whose body, commit, cited object id or line differs from what code
    computes at the evaluation point (CR46R2-01). Quote ids are looked up in `quotes` (default
    `QUOTES`)."""
    root = repository_root
    table = QUOTES if quotes is None else quotes
    at = evaluation_commit(root)
    try:
        blocks = find_quote_blocks(text)
    except QuoteMarkerError as error:
        return [str(error)]
    problems: list[str] = []
    for block in blocks:
        name = f"{block.kind} {block.ident}"
        try:
            body = unquote(block.lines)
            if block.kind == "quote":
                problems.extend(_quote_block_problems(name, block, body, root, table, at))
            else:
                problems.extend(_derived_block_problems(name, block, body, root, at))
        except (QuoteMarkerError, LocatorError, OSError, KeyError, ValueError) as error:
            problems.append(f"{name}: {error}")
    return problems


def evaluation_label(at: str | None) -> str:
    """How a problem names the evaluation point: HEAD before K, K and its ten hex from K on."""
    return "HEAD" if at is None else f"K {short(at)}"


def _quote_block_problems(
    name: str,
    block: Block,
    body: str,
    root: Path,
    quotes: dict[str, tuple[str, str, str | None]],
    at: str | None = None,
) -> list[str]:
    if block.ident not in quotes:
        return [f"{name}: not in the quote table"]
    path, start, end = quotes[block.ident]
    if block.path != path:
        return [f"{name}: path {block.path} is not {path}"]
    commit = quote_commit(block.ident, path, start, repository_root=root, at=at)
    problems: list[str] = []
    if short(commit) != block.commit:
        problems.append(f"{name}: commit {block.commit} is not the earliest holding its start")
    at_commit = _decoded(blob_at(root, commit, path))
    if str(start_line(at_commit, start)) != block.where:
        problems.append(f"{name}: line {block.where} is not its start marker's line")
    for label, source in (("cited commit", at_commit),
                          (evaluation_label(at), _decoded(blob_at(root, at or "HEAD", path)))):
        if slice_quote(source, start, end) != body:
            problems.append(f"{name}: body differs from its source at {label}")
    problems.extend(
        agent_quote_problems(block.ident, path, body, opening_claude_text(root), root)
    )
    return problems


DERIVED_TABLE_PROBLEM: Final[str] = "{name}: {kind}:{locator} on {path} is not in the derived table"
DERIVED_EMPTY_PROBLEM: Final[str] = "{name}: the derived body is empty"


def _derived_table_problem(name: str, block: Block, kind: str, locator: str) -> str | None:
    """WR46-05: a derived block whose kind and locator are not in `derived_table()`, or whose
    path matches none of that entry's path patterns."""
    patterns = derived_table().get((kind, locator))
    if patterns is None or not any(fnmatch.fnmatchcase(block.path, p) for p in patterns):
        return DERIVED_TABLE_PROBLEM.format(name=name, kind=kind, locator=locator, path=block.path)
    return None


DERIVED_ID_PROBLEM: Final[str] = "{name}: the id is not {ident}, the one its locator gives"


def derived_id(kind: str, locator: str, path: str) -> str | None:
    """WR46R2-02: the one id a derived block of `kind:locator` on `path` may carry, as the
    renderer names it; None for a pair outside `derived_table()`."""
    stem = path.rsplit("/", 1)[-1].removesuffix(".md")
    fixed = {
        ("regex", FLAG_LIST_PATTERN): "FLAGS",
        ("regex", EXIT_NAME_PATTERN): "EXIT_NAMES",
        ("glob", SCHEMA_GLOB): "SCHEMAS",
        ("json", "known_failed_ids"): "KNOWN_FAILED_IDS",
        ("regex", HEADING_LINE_PATTERN): f"FORKS-{stem}",
    }
    if (kind, locator) in fixed:
        return fixed[(kind, locator)]
    if kind == "py":
        return locator.rpartition(".")[2]
    if kind == "regex_ids":
        phases = [phase for phase in PHASE_DIRS if decision_id_pattern(phase) == locator]
        return f"FORKS-{phases[0]}-CONTEXT" if phases else None
    gate = _GATE_LOCATOR_RE.match(locator) if kind == "gate" else None
    if gate is not None:
        field, item = gate.groups()
        prefix = {"QUESTION": "ITEM-QUESTION-", "OPTIONS": "ITEM-OPTIONS-", "ASK": "ASK-"}
        return prefix[field] + item if field in prefix else None
    return f"DEBT-ALL-{stem}" if kind == "present" else None


def _derived_id_problem(name: str, block: Block, kind: str, locator: str) -> str | None:
    """WR46R2-02: a pinned derived block whose id is not the one its locator and path give, so
    that no id carries a figure past the number sweep."""
    if (kind, locator) not in derived_table():
        return None
    expected = derived_id(kind, locator, block.path)
    if block.ident != expected:
        return DERIVED_ID_PROBLEM.format(name=name, ident=expected)
    return None


def _derived_empty_problem(name: str, body: str) -> str | None:
    """WR46-05: a derived block whose body lists nothing."""
    return DERIVED_EMPTY_PROBLEM.format(name=name) if body == "" else None


def cited_id_problems(name: str, path: str, cited: str, root: Path, at: str | None) -> list[str]:
    """CR46R2-01: the cited id is not the object id of `path` at the evaluation point, or, before
    K, `path` differs from HEAD, so that its content is no committed object."""
    problems: list[str] = []
    if short(content_id(root, path, at)) != cited:
        problems.append(
            f"{name}: {cited} is not the object id of {path} at {evaluation_label(at)}"
        )
    unbound = head_binding_problem(root, path, at)
    if unbound is not None:
        problems.append(f"{name}: {unbound}")
    return problems


def _derived_block_problems(
    name: str, block: Block, body: str, root: Path, at: str | None = None
) -> list[str]:
    kind, _, locator = block.where.partition(":")
    pinned = [
        problem
        for problem in (
            _derived_table_problem(name, block, kind, locator),
            _derived_id_problem(name, block, kind, locator),
            _derived_empty_problem(name, body),
        )
        if problem is not None
    ]
    problems: list[str] = list(pinned)
    problems.extend(cited_id_problems(name, block.path, block.commit, root, at))
    try:
        items = derived_items(locate(kind, locator, block.path, at, repository_root=root))
    except (LocatorError, OSError, KeyError, ValueError) as error:
        return [*problems, f"{name}: {error}"]
    if body != "\n".join(items):
        problems.append(f"{name}: body differs from its recomputation")
    return problems


# ---------------------------------------------------------------------------------------------
# FIG lines (46-05 Task 2, D46-10): one number per line, with its source, commit and command
# ---------------------------------------------------------------------------------------------

FIG_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^- FIG ([a-z0-9_]+): (.+?) \| source: (\S+)@([0-9a-f]{10}) "
    r"\| locate: ([a-z0-9_]+):(.*?) \| command: (.+)$"
)
_PYTHON: Final[str] = "./.venv/Scripts/python.exe -I -c"
_COMMAND_UNSAFE: Final[re.Pattern[str]] = re.compile(r"['\"|\n]")


class Fig(NamedTuple):
    ident: str
    value: str
    path: str
    commit: str
    kind: str
    locator: str
    command: str


def parse_fig_line(line: str) -> Fig | None:
    match = FIG_LINE_RE.match(line)
    return None if match is None else Fig(*match.groups())


def _cat_file_expression(ident: str) -> str:
    """CR46R2-01: the bytes of the blob `ident`, read by its object id alone."""
    return (
        f"subprocess.run(['git', 'cat-file', 'blob', '{ident}'], capture_output=True, "
        f"check=True).stdout"
    )


def _json_expression(locator: str) -> str:
    match = _JSON_LOCATOR_RE.match(locator)
    if match is None or bool(match.group(1)) != bool(match.group(3)):
        raise LocatorError(f"json locator does not parse: {locator!r}")
    expression = "d"
    for key, index in _JSON_STEP_RE.findall(match.group(2)):
        expression += f"[{index}]" if index else f"[{key!r}]"
    return f"len({expression})" if match.group(1) else expression


def fig_command(kind: str, locator: str, path: str, ident: str) -> str:
    """The command that reproduces a FIG value from the object `ident` (ten hex) that `path`
    names, generated from the locator. A locator or path holding a quote, a bar or a line break
    is refused."""
    if _COMMAND_UNSAFE.search(locator) or _COMMAND_UNSAFE.search(path):
        raise LocatorError("a locator or path holds a quote, a bar or a line break")
    show = _cat_file_expression(ident)
    if kind == "py":
        match = _PY_LOCATOR_RE.match(locator)
        if match is None or bool(match.group(1)) != bool(match.group(4)):
            raise LocatorError(f"py locator does not parse: {locator!r}")
        if match.group(2) not in PY_MODULES:
            # WR46R2-01: a generated command imports only a listed src module.
            raise LocatorError(f"py locator names an unlisted module: {match.group(2)}")
        attribute = f"m.{match.group(3)}"
        shown = f"len({attribute})" if match.group(1) else attribute
        return f'{_PYTHON} "import {match.group(2)} as m; print({shown})"'
    if kind == "json":
        return (
            f'{_PYTHON} "import json, subprocess; d = json.loads({show}); '
            f'print({_json_expression(locator)})"'
        )
    if kind == "regex":
        return (
            f'{_PYTHON} "import re, subprocess; t = {show}.decode(); '
            f"print(len(re.findall(r'{locator}', t, re.M)))\""
        )
    if kind == "glob":
        names = (
            f"subprocess.run(['git', 'ls-tree', '-r', '--name-only', '{ident}'], "
            f"capture_output=True, check=True).stdout.decode().split()"
        )
        return (
            f'{_PYTHON} "import fnmatch, subprocess; n = {names}; '
            f"print(sum(fnmatch.fnmatchcase('{path}/' + x, '{locator}') for x in n))\""
        )
    if kind == "blob_sha256":
        return f'{_PYTHON} "import hashlib, subprocess; print(hashlib.sha256({show}).hexdigest())"'
    if kind == "blob_bytes":
        return f'{_PYTHON} "import subprocess; print(len({show}))"'
    raise LocatorError(f"unknown locator kind: {kind}")


def fig_value(kind: str, value: object) -> str:
    """A located value as FIG text: a count for `regex` and `glob`, else the value itself, which
    must be a number or a string."""
    if kind in ("regex", "glob"):
        return str(len(value))  # type: ignore[arg-type]
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise LocatorError(f"a FIG value is a number or a string, not {type(value).__name__}")
    return str(value)


@snapshot
def fig_line(ident: str, kind: str, locator: str, path: str, *, repository_root: Path) -> str:
    """The FIG line for a value located in `path` at the evaluation point, citing the object id
    of the content it was read from (CR46R2-01)."""
    at = evaluation_commit(repository_root)
    cited = short(content_id(repository_root, path, at))
    value = fig_value(kind, locate(kind, locator, path, at, repository_root=repository_root))
    return (
        f"- FIG {ident}: {value} | source: {path}@{cited} | locate: {kind}:{locator} "
        f"| command: {fig_command(kind, locator, path, cited)}"
    )


def _fig_problems(fig: Fig, root: Path, at: str | None = None) -> list[str]:
    name = f"FIG {fig.ident}"
    if fig.kind not in LOCATOR_KINDS:
        return [f"{name}: unknown locator kind {fig.kind}"]
    problems = cited_id_problems(name, fig.path, fig.commit, root, at)
    if fig.command != fig_command(fig.kind, fig.locator, fig.path, fig.commit):
        problems.append(f"{name}: the command is not the one its locator generates")
    try:
        value = fig_value(fig.kind, locate(fig.kind, fig.locator, fig.path, at,
                                           repository_root=root))
    except (LocatorError, OSError, KeyError, IndexError, TypeError, ValueError) as error:
        return [*problems, f"{name}: {error}"]
    if fig.value != value:
        problems.append(f"{name}: value {fig.value} != {value}")
    return problems


FIG_TABLE_PROBLEM: Final[str] = "FIG {ident}: {kind}:{locator} on {path} is not a pinned FIG row"


def _fig_table_problem(fig: Fig, table: dict[str, tuple[str, str, str]]) -> str | None:
    """WR46R2-02: a FIG line whose id, kind, locator and path are not one row of the table, so
    that no FIG id carries a figure past the number sweep."""
    if table.get(fig.ident) != (fig.kind, fig.locator, fig.path):
        return FIG_TABLE_PROBLEM.format(
            ident=fig.ident, kind=fig.kind, locator=fig.locator, path=fig.path
        )
    return None


@snapshot
def figure_problems(
    packet_text: str,
    *,
    repository_root: Path,
    figs: dict[str, tuple[str, str, str]] | None = None,
) -> list[str]:
    """One problem per FIG line that does not parse, repeats an id, names an unknown kind, cites an
    id other than its source's object id at the evaluation point, sits before K on a source that
    differs from HEAD, carries a command other than the generated one, or holds a value its
    locator does not recompute there (CR46R2-01)."""
    problems: list[str] = []
    seen: set[str] = set()
    at = evaluation_commit(repository_root)
    table = fig_table() if figs is None else figs
    for line in packet_text.split("\n"):
        if not line.startswith("- FIG "):
            continue
        fig = parse_fig_line(line)
        if fig is None:
            problems.append(f"FIG line does not parse: {line}")
            continue
        if fig.ident in seen:
            problems.append(f"FIG {fig.ident}: id repeated")
        seen.add(fig.ident)
        pinned = _fig_table_problem(fig, table)
        if pinned is not None:
            problems.append(pinned)
        try:
            problems.extend(_fig_problems(fig, repository_root, at))
        except (LocatorError, OSError, KeyError, IndexError, TypeError, ValueError) as error:
            problems.append(f"FIG {fig.ident}: {error}")
    return problems


# ---------------------------------------------------------------------------------------------
# The unmeasured-number sweep (D46-10, SC1)
# ---------------------------------------------------------------------------------------------

# Identifier shapes removed before the digit check, each with a planted leg in the tests.
# The finding shape runs first, so that `IN-06` is not taken out of `GC43-IN-06` alone.
ID_SHAPES: Final[tuple[str, ...]] = (
    r"\b[A-Z]{2}[0-9]{2}[A-Z0-9]*(?:-[A-Z]{2})?-[A-Z]?[0-9]{1,2}\b",
    r"\b(?!SHARD-|DEMO-)[A-Z]{2,8}-[0-9]{2}\b",
    r"\b[DR][0-9]{2}-[0-9]{2,3}\b",
    r"\bT-[0-9]{1,2}-[0-9]{1,3}[a-z]?\b",
    r"\bPhase [0-9]{1,2}\b",
    r"\bv[0-9]+\.[0-9]+\b",
    r"\bDEMO-[0-9]+[A-Z]?\b",
    r"\bSHARD-[0-9]{2}\b",
    r"\b(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b",
    r"\b[0-9]{4}-[0-9]{2}-[0-9]{2}\b",
)
DIGIT_RE: Final[re.Pattern[str]] = re.compile(r"\d")  # IN46R3-01: any Unicode decimal digit
# IN46R4-01: and any other numeral: circled digits, superscripts, Roman numerals.
NUMERAL_CATEGORIES: Final[tuple[str, ...]] = ("No", "Nl")


def _has_numeric_value(char: str) -> bool:
    """IN46R5-04: a letter of category Lo with a numeric value, which is how the CJK numerals are
    coded. No and Nl stay with NUMERAL_CATEGORIES alone."""
    return unicodedata.category(char) == "Lo" and unicodedata.numeric(char, None) is not None


def _holds_numeral(text: str) -> bool:
    return bool(DIGIT_RE.search(text)) or any(
        unicodedata.category(char) in NUMERAL_CATEGORIES or _has_numeric_value(char)
        for char in text
    )
_CODE_SPAN_RE: Final[re.Pattern[str]] = re.compile(r"`([^`\n]+)`")
# WR46-05: a code span is removed only when the whole span is a repository path (with an optional
# node id) or a bare file name; any other span, `13/14` included, stays in the swept line.
_REFERENCE_SPAN_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:\.planning|tests|src|schemas|scripts|docs)(?:/[\w.-]+)+(?:::\w+)?"
    r"|[\w.-]*[A-Za-z][\w.-]*\.(?:py|json|md)"
)
# WR46-05: heading text is swept too, once these heading shapes are removed: the phase range of
# the criteria heading, a call number, and an item id. Each has a planted leg in the tests.
HEADING_SHAPES: Final[tuple[str, ...]] = (
    r"\bPhases [0-9]{2}-[0-9]{2}\b",
    r"\bCall [0-9]\b",
    r"(?<![\w-])(?:" + "|".join(sorted(g.ITEM_IDS, key=len, reverse=True)) + r")(?![\w-])",
)
FENCE_PROBLEM: Final[str] = "line {number}: fenced block in agent-prepared text: {line}"


def _is_marker(line: str) -> bool:
    return _begin(line) is not None or _any_end(line)


class References(NamedTuple):
    """WR46R2-02: what a code span may name: a tracked path or directory, or the bare name of a
    tracked file, at the evaluation commit; WR46R3-03: and a node id, as the (path, name) of each
    test defined under tests/ there."""

    paths: frozenset[str]
    names: frozenset[str]
    nodes: frozenset[tuple[str, str]]


@functools.cache
def _references_at(root: Path, commit: str) -> References:
    listed = _git_out(root, "ls-tree", "-r", "--name-only", commit).decode("utf-8")
    files = listed.split("\n")[:-1]
    directories = {
        "/".join(parts[:end])
        for parts in (name.split("/") for name in files)
        for end in range(1, len(parts))
    }
    code, out = _git(str(root), "grep", "-o", "-E", r"def test_[A-Za-z0-9_]+", commit, "--",
                     "tests")
    if code not in (0, 1):
        raise OSError(f"git grep exited {code}")
    nodes = set()
    for line in out.decode("utf-8").split("\n")[:-1]:
        path, _, found = line.removeprefix(commit + ":").partition(":")
        nodes.add((path, found.removeprefix("def ")))
    return References(
        frozenset(files) | frozenset(directories),
        frozenset(name.rsplit("/", 1)[-1] for name in files),
        frozenset(nodes),
    )


@snapshot
def references(root: Path = REPO_ROOT) -> References:
    """The References at K once recorded, else at HEAD."""
    return _references_at(root, evaluation_commit(root) or head_commit(root))


def _known_node(path: str, node: str, known: References) -> bool:
    """WR46R3-03: no node id, or one naming a test defined in `path`."""
    return not node or (path, node) in known.nodes


def _known_reference(span: str, known: References) -> bool:
    """A span that names a tracked path or directory, with a node id after `::` only when that
    node is a test defined in that file, or the bare name of a tracked file."""
    if "/" in span:
        path, _, node = span.partition("::")
        return path in known.paths and _known_node(path, node, known)
    return span in known.names


def _without_references(line: str, known: References | None = None) -> str:
    known = references() if known is None else known
    line = _CODE_SPAN_RE.sub(
        lambda match: ""
        if _REFERENCE_SPAN_RE.fullmatch(match.group(1)) and _known_reference(match.group(1), known)
        else match.group(0),
        line,
    )
    for shape in ID_SHAPES:
        line = re.sub(shape, "", line)
    return line


def unmeasured_number_problems(scannable: str, known: References | None = None) -> list[str]:
    """One problem per line of agent-prepared text that still holds a digit once quote and derived
    markers, FIG lines, path and node code spans and the ID_SHAPES are removed, and, on a heading,
    the HEADING_SHAPES (WR46-05). A fence line is a problem of its own: the renderer writes no
    fenced block, so none hides a line from the sweep."""
    problems: list[str] = []
    known = references() if known is None else known
    for number, line in enumerate(scannable.split("\n"), 1):
        if line.startswith("```"):
            problems.append(FENCE_PROBLEM.format(number=number, line=line))
            continue
        if _is_marker(line) or FIG_LINE_RE.match(line):
            continue
        swept = _without_references(line, known)
        if line.startswith("#"):
            for shape in HEADING_SHAPES:
                swept = re.sub(shape, "", swept)
        if _holds_numeral(swept):
            problems.append(f"line {number}: unmeasured number: {line}")
    return problems


# ---------------------------------------------------------------------------------------------
# The no-ruling sweeps (D46-10, SC1, T-1-07)
# ---------------------------------------------------------------------------------------------

# WR46R4-02: sentence-scoped, not word-counted. "developer" (with or without "the", or as
# "developer's") and a ruling verb anywhere later in the same sentence, up to 60 characters on;
# the passive, a verb then "by" and "developer" within the sentence; "the developer's ruling is".
# "opted" and "signed off" join the verbs; "pick" and "agree" do not (R46-12 named the forms it
# covers). WR46R5-02: the verbs match in any case again, as in round 3 (`THE DEVELOPER
# ACCEPTED`), and the record's status token `NOT YET RULED` is kept out by a lookbehind instead.
# A sentence runs on across one line break (not a blank line) and past a "." followed by a word
# character (`v6.0`, `.md`). A typographic apostrophe makes a possessive too.
RULING_VERB_WORDS: Final[tuple[str, ...]] = (
    "rules", "ruled", "accepts", "accepted", "selects", "selected", "approves", "approved",
    "decides", "decided", "chooses", "chose", "chosen", "opts", "opted", "signed off",
)
RULING_VERBS: Final[str] = "(?:" + "|".join(
    word.replace(" ", r"\s+") for word in RULING_VERB_WORDS
) + ")"
_SENTENCE_GAP: Final[str] = r"(?:[^.;\n]|\.(?=\w)|\n(?!\s*\n))"
_POSSESSIVE: Final[str] = r"['\u2019]s"
RULING_CLAIM_RE: Final[re.Pattern[str]] = re.compile(
    rf"\b(?:the\s+)?developer{_POSSESSIVE}\s+ruling\s+(?:is|was)\b"
    rf"|\b(?:the\s+)?developer(?:{_POSSESSIVE})?\b{_SENTENCE_GAP}{{0,60}}?"
    rf"(?<!`NOT YET )\b{RULING_VERBS}\b"
    rf"|\b{RULING_VERBS}\b{_SENTENCE_GAP}{{0,20}}?\bby\b{_SENTENCE_GAP}{{0,10}}?\bdeveloper\b"
    r"|^\*\*(?:Option selected|Options selected|Selected)",
    re.IGNORECASE | re.MULTILINE,
)
RECOMMENDED_MARK: Final[str] = "(Recommended)"
CLAUDE_PATH: Final[str] = "CLAUDE.md"


def opening_claude_text(repository_root: Path) -> str:
    """CLAUDE.md as committed at the v6.0 opening commit (`git show`), never the working file."""
    return blob_at(repository_root, g.OPENING_COMMIT, CLAUDE_PATH).decode("utf-8")


def ruling_text_problems(scannable: str, claude_text: str) -> list[str]:
    """Every authorizing term, the v4.1 approval words, a preference, an agent conclusion, a
    claim that the developer ruled, and an option marked `(Recommended)`, in agent-prepared
    text."""
    problems = list(builder.authorizing_text_problems(scannable))
    problems.extend(builder.approval_text_problems(scannable, claude_text))
    problems.extend(f"preference: {m.group(0)}" for m in g.PREFERENCE_RE.finditer(scannable))
    problems.extend(
        f"agent conclusion: {m.group(0)}" for m in g.AGENT_CONCLUSION_PATTERN.finditer(scannable)
    )
    problems.extend(f"ruling claim: {m.group(0)}" for m in RULING_CLAIM_RE.finditer(scannable))
    if RECOMMENDED_MARK in scannable:
        problems.append(f"option marked {RECOMMENDED_MARK}")
    return problems


# ---------------------------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------------------------


class _Out:
    """Paragraph accumulator: each `add` appends its lines and one blank line."""

    def __init__(self) -> None:
        self.lines: list[str] = []

    def add(self, *lines: str) -> None:
        self.lines.extend(lines)
        self.lines.append("")

    def text(self) -> str:
        while self.lines and self.lines[-1] == "":
            self.lines.pop()
        return "\n".join(self.lines) + "\n"


def packet_section(text: str, heading: str) -> str:
    """From `heading` to the next heading of the same or a higher level."""
    lines = text.split("\n")
    start = lines.index(heading)
    level = len(heading) - len(heading.lstrip("#"))
    end = len(lines)
    for index in range(start + 1, len(lines)):
        match = re.match(r"^(#{1,6}) ", lines[index])
        if match and len(match.group(1)) <= level:
            end = index
            break
    return "\n".join(lines[start:end])


TITLE: Final[str] = "# Phase 46 -- v6.0 Closing Gate Review Packet"
PACKET_OPENING: Final[str] = "Prepared by an agent. It rules on nothing."
OPENING_STATEMENTS: Final[tuple[str, ...]] = (
    "No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.",
    (
        "Every figure sits on a FIG line naming its source, the git object id of that source's "
        "content and the command that reproduces it."
    ),
    (
        "Text between quote or derived markers is quoted or derived by code from its source; "
        "every other line is agent-prepared."
    ),
)
# IN46R5-04: what the number sweep does not catch, stated where the developer reads the packet.
NUMBER_SWEEP_LIMITS: Final[str] = (
    "The number sweep over agent-prepared lines does not catch a number spelled out in words, a "
    "number inside a token shaped like a listed id whether or not that id exists, or a Roman "
    "numeral written in ASCII letters."
    # IN46R6-02: the shapes, named one per ID_SHAPES entry, in words and letters only.
    # WR46R7-01: each width in words as its regex has it, the heading shapes, this phase's review
    # id shape as measured, and no claim that the lists are complete. IN46R8-02: the review id's
    # round number as one or more digits, so that the clause holds for any round.
    " The id shapes it skips include, among others, these shapes observed in this phase's "
    "sources, with each width in words: a date, four digits, a hyphen, two digits, a hyphen and "
    "two digits; Phase, a space and one or two digits; a version, v, one or more digits, a dot "
    "and one or more digits; a lower-case hex token of seven to forty characters holding a "
    "letter; a threat id, T, a hyphen, one or two digits, a hyphen, one to three digits and an "
    "optional small letter; a decision or ruling id, D or R, two digits, a hyphen and two or "
    "three digits; DEMO, a hyphen, one or more digits and an optional capital; SHARD, a hyphen "
    "and two digits; a word of two to eight capitals other than SHARD or DEMO, a hyphen and two "
    "digits; and a token opening with two capitals and two digits, then any capitals and digits, "
    "then optionally a hyphen and two capitals, and ending in a hyphen, an optional capital and "
    "one or two digits, which holds this phase's review ids: two capitals, two digits, "
    "optionally a capital and one or more digits, a hyphen and two digits. On a heading line it "
    "also skips, among others, Phases, a space, two digits, a hyphen and two digits; Call, a "
    "space and one digit; and an item id."
)
# IN46R6-01: what the ruling-claim sweep (RULING_CLAIM_RE) does not catch, stated beside it.
# WR46R7-02: and the classes round seven measured, described abstractly, with no claim that the
# list is complete. WR46R8-01: the full-stop and look-alike clauses state only what is missed.
CLAIM_SWEEP_LIMITS: Final[str] = (
    "The ruling-claim sweep over agent-prepared lines does not catch, among others: a claim made "
    "with a noun, such as decision, choice, approval or sign-off; a claim naming developers in "
    "the plural; a claim whose subject is not the word developer, such as one in the second "
    "person or one naming the owner or the user; a long gap between the developer and the verb, "
    "or between a passive verb and by; a verb placed before the developer without by; a "
    "semicolon, or a full stop followed by a space or a line end, between the developer and the "
    "verb; a verb outside its list; or a soft hyphen, a modifier-letter apostrophe or any other "
    "look-alike or invisible character inside the word developer or its possessive, inside the "
    "verb, or inside ruling or by."
)


@snapshot
def render_review_packet(*, repository_root: Path) -> str:
    """The packet, LF-joined with one trailing LF. Plan 46-06 adds the remaining sections."""
    out = _Out()
    out.add(TITLE)
    out.add(PACKET_OPENING)
    for statement in OPENING_STATEMENTS:
        out.add(statement)
    out.add(NUMBER_SWEEP_LIMITS)
    out.add(CLAIM_SWEEP_LIMITS)
    _service(out, repository_root)
    _criteria(out, repository_root)
    _shard(out, repository_root)
    _forks(out, repository_root)
    _ruled(out, repository_root)
    _disclosures(out, repository_root)
    _how(out)
    _items(out, repository_root)
    _questions(out, repository_root)
    return out.text()


# ---------------------------------------------------------------------------------------------
# 46-05 Task 3: the service as built, the Phase 41-45 success criteria, the SHARD-05 record
# ---------------------------------------------------------------------------------------------

ENTRY_PATH: Final[str] = "src/hayes_verify/run_service_entry.py"
LIFECYCLE_PATH: Final[str] = "src/hayes_verify/run_service_lifecycle.py"
TERMINAL_PATH: Final[str] = "src/hayes_verify/run_service_terminal.py"
REQUEST_PATH: Final[str] = "src/hayes_verify/run_service_request.py"
RETAINED_PATH: Final[str] = "src/hayes_verify/run_service_retained.py"
SCHEMAS_DIR: Final[str] = "schemas"
SCHEMA_GLOB: Final[str] = "schemas/run_service_*.schema.json"
SUITE_45_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
FLAG_COUNT_PATTERN: Final[str] = r"\x22--[a-z-]+\x22: \x22"
FLAG_LIST_PATTERN: Final[str] = r"\x22(--[a-z-]+)\x22: \x22"
EXIT_NAME_PATTERN: Final[str] = r"^(EXIT_[A-Z_]+): Final\[int\] = [0-9]+$"
_PHASES: Final[str] = ".planning/phases"
_SC42_START: Final[str] = (
    "| 1 | The manifest is written once when a request is accepted and binds the digest of "
    "every input the run reads; a named test shows a second write is refused and leaves the "
    "first byte-identical | VERIFIED (regression)"
)

SERVICE_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "SVC-COMMAND": (
        ENTRY_PATH,
        "The command (SVC-02, D43-15..17).",
        "It reads its arguments with a closed",
    ),
    "SVC-RETAINED-FLAG": (
        ENTRY_PATH,
        (
            "exactly once as `--flag value`, in any order, and nothing else, plus one "
            "optional eighth flag"
        ),
        "Any other argument list",
    ),
    "RETAINED-REPLAY": (RETAINED_PATH, "What it decides.", "What it touches."),
}
SC_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "SC-41": (
        f"{_PHASES}/41-run-request-contract-pure-lifecycle-core/41-VERIFICATION.md",
        "### Observable Truths (ROADMAP success criteria, verbatim contract)",
        "### Required Artifacts",
    ),
    "SC-42": (
        f"{_PHASES}/42-run-store-persistent-lifecycle/42-VERIFICATION.md",
        _SC42_START,
        "**Score:**",
    ),
    "SC-43": (
        f"{_PHASES}/43-terminal-records-the-run-entry/43-VERIFICATION.md",
        "## Goal achievement: success criteria",
        "## Deferred items (Phase 44)",
    ),
    "SC-44": (
        f"{_PHASES}/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md",
        "| # | Criterion (ROADMAP.md, Phase 44)",
        "**Score:**",
    ),
    "SC-45": (
        (
            f"{_PHASES}/45-live-entry-on-recorded-responses-closing-re-measurement/"
            "45-VERIFICATION.md"
        ),
        "## Observable truths (ROADMAP success criteria)",
        "## Requirements coverage",
    ),
}
QUOTES.update(SERVICE_QUOTES)
QUOTES.update(SC_QUOTES)

# (FIG id, kind, locator, path), in packet order.
_TERMINAL_CODES: Final[tuple[str, ...]] = (
    "BLOCKED_CODES",
    "FAILED_CODES",
    "STOP_CODES",
    "VALIDATOR_FINDING_CODES",
    "SEAL_FINDING_CODES",
)
_ENTRY_CODES: Final[tuple[str, ...]] = ("REPLAY_FINDING_CODES", "APPLICABILITY_FILE_CODES")
_REQUEST_CODES: Final[tuple[str, ...]] = (
    "REQUEST_REFUSAL_CODES",
    "PROFILE_REFUSAL_CODES",
    "AUTHORIZATION_REFUSAL_CODES",
)
EXIT_NAMES: Final[tuple[str, ...]] = (
    "EXIT_RUN_SEALED",
    "EXIT_RUN_BLOCKED",
    "EXIT_RUN_FAILED",
    "EXIT_REQUEST_JOURNALED",
    "EXIT_STORE_REFUSED",
    "EXIT_APPLICABILITY_FILE_REFUSED",
    "EXIT_ARGUMENTS_REFUSED",
)


def _py(module: str, name: str, *, count: bool) -> str:
    dotted = f"hayes_verify.{module}.{name}"
    return f"len({dotted})" if count else dotted


HEADING_SERVICE: Final[str] = "## The service as built"
HEADING_CRITERIA: Final[str] = "## Success criteria of Phases 41-45 and the tests that prove them"
HEADING_SHARD: Final[str] = "## SHARD-05 record"
SHARD_POSTDATE_STATEMENT: Final[str] = (
    "The Phase 46 packet and gate files postdate this record and are not in its counts."
)
CRITERIA_INTRO: Final[str] = (
    "Each block below is quoted from that phase's verification report, from the table that maps "
    "each success criterion to the tests that prove it. No assessment is added."
)
UNRESOLVED_INTRO: Final[str] = (
    "Test names in the quote above with no definition under tests/ at HEAD, listed as quoted:"
)
# Test names quoted from the Phase 41-45 reports with no `def test_<name>` under tests/ at HEAD,
# measured; the packet lists them under their phase's quote, with no assessment.
UNRESOLVED_TEST_NAMES: Final[tuple[str, ...]] = ()
_TEST_TOKEN_RE: Final[re.Pattern[str]] = re.compile(r"\btest_[A-Za-z0-9_]+\b(?!\.py)")
_TEST_DEF_RE: Final[re.Pattern[str]] = re.compile(r"\bdef (test_[A-Za-z0-9_]+)")


def quoted_test_names(text: str) -> tuple[str, ...]:
    """The `test_<name>` tokens of `text`, in first-seen order, file names excluded."""
    return tuple(dict.fromkeys(_TEST_TOKEN_RE.findall(text)))


@snapshot
def defined_test_names(root: Path) -> frozenset[str]:
    """Every `def test_<name>` under tests/ as committed at the evaluation commit: K once
    recorded, else HEAD (`git grep`)."""
    at = evaluation_commit(root) or head_commit(root)
    code, out = _git(str(root), "grep", "-h", "-o", "-E", r"def test_[A-Za-z0-9_]+", at,
                     "--", "tests")
    if code not in (0, 1):
        raise OSError(f"git grep exited {code}")
    return frozenset(_TEST_DEF_RE.findall(out.decode("utf-8")))


def unresolved_test_names(text: str, root: Path) -> tuple[str, ...]:
    defined = defined_test_names(root)
    return tuple(name for name in quoted_test_names(text) if name not in defined)


def _quote(out: _Out, quote_id: str, root: Path) -> str:
    path, start, end = QUOTES[quote_id]
    lines = quote_block(quote_id, path, start, end, repository_root=root)
    out.add(*lines)
    return unquote(lines)


def _derived(out: _Out, derived_id: str, path: str, kind: str, locator: str, root: Path) -> None:
    out.add(*derived_block(derived_id, path, kind, locator, repository_root=root))


def _figs(out: _Out, root: Path, rows: tuple[tuple[str, str, str, str], ...]) -> None:
    out.add(*(fig_line(ident, kind, locator, path, repository_root=root)
              for ident, kind, locator, path in rows))


# WR46R2-02: every FIG row the renderer writes, (id, kind, locator, path), pinned here.
FigRow = tuple[str, str, str, str]
FLAG_FIGS: Final[tuple[FigRow, ...]] = (
    ("command_flags", "regex", FLAG_COUNT_PATTERN, ENTRY_PATH),
)
STATE_FIGS: Final[tuple[FigRow, ...]] = (
    ("lifecycle_states", "py", _py("run_service_lifecycle", "STATES", count=True),
     LIFECYCLE_PATH),
)
TERMINAL_FIGS: Final[tuple[FigRow, ...]] = tuple(
    (name.lower(), "py", _py("run_service_terminal", name, count=True), TERMINAL_PATH)
    for name in _TERMINAL_CODES
)
ENTRY_FIGS: Final[tuple[FigRow, ...]] = tuple(
    (name.lower(), "py", _py("run_service_entry", name, count=True), ENTRY_PATH)
    for name in _ENTRY_CODES
)
REQUEST_FIGS: Final[tuple[FigRow, ...]] = tuple(
    (name.lower(), "py", _py("run_service_request", name, count=True), REQUEST_PATH)
    for name in (*_REQUEST_CODES, "REFUSAL_CODES")
)
EXIT_FIGS: Final[tuple[FigRow, ...]] = tuple(
    (name.lower(), "py", _py("run_service_entry", name, count=False), ENTRY_PATH)
    for name in EXIT_NAMES
)
SCHEMA_FIGS: Final[tuple[FigRow, ...]] = (("schema_files", "glob", SCHEMA_GLOB, SCHEMAS_DIR),)
SHARD_FIGS: Final[tuple[FigRow, ...]] = (
    ("shard05_unsharded_collected", "json", "unsharded_collected", SUITE_45_PATH),
    ("shard05_known_failed_ids", "json", "len(known_failed_ids)", SUITE_45_PATH),
    ("shard05_ceiling_seconds", "json", "ceiling_seconds", SUITE_45_PATH),
    ("shard05_run_commit", "json", "runs[0].run_commit", SUITE_45_PATH),
)


def _service(out: _Out, root: Path) -> None:
    out.add(HEADING_SERVICE)
    out.add("The command, quoted from the docstring of the entry module:")
    _quote(out, "SVC-COMMAND", root)
    out.add("The optional input flag, quoted from the same docstring:")
    _quote(out, "SVC-RETAINED-FLAG", root)
    out.add("The flags of the closed parser, derived from its two flag tables:")
    _derived(out, "FLAGS", ENTRY_PATH, "regex", FLAG_LIST_PATTERN, root)
    _figs(out, root, FLAG_FIGS)
    out.add("The lifecycle states:")
    _derived(out, "STATES", LIFECYCLE_PATH, "py", _py("run_service_lifecycle", "STATES",
                                                       count=False), root)
    _figs(out, root, STATE_FIGS)
    out.add("The terminal codes and the finding codes of the terminal record:")
    for name in _TERMINAL_CODES:
        _derived(out, name, TERMINAL_PATH, "py", _py("run_service_terminal", name, count=False),
                 root)
    _figs(out, root, TERMINAL_FIGS)
    out.add("The replay finding codes and the applicability-file codes of the entry:")
    for name in _ENTRY_CODES:
        _derived(out, name, ENTRY_PATH, "py", _py("run_service_entry", name, count=False), root)
    _figs(out, root, ENTRY_FIGS)
    out.add("The request-side refusal codes, in their three groups, and their total:")
    for name in _REQUEST_CODES:
        _derived(out, name, REQUEST_PATH, "py", _py("run_service_request", name, count=False),
                 root)
    _figs(out, root, REQUEST_FIGS)
    out.add("The exit codes of the command, by name:")
    _derived(out, "EXIT_NAMES", ENTRY_PATH, "regex", EXIT_NAME_PATTERN, root)
    _figs(out, root, EXIT_FIGS)
    out.add("The run service schemas:")
    _derived(out, "SCHEMAS", SCHEMAS_DIR, "glob", SCHEMA_GLOB, root)
    _figs(out, root, SCHEMA_FIGS)
    out.add("The retained-replay path, quoted from the docstring of the retained-set module:")
    _quote(out, "RETAINED-REPLAY", root)


def _criteria(out: _Out, root: Path) -> None:
    out.add(HEADING_CRITERIA)
    out.add(CRITERIA_INTRO)
    for quote_id in SC_QUOTES:
        out.add(f"### Phase {quote_id.removeprefix('SC-')}")
        body = _quote(out, quote_id, root)
        unresolved = unresolved_test_names(body, root)
        if unresolved:
            out.add(UNRESOLVED_INTRO)
            out.add(*(f"- `{name}`" for name in unresolved))


def _shard(out: _Out, root: Path) -> None:
    out.add(HEADING_SHARD)
    out.add(f"The record is `{SUITE_45_PATH}`.")
    _figs(out, root, SHARD_FIGS)
    out.add("The known failed ids of the record:")
    _derived(out, "KNOWN_FAILED_IDS", SUITE_45_PATH, "json", "known_failed_ids", root)
    out.add(SHARD_POSTDATE_STATEMENT)


# ---------------------------------------------------------------------------------------------
# 46-06 Task 1: the forks ruled in each of Phases 40-45, the rulings cited, the disclosures
# ---------------------------------------------------------------------------------------------

# The re-verified Phase 44 report (the WR44-06 bullet's first line predates its closure text).
REVERIFIED_44_COMMIT: Final[str] = "49afb934c60ebc8c24b7389bd693b14de9749fbc"
_WR44_03_START: Final[str] = (
    "| 1 | **WR44-03.** VERIFY_PACKAGE_THEN_SEAL seals FAILED interrupted beside a package that "
    "may be valid when today's inputs fail to rebuild it. This contradicts D44-14's literal "
    "text, and per R44-13 every later duplicate then answers 33. R44-43 widened it to any "
    "uncoded `Exception` on that path. Rows 84-85's finished run"
)

PHASE_DIRS: Final[dict[str, str]] = {
    "40": f"{_PHASES}/40-six-shard-governed-suite",
    "41": f"{_PHASES}/41-run-request-contract-pure-lifecycle-core",
    "42": f"{_PHASES}/42-run-store-persistent-lifecycle",
    "43": f"{_PHASES}/43-terminal-records-the-run-entry",
    "44": f"{_PHASES}/44-idempotency-single-use-resume-crash-matrix",
    "45": f"{_PHASES}/45-live-entry-on-recorded-responses-closing-re-measurement",
}
_P40, _P41, _P42, _P43, _P44, _P45 = (PHASE_DIRS[phase] for phase in PHASE_DIRS)
_P46: Final[str] = f"{_PHASES}/46-closing-gate-review-packet-blocking-ruling"
HEADING_LINE_PATTERN: Final[str] = r"^(###? .*)$"


def decision_id_pattern(phase: str) -> str:
    return r"\bD" + phase + r"-[0-9]{2}\b"


def rulings_glob(phase: str) -> str:
    return f"{PHASE_DIRS[phase]}/{phase}-RULINGS-*.md"


@snapshot
def rulings_files(phase: str, root: Path) -> list[str]:
    """The RULINGS files of a phase, as tracked at the evaluation point (CR46R2-01)."""
    directory = PHASE_DIRS[phase]
    at = evaluation_commit(root)
    found = locate("glob", rulings_glob(phase), directory, at, repository_root=root)
    return derived_items(found)


def rulings_fig(phase: str) -> tuple[str, str, str, str]:
    """The FIG row counting a phase's RULINGS files."""
    return (f"rulings_files_phase_{phase}", "glob", rulings_glob(phase), PHASE_DIRS[phase])


def fig_table() -> dict[str, tuple[str, str, str]]:
    """WR46R2-02: FIG id -> (kind, locator, path), for every FIG row the renderer writes. Built
    from the pinned rows, never from a packet."""
    rows = (
        *FLAG_FIGS, *STATE_FIGS, *TERMINAL_FIGS, *ENTRY_FIGS, *REQUEST_FIGS, *EXIT_FIGS,
        *SCHEMA_FIGS, *SHARD_FIGS, *(rulings_fig(phase) for phase in PHASE_DIRS),
    )
    return {ident: (kind, locator, path) for ident, kind, locator, path in rows}


HEADING_FORKS: Final[str] = "## Forks ruled in each phase"
FORKS_INTRO: Final[str] = (
    "For each phase, the decision ids of its CONTEXT file are derived by code, and so are the "
    "headings of each of its RULINGS files. Each list names its source and its commit."
)

# (ids that introduce the citation, quote ids), in packet order (D46-06).
RULED_CITATIONS: Final[tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]] = (
    (("CR45R3-W1", "R45-07"), ("RULED-R45-07",)),
    (("SHARD-05", "R45-08"), ("RULED-R45-08",)),
    (("D45-06", "R45-03"), ("RULED-R45-03",)),
    (
        ("CR45-C1", "CR45-C2", "CR45-W1", "CR45-W3", "CR45-W4", "CR45-W5", "R45-05", "R45-06"),
        ("RULED-R45-05-06", "RULED-R45-06-SCOPE"),
    ),
    (("R45-04",), ("RULED-R45-04",)),
    (("WR44-03", "R44-29"), ("RULED-R44-29",)),
    (("WR44-06", "R44-32"), ("RULED-R44-32",)),
    (
        (
            "R44-13", "R44-108", "R44-120", "UR44-03", "R44-82", "R44-88", "R44-110",
            "R44-121", "UR44-01", "UR44-02", "UR44-04", "UR44-05", "UR44-06", "R44-106",
            "GR44-03", "GR44-04", "GR44-05", "GR44-06", "R44-49", "IN44-02", "IN44-03",
            "GC44-02", "GC44-03", "R44-38", "R44-39", "R44-41", "R44-42", "IN44-04", "IN44-05",
            "IN44-06", "R44-40", "R44-02", "R44-14", "D44-16",
        ),
        ("RULED-R44-LIST",),
    ),
    (("WR41-01", "WR41-02", "WR41-03", "WR41-04"), ("RULED-WR41",)),
    (("T-42-52",), ("RULED-42-VERIFICATION", "RULED-42-VERIFICATION-Q2", "RULED-42-REVIEW-6")),
    (("T-40-69", "CR40R3-01", "D40-02"), ("RULED-T-40-69", "RULED-40-LIMITS", "RULED-40-EMS")),
    (("T-43-95", "GC43C-WR-01", "R43-30"), ("RULED-R43-30",)),
)
RULED_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "RULED-R45-07": (
        f"{_P45}/45-RULINGS-EXECUTE.md",
        '### R45-07, header "CR45R3-W1"',
        '### R45-08, header "Dirty tree"',
    ),
    "RULED-R45-08": (f"{_P45}/45-RULINGS-EXECUTE.md", '### R45-08, header "Dirty tree"', None),
    "RULED-R45-03": (f"{_P45}/45-RULINGS-PLAN.md", '## R45-03, header "D45-06"', None),
    "RULED-R45-05-06": (
        f"{_P45}/45-RULINGS-EXECUTE.md",
        '### R45-05, header "CR45 gaps"',
        "**Scope.** These rulings cover CR45-C1",
    ),
    "RULED-R45-06-SCOPE": (
        f"{_P45}/45-RULINGS-EXECUTE.md",
        "**Scope.** These rulings cover CR45-C1",
        PARAGRAPH,
    ),
    "RULED-R45-04": (
        f"{_P45}/45-RULINGS-EXECUTE.md",
        '## R45-04, header "45-03 S15"',
        through("Any other count change, or any edit to another file"),
    ),
    "RULED-R44-29": (
        f"{_P44}/44-VERIFICATION.md",
        _WR44_03_START,
        "## Open items (unruled)",
    ),
    "RULED-R44-32": (
        f"{_P44}/44-VERIFICATION.md",
        "- **WR44-06: accepted with rationale",
        '- **R44-13 ("DS-6 stray")',
    ),
    "RULED-R44-LIST": (
        f"{_P44}/44-VERIFICATION.md",
        '- **R44-13 ("DS-6 stray")',
        "**Orchestrator selections under R44-95 (NOT developer rulings",
    ),
    "RULED-WR41": (f"{_P41}/41-RULINGS-WR.md", '## WR41-01, header "WR41-01"', None),
    "RULED-42-VERIFICATION": (
        f"{_P42}/42-RULINGS-VERIFICATION.md",
        '## Q1, header "SC3 residual"',
        through("files. The full suite isn't re-run"),
    ),
    "RULED-42-VERIFICATION-Q2": (
        f"{_P42}/42-RULINGS-VERIFICATION.md",
        '## Q2, header "42-08 scope"',
        None,
    ),
    "RULED-42-REVIEW-6": (f"{_P42}/42-RULINGS-REVIEW-6.md", '## Q1, header "R6 warnings"', None),
    "RULED-T-40-69": (
        f"{_P40}/40-VERIFICATION.md",
        "- Supersession residual T-40-69",
        "- Carried review items:",
    ),
    "RULED-40-LIMITS": (
        f"{_P40}/40-VERIFICATION.md",
        "- D40-02 (stated limit)",
        "- `under_counted_files`",
    ),
    "RULED-40-EMS": (
        f"{_P40}/40-VERIFICATION.md",
        "- For the fifth pass, EMS was detached",
        "- The slowest shard, shard-4",
    ),
    "RULED-R43-30": (
        f"{_P43}/43-VERIFICATION.md",
        "- **T-43-95 (GC43C-WR-01, R43-30",
        "**Deferred findings, all UNRULED.**",
    ),
}
QUOTES.update(RULED_QUOTES)
QUOTE_COMMITS["RULED-R44-32"] = REVERIFIED_44_COMMIT

HEADING_RULED: Final[str] = "## Already ruled and not asked again"
RULED_INTRO: Final[str] = (
    "Each item below was given a disposition by the developer at the orchestrator's own "
    "question. It is quoted from its record and is not asked again; to reopen one, type its id "
    "under Other on DEBT_ALL."
)

# The disclosures (D46-08, D46-09, R45-03, R45-08, research A4).
DISCLOSURE_QUOTES: Final[dict[str, tuple[str, str, str | None]]] = {
    "DISC-D46-08": (
        f"{_P46}/46-CONTEXT.md",
        "- **D46-08 SC3 is checked over committed trees.**",
        "- **D46-09 The packet quotes the committed copy.**",
    ),
    "DISC-R45-03": (
        f"{_P45}/45-VERIFICATION.md",
        "- **Scope**: the recorded corpus is synthetic (R45-03).",
        "## Anti-patterns",
    ),
    "DISC-R45-08": (
        f"{_P45}/45-VERIFICATION.md",
        "## SHARD-05 dirty-tree disclosure",
        "## Carried debt",
    ),
    "DISC-45-07-LIST": (
        f"{_P45}/45-07-SUMMARY.md",
        "The working tree carried pre-session uncommitted edits during the run",
        "## Task 3: the judge",
    ),
    "DISC-PRESENT-SET": (
        g.LEDGER_RELATIVE_PATH,
        "## 46-06 Task 1 -- present tracked-modified set",
        "End of present tracked-modified set.",
    ),
    "CLAUDE-SCOPE": (CLAUDE_PATH, "No live run, live evidence acquisition", "## Critical anti"),
    "CLAUDE-HUMAN-CHECKPOINTS": (
        CLAUDE_PATH,
        "### Human checkpoints",
        "### For the plan-checker",
    ),
}
QUOTES.update(DISCLOSURE_QUOTES)
CLAUDE_QUOTE_IDS: Final[tuple[str, ...]] = ("CLAUDE-SCOPE", "CLAUDE-HUMAN-CHECKPOINTS")
QUOTE_COMMITS.update({quote_id: g.OPENING_COMMIT for quote_id in CLAUDE_QUOTE_IDS})

HEADING_DISCLOSURES: Final[str] = "## Disclosures"
DISCLOSURES_INTRO: Final[str] = (
    "Each disclosure below is quoted from its record. Nothing is assessed."
)
SWAP_STATEMENT: Final[str] = (
    "The swap removes only the entry D46-08 names; the sections quoted here are from the "
    "committed copy."
)
DIRTY_LISTS_STATEMENTS: Final[dict[bool, str]] = {
    True: "Computed by code: the two lists of paths above are equal.",
    False: "Computed by code: the two lists of paths above are not equal.",
}
ASSESSMENT_WORDS: Final[tuple[str, ...]] = (
    "critical",
    "severe",
    "minor",
    "low risk",
    "high risk",
    "harmless",
    "safe to",
    "should",
    "recommend",
)
_SUMMARY_PATH_RE: Final[re.Pattern[str]] = re.compile(
    r"(?<![\w/:.-])((?:[\w.-]+/)+[\w.-]+\.(?:py|ps1|json|md))\b"
)
# WR46R2-04: a porcelain line holds one path, bare or double-quoted, and nothing else.
_PORCELAIN_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^[ MADRCU?!]{2} ("(?:[^"\\\n]|\\.)+"|\S+)$', re.MULTILINE
)


def summary_paths(text: str) -> frozenset[str]:
    """The repository paths a prose disclosure names (a directory part and a file suffix)."""
    return frozenset(_SUMMARY_PATH_RE.findall(text))


def porcelain_paths(text: str) -> frozenset[str]:
    """The paths of the `git status --porcelain` lines in `text`."""
    return frozenset(_PORCELAIN_LINE_RE.findall(text))


# IN46-05: a prose path is read only with a directory part, so a root-level path of the porcelain
# set can never be matched; the packet says so whenever the set holds one.
ROOT_LEVEL_STATEMENT: Final[str] = (
    "A path with no directory part is matched on the porcelain side only: the paths named in the "
    "prose disclosure are read with a directory part. The present set holds such a path."
)


def root_level_paths(porcelain_body: str) -> frozenset[str]:
    """The porcelain paths with no directory part."""
    return frozenset(path for path in porcelain_paths(porcelain_body) if "/" not in path)


def dirty_lists_equal(summary_body: str, porcelain_body: str) -> bool:
    """Whether the paths named in the 45-07 disclosure equal the present tracked-modified set."""
    return summary_paths(summary_body) == porcelain_paths(porcelain_body)


def assessment_problems(scannable: str) -> list[str]:
    """One problem per ASSESSMENT_WORDS entry in agent-prepared text, compared without case."""
    folded = scannable.lower()
    return [f"assessment word: {word}" for word in ASSESSMENT_WORDS if word in folded]


# WR46-07: a quote of a file this phase's own agents write is no committed source an agent did
# not author, so its body is swept like agent-prepared text; the present tracked-modified set is
# further held to its pinned frame, with only porcelain lines inside the fence.
AGENT_RECORDED_PREFIXES: Final[tuple[str, ...]] = (_P46 + "/",)
PRESENT_SET_QUOTE: Final[str] = "DISC-PRESENT-SET"
PRESENT_SET_FRAME: Final[tuple[str, ...]] = (
    "## 46-06 Task 1 -- present tracked-modified set",
    "",
    (
        "The output of `git status --porcelain --untracked-files=no`, recorded at HEAD "
        "0fdd730016 before"
    ),
    "any 46-06 edit, verbatim:",
    "",
    "```",
)
PRESENT_SET_CLOSE: Final[str] = "```"
PRESENT_SET_FRAME_PROBLEM: Final[str] = "a line outside the fence is not the pinned frame"
# WR46R2-04: the HEAD the present set was recorded at, as the pinned frame names it.
PRESENT_SET_COMMIT: Final[str] = "0fdd730016df9e59d7d37c0015664944c610b921"
# WR46R2-04: the lines of an agent-written quote that carry a figure, each measured at the fix
# and pinned by its sha256: the four lines of the D46-08 context entry naming the opening
# commit, the start rulings and the CLAUDE.md sizes and digests. Any other line with a figure is
# reported.
AGENT_QUOTE_NUMBER_LINES: Final[dict[str, frozenset[str]]] = {
    "DISC-D46-08": frozenset(
        {
            "2e93b0a24c752da3e931dcdbb226f8200921d609b4f7eac13e188d7844ae43d4",
            "6adaf6f9c8dee2eb2e97a687707a75c110cbca7f4e3dc983b4fefcd18e6a8276",
            "fc2ba35893f33ed7eb12bf62935c7eb687964ebc42fd5ba5934068869023b6ea",
            "5ad13a62c8b4170a6fcf87ad02ff9885b91b43646e4720ff5356d80107f3af22",
        }
    ),
}


def _tracked_at(root: Path, commit: str, path: str) -> bool:
    """`path` is a tracked file or directory at the full commit `commit` (`git cat-file -e`)."""
    return _git(str(root), "cat-file", "-e", f"{commit}:{path}")[0] == 0


def present_set_problems(body: str, root: Path = REPO_ROOT) -> list[str]:
    """The pinned frame, then only porcelain lines, each naming one path tracked at the recorded
    HEAD (WR46R2-04), then the closing fence and nothing after."""
    lines = body.split("\n")
    frame = len(PRESENT_SET_FRAME)
    if (
        len(lines) <= frame
        or tuple(lines[:frame]) != PRESENT_SET_FRAME
        or lines[-1] != PRESENT_SET_CLOSE
    ):
        return [PRESENT_SET_FRAME_PROBLEM]
    problems: list[str] = []
    for line in lines[frame:-1]:
        match = _PORCELAIN_LINE_RE.fullmatch(line)
        if match is None:
            problems.append(f"fenced line is not a porcelain line: {line}")
            continue
        path = match.group(1)
        bare = path[1:-1] if path.startswith('"') and "\\" not in path else path
        if not _tracked_at(root, PRESENT_SET_COMMIT, bare):
            problems.append(
                f"fenced path is not tracked at {short(PRESENT_SET_COMMIT)}: {path}"
            )
    return problems


def _agent_number_problems(quote_id: str, body: str) -> list[str]:
    """WR46R2-04: the number sweep over each line of an agent-written quote, except the lines
    pinned in AGENT_QUOTE_NUMBER_LINES; the present set is held line by line to tracked paths
    instead."""
    if quote_id == PRESENT_SET_QUOTE:
        return []
    pinned = AGENT_QUOTE_NUMBER_LINES.get(quote_id, frozenset())
    problems: list[str] = []
    for number, line in enumerate(body.split("\n"), 1):
        if hashlib.sha256(line.encode("utf-8")).hexdigest() in pinned:
            continue
        if unmeasured_number_problems(line):
            problems.append(f"line {number}: unmeasured number: {line}")
    return problems


def agent_quote_problems(
    quote_id: str, path: str, body: str, claude_text: str, root: Path = REPO_ROOT
) -> list[str]:
    """The assessment, ruling and number sweeps over the body of a quote whose path lies under
    AGENT_RECORDED_PREFIXES, and the frame and path checks for the present tracked-modified
    set."""
    if not path.startswith(AGENT_RECORDED_PREFIXES):
        return []
    found = assessment_problems(body) + ruling_text_problems(body, claude_text)
    found += _agent_number_problems(quote_id, body)
    if quote_id == PRESENT_SET_QUOTE:
        found += present_set_problems(body, root)
    return [f"quote {quote_id}: {problem}" for problem in found]


def _forks(out: _Out, root: Path) -> None:
    out.add(HEADING_FORKS)
    out.add(FORKS_INTRO)
    for phase, directory in PHASE_DIRS.items():
        out.add(f"### Phase {phase}")
        context = f"{directory}/{phase}-CONTEXT.md"
        out.add(f"The decision ids of `{context}`, distinct, in numeric order:")
        _derived(out, f"FORKS-{phase}-CONTEXT", context, "regex_ids",
                 decision_id_pattern(phase), root)
        out.add(f"The number of RULINGS files under `{directory}`:")
        _figs(out, root, (rulings_fig(phase),))
        for path in rulings_files(phase, root):
            name = path.rsplit("/", 1)[1].removesuffix(".md")
            out.add(f"The headings of `{path}`, in order:")
            _derived(out, f"FORKS-{name}", path, "regex", HEADING_LINE_PATTERN, root)


def _ruled(out: _Out, root: Path) -> None:
    out.add(HEADING_RULED)
    out.add(RULED_INTRO)
    for ids, quote_ids in RULED_CITATIONS:
        out.add(", ".join(ids) + ":")
        for quote_id in quote_ids:
            _quote(out, quote_id, root)


def _disclosures(out: _Out, root: Path) -> None:
    out.add(HEADING_DISCLOSURES)
    out.add(DISCLOSURES_INTRO)
    out.add("The CLAUDE.md swap and its re-pin, quoted from the phase context:")
    _quote(out, "DISC-D46-08", root)
    out.add("The Phase 45 corpus, quoted from the Phase 45 verification report:")
    _quote(out, "DISC-R45-03", root)
    out.add("The dirty-tree condition of the SHARD-05 run, quoted from the same report:")
    _quote(out, "DISC-R45-08", root)
    out.add("The files named in the SHARD-05 disclosure of `45-07-SUMMARY.md`:")
    summary = _quote(out, "DISC-45-07-LIST", root)
    out.add("The present tracked-modified set, recorded in the ledger by this plan:")
    present = _quote(out, "DISC-PRESENT-SET", root)
    out.add(DIRTY_LISTS_STATEMENTS[dirty_lists_equal(summary, present)])
    if root_level_paths(present):
        out.add(ROOT_LEVEL_STATEMENT)
    out.add("CLAUDE.md Section Scope, quoted from the committed copy at the v6.0 opening commit:")
    _quote(out, "CLAUDE-SCOPE", root)
    out.add("CLAUDE.md Section Human checkpoints, quoted from the same commit:")
    _quote(out, "CLAUDE-HUMAN-CHECKPOINTS", root)
    out.add(SWAP_STATEMENT)


# ---------------------------------------------------------------------------------------------
# 46-06 Task 2: how the questions are asked, the per-item sections with the debt quoted or listed,
# and the questions as they will be asked (R46-01, R46-03, D46-02, D46-05, D46-07)
# ---------------------------------------------------------------------------------------------

PAIR_RULE_DISCLOSURE: Final[str] = (
    "R46-01 says that 'None now' selected together with a step marks that item NOT YET RULED. "
    "This gate marks both NEXT and NEXT_NONE NOT YET RULED in that case. That reading of R46-01 "
    "is the orchestrator's interpretation, not a ruling, and nothing is inferred from either "
    "answer."
)
HEADING_HOW: Final[str] = "## How the questions are asked"
HOW_STATEMENTS: Final[tuple[str, ...]] = (
    (
        "The orchestrator asks the items through its own AskUserQuestion calls in the main "
        "session, in the calls listed under Questions as they will be asked, in that order."
    ),
    (
        "ACCEPT_WHY is asked in a call of its own, right after the call that holds ACCEPT, and "
        "only when ACCEPT is answered `Do not accept`."
    ),
    (
        "NEXT is a multi-select of the step labels. The option `None now -- close v6.0 only` is "
        "asked as the separate item NEXT_NONE."
    ),
    (
        "An answer of `None now -- close v6.0 only` together with any step is recorded verbatim "
        "and left NOT YET RULED."
    ),
    "An item answered `Not ruling now` stays NOT YET RULED.",
    "Text typed under Other is recorded verbatim and never mapped onto an option.",
    "No option carries a preference.",
    "The developer may decline to be asked.",
)
HEADING_QUESTIONS: Final[str] = "## Questions as they will be asked"
QUESTION_PREFIX: Final[str] = "**Question as it will be asked:** "
OPTIONS_HEADING: Final[str] = "**Options, in order, each with its description:**"
DEBT_QUOTES_INTRO: Final[str] = "The source records of this item, each quoted verbatim:"
LISTED_INTRO: Final[str] = (
    "The debt below is listed by id, by phase, each with its source; nothing is quoted or "
    "assessed. Items ruled before are under Already ruled and not asked again."
)
CONDITIONAL_INTRO: Final[str] = "Asked alone, only when ACCEPT is recorded as `Do not accept`."
ASK_INTRO: Final[str] = (
    "Each entry below is derived by code from the gate module: the header, the multiSelect flag, "
    "the question, and each offered label with its description, as the call will carry them."
)


def item_heading(item: str) -> str:
    """The `## <SECTION> <ITEM>` heading the record's `**Presented in:**` line names."""
    return f"## {g.SECTION} {item}"


DEBT_QUOTES: Final[dict[str, dict[str, tuple[str, str, str | None]]]] = {
    "DEBT_CR45_W2": {
        "D-CR45-W2-REVIEW": (f"{_P45}/45-REVIEW.md", "### CR45-W2:", "### CR45-W3:"),
        "D-CR45-W2-VERIFICATION": (
            f"{_P45}/45-VERIFICATION.md",
            "- **CR45-W2 / T-45-31**",
            ONE_LINE,
        ),
        "D-T-45-31": (f"{_P45}/45-04-PLAN.md", "| T-45-31 |", ONE_LINE),
        "D-T-45-61": (f"{_P45}/45-08-PLAN.md", "| T-45-61 |", ONE_LINE),
        "D-R45-06-SCOPE": (
            f"{_P45}/45-RULINGS-EXECUTE.md",
            "**Scope.** These rulings cover CR45-C1",
            PARAGRAPH,
        ),
    },
    "DEBT_T45_62": {
        "D-T-45-62": (f"{_P45}/45-08-PLAN.md", "| T-45-62 |", ONE_LINE),
        "D-T-45-62-VERIFICATION": (
            f"{_P45}/45-VERIFICATION.md",
            "- **T-45-62 (method)**",
            ONE_LINE,
        ),
        "D-T-45-62-REVIEW-2": (f"{_P45}/45-REVIEW-2.md", "| CR45-W4 |", ONE_LINE),
    },
    "DEBT_T43_63": {
        "D-T-43-63": (f"{_P43}/43-08-PLAN.md", "| T-43-63 |", ONE_LINE),
        "D-GC43-IN-06": (
            f"{_P43}/43-REVIEW-GAPCLOSURE.md",
            "### GC43-IN-06 (Info)",
            "### GC43-IN-07",
        ),
    },
    "DEBT_T43_64": {
        "D-T-43-64": (f"{_P43}/43-08-PLAN.md", "| T-43-64 |", ONE_LINE),
    },
    "DEBT_CR43_07": {
        "D-CR43-07": (f"{_P43}/43-REVIEW.md", "### CR43-07 (Info)", "### CR43-08"),
        "D-CR43-07-VERIFICATION": (
            f"{_P43}/43-VERIFICATION.md",
            "The 23 files changed in the phase range",
            PARAGRAPH,
        ),
    },
    "DEBT_T44_119": {
        "D-T-44-119": (f"{_P44}/44-SECURITY.md", "| T-44-119 |", ONE_LINE),
        "D-AR-119": (f"{_P44}/44-SECURITY.md", "| AR-119 |", ONE_LINE),
        "D-R44-102": (f"{_P44}/44-VERIFICATION.md", '- **R44-102 ("Widen', "- **R44-104 ("),
        "D-R44-104": (f"{_P44}/44-VERIFICATION.md", "- **R44-104 (", "- **R44-118.**"),
    },
    "DEBT_T44_120": {
        "D-T-44-120": (f"{_P44}/44-SECURITY.md", "| T-44-120 |", ONE_LINE),
        "D-AR-120": (f"{_P44}/44-SECURITY.md", "| AR-120 |", ONE_LINE),
        "D-R44-101": (f"{_P44}/44-VERIFICATION.md", "- **Z5 (R44-101", '- **R44-102 ("Widen'),
    },
    "DEBT_T44_118": {
        "D-T-44-118": (f"{_P44}/44-SECURITY.md", "| T-44-118 |", ONE_LINE),
        "D-AR-118": (f"{_P44}/44-SECURITY.md", "| AR-118 |", ONE_LINE),
        "D-R44-98": (f"{_P44}/44-VERIFICATION.md", "- **PR44-03 (R44-98", "- **Z5 (R44-101"),
    },
    "DEBT_T44_136": {
        "D-T-44-136": (f"{_P44}/44-SECURITY.md", "| T-44-136 |", ONE_LINE),
        "D-AR-136": (f"{_P44}/44-SECURITY.md", "| AR-136 |", ONE_LINE),
        "D-R44-118": (
            f"{_P44}/44-VERIFICATION.md",
            "- **R44-118.**",
            "**Fixed as ruled (previous report, kept):**",
        ),
        "D-R44-95-SELECTIONS": (
            f"{_P44}/44-VERIFICATION.md",
            "- **Orchestrator selections under R44-95, NOT developer rulings:**",
            PARAGRAPH,
        ),
    },
}
for _quotes in DEBT_QUOTES.values():
    QUOTES.update(_quotes)

# The debt as listed (46-RESEARCH.md section C), (token, source path), by phase; each token is
# spelled as its source writes it. The items the 44-VERIFICATION developer-rulings list names are
# cited under RULED_CITATIONS instead, so that no id is in two of the three categories.
LISTED_DEBT: Final[tuple[tuple[str, str], ...]] = (
    ("CR40-04, 05, 06, 09, 14 and Info items", f"{_P40}/40-VERIFICATION.md"),
    ("CR40R4-08..17", f"{_P40}/40-VERIFICATION.md"),
    ("CR40R7-02..04", f"{_P40}/40-VERIFICATION.md"),
    ("CR40R8-01..04", f"{_P40}/40-VERIFICATION.md"),
    ("The slowest shard, shard-4, ran 3586.83 s", f"{_P40}/40-VERIFICATION.md"),
    ("CR40R5-03", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-04", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-06", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-07", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-08", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-09", f"{_P40}/40-REVIEW-R5.md"),
    ("CR40R5-10", f"{_P40}/40-REVIEW-R5.md"),
    ("IN41-01..07", f"{_P41}/41-VERIFICATION.md"),
    ("R2-IN42-02", f"{_P42}/42-VERIFICATION.md"),
    ("R5-IN42-01..03", f"{_P42}/42-RULINGS-REVIEW-5.md"),
    ("T-43-12", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-13", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-14", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-31", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-34", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-38", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-50", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-52", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-54", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-57", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-68", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-72", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-77", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-84", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-86", f"{_P43}/43-VERIFICATION.md"),
    ("T-43-89", f"{_P43}/43-VERIFICATION.md"),
    ("CR43-08", f"{_P43}/43-VERIFICATION.md"),
    ("CR43-09", f"{_P43}/43-VERIFICATION.md"),
    ("CR43-10", f"{_P43}/43-VERIFICATION.md"),
    ("CR43-11", f"{_P43}/43-VERIFICATION.md"),
    ("GC43-IN-05", f"{_P43}/43-VERIFICATION.md"),
    ("GC43-IN-07", f"{_P43}/43-VERIFICATION.md"),
    ("GC43-IN-08", f"{_P43}/43-VERIFICATION.md"),
    ("GC43B-IN-01", f"{_P43}/43-VERIFICATION.md"),
    ("GC43B-IN-02", f"{_P43}/43-VERIFICATION.md"),
    ("GC43C-IN-01", f"{_P43}/43-VERIFICATION.md"),
    ("GC43C-IN-02", f"{_P43}/43-VERIFICATION.md"),
    ("GC43C-IN-03", f"{_P43}/43-VERIFICATION.md"),
    ("GC43D-IN-01", f"{_P43}/43-VERIFICATION.md"),
    ("GC43D-IN-02", f"{_P43}/43-VERIFICATION.md"),
    ("GC43D-IN-03", f"{_P43}/43-VERIFICATION.md"),
    ("GC43D-IN-04", f"{_P43}/43-VERIFICATION.md"),
    ("UR44-07", f"{_P44}/44-VERIFICATION.md"),
    ("R44-96", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-97", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-99", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-100", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-103", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-105", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-113", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-114", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-115", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("R44-119", f"{_P44}/44-RULINGS-REVIEW.md"),
    ("CR45-I1..I5", f"{_P45}/45-RULINGS-EXECUTE.md"),
    ("CR45R2-I1..I3", f"{_P45}/45-RULINGS-EXECUTE.md"),
    ("CR45R2-W2", f"{_P45}/45-RULINGS-EXECUTE.md"),
    ("CR45R2-W3", f"{_P45}/45-RULINGS-EXECUTE.md"),
    ("CR45R3-I1", f"{_P45}/45-VERIFICATION.md"),
    ("45-07 amended its own commit before any other commit", f"{_P45}/45-VERIFICATION.md"),
    ("The 45-07 judge waives three Phase 40 binding messages", f"{_P45}/45-VERIFICATION.md"),
    ("The 13 known failing ids are pre-existing and unchanged", f"{_P45}/45-VERIFICATION.md"),
    ("CR45R3-I2", f"{_P45}/45-REVIEW-3.md"),
)
ID_TOKEN_RE: Final[re.Pattern[str]] = re.compile(
    r"[A-Z][A-Za-z0-9]*(?:-[A-Z0-9]+)*-[A-Z]?[0-9]+"
    r"(?:\.\.(?:[A-Z][A-Za-z0-9-]*-)?[A-Z]?[0-9]+)?"
)
_RANGE_RE: Final[re.Pattern[str]] = re.compile(
    r"^(?P<head>.*?)(?P<a>[0-9]+)\.\.(?P<tail>.*?)(?P<b>[0-9]+)$"
)


def expand_ids(token: str) -> frozenset[str]:
    """The ids a token names: every id it holds, with a range such as `CR45-I1..I5` or
    `R44-96..R44-105` expanded to each id in it."""
    found: set[str] = set()
    for ident in ID_TOKEN_RE.findall(token):
        match = _RANGE_RE.match(ident)
        if match is None or not match.group("head").endswith(match.group("tail")):
            found.add(ident)
            continue
        width = len(match.group("a")) if match.group("a").startswith("0") else 1
        low, high = int(match.group("a")), int(match.group("b"))
        found.update(match.group("head") + str(n).zfill(width) for n in range(low, high + 1))
    return frozenset(found)


def asked_ids() -> frozenset[str]:
    return frozenset().union(*(expand_ids(text) for text in g.DEBT_IDS.values()))


def cited_ids() -> frozenset[str]:
    return frozenset(ident for ids, _ in RULED_CITATIONS for ident in ids)


def listed_ids(listed: tuple[tuple[str, str], ...] = LISTED_DEBT) -> frozenset[str]:
    return frozenset().union(*(expand_ids(token) for token, _ in listed))


def listed_sources(listed: tuple[tuple[str, str], ...] = LISTED_DEBT) -> dict[str, list[str]]:
    """Source path -> its tokens, in LISTED_DEBT order."""
    grouped: dict[str, list[str]] = {}
    for token, path in listed:
        grouped.setdefault(path, []).append(token)
    return grouped


def category_problems(listed: tuple[tuple[str, str], ...] = LISTED_DEBT) -> list[str]:
    """One problem per id in two of the asked, cited and listed categories, and per listed token
    repeated."""
    problems: list[str] = []
    named = {"asked": asked_ids(), "cited": cited_ids(), "listed": listed_ids(listed)}
    for first, second in (("asked", "cited"), ("asked", "listed"), ("cited", "listed")):
        for ident in sorted(named[first] & named[second]):
            problems.append(f"{ident}: {first} and {second}")
    tokens = [token for token, _ in listed]
    for token in sorted({token for token in tokens if tokens.count(token) > 1}):
        problems.append(f"{token}: listed {tokens.count(token)} times")
    return problems


@snapshot
def listed_presence_problems(
    listed: tuple[tuple[str, str], ...] = LISTED_DEBT, *, repository_root: Path
) -> list[str]:
    """One problem per listed token that does not occur verbatim in its source at the evaluation
    commit: K once recorded, else HEAD (CR46R2-01)."""
    problems: list[str] = []
    at = evaluation_commit(repository_root)
    for token, path in listed:
        if token not in blob_at(repository_root, at or "HEAD", path).decode("utf-8"):
            problems.append(f"{token}: not in {path} at {evaluation_label(at)}")
    return problems


def _phase_of(path: str) -> str:
    return next(phase for phase, directory in PHASE_DIRS.items() if path.startswith(directory))


def _how(out: _Out) -> None:
    out.add(HEADING_HOW)
    for statement in HOW_STATEMENTS:
        out.add(statement)
    out.add(PAIR_RULE_DISCLOSURE)


def _item_question(out: _Out, item: str, root: Path) -> None:
    out.add(QUESTION_PREFIX.rstrip())
    _derived(out, f"ITEM-QUESTION-{item}", GATE_PATH, "gate", f"QUESTION[{item}]", root)
    out.add(OPTIONS_HEADING)
    _derived(out, f"ITEM-OPTIONS-{item}", GATE_PATH, "gate", f"OPTIONS[{item}]", root)


def _items(out: _Out, root: Path) -> None:
    for item in g.ITEM_IDS:
        out.add(item_heading(item))
        out.add(g.ITEM_TITLES[item] + ".")
        _item_question(out, item, root)
        if item in DEBT_QUOTES:
            out.add(DEBT_QUOTES_INTRO)
            for quote_id in DEBT_QUOTES[item]:
                _quote(out, quote_id, root)
        if item == "DEBT_ALL":
            _listed(out, root)


def _listed(out: _Out, root: Path) -> None:
    out.add(LISTED_INTRO)
    current = ""
    for path, tokens in listed_sources().items():
        phase = _phase_of(path)
        if phase != current:
            out.add(f"### Listed debt of Phase {phase}")
            current = phase
        out.add(f"Listed from `{path}`:")
        name = path.rsplit("/", 1)[1].removesuffix(".md")
        _derived(out, f"DEBT-ALL-{name}", path, "present", TOKEN_SEPARATOR.join(tokens), root)


def _call_item(out: _Out, item: str, root: Path) -> None:
    out.add(f"#### {item}")
    _derived(out, f"ASK-{item}", GATE_PATH, "gate", f"ASK[{item}]", root)


def _questions(out: _Out, root: Path) -> None:
    out.add(HEADING_QUESTIONS)
    out.add(PAIR_RULE_DISCLOSURE)
    out.add(ASK_INTRO)
    for number, call in enumerate(g.ASK_CALLS, 1):
        out.add(f"### Call {number}")
        for item in call:
            _call_item(out, item, root)
        if number == 1:
            for conditional in g.CONDITIONAL_ITEMS:
                out.add(f"### Conditional call: {conditional}")
                out.add(CONDITIONAL_INTRO)
                _call_item(out, conditional, root)


def derived_table() -> dict[tuple[str, str], tuple[str, ...]]:
    """WR46-05: every (kind, locator) a derived block may carry, with the fnmatch patterns of the
    paths it may read. Built from the pinned constants above, never from a packet."""
    table: dict[tuple[str, str], tuple[str, ...]] = {
        ("regex", FLAG_LIST_PATTERN): (ENTRY_PATH,),
        ("regex", EXIT_NAME_PATTERN): (ENTRY_PATH,),
        ("regex", HEADING_LINE_PATTERN): tuple(rulings_glob(phase) for phase in PHASE_DIRS),
        ("py", _py("run_service_lifecycle", "STATES", count=False)): (LIFECYCLE_PATH,),
        ("glob", SCHEMA_GLOB): (SCHEMAS_DIR,),
        ("json", "known_failed_ids"): (SUITE_45_PATH,),
    }
    for module, path, names in (
        ("run_service_terminal", TERMINAL_PATH, _TERMINAL_CODES),
        ("run_service_entry", ENTRY_PATH, _ENTRY_CODES),
        ("run_service_request", REQUEST_PATH, _REQUEST_CODES),
    ):
        table.update({("py", _py(module, name, count=False)): (path,) for name in names})
    for phase, directory in PHASE_DIRS.items():
        table[("regex_ids", decision_id_pattern(phase))] = (f"{directory}/{phase}-CONTEXT.md",)
    for field in GATE_FIELDS:
        table.update({("gate", f"{field}[{item}]"): (GATE_PATH,) for item in g.ITEM_IDS})
    for path, tokens in listed_sources().items():
        table[("present", TOKEN_SEPARATOR.join(tokens))] = (path,)
    return table


# ---------------------------------------------------------------------------------------------
# 46-06 Task 3: the committed packet, written only by code and bound byte for byte
# ---------------------------------------------------------------------------------------------

SECTION_HEADINGS: Final[tuple[str, ...]] = (
    HEADING_SERVICE,
    HEADING_CRITERIA,
    HEADING_SHARD,
    HEADING_FORKS,
    HEADING_RULED,
    HEADING_DISCLOSURES,
    HEADING_HOW,
    *(item_heading(item) for item in g.ITEM_IDS),
    HEADING_QUESTIONS,
)


def packet_problems(text: str, expected: str) -> list[str]:
    """Empty when equal; else one entry naming the first differing line."""
    got_lines, want_lines = text.split("\n"), expected.split("\n")
    for number in range(1, max(len(got_lines), len(want_lines)) + 1):
        got = got_lines[number - 1] if number <= len(got_lines) else None
        want = want_lines[number - 1] if number <= len(want_lines) else None
        if got != want:
            return [f"line {number}: {got!r} != {want!r}"]
    return []


def write_packet() -> None:
    """Write 46-REVIEW-PACKET.md from the renderer, LF only; the only way the file is written.

    IN46R3-04, a stated limit: before K a cited directory's id is built from the index, so a new
    file under a cited directory is in the id only once it is staged. Stage first, then run this,
    then commit. The working tree is not read instead: this tree holds untracked files under
    `schemas`, a cited directory, that no commit holds, and they would make the id differ from
    HEAD's (T-1-11 forbids removing them)."""
    g.write_lf(g.PACKET_PATH, render_review_packet(repository_root=REPO_ROOT))
