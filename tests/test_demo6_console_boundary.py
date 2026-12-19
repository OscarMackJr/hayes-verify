"""Phase 88 plan 04: the console core's fixture-only boundary.

* RCBND-01 (static): the demo6 modules' closure reaches no network top and no dynamic import or
  exec; their direct first-party imports name nothing denied; their closure is pinned exactly.
* RCBND-01 (runtime): a full console journey that seals a real fixture run opens no connection,
  resolves no name, fetches no URL and starts no process, by recording stubs.
* RCBND-03 (D88-04, D88-09): a spent id is refused before `main`; the run receives no retained set
  and no consumption; the core names no forbidden reach; every repository RSA id is refused.
* RCBND-04: the demo6 module set is exactly the two pinned modules.
* CR88-IN-01 (D89-01): no environment reads, by AST sweep.
* RCBND-04 (Phase 89, OQ-9): demo6_console_pages joins the module set; its only extra top is html
  (R89-P1).
* Phase 90 (OQ-9): demo6_console_views joins the module set; it adds no top.

Agent picks (Q8), not rulings: the full denylist (the `aa4_` prefix and the retained-set module)
applies to direct imports only; the whole closure admits `aa4_run_record_sink` and the retained-set
module, which the run service itself brings in, and the test asserts both are present so the
narrowing is visible. The adapter's extra tops are pinned to exactly {html, http, urllib}
(R89-P1, departing from R88-C1's two-top wording).

The analysers are imported, never copied. Planted source files sit under `tmp_path`; every
workspace sits under `tempfile.TemporaryDirectory()`, outside the repository. Every recorder is
installed before any planted call. No run carrying a spent id executes: `entry.main` is replaced
by a recording stub before any such start.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_boundary.py
"""

from __future__ import annotations

import ast
import json
import re
import socket
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from typing import Final

import pytest
from test_aa4_launcher_purity import _spec_path, _targets, import_closure
from test_demo2_layer_confinement import FORBIDDEN_TOPS, network_reach_problems
from test_demo5_purity import closure_pin_problems, first_party_closure, measured_closure
from test_demo6_console_server import bound, drive, parse_response, request_bytes
from test_run_service_authorization import AUTHORIZATION_ID, TARGET, TARGET_COMMIT

from hayes_verify import demo5_read_model, demo5_report
from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SRC: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
FIRST_PARTY: Final[str] = "hayes_verify"
CORE_MODULES: Final[tuple[str, ...]] = (
    "demo6_console",
    "demo6_console_records",
    "demo6_console_pages",
    "demo6_console_views",
)
ADAPTER_MODULES: Final[tuple[str, ...]] = ("demo6_console_server",)
EXPECTED_MODULES: Final[tuple[str, ...]] = CORE_MODULES + ADAPTER_MODULES

APPROVER: Final[str] = "Ada Lovelace"
CREATED_AT: Final[str] = "2026-12-16T10:15:00Z"

# Pre-registered in 88-04-PLAN.md section Pre-registered figures. Never edited to fit a
# measurement; a difference is a STOP.
_RUN_SERVICE_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify",
        "hayes_verify.aa4_run_record_sink",
        "hayes_verify.demo1a_assessment_package_writer",
        "hayes_verify.demo1a_contracts",
        "hayes_verify.demo2_evidence_acquisition",
        "hayes_verify.demo2_supplied_artifact_seam",
        "hayes_verify.demo3_comparison_kinds",
        "hayes_verify.demo3_control_collectors",
        "hayes_verify.demo3_control_evaluators",
        "hayes_verify.demo3_fixture_run",
        "hayes_verify.run_service_chain",
        "hayes_verify.run_service_entry",
        "hayes_verify.run_service_lifecycle",
        "hayes_verify.run_service_recovery",
        "hayes_verify.run_service_request",
        "hayes_verify.run_service_retained",
        "hayes_verify.run_service_store",
        "hayes_verify.run_service_terminal",
    }
)
# Developer ruling R90-P1 (Phase 90): the core's approver check imports unicodedata; the four
# pins below gain it and ADAPTER_EXTRA_TOPS is unchanged.
CLOSURE_PINS: Final[dict[str, dict[str, frozenset[str]]]] = {
    "demo6_console": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "contextlib",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "io",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "secrets",
                "sys",
                "tempfile",
                "threading",
                "typing",
                "unicodedata",
            }
        ),
        # Phase 90 plan 05: the inspection reads import the demo5 modules (no new top).
        "first_party": _RUN_SERVICE_FIRST_PARTY
        | frozenset(
            {
                "hayes_verify.demo5_citations",
                "hayes_verify.demo5_labels",
                "hayes_verify.demo5_read_model",
                "hayes_verify.demo5_report",
                "hayes_verify.demo5_semantics",
                "hayes_verify.demo6_console",
                "hayes_verify.demo6_console_records",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
    "demo6_console_records": {
        "tops": frozenset(
            {
                "__future__",
                "datetime",
                "hashlib",
                "hayes_verify",
                "json",
                "re",
                "typing",
                "unicodedata",
            }
        ),
        "first_party": frozenset(
            {
                "hayes_verify",
                "hayes_verify.demo6_console_records",
                "hayes_verify.run_service_request",
            }
        ),
        "dynamic": frozenset(),
    },
    "demo6_console_pages": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "html",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "tempfile",
                "typing",
                "unicodedata",
            }
        ),
        "first_party": frozenset(
            {
                "hayes_verify",
                "hayes_verify.aa4_run_record_sink",
                "hayes_verify.demo1a_assessment_package_writer",
                "hayes_verify.demo1a_contracts",
                "hayes_verify.demo2_evidence_acquisition",
                "hayes_verify.demo2_supplied_artifact_seam",
                "hayes_verify.demo3_comparison_kinds",
                "hayes_verify.demo3_control_collectors",
                "hayes_verify.demo3_control_evaluators",
                "hayes_verify.demo3_fixture_run",
                "hayes_verify.demo5_labels",
                "hayes_verify.demo6_console_pages",
                "hayes_verify.demo6_console_records",
                "hayes_verify.run_service_chain",
                "hayes_verify.run_service_lifecycle",
                "hayes_verify.run_service_request",
                "hayes_verify.run_service_retained",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
    "demo6_console_views": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "html",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "tempfile",
                "typing",
                "unicodedata",
            }
        ),
        "first_party": frozenset(
            {
                "hayes_verify",
                "hayes_verify.aa4_run_record_sink",
                "hayes_verify.demo1a_assessment_package_writer",
                "hayes_verify.demo1a_contracts",
                "hayes_verify.demo2_evidence_acquisition",
                "hayes_verify.demo2_supplied_artifact_seam",
                "hayes_verify.demo3_comparison_kinds",
                "hayes_verify.demo3_control_collectors",
                "hayes_verify.demo3_control_evaluators",
                "hayes_verify.demo3_fixture_run",
                "hayes_verify.demo5_citations",
                "hayes_verify.demo5_labels",
                "hayes_verify.demo5_read_model",
                "hayes_verify.demo5_report",
                "hayes_verify.demo5_semantics",
                "hayes_verify.demo6_console_pages",
                "hayes_verify.demo6_console_records",
                "hayes_verify.demo6_console_views",
                "hayes_verify.run_service_chain",
                "hayes_verify.run_service_lifecycle",
                "hayes_verify.run_service_request",
                "hayes_verify.run_service_retained",
                "hayes_verify.run_service_store",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
    "demo6_console_server": {
        "tops": frozenset(
            {
                "__future__",
                "collections",
                "contextlib",
                "datetime",
                "errno",
                "hashlib",
                "hayes_verify",
                "html",
                "http",
                "io",
                "json",
                "jsonschema",
                "os",
                "pathlib",
                "re",
                "referencing",
                "secrets",
                "sys",
                "tempfile",
                "threading",
                "typing",
                "unicodedata",
                "urllib",
            }
        ),
        "first_party": _RUN_SERVICE_FIRST_PARTY
        | frozenset(
            {
                "hayes_verify.demo5_citations",
                "hayes_verify.demo5_labels",
                "hayes_verify.demo5_read_model",
                "hayes_verify.demo5_report",
                "hayes_verify.demo5_semantics",
                "hayes_verify.demo6_console",
                "hayes_verify.demo6_console_pages",
                "hayes_verify.demo6_console_records",
                "hayes_verify.demo6_console_server",
                # Phase 90 plan 08: the adapter renders the inspection views
                "hayes_verify.demo6_console_views",
            }
        ),
        "dynamic": frozenset({"hayes_verify.aa4_run_record_sink:open"}),
    },
}

# Developer ruling R89-P1: the adapter's extra closure tops (its tops minus demo6_console's) are
# exactly html, http and urllib. This departs from R88-C1/D89-03's two-top wording
# {"http", "urllib"}; R88-C1 and D89-03 are otherwise unchanged.
ADAPTER_EXTRA_TOPS: Final[frozenset[str]] = frozenset({"html", "http", "urllib"})

# RCBND-01's denylist, as short module names. Built from fragments where a sweep would read the
# whole name; never a demo1b module's full name.
DIRECT_DENIED_EXACT: Final[frozenset[str]] = frozenset(
    {
        "run_service_" + "retained",
        "riskmvp_" + "fetch",
        "fixture_package_launcher",
        "provenance",
        "cli",
        "demo1a_run_entrypoint",
    }
)
# Agent pick (Q8), Disclosure 2: the run service brings the retained-set module in.
CLOSURE_DENIED_EXACT: Final[frozenset[str]] = DIRECT_DENIED_EXACT - {"run_service_" + "retained"}
DENIED_PREFIXES: Final[tuple[str, ...]] = ("demo1b" + "_", "aa4_")
DENIED_SUFFIXES: Final[tuple[str, ...]] = ("_git_reader",)
# Agent pick (Q8), Disclosure 2: the run service brings the record sink in.
CLOSURE_ALLOWLIST: Final[frozenset[str]] = frozenset({"aa4_run_record_sink"})

JOURNEY_TARGETS: Final[tuple[str, ...]] = (
    "socket.socket.connect",
    "socket.create_connection",
    "socket.getaddrinfo",
    "urllib.request.urlopen",
    "subprocess.Popen",
)
FORBIDDEN_REACH_NEEDLES: Final[tuple[str, ...]] = (
    "retained",
    "consumption",
    "publish_v67",
    "install_network_block",
    "consumed",
)
# Developer ruling R90-P2 (Phase 90): exactly the read-only ledger call read_consumption is exempt
# from the consumption needle; test_the_only_consumption_reach_is_the_read_only_ledger_call pins it.
# Developer ruling R92-S3 (Phase 92, "Fix with exemptions (Recommended)", CR90-IN-01) adds six
# exact pairs for the case-insensitive match and the consumed needle. This widens the set R90-P2
# ruled to be exactly read_consumption: read_consumed_ids is the D88-09 spent-id ledger read in
# demo6_console; the five constants are coded-refusal names in demo6_console_views.
# test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs pins the seven pairs.
FORBIDDEN_REACH_EXEMPT: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("consumption", "read_consumption"),
        ("retained", "ORIGIN_RETAINED_WITHOUT_DIGEST"),
        ("retained", "ORIGIN_RETAINED_NOT_BOUND"),
        ("retained", "ORIGIN_RETAINED_DISAGREES"),
        ("consumption", "LABEL_CONSUMPTION_TARGET_DIFFERS"),
        ("retained", "REPORT_RETAINED_DIGEST_DIFFERS"),
        ("consumed", "read_consumed_ids"),
    }
)
# CR90-IN-07 (D92-06): the positional count of each inspection call the console makes.
INSPECTION_POSITIONALS: Final[dict[str, int]] = {
    "build_results": 0,
    "render_report": 0,
    "claim_mismatches": 1,
}
# CR88-IN-01 (D89-01), agent pick (Q8): the environment identifiers, built from fragments so no
# sweep reads them whole.
ENVIRONMENT_NAMES: Final[frozenset[str]] = frozenset(
    {
        "env" + "iron",
        "env" + "ironb",
        "get" + "env",
        "get" + "envb",
        "put" + "env",
        "unset" + "env",
    }
)
RSA_ID: Final[str] = "RSA-[A-Z0-9][A-Z0-9-]{2,62}"
SCANNED_DIRECTORIES: Final[tuple[str, ...]] = ("src", "docs", "schemas", "scripts")


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _is_first_party(name: str) -> bool:
    return name == FIRST_PARTY or name.startswith(FIRST_PARTY + ".")


def _short(names) -> frozenset[str]:
    """Module names without the `hayes_verify.` prefix; the package itself is dropped."""
    prefix = FIRST_PARTY + "."
    return frozenset(name[len(prefix) :] for name in names if name.startswith(prefix))


def direct_first_party(stem: str) -> frozenset[str]:
    """The first-party modules a demo6 module imports directly, as short names."""
    module_name = f"{FIRST_PARTY}.{stem}"
    path = SRC / f"{stem}.py"
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for target in _targets(node, module_name):
                if _is_first_party(target) and _spec_path(target) is not None:
                    found.add(target)
    return _short(found)


def _deny_exact(names, exact, allow) -> list[str]:
    return [f"denied exact: {name}" for name in sorted(names) if name in exact - allow]


def _deny_prefix(names, exact, allow) -> list[str]:
    return [
        f"denied prefix: {name}"
        for name in sorted(names)
        if name.startswith(DENIED_PREFIXES) and name not in allow
    ]


def _deny_suffix(names, exact, allow) -> list[str]:
    return [
        f"denied suffix: {name}"
        for name in sorted(names)
        if name.endswith(DENIED_SUFFIXES) and name not in allow
    ]


DENY_RULES: Final[tuple[tuple[str, object], ...]] = (
    ("exact", _deny_exact),
    ("prefix", _deny_prefix),
    ("suffix", _deny_suffix),
)


def denylist_problems(names, *, exact, allow, rules=DENY_RULES) -> list[str]:
    problems: list[str] = []
    for _rule_id, rule in rules:
        problems.extend(rule(names, exact, allow))
    return problems


def _recorder(calls: dict[str, list], target: str):
    def record(*arguments, **keywords):
        calls[target].append((arguments, keywords))

    return record


def _install_recorders(monkeypatch) -> dict[str, list]:
    """A recording stub on each journey target; installed before anything that could reach it."""
    calls: dict[str, list] = {target: [] for target in JOURNEY_TARGETS}
    monkeypatch.setattr(socket.socket, "connect", _recorder(calls, "socket.socket.connect"))
    monkeypatch.setattr(socket, "create_connection", _recorder(calls, "socket.create_connection"))
    monkeypatch.setattr(socket, "getaddrinfo", _recorder(calls, "socket.getaddrinfo"))
    monkeypatch.setattr(urllib.request, "urlopen", _recorder(calls, "urllib.request.urlopen"))
    monkeypatch.setattr(subprocess, "Popen", _recorder(calls, "subprocess.Popen"))
    return calls


def _assert_no_reach(calls: dict[str, list], targets=JOURNEY_TARGETS) -> None:
    for target in targets:
        assert calls[target] == [], target


def _flagged_names(tree: ast.AST):
    """Every identifier and string constant of a source, with its line."""
    for node in ast.walk(tree):
        line = getattr(node, "lineno", 0)
        if isinstance(node, ast.Name):
            yield line, node.id
        elif isinstance(node, ast.Attribute):
            yield line, node.attr
        elif isinstance(node, ast.arg) or (isinstance(node, ast.keyword) and node.arg):
            yield line, node.arg
        elif isinstance(node, ast.alias):
            yield line, node.name
            if node.asname is not None:
                yield line, node.asname
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            yield line, node.name
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            yield line, node.value


def forbidden_reach_problems(
    source: str, name: str, needles=FORBIDDEN_REACH_NEEDLES, *, exempt=FORBIDDEN_REACH_EXEMPT
) -> list[str]:
    """One problem per needle per name, attribute, keyword, argument, alias, definition or string
    constant that contains it, in any case (CR90-IN-01, R92-S3). Each problem starts with its
    needle. A hit is skipped only when
    the pair (needle, whole flagged text) is in `exempt`: exact equality, never a substring."""
    tree = ast.parse(source)
    return [
        f"{needle} {name} line {line}"
        for line, text in _flagged_names(tree)
        for needle in needles
        if needle in text.lower() and (needle, text) not in exempt
    ]


def environment_reads(source: str, name: str, names=ENVIRONMENT_NAMES) -> list[str]:
    """One problem per name, attribute or import alias exactly equal to an environment
    identifier; string constants and substrings never match."""
    found: list[str] = []
    for node in ast.walk(ast.parse(source)):
        line = getattr(node, "lineno", 0)
        if isinstance(node, ast.Name):
            identifiers = [node.id]
        elif isinstance(node, ast.Attribute):
            identifiers = [node.attr]
        elif isinstance(node, ast.alias):
            identifiers = [node.name] if node.asname is None else [node.name, node.asname]
        else:
            continue
        found.extend(f"{ident} {name} line {line}" for ident in identifiers if ident in names)
    return found


def _needle_problems(problems: list[str], needle: str) -> list[str]:
    return [problem for problem in problems if problem.startswith(needle + " ")]


def _workspace(base: str) -> console.Workspace:
    """A new console workspace under the outside temporary directory `base`."""
    result = console.open_workspace(str(Path(base) / "ws"))
    assert result.code == records.CONSOLE_OK
    return result.value


def _approved(ws: console.Workspace, corpus: str = "clean") -> dict:
    """A created and approved review; its record is returned."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus=corpus
    )
    assert created.code == records.CONSOLE_OK
    review = created.value
    approved = console.approve_review(ws, review["review_id"], approver=APPROVER)
    assert approved.code == records.CONSOLE_OK
    return review


class _StubMain:
    """A recording stand-in for `entry.main`: it records the argv, writes one canned envelope
    line and returns 0. It executes nothing."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        print(json.dumps({key: None for key in entry.ENVELOPE_KEYS}))
        return 0


def _spy_run(real_run, calls: list[dict]):
    """A call-through spy for `entry.run` that records the keyword arguments."""

    def spy(request, authorization, **keywords):
        calls.append(keywords)
        return real_run(request, authorization, **keywords)

    return spy


def _sealed(result: records.ConsoleResult) -> bool:
    return (
        result.code == records.CONSOLE_RUN_ANSWERED
        and result.value["exit_code"] == 0
        and result.value["envelope"]["terminal_state"] == lifecycle.SEALED
    )


def _plant_review(ws: console.Workspace, review_id: str, authorization_id: str) -> None:
    """A review record carrying `authorization_id`, written as the console would write it."""
    review = records.build_review(
        review_id=review_id,
        authorization_id=authorization_id,
        target_repository=TARGET,
        commit_sha=TARGET_COMMIT,
        corpus="clean",
        created_at=CREATED_AT,
    )
    directory = ws.reviews / review_id
    directory.mkdir()
    (directory / console.REVIEW_FILE_NAME).write_bytes(records.record_bytes(review))


def _flag_values(argv: list[str]) -> dict[str, str]:
    return dict(zip(argv[0::2], argv[1::2], strict=True))


def adapter_extra_tops_problems(stem: str, tops: frozenset[str]) -> list[str]:
    """One problem per top added to or missing from ADAPTER_EXTRA_TOPS in the adapter's tops
    minus the core's pinned tops (R89-P1)."""
    extra = tops - CLOSURE_PINS["demo6_console"]["tops"]
    return [f"{stem}: extra top added {top}" for top in sorted(extra - ADAPTER_EXTRA_TOPS)] + [
        f"{stem}: extra top missing {top}" for top in sorted(ADAPTER_EXTRA_TOPS - extra)
    ]


def _red(capsys, label: str) -> None:
    """Print the leg's RED line on a line of its own, never after pytest's progress dots."""
    with capsys.disabled():
        print(f"\nRED {label} AssertionError")


# ---------------------------------------------------------------------------------------------
# RCBND-01: the static closure
# ---------------------------------------------------------------------------------------------


def test_console_core_closure_reaches_no_network() -> None:
    sources = [(SRC / f"{stem}.py", f"{FIRST_PARTY}.{stem}") for stem in CORE_MODULES]
    assert network_reach_problems(sources) == []
    for stem in CORE_MODULES:
        direct = direct_first_party(stem)
        assert direct, stem
        assert denylist_problems(direct, exact=DIRECT_DENIED_EXACT, allow=frozenset()) == [], stem
        closure = _short(first_party_closure(SRC / f"{stem}.py", f"{FIRST_PARTY}.{stem}"))
        assert (
            denylist_problems(closure, exact=CLOSURE_DENIED_EXACT, allow=CLOSURE_ALLOWLIST) == []
        ), stem
        assert not (measured_closure(stem)["tops"] & FORBIDDEN_TOPS), stem
    core_closure = _short(
        first_party_closure(SRC / "demo6_console.py", f"{FIRST_PARTY}.demo6_console")
    )
    # Disclosure 2 made visible: both narrowed names are really in the core's closure.
    assert {"aa4_run_record_sink", "run_service_" + "retained"} <= core_closure


def test_console_adapter_closure_is_confined() -> None:
    for stem in ADAPTER_MODULES:
        direct = direct_first_party(stem)
        assert direct, stem
        assert denylist_problems(direct, exact=DIRECT_DENIED_EXACT, allow=frozenset()) == [], stem
        closure = _short(first_party_closure(SRC / f"{stem}.py", f"{FIRST_PARTY}.{stem}"))
        assert (
            denylist_problems(closure, exact=CLOSURE_DENIED_EXACT, allow=CLOSURE_ALLOWLIST) == []
        ), stem
        tops = measured_closure(stem)["tops"]
        assert adapter_extra_tops_problems(stem, tops) == [], stem
        assert tops & FORBIDDEN_TOPS == {"http", "urllib"}, stem


def test_console_adapter_extra_tops_pin_is_load_bearing(capsys) -> None:
    stem = "demo6_console_server"
    tops = measured_closure(stem)["tops"]
    assert adapter_extra_tops_problems(stem, tops) == []
    plants = (
        ("adapter_tops_added", tops | {"sock" + "et"}),
        ("adapter_tops_missing", tops - {"html"}),
        ("adapter_tops_hmac", tops | {"hm" + "ac"}),
    )
    for label, planted in plants:
        problems = adapter_extra_tops_problems(stem, frozenset(planted))
        with pytest.raises(AssertionError):
            assert problems == []
        _red(capsys, label)


def test_console_core_closure_matches_its_pin() -> None:
    for stem in EXPECTED_MODULES:
        assert closure_pin_problems(stem, measured_closure(stem), CLOSURE_PINS) == []


def test_console_core_closure_is_load_bearing(tmp_path: Path, capsys) -> None:
    imp = "im" + "port "

    def plant(text: str, name: str) -> list[str]:
        path = tmp_path / f"{name}.py"
        path.write_bytes(text.encode("utf-8"))
        return network_reach_problems([(path, f"planted.{name}")])

    assert plant("from __future__ " + imp + "annotations\n", "clean_module") == []
    network_plants = (
        ("closure_network_top", imp + "sock" + "et\n", "planted_top"),
        ("closure_dynamic_call", "ex" + 'ec("x")\n', "planted_dynamic"),
    )
    for label, text, name in network_plants:
        problems = plant(text, name)
        with pytest.raises(AssertionError):
            assert problems == []
        _red(capsys, label)

    stem = "demo6_console"
    original = measured_closure(stem)
    assert closure_pin_problems(stem, original, CLOSURE_PINS) == []

    def changed(kind: str, add: str | None = None, remove: str | None = None) -> dict:
        result = dict(original)
        items = set(result[kind])
        if add is not None:
            items.add(add)
        if remove is not None:
            items.discard(remove)
        result[kind] = frozenset(items)
        assert result != original, (kind, add, remove)
        return result

    pin_plants = (
        ("closure_pin_tops_added", changed("tops", add="sock" + "et")),
        (
            "closure_pin_first_party_missing",
            changed("first_party", remove="hayes_verify.run_service_store"),
        ),
        ("closure_pin_dynamic_added", changed("dynamic", add="x:" + "op" + "en")),
    )
    for label, measured in pin_plants:
        problems = closure_pin_problems(stem, measured, CLOSURE_PINS)
        with pytest.raises(AssertionError):
            assert problems == []
        _red(capsys, label)

    unpinned = closure_pin_problems("demo6_unpinned", original, CLOSURE_PINS)
    assert unpinned == ["demo6_unpinned: no closure pin"]
    with pytest.raises(AssertionError):
        assert unpinned == []
    _red(capsys, "closure_pin_unpinned")


def test_console_denylist_is_load_bearing(capsys) -> None:
    plants = {
        "exact": ("riskmvp_" + "fetch",),
        "prefix": ("demo1b" + "_live", "aa4_live_runtime"),
        "suffix": ("demo0_git_reader",),
    }
    for names in plants.values():
        for name in names:
            assert denylist_problems({name}, exact=DIRECT_DENIED_EXACT, allow=frozenset()), name

    sink = {"aa4_run_record_sink"}
    assert denylist_problems(sink, exact=CLOSURE_DENIED_EXACT, allow=CLOSURE_ALLOWLIST) == []
    assert denylist_problems(sink, exact=CLOSURE_DENIED_EXACT, allow=frozenset())
    retained = {"run_service_" + "retained"}
    assert denylist_problems(retained, exact=DIRECT_DENIED_EXACT, allow=frozenset())
    assert denylist_problems(retained, exact=CLOSURE_DENIED_EXACT, allow=frozenset()) == []

    assert [rule_id for rule_id, _rule in DENY_RULES] == list(plants)
    for rule_id, names in plants.items():
        without = tuple(pair for pair in DENY_RULES if pair[0] != rule_id)
        assert len(without) == len(DENY_RULES) - 1
        for name in names:
            problems = denylist_problems(
                {name}, exact=DIRECT_DENIED_EXACT, allow=frozenset(), rules=without
            )
            with pytest.raises(AssertionError):
                assert problems, name
        _red(capsys, f"deny_{rule_id}")
        for name in names:
            assert denylist_problems({name}, exact=DIRECT_DENIED_EXACT, allow=frozenset())


# ---------------------------------------------------------------------------------------------
# RCBND-01: the runtime journey
# ---------------------------------------------------------------------------------------------


def test_console_journey_opens_no_connection_and_starts_no_process(monkeypatch) -> None:
    calls = _install_recorders(monkeypatch)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        started = console.start_run(ws, review["review_id"])
        assert _sealed(started)
        listed = console.list_runs(ws)
        assert listed.code == records.CONSOLE_OK
        assert len(listed.value) == 1
        assert listed.value[0]["run_id"] == started.value["envelope"]["run_id"]
    _assert_no_reach(calls)


def _location(headers: list[tuple[str, str]]) -> str:
    values = [value for name, value in headers if name.lower() == "location"]
    assert len(values) == 1
    return values[0]


def test_console_journey_through_the_handler_opens_no_connection_and_starts_no_process(
    monkeypatch,
) -> None:
    """Phase 89 plan 05 (D89-06, RCBND-01): create, plan, approve and a real fixture start, all
    through the socketless handler, under the recorders; `entry.main` is not stubbed."""
    calls = _install_recorders(monkeypatch)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        created = urllib.parse.urlencode(
            {"target_repository": TARGET, "commit_sha": TARGET_COMMIT, "corpus": "clean"}
        ).encode("ascii")
        status, headers, _body = parse_response(
            drive(handler, request_bytes("POST", "/reviews", body=created))
        )
        assert status == 303
        target = _location(headers)
        for path in (target, target + "/plan", target + "/authorize"):
            status, _headers, _body = parse_response(drive(handler, request_bytes("GET", path)))
            assert status == 200, path
        approver = urllib.parse.urlencode({"approver": APPROVER}).encode("ascii")
        status, _headers, _body = parse_response(
            drive(handler, request_bytes("POST", target + "/approve", body=approver))
        )
        assert status == 303
        status, _headers, _body = parse_response(
            drive(handler, request_bytes("POST", target + "/start"))
        )
        assert status == 303
        status, _headers, body = parse_response(
            drive(handler, request_bytes("GET", target + "/result"))
        )
        assert status == 200
        text = body.decode("utf-8")
        assert records.CONSOLE_RUN_ANSWERED in text
        assert ">0<" in text
        listed = console.list_runs(ws)
        assert listed.code == records.CONSOLE_OK
        assert len(listed.value) == 1
    _assert_no_reach(calls)


def test_console_journey_recorders_are_load_bearing(monkeypatch, capsys) -> None:
    calls = _install_recorders(monkeypatch)
    _assert_no_reach(calls)
    planted = (
        ("socket.socket.connect", "recorder_socket_connect"),
        ("socket.create_connection", "recorder_create_connection"),
        ("socket.getaddrinfo", "recorder_getaddrinfo"),
        ("urllib.request.urlopen", "recorder_urlopen"),
        ("subprocess.Popen", "recorder_popen"),
    )
    assert tuple(target for target, _label in planted) == JOURNEY_TARGETS
    for target, label in planted:
        if target == "socket.socket.connect":
            socket.socket.connect(None, ("192.0.2.1", 9))
        elif target == "socket.create_connection":
            socket.create_connection(("192.0.2.1", 9))
        elif target == "socket.getaddrinfo":
            socket.getaddrinfo("example.invalid", 9)
        elif target == "urllib.request.urlopen":
            urllib.request.urlopen("http://192.0.2.1/")
        else:
            subprocess.Popen(["never-run"])
        assert len(calls[target]) == 1, target
        with pytest.raises(AssertionError):
            _assert_no_reach(calls)
        _red(capsys, label)
        _assert_no_reach(calls, targets=tuple(t for t in JOURNEY_TARGETS if t != target))
        calls[target].clear()
        _assert_no_reach(calls)


# ---------------------------------------------------------------------------------------------
# RCBND-03 / D88-04: no retained set and no consumption reach the run
# ---------------------------------------------------------------------------------------------


def test_console_journey_passes_no_retained_set_and_no_consumption(monkeypatch) -> None:
    run_calls: list[dict] = []
    monkeypatch.setattr(entry, "run", _spy_run(entry.run, run_calls))
    reached: dict[str, list] = {"build_results": [], "render_report": [], "publish": []}
    monkeypatch.setattr(demo5_read_model, "build_results", _recorder(reached, "build_results"))
    monkeypatch.setattr(demo5_report, "render_report", _recorder(reached, "render_report"))
    monkeypatch.setattr(store, "publish_v67_consumption_record", _recorder(reached, "publish"))
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        assert _sealed(console.start_run(ws, review["review_id"]))
        assert len(run_calls) == 1
        keywords = run_calls[0]
        for forbidden in ("retained_set_directory", "retained_set", "consumption"):
            assert forbidden not in keywords, forbidden
        assert Path(keywords["repository_root"]) == ws.sandbox
        assert reached == {"build_results": [], "render_report": [], "publish": []}
        assert store.v67_consumption_record_exists(repository_root=ws.sandbox) is False


def _passing_recorder(calls: dict[str, list], target: str, real):
    """Record `(arguments, keywords)` of each call, then call the real function."""

    def record(*arguments, **keywords):
        calls[target].append((arguments, keywords))
        return real(*arguments, **keywords)

    return record


def test_console_inspection_passes_no_retained_set_and_no_consumption(monkeypatch) -> None:
    """Phase 90 plan 05 (RCBND-03): the inspection reads pass no replay set and no ledger entry
    value to the read model or the report, and publish no ledger entry."""
    reached: dict[str, list] = {
        "build_results": [],
        "render_report": [],
        "claim_mismatches": [],
        "publish": [],
    }
    monkeypatch.setattr(
        demo5_read_model,
        "build_results",
        _passing_recorder(reached, "build_results", demo5_read_model.build_results),
    )
    monkeypatch.setattr(
        demo5_report,
        "render_report",
        _passing_recorder(reached, "render_report", demo5_report.render_report),
    )
    monkeypatch.setattr(
        demo5_report,
        "claim_mismatches",
        _passing_recorder(reached, "claim_mismatches", demo5_report.claim_mismatches),
    )
    monkeypatch.setattr(store, "publish_v67_consumption_record", _recorder(reached, "publish"))
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        started = console.start_run(ws, review["review_id"])
        assert _sealed(started)
        run_id = started.value["envelope"]["run_id"]
        reads = (
            console.run_status(ws, run_id),
            console.run_results(ws, run_id),
            console.results_download(ws, run_id),
            console.report_download(ws, run_id),
        )
        assert len(reached["build_results"]) >= 1
        assert len(reached["render_report"]) == 1
        assert len(reached["claim_mismatches"]) == 1
        assert [read.code for read in reads] == [records.CONSOLE_OK] * 4
        for target in ("build_results", "render_report", "claim_mismatches"):
            for _arguments, keywords in reached[target]:
                for forbidden in ("retained_set", "retained_set_directory", "consumption"):
                    assert keywords.get(forbidden) is None, (target, forbidden)
        # CR90-IN-07 (D92-06): no value rides in positionally; the one claim_mismatches
        # positional is the report text.
        for target, count in INSPECTION_POSITIONALS.items():
            for arguments, _keywords in reached[target]:
                assert len(arguments) == count, (target, len(arguments))
        for arguments, _keywords in reached["claim_mismatches"]:
            assert type(arguments[0]) is str
        assert reached["publish"] == []
        assert store.v67_consumption_record_exists(repository_root=ws.sandbox) is False


def _keyword_moved_recorder(calls: dict[str, list], target: str, real):
    """Mutant of `_passing_recorder`: the render_report call is recorded as if its `package`
    keyword were passed positionally; the real call is unchanged."""

    def record(*arguments, **keywords):
        if target == "render_report" and "package" in keywords:
            moved = dict(keywords)
            calls[target].append(((moved.pop("package"), *arguments), moved))
        else:
            calls[target].append((arguments, keywords))
        return real(*arguments, **keywords)

    return record


def test_the_inspection_argument_shape_check_is_load_bearing(monkeypatch, capsys) -> None:
    """CR90-IN-07 (D92-06): a recorder that moves a keyword into a positional turns the
    inspection no-replay-set test red."""
    monkeypatch.setitem(globals(), "_passing_recorder", _keyword_moved_recorder)
    with pytest.raises(AssertionError):
        test_console_inspection_passes_no_retained_set_and_no_consumption(monkeypatch)
    _red(capsys, "inspection_argument_shape")
    monkeypatch.undo()
    test_console_inspection_passes_no_retained_set_and_no_consumption(monkeypatch)


# ---------------------------------------------------------------------------------------------
# RCBND-03 / D88-09: spent ids
# ---------------------------------------------------------------------------------------------


def test_console_refuses_the_spent_authorization_ids(monkeypatch) -> None:
    """The v6.7 id, the v6.6 draft id, a non-console id and a ledgered id are each refused before
    `main` is called.

    Agent pick (Q8), Disclosure 1: the v4.1 authorization carries no RSA id, so it is refused by
    the structural rule that refuses every id that is not console-minted (here shown with a
    non-console id), not by a literal.
    """
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        assert _sealed(console.start_run(ws, review["review_id"]))
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)
        ledgered = console.start_run(ws, review["review_id"])
        assert ledgered.code == records.CONSOLE_AUTHORIZATION_SPENT
        assert ledgered.detail == records.LEDGERED_DETAIL

        cases = (
            (
                "REVIEW-20261216T101501-0000000A",
                entry.V67_RUN_AUTHORIZATION_ID,
                records.SPENT_V67_DETAIL,
            ),
            (
                "REVIEW-20261216T101502-0000000B",
                records.V66_DRAFT_AUTHORIZATION_ID,
                records.SPENT_V66_DRAFT_DETAIL,
            ),
            (
                "REVIEW-20261216T101503-0000000C",
                AUTHORIZATION_ID,
                records.NOT_CONSOLE_MINTED_DETAIL,
            ),
        )
        for review_id, authorization_id, detail in cases:
            _plant_review(ws, review_id, authorization_id)
            approved = console.approve_review(ws, review_id, approver=APPROVER)
            assert approved.code == records.CONSOLE_OK
            refused = console.start_run(ws, review_id)
            assert refused.code == records.CONSOLE_AUTHORIZATION_SPENT, review_id
            assert refused.detail == detail
        assert stub.calls == []
        assert sorted((ws.sandbox / ".planning").iterdir()) == []
        assert store.v67_consumption_record_exists(repository_root=ws.sandbox) is False


def test_console_spent_id_refusal_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = "REVIEW-20261216T101504-0000000D"
        _plant_review(ws, review_id, entry.V67_RUN_AUTHORIZATION_ID)
        assert console.approve_review(ws, review_id, approver=APPROVER).code == records.CONSOLE_OK
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)

        armed = console.start_run(ws, review_id)
        assert armed.code == records.CONSOLE_AUTHORIZATION_SPENT
        assert stub.calls == []

        monkeypatch.setattr(console, "_spent_id_problem", lambda *_arguments: None)
        with pytest.raises(AssertionError):
            assert console.start_run(ws, review_id).code == records.CONSOLE_AUTHORIZATION_SPENT
        assert len(stub.calls) == 1
        request_path = Path(_flag_values(stub.calls[0])["--request"])
        sent = json.loads(request_path.read_bytes())
        assert sent["run_authorization_id"] == entry.V67_RUN_AUTHORIZATION_ID
        assert sorted((ws.sandbox / ".planning").iterdir()) == []
        _red(capsys, "spent_id_guard")
        monkeypatch.undo()

        fresh = _StubMain()
        monkeypatch.setattr(entry, "main", fresh)
        again = console.start_run(ws, review_id)
        assert again.code == records.CONSOLE_AUTHORIZATION_SPENT
        assert fresh.calls == []


def test_every_repository_authorization_id_is_refused_by_the_console() -> None:
    """Every RSA id spelled in src, docs, schemas, scripts and the top-level `.planning/*.json`
    records is refused at start.

    Agent pick (Q8), Disclosure 1: the v4.1 records are among the top-level `.planning/*.json`
    records and hold no RSA id; the v4.1 authorization is refused by the structural rule.
    """
    paths: list[Path] = []
    for directory in SCANNED_DIRECTORIES:
        paths.extend(
            path
            for path in (REPO_ROOT / directory).rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        )
    paths.extend(path for path in (REPO_ROOT / ".planning").glob("*.json") if path.is_file())
    found: set[str] = set()
    for path in paths:
        text = path.read_bytes().decode("utf-8", errors="replace")
        found.update(re.findall(RSA_ID, text))
    assert {entry.V67_RUN_AUTHORIZATION_ID, records.V66_DRAFT_AUTHORIZATION_ID} <= found
    accepted = sorted(
        found_id
        for found_id in found
        if records.spent_id_problem(
            found_id, v67_id=entry.V67_RUN_AUTHORIZATION_ID, ledger=frozenset()
        )
        is None
    )
    assert accepted == []


# ---------------------------------------------------------------------------------------------
# RCBND-03: the core names no forbidden reach
# ---------------------------------------------------------------------------------------------


def test_console_core_never_names_the_forbidden_reach() -> None:
    for stem in EXPECTED_MODULES:
        source = (SRC / f"{stem}.py").read_text(encoding="utf-8")
        assert forbidden_reach_problems(source, stem) == []


def test_the_forbidden_reach_sweep_is_load_bearing(capsys) -> None:
    plants = (
        ("retained", "reach_retained", "f(retained_set_directory=1)\n"),
        ("consumption", "reach_consumption", "x.consumption\n"),
        ("publish_v67", "reach_publish_v67", "s." + "publish_v67_" + "consumption_record\n"),
        ("install_network_block", "reach_install_network_block", "install_network_block\n"),
        ("consumed", "reach_consumed", "x.consumed_ids\n"),
    )
    assert tuple(needle for needle, _label, _text in plants) == FORBIDDEN_REACH_NEEDLES
    assert forbidden_reach_problems("x = 1\n", "clean") == []
    for needle, label, text in plants:
        problems = _needle_problems(forbidden_reach_problems(text, "planted"), needle)
        assert problems, needle
        without = tuple(other for other in FORBIDDEN_REACH_NEEDLES if other != needle)
        dropped = _needle_problems(forbidden_reach_problems(text, "planted", without), needle)
        with pytest.raises(AssertionError):
            assert dropped, needle
        _red(capsys, label)

    # CR90-IN-01 (D92-06, R92-S3): another case spelling is caught; an in-memory case-sensitive
    # copy of the match misses it.
    spelled = "x.RETAINED_SET\n"
    assert _needle_problems(forbidden_reach_problems(spelled, "planted"), "retained")
    case_sensitive = [
        f"{needle} planted line {line}"
        for line, text in _flagged_names(ast.parse(spelled))
        for needle in FORBIDDEN_REACH_NEEDLES
        if needle in text and (needle, text) not in FORBIDDEN_REACH_EXEMPT
    ]
    with pytest.raises(AssertionError):
        assert _needle_problems(case_sensitive, "retained"), "retained"
    _red(capsys, "reach_case_spelling")


def test_the_forbidden_reach_exemptions_are_exactly_the_ruled_pairs() -> None:
    """CR90-IN-01 (D92-06): the exempt set is exactly R90-P2's pair plus R92-S3's six, and each
    exempt text is a flagged name of exactly the module the ruling names."""
    ruled = {
        ("consumption", "read_consumption"): "demo6_console",
        ("retained", "ORIGIN_RETAINED_WITHOUT_DIGEST"): "demo6_console_views",
        ("retained", "ORIGIN_RETAINED_NOT_BOUND"): "demo6_console_views",
        ("retained", "ORIGIN_RETAINED_DISAGREES"): "demo6_console_views",
        ("consumption", "LABEL_CONSUMPTION_TARGET_DIFFERS"): "demo6_console_views",
        ("retained", "REPORT_RETAINED_DIGEST_DIFFERS"): "demo6_console_views",
        ("consumed", "read_consumed_ids"): "demo6_console",
    }
    assert len(ruled) == 7
    assert FORBIDDEN_REACH_EXEMPT == frozenset(ruled)
    names = {
        stem: {
            text
            for _line, text in _flagged_names(
                ast.parse((SRC / f"{stem}.py").read_text(encoding="utf-8"))
            )
        }
        for stem in EXPECTED_MODULES
    }
    for (needle, text), module in ruled.items():
        assert needle in FORBIDDEN_REACH_NEEDLES, needle
        assert needle in text.lower(), text
        assert [stem for stem in EXPECTED_MODULES if text in names[stem]] == [module], text


def test_the_only_consumption_reach_is_the_read_only_ledger_call(capsys) -> None:
    """R90-P2: the one exempt reach is one read-only call `store.read_consumption(...)` with
    exactly the three keywords; every other consumption hit stays refused (T-90-42, T-90-43)."""
    needle = "consumption"
    hits = {}
    sources = {}
    for stem in EXPECTED_MODULES:
        sources[stem] = (SRC / f"{stem}.py").read_text(encoding="utf-8")
        tree = ast.parse(sources[stem])
        hits[stem] = [text for _line, text in _flagged_names(tree) if needle in text]
    assert hits["demo6_console"] == ["read_consumption"]
    for stem in EXPECTED_MODULES:
        if stem != "demo6_console":
            assert hits[stem] == [], stem

    tree = ast.parse(sources["demo6_console"])
    attributes = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute) and node.attr == "read_consumption"
    ]
    assert len(attributes) == 1
    calls = [
        node for node in ast.walk(tree) if isinstance(node, ast.Call) and node.func is attributes[0]
    ]
    assert len(calls) == 1
    assert isinstance(attributes[0].value, ast.Name)
    assert attributes[0].value.id == "store"
    call = calls[0]
    assert call.args == []
    assert all(keyword.arg is not None for keyword in call.keywords)
    assert sorted(keyword.arg for keyword in call.keywords) == [
        "authorization_id",
        "repository_root",
        "store_root",
    ]

    keyword_plant = (
        "store.read_consumption(authorization_id=a, store_root=b, repository_root=c,"
        " consumption=d)\n"
    )
    assert len(_needle_problems(forbidden_reach_problems(keyword_plant, "planted"), needle)) >= 1
    widened = "x.read_consumption_all\n"
    assert len(_needle_problems(forbidden_reach_problems(widened, "planted"), needle)) == 1
    publish = "s." + "publish_v67_" + "consumption_record\n"
    assert len(_needle_problems(forbidden_reach_problems(publish, "planted"), needle)) == 1
    exact = "store.read_consumption\n"
    assert _needle_problems(forbidden_reach_problems(exact, "planted"), needle) == []

    unexempt = forbidden_reach_problems(
        sources["demo6_console"], "demo6_console", exempt=frozenset()
    )
    with pytest.raises(AssertionError):
        assert _needle_problems(unexempt, needle) == []
    _red(capsys, "reach_exemption")


# ---------------------------------------------------------------------------------------------
# CR88-IN-01 (D89-01): no environment reads in the console closure
# ---------------------------------------------------------------------------------------------


def test_the_console_closure_reads_no_environment() -> None:
    modules: set[str] = set()
    for stem in EXPECTED_MODULES:
        modules |= first_party_closure(SRC / f"{stem}.py", f"{FIRST_PARTY}.{stem}")
    scanned = 0
    for module in sorted(modules):
        path = _spec_path(module)
        if path is None:
            continue
        scanned += 1
        assert environment_reads(path.read_text(encoding="utf-8"), module) == [], module
    assert scanned >= 20


def test_the_environment_sweep_is_load_bearing(capsys) -> None:
    imp = "im" + "port "
    getenv_name = "get" + "env"
    environ_name = "env" + "iron"
    plants = (
        (getenv_name, "environment_getenv", imp + "os\nos." + getenv_name + '("X")\n'),
        (
            environ_name,
            "environment_environ",
            "from os " + imp + environ_name + "\n" + environ_name + '["X"]\n',
        ),
    )
    assert environment_reads("x = 1\n", "clean") == []
    for identifier, label, text in plants:
        assert environment_reads(text, "planted"), identifier
        without = ENVIRONMENT_NAMES - {identifier}
        with pytest.raises(AssertionError):
            assert environment_reads(text, "planted", without), identifier
        _red(capsys, label)


# ---------------------------------------------------------------------------------------------
# RCBND-04 and the analysers
# ---------------------------------------------------------------------------------------------


def test_the_demo6_module_set_is_the_expected_one() -> None:
    assert sorted(path.stem for path in SRC.glob("demo6_*.py")) == sorted(EXPECTED_MODULES)
    assert set(CLOSURE_PINS) == set(EXPECTED_MODULES)


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    helpers = {
        "first_party_closure": first_party_closure,
        "measured_closure": measured_closure,
        "closure_pin_problems": closure_pin_problems,
        "import_closure": import_closure,
        "_targets": _targets,
        "_spec_path": _spec_path,
        "network_reach_problems": network_reach_problems,
    }
    for helper_name in helpers:
        assert def_keyword + helper_name + "(" not in source, helper_name
    for helper in (first_party_closure, measured_closure, closure_pin_problems):
        assert helper.__module__ == "test_demo5_purity"
    for helper in (import_closure, _targets, _spec_path):
        assert helper.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
