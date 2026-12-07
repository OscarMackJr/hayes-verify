"""D5DIS-01: the v6.7 evidence-origin disclosure record is derived from the committed fixture.

D75-01: each of the 21 v6.7 controls' evidence origin is re-derived from three in-repo inputs, the
committed fixture manifest, `run_service_retained.WORKFLOW_SLOTS` and
`demo3_control_collectors.CONTROL_SLOTS`, all read or imported and none retyped. The derived map
must equal the record's table. Q7 ruled "Disclose + label per control (Recommended)"; Q11 ruled
"Named list governs (Recommended)", so the synthetic-fixture count is the 14 controls Q7 names.

D75-02: the test reads only in-repo files and has no skip leg. The cross-check against the real
retained set belongs to the Phase 78 render (Q10).

D75-03: the v6.7 records stay byte-unchanged against the v6.7 close commit and against HEAD. The
disclosure is a new record, never an edit of a v6.7 one.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo5_disclosure_record.py
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
from collections import Counter
from collections.abc import Callable
from pathlib import Path
from typing import Final

from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import demo3_control_evaluators as evaluators
from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MANIFEST_PATH: Final[Path] = REPO_ROOT / "tests" / "demo3_run_fixtures" / "clean" / "manifest.json"
PHASE_DIRECTORY: Final[Path] = REPO_ROOT / ".planning" / "phases" / "75-disclosure-semantics-gate"
RECORD_PATH: Final[Path] = PHASE_DIRECTORY / "75-DISCLOSURE-v67-evidence-origin.md"
RULINGS_PATH: Final[Path] = REPO_ROOT / ".planning" / "v7.0-MILESTONE-START-RULINGS.md"

TARGET_FETCHED: Final[str] = "target-fetched"
SYNTHETIC_FIXTURE: Final[str] = "synthetic fixture"
SUPPLIED_PLACEHOLDER: Final[str] = "supplied placeholder"
MIXED: Final[str] = "mixed"
ORIGIN_LABELS: Final[tuple[str, ...]] = (
    TARGET_FETCHED,
    SYNTHETIC_FIXTURE,
    SUPPLIED_PLACEHOLDER,
    MIXED,
)
SYNTHETIC_ISSUER: Final[str] = "FIXTURE_SYNTHETIC"
SYNTHETIC_SOURCE_PREFIX: Final[str] = "fixture:synthetic/"

OUTCOME_TOKENS: Final[tuple[str, ...]] = ("PASS", "FAIL", "HUMAN_REVIEW_REQUIRED", "UNSUPPORTED")
EXPECTED_OUTCOME_COUNTS: Final[dict[str, int]] = {
    "PASS": 10,
    "HUMAN_REVIEW_REQUIRED": 5,
    "UNSUPPORTED": 5,
    "FAIL": 1,
}
OUTCOME_LINE: Final[str] = (
    "with outcomes PASS 10, HUMAN_REVIEW_REQUIRED 5, UNSUPPORTED 5 and FAIL 1"
)
STATEMENT_SENTENCE: Final[str] = (
    "The PASS and HUMAN_REVIEW_REQUIRED results this record lists for the synthetic-fixture "
    "controls describe the committed fixture tests/demo3_run_fixtures/clean/manifest.json, "
    "not RiskMVP."
)

ROW_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^\| (EMS-CTRL-\d{3}) \| ("
    + "|".join(OUTCOME_TOKENS)
    + r") \| ("
    + "|".join(re.escape(label) for label in ORIGIN_LABELS)
    + r") \| [^|]+ \|$",
    flags=re.MULTILINE,
)
DATE_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Date:\*\* \d{4}-\d{2}-\d{2}$", flags=re.MULTILINE
)
COUNT_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Synthetic-fixture controls:\*\* (\d+)$", flags=re.MULTILINE
)

V67_CLOSE_COMMIT: Final[str] = "a52080b2b5111858245a337e41a000018cba3614"


def _git(args: list[str]) -> tuple[int, str]:
    """The real runner: git in the repository root, stdout decoded as UTF-8."""
    completed = subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, check=False)
    return completed.returncode, completed.stdout.decode("utf-8", errors="replace")


def _tracked_at_head(relative: str) -> bool:
    returncode, stdout = _git(["ls-tree", "--name-only", "HEAD", "--", relative])
    return returncode == 0 and bool(stdout.strip())


V67_DIRECTORY_PATHSPECS: Final[tuple[str, ...]] = (
    ".planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba",
    ".planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651",
    ".planning/phases/72-amended-package-second-run-refusal-full-suite",
    ".planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go",
    ".planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome",
    ".planning/phases/74.1-workflow-blob-selection-amend-r68-04-inserted",
    "docs/v67_run_package",
)
V67_FILE_PATHSPECS: Final[tuple[str, ...]] = (
    ".planning/v6.7-MILESTONE-START-RULINGS.md",
    ".planning/v6.7-CLOSE-RULINGS.md",
    ".planning/v6.7-DISPATCH-RULE.md",
    ".planning/v6.7-DISPATCH-CHECK.py.txt",
    ".planning/v6.7-SHORT-ROUTE-PROPOSAL.md",
    ".planning/milestones/v6.7-REQUIREMENTS.md",
    ".planning/milestones/v6.7-ROADMAP.md",
    ".planning/v6.6-MILESTONE-START-RULINGS.md",
    "src/hayes_verify/run_service_terminal.py",
)
V67_RECORD_PATHSPEC: Final[str] = ".planning/" + store.V67_CONSUMPTION_RECORD_NAME
V67_MARKER_PATHSPECS: Final[tuple[str, ...]] = tuple(
    relative for relative in store.V67_CLOSE_MARKER_RELATIVE_PATHS if _tracked_at_head(relative)
)
V67_PATHSPECS: Final[tuple[str, ...]] = (
    *V67_DIRECTORY_PATHSPECS,
    *V67_FILE_PATHSPECS,
    V67_RECORD_PATHSPEC,
    *V67_MARKER_PATHSPECS,
)

# Built from fragments, so no single string constant in this module holds a needle.
FOREIGN_NEEDLES: Final[tuple[str, ...]] = ("v67" + "-run", "C" + ":/", "retained" + "-parent")
SKIP_NAMES: Final[frozenset[str]] = frozenset({"skip", "skipif", "importorskip"})

RunGit = Callable[[list[str]], tuple[int, str]]


# ---------------------------------------------------------------------------------------------
# Pure functions
# ---------------------------------------------------------------------------------------------


def derive_origins(manifest: dict, control_slots: dict, workflow_slots: tuple) -> dict[str, str]:
    """Each control's evidence origin, from the fixture manifest and the two slot constants."""
    placeholders = {
        entry["control_id"]
        for entry in manifest["supplied"]
        if entry.get("provenance", {}).get("issuer") == SYNTHETIC_ISSUER
    }
    for control_id in sorted(placeholders):
        if control_id not in control_slots:
            raise ValueError(f"supplied control {control_id} is not in the control slots")
    record_slots: set[str] = set()
    for record in manifest["records"]:
        if not str(record["source"]).startswith(SYNTHETIC_SOURCE_PREFIX):
            raise ValueError(
                f"record {record['slot_id']} source {record['source']!r} is not synthetic"
            )
        record_slots.add(record["slot_id"])
    slots_of: dict[str, tuple[str, ...]] = {
        control_id: tuple(pair[0] for pair in pairs)
        for control_id, pairs in control_slots.items()
        if control_id not in placeholders
    }
    mapped = {slot for slots in slots_of.values() for slot in slots}
    for slot in sorted(record_slots - mapped):
        raise ValueError(f"manifest slot {slot} maps to no control")
    workflow = set(workflow_slots)
    derived: dict[str, str] = {}
    for control_id in sorted(control_slots):
        if control_id in placeholders:
            derived[control_id] = SUPPLIED_PLACEHOLDER
            continue
        slots = slots_of[control_id]
        if not slots:
            raise ValueError(f"control {control_id} has no slots")
        for slot in slots:
            if slot not in record_slots:
                raise ValueError(f"control {control_id} slot {slot} is not in the manifest")
        fetched = sum(1 for slot in slots if slot in workflow)
        if fetched == len(slots):
            derived[control_id] = TARGET_FETCHED
        elif fetched:
            derived[control_id] = MIXED
        else:
            derived[control_id] = SYNTHETIC_FIXTURE
    return derived


def record_rows(record_text: str) -> tuple[dict[str, tuple[str, str]], list[str]]:
    """The table rows by control, as (outcome, origin), and one problem per duplicate control."""
    rows: dict[str, tuple[str, str]] = {}
    problems: list[str] = []
    for control_id, outcome, origin in ROW_PATTERN.findall(record_text):
        if control_id in rows:
            problems.append(f"{control_id} has more than one row")
            continue
        rows[control_id] = (outcome, origin)
    return rows, problems


def _joined(suffixes: list[str]) -> str:
    if len(suffixes) <= 1:
        return "".join(suffixes)
    return ", ".join(suffixes[:-1]) + " and " + suffixes[-1]


def q7_phrase(pass_ids: list[str], hrr_ids: list[str]) -> str:
    """The Q7 question's wording for the given PASS and HUMAN_REVIEW_REQUIRED controls."""
    pass_suffixes = sorted(control_id[-3:] for control_id in pass_ids)
    hrr_suffixes = sorted(control_id[-3:] for control_id in hrr_ids)
    return (
        f"PASS results for {_joined(pass_suffixes)}, and its HUMAN_REVIEW_REQUIRED results "
        f"for {_joined(hrr_suffixes)}"
    )


def _normalised(text: str) -> str:
    return " ".join(text.split())


def disclosure_problems(record_text: str, derived: dict[str, str], rulings_text: str) -> list[str]:
    """Pure: one problem string per way the record disagrees with the derivation or the rulings."""
    problems: list[str] = []
    if not DATE_PATTERN.search(record_text):
        problems.append("the **Date:** YYYY-MM-DD line is absent")
    rows, duplicates = record_rows(record_text)
    problems.extend(duplicates)
    missing = sorted(set(derived) - set(rows))
    phantom = sorted(set(rows) - set(derived))
    if missing:
        problems.append(f"controls missing from the record: {missing}")
    if phantom:
        problems.append(f"phantom controls in the record: {phantom}")
    for control_id in sorted(set(rows) & set(derived)):
        origin = rows[control_id][1]
        if origin != derived[control_id]:
            problems.append(
                f"{control_id} origin {origin!r} is not the derived {derived[control_id]!r}"
            )
    synthetic_count = sum(1 for origin in derived.values() if origin == SYNTHETIC_FIXTURE)
    counts = COUNT_PATTERN.findall(record_text)
    if len(counts) != 1:
        problems.append(f"{len(counts)} synthetic-fixture count lines; exactly one is required")
    elif int(counts[0]) != synthetic_count:
        problems.append(f"the stated count {counts[0]} is not the derived {synthetic_count}")
    if _normalised(STATEMENT_SENTENCE) not in _normalised(record_text):
        problems.append("the statement sentence is absent")
    synthetic_rows = {
        control_id: outcome
        for control_id, (outcome, origin) in rows.items()
        if origin == SYNTHETIC_FIXTURE
    }
    pass_ids = [cid for cid, outcome in synthetic_rows.items() if outcome == "PASS"]
    hrr_ids = [cid for cid, outcome in synthetic_rows.items() if outcome == "HUMAN_REVIEW_REQUIRED"]
    phrase = q7_phrase(pass_ids, hrr_ids)
    if phrase not in _normalised(rulings_text):
        problems.append(f"the Q7 question text does not hold {phrase!r}")
    if OUTCOME_LINE not in _normalised(rulings_text):
        problems.append("the rulings text does not hold the measured outcome line")
    outcome_counts = dict(Counter(outcome for outcome, _origin in rows.values()))
    if outcome_counts != EXPECTED_OUTCOME_COUNTS:
        problems.append(f"outcome counts {outcome_counts} are not {EXPECTED_OUTCOME_COUNTS}")
    for control_id in sorted(evaluators.RECORDED_REASONS):
        if control_id in rows and rows[control_id][0] != "UNSUPPORTED":
            problems.append(f"{control_id} has a recorded reason but is not UNSUPPORTED")
    for control_id, outcome in sorted(synthetic_rows.items()):
        if outcome not in ("PASS", "HUMAN_REVIEW_REQUIRED"):
            problems.append(f"synthetic-fixture {control_id} outcome {outcome} is not listed by Q7")
    return problems


def v67_unchanged_problems(pathspecs: tuple[str, ...], run_git: RunGit) -> list[str]:
    """Pure over the injected runner: each pathspec tracked, and no diff at HEAD or in the tree."""
    problems: list[str] = []
    for pathspec in pathspecs:
        _returncode, stdout = run_git(["ls-files", "--", pathspec])
        if not stdout.strip():
            problems.append(f"pathspec {pathspec} matches no tracked file")
    returncode, _stdout = run_git(["diff", "--quiet", V67_CLOSE_COMMIT, "HEAD", "--", *pathspecs])
    if returncode != 0:
        problems.append(f"the v6.7 records differ between {V67_CLOSE_COMMIT} and HEAD")
    returncode, _stdout = run_git(["diff", "--quiet", "HEAD", "--", *pathspecs])
    if returncode != 0:
        problems.append("the v6.7 records differ between HEAD and the working tree")
    return problems


def foreign_read_problems(source_text: str) -> list[str]:
    """A string constant naming an out-of-repo root, or a skip leg, in a Python source."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(source_text)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            for needle in FOREIGN_NEEDLES:
                if needle in node.value:
                    problems.append(f"line {node.lineno}: a string holds {needle!r}")
        if isinstance(node, ast.Attribute) and node.attr in SKIP_NAMES:
            problems.append(f"line {node.lineno}: a {node.attr} leg")
        if isinstance(node, ast.Name) and node.id in SKIP_NAMES:
            problems.append(f"line {node.lineno}: a {node.id} leg")
    return problems


# ---------------------------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------------------------


def _manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def _derived() -> dict[str, str]:
    return derive_origins(_manifest(), collectors.CONTROL_SLOTS, retained.WORKFLOW_SLOTS)


def _record_text() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _rulings_text() -> str:
    return RULINGS_PATH.read_text(encoding="utf-8")


def _ids(*suffixes: str) -> set[str]:
    return {"EMS-CTRL-" + suffix for suffix in suffixes}


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def test_the_committed_fixture_derives_the_pre_registered_split() -> None:
    manifest = _manifest()
    assert len(manifest["records"]) == 20
    assert all(r["source"].startswith(SYNTHETIC_SOURCE_PREFIX) for r in manifest["records"])
    assert sorted(s["control_id"] for s in manifest["supplied"]) == sorted(
        _ids("030", "052", "062", "075")
    )
    assert retained.WORKFLOW_SLOTS == (
        "S033_WORKFLOW_BLOB",
        "S039_WORKFLOW_BLOB",
        "S042_WORKFLOW_BLOB",
    )
    assert len(collectors.CONTROL_SLOTS) == 21
    derived = _derived()
    assert len(derived) == 21
    by_origin: dict[str, set[str]] = {label: set() for label in ORIGIN_LABELS}
    for control_id, origin in derived.items():
        by_origin[origin].add(control_id)
    assert {label: len(ids) for label, ids in by_origin.items()} == {
        TARGET_FETCHED: 2,
        SYNTHETIC_FIXTURE: 14,
        SUPPLIED_PLACEHOLDER: 4,
        MIXED: 1,
    }
    assert by_origin[SYNTHETIC_FIXTURE] == _ids(
        "009",
        "010",
        "011",
        "012",
        "013",
        "014",
        "015",
        "017",
        "018",
        "019",
        "020",
        "021",
        "022",
        "079",
    )
    assert by_origin[TARGET_FETCHED] == _ids("033", "042")
    assert by_origin[MIXED] == _ids("039")
    assert by_origin[SUPPLIED_PLACEHOLDER] == _ids("030", "052", "062", "075")


def test_the_disclosure_record_matches_the_committed_fixture() -> None:
    assert disclosure_problems(_record_text(), _derived(), _rulings_text()) == []


def test_the_v67_records_are_byte_unchanged() -> None:
    assert V67_MARKER_PATHSPECS, "no close-marker path is tracked at HEAD"
    assert any(marker in V67_PATHSPECS for marker in store.V67_CLOSE_MARKER_RELATIVE_PATHS)
    assert v67_unchanged_problems(V67_PATHSPECS, _git) == []


def _row_line(record_text: str, control_id: str) -> str:
    [line] = [line for line in record_text.splitlines() if line.startswith(f"| {control_id} |")]
    return line


def test_the_disclosure_check_is_load_bearing() -> None:
    original = _record_text()
    derived = _derived()
    rulings = _rulings_text()
    assert disclosure_problems(original, derived, rulings) == []

    row_009 = _row_line(original, "EMS-CTRL-009")
    row_042 = _row_line(original, "EMS-CTRL-042")
    row_079 = _row_line(original, "EMS-CTRL-079")
    [count_line] = COUNT_PATTERN.finditer(original)
    [date_line] = DATE_PATTERN.finditer(original)
    statement_start = original.index("The PASS and HUMAN_REVIEW_REQUIRED results this record")
    statement_end = original.index("not RiskMVP.", statement_start) + len("not RiskMVP.")
    mutations = {
        "009 moved": (
            original.replace(
                row_009, row_009.replace(f"| {SYNTHETIC_FIXTURE} |", f"| {TARGET_FETCHED} |")
            ),
            "EMS-CTRL-009 origin",
        ),
        "042 dropped": (original.replace(row_042 + "\n", ""), "controls missing"),
        "phantom 099": (
            original.replace(
                row_079 + "\n",
                row_079 + "\n| EMS-CTRL-099 | PASS | synthetic fixture | S099_PLANTED |\n",
            ),
            "phantom controls",
        ),
        "count changed": (
            original.replace(count_line.group(0), "**Synthetic-fixture controls:** 15"),
            "the stated count",
        ),
        "statement removed": (
            original[:statement_start] + original[statement_end:],
            "statement sentence",
        ),
        "date removed": (original.replace(date_line.group(0) + "\n", ""), "**Date:**"),
    }
    for name, (mutated, expected) in mutations.items():
        assert mutated != original, name
        problems = disclosure_problems(mutated, derived, rulings)
        assert problems, name
        assert any(expected in problem for problem in problems), (name, problems)


def test_the_derivation_is_load_bearing() -> None:
    manifest = _manifest()
    without_environments = {
        **manifest,
        "records": [r for r in manifest["records"] if r["slot_id"] != "S039_ENVIRONMENTS"],
    }
    assert len(without_environments["records"]) == len(manifest["records"]) - 1
    try:
        derive_origins(without_environments, collectors.CONTROL_SLOTS, retained.WORKFLOW_SLOTS)
    except ValueError as exc:
        assert "S039_ENVIRONMENTS" in str(exc)
    else:
        raise AssertionError("a manifest without S039_ENVIRONMENTS derived without error")

    first = manifest["records"][0]
    retyped_source = "fixture:retained/" + first["source"][len(SYNTHETIC_SOURCE_PREFIX) :]
    reprefixed = {**manifest, "records": [{**first, "source": retyped_source}]}
    reprefixed["records"].extend(manifest["records"][1:])
    try:
        derive_origins(reprefixed, collectors.CONTROL_SLOTS, retained.WORKFLOW_SLOTS)
    except ValueError as exc:
        assert "is not synthetic" in str(exc)
    else:
        raise AssertionError("a re-prefixed record source derived without error")

    workflow_pair = [
        pair for pair in collectors.CONTROL_SLOTS["EMS-CTRL-039"] if pair[0] == "S039_WORKFLOW_BLOB"
    ]
    assert len(workflow_pair) == 1
    narrowed = {**collectors.CONTROL_SLOTS, "EMS-CTRL-039": tuple(workflow_pair)}
    derived = derive_origins(without_environments, narrowed, retained.WORKFLOW_SLOTS)
    assert derived["EMS-CTRL-039"] == TARGET_FETCHED
    assert _derived()["EMS-CTRL-039"] == MIXED


def test_the_v67_byte_check_is_load_bearing() -> None:
    def diff_fails(args: list[str]) -> tuple[int, str]:
        if args[0] == "diff":
            return 1, ""
        return 0, "tracked\n"

    def one_pathspec_untracked(args: list[str]) -> tuple[int, str]:
        if args[0] == "ls-files" and args[-1] == V67_PATHSPECS[0]:
            return 0, ""
        if args[0] == "ls-files":
            return 0, "tracked\n"
        return 0, ""

    diff_problems = v67_unchanged_problems(V67_PATHSPECS, diff_fails)
    assert len(diff_problems) == 2, diff_problems
    assert any(V67_CLOSE_COMMIT in problem for problem in diff_problems)
    assert any("working tree" in problem for problem in diff_problems)
    untracked_problems = v67_unchanged_problems(V67_PATHSPECS, one_pathspec_untracked)
    assert untracked_problems == [f"pathspec {V67_PATHSPECS[0]} matches no tracked file"]


def _planted_store_source() -> str:
    return "PLANTED = " + repr("C:" + "/temp/v67" + "-run/store") + "\n"


def test_the_disclosure_test_reads_only_in_repo_inputs() -> None:
    own_source = Path(__file__).read_text(encoding="utf-8")
    assert foreign_read_problems(own_source) == []
    planted = foreign_read_problems(_planted_store_source())
    assert len(planted) == 2, planted
    planted_skip = foreign_read_problems("import pytest\npytest." + "skip" + "('planted')\n")
    assert len(planted_skip) == 1, planted_skip


# ---------------------------------------------------------------------------------------------
# Phase 76 plan 01: the Phase 75 review debt (75-REVIEW.md WR-02..06, IN-01, IN-02, IN-06, IN-10)
# ---------------------------------------------------------------------------------------------

RESEARCH_PATH: Final[Path] = REPO_ROOT / ".planning" / "research" / "v7.0" / "RESEARCH.md"

# WR-02: the v6.7 outcome of each non-synthetic control, pinned to in-repo sources that are not
# the disclosure record. `.planning/research/v7.0/RESEARCH.md` section 1.2 (Measured v6.7 values)
# gives the FAIL row `ARTIFACT_NOT_OBSERVED (042)` and the five UNSUPPORTED codes
# (OWNER_ISSUED_RECORD_ONLY 030 and 052, SHAPE_UNKNOWN 062, EMS_ISSUED_RECORD_ONLY 075,
# CTRL_033_UNSUPPORTED_BY_DESIGN_RULED 033). `.planning/v7.0-MILESTONE-START-RULINGS.md` gives
# the outcome line PASS 10, which is the nine synthetic PASS controls Q7 names plus 039.
EXPECTED_NON_SYNTHETIC_OUTCOMES: Final[dict[str, str]] = {
    "EMS-CTRL-030": "UNSUPPORTED",
    "EMS-CTRL-033": "UNSUPPORTED",
    "EMS-CTRL-039": "PASS",
    "EMS-CTRL-042": "FAIL",
    "EMS-CTRL-052": "UNSUPPORTED",
    "EMS-CTRL-062": "UNSUPPORTED",
    "EMS-CTRL-075": "UNSUPPORTED",
}
RESEARCH_FAIL_ROW: Final[str] = "ARTIFACT_NOT_OBSERVED (042)"

# IN-02: the three inputs the derivation reads at HEAD, pinned byte-unchanged since the v6.7 close.
V67_DERIVATION_INPUT_PATHSPECS: Final[tuple[str, ...]] = (
    MANIFEST_PATH.relative_to(REPO_ROOT).as_posix(),
    "src/hayes_verify/demo3_control_collectors.py",
    "src/hayes_verify/run_service_retained.py",
)

SKIP_LIKE_NAMES: Final[frozenset[str]] = SKIP_NAMES | frozenset({"xfail", "exit"})
DRIVE_ROOT_PATTERN: Final[re.Pattern[str]] = re.compile(r"^[A-Za-z]:[\\/]")
BACKSLASH_DRIVE: Final[str] = "C" + ":" + "\\"
DOT_DOT_SEGMENT: Final[re.Pattern[str]] = re.compile(r"(?:^|[\\/])\.\.(?:[\\/]|$)")


def non_synthetic_outcome_problems(record_text: str, research_text: str) -> list[str]:
    """WR-02: each non-synthetic control's record outcome equals the pinned map, and the
    research text still holds the FAIL row the map's 042 value comes from."""
    rows, _duplicates = record_rows(record_text)
    problems: list[str] = []
    for control_id, expected in sorted(EXPECTED_NON_SYNTHETIC_OUTCOMES.items()):
        if control_id not in rows:
            problems.append(f"{control_id} has no row")
        elif rows[control_id][0] != expected:
            problems.append(f"{control_id} outcome {rows[control_id][0]} is not {expected}")
    if RESEARCH_FAIL_ROW not in research_text:
        problems.append(f"the research text does not hold {RESEARCH_FAIL_ROW!r}")
    return problems


def malformed_row_problems(record_text: str) -> list[str]:
    """WR-03: every line that opens a control row must be a well-formed row."""
    return [
        f"malformed control row: {line!r}"
        for line in record_text.splitlines()
        if line.startswith("| EMS-CTRL-") and not ROW_PATTERN.fullmatch(line)
    ]


def close_marker_problems(run_git: RunGit) -> list[str]:
    """WR-04: each close marker tracked at the v6.7 close commit is in the checked set."""
    problems: list[str] = []
    for relative in store.V67_CLOSE_MARKER_RELATIVE_PATHS:
        _returncode, stdout = run_git(["ls-tree", "--name-only", V67_CLOSE_COMMIT, "--", relative])
        if stdout.strip() and relative not in V67_MARKER_PATHSPECS:
            problems.append(
                f"close marker {relative} is tracked at {V67_CLOSE_COMMIT} but not checked"
            )
    return problems


def skip_like_problems(source_text: str) -> list[str]:
    """WR-06: a skip, skipif, importorskip, xfail or exit leg in a Python source."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(source_text)):
        if isinstance(node, ast.Attribute) and node.attr in SKIP_LIKE_NAMES:
            problems.append(f"line {node.lineno}: a {node.attr} leg")
        if isinstance(node, ast.Name) and node.id in SKIP_LIKE_NAMES:
            problems.append(f"line {node.lineno}: a {node.id} leg")
    return problems


def drive_root_problems(source_text: str) -> list[str]:
    """IN-10: a string constant naming a drive root (either slash) or a `..` path segment."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(source_text)):
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            continue
        value = node.value
        if (
            DRIVE_ROOT_PATTERN.match(value)
            or BACKSLASH_DRIVE in value
            or DOT_DOT_SEGMENT.search(value)
        ):
            problems.append(f"line {node.lineno}: a string names a drive root or a parent path")
    return problems


def _research_text() -> str:
    return RESEARCH_PATH.read_text(encoding="utf-8")


def _set_outcome(record_text: str, control_id: str, outcome: str) -> str:
    row = _row_line(record_text, control_id)
    current = row.split(" | ")[1]
    return record_text.replace(row, row.replace(f"| {current} |", f"| {outcome} |", 1))


def test_the_non_synthetic_outcomes_are_pinned_to_an_in_repo_source() -> None:
    record = _record_text()
    research = _research_text()
    assert non_synthetic_outcome_problems(record, research) == []
    swapped = _set_outcome(_set_outcome(record, "EMS-CTRL-039", "FAIL"), "EMS-CTRL-042", "PASS")
    assert swapped != record
    assert disclosure_problems(swapped, _derived(), _rulings_text()) == []
    problems = non_synthetic_outcome_problems(swapped, research)
    assert len(problems) == 2, problems
    assert any("EMS-CTRL-039" in problem for problem in problems), problems
    assert any("EMS-CTRL-042" in problem for problem in problems), problems
    unsourced = research.replace(RESEARCH_FAIL_ROW, "")
    assert unsourced != research
    assert non_synthetic_outcome_problems(record, unsourced) != []


def test_the_disclosure_record_has_no_malformed_control_row() -> None:
    record = _record_text()
    assert malformed_row_problems(record) == []
    row_009 = _row_line(record, "EMS-CTRL-009")
    for extra in (
        "| EMS-CTRL-009 | PASS | target fetched | S009 |",
        "| EMS-CTRL-009 | PASS | synthetic fixture | S009 | extra |",
    ):
        planted = record.replace(row_009, row_009 + "\n" + extra)
        assert planted != record
        assert record_rows(planted)[1] == []
        problems = malformed_row_problems(planted)
        assert len(problems) == 1 and repr(extra) in problems[0], problems


def test_every_close_marker_tracked_at_the_v67_close_is_still_checked() -> None:
    assert close_marker_problems(_git) == []
    archived = [
        relative
        for relative in store.V67_CLOSE_MARKER_RELATIVE_PATHS
        if relative not in V67_MARKER_PATHSPECS
    ]
    assert archived, "every close marker is already checked"

    def archived_only(args: list[str]) -> tuple[int, str]:
        if args[:3] == ["ls-tree", "--name-only", V67_CLOSE_COMMIT] and args[-1] in archived:
            return 0, args[-1] + "\n"
        return 0, ""

    problems = close_marker_problems(archived_only)
    assert len(problems) == len(archived), problems
    assert all(any(relative in problem for problem in problems) for relative in archived)


def _planted_sources() -> dict[str, str]:
    return {
        "xfail": "import pytest\n@pytest.mark." + "xfail" + "\ndef test_x():\n    pass\n",
        "exit": "import pytest\ndef test_x():\n    pytest." + "exit" + "('planted')\n",
    }


def test_the_disclosure_tests_have_no_skip_like_leg() -> None:
    for name in (
        "test_demo5_disclosure_record.py",
        "test_demo5_semantics_checkpoint.py",
        "test_demo5_semantics_draft.py",
    ):
        source = (REPO_ROOT / "tests" / name).read_text(encoding="utf-8")
        assert skip_like_problems(source) == [], name
    for name, source in _planted_sources().items():
        assert foreign_read_problems(source) == [], name
        problems = skip_like_problems(source)
        assert len(problems) == 1 and name in problems[0], problems


def test_a_control_with_no_slots_is_refused() -> None:
    planted = {**collectors.CONTROL_SLOTS, "EMS-CTRL-999": ()}
    try:
        derive_origins(_manifest(), planted, retained.WORKFLOW_SLOTS)
    except ValueError as exc:
        assert "EMS-CTRL-999" in str(exc) and "no slots" in str(exc)
    else:
        raise AssertionError("a control with no slots derived an origin")
    assert len(_derived()) == 21


def test_the_derivation_inputs_are_byte_unchanged_since_v67() -> None:
    expected = {
        MANIFEST_PATH.relative_to(REPO_ROOT).as_posix(),
        "src/hayes_verify/demo3_control_collectors.py",
        "src/hayes_verify/run_service_retained.py",
    }
    assert set(V67_DERIVATION_INPUT_PATHSPECS) == expected
    assert v67_unchanged_problems(V67_DERIVATION_INPUT_PATHSPECS, _git) == []


def _branch_mutations() -> dict[str, tuple[str, str, str]]:
    """IN-06: (record text, rulings text, the expected message fragment) per planted branch."""
    record = _record_text()
    rulings = _rulings_text()
    row_009 = _row_line(record, "EMS-CTRL-009")
    assert OUTCOME_LINE in rulings
    q7_lead = "PASS results for "
    assert q7_lead in _normalised(rulings)
    return {
        "Q7 phrase broken": (
            record,
            rulings.replace("PASS results for", "PASS results about"),
            "the Q7 question text",
        ),
        "outcome count off": (
            _set_outcome(record, "EMS-CTRL-042", "PASS"),
            rulings,
            "outcome counts",
        ),
        "rulings outcome line removed": (
            record,
            rulings.replace(OUTCOME_LINE, ""),
            "measured outcome line",
        ),
        "recorded reason not UNSUPPORTED": (
            _set_outcome(record, "EMS-CTRL-030", "PASS"),
            rulings,
            "EMS-CTRL-030 has a recorded reason but is not UNSUPPORTED",
        ),
        "duplicate row": (
            record.replace(row_009, row_009 + "\n" + row_009),
            rulings,
            "EMS-CTRL-009 has more than one row",
        ),
    }


def test_each_disclosure_branch_is_load_bearing() -> None:
    record = _record_text()
    rulings = _rulings_text()
    derived = _derived()
    assert disclosure_problems(record, derived, rulings) == []
    mutations = _branch_mutations()
    assert len(mutations) == 5
    for name, (mutated, mutated_rulings, expected) in mutations.items():
        assert (mutated, mutated_rulings) != (record, rulings), name
        problems = disclosure_problems(mutated, derived, mutated_rulings)
        assert any(expected in problem for problem in problems), (name, problems)
    duplicated = mutations["duplicate row"][0]
    assert record_rows(duplicated)[1] == ["EMS-CTRL-009 has more than one row"]


def _planted_root_sources() -> dict[str, str]:
    back = "\\"
    return {
        "backslash drive": "PLANTED = " + repr("C" + ":" + back + "temp" + back + "v67-out") + "\n",
        "lower-case drive": "PLANTED = " + repr("d" + ":" + "/x") + "\n",
        "dot-dot segment": "PLANTED = " + repr("data/" + "." + "./outside") + "\n",
    }


def test_the_foreign_read_sweep_covers_backslash_and_drive_roots() -> None:
    own_source = Path(__file__).read_text(encoding="utf-8")
    assert drive_root_problems(own_source) == []
    for name, source in _planted_root_sources().items():
        assert foreign_read_problems(source) == [], name
        problems = drive_root_problems(source)
        assert len(problems) == 1, (name, problems)
