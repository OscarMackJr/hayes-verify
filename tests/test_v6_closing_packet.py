"""Phase 46 review packet tests (46-05): every quote and derived block equals its committed source,
and the packet opens as agent-prepared (SGATE-01, D46-07, D46-09).

Every test reads `render_review_packet(repository_root=ROOT)` in memory; no packet file is written.
Nothing here states a developer ruling. The sources are re-read here by an independent route:
`git log` for the commits and the repository's own read-only git reader for the blobs.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v6_closing_packet.py
"""

from __future__ import annotations

import fnmatch
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import demo3_fixture_run_hygiene as hygiene
import demo3_run_request_builder as builder
import pytest
import test_demo2_layer_confinement as confinement
import v6_closing_packet as p

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import run_service_entry as service_entry
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request
from hayes_verify import run_service_terminal as terminal

ROOT: Final[Path] = p.REPO_ROOT
PLANTED_QUOTE: Final[tuple[str, str, str]] = (
    "src/hayes_verify/run_service_retained.py",
    "What it decides.",
    "What it touches.",
)
LIFECYCLE_PATH: Final[str] = "src/hayes_verify/run_service_lifecycle.py"
STATES_LOCATOR: Final[str] = "hayes_verify.run_service_lifecycle.STATES"


def _git(*args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, check=True, timeout=120
    )
    return completed.stdout.decode("utf-8")


def _entry(tree: str, name: str, mode: str) -> str:
    for entry in reader.read_tree(tree, repository_root=ROOT):
        if entry.name == name and entry.mode == mode:
            return entry.object_id
    raise KeyError(name)


def _blob_at(commit: str, path: str) -> str:
    """The committed text of `path` at the full commit `commit`, walked one tree at a time."""
    tree = reader.read_commit(commit, repository_root=ROOT)["tree"]
    *directories, name = path.split("/")
    for part in directories:
        tree = _entry(tree, part, "40000")
    raw = reader.read_blob_bytes(_entry(tree, name, "100644"), repository_root=ROOT)
    assert b"\r" not in raw, path
    return raw.decode("utf-8")


def _earliest(path: str, marker: str) -> str:
    return _git("log", f"-S{marker}", "--format=%H", "--reverse", "--", path).split()[0]


def _head() -> str:
    return reader.resolve_head_commit(repository_root=ROOT)


def _rendered() -> str:
    return p.render_review_packet(repository_root=ROOT)


def _check_quote(block: p.Block, path: str, start: str, end: str | None) -> None:
    commit = _earliest(path, start)
    assert block.commit == commit[:10], block.ident
    source = _blob_at(commit, path)
    lines = source.split("\n")
    starts = [index for index, line in enumerate(lines) if line.startswith(start)]
    assert len(starts) == 1 and block.where == str(starts[0] + 1), block.ident
    body = p.unquote(block.lines)
    assert body == p.slice_quote(source, start, end), block.ident
    assert body == p.slice_quote(_blob_at(_head(), path), start, end), block.ident


def test_every_quote_block_equals_its_source() -> None:
    rendered = _rendered()
    assert p.block_problems(rendered, repository_root=ROOT) == []
    for block in p.find_quote_blocks(rendered):
        if block.kind == "quote":
            _check_quote(block, *p.QUOTES[block.ident])

    planted_quote = p.quote_block("PLANTED-Q", *PLANTED_QUOTE, repository_root=ROOT)
    planted_derived = p.derived_block(
        "PLANTED-D", LIFECYCLE_PATH, "py", STATES_LOCATOR, repository_root=ROOT
    )
    text = rendered + "\n" + "\n".join(planted_quote) + "\n\n" + "\n".join(planted_derived) + "\n"
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    assert {"PLANTED-Q", "PLANTED-D"} <= set(blocks)
    _check_quote(blocks["PLANTED-Q"], *PLANTED_QUOTE)
    derived = blocks["PLANTED-D"]
    assert derived.kind == "derived" and derived.where == f"py:{STATES_LOCATOR}"
    assert derived.commit == _git("log", "-1", "--format=%H", "--", LIFECYCLE_PATH)[:10]
    assert p.unquote(derived.lines).split("\n") == list(lifecycle.STATES)
    table = {**p.QUOTES, "PLANTED-Q": PLANTED_QUOTE}
    assert p.block_problems(text, repository_root=ROOT, quotes=table) == []

    scanned = p.scannable_text(text).split("\n")
    for block in blocks.values():
        assert block.lines[0] in scanned and block.lines[-1] in scanned
        assert not any(line in scanned for line in block.lines[1:-1]), block.ident

    head, marker, tail = text.rpartition("> " + lifecycle.STATES[0])
    altered = head + marker + "X" + tail
    assert p.block_problems(altered, repository_root=ROOT, quotes=table) == [
        "derived PLANTED-D: body differs from its recomputation"
    ]
    moved = text.replace(planted_quote[0], planted_quote[0].replace(" line ", " line 1"), 1)
    assert any("is not its start marker's line" in problem
               for problem in p.block_problems(moved, repository_root=ROOT, quotes=table))

    source = "alpha\nbeta\nalpha\ngamma\n"
    with pytest.raises(p.QuoteMarkerError, match="occurs 2 times"):
        p.slice_quote(source, "alpha", None)
    with pytest.raises(p.QuoteMarkerError, match="does not follow"):
        p.slice_quote("one\ntwo\nthree\n", "three", "one")
    with pytest.raises(p.QuoteMarkerError, match="occurs 0 times"):
        p.slice_quote("one\ntwo\n", "absent", None)
    with pytest.raises(p.QuoteMarkerError, match="carriage return"):
        p.slice_quote("one\r\ntwo\r\n", "one", None)


def _opening_problems(text: str) -> list[str]:
    lines = text.split("\n")
    problems: list[str] = []
    headings = [line for line in lines if line.startswith("#")]
    if not headings or headings[0] != p.TITLE:
        problems.append("the first heading is not TITLE")
    head = text.split("\n## ")[0].split("\n")
    for statement in (p.PACKET_OPENING, *p.OPENING_STATEMENTS):
        if statement not in head:
            problems.append(f"missing before the first section: {statement}")
    return problems


def test_the_packet_opens_as_agent_prepared() -> None:
    rendered = _rendered()
    assert p.PACKET_OPENING == "Prepared by an agent. It rules on nothing."
    assert len(p.OPENING_STATEMENTS) == 3
    assert _opening_problems(rendered) == []
    without = rendered.replace(p.PACKET_OPENING + "\n", "", 1)
    assert _opening_problems(without) == [f"missing before the first section: {p.PACKET_OPENING}"]
    late = rendered.replace(p.OPENING_STATEMENTS[0] + "\n", "", 1)
    late += "\n## Planted section\n\n" + p.OPENING_STATEMENTS[0] + "\n"
    assert _opening_problems(late) == [
        f"missing before the first section: {p.OPENING_STATEMENTS[0]}"
    ]


# ---------------------------------------------------------------------------------------------
# 46-05 Task 2: FIG lines, the unmeasured-number sweep and the no-ruling sweeps
# ---------------------------------------------------------------------------------------------

ENTRY_PATH: Final[str] = "src/hayes_verify/run_service_entry.py"
SUITE_45_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-45.json"
FLAG_PATTERN: Final[str] = r"\x22--[a-z-]+\x22: \x22"
# (id, kind, locator, path): one in-memory FIG per locator kind, over committed sources.
PLANTED_FIGS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("planted_py", "py", f"len({STATES_LOCATOR})", LIFECYCLE_PATH),
    ("planted_json", "json", "len(known_failed_ids)", SUITE_45_PATH),
    ("planted_regex", "regex", FLAG_PATTERN, ENTRY_PATH),
    ("planted_glob", "glob", "schemas/run_service_*.schema.json", "schemas"),
    ("planted_sha", "blob_sha256", "", LIFECYCLE_PATH),
    ("planted_bytes", "blob_bytes", "", LIFECYCLE_PATH),
)
_JSON_STEP: Final[re.Pattern[str]] = re.compile(r"([A-Za-z_]\w*)|\[(\d+)\]")


def _full(commit: str) -> str:
    return _git("rev-parse", commit).strip()


def _independent_value(fig: p.Fig) -> str:
    """The FIG value recomputed here: an import for `py`, `json.loads` over the reader's blob for
    `json`, the reader's tree walk for `glob`, the reader's bytes for the rest."""
    commit = _full(fig.commit)
    if fig.kind == "py":
        wrapped = fig.locator.startswith("len(")
        dotted = fig.locator[4:-1] if wrapped else fig.locator
        module_name, _, attribute = dotted.rpartition(".")
        value = getattr(_import(module_name), attribute)
        return str(len(value) if wrapped else value)
    if fig.kind == "glob":
        tree = _entry(reader.read_commit(commit, repository_root=ROOT)["tree"], fig.path, "40000")
        listing = reader.read_tree(tree, repository_root=ROOT)
        names = [f"{fig.path}/{item.name}" for item in listing]
        return str(sum(1 for name in names if fnmatch.fnmatchcase(name, fig.locator)))
    text = _blob_at(commit, fig.path)
    if fig.kind == "blob_sha256":
        return hashlib.sha256(text.encode("utf-8")).hexdigest()
    if fig.kind == "blob_bytes":
        return str(len(text.encode("utf-8")))
    if fig.kind == "regex":
        return str(len(re.findall(fig.locator, text, re.MULTILINE)))
    wrapped = fig.locator.startswith("len(")
    value: object = json.loads(text)
    for key, index in _JSON_STEP.findall(fig.locator[4:-1] if wrapped else fig.locator):
        value = value[int(index)] if index else value[key]  # type: ignore[index]
    return str(len(value) if wrapped else value)  # type: ignore[arg-type]


def _import(module_name: str) -> object:
    return {
        "hayes_verify.run_service_entry": service_entry,
        "hayes_verify.run_service_lifecycle": lifecycle,
        "hayes_verify.run_service_request": request,
        "hayes_verify.run_service_terminal": terminal,
    }[module_name]


def _check_fig(fig: p.Fig) -> None:
    assert fig.kind in p.LOCATOR_KINDS, fig.ident
    assert fig.value == _independent_value(fig), fig.ident
    assert fig.command == p.fig_command(fig.kind, fig.locator, fig.path, fig.commit), fig.ident
    assert fig.commit == _git("log", "-1", "--format=%H", "--", fig.path)[:10], fig.ident
    clean = subprocess.run(
        ["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", fig.path], check=False
    )
    assert clean.returncode == 0, fig.ident


def _drifts(line: str, fig: p.Fig) -> dict[str, str]:
    value = str(int(fig.value) + 1) if fig.value.isdigit() else fig.value[:-1] + (
        "0" if fig.value[-1] != "0" else "1"
    )
    other = p.g.OPENING_COMMIT[:10]
    return {
        "value": line.replace(f": {fig.value} | source:", f": {value} | source:", 1),
        "commit": line.replace(f"@{fig.commit} |", f"@{other} |", 1),
        "command": line + " --planted",
        "kind": line.replace(f"| locate: {fig.kind}:", f"| locate: {fig.kind}x:", 1),
    }


def test_every_figure_traces_to_its_source() -> None:
    rendered = _rendered()
    assert p.figure_problems(rendered, repository_root=ROOT) == []
    for line in rendered.split("\n"):
        if line.startswith("- FIG "):
            fig = p.parse_fig_line(line)
            assert fig is not None, line
            _check_fig(fig)
    planted = [
        p.fig_line(ident, kind, locator, path, repository_root=ROOT)
        for ident, kind, locator, path in PLANTED_FIGS
    ]
    assert p.figure_problems("\n".join(planted), repository_root=ROOT) == []
    assert {line.split(" | locate: ")[1].split(":")[0] for line in planted} == set(
        p.LOCATOR_KINDS
    )
    for line in planted:
        fig = p.parse_fig_line(line)
        assert fig is not None, line
        _check_fig(fig)
        for drift, drifted in _drifts(line, fig).items():
            assert drifted != line, (fig.ident, drift)
            reported = p.figure_problems(drifted, repository_root=ROOT)
            assert reported and all(
                problem.startswith(f"FIG {fig.ident}:") for problem in reported
            ), (fig.ident, drift, reported)
    assert p.figure_problems("- FIG broken line", repository_root=ROOT) == [
        "FIG line does not parse: - FIG broken line"
    ]
    assert p.figure_problems(planted[0] + "\n" + planted[0], repository_root=ROOT) == [
        "FIG planted_py: id repeated"
    ]
    with pytest.raises(p.LocatorError):
        p.fig_line("planted_eval", "py", "len(__import__)", LIFECYCLE_PATH, repository_root=ROOT)
    with pytest.raises(p.LocatorError):
        p.fig_line("planted_os", "py", "os.environ.PATH", LIFECYCLE_PATH, repository_root=ROOT)


APPROVAL_SENTENCE: Final[str] = (
    "Developer is the sole owner and committer; " + "approval is this ruling. Dated."
)
NUMBER_NEEDLES: Final[tuple[str, ...]] = ("The service has 12 modes.", "R46-03 and 7 more", "`12`")
RULING_NEEDLES: Final[tuple[str, ...]] = (
    "it is authorized",
    APPROVAL_SENTENCE,
    "We recommend it.",
    "The debt is accepted.",
    "The developer accepted the service.",
    "**Option selected (verbatim):** \"TEST INPUT -- not a developer statement\"",
    "(Recommended)",
)
WORD_NEEDLES: Final[tuple[str, ...]] = ("sup" + "ported", "run_" + "evaluation")


def _claude() -> str:
    return p.opening_claude_text(ROOT)


def _word_problems(scanned: str, tmp_path: Path, name: str) -> list[str]:
    target = tmp_path / f"{name}.txt"
    target.write_bytes(scanned.encode("utf-8"))
    problems = list(hygiene.hygiene_problems([target]))
    if confinement.BARE_WORD.search(scanned):
        problems.append("bare word")
    problems.extend(token for token in confinement.DISCOVERY_TOKENS if token in scanned)
    if hygiene.SYNTHETIC_PREFIX in scanned:
        problems.append("synthetic prefix")
    return problems


def _quoted(needle: str) -> str:
    commit = _git("log", "-1", "--format=%H", "--", LIFECYCLE_PATH)
    return "\n".join(p.quote_lines("PLANTED-N", LIFECYCLE_PATH, commit, 1, needle))


def test_the_packet_carries_no_ruling_and_no_unmeasured_figure(tmp_path: Path) -> None:
    claude = _claude()
    assert builder.approval_text_problems("", claude) == []
    scanned = p.scannable_text(_rendered())
    assert p.unmeasured_number_problems(scanned) == []
    assert p.ruling_text_problems(scanned, claude) == []
    assert _word_problems(scanned, tmp_path, "scanned") == []

    for needle in NUMBER_NEEDLES:
        assert p.unmeasured_number_problems(scanned + "\n" + needle + "\n") != [], needle
    for needle in RULING_NEEDLES:
        assert p.ruling_text_problems(scanned + "\n" + needle + "\n", claude) != [], needle
    assert p.ruling_text_problems(APPROVAL_SENTENCE, claude) == [
        "words of the v4.1 owner approval are present"
    ]
    assert p.ruling_text_problems("The developer accepted the service.", claude) == [
        "ruling claim: The developer accepted"
    ]
    for number, needle in enumerate(WORD_NEEDLES):
        assert _word_problems(scanned + "\n" + needle + "\n", tmp_path, f"w{number}") != []

    for number, needle in enumerate(NUMBER_NEEDLES + RULING_NEEDLES + WORD_NEEDLES):
        inside = p.scannable_text(_rendered() + "\n" + _quoted(needle) + "\n")
        assert p.unmeasured_number_problems(inside) == [], needle
        assert p.ruling_text_problems(inside, claude) == [], needle
        assert _word_problems(inside, tmp_path, f"q{number}") == [], needle


# One planted token per ID_SHAPES entry, in order: removed when armed, reported when disarmed.
ID_SHAPE_PLANTS: Final[tuple[str, ...]] = (
    "CR45-W2",
    "SGATE-01",
    "D46-10",
    "T-45-62",
    "Phase 46",
    "v6.0",
    "DEMO-5",
    "SHARD-05",
    "34b8330f96",
    "2026-11-01",
)
EXTRA_ID_PLANTS: Final[tuple[str, ...]] = ("R45-07", "GC43-IN-06", "CR40R8-02", "T-1-28")
NEVER: Final[re.Pattern[str]] = re.compile(r"(?!x)x")


def test_each_packet_sweep_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    assert len(ID_SHAPE_PLANTS) == len(p.ID_SHAPES)
    for token in ID_SHAPE_PLANTS + EXTRA_ID_PLANTS:
        assert p.unmeasured_number_problems(f"See {token} here.") == [], token
    for shape, token in zip(p.ID_SHAPES, ID_SHAPE_PLANTS, strict=True):
        planted = f"See {token} here."
        monkeypatch.setattr(p, "ID_SHAPES", tuple(s for s in p.ID_SHAPES if s != shape))
        assert p.unmeasured_number_problems(planted) == [
            f"line 1: unmeasured number: {planted}"
        ], token
        monkeypatch.undo()
        assert p.unmeasured_number_problems(planted) == [], token

    claim = "The developer accepted the service."
    claude = _claude()
    monkeypatch.setattr(p, "RULING_CLAIM_RE", NEVER)
    assert p.ruling_text_problems(claim, claude) == []
    monkeypatch.undo()
    assert p.ruling_text_problems(claim, claude) == ["ruling claim: The developer accepted"]

    figure = "The service has 12 modes."
    monkeypatch.setattr(p, "DIGIT_RE", NEVER)
    assert p.unmeasured_number_problems(figure) == []
    monkeypatch.undo()
    assert p.unmeasured_number_problems(figure) == [f"line 1: unmeasured number: {figure}"]


# ---------------------------------------------------------------------------------------------
# 46-05 Task 3: the service as built, the Phase 41-45 success criteria, the SHARD-05 record
# ---------------------------------------------------------------------------------------------


def _figs(text: str) -> dict[str, p.Fig]:
    found: dict[str, p.Fig] = {}
    for line in text.split("\n"):
        fig = p.parse_fig_line(line)
        if fig is not None:
            found[fig.ident] = fig
    return found


def _service_expected() -> dict[str, int]:
    """The service figures by direct import of the src constants, apart from the renderer."""
    source = (ROOT / ENTRY_PATH).read_bytes().decode("utf-8")
    return {
        "lifecycle_states": len(lifecycle.STATES),
        "blocked_codes": len(terminal.BLOCKED_CODES),
        "failed_codes": len(terminal.FAILED_CODES),
        "stop_codes": len(terminal.STOP_CODES),
        "validator_finding_codes": len(terminal.VALIDATOR_FINDING_CODES),
        "seal_finding_codes": len(terminal.SEAL_FINDING_CODES),
        "replay_finding_codes": len(service_entry.REPLAY_FINDING_CODES),
        "applicability_file_codes": len(service_entry.APPLICABILITY_FILE_CODES),
        "refusal_codes": len(request.REFUSAL_CODES),
        "request_refusal_codes": len(request.REQUEST_REFUSAL_CODES),
        "profile_refusal_codes": len(request.PROFILE_REFUSAL_CODES),
        "authorization_refusal_codes": len(request.AUTHORIZATION_REFUSAL_CODES),
        "command_flags": len(re.findall(r'"--[a-z-]+": "', source)),
        "exit_run_sealed": service_entry.EXIT_RUN_SEALED,
        "exit_run_blocked": service_entry.EXIT_RUN_BLOCKED,
        "exit_run_failed": service_entry.EXIT_RUN_FAILED,
        "exit_request_journaled": service_entry.EXIT_REQUEST_JOURNALED,
        "exit_store_refused": service_entry.EXIT_STORE_REFUSED,
        "exit_applicability_file_refused": service_entry.EXIT_APPLICABILITY_FILE_REFUSED,
        "exit_arguments_refused": service_entry.EXIT_ARGUMENTS_REFUSED,
        "schema_files": len(_git("ls-files", "--", "schemas/run_service_*.schema.json").split()),
    }


# Measured at research time (46-RESEARCH.md Pattern 2) and confirmed by import at 46-05.
SERVICE_FIGURES: Final[dict[str, int]] = {
    "lifecycle_states": 9,
    "blocked_codes": 6,
    "failed_codes": 5,
    "stop_codes": 11,
    "validator_finding_codes": 6,
    "seal_finding_codes": 13,
    "replay_finding_codes": 13,
    "applicability_file_codes": 3,
    "refusal_codes": 21,
    "request_refusal_codes": 12,
    "profile_refusal_codes": 3,
    "authorization_refusal_codes": 6,
    "command_flags": 8,
    "exit_run_sealed": 0,
    "exit_run_blocked": 30,
    "exit_run_failed": 31,
    "exit_request_journaled": 32,
    "exit_store_refused": 33,
    "exit_applicability_file_refused": 34,
    "exit_arguments_refused": 35,
    "schema_files": 7,
}


def test_service_figures_are_derived_by_code() -> None:
    rendered = _rendered()
    figs = _figs(rendered)
    expected = _service_expected()
    assert expected == SERVICE_FIGURES
    assert set(expected) <= set(figs), sorted(set(expected) - set(figs))
    assert {ident: int(figs[ident].value) for ident in expected} == expected
    for ident in expected:
        _check_fig(figs[ident])
    assert p.figure_problems(rendered, repository_root=ROOT) == []
    section = p.packet_section(rendered, p.HEADING_SERVICE)
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    assert p.unquote(blocks["STATES"].lines).split("\n") == list(lifecycle.STATES)
    flags = p.unquote(blocks["FLAGS"].lines).split("\n")
    assert len(flags) == SERVICE_FIGURES["command_flags"] and flags[-1] == "--retained-set"
    command = p.unquote(blocks["SVC-COMMAND"].lines)
    assert all(f"{flag} <" in command for flag in flags[:-1])
    assert "`--retained-set <dir>`" in p.unquote(blocks["SVC-RETAINED-FLAG"].lines)
    assert p.unquote(blocks["EXIT_NAMES"].lines).split("\n") == list(p.EXIT_NAMES)
    assert "RETAINED-REPLAY" in blocks
    line = figs["stop_codes"]
    drifted = rendered.replace(f"- FIG stop_codes: {line.value} |", "- FIG stop_codes: 12 |", 1)
    assert p.figure_problems(drifted, repository_root=ROOT) == [
        f"FIG stop_codes: value 12 != {line.value}"
    ]


PHASE_REPORTS: Final[dict[str, str]] = {
    "41": "41-run-request-contract-pure-lifecycle-core",
    "42": "42-run-store-persistent-lifecycle",
    "43": "43-terminal-records-the-run-entry",
    "44": "44-idempotency-single-use-resume-crash-matrix",
    "45": "45-live-entry-on-recorded-responses-closing-re-measurement",
}


def _defined_tests() -> set[str]:
    out = _git("grep", "-I", "-h", "-E", r"^\s*(async\s+)?def test_", "HEAD", "--", "tests")
    return set(re.findall(r"def (test_\w+)", out))


def test_each_phase_success_criterion_cites_its_tests() -> None:
    rendered = _rendered()
    assert p.HEADING_CRITERIA in rendered.split("\n")
    section = p.packet_section(rendered, p.HEADING_CRITERIA)
    defined = _defined_tests()
    unresolved: list[str] = []
    for phase, directory in PHASE_REPORTS.items():
        sub = p.packet_section(section, f"### Phase {phase}")
        blocks = p.find_quote_blocks(sub)
        report = f".planning/phases/{directory}/{phase}-VERIFICATION.md"
        assert [(b.kind, b.path) for b in blocks] == [("quote", report)], phase
        body = p.unquote(blocks[0].lines)
        names = set(re.findall(r"\btest_\w+\b(?!\.py)", body))
        assert names, phase
        missing = sorted(names - defined)
        unresolved.extend(missing)
        listed = [line[3:-1] for line in sub.split("\n") if line.startswith("- `test_")]
        assert listed == [name for name in p.quoted_test_names(body) if name in missing], phase
    assert tuple(sorted(unresolved)) == tuple(sorted(p.UNRESOLVED_TEST_NAMES))
    assert p.unresolved_test_names("`test_planted_name_with_no_definition`", ROOT) == (
        "test_planted_name_with_no_definition",
    )
    assert p.quoted_test_names("tests/test_x.py::test_y and test_z") == ("test_y", "test_z")


def test_the_shard_05_record_is_cited_with_its_figures() -> None:
    rendered = _rendered()
    assert p.HEADING_SHARD in rendered.split("\n")
    section = p.packet_section(rendered, p.HEADING_SHARD)
    figs = _figs(section)
    record_commit = _git("log", "-1", "--format=%H", "--", SUITE_45_PATH).strip()
    record = json.loads(_blob_at(record_commit, SUITE_45_PATH))
    expected = {
        "shard05_unsharded_collected": str(record["unsharded_collected"]),
        "shard05_known_failed_ids": str(len(record["known_failed_ids"])),
        "shard05_ceiling_seconds": str(record["ceiling_seconds"]),
        "shard05_run_commit": record["runs"][0]["run_commit"],
    }
    assert {ident: fig.value for ident, fig in figs.items()} == expected
    assert expected["shard05_known_failed_ids"] == "13"
    for fig in figs.values():
        assert fig.path == SUITE_45_PATH and fig.commit == record_commit[:10]
        _check_fig(fig)
    blocks = {block.ident: block for block in p.find_quote_blocks(section)}
    assert p.unquote(blocks["KNOWN_FAILED_IDS"].lines).split("\n") == record["known_failed_ids"]
    assert p.SHARD_POSTDATE_STATEMENT == (
        "The Phase 46 packet and gate files postdate this record and are not in its counts."
    )
    assert p.SHARD_POSTDATE_STATEMENT in section.split("\n")
