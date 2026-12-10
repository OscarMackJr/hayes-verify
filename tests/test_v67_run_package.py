"""Phase 70: the v6.7 run package names its amendment base and keeps its directories apart.

* RFIX-02 / SC4 (R70-02): the committed first 8091 bytes of CLAUDE.md are the named base (sha256
  0555b210...). The check never asserts that CLAUDE.md is exactly 8091 bytes, so the Phase 73
  append keeps it green. The amendment draft and the walkthrough name the base by length and
  sha256, and no doc states a bare byte offset (CR69-WR-03).
* RFIX-03 / SC3 (D70-05, D70-06): the two `!` commands use distinct placeholders for the fetch's
  `--out`, the run's `--store-root` and the inputs; the pair taken from the parsed commands is
  refused when the run's `--retained-set` is not the fetch's `--out`, and when the store root and
  the retained set overlap either way. Paths are absolute Windows paths compared with case and
  separators normalised, lexically; nothing is resolved on disk (CR69-WR-04).
* D70-02: the committed v66 package is read (never written) and fails the v67 checks.
* Each refusal clause is load-bearing in memory: disarmed, its planted case is no longer refused.
* D71-03 / RAMD-01: the whole-file 8091-byte CLAUDE.md pin was replaced in 73-02 by the
  prefix+adopted-suffix pin, whose suffix is read from the committed RGATE-02 record.

What this does not prove. Nothing here runs a fetch, a run or any network call, no credential is
read, and the working-tree CLAUDE.md is never read (only committed blobs are).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v67_run_package.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import shlex
import sys
from pathlib import Path, PureWindowsPath
from typing import Final

import pytest
import v6_closing_packet as packet46
from jsonschema import Draft202012Validator
from test_v66_run_package import authorization_problems, derived_schema
from test_v67_gate_records import (
    AMENDMENT_TEMPLATE,
    REHEARSAL_DATE,
    _rgate_answered,
    bind_gate_date,
    wording_block,
)

from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import riskmvp_fetch as fetch
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store
from hayes_verify import run_service_terminal as terminal

THIS = sys.modules[__name__]
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PACKAGE_DIR: Final[Path] = REPO_ROOT / "docs" / "v67_run_package"
# Read only, through committed blobs (D70-02).
V66_PACKAGE_DIR: Final[str] = "docs/v66_run_package"

CLAUDE_BASE_LENGTH: Final[int] = 8091
CLAUDE_BASE_SHA256: Final[str] = (
    "0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2"
)
SWAP_COMMIT: Final[str] = ("e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1")
PRE_SWAP_COMMIT: Final[str] = ("1673c996d801602c33cd48438fcc0d44299df653")
PRE_SWAP_LENGTH: Final[int] = 9477
PRE_SWAP_COPIES: Final[tuple[str, ...]] = (
    "tests/test_v61_closing_gate.py",
    "tests/test_v62_closing_gate.py",
    "tests/test_v61_closing_packet.py",
)
# Pre-registered (CR69-IN-05): the controls whose only slot has the NO_REAL_EXEMPLAR shape.
EXPECTED_SYNTHETIC_IDS: Final[list[str]] = [
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
]
BASE_STATEMENT: Final[str] = (
    "appended at the end of CLAUDE.md, whose committed base is "
    f"{CLAUDE_BASE_LENGTH} bytes, sha256 `{CLAUDE_BASE_SHA256}`"
)
BARE_OFFSET: Final[str] = "past byte"
BANNER: Final[str] = "**AGENT DRAFT -- NOT ADOPTED.**"
NOT_PART_STATEMENT: Final[str] = "It is not part of CLAUDE.md"
UNAMENDED_STATEMENT: Final[str] = "Until then CLAUDE.md § Scope governs unamended."
UNBOUND_SLOTS: Final[tuple[str, str]] = (
    "<OWNER APPROVAL as ruled>",
    "<RUN AUTHORIZATION as ruled>",
)
WINDOW_NAMES: Final[tuple[str, str]] = ("window_end_utc", "window_start_utc")
SYNTHETIC_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)
R69_01_SENTENCE: Final[str] = (
    "The assessment package (package.json) built by the run stays unlabelled; the label is "
    "carried by this run package, the terminal record and the walkthrough (R69-01)."
)
RETAINED_LEAF: Final[str] = "retained-riskmvp-42aa362c"
RETAINED_PARENT: Final[str] = "<ABS RETAINED PARENT>"
STORE_ROOT: Final[str] = "<ABS STORE ROOT>"
INPUTS_DIR: Final[str] = "<ABS INPUTS DIR>"
# Fixed absolute samples, one distinct value per `<...>` placeholder of the two command lines.
COMMAND_SAMPLES: Final[dict[str, str]] = {
    RETAINED_PARENT: "C:/sample/v67-retained",
    STORE_ROOT: "C:/sample/v67-store",
    INPUTS_DIR: "C:/sample/v67-inputs",
    "<YYYY-MM-DDTHH:MM:SSZ>": "2027-01-01T00:00:00Z",
    "<40 hex of the Hayes commit>": "0" * 40,
}
# The v66 samples, copied from tests/test_v66_run_package.py, for the read-only v66 check.
V66_COMMAND_SAMPLES: Final[dict[str, str]] = {
    "<ABS NEW DIR>": "C:/sample/v66-run-store",
    "<ABS>": "C:/sample/v66-run-inputs",
    "<YYYY-MM-DDTHH:MM:SSZ>": "2027-01-01T00:00:00Z",
    "<40 hex of the Hayes commit>": "0" * 40,
}
FETCH_MODULE: Final[str] = "hayes_verify.riskmvp_fetch"
RUN_MODULE: Final[str] = "hayes_verify.run_service_entry"
PARSERS: Final[dict[str, object]] = {
    FETCH_MODULE: fetch._parse_arguments,
    RUN_MODULE: entry._parse_arguments,
}
MISMATCH: Final[str] = "run --retained-set is not the fetch --out"
OVERLAP: Final[str] = "store root and retained set overlap"
PATH_SPELLING_SENTENCE: Final[str] = (
    "Fill each `<...>` with a forward-slash absolute path, quoted if it holds a space."
)
CWD_SENTENCE: Final[str] = (
    "Start both `!` lines from the repository root `C:/temp/standars/hayes-verify`, so that "
    "`./.venv/Scripts/python.exe` is this repository's interpreter (T-1-28)."
)
# An ISO-8601 date, optionally with a time and a Z or numeric offset (CR69-IN-03, T-71-16).
_INSTANT: Final[re.Pattern[str]] = re.compile(
    r"\d{4}-\d{2}-\d{2}(?:T[\d:.]+(?:Z|[+-]\d{2}:\d{2}))?"
)
# A `<...>` placeholder may hold spaces; it stays inside one token of the raw text.
_RAW_TOKEN: Final[re.Pattern[str]] = re.compile(r"(?:<[^<>]*>|[^\s<])+")


def _text(name: str) -> str:
    return (PACKAGE_DIR / name).read_bytes().decode("utf-8")


def _v66_text(name: str) -> str:
    return packet46.blob_at(REPO_ROOT, "HEAD", f"{V66_PACKAGE_DIR}/{name}").decode("utf-8")


def _flat(text: str) -> str:
    return " ".join(text.split())


# --- RFIX-02: the CLAUDE.md base ---------------------------------------------------------------


def _prefix_sha256(blob: bytes) -> str:
    return hashlib.sha256(blob[:CLAUDE_BASE_LENGTH]).hexdigest()


def claude_base_problems(blob: bytes) -> list[str]:
    """Each way the committed CLAUDE.md fails to start with the named base. Bytes appended after
    the base are allowed (Phase 73)."""
    if len(blob) < CLAUDE_BASE_LENGTH:
        return [f"CLAUDE.md: {len(blob)} bytes, the base needs {CLAUDE_BASE_LENGTH}"]
    if _prefix_sha256(blob) != CLAUDE_BASE_SHA256:
        return [f"CLAUDE.md: the first {CLAUDE_BASE_LENGTH} bytes are not the named base"]
    return []


def base_statement_problems(name: str, text: str) -> list[str]:
    """Each way `text` fails to name the base by length and sha256, or states a bare offset."""
    flat = _flat(text)
    problems = []
    if BASE_STATEMENT not in flat:
        problems.append(f"{name}: base statement missing")
    if BARE_OFFSET in flat:
        problems.append(f"{name}: bare byte offset")
    return problems


def pre_swap_copy_problems(path: str, source: str) -> list[str]:
    """R71-09 / CR70-IN-02: `CLAUDE_PRE_SWAP_COMMIT` is bound exactly once at module level, to a
    str constant equal to PRE_SWAP_COMMIT. Read by `ast`; nothing is imported or edited."""
    values = []
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign):
            targets, value = [node.target], node.value
        else:
            continue
        if any(isinstance(t, ast.Name) and t.id == "CLAUDE_PRE_SWAP_COMMIT" for t in targets):
            values.append(value.value if isinstance(value, ast.Constant) else None)
    if values != [PRE_SWAP_COMMIT]:
        return [f"{path}: CLAUDE_PRE_SWAP_COMMIT is not the pre-swap commit"]
    return []


def instant_problems(text: str) -> list[str]:
    """Each ISO-8601 date or instant shape in `text` (CR69-IN-03)."""
    return [f"instant-shaped text: {match.group(0)}" for match in _INSTANT.finditer(text)]


# --- RFIX-03: the two commands and the pair ----------------------------------------------------


def _command_lines(text: str) -> list[str]:
    return [line.rstrip("\r") for line in text.split("\n") if line.startswith("! ")]


def _parse_commands(text: str, samples: dict[str, str]) -> tuple[dict[str, object], list[str]]:
    """Module -> real parser result for each `!` line, and the problems found (copied from the
    v66 `command_problems`)."""
    parsed: dict[str, object] = {}
    problems = []
    modules = []
    for line in _command_lines(text):
        for placeholder, sample in samples.items():
            line = line.replace(placeholder, sample)
        argv = shlex.split(line[2:], posix=True)
        if argv[:2] != ["./.venv/Scripts/python.exe", "-m"] or len(argv) < 3:
            problems.append(f"not a venv `-m` command: {line}")
            continue
        module = argv[2]
        modules.append(module)
        parser = PARSERS.get(module)
        if parser is None:
            problems.append(f"unknown module: {module}")
            continue
        result = parser(argv[3:])
        if result is None:
            problems.append(f"does not parse: {module}")
        else:
            parsed[module] = result
    if sorted(modules) != sorted(PARSERS):
        problems.append(f"command modules are {modules}")
    return parsed, problems


def parsed_commands(text: str, samples: dict[str, str]) -> dict[str, object]:
    return _parse_commands(text, samples)[0]


def command_problems(text: str, samples: dict[str, str]) -> list[str]:
    return _parse_commands(text, samples)[1]


def _absolute(path: str) -> bool:
    """A drive and a root (or UNC); `ntpath.isabs` differs across 3.12 and 3.13."""
    return PureWindowsPath(path).is_absolute()


def retained_set_mismatch(fetch_out: str, retained_set: str) -> bool:
    """Case, separators, dots, spaces and prefixes normalised by the entry's own `path_key`
    (D71-02), lexically; nothing is resolved on disk (D70-06)."""
    return entry.path_key(fetch_out) != entry.path_key(retained_set)


def paths_overlap(a: str, b: str) -> bool:
    """One path is at or under the other, component-wise, by the entry's own normaliser."""
    return entry.paths_overlap(a, b)


def pair_problems(fetch_out: str, store_root: str, retained_set: str) -> list[str]:
    """Each way the fetch output, the run store root and the run retained set break D70-05."""
    problems = [
        f"not absolute: {path}"
        for path in (fetch_out, store_root, retained_set)
        if not _absolute(path)
    ]
    if problems:
        return problems
    if retained_set_mismatch(fetch_out, retained_set):
        problems.append(MISMATCH)
    if paths_overlap(store_root, retained_set):
        problems.append(OVERLAP)
    return problems


def package_pair_problems(text: str, samples: dict[str, str]) -> list[str]:
    """`pair_problems` over the values the real parsers return, never over raw text."""
    parsed = parsed_commands(text, samples)
    fetched, run = parsed.get(FETCH_MODULE), parsed.get(RUN_MODULE)
    if fetched is None or run is None:
        return ["the fetch or the run command does not parse"]
    if "retained_set" not in run:
        return ["run --retained-set missing"]
    out, _fixture_dir = fetched
    return pair_problems(str(out), run["store_root"], run["retained_set"])


def _flag_tokens(line: str) -> dict[str, str]:
    tokens = _RAW_TOKEN.findall(line[2:])
    return dict(zip(tokens[3::2], tokens[4::2], strict=False))


def _placeholder_of(token: str) -> str:
    return token[: token.index(">") + 1] if token.startswith("<") and ">" in token else ""


def placeholder_problems(text: str) -> list[str]:
    """Each way the raw command lines fail to keep `--out`, `--store-root` and the inputs on
    distinct placeholders, with `--retained-set` the fetch's `--out` (D70-05)."""
    lines = {}
    for line in _command_lines(text):
        tokens = _RAW_TOKEN.findall(line[2:])
        if len(tokens) < 3:
            return [f"command line too short: {line}"]
        if len(tokens[3:]) % 2 or any(not flag.startswith("--") for flag in tokens[3::2]):
            return [f"command line is not flag/value pairs: {line}"]
        lines[tokens[2]] = line
    if set(lines) != {FETCH_MODULE, RUN_MODULE}:
        return [f"command modules are {sorted(lines)}"]
    fetch_flags, run_flags = _flag_tokens(lines[FETCH_MODULE]), _flag_tokens(lines[RUN_MODULE])
    out = fetch_flags.get("--out", "")
    problems = []
    if out != f"{RETAINED_PARENT}/{RETAINED_LEAF}":
        problems.append(f"fetch --out is {out}")
    if run_flags.get("--store-root") != STORE_ROOT:
        problems.append(f"run --store-root is {run_flags.get('--store-root')}")
    if run_flags.get("--retained-set") != out:
        problems.append("run --retained-set is not the fetch --out token")
    if "<ABS NEW DIR>" in text:
        problems.append("<ABS NEW DIR> present")
    names = [
        _placeholder_of(out),
        _placeholder_of(run_flags.get("--store-root", "")),
        _placeholder_of(run_flags.get("--request", "")),
    ]
    if len(set(names)) != 3 or "" in names:
        problems.append(f"placeholders not distinct: {names}")
    elif len({COMMAND_SAMPLES.get(name) for name in names} - {None}) != 3:
        problems.append(f"samples not distinct: {names}")
    return problems


def label_problems(
    name: str, text: str, label: str = terminal.SYNTHETIC_CONTROLS_LABEL
) -> list[str]:
    """Each way `text` (named `name`) fails to carry a label naming the four controls synthetic."""
    problems = [f"{name}: label lacks {cid}" for cid in SYNTHETIC_IDS if cid not in label]
    if "synthetic" not in label:
        problems.append(f"{name}: label lacks the word synthetic")
    if label not in text:
        problems.append(f"{name}: label not carried verbatim")
    return problems


# --- load-bearing scaffolding ------------------------------------------------------------------


def _assert_load_bearing(
    capsys, name: str, helper, attribute: str, replacement, owner: object = THIS
) -> None:
    """Armed green, disarmed AssertionError, restored green; all in memory. `owner` is the
    module whose attribute is disarmed (this module unless a leg names the entry)."""
    original = getattr(owner, attribute)
    helper()
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(owner, attribute, replacement)
        with pytest.raises(AssertionError):
            helper()
    assert getattr(owner, attribute) is original
    with capsys.disabled():
        print(f"\nRED {name} AssertionError")
    helper()


def _swap_blob() -> bytes:
    return packet46.blob_at(REPO_ROOT, SWAP_COMMIT, "CLAUDE.md")


def _assert_planted_bases_refused(base: bytes) -> None:
    assert claude_base_problems(base) == []
    for offset in (100, CLAUDE_BASE_LENGTH - 1):
        flipped = base[:offset] + bytes([base[offset] ^ 0x01]) + base[offset + 1 :]
        assert claude_base_problems(flipped) != [], offset
    assert claude_base_problems(base[: CLAUDE_BASE_LENGTH - 1]) != []
    assert claude_base_problems(base + b"appended\n") == []


def _assert_planted_base_statements_refused() -> None:
    name = "CLAUDE_MD_AMENDMENT_DRAFT.md"
    flat = _flat(_text(name))
    assert BASE_STATEMENT in flat
    planted = flat.replace(BASE_STATEMENT, "appended to CLAUDE.md past byte 8091")
    assert base_statement_problems(name, planted) == [
        f"{name}: base statement missing",
        f"{name}: bare byte offset",
    ]
    v66 = _v66_text(name)
    assert base_statement_problems("v66", v66) == [
        "v66: base statement missing",
        "v66: bare byte offset",
    ]


def _planted_mismatch_text() -> str:
    text = _text("RUN_PACKAGE.md")
    good = f"--retained-set {RETAINED_PARENT}/{RETAINED_LEAF}"
    assert text.count(good) == 1
    return text.replace(good, f"--retained-set {INPUTS_DIR}/{RETAINED_LEAF}")


def _assert_planted_mismatch_refused() -> None:
    assert package_pair_problems(_planted_mismatch_text(), COMMAND_SAMPLES) == [MISMATCH]
    assert pair_problems("C:/a/out", "C:/b", "C:/a/other") == [MISMATCH]


OVERLAP_CASES: Final[tuple[tuple[str, str], ...]] = (
    ("C:/sample/r/retained", "C:/sample/r/retained"),
    ("C:/sample/r", "C:/sample/r/retained"),
    ("C:/sample/r/retained/inner", "C:/sample/r/retained"),
    ("c:\\SAMPLE\\r", "C:/sample/r/retained"),
)


def _assert_planted_overlaps_refused() -> None:
    for store_root, retained in OVERLAP_CASES:
        assert pair_problems(retained, store_root, retained) == [OVERLAP], store_root
    assert package_pair_problems(_v66_text("RUN_PACKAGE.md"), V66_COMMAND_SAMPLES) == [OVERLAP]


# --- tests -------------------------------------------------------------------------------------


def test_the_committed_claude_md_prefix_is_the_named_base() -> None:
    assert claude_base_problems(packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")) == []
    swap = _swap_blob()
    assert len(swap) == CLAUDE_BASE_LENGTH
    assert hashlib.sha256(swap).hexdigest() == CLAUDE_BASE_SHA256
    pre_swap = packet46.blob_at(REPO_ROOT, PRE_SWAP_COMMIT, "CLAUDE.md")
    assert len(pre_swap) == PRE_SWAP_LENGTH
    assert claude_base_problems(pre_swap) == [
        f"CLAUDE.md: the first {CLAUDE_BASE_LENGTH} bytes are not the named base"
    ]


def test_the_claude_md_base_check_is_load_bearing(capsys) -> None:
    base = _swap_blob()
    _assert_load_bearing(
        capsys,
        "test_the_claude_md_base_check_is_load_bearing",
        lambda: _assert_planted_bases_refused(base),
        "_prefix_sha256",
        lambda _blob: CLAUDE_BASE_SHA256,
    )


def test_the_amendment_draft_and_walkthrough_name_the_base_by_length_and_sha256() -> None:
    for name in ("CLAUDE_MD_AMENDMENT_DRAFT.md", "WALKTHROUGH.md"):
        assert base_statement_problems(name, _text(name)) == [], name
    assert BARE_OFFSET not in _flat(_text("RUN_PACKAGE.md"))


def test_the_base_statement_check_is_load_bearing(capsys) -> None:
    _assert_load_bearing(
        capsys,
        "test_the_base_statement_check_is_load_bearing",
        _assert_planted_base_statements_refused,
        "base_statement_problems",
        lambda *_: [],
    )


def test_the_amendment_draft_is_not_adopted() -> None:
    text = _text("CLAUDE_MD_AMENDMENT_DRAFT.md")
    assert text.split("\n")[0].rstrip("\r") == BANNER
    flat = _flat(text)
    for statement in (NOT_PART_STATEMENT, BASE_STATEMENT, UNAMENDED_STATEMENT, *UNBOUND_SLOTS):
        assert statement in flat, statement
    for name in WINDOW_NAMES:
        assert name not in text, name
    instants = [
        word
        for word in text.split()
        if len(word.strip("`\",.")) == 20 and word.strip("`\",.")[10::9] == "TZ"
    ]
    assert instants == []
    assert instant_problems(text) == []
    assert "docs/v67_run_package/RUN_PACKAGE.md" in text
    assert "RSA-" not in text


def test_the_fetch_and_run_commands_parse_under_the_real_argument_parsers() -> None:
    text = _text("RUN_PACKAGE.md")
    assert command_problems(text, COMMAND_SAMPLES) == []
    assert sum(line.startswith("! ") for line in text.split("\n")) == 2


def test_the_commands_use_distinct_placeholders_for_out_store_root_and_retained_set() -> None:
    text = _text("RUN_PACKAGE.md")
    assert placeholder_problems(text) == []
    assert len(set(COMMAND_SAMPLES.values())) == len(COMMAND_SAMPLES)
    assert placeholder_problems(text.replace(STORE_ROOT, RETAINED_PARENT)) != []


def test_the_pair_is_refused_when_the_retained_set_is_not_the_fetch_out() -> None:
    assert package_pair_problems(_text("RUN_PACKAGE.md"), COMMAND_SAMPLES) == []
    assert package_pair_problems(_planted_mismatch_text(), COMMAND_SAMPLES) == [MISMATCH]
    assert retained_set_mismatch("C:/S/x", "c:\\s\\x") is False
    assert pair_problems("C:/S/x", "C:/T", "c:\\s\\x") == []
    for relative in ("x/y", "/x", "C:x"):
        assert pair_problems("C:/a/out", "C:/b", relative) == [
            f"not absolute: {relative}"
        ], relative


def test_the_pair_is_refused_when_the_store_root_and_retained_set_overlap() -> None:
    for store_root, retained in OVERLAP_CASES:
        assert pair_problems(retained, store_root, retained) == [OVERLAP], store_root
    assert pair_problems("C:/sample/a/b", "C:/sample/ab", "C:/sample/a/b") == []
    assert paths_overlap("C:/sample/ab", "C:/sample/a/b") is False


def test_the_retained_set_clause_is_load_bearing(capsys) -> None:
    _assert_load_bearing(
        capsys,
        "test_the_retained_set_clause_is_load_bearing",
        _assert_planted_mismatch_refused,
        "retained_set_mismatch",
        lambda *_: False,
    )


def test_the_overlap_clause_is_load_bearing(capsys) -> None:
    _assert_load_bearing(
        capsys,
        "test_the_overlap_clause_is_load_bearing",
        _assert_planted_overlaps_refused,
        "paths_overlap",
        lambda *_: False,
    )


def test_the_v66_package_fails_the_v67_checks() -> None:
    v66_run_package = _v66_text("RUN_PACKAGE.md")
    assert package_pair_problems(v66_run_package, V66_COMMAND_SAMPLES) == [OVERLAP]
    assert placeholder_problems(v66_run_package) != []
    assert base_statement_problems("WALKTHROUGH.md", _v66_text("WALKTHROUGH.md")) != []


def test_each_output_labels_controls_030_052_062_075_synthetic() -> None:
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        assert label_problems(name, _text(name)) == [], name


def test_the_label_check_is_load_bearing() -> None:
    label = terminal.SYNTHETIC_CONTROLS_LABEL
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        text = _text(name)
        assert label in text, name
        assert label_problems(name, text.replace(label, "")) == [
            f"{name}: label not carried verbatim"
        ]
        for cid in SYNTHETIC_IDS:
            short = label.replace(cid, "EMS-CTRL-999")
            assert label_problems(name, text.replace(label, short), short) == [
                f"{name}: label lacks {cid}"
            ], cid


def test_the_run_package_states_the_assessment_package_stays_unlabelled() -> None:
    assert R69_01_SENTENCE in _text("RUN_PACKAGE.md")


# --- D71-02: the run service refuses an overlapping store root and retained set ----------------

_R: Final[str] = "C:/s/r/retained"
# (store_root, retained_set, overlap). Measured over the research prototype, Python 3.12.10. The
# `C:/s/r/.../retained` spelling is not a row: `...` strips to empty and is dropped, so it reports
# overlap, a fail-closed false positive (documented, never an expected-False case).
OVERLAP_TABLE: Final[tuple[tuple[str, str, bool], ...]] = (
    ("C:/s/r", _R, True),
    (_R, _R, True),
    ("C:/s/r/retained/inner", _R, True),
    ("c:\\S\\R", _R, True),
    ("C:/s/r.", _R, True),
    ("C:/s/r ", _R, True),
    ("//?/C:/s/r", _R, True),
    ("//./C:/s/r", _R, True),
    ("\\\\?\\C:\\s\\r", _R, True),
    ("C:/s/r/", _R, True),
    ("C:/s/x/../r", _R, True),
    ("C:/s/./r", _R, True),
    ("C://s//r", _R, True),
    ("//?/UNC/host/share/r", "//host/share/r/retained", True),
    ("//./UNC/host/share/r", "//host/share/r/retained", True),
    ("\\\\.\\UNC\\host\\share\\r", "//host/share/r/retained", True),
    ("C:/", _R, True),
    ("C:/s/r..", _R, True),
    ("C:/s/ab", "C:/s/a/b", False),
    ("C:/s/rx", _R, False),
    ("D:/s/r", _R, False),
    ("C:/s/r-store", "C:/s/r-retained", False),
    ("C:/s/\u017f", "C:/s/S/retained", True),
    ("C:/s/\u0131", "C:/s/I/retained", True),
    ("C:/s/\u00df", "C:/s/SS/retained", False),
    ("C:/s/\u1f80", "C:/s/\u1f88/retained", True),
    ("C:/s/\u1fb3", "C:/s/\u1fbc/retained", True),
)
TITLECASE_PARTNERS: Final[tuple[int, ...]] = (
    *range(0x1F80, 0x1F88),
    *range(0x1F90, 0x1F98),
    *range(0x1FA0, 0x1FA8),
    0x1FB3,
    0x1FC3,
    0x1FF3,
)
WIN32_SPELLING_ROWS: Final[tuple[str, ...]] = (
    "c:\\S\\R",
    "C:/s/r.",
    "C:/s/r ",
    "//?/C:/s/r",
    "//./C:/s/r",
    "\\\\?\\C:\\s\\r",
    "C:/s/r/",
    "C:/s/x/../r",
    "C:/s/./r",
    "C://s//r",
)


def _entry_function(name: str):
    """The entry's own function, or an AssertionError so a missing name is RED, never an error."""
    function = getattr(entry, name, None)
    assert callable(function), f"entry.{name} is missing"
    return function


def _assert_win32_rows_overlap() -> None:
    overlaps = _entry_function("paths_overlap")
    assert len(WIN32_SPELLING_ROWS) == 10
    for store_root in WIN32_SPELLING_ROWS:
        assert overlaps(store_root, _R) is True, store_root
        assert overlaps(_R, store_root) is True, store_root


def test_the_overlap_normaliser_treats_win32_equivalent_spellings_as_one_directory() -> None:
    """R72-07 (CR71-IN-05): U+017F and U+0131 fold as NTFS does, through upper case, so
    U+017F is `S` and U+0131 is `I`; every earlier row keeps its answer. CR72-IN-01 (Phase 82):
    the fold is one code point to one code point, so U+00DF (upper case `SS`) is kept and the
    U+00DF row does not overlap. CR82-CR-02 (Phase 82 gap plan 82-04): a code point whose upper
    case is longer takes its title case when that is one code point, so U+1F80 and U+1FB3
    overlap U+1F88 and U+1FBC (the last two rows)."""
    overlaps = _entry_function("paths_overlap")
    assert len(OVERLAP_TABLE) == 27
    for store_root, retained, expected in OVERLAP_TABLE:
        assert overlaps(store_root, retained) is expected, (store_root, retained)
        assert overlaps(retained, store_root) is expected, (retained, store_root)
        assert THIS.paths_overlap(store_root, retained) is expected, (store_root, retained)
        assert THIS.paths_overlap(retained, store_root) is expected, (retained, store_root)


def test_the_win32_spelling_normalisation_is_load_bearing(capsys) -> None:
    _entry_function("path_key")
    _assert_load_bearing(
        capsys,
        "test_the_win32_spelling_normalisation_is_load_bearing",
        _assert_win32_rows_overlap,
        "path_key",
        lambda path: tuple(PureWindowsPath(path).parts),
        owner=entry,
    )


def _assert_titlecase_partners_overlap() -> None:
    population = [
        cp
        for cp in range(0x110000)
        if len(chr(cp).upper()) > 1
        and len(chr(cp).title()) == 1
        and chr(cp).title() != chr(cp)
    ]
    assert population == list(TITLECASE_PARTNERS)
    assert len(TITLECASE_PARTNERS) == 27
    overlaps = _entry_function("paths_overlap")
    missed: list[str] = []
    for cp in TITLECASE_PARTNERS:
        c = chr(cp)
        first, second = "C:\\a" + c, "C:\\A" + c.title() + "\\x"
        if overlaps(first, second) is not True or overlaps(second, first) is not True:
            missed.append(f"U+{cp:04X}")
    assert missed == []


def _assert_sharp_s_kept() -> None:
    assert _entry_function("_fold")("\u00df") == "\u00df"
    assert _entry_function("paths_overlap")("C:/s/\u00df", "C:/s/SS/retained") is False


def test_every_titlecase_partner_folds_to_one_directory() -> None:
    _assert_titlecase_partners_overlap()
    _assert_sharp_s_kept()


def test_the_titlecase_fold_is_load_bearing(capsys) -> None:
    _entry_function("_fold")
    _assert_load_bearing(
        capsys,
        "test_the_titlecase_fold_is_load_bearing (titlecase partners)",
        _assert_titlecase_partners_overlap,
        "_fold",
        lambda name: "".join(c.upper() if len(c.upper()) == 1 else c for c in name),
        owner=entry,
    )
    _assert_load_bearing(
        capsys,
        "test_the_titlecase_fold_is_load_bearing (U+00DF kept)",
        _assert_sharp_s_kept,
        "_fold",
        lambda name: "".join(c.upper() if len(c.upper()) == 1 else c.title() for c in name),
        owner=entry,
    )


def _overlap_argv(tmp_path: Path, store_root: str, retained_set: str) -> list[str]:
    base = tmp_path / "absent"
    return [
        "--request", str(base / "request.json"),
        "--authorization", str(base / "authorization.json"),
        "--fixture-dir", str(base / "fixture"),
        "--store-root", store_root,
        "--repository-root", str(base / "repo"),
        "--now", "2027-01-01T00:00:00Z",
        "--hayes-commit", "0" * 40,
        "--retained-set", retained_set,
    ]  # fmt: skip


def _assert_overlap_refused(capsys, tmp_path: Path) -> None:
    run_main = _entry_function("main")
    capsys.readouterr()
    before = sorted(tmp_path.rglob("*"))
    retained = str(tmp_path / "absent" / "retained")
    overlapping = (
        retained,
        str(tmp_path / "absent"),
        retained + "/inner",
        retained + ".",
        retained + " ",
    )
    for store_root in overlapping:
        argv = _overlap_argv(tmp_path, store_root, retained)
        assert run_main(argv) == 35, store_root
        lines = capsys.readouterr().out.splitlines()
        assert len(lines) == 1, store_root
        assert json.loads(lines[0])["reason_code"] == "SVC_STORE_RETAINED_OVERLAP", store_root
    disjoint = _overlap_argv(tmp_path, str(tmp_path / "absent" / "store"), retained)
    assert run_main(disjoint) == 35
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0])["reason_code"] == "SVC_ARGUMENTS_REFUSED"
    assert sorted(tmp_path.rglob("*")) == before


def test_run_service_refuses_overlapping_store_and_retained_set(capsys, tmp_path) -> None:
    _assert_overlap_refused(capsys, tmp_path)


def test_overlap_refusal_is_load_bearing(capsys, tmp_path) -> None:
    _entry_function("_store_retained_overlap")
    _assert_load_bearing(
        capsys,
        "test_overlap_refusal_is_load_bearing",
        lambda: _assert_overlap_refused(capsys, tmp_path),
        "_store_retained_overlap",
        lambda parsed: False,
        owner=entry,
    )


# --- D72-09 (CR71-IN-06): one shared guard for main, run and replay (plan 72-04) ---------------


def _assert_run_overlap_refused(tmp_path: Path) -> None:
    """`entry.run` refuses a store root equal to, a parent of or a child of the retained set:
    SVC_STORE_RETAINED_OVERLAP, exit 35, and nothing is created under the case."""
    from test_run_service_entry import _case, _run

    store_root, repository_root = _case(tmp_path)
    case = store_root.parent
    before = sorted(case.rglob("*"))
    for retained in (store_root / "retained", store_root, case):
        envelope = _run(store_root, repository_root, retained_set_directory=retained)
        assert envelope.get("reason_code") == "SVC_STORE_RETAINED_OVERLAP", (retained, envelope)
        assert entry.exit_code_of(envelope) == 35, retained
    assert sorted(case.rglob("*")) == before


def _assert_replay_overlap_refused(tmp_path: Path) -> None:
    """`entry.replay` of a sealed fixture-only run with an overlapping retained set answers
    `(REPLAY_RECORDS_UNREADABLE,)` and reads nothing past the guard."""
    from test_run_service_authorization import VALID_AUTHORIZATION, VALID_REQUEST
    from test_run_service_entry import CLEAN_DIRECTORY, _case, _records, _run

    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope.get("terminal_state") == "SEALED", envelope
    found = entry.replay(
        envelope["run_id"],
        request=json.loads(json.dumps(VALID_REQUEST)),
        authorization=json.loads(json.dumps(VALID_AUTHORIZATION)),
        applicability_records=_records(),
        fixture_directory=CLEAN_DIRECTORY,
        store_root=store_root,
        repository_root=repository_root,
        retained_set_directory=store_root / "x",
    )
    assert found == (entry.REPLAY_RECORDS_UNREADABLE,), found


def test_run_refuses_overlapping_store_and_retained_set(tmp_path) -> None:
    """D72-09 (CR71-IN-06, T-72-29): `run` itself refuses, not only `main`."""
    _assert_run_overlap_refused(tmp_path)


def test_replay_refuses_overlapping_store_and_retained_set(tmp_path) -> None:
    """D72-09 (CR71-IN-06, T-72-30): `replay` itself refuses, reading nothing."""
    _assert_replay_overlap_refused(tmp_path)


def test_the_shared_overlap_guard_is_load_bearing_for_every_entry(capsys, tmp_path) -> None:
    """D72-09 (T-72-31): `_roots_overlap` disarmed in memory turns each entry's refusal RED
    with an AssertionError; restored, each refuses again."""
    _entry_function("_roots_overlap")
    for name, helper in (
        ("overlap_main", lambda: _assert_overlap_refused(capsys, tmp_path)),
        ("overlap_run", lambda: _assert_run_overlap_refused(tmp_path)),
        ("overlap_replay", lambda: _assert_replay_overlap_refused(tmp_path)),
    ):
        _assert_load_bearing(capsys, name, helper, "_roots_overlap", lambda *_a: False, owner=entry)


# --- D71-03, R71-09 and the not-asked package checks (plan 71-02) -------------------------------
# D71-03: the whole-file 8091-byte pin was replaced in 73-02 by the RAMD-01 pin below.

# --- RAMD-01: the prefix + adopted-suffix pin, rehearsed in memory (plan 73-01, D73-02) ---------


def claude_appended_problems(blob: bytes, suffix: bytes) -> list[str]:
    """RAMD-01: CLAUDE.md is the named 8091-byte base followed by exactly `suffix` (the one LF
    separator and the adopted wording). 73-02 replaces the D71-03 whole-file pin with this."""
    if len(blob) < CLAUDE_BASE_LENGTH:
        return [f"CLAUDE.md: {len(blob)} bytes, the base needs {CLAUDE_BASE_LENGTH}"]
    if _prefix_sha256(blob) != CLAUDE_BASE_SHA256:
        return [f"CLAUDE.md: the first {CLAUDE_BASE_LENGTH} bytes are not the named base"]
    if blob[CLAUDE_BASE_LENGTH:] != suffix:
        return ["CLAUDE.md: the bytes after the base are not the adopted wording"]
    return []


def adopted_suffix(record_text: str) -> bytes | None:
    """The bytes appended after the base for an RGATE-02 record: one LF, then its block."""
    block = wording_block(record_text)
    return None if block is None else b"\n" + block.encode("utf-8")


def _assert_planted_appends_refused(base: bytes, suffix: bytes) -> None:
    whole = base + suffix
    assert claude_appended_problems(whole, suffix) == []
    for offset in (100, CLAUDE_BASE_LENGTH - 1):
        flipped = whole[:offset] + bytes([whole[offset] ^ 0x01]) + whole[offset + 1 :]
        assert claude_appended_problems(flipped, suffix) != [], offset
    last = whole[:-1] + bytes([whole[-1] ^ 0x01])
    assert claude_appended_problems(last, suffix) != []
    assert claude_appended_problems(whole + b"\n", suffix) != []
    assert claude_appended_problems(base + suffix[1:], suffix) != []
    assert claude_appended_problems(base + suffix.replace(b"\n", b"\r\n"), suffix) != []
    assert claude_appended_problems(base, suffix) != []


def _rehearsal_suffix() -> bytes:
    return b"\n" + bind_gate_date(AMENDMENT_TEMPLATE, REHEARSAL_DATE).encode("utf-8")


def test_the_appended_claude_md_pin_refuses_every_plant_in_memory() -> None:
    base = _swap_blob()
    suffix = _rehearsal_suffix()
    _assert_planted_appends_refused(base, suffix)
    record = _rgate_answered("RGATE-02", "Adopt as shown", "none")
    assert adopted_suffix(record) == suffix
    assert adopted_suffix(record.split("\n\n    ", 1)[0]) is None


def test_the_appended_claude_md_pin_is_load_bearing(capsys) -> None:
    base = _swap_blob()
    suffix = _rehearsal_suffix()
    _assert_load_bearing(
        capsys,
        "test_the_appended_claude_md_pin_is_load_bearing",
        lambda: _assert_planted_appends_refused(base, suffix),
        "claude_appended_problems",
        lambda *_a: [],
    )


# --- RAMD-01 at HEAD: the base plus the adopted wording (plan 73-02, replaces D71-03) ----------

WORDING73_RECORD = (
    ".planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/"
    "73-CHECKPOINT-WORDING.md"
)


def _adopted_head_suffix() -> bytes | None:
    """The suffix from the committed RGATE-02 record's wording block; never a literal."""
    return adopted_suffix(packet46.blob_at(REPO_ROOT, "HEAD", WORDING73_RECORD).decode("utf-8"))


def test_head_claude_md_is_the_base_followed_by_the_adopted_wording() -> None:
    """RAMD-01 (D73-02): CLAUDE.md at HEAD is the 8091-byte base, one LF and the adopted
    wording, byte for byte; replaces the D71-03 whole-file pin in the plan that appends."""
    head = packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")
    suffix = _adopted_head_suffix()
    assert suffix is not None
    assert claude_appended_problems(head, suffix) == []


def test_the_adopted_suffix_pin_is_load_bearing(capsys) -> None:
    suffix = _adopted_head_suffix()
    assert suffix is not None
    base = _swap_blob()
    _assert_load_bearing(
        capsys,
        "test_the_adopted_suffix_pin_is_load_bearing",
        lambda: _assert_planted_appends_refused(base, suffix),
        "claude_appended_problems",
        lambda *_a: [],
    )


def _git_text(*args: str) -> str:
    code, out = packet46._run_git(str(REPO_ROOT), *args)
    assert code == 0, args
    return out.decode("utf-8")


def test_the_pre_swap_commit_is_the_swap_parent_and_every_copy_equals_it() -> None:
    assert _git_text("rev-parse", f"{SWAP_COMMIT}^").strip() == PRE_SWAP_COMMIT
    history = _git_text("rev-list", "HEAD").split()
    assert SWAP_COMMIT in history
    assert PRE_SWAP_COMMIT in history
    for path in PRE_SWAP_COPIES:
        source = packet46.blob_at(REPO_ROOT, "HEAD", path).decode("utf-8")
        assert pre_swap_copy_problems(path, source) == [], path
        planted = source.replace(PRE_SWAP_COMMIT, "f" * 40)
        assert planted != source, path
        assert pre_swap_copy_problems(path, planted) == [
            f"{path}: CLAUDE_PRE_SWAP_COMMIT is not the pre-swap commit"
        ], path


def _assert_planted_instants_refused() -> None:
    assert instant_problems(_text("CLAUDE_MD_AMENDMENT_DRAFT.md")) == []
    for planted, shape in (
        ("window (2027-01-01T00:00:00Z) open", "2027-01-01T00:00:00Z"),
        ("at 2027-01-01T00:00:00.5+00:00 only", "2027-01-01T00:00:00.5+00:00"),
        ("on 2027-01-01 only", "2027-01-01"),
    ):
        assert instant_problems(planted) == [f"instant-shaped text: {shape}"], planted


def test_the_no_instant_check_catches_every_iso_8601_shape(capsys) -> None:
    _assert_load_bearing(
        capsys,
        "test_the_no_instant_check_catches_every_iso_8601_shape",
        _assert_planted_instants_refused,
        "instant_problems",
        lambda _text: [],
    )


def _assert_synthetic_word_refused() -> None:
    label = terminal.SYNTHETIC_CONTROLS_LABEL
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        short = label.replace("synthetic", "placeholder")
        assert label_problems(name, _text(name).replace(label, short), short) == [
            f"{name}: label lacks the word synthetic"
        ], name


def test_the_synthetic_label_branch_is_load_bearing(capsys) -> None:
    original = THIS.label_problems

    def blind(name, text, label=terminal.SYNTHETIC_CONTROLS_LABEL):
        return [p for p in original(name, text, label) if "the word synthetic" not in p]

    _assert_load_bearing(
        capsys,
        "test_the_synthetic_label_branch_is_load_bearing",
        _assert_synthetic_word_refused,
        "label_problems",
        blind,
    )


def test_the_synthetic_label_ids_match_control_slots() -> None:
    derived = sorted(
        cid
        for cid, slots in collectors.CONTROL_SLOTS.items()
        if any(shape == collectors.NO_REAL_EXEMPLAR for _slot, shape in slots)
    )
    assert derived == ["EMS-CTRL-030", "EMS-CTRL-052", "EMS-CTRL-062", "EMS-CTRL-075"]
    assert derived == EXPECTED_SYNTHETIC_IDS
    assert derived == list(SYNTHETIC_IDS)
    for cid in derived:
        assert cid in terminal.SYNTHETIC_CONTROLS_LABEL, cid


def _run_package_lines() -> tuple[str, str, str]:
    text = _text("RUN_PACKAGE.md")
    fetch_line, run_line = _command_lines(text)
    return text, fetch_line, run_line


def test_a_malformed_command_line_is_a_named_problem() -> None:
    text, _fetch_line, run_line = _run_package_lines()
    assert placeholder_problems(text.replace(run_line, "! x")) == ["command line too short: ! x"]
    module = f"-m {RUN_MODULE} "
    stray = run_line.replace(module, f"{module}stray ", 1)
    assert stray != run_line
    assert placeholder_problems(text.replace(run_line, stray)) == [
        f"command line is not flag/value pairs: {stray}"
    ]
    odd = run_line + " --extra"
    assert placeholder_problems(text.replace(run_line, odd)) == [
        f"command line is not flag/value pairs: {odd}"
    ]


def test_each_placeholder_clause_is_load_bearing() -> None:
    text = _text("RUN_PACKAGE.md")
    retained_set = f"--retained-set {RETAINED_PARENT}/{RETAINED_LEAF}"
    store = f"--store-root {STORE_ROOT}"
    request = f"--request {INPUTS_DIR}/RUN_REQUEST.json"
    assert (text.count(retained_set), text.count(store), text.count(request)) == (1, 1, 1)
    assert placeholder_problems(text) == []
    assert placeholder_problems(text.replace(RETAINED_LEAF, "other-leaf")) == [
        f"fetch --out is {RETAINED_PARENT}/other-leaf"
    ]
    assert placeholder_problems(text.replace(store, f"{store}/x")) == [
        f"run --store-root is {STORE_ROOT}/x"
    ]
    assert placeholder_problems(text.replace(retained_set, f"{retained_set}/x")) == [
        "run --retained-set is not the fetch --out token"
    ]
    assert placeholder_problems(text + "\n<ABS NEW DIR>\n") == ["<ABS NEW DIR> present"]
    shared = text.replace(request, f"--request {STORE_ROOT}/RUN_REQUEST.json")
    assert placeholder_problems(shared) == [
        f"placeholders not distinct: ['{RETAINED_PARENT}', '{STORE_ROOT}', '{STORE_ROOT}']"
    ]
    same = dict(COMMAND_SAMPLES)
    same[STORE_ROOT] = same[RETAINED_PARENT]
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(THIS, "COMMAND_SAMPLES", same)
        assert placeholder_problems(text) == [
            f"samples not distinct: ['{RETAINED_PARENT}', '{STORE_ROOT}', '{INPUTS_DIR}']"
        ]
    assert placeholder_problems(text) == []


def test_each_base_statement_clause_is_load_bearing() -> None:
    name = "CLAUDE_MD_AMENDMENT_DRAFT.md"
    flat = _flat(_text(name))
    assert base_statement_problems(name, flat) == []
    assert base_statement_problems(name, flat.replace(BASE_STATEMENT, "")) == [
        f"{name}: base statement missing"
    ]
    assert base_statement_problems(name, f"{flat} past byte 8091") == [f"{name}: bare byte offset"]


def test_the_run_package_names_the_run_service_overlap_refusal() -> None:
    code = entry.SVC_STORE_RETAINED_OVERLAP
    assert code == "SVC_STORE_RETAINED_OVERLAP"
    run_package = _flat(_text("RUN_PACKAGE.md"))
    assert code in run_package
    assert code in _flat(_text("WALKTHROUGH.md"))
    assert "the values you substitute are not checked by that test" in run_package
    assert "The pair is checked by `tests/test_v67_run_package.py`: it refuses" not in run_package


def test_the_package_states_the_working_directory_and_path_spelling() -> None:
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        flat = _flat(_text(name))
        assert PATH_SPELLING_SENTENCE in flat, name
        assert CWD_SENTENCE in flat, name


# --- RPKG-01 (D72-05, D72-06): the two drafts, each copied value proven at HEAD (plan 72-08) ---

RSA_V67_ID: Final[str] = "RSA-V67-RISKMVP-42AA362C"
RSA_V66_ID: Final[str] = "RSA-V66-RISKMVP-42AA362C"
PROFILE_PATH = "docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json"
REQUEST_DRAFT: Final[str] = "RUN_REQUEST_DRAFT.json"
AUTHORIZATION_DRAFT: Final[str] = "RUN_AUTHORIZATION_DRAFT.json"
REQUEST_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_request.schema.json"
AUTH_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_authorization.schema.json"
CONTROL_COUNT: Final[int] = 21


def _draft_bytes(name: str) -> bytes | None:
    """The draft bytes as committed at HEAD (CR72-IN-08), never from the working tree, or None
    when HEAD holds no such draft, so a missing draft is an AssertionError in the test, never an
    OSError."""
    try:
        return packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/" + name)
    except OSError:
        return None


def _draft(name: str) -> dict:
    data = _draft_bytes(name)
    assert data is not None, f"{name} is missing"
    return json.loads(data.decode("utf-8"))


def _v66_draft(name: str) -> dict:
    return json.loads(_v66_text(name))


def _schema(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _profile_blob() -> bytes:
    return packet46.blob_at(REPO_ROOT, "HEAD", PROFILE_PATH)


def request_proof_problems(request: dict, profile_blob: bytes) -> list[str]:
    """Each copied request value that no longer matches the code at HEAD (D72-06), one problem
    per clause. A value that fails is a STOP for the developer, never a silent update."""
    problems = []
    digest = request.get("profile_digest")
    if digest != hashlib.sha256(profile_blob).hexdigest():
        problems.append("profile_digest is not the sha256 of the HEAD profile blob")
    if digest != request_contract.APPROVED_PROFILE_DIGEST:
        problems.append("profile_digest is not APPROVED_PROFILE_DIGEST")
    pin = request.get("ems_authority_pin")
    pin = pin if isinstance(pin, dict) else {}
    pin_values = (pin.get("ems_commit"), pin.get("authority_path"), pin.get("authority_blob"))
    if pin_values != tuple(request_contract.EMS_PIN_2_0_3):
        problems.append("ems_authority_pin is not EMS_PIN_2_0_3")
    ids = request.get("control_ids")
    if not isinstance(ids, list) or len(ids) != CONTROL_COUNT:
        problems.append(f"control_ids are not {CONTROL_COUNT}")
    if ids != list(request_contract.APPROVED_CONTROL_IDS):
        problems.append("control_ids are not APPROVED_CONTROL_IDS")
    if request.get("commit_sha") != fetch.COMMIT_SHA:
        problems.append("commit_sha is not the fetch's COMMIT_SHA")
    if request.get("target_repository") != _v66_draft(REQUEST_DRAFT)["target_repository"]:
        problems.append("target_repository is not the v66 target")
    if request.get("run_authorization_id") != RSA_V67_ID:
        problems.append("run_authorization_id is not the v6.7 id")
    errors = list(Draft202012Validator(_schema(REQUEST_SCHEMA_PATH)).iter_errors(request))
    if errors:
        problems.append(f"schema errors: {[error.message for error in errors]}")
    if request_contract.check_request(request) is not None:
        problems.append("check_request refuses the request")
    if request_contract.check_profile_and_control_set(request) is not None:
        problems.append("check_profile_and_control_set refuses the request")
    return problems


def _assert_request_proved(request: dict, profile_blob: bytes) -> None:
    assert request_proof_problems(request, profile_blob) == []


def _one_hex_off(digest: str) -> str:
    return digest[:-1] + ("0" if digest[-1] != "0" else "1")


def test_the_v67_request_draft_is_proven_against_head() -> None:
    request = _draft(REQUEST_DRAFT)
    _assert_request_proved(request, _profile_blob())
    assert RSA_V67_ID == entry.V67_RUN_AUTHORIZATION_ID
    v66 = _v66_draft(REQUEST_DRAFT)
    assert v66["run_authorization_id"] == RSA_V66_ID
    assert request == {**v66, "run_authorization_id": RSA_V67_ID}
    v66_bytes = _v66_text(REQUEST_DRAFT).encode("utf-8")
    assert v66_bytes.count(RSA_V66_ID.encode()) == 1
    assert _draft_bytes(REQUEST_DRAFT) == v66_bytes.replace(
        RSA_V66_ID.encode(), RSA_V67_ID.encode()
    )


def test_the_v67_authorization_draft_validates_under_the_derived_schema_only() -> None:
    authorization = _draft(AUTHORIZATION_DRAFT)
    original = _schema(AUTH_SCHEMA_PATH)
    assert authorization_problems(authorization, original) == []
    assert Draft202012Validator(derived_schema(original)).is_valid(authorization)
    for name in WINDOW_NAMES:
        assert name not in authorization, name
    v66 = _v66_draft(AUTHORIZATION_DRAFT)
    assert v66["authorization_id"] == RSA_V66_ID
    assert authorization == {**v66, "authorization_id": RSA_V67_ID}
    v66_bytes = _v66_text(AUTHORIZATION_DRAFT).encode("utf-8")
    assert _draft_bytes(AUTHORIZATION_DRAFT) == v66_bytes.replace(
        RSA_V66_ID.encode(), RSA_V67_ID.encode()
    )


def test_the_request_proof_is_load_bearing(capsys) -> None:
    request = _draft(REQUEST_DRAFT)
    blob = _profile_blob()
    _assert_request_proved(request, blob)
    pin = dict(request["ems_authority_pin"])
    pin["ems_commit"] = "f" * 40
    plants = (
        ("digest", {**request, "profile_digest": _one_hex_off(request["profile_digest"])}),
        ("control_ids", {**request, "control_ids": request["control_ids"][:20]}),
        ("ems_commit", {**request, "ems_authority_pin": pin}),
    )
    for plant, planted in plants:
        assert request_proof_problems(planted, blob) != [], plant
        with pytest.raises(AssertionError) as caught:
            _assert_request_proved(planted, blob)
        with capsys.disabled():
            print(f"\nRED request_proof_{plant} {type(caught.value).__name__}")
    _assert_request_proved(request, blob)


# --- Phase 82, CR72-IN-08 (CLRS-01): the drafts are proven as committed at HEAD --------------


def _head_draft_bytes(draft: str) -> bytes:
    return packet46.blob_at(REPO_ROOT, "HEAD", "docs/v67_run_package/" + draft)


def _raise_os_error(*_arguments: object) -> bytes:
    raise OSError("planted: git cat-file exited 128")


def test_a_working_tree_only_draft_change_does_not_pass(tmp_path: Path, monkeypatch) -> None:
    head_request = _head_draft_bytes(REQUEST_DRAFT)
    request = json.loads(head_request.decode("utf-8"))
    planted = {**request, "profile_digest": _one_hex_off(request["profile_digest"])}
    altered = json.dumps(planted, indent=2).encode("utf-8")
    assert request_proof_problems(json.loads(altered), _profile_blob()) != []
    (tmp_path / REQUEST_DRAFT).write_bytes(altered)
    (tmp_path / AUTHORIZATION_DRAFT).write_bytes(_head_draft_bytes(AUTHORIZATION_DRAFT))
    monkeypatch.setattr(THIS, "PACKAGE_DIR", tmp_path)
    assert request_proof_problems(_draft(REQUEST_DRAFT), _profile_blob()) == []
    assert _draft_bytes(REQUEST_DRAFT) == head_request
    monkeypatch.setattr(packet46, "blob_at", _raise_os_error)
    assert _draft_bytes(REQUEST_DRAFT) is None
    with pytest.raises(AssertionError):
        _draft(REQUEST_DRAFT)


# --- RPKG-01 (D72-07): the package describes the consumption record (plan 72-08) -------------

# The record path is read from the store's constant, never folded from literals (v6.7 sweep
# rule (a)).
RECORD_PATH_TEXT: Final[str] = ".planning/" + store.V67_CONSUMPTION_RECORD_NAME
RECORD_WRITE_STATEMENT: Final[str] = (
    f"The run service writes the consumption record `{RECORD_PATH_TEXT}` in this repository "
    f"once, for a run under `{RSA_V67_ID}` only (R72-E1), at the run's consumption point, after "
    "the input checks and before any target read, whatever the outcome; a start refused earlier "
    "writes none."
)
RECORD_REFUSAL_STATEMENT: Final[str] = (
    "Once the record exists, a new start is refused with "
    f"`{entry.SVC_CONSUMPTION_RECORD_EXISTS}` (exit 35), while a resume of the same run is still "
    "answered from its stored files (R72-03)."
)
CLOSE_REFUSAL_STATEMENT: Final[str] = (
    "Once a v6.7 close marker exists, a new start is refused with "
    f"`{entry.SVC_AUTHORIZATION_EXPIRED}` (exit 35)."
)
FETCH_STATEMENT: Final[str] = (
    f"The fetch refuses with `{fetch.FETCH_CONSUMPTION_RECORD_EXISTS}` once the record exists and "
    f"with `{fetch.FETCH_AUTHORIZATION_EXPIRED}` once a v6.7 close marker exists (exit "
    f"{fetch.EXIT_REFUSED}); until the run starts, it may be repeated (D72-03)."
)
COMMITTED_STATEMENT: Final[str] = "The record is committed in Phase 74."
CONSUMPTION_STATEMENTS: Final[tuple[str, ...]] = (
    RECORD_WRITE_STATEMENT,
    RECORD_REFUSAL_STATEMENT,
    CLOSE_REFUSAL_STATEMENT,
    FETCH_STATEMENT,
    COMMITTED_STATEMENT,
)
CONSUMED_STATEMENT: Final[str] = (
    "The first run start under this authorization writes the consumption record "
    f"`{RECORD_PATH_TEXT}`; once it exists no new run starts and the fetch refuses."
)
EXPIRY_STATEMENT: Final[str] = (
    "The authorization is consumed by the first run started under it, whatever its outcome, and "
    "expires at the close of milestone v6.7, used or not."
)
FETCH_ONCE_STATEMENT: Final[str] = (
    "The instruction is to run the fetch once (start ruling Q1); a repeat is allowed only until "
    "the run starts."
)
STALE_PHASE_72: Final[str] = "in Phase 72"


def consumption_statement_problems(name: str, text: str) -> list[str]:
    """One problem per consumption statement `text` (named `name`) does not carry (D72-07)."""
    flat = _flat(text)
    return [
        f"{name}: consumption statement {index} missing"
        for index, statement in enumerate(CONSUMPTION_STATEMENTS)
        if statement not in flat
    ]


def _assert_statements_present(name: str, text: str) -> None:
    assert consumption_statement_problems(name, text) == []


def test_the_package_describes_the_v67_consumption_record() -> None:
    assert store.V67_CONSUMPTION_RECORD_NAME in RECORD_PATH_TEXT
    assert fetch.EXIT_REFUSED == 3
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        _assert_statements_present(name, _text(name))
    assert FETCH_ONCE_STATEMENT in _flat(_text("WALKTHROUGH.md"))
    amendment = _text("CLAUDE_MD_AMENDMENT_DRAFT.md")
    flat = _flat(amendment)
    assert CONSUMED_STATEMENT in flat
    assert EXPIRY_STATEMENT in flat
    assert "the milestone that adopts this amendment" not in flat
    assert "RSA-" not in amendment
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md", "CLAUDE_MD_AMENDMENT_DRAFT.md"):
        assert STALE_PHASE_72 not in _flat(_text(name)), name


def test_each_consumption_statement_is_load_bearing(capsys) -> None:
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        flat = _flat(_text(name))
        _assert_statements_present(name, flat)
        for index, statement in enumerate(CONSUMPTION_STATEMENTS):
            assert flat.count(statement) >= 1, (name, index)
            without = flat.replace(statement, "")
            assert consumption_statement_problems(name, without) == [
                f"{name}: consumption statement {index} missing"
            ], (name, index)
    flat = _flat(_text("RUN_PACKAGE.md"))
    without_first = flat.replace(CONSUMPTION_STATEMENTS[0], "")
    with pytest.raises(AssertionError) as caught:
        _assert_statements_present("RUN_PACKAGE.md", without_first)
    with capsys.disabled():
        print(f"\nRED consumption_statements {type(caught.value).__name__}")
    _assert_statements_present("RUN_PACKAGE.md", flat)
