"""Phase 69: the two blocking gate records, GATE-02, and the Phase 69 seam (DGATE-01, D69-03).

* DGATE-01 / SC4 (CLAUDE.md § Human checkpoints): the owner-approval record
  `69-CHECKPOINT-OWNER.md` (plan 69-12) and the go/no-go record `69-CHECKPOINT-GONOGO.md`
  (plan 69-13) are written only by the orchestrator from the developer's answer in its own
  AskUserQuestion. Each is present (an absent record fails, CR69-WR-02) and in the 69-09 record
  form: a `# ` title, a `**Source.** ` paragraph naming the orchestrator's own AskUserQuestion,
  one `## ` section with the question and options lines equal to the pinned constants, a
  non-empty quoted selection and a free-text line, each prefix exactly once, neither the other
  gate's question nor an agent-pick or auto-approval marker. The two are separate files, and a
  go/no-go record without an owner record fails. The check is load-bearing over in-memory
  answered forms of every option and seven in-memory mutations; nothing is written to disk.
* D69-03: GATE-02 (`docs/demo3/RUN_REQUEST_RULING_RECORD.json`) is byte-identical and still
  `NO_RUN_AUTHORIZED`.
* R69-02 / SC5: the dispatch rule's Phase 69 seam equals the ruled one-line form, and every
  Phase 69 plan's `files_modified` path outside `.planning/` lies inside it, with no CLAUDE.md,
  no `.gitignore` and no new run_service module.

The question and option constants are the `#### EXACT gate-questions` lines of 69-09-PLAN.md
after their `NAME: ` prefix; 69-12 and 69-13 ask exactly these. Only the two record paths below
are read as gate records; other Phase 69 ruling files are not gate records.
"""

from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Final

import pytest

THIS = sys.modules[__name__]
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PH69: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "69-run-package-final-suite-gates-owner-approval-and-go-no-go"
)
OWNER_RECORD_PATH: Final[Path] = PH69 / "69-CHECKPOINT-OWNER.md"
GONOGO_RECORD_PATH: Final[Path] = PH69 / "69-CHECKPOINT-GONOGO.md"
RULING_BLOBS: Final[dict[Path, tuple[str, str]]] = {
    OWNER_RECORD_PATH: (
        "bc00f8ef1a2b248a9ea47a509029109a046adce4",
        "b4fec691fc3b2364bf6343afa8a5d47f4e2eec13",
    ),
    GONOGO_RECORD_PATH: (
        "24dbfe1c27f4b6e29e485a3111f2b7cc99030314",
        "22b260eb2bd332a67039ea07deca5ddca74abf2f",
    ),
}
PH69_FIRST_COMMIT: Final[str] = "dfa8c9f310c532a2a9a57a08f8d0cd2007057e61"
PH69_LAST_COMMIT: Final[str] = "1bf392af26240e662261109b80031240a9663c62"
O3_PROBLEM: Final[str] = "O3 'Go' without the owner selection 'Approve the run package'"
GATE_02_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "RUN_REQUEST_RULING_RECORD.json"
GATE_02_SHA256: Final[str] = "38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0"
RULE_PATH: Final[Path] = REPO_ROOT / ".planning" / "v6.6-DISPATCH-RULE.md"

OWNER_QUESTION: Final[str] = (
    "Owner approval (DGATE-01). The Phase 69 run package in docs/v66_run_package/ drafts one "
    "later run against https://github.com/oscarmackjr-twg/RiskMVP at "
    "42aa362c76980a934fbaa470e603b48c7ef4b0b7 under the 2.0.3 profile and its 21 controls: a "
    "run request, an RSA-V66-RISKMVP-42AA362C authorization draft with its window unset, the "
    "exact ! fetch and run commands, a CLAUDE.md amendment drafted and not adopted, and a "
    "walkthrough. Controls 030, 052, 062 and 075 are labelled synthetic. The final six-shard "
    "suite is recorded in 69-COMPARE.md. As owner of the target repository, do you approve this "
    "package for a run in a later milestone? Approval applies nothing and authorizes no run in "
    "v6.6; GATE-02's NO_RUN_AUTHORIZED stands. Options are agent-prepared."
)
OWNER_OPTIONS: Final[str] = "`Approve the run package`; `Do not approve`."
GONOGO_QUESTION: Final[str] = (
    "Go/no-go (DGATE-01). Your owner-approval answer is recorded in 69-CHECKPOINT-OWNER.md. Go "
    "means a later milestone may open for the one run, with the drafted CLAUDE.md amendment "
    "appended then, the RSA- window filled by you and both ! commands run by you. No-go means no "
    "run is prepared further. Milestone v6.6 ends at this record whatever the answer, and no "
    "run, fetch or network access happens in v6.6. Go or no-go? Options are agent-prepared."
)
GONOGO_OPTIONS: Final[str] = "`Go`; `No-go`."

PHASE_69_SEAM_HEADING: Final[str] = "## Seam -- Phase 69"
PHASE_69_SEAM_EXISTING: Final[str] = (
    "- existing: `tests/suite_shards.json`, `src/hayes_verify/run_service_terminal.py`, "
    "`schemas/run_service_terminal_record.schema.json`, "
    "`docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `tests/test_ems_v2_output_regen.py`, "
    "`tests/test_run_service_terminal.py`, `tests/test_run_service_terminal_gates.py`, "
    "`tests/test_run_service_entry.py`, `tests/test_run_service_replay.py`, "
    "`tests/test_run_service_resume.py`, `tests/test_run_service_crash_matrix.py`, "
    "`tests/test_run_service_retained_seal.py`, `tests/test_run_service_command.py`, "
    "`tests/test_run_service_duplicate.py`, `tests/test_run_service_ledger.py`"
)
PHASE_69_SEAM_NEW: Final[str] = (
    "- new: `docs/v66_run_package/RUN_REQUEST_DRAFT.json`, "
    "`docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json`, "
    "`docs/v66_run_package/RUN_PACKAGE.md`, "
    "`docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`, "
    "`docs/v66_run_package/WALKTHROUGH.md`, `tests/test_v66_run_package.py`, "
    "`tests/test_v66_gate_records.py`, `tests/test_riskmvp_fetch.py`, "
    "`src/hayes_verify/riskmvp_fetch.py`"
)

TITLE_PREFIX: Final[str] = "# "
SECTION_PREFIX: Final[str] = "## "
SOURCE_PREFIX: Final[str] = "**Source.** "
SOURCE_NAMES: Final[str] = "the orchestrator's own AskUserQuestion"
Q_PREFIX: Final[str] = "**Question (verbatim):** "
O_PREFIX: Final[str] = "**Options offered, in order:** "
S_PREFIX: Final[str] = "**Selected (verbatim):** "
N_PREFIX: Final[str] = "**Free-text notes (verbatim):** "
FIELD_PREFIXES: Final[tuple[str, ...]] = (Q_PREFIX, O_PREFIX, S_PREFIX, N_PREFIX)
MARKERS: Final[tuple[str, ...]] = ("agent pick", "auto-approv")


def _first(lines: list[str], prefix: str) -> str | None:
    found = [line for line in lines if line.startswith(prefix)]
    return found[0] if found else None


def _source_paragraph(lines: list[str]) -> str:
    starts = [index for index, line in enumerate(lines) if line.startswith(SOURCE_PREFIX)]
    paragraph: list[str] = []
    for line in lines[starts[0] :] if starts else []:
        if not line.strip():
            break
        paragraph.append(line)
    return "\n".join(paragraph)


def gate_record_problems(
    text: str, question: str, options: str, other_question: str
) -> list[str]:
    """The 69-09 record-form predicates; an empty list means the record is well formed."""
    lines = text.split("\n")
    problems: list[str] = []
    titles = [line for line in lines if line.startswith(TITLE_PREFIX)]
    first = next((line for line in lines if line.strip()), "")
    if len(titles) != 1 or not first.startswith(TITLE_PREFIX):
        problems.append(f"G1 {len(titles)} title lines, or the title is not the first line")
    sources = sum(1 for line in lines if line.startswith(SOURCE_PREFIX))
    if sources != 1 or SOURCE_NAMES not in _source_paragraph(lines):
        problems.append(f"G2 {sources} Source paragraphs, or it does not name {SOURCE_NAMES}")
    sections = sum(1 for line in lines if line.startswith(SECTION_PREFIX))
    if sections != 1:
        problems.append(f"G3 {sections} '## ' sections")
    counts = [sum(1 for line in lines if line.startswith(p)) for p in FIELD_PREFIXES]
    if counts != [1, 1, 1, 1]:
        problems.append(f"G4 field prefix counts {counts}, each must be 1")
    if _first(lines, Q_PREFIX) != f'{Q_PREFIX}"{question}"':
        problems.append("G5 the question line differs from the pinned question")
    if _first(lines, O_PREFIX) != f"{O_PREFIX}{options}":
        problems.append("G6 the options line differs from the pinned options")
    selected = _first(lines, S_PREFIX)
    raw = "" if selected is None else selected[len(S_PREFIX) :]
    if len(raw) < 3 or raw[0] != '"' or raw[-1] != '"' or not raw[1:-1].strip():
        problems.append("G7 the selection is not a non-empty quoted string")
    else:
        notes_line = _first(lines, N_PREFIX)
        notes = "none" if notes_line is None else notes_line[len(N_PREFIX) :].strip()
        if raw[1:-1] not in _labels(options) and notes.lower() == "none":
            problems.append("G10 the selection is neither an offered label nor a free-text answer")
    if other_question in text:
        problems.append("G8 the record holds the other gate's question")
    lowered = text.lower()
    if any(marker in lowered for marker in MARKERS):
        problems.append("G9 the record carries an agent-pick or auto-approval marker")
    return problems


def gate_order_problems(owner: str | None, gonogo: str | None) -> list[str]:
    """The ordering rule: a go/no-go record needs an owner record, and the two are separate."""
    problems: list[str] = []
    if gonogo is not None and owner is None:
        problems.append("O1 a go/no-go record without an owner record")
    if owner is not None and gonogo is not None and owner == gonogo:
        problems.append("O2 the owner and go/no-go records are one text")
    if owner is not None and gonogo is not None and owner != gonogo:
        owner_selected = _first(owner.split("\n"), S_PREFIX)
        go_selected = _first(gonogo.split("\n"), S_PREFIX)
        # CR71-WR-02 (R71-E4): fail closed; every selection but the exact `No-go` is a Go.
        # One text is O2 alone, as v67's R6 returns alone.
        if (
            owner_selected != f'{S_PREFIX}"Approve the run package"'
            and go_selected != f'{S_PREFIX}"No-go"'
        ):
            problems.append(O3_PROBLEM)
    return problems


def _order_problems_without_o3() -> object:
    """An exec'd copy of this file's own `gate_order_problems` with only the O3 append replaced
    by `pass` (CR71-IN-02, R72-05; the R44-113 `_applicability_bound_loosened` mechanism), the
    disarmed form for the O3 load-bearing leg; it cannot drift from the real O1/O2 body."""
    text = Path(__file__).read_bytes().decode("utf-8")
    found = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef) and node.name == "gate_order_problems"
    ]
    assert len(found) == 1, len(found)
    original = ast.get_source_segment(text, found[0])
    assert original is not None
    old = "problems.append(O3_PROBLEM)"
    assert original.count(old) == 1, original.count(old)
    source = original.replace(old, "pass")
    assert source != original
    namespace = dict(vars(THIS))
    copied = compile(source, "<72-06 O3-disarmed copy>", "exec")
    exec(copied, namespace)  # noqa: S102 -- R44-113 copy
    return namespace["gate_order_problems"]


def _present(path: Path) -> str | None:
    if not path.is_file():
        return None
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def _answered(gate: str, selection: str, notes: str) -> str:
    """An in-memory answered record in the 69-09 form; never written to disk."""
    if gate == "OWNER":
        title, head, question, options = (
            "# Phase 69 -- owner-approval record (DGATE-01)",
            "## OWNER -- owner approval",
            OWNER_QUESTION,
            OWNER_OPTIONS,
        )
        cites = "Packet: 69-GATE-PACKET.md at commit 0123456789."
    else:
        title, head, question, options = (
            "# Phase 69 -- go/no-go record (DGATE-01)",
            "## GONOGO -- go/no-go",
            GONOGO_QUESTION,
            GONOGO_OPTIONS,
        )
        cites = "Owner record: 69-CHECKPOINT-OWNER.md at commit abcdef0123."
    return "\n".join(
        [
            title,
            "",
            f"{SOURCE_PREFIX}The developer's selection in {SOURCE_NAMES} during "
            "/gsd-execute-phase 69, 2026-12-02. " + cites + " Options are agent-prepared; "
            "none is marked Recommended.",
            "",
            head,
            "",
            f'{Q_PREFIX}"{question}"',
            "",
            f"{O_PREFIX}{options}",
            "",
            f'{S_PREFIX}"{selection}"',
            "",
            f"{N_PREFIX}{notes}",
            "",
        ]
    )


def _labels(options: str) -> list[str]:
    assert options.endswith(".")
    parts = options[:-1].split("; ")
    assert all(len(p) > 2 and p[0] == "`" and p[-1] == "`" for p in parts), parts
    return [part[1:-1] for part in parts]


GATES: Final[dict[str, tuple[str, str, str]]] = {
    "OWNER": (OWNER_QUESTION, OWNER_OPTIONS, GONOGO_QUESTION),
    "GONOGO": (GONOGO_QUESTION, GONOGO_OPTIONS, OWNER_QUESTION),
}


def _answered_forms(gate: str) -> list[str]:
    _question, options, _other = GATES[gate]
    forms = [_answered(gate, label, "none") for label in _labels(options)]
    forms.append(_answered(gate, "A typed answer of the developer's own", "Free text, verbatim."))
    return forms


def _assert_record_present_and_verbatim(
    path: Path, question: str, options: str, other: str
) -> None:
    text = _present(path)
    assert text is not None, f"{path.name} is absent: the gate record is required (CR69-WR-02)"
    assert gate_record_problems(text, question, options, other) == []


def test_the_owner_approval_record_is_present_and_verbatim() -> None:
    _assert_record_present_and_verbatim(
        OWNER_RECORD_PATH, OWNER_QUESTION, OWNER_OPTIONS, GONOGO_QUESTION
    )


def test_the_go_no_go_record_is_present_and_verbatim() -> None:
    _assert_record_present_and_verbatim(
        GONOGO_RECORD_PATH, GONOGO_QUESTION, GONOGO_OPTIONS, OWNER_QUESTION
    )


def test_a_missing_gate_record_is_reported(capsys: pytest.CaptureFixture[str]) -> None:
    """In memory only: `_present` is patched; no record is moved, renamed or deleted."""

    def _both() -> None:
        _assert_record_present_and_verbatim(
            OWNER_RECORD_PATH, OWNER_QUESTION, OWNER_OPTIONS, GONOGO_QUESTION
        )
        _assert_record_present_and_verbatim(
            GONOGO_RECORD_PATH, GONOGO_QUESTION, GONOGO_OPTIONS, OWNER_QUESTION
        )

    _both()
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(THIS, "_present", lambda _path: None)
        with pytest.raises(AssertionError):
            _both()
        with capsys.disabled():
            print("RED missing_record AssertionError")
    _both()


def _git_text(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout


def test_v66_gate_records_equal_ruling_commit_blobs() -> None:
    """D71-05: working bytes equal the blob at each ruling commit and the pre-registered id.

    The commits bc00f8ef1a and 24dbfe1c27 are the RULING COMMITS; the blob ids are the
    separate literals (71-VALIDATION.md called the commits blob ids; corrected in 71-04).
    """
    commits = _git_text("rev-list", "HEAD").decode("ascii").split()
    for path, (commit, blob_id) in RULING_BLOBS.items():
        rel = path.relative_to(REPO_ROOT).as_posix()
        assert commit in commits, commit
        assert _git_text("rev-parse", f"{commit}:{rel}").decode("ascii").strip() == blob_id
        assert _git_text("cat-file", "blob", f"{commit}:{rel}") == path.read_bytes()


def test_the_go_needs_the_approving_owner_selection_is_load_bearing(
    capsys: pytest.CaptureFixture[str],
) -> None:
    def _pairs() -> None:
        approve = _answered("OWNER", "Approve the run package", "none")
        decline = _answered("OWNER", "Do not approve", "none")
        go, nogo = _answered("GONOGO", "Go", "none"), _answered("GONOGO", "No-go", "none")
        # CR71-WR-02 (R71-E4): a free-text Go, well formed beside its note, still meets O3.
        free_go = _answered("GONOGO", "Go, proceed with the one run", "Free text.")
        assert gate_order_problems(decline, go) == [O3_PROBLEM]
        assert gate_order_problems(decline, free_go) == [O3_PROBLEM]
        assert gate_order_problems(approve, go) == []
        assert gate_order_problems(approve, free_go) == []
        assert gate_order_problems(decline, nogo) == []

    _pairs()
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(THIS, "gate_order_problems", _order_problems_without_o3())
        with pytest.raises(AssertionError) as caught:
            _pairs()
        with capsys.disabled():
            print(f"RED O3 {caught.type.__name__}")
    _pairs()


def test_the_gate_records_are_separate_and_in_order() -> None:
    assert OWNER_RECORD_PATH != GONOGO_RECORD_PATH
    assert OWNER_RECORD_PATH.parent == GONOGO_RECORD_PATH.parent == PH69
    assert OWNER_QUESTION not in GONOGO_QUESTION and GONOGO_QUESTION not in OWNER_QUESTION
    assert gate_order_problems(_present(OWNER_RECORD_PATH), _present(GONOGO_RECORD_PATH)) == []
    owner, gonogo = _answered("OWNER", "Do not approve", "none"), _answered("GONOGO", "Go", "none")
    approve = _answered("OWNER", "Approve the run package", "none")
    assert gate_order_problems(None, None) == []
    assert gate_order_problems(owner, None) == []
    assert gate_order_problems(owner, gonogo) == [O3_PROBLEM]
    assert gate_order_problems(approve, gonogo) == []
    assert gate_order_problems(owner, _answered("GONOGO", "No-go", "none")) == []
    assert gate_order_problems(None, gonogo) == ["O1 a go/no-go record without an owner record"]
    assert gate_order_problems(owner, owner) == ["O2 the owner and go/no-go records are one text"]


def _mutations(gate: str, record: str) -> dict[str, str]:
    question, options, other = GATES[gate]
    lines = record.split("\n")
    source = _first(lines, SOURCE_PREFIX)
    q_line = _first(lines, Q_PREFIX)
    s_line = _first(lines, S_PREFIX)
    n_line = _first(lines, N_PREFIX)
    assert source and q_line and s_line and n_line
    labels = _labels(options)
    reordered = "; ".join(f"`{label}`" for label in reversed(labels)) + "."
    return {
        "unoffered_selection": record.replace(s_line, f'{S_PREFIX}"Maybe later"'),
        "no_source": record.replace(source + "\n", ""),
        "question_reworded": record.replace(question, question.replace("DGATE-01", "DGATE-1")),
        "options_reordered": record.replace(f"{O_PREFIX}{options}", f"{O_PREFIX}{reordered}"),
        "empty_selection": record.replace(s_line, f'{S_PREFIX}""'),
        "agent_pick_marker": record.replace(n_line, f"{N_PREFIX}Agent pick (not a ruling)."),
        "other_question": record.replace(n_line, f"{N_PREFIX}{other}"),
        "prefix_twice": record.replace(q_line, f"{q_line}\n\n{q_line}"),
    }


EXPECTED_MUTATION_PROBLEMS: Final[dict[str, str]] = {
    "unoffered_selection": "G10",
    "no_source": "G2",
    "question_reworded": "G5",
    "options_reordered": "G6",
    "empty_selection": "G7",
    "agent_pick_marker": "G9",
    "other_question": "G8",
    "prefix_twice": "G4",
}


def test_the_gate_record_check_is_load_bearing() -> None:
    codes: dict[str, list[str]] = {}
    for gate, (question, options, other) in GATES.items():
        forms = _answered_forms(gate)
        assert len(forms) == len(_labels(options)) + 1
        for record in forms:
            assert gate_record_problems(record, question, options, other) == [], gate
        for label, variant in _mutations(gate, forms[0]).items():
            assert variant != forms[0], (gate, label)
            problems = gate_record_problems(variant, question, options, other)
            codes[f"{gate}:{label}"] = [problem.split(" ")[0] for problem in problems]
    assert codes == {
        f"{gate}:{label}": [code]
        for gate in GATES
        for label, code in EXPECTED_MUTATION_PROBLEMS.items()
    }


def test_gate_02_ruling_record_is_unchanged_and_no_run_authorized() -> None:
    data = GATE_02_PATH.read_bytes()
    assert hashlib.sha256(data).hexdigest() == GATE_02_SHA256
    assert json.loads(data.decode("utf-8"))["authorization_status"] == "NO_RUN_AUTHORIZED"


def _seam_paths(line: str) -> set[str]:
    _label, _sep, rest = line.partition(": ")
    parts = rest.split(", ")
    assert all(len(p) > 2 and p[0] == "`" and p[-1] == "`" for p in parts), parts
    return {part[1:-1] for part in parts}


def _files_modified(plan: str) -> list[str]:
    lines = plan.split("\n")
    assert lines[0] == "---", lines[0]
    end = lines.index("---", 1)
    start = lines.index("files_modified:", 1, end)
    paths: list[str] = []
    for line in lines[start + 1 : end]:
        if not line.startswith("  - "):
            break
        paths.append(line[len("  - ") :].strip())
    return paths


def test_the_phase_69_declared_surface_equals_the_changed_files() -> None:
    """CR69-IN-07: the declared lists, read only, equal the files the phase changed."""
    changed = _git_text(
        "diff", "--name-only", PH69_FIRST_COMMIT, PH69_LAST_COMMIT, "--", ".", ":!.planning"
    ).decode("utf-8")
    changed_set = {line for line in changed.split("\n") if line}
    declared: set[str] = set()
    for plan in sorted(PH69.glob("69-*-PLAN.md")):
        paths = _files_modified(plan.read_bytes().decode("utf-8"))
        declared |= {p for p in paths if not p.startswith(".planning/")}
    assert len(changed_set) == 23, sorted(changed_set)
    assert declared == changed_set, (sorted(declared - changed_set), sorted(changed_set - declared))


def test_the_phase_69_surface_is_inside_the_ruled_seam() -> None:
    rule = RULE_PATH.read_bytes().decode("utf-8").split("\n")
    assert rule.count(PHASE_69_SEAM_HEADING) == 1
    start = rule.index(PHASE_69_SEAM_HEADING) + 1
    end = next(
        (i for i in range(start, len(rule)) if rule[i].startswith(("# ", "## "))), len(rule)
    )
    body = [line for line in rule[start:end] if line.strip()]
    assert body == [PHASE_69_SEAM_EXISTING, PHASE_69_SEAM_NEW]
    existing, new = _seam_paths(PHASE_69_SEAM_EXISTING), _seam_paths(PHASE_69_SEAM_NEW)
    assert "tests/test_v66_gate_records.py" in new
    plans = sorted(PH69.glob("69-*-PLAN.md"))
    assert len(plans) >= 13, plans
    outside: dict[str, list[str]] = {}
    for plan in plans:
        paths = _files_modified(plan.read_bytes().decode("utf-8"))
        assert paths, plan.name
        outside[plan.name] = [p for p in paths if not p.startswith(".planning/")]
    surface = {path for paths in outside.values() for path in paths}
    assert surface, outside
    for plan_name, paths in outside.items():
        for path in paths:
            assert path in existing or path in new, (plan_name, path)
            assert path not in ("CLAUDE.md", ".gitignore"), (plan_name, path)
            if path.startswith("src/hayes_verify/run_service_"):
                assert path in existing, (plan_name, path)
