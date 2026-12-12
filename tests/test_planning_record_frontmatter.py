"""CDREC-01: the forward recurrence check over planning record frontmatter (phase 84 on).

v7.2 Q4 retired the v7.1 record debt by ruling and asked for a forward check so it cannot recur.
Three rules judge every phase directory N >= FIRST_CHECKED_PHASE, over committed history only:

- R-SUM (D84-01): each <N>-<MM>-SUMMARY.md carries exactly one flow-list line
  `requirements-completed: [...]` and at most one `requirements-contributed: [...]`, with no `#`
  on either and no other `contribut` form; every id exists in .planning/REQUIREMENTS.md and in the
  plan's own `requirements:` list, both read at the SUMMARY's add commit, never at HEAD.
- R-VAL (D84-02): a phase whose <N>-VERIFICATION.md is `status: passed` has <N>-VALIDATION.md with
  a status other than draft, `nyquist_compliant: true` and `wave_0_complete: true`.
- R-INST (D84-03, D84-04): each verified:/reviewed: instant is (a) a full ISO-8601 instant that is
  not a midnight placeholder, (b) not later than the committer time of the latest commit that
  changed that line, and (c) not earlier than the committer time of every commit its body cites.

D84-05: the tree at the judged commit comes from the four-verb reader (walk_blobs,
read_blob_bytes); history comes from one `git log` pass and `git cat-file --batch`. The working
tree is never judged, so an uncommitted record is not judged.

Each rule is shown load-bearing in memory over real values at the v7.1 close commit PINNED: the
rule fires there with floor 79 and its problems disappear when only that rule is dropped from the
rules tuple. Nothing on disk is written, patched or moved.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_planning_record_frontmatter.py
"""

from __future__ import annotations

import functools
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIRST_CHECKED_PHASE: Final = 84
PINNED: Final = "7a31b0fd21c2117638ed39afb231d356e4d1bc46"
PINNED_FLOOR: Final = 79

PHASES_PREFIX: Final = ".planning/phases"
REQUIREMENTS_PATH: Final = ".planning/REQUIREMENTS.md"

PHASE_PATH: Final = re.compile(r"^\.planning/phases/([0-9]+(?:\.[0-9]+)?)-[^/]+/([^/]+)$")
COMPLETED_LINE: Final = re.compile(r"^requirements-completed: \[(.*)\]$")
CONTRIBUTED_LINE: Final = re.compile(r"^requirements-contributed: \[(.*)\]$")
PLAN_REQUIREMENTS_LINE: Final = re.compile(r"^requirements: \[(.*)\]$")
REQUIREMENT_ID: Final = re.compile(r"^[A-Z][A-Z0-9]+-[0-9]{2}$")
INSTANT: Final = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$"
)
PLACEHOLDER_SUFFIXES: Final = ("T00:00:00Z", "T00:00:00+00:00")
CITED_TOKEN: Final = re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{10,40}(?![0-9A-Za-z])")
CONTRIBUT: Final = re.compile(r"(?i)contribut")


# --------------------------------------------------------------------------- git, read-only


def _git(*args: str, stdin: bytes | None = None) -> bytes:
    done = subprocess.run(
        ["git", *args], cwd=REPO_ROOT, input=stdin, capture_output=True, check=True
    )
    return done.stdout


@functools.cache
def history(commit: str) -> dict[str, list[tuple[str, int]]]:
    """path -> [(sha, committer epoch), ...] newest first, for every phase file at `commit`."""
    out = _git(
        "log", "--no-renames", "--format=%x00%H %ct", "--name-only", commit, "--", PHASES_PREFIX
    ).decode("utf-8")
    paths: dict[str, list[tuple[str, int]]] = {}
    for chunk in out.split("\x00")[1:]:
        head, *names = chunk.strip("\n").split("\n")
        sha, ct = head.split(" ")
        for name in filter(None, names):
            paths.setdefault(name, []).append((sha, int(ct)))
    return paths


_BLOBS: dict[tuple[str, str], str | None] = {}


def blobs_at(pairs: list[tuple[str, str]]) -> dict[tuple[str, str], str | None]:
    """`(sha, path)` -> text at that commit (None when missing), through one `cat-file --batch`."""
    wanted = sorted({pair for pair in pairs if pair not in _BLOBS})
    if wanted:
        data = _git(
            "cat-file",
            "--batch",
            stdin="".join(f"{sha}:{path}\n" for sha, path in wanted).encode("utf-8"),
        )
        position = 0
        for pair in wanted:
            newline = data.index(b"\n", position)
            header = data[position:newline].split(b" ")
            if len(header) >= 3 and header[-1].isdigit() and header[-2] == b"blob":
                size = int(header[-1])
                body = data[newline + 1 : newline + 1 + size]
                _BLOBS[pair] = body.decode("utf-8").replace("\r\n", "\n")
                position = newline + 1 + size + 1
            elif len(header) >= 3 and header[-1].isdigit():
                position = newline + 1 + int(header[-1]) + 1
                _BLOBS[pair] = None
            else:
                position = newline + 1
                _BLOBS[pair] = None
    return {pair: _BLOBS[pair] for pair in pairs}


_COMMITS: dict[str, tuple[str, int] | None] = {}


def resolve_cited(tokens: list[str]) -> dict[str, tuple[str, int] | None]:
    """token -> (full sha, committer epoch) when it resolves to exactly one commit, else None."""
    wanted = sorted({token for token in tokens if token not in _COMMITS})
    if wanted:
        out = _git(
            "cat-file",
            "--batch-check=%(objectname) %(objecttype)",
            stdin="".join(f"{token}\n" for token in wanted).encode("utf-8"),
        ).decode("utf-8")
        lines = out.split("\n")[: len(wanted)]
        full: dict[str, str] = {}
        for token, line in zip(wanted, lines, strict=True):
            parts = line.split(" ")
            if len(parts) == 2 and parts[1] == "commit":
                full[token] = parts[0]
            else:
                _COMMITS[token] = None
        if full:
            times: dict[str, int] = {}
            log = _git(
                "log", "--no-walk=unsorted", "--format=%H %ct", *sorted(set(full.values()))
            ).decode("utf-8")
            for line in filter(None, log.split("\n")):
                sha, ct = line.split(" ")
                times[sha] = int(ct)
            for token, sha in full.items():
                _COMMITS[token] = (sha, times[sha])
    return {token: _COMMITS[token] for token in tokens}


@functools.cache
def tree_at(commit: str) -> dict[str, tuple[str, str]]:
    return reader.walk_blobs(commit, repository_root=REPO_ROOT)


@functools.cache
def blob_text(blob: str) -> str:
    raw = reader.read_blob_bytes(blob, repository_root=REPO_ROOT)
    return raw.decode("utf-8").replace("\r\n", "\n")


@functools.cache
def head_commit() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)


# --------------------------------------------------------------------------- record parsing


def split_record(text: str) -> tuple[list[str] | None, str]:
    """(frontmatter lines, body): the lines between a first `---` line and the next `---`."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0] != "---":
        return None, text
    for index in range(1, len(lines)):
        if lines[index] == "---":
            return lines[1:index], "\n".join(lines[index + 1 :])
    return None, text


def key_values(front: list[str], key: str) -> list[str]:
    return [line[len(key) + 1 :].strip() for line in front if line.startswith(key + ":")]


def parse_instant(value: str) -> float | None:
    if not INSTANT.match(value):
        return None
    return datetime.fromisoformat(value).timestamp()


def flow_ids(inner: str) -> list[str]:
    return [item.strip() for item in inner.split(",") if item.strip()]


# --------------------------------------------------------------------------- the judged view


@dataclass
class View:
    """The phase files with N >= floor at `commit`; `overlay` replaces a blob's text in memory."""

    commit: str
    floor: int
    overlay: dict[str, str] = field(default_factory=dict)

    @functools.cached_property
    def files(self) -> dict[str, tuple[str, str, str]]:
        """path -> (phase dir path, phase number text, file name)."""
        found: dict[str, tuple[str, str, str]] = {}
        for path in tree_at(self.commit):
            match = PHASE_PATH.match(path)
            if match and Decimal(match.group(1)) >= Decimal(self.floor):
                found[path] = (path.rsplit("/", 1)[0], match.group(1), match.group(2))
        return found

    @functools.cached_property
    def history(self) -> dict[str, list[tuple[str, int]]]:
        return history(self.commit)

    def text(self, path: str) -> str | None:
        if path in self.overlay:
            return self.overlay[path]
        entry = tree_at(self.commit).get(path)
        return None if entry is None else blob_text(entry[1])

    def summaries(self) -> list[str]:
        return sorted(p for p, (_, _, name) in self.files.items() if name.endswith("-SUMMARY.md"))

    def phase_dirs(self) -> dict[str, str]:
        return {directory: number for directory, number, _ in self.files.values()}

    def passed_phases(self) -> list[tuple[str, str]]:
        passed = []
        for directory, number in sorted(self.phase_dirs().items()):
            text = self.text(f"{directory}/{number}-VERIFICATION.md")
            front = None if text is None else split_record(text)[0]
            if front is not None and key_values(front, "status") == ["passed"]:
                passed.append((directory, number))
        return passed

    def inst_files(self) -> dict[str, tuple[str, list[str], bool]]:
        """path -> (key, values, primary) for every <N>-VERIFICATION*/<N>-REVIEW* .md file."""
        found: dict[str, tuple[str, list[str], bool]] = {}
        for path, (_, number, name) in sorted(self.files.items()):
            if not name.endswith(".md"):
                continue
            for family, key in (("VERIFICATION", "verified"), ("REVIEW", "reviewed")):
                if not name.startswith(f"{number}-{family}"):
                    continue
                text = self.text(path) or ""
                front = split_record(text)[0] or []
                primary = name == f"{number}-{family}.md"
                if primary:
                    found[path] = (key, key_values(front, key), True)
                else:
                    for other in ("verified", "reviewed"):
                        values = key_values(front, other)
                        if values:
                            found[path] = (other, values, False)
                            break
                    else:
                        found[path] = ("", [], False)
        return found


def _problem(rule_id: str, path: str, message: str) -> str:
    return f"{rule_id} {path}: {message}"


def problem_files(problems: list[str], rule_id: str) -> set[str]:
    """The distinct files carrying a problem of `rule_id`."""
    return {p.split(": ", 1)[0].split(" ", 1)[1] for p in problems if p.startswith(rule_id + " ")}


# --------------------------------------------------------------------------- R-SUM


def _sum_messages(view: View, path: str) -> list[str]:
    _, number, name = view.files[path]
    if not re.fullmatch(re.escape(number) + r"-\d{2}-SUMMARY\.md", name):
        return ["form: SUMMARY name does not match <N>-<MM>-SUMMARY.md"]
    text = view.text(path)
    front = None if text is None else split_record(text)[0]
    if front is None:
        return ["form: no frontmatter"]
    messages: list[str] = []
    completed = [line for line in front if line.startswith("requirements-completed")]
    contributed = [line for line in front if line.startswith("requirements-contributed")]
    if len(completed) != 1:
        messages.append(f"form: {len(completed)} requirements-completed lines, expected 1")
    if len(contributed) > 1:
        messages.append(f"form: {len(contributed)} requirements-contributed lines, at most 1")
    ids: dict[str, list[str]] = {"completed": [], "contributed": []}
    for kind, lines, pattern in (
        ("completed", completed, COMPLETED_LINE),
        ("contributed", contributed, CONTRIBUTED_LINE),
    ):
        for line in lines:
            match = pattern.match(line)
            if "#" in line or match is None:
                messages.append(f"form: requirements-{kind} is not a bare flow list: {line!r}")
                continue
            for item in flow_ids(match.group(1)):
                if REQUIREMENT_ID.match(item):
                    ids[kind].append(item)
                else:
                    messages.append(f"form: {item!r} is not a requirement id")
    for line in front:
        if line.startswith(("requirements_note", "requirements_completed")):
            messages.append(f"form: forbidden key line {line!r}")
        elif line.startswith("status:") and CONTRIBUT.search(line):
            messages.append(f"form: forbidden status line {line!r}")
        elif CONTRIBUT.search(line) and not line.startswith("requirements-contributed"):
            messages.append(f"form: free-text contribution line {line!r}")
    both = sorted(set(ids["completed"]) & set(ids["contributed"]))
    if both:
        messages.append(f"form: ids both completed and contributed: {both}")
    every = ids["completed"] + ids["contributed"]
    if not every:
        return messages
    entries = view.history.get(path)
    if not entries:
        return [*messages, "form: no add commit in history"]
    added = entries[-1][0]
    plan_path = path[: -len("SUMMARY.md")] + "PLAN.md"
    texts = blobs_at([(added, REQUIREMENTS_PATH), (added, plan_path)])
    requirements = texts[(added, REQUIREMENTS_PATH)] or ""
    for item in every:
        if not re.search(r"(?m)^- \[[ x]\] \*\*" + re.escape(item) + r"\*\*", requirements):
            messages.append(f"not-in-requirements: {item} at {added[:10]}")
    plan = texts[(added, plan_path)]
    plan_front = None if plan is None else split_record(plan)[0]
    if plan_front is None:
        return [*messages, f"form: no plan frontmatter at {added[:10]}"]
    planned: set[str] = set()
    for line in plan_front:
        match = PLAN_REQUIREMENTS_LINE.match(line.split("#", 1)[0].rstrip())
        if match:
            planned.update(flow_ids(match.group(1)))
    for item in every:
        if item not in planned:
            messages.append(f"not-in-plan: {item} at {added[:10]}")
    return messages


def rule_sum(view: View) -> list[str]:
    return [
        _problem("sum", path, message)
        for path in view.summaries()
        for message in _sum_messages(view, path)
    ]


# --------------------------------------------------------------------------- R-VAL


def rule_val(view: View) -> list[str]:
    problems: list[str] = []
    for directory, number in view.passed_phases():
        path = f"{directory}/{number}-VALIDATION.md"
        text = view.text(path)
        front = None if text is None else split_record(text)[0]
        if front is None:
            problems.append(_problem("val", path, "missing, or no frontmatter"))
            continue
        status = key_values(front, "status")
        if len(status) != 1 or status[0] in ("", "draft"):
            problems.append(_problem("val", path, f"status {status} is missing or draft"))
        for key in ("nyquist_compliant", "wave_0_complete"):
            if key_values(front, key) != ["true"]:
                problems.append(_problem("val", path, f"{key} is {key_values(front, key)}"))
    return problems


# --------------------------------------------------------------------------- R-INST


def rule_inst_a(view: View) -> list[str]:
    problems: list[str] = []
    for path, (key, values, primary) in view.inst_files().items():
        if primary and len(values) != 1:
            problems.append(
                _problem("inst_a", path, f"(a) {len(values)} {key}: lines, expected 1")
            )
        for value in values:
            if parse_instant(value) is None or value.endswith(PLACEHOLDER_SUFFIXES):
                problems.append(_problem("inst_a", path, f"(a) {key}: {value} is not an instant"))
    return problems


def _setter(versions: list[tuple[str, int, str | None]]) -> tuple[str, int] | None:
    """versions newest first; the latest commit whose line value differs from the older one."""
    for index, (sha, ct, value) in enumerate(versions):
        older = versions[index + 1][2] if index + 1 < len(versions) else None
        if value != older:
            return sha, ct
    return None


def rule_inst_b(view: View) -> list[str]:
    problems: list[str] = []
    for path, (key, values, _) in view.inst_files().items():
        entries = view.history.get(path, [])
        texts = blobs_at([(sha, path) for sha, _ in entries])
        for index, value in enumerate(values):
            instant = parse_instant(value)
            if instant is None:
                problems.append(_problem("inst_b", path, f"(b) {key}: {value} unparseable"))
                continue
            versions = []
            for sha, ct in entries:
                text = texts[(sha, path)]
                front = None if text is None else split_record(text)[0]
                old = None if front is None else key_values(front, key)
                versions.append((sha, ct, old[index] if old and index < len(old) else None))
            found = _setter(versions)
            if found is None:
                problems.append(_problem("inst_b", path, f"(b) {key}: no setter in history"))
            elif instant > found[1]:
                problems.append(
                    _problem("inst_b", path, f"(b) {key}: {value} later than setter {found[0]}")
                )
    return problems


def rule_inst_c(view: View) -> list[str]:
    problems: list[str] = []
    for path, (key, values, _) in view.inst_files().items():
        if not values:
            continue
        body = split_record(view.text(path) or "")[1]
        cited = resolve_cited(sorted(set(CITED_TOKEN.findall(body))))
        for value in values:
            instant = parse_instant(value)
            if instant is None:
                problems.append(_problem("inst_c", path, f"(c) {key}: {value} unparseable"))
                continue
            for token, resolved in sorted(cited.items()):
                if resolved is not None and instant < resolved[1]:
                    problems.append(
                        _problem("inst_c", path, f"(c) {key}: {value} before cited {token}")
                    )
    return problems


Rule = Callable[[View], list[str]]
RULES: Final[tuple[tuple[str, Rule], ...]] = (
    ("sum", rule_sum),
    ("val", rule_val),
    ("inst_a", rule_inst_a),
    ("inst_b", rule_inst_b),
    ("inst_c", rule_inst_c),
)


def judge(
    commit: str,
    floor: int,
    rules: tuple[tuple[str, Rule], ...] = RULES,
    overlay: dict[str, str] | None = None,
) -> tuple[list[str], dict[str, int], list[str]]:
    """(problems, judged count per rule id, unjudged inst files) at `commit` for N >= floor."""
    view = View(commit, floor, dict(overlay or {}))
    problems = [problem for _rule_id, rule in rules for problem in rule(view)]
    inst = view.inst_files()
    unjudged = sorted(
        path for path, (_, values, primary) in inst.items() if not primary and not values
    )
    inst_judged = len(inst) - len(unjudged)
    judged = {
        "sum": len(view.summaries()),
        "val": len(view.passed_phases()),
        "inst_a": inst_judged,
        "inst_b": inst_judged,
        "inst_c": inst_judged,
    }
    return problems, judged, unjudged


@functools.cache
def _head_judgement() -> tuple[list[str], dict[str, int], list[str]]:
    return judge(head_commit(), FIRST_CHECKED_PHASE)


# --------------------------------------------------------------------------- pinned values

PHASE_DIRS_AT_PINNED: Final = {
    "79": ".planning/phases/79-baseline-suite-shard-measurement",
    "80": ".planning/phases/80-disposition-sitting-record-only-retirement",
    "81": ".planning/phases/81-demo5-contract-hardening",
    "82": ".planning/phases/82-driver-run-service-test-hardening",
    "83": ".planning/phases/83-end-suite-disposition-closure",
}


def _at_pinned(name: str) -> str:
    return f"{PHASE_DIRS_AT_PINNED[name.split('-', 1)[0]]}/{name}"


INST_TARGETS: Final = {
    "a": ("81-REVIEW.md", "82-REVIEW-GAPS.md", "83-REVIEW.md", "83-REVIEW-2.md",
          "83-VERIFICATION.md"),
    "b": ("79-VERIFICATION.md", "80-VERIFICATION.md"),
    "c": ("81-REVIEW.md", "81-VERIFICATION.md", "82-REVIEW-GAPS.md", "83-REVIEW.md",
          "83-REVIEW-2.md", "83-VERIFICATION.md"),
}
INST_CLEAN: Final = ("82-REVIEW.md", "82-VERIFICATION.md")
VAL_TARGETS: Final = ("79", "80", "83")
SUMMARY_PLANT_PATH: Final = _at_pinned("83-06-SUMMARY.md")


def _summary_plant(*front_lines: str) -> str:
    return "\n".join(["---", "phase: 83", "plan: 06", *front_lines, "---", "", "# plant", ""])


def _without(rules: tuple[tuple[str, Rule], ...], rule_id: str) -> tuple[tuple[str, Rule], ...]:
    return tuple(rule for rule in rules if rule[0] != rule_id)


# --------------------------------------------------------------------------- the checks at HEAD


def test_new_summaries_carry_a_requirements_completed_list() -> None:
    problems, _, _ = _head_judgement()
    assert [p for p in problems if p.startswith("sum ")] == []


def test_closed_new_phases_have_a_compliant_validation() -> None:
    problems, _, _ = _head_judgement()
    assert [p for p in problems if p.startswith("val ")] == []


def test_new_verified_and_reviewed_instants_are_real() -> None:
    problems, _, _ = _head_judgement()
    assert [p for p in problems if p.startswith("inst_")] == []


def test_the_recurrence_floor_is_pinned() -> None:
    assert FIRST_CHECKED_PHASE == 84
    head = head_commit()
    view = View(head, FIRST_CHECKED_PHASE)
    assert any(Decimal(number) == 84 for number in view.phase_dirs().values()), (
        "no phase-84 directory is enumerated at HEAD"
    )
    _, judged, unjudged = _head_judgement()
    coarse_summaries = coarse_passed = coarse_inst = 0
    for path, (_, blob) in tree_at(head).items():
        parts = path.split("/")
        if len(parts) != 4 or "/".join(parts[:2]) != PHASES_PREFIX:
            continue
        try:
            number = float(parts[2].split("-")[0])
        except ValueError:
            continue
        if number < 84:
            continue
        name = parts[3]
        coarse_summaries += name.endswith("-SUMMARY.md")
        if name.endswith("-VERIFICATION.md") and "status: passed" in blob_text(blob):
            coarse_passed += 1
        coarse_inst += name.endswith(".md") and ("-VERIFICATION" in name or "-REVIEW" in name)
    assert judged["sum"] == coarse_summaries
    assert judged["val"] == coarse_passed
    assert judged["inst_a"] == coarse_inst - len(unjudged), f"unjudged: {unjudged}"


# --------------------------------------------------------------------------- load-bearing legs


def test_r_sum_is_load_bearing(rules: tuple[tuple[str, Rule], ...] = RULES) -> None:
    problems, judged, _ = judge(PINNED, PINNED_FLOOR, rules=rules)
    carrying = problem_files(problems, "sum")
    assert len(carrying) == 24 and judged["sum"] == 24
    assert _at_pinned("83-01-SUMMARY.md") in carrying
    assert _at_pinned("81-01-SUMMARY.md") in carrying
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=_without(rules, "sum"))
    assert problem_files(problems, "sum") == set()

    only_sum = tuple(rule for rule in rules if rule[0] == "sum")

    def planted(*front_lines: str) -> list[str]:
        overlay = {SUMMARY_PLANT_PATH: _summary_plant(*front_lines)}
        found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_sum, overlay=overlay)
        return [p for p in found if p.startswith(f"sum {SUMMARY_PLANT_PATH}: ")]

    assert planted("requirements-completed: [CLEND-01]") == []
    for front_lines, kind in (
        (("requirements-completed: [CLEND-09]",), "not-in-requirements: CLEND-09"),
        (("requirements-completed: [CLRS-01]",), "not-in-plan: CLRS-01"),
        (("requirements-completed:", "  - CLEND-01"), "form: requirements-completed"),
        (("requirements-completed: [CLEND-01]  # done",), "form: requirements-completed"),
        (("requirements-completed: [CLEND-01]", "requirements_note: see text"), "form: forbid"),
    ):
        found = planted(*front_lines)
        assert any(kind in p for p in found), (front_lines, found)


def test_r_val_is_load_bearing(rules: tuple[tuple[str, Rule], ...] = RULES) -> None:
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=rules)
    expected = {f"{PHASE_DIRS_AT_PINNED[n]}/{n}-VALIDATION.md" for n in VAL_TARGETS}
    assert problem_files(problems, "val") == expected
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=_without(rules, "val"))
    assert problem_files(problems, "val") == set()


@pytest.mark.parametrize("clause", ["a", "b", "c"], ids=["a", "b", "c"])
def test_r_inst_is_load_bearing(clause: str, rules: tuple[tuple[str, Rule], ...] = RULES) -> None:
    rule_id = f"inst_{clause}"
    problems, judged, unjudged = judge(PINNED, PINNED_FLOOR, rules=rules)
    expected = {_at_pinned(name) for name in INST_TARGETS[clause]}
    assert problem_files(problems, rule_id) == expected
    assert all(f": ({clause}) " in p for p in problems if p.startswith(rule_id + " "))
    for name in INST_CLEAN:
        assert not [p for p in problems if p.startswith("inst_") and _at_pinned(name) in p]
    assert judged[rule_id] == 10
    assert unjudged == [_at_pinned("83-REVIEW-RULINGS.md")]
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=_without(rules, rule_id))
    assert not [p for p in problems if f": ({clause}) " in p]


def test_the_floor_is_load_bearing() -> None:
    problems, judged, _ = judge(PINNED, PINNED_FLOOR)
    assert problems and all(count > 0 for count in judged.values())
    problems, judged, unjudged = judge(PINNED, FIRST_CHECKED_PHASE)
    assert problems == [] and unjudged == []
    assert all(count == 0 for count in judged.values())
