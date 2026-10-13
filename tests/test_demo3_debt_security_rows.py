"""D39-08 (TD-02): two Phase 37 security statements gain an enforcing test each.

The Phase 37 security record, section "Unregistered Flags", names a `network-loopback` flag that has
no register row. `test_the_loopback_legs_address_only_loopback_hosts` registers it: every host the
fixture share legs address, in `test_demo3_fixture_run_seal.py` and
`test_demo3_fixture_run_launcher.py`, is `localhost` or `127.0.0.1`. A host is found in two forms: a
string constant that is the default of a parameter named `host` or the value of a keyword argument
named `host`, and the host segment of a string constant that begins with two backslashes (a share
path literal). Docstrings are not counted. The plan's behavior text named only the first form; the
second was added by an orchestrator decision on a plan defect (not a developer ruling), because one
share leg spells its host inside a path literal.

The row T-37-90 of that record cites a test that does not diff anything. It is superseded, not
edited, by `test_the_four_existing_sweep_modules_are_unchanged_since_phase_37`: the four existing
sweep modules are compared with their blobs at the Phase 37 baseline, with the blobs at HEAD, and
with the bytes on disk.

A host given where it cannot be read as a literal is reported rather than skipped (review fix
CR39-W6) in three forms only: a `host` keyword that is not a string constant, a `host` default of a
`def` or `lambda` that is not a string constant, and an f-string that begins with two literal
backslashes and takes its host from a replacement field.

What is read, in full (review fix CR39R2-W3): a literal `host=` keyword, a literal `host` default,
and a string literal of the form two backslashes, host, backslash. Every other way of giving a host
gives no site and no problem. Known examples, not a complete list: a host passed by position; a
share path joined with `+`; a path spelled with forward slashes; an f-string that begins with a
replacement field or takes its two backslashes from one; a bytes literal; pieces passed to a join
call; `**{"host": ...}`; a keyword with another name such as `hostname`; a dict key; an attribute
assignment; a host bound to a variable first; `functools.partial`. `HOST_FLOOR` catches an existing
literal leg that is retargeted through one of these, not a new leg.

Not shown: the loopback check reads literals in two test files and cannot see an operating-system
share access. The baseline check pins four files to one commit; a later milestone that edits one of
them re-baselines it deliberately.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_security_rows.py
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
BS: Final[str] = chr(92)
LOOPBACK_HOSTS: Final[frozenset[str]] = frozenset({"localhost", "127.0.0.1"})
LOOPBACK_FILES: Final[tuple[str, ...]] = (
    "tests/test_demo3_fixture_run_seal.py",
    "tests/test_demo3_fixture_run_launcher.py",
)
HOST_FLOOR: Final[int] = 6
PHASE_37_BASELINE: Final[str] = "787de8ac71f0fd1f268cd2bb9b7f277784a1d092"
SWEEP_MODULES: Final[tuple[str, ...]] = (
    "tests/test_aa4_suite_credential_sweep.py",
    "tests/test_aa4_suite_offline.py",
    "tests/test_aa4_run_record_sink.py",
    "tests/test_demo3_layer_hygiene.py",
)


# CR39R2-W3: a `lambda` has parameter defaults too, so its `host` default is read like a `def`'s.
_WITH_DEFAULTS: Final = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)
# A device path to a local drive (two backslashes, `?` or `.`, a drive letter): it has no host.
_LOCAL_DEVICE: Final = re.compile("^" + re.escape(BS + BS) + "[?.]" + re.escape(BS) + "[A-Za-z]:")


def _share_host(value: str) -> str | None:
    """The host segment of a share path literal, or None when the literal names no host."""
    prefix = BS + BS
    if not value.startswith(prefix):
        return None
    rest = value[2:]
    if rest.startswith(("?" + BS, "." + BS)):
        rest = rest[2:]
        if not rest.upper().startswith("UNC" + BS):
            return None
        rest = rest[4:]
    host = rest.split(BS)[0]
    return host or None


def host_sites(source_text: str) -> list[tuple[int, str]]:
    """Every `(line, host)` the source names, in the two forms of the module docstring."""
    tree = ast.parse(source_text)
    skipped: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            first = body[0] if body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                skipped.add(id(first.value))
    found: list[tuple[int, str]] = []
    claimed: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, _WITH_DEFAULTS):
            args = node.args
            positional = [*args.posonlyargs, *args.args]
            pairs = list(zip(positional[len(positional) - len(args.defaults) :], args.defaults))
            pairs += [(a, d) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None]
            for argument, default in pairs:
                if (
                    argument.arg == "host"
                    and isinstance(default, ast.Constant)
                    and isinstance(default.value, str)
                ):
                    found.append((default.lineno, default.value))
                    claimed.add(id(default))
        elif isinstance(node, ast.Call):
            for keyword in node.keywords:
                value = keyword.value
                if (
                    keyword.arg == "host"
                    and isinstance(value, ast.Constant)
                    and isinstance(value.value, str)
                ):
                    found.append((value.lineno, value.value))
                    claimed.add(id(value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if id(node) in skipped or id(node) in claimed:
                continue
            host = _share_host(node.value)
            if host is not None:
                found.append((node.lineno, host))
    return sorted(found)


def _is_text(node: ast.AST | None) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def unread_host_sites(source_text: str) -> list[tuple[int, str]]:
    """Every `(line, form)` where a host is given in a form `host_sites` cannot read (CR39-W6).

    Three forms: a keyword argument named `host` whose value is not a string constant, a
    default of a parameter named `host` that is not a string constant, and an f-string that
    begins with two backslashes and takes its host from a replacement field. A `lambda` default
    counts as a default. An f-string device path to a local drive is not a host. The forms that
    are not read at all are listed, as examples, in the module docstring.
    """
    found: list[tuple[int, str]] = []
    for node in ast.walk(ast.parse(source_text)):
        if isinstance(node, _WITH_DEFAULTS):
            args = node.args
            positional = [*args.posonlyargs, *args.args]
            pairs = list(zip(positional[len(positional) - len(args.defaults) :], args.defaults))
            pairs += [(a, d) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None]
            for argument, default in pairs:
                if argument.arg == "host" and not _is_text(default):
                    found.append((default.lineno, "default"))
        elif isinstance(node, ast.Call):
            for keyword in node.keywords:
                if keyword.arg == "host" and not _is_text(keyword.value):
                    found.append((keyword.value.lineno, "keyword"))
        elif isinstance(node, ast.JoinedStr):
            first = node.values[0] if node.values else None
            if _is_text(first) and first.value.startswith(BS + BS):
                if _LOCAL_DEVICE.match(first.value):
                    continue  # CR39R2-W3: the literal names a local drive, so no host follows
                host = _share_host(first.value)
                # The literal part must hold the whole host segment, closed by a backslash.
                if host is None or (BS + host + BS) not in first.value:
                    found.append((node.lineno, "f-string"))
    return sorted(found)


def host_literals(source_text: str) -> list[str]:
    """Every host the source names, as text."""
    return [host for _line, host in host_sites(source_text)]


def loopback_problems(named_sources: dict[str, str]) -> list[str]:
    """One message per host outside `LOOPBACK_HOSTS`."""
    problems: list[str] = []
    for name, text in sorted(named_sources.items()):
        for line, host in host_sites(text):
            if host not in LOOPBACK_HOSTS:
                problems.append(f"{name}:{line}: host {host!r} is not loopback")
        for line, form in unread_host_sites(text):
            problems.append(f"{name}:{line}: a host given as a non-literal {form} cannot be read")
    return problems


def sweep_module_problems(
    baseline: dict[str, bytes], head: dict[str, bytes], disk: dict[str, bytes]
) -> list[str]:
    """One message per sweep module whose HEAD or on-disk bytes differ from the baseline blob."""
    problems: list[str] = []
    for path in sorted(set(baseline) | set(head) | set(disk)):
        if path not in baseline or path not in head or path not in disk:
            problems.append(f"{path}: missing from one of the three inputs")
            continue
        if head[path] != baseline[path]:
            problems.append(f"{path}: the blob at HEAD differs from the baseline blob")
        no_cr = b"\r" not in baseline[path]
        if no_cr and disk[path].replace(b"\r\n", b"\n") != baseline[path]:
            problems.append(f"{path}: the bytes on disk differ from the baseline blob")
        # CR39-W7: a baseline that holds CR cannot be compared in LF form, so it is compared raw
        # rather than not at all.
        if not no_cr and disk[path] != baseline[path]:
            problems.append(f"{path}: the bytes on disk differ from the CR-bearing baseline blob")
    return problems


def test_the_loopback_legs_address_only_loopback_hosts() -> None:
    sources = {name: (REPO_ROOT / name).read_text(encoding="utf-8") for name in LOOPBACK_FILES}
    hosts = [host for text in sources.values() for host in host_literals(text)]
    assert len(hosts) >= HOST_FLOOR, hosts
    assert loopback_problems(sources) == []


def _planted(form: str) -> str:
    remote = "10." + "0.0." + "5"
    if form == "default":
        return f'def share(path, host="{remote}"):\n    return path\n'
    if form == "keyword":
        return f'value = share("p", host="{remote}")\n'
    literal = BS + BS + remote + BS + "c$" + BS + "x"
    return f"value = Path({literal!r})\n"


@pytest.mark.parametrize("form", ["default", "keyword", "share_literal"])
def test_a_planted_remote_host_is_refused(form: str) -> None:
    problems = loopback_problems({"planted.py": _planted(form)})
    assert len(problems) == 1, (form, problems)
    assert "is not loopback" in problems[0]
    local = 'def share(path, host="localhost"):\n    return path\nshare("p", host="127.0.0.1")\n'
    assert loopback_problems({"planted.py": local}) == []


def test_a_docstring_is_not_counted() -> None:
    docstring = '"""' + BS * 4 + "10.0.0.5" + BS * 2 + 'd"""\n'
    assert ast.parse(docstring).body
    assert host_literals(docstring) == []


def _head_commit() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)


def test_the_four_existing_sweep_modules_are_unchanged_since_phase_37() -> None:
    head_commit = _head_commit()
    assert reader.is_ancestor(PHASE_37_BASELINE, head_commit, repository_root=REPO_ROOT)
    baseline = {m: rb.blob_bytes_at(PHASE_37_BASELINE, m) for m in SWEEP_MODULES}
    head = {m: rb.blob_bytes_at(head_commit, m) for m in SWEEP_MODULES}
    disk = {m: (REPO_ROOT / m).read_bytes() for m in SWEEP_MODULES}
    assert all(baseline.values())
    problems = sweep_module_problems(baseline, head, disk)
    assert problems == [], f"{problems}; update PHASE_37_BASELINE deliberately, never to pass"


def test_a_changed_sweep_module_is_reported() -> None:
    same = {"a.py": b"one\ntwo\n"}
    assert sweep_module_problems(same, dict(same), dict(same)) == []
    changed = {"a.py": b"one\ntwp\n"}
    at_head = sweep_module_problems(same, changed, dict(same))
    assert len(at_head) == 1 and "HEAD" in at_head[0]
    on_disk = sweep_module_problems(same, dict(same), changed)
    assert len(on_disk) == 1 and "disk" in on_disk[0]
    crlf = {"a.py": b"one\r\ntwo\r\n"}
    assert sweep_module_problems(same, dict(same), crlf) == []


# ---------------------------------------------------------------------------------------------
# Review fixes (39-REVIEW.md, ids CR39-*). Every plant below is in-memory text or bytes.
# ---------------------------------------------------------------------------------------------

_REMOTE: Final[str] = "10." + "0.0." + "5"
NON_LITERAL_HOSTS: Final[dict[str, tuple[str, int, str]]] = {
    "keyword_name": (f'REMOTE = "{_REMOTE}"\nvalue = share("p", host=REMOTE)\n', 2, "keyword"),
    "keyword_call": ('value = share("p", host=pick())\n', 1, "keyword"),
    "default_name": (
        f'REMOTE = "{_REMOTE}"\ndef share(path, host=REMOTE):\n    return path\n',
        2,
        "default",
    ),
    "keyword_only_default": ("def share(path, *, host=REMOTE):\n    return path\n", 1, "default"),
    "f_string_share": ('h = "x"\nvalue = f"' + BS * 4 + "{h}" + BS * 2 + 'c$"\n', 2, "f-string"),
    "f_string_half_host": ('value = f"' + BS * 4 + "local{h}" + BS * 2 + 'c$"\n', 1, "f-string"),
    "f_string_unc_prefix": (
        'value = f"' + BS * 4 + "?" + BS * 2 + "UNC" + BS * 2 + "{h}" + BS * 2 + 'c$"\n',
        1,
        "f-string",
    ),
}


@pytest.mark.parametrize("form", sorted(NON_LITERAL_HOSTS))
def test_a_host_that_is_not_a_literal_is_reported(form: str) -> None:
    # CR39-W6: before, each of these gave no host site and no problem.
    text, line, kind = NON_LITERAL_HOSTS[form]
    assert ast.parse(text).body
    assert unread_host_sites(text) == [(line, kind)]
    expected = [f"planted.py:{line}: a host given as a non-literal {kind} cannot be read"]
    if form == "f_string_half_host":
        # The literal half of the host is also read, and is not a loopback name by itself.
        expected.insert(0, "planted.py:1: host 'local' is not loopback")
    assert loopback_problems({"planted.py": text}) == expected


def test_a_literal_host_is_still_read_and_the_real_legs_hold_no_unread_host() -> None:
    # CR39-W6: the new rule adds nothing for the forms the first rule reads.
    for form in ("default", "keyword", "share_literal"):
        assert unread_host_sites(_planted(form)) == [], form
    local = 'def share(path, host="localhost"):\n    return path\nshare("p", host="127.0.0.1")\n'
    assert unread_host_sites(local) == []
    closed = 'value = f"' + BS * 4 + "localhost" + BS * 2 + '{share}"\n'
    assert unread_host_sites(closed) == []
    assert host_literals(closed) == ["localhost"]
    remote = 'value = f"' + BS * 4 + _REMOTE + BS * 2 + '{share}"\n'
    assert loopback_problems({"planted.py": remote}) == [
        f"planted.py:1: host {_REMOTE!r} is not loopback"
    ]
    for name in LOOPBACK_FILES:
        assert unread_host_sites((REPO_ROOT / name).read_text(encoding="utf-8")) == [], name


def test_a_cr_bearing_baseline_is_compared_with_the_disk_by_raw_bytes() -> None:
    # CR39-W7: the reviewer's input. Before, a baseline holding CR skipped the disk comparison.
    base = {"a.py": b"one\r\ntwo\n"}
    message = "a.py: the bytes on disk differ from the CR-bearing baseline blob"
    assert sweep_module_problems(base, dict(base), {"a.py": b"weakened\n"}) == [message]
    assert sweep_module_problems(base, dict(base), dict(base)) == []
    # No form of the disk bytes other than the baseline's own bytes passes.
    for disk in (b"one\ntwo\n", b"one\r\ntwo\r\n", b"one\r\ntwp\n", b""):
        assert sweep_module_problems(base, dict(base), {"a.py": disk}) == [message], disk
    # An LF-only baseline keeps the checkout-independent comparison it had.
    lf = {"a.py": b"one\ntwo\n"}
    assert sweep_module_problems(lf, dict(lf), {"a.py": b"one\r\ntwo\r\n"}) == []
    assert sweep_module_problems(lf, dict(lf), {"a.py": b"weakened\n"}) == [
        "a.py: the bytes on disk differ from the baseline blob"
    ]
    # The four real baselines hold no CR, so the real comparison is the LF-form one.
    for module in SWEEP_MODULES:
        assert b"\r" not in rb.blob_bytes_at(PHASE_37_BASELINE, module), module


def test_a_lambda_host_default_is_read_like_a_def_default() -> None:
    # CR39R2-W3: before, a literal remote host as a `lambda` default gave no site and no problem.
    remote = f'share = lambda path, host="{_REMOTE}": path\n'
    assert host_sites(remote) == [(1, _REMOTE)]
    assert loopback_problems({"planted.py": remote}) == [
        f"planted.py:1: host {_REMOTE!r} is not loopback"
    ]
    keyword_only = f'share = lambda path, *, host="{_REMOTE}": path\n'
    assert loopback_problems({"planted.py": keyword_only}) == [
        f"planted.py:1: host {_REMOTE!r} is not loopback"
    ]
    local = 'share = lambda path, host="localhost": path\n'
    assert host_sites(local) == [(1, "localhost")]
    assert loopback_problems({"planted.py": local}) == []
    named = "share = lambda path, host=REMOTE: path\n"
    assert loopback_problems({"planted.py": named}) == [
        "planted.py:1: a host given as a non-literal default cannot be read"
    ]


def test_a_local_device_path_f_string_is_not_reported_as_an_unread_host() -> None:
    # CR39R2-W3: the false positive. A device path to a drive letter has no host segment.
    for mark in ("?", "."):
        device = 'value = f"' + BS * 4 + mark + BS * 2 + "C:" + BS * 2 + '{name}"\n'
        assert ast.parse(device).body
        assert unread_host_sites(device) == [], mark
        assert loopback_problems({"planted.py": device}) == [], mark
    # The same prefix without a literal drive letter can still take a host from the field.
    message = "planted.py:1: a host given as a non-literal f-string cannot be read"
    open_device = 'value = f"' + BS * 4 + "?" + BS * 2 + '{rest}"\n'
    assert loopback_problems({"planted.py": open_device}) == [message]
    unc = 'value = f"' + BS * 4 + "?" + BS * 2 + "UNC" + BS * 2 + "{h}" + BS * 2 + 'c$"\n'
    assert loopback_problems({"planted.py": unc}) == [message]
    drive_like_host = 'value = f"' + BS * 4 + "C:{h}" + BS * 2 + 'x"\n'
    assert loopback_problems({"planted.py": drive_like_host})[-1] == message
