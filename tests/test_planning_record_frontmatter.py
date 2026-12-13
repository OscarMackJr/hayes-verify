"""CDREC-01: the forward recurrence check over planning record frontmatter (phase 84 on).

v7.2 Q4 retired the v7.1 record debt by ruling and asked for a forward check so it cannot recur.
Three rules judge every phase directory N >= FIRST_CHECKED_PHASE, over committed history only:

- R-SUM (D84-01): each <N>-<MM>-SUMMARY.md carries exactly one flow-list line
  `requirements-completed: [...]` and at most one `requirements-contributed: [...]`, with no `#`
  on either and no other `contribut` form; every id exists in .planning/REQUIREMENTS.md and in the
  plan's own `requirements:` list, both read at the SUMMARY's add commit, never at HEAD. 85-07
  (WR-02): no other frontmatter key starts `requirements`, no frontmatter line matches
  `(?i)not complete|partial`, and a plan id in neither list is reported as `uncovered:`.
- R-VAL (D84-02): a phase whose <N>-VERIFICATION.md is `status: passed` has <N>-VALIDATION.md with
  a status other than draft, `nyquist_compliant: true` and `wave_0_complete: true`.
- R-INST (D84-03, D84-04): each verified:/reviewed: instant is (a) a full ISO-8601 instant that is
  not a midnight placeholder, (b) not later than the committer time of the latest commit that
  changed that line, and (c) not earlier than the committer time of every commit its body cites.
  85-07 (IN-02): a citation is 7-40 hex in either case, lower-cased before it is resolved.

D84-05: the tree at the judged commit comes from the four-verb reader (walk_blobs,
read_blob_bytes); history comes from one `git log` pass and `git cat-file --batch`. The working
tree is never judged, so an uncommitted record is not judged.

84-05 (R84-E1; CR-02..05): R-VAL and the passed-phase scan judge a normalised status (no `#`
comment, quotes or case); R-VAL also refuses an empty value, draft, or a value that is not a bare
word. R-INST (a) judges midnight on the parsed instant in its own offset, and reports a
secondary REVIEW/VERIFICATION file with no verified:/reviewed: line unless its path is in
INST_NO_KEY_ALLOWED. The floor test counts VERIFICATION statuses independently.

84-06 (R84-E2; CR84G-CR-01, CR84G-WR-01): D84-04 clause (a) names a UTC instant, so is_midnight
also judges the value after conversion to UTC (2026-12-09T19:00:00-05:00 is a placeholder). The
floor test counts passed VERIFICATIONs through coarse_verification, not a body substring.

Each rule is shown load-bearing in memory over real values at the v7.1 close commit PINNED: the
rule fires there with floor 79 and its problems disappear when only that rule is dropped from the
rules tuple. Nothing on disk is written, patched or moved.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_planning_record_frontmatter.py
"""

from __future__ import annotations

import ast
import functools
import inspect
import re
import subprocess
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Any, Final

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
VERIFICATION_STATUSES: Final = ("passed", "gaps_found", "human_needed")
INST_NO_KEY_ALLOWED: Final = (
    ".planning/phases/83-end-suite-disposition-closure/83-REVIEW-RULINGS.md",
)
VALIDATION_STATUS_WORD: Final = re.compile(r"^[a-z][a-z0-9_-]*$")
CITED_TOKEN: Final = re.compile(r"(?<![0-9A-Za-z])[0-9a-fA-F]{7,40}(?![0-9A-Za-z])")
CONTRIBUT: Final = re.compile(r"(?i)contribut")
PARTIAL_LINE: Final = re.compile(r"(?i)not complete|partial")
ALLOWED_REQUIREMENTS_KEYS: Final = ("requirements-completed", "requirements-contributed")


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


_EPOCH: Final = datetime(1970, 1, 1, tzinfo=UTC)


def _parse(value: str) -> datetime | None:
    """The aware datetime of a full ISO-8601 instant; None when it does not match or is no date."""
    if not INSTANT.match(value):
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:  # 85-06, IN-01: 2026-02-30T10:00:00Z matches INSTANT but is no date
        return None


def parse_instant(value: str) -> float | None:
    moment = _parse(value)
    return None if moment is None else moment.timestamp()


def is_midnight(value: str) -> bool:
    """True when the parsed instant reads midnight in its own offset or in UTC, any precision.

    85-06 (CR84G2-WR-01): the UTC reading is judged by arithmetic on aware values, never by
    building a UTC datetime, so an instant whose UTC reading leaves years 1-9999 cannot raise.
    The own-offset leg is kept and pinned by plant inst-midnight-own-offset (CR84G2-WR-02).
    """
    moment = _parse(value)
    if moment is None:
        return False
    own = (moment.hour, moment.minute, moment.second, moment.microsecond) == (0, 0, 0, 0)
    return own or (moment - _EPOCH) % timedelta(days=1) == timedelta(0)


def utc_only(value: str) -> bool:
    """85-06 mutant of is_midnight (CR84G2-WR-02): midnight in UTC only, never its own offset."""
    if not INSTANT.match(value):
        return False
    moment = datetime.fromisoformat(value)
    return (moment - _EPOCH) % timedelta(days=1) == timedelta(0)


def normalised_status(value: str) -> str:
    """A status value without its `#` comment, surrounding quotes or case."""
    return value.split("#", 1)[0].strip().strip("'\"").strip().lower()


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
            statuses = [] if front is None else key_values(front, "status")
            if front is not None and [normalised_status(s) for s in statuses] == ["passed"]:
                passed.append((directory, number))
        return passed

    def inst_files(self) -> dict[str, tuple[list[tuple[str, list[str]]], bool]]:
        """path -> (pairs, primary) for every <N>-VERIFICATION*/<N>-REVIEW* .md file.

        pairs is a list of (key, values): a primary file has its one key, even with no values;
        a secondary file has every present one of verified, reviewed in that order, or none
        (85-06, WR-01: a secondary file carrying both keys is judged on both).
        """
        found: dict[str, tuple[list[tuple[str, list[str]]], bool]] = {}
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
                    found[path] = ([(key, key_values(front, key))], True)
                else:
                    pairs = [
                        (other, key_values(front, other)) for other in ("verified", "reviewed")
                    ]
                    found[path] = ([(other, values) for other, values in pairs if values], False)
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
        # 85-07 (WR-02): any other requirements* key, and any partial or not-complete line
        key = line.split(":", 1)[0]
        if (
            key.startswith("requirements")
            and key not in ALLOWED_REQUIREMENTS_KEYS
            and not line.startswith(("requirements_note", "requirements_completed"))
        ):
            messages.append(f"form: forbidden key line {line!r}")
        if PARTIAL_LINE.search(line):
            messages.append(f"form: partial or not-complete line {line!r}")
    both = sorted(set(ids["completed"]) & set(ids["contributed"]))
    if both:
        messages.append(f"form: ids both completed and contributed: {both}")
    every = ids["completed"] + ids["contributed"]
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
    for item in sorted(planned - set(every)):
        messages.append(f"uncovered: {item} at {added[:10]}")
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
        if (
            len(status) != 1
            or normalised_status(status[0]) in ("", "draft")
            or not VALIDATION_STATUS_WORD.match(normalised_status(status[0]))
        ):
            problems.append(_problem("val", path, f"status {status} is missing or draft"))
        for key in ("nyquist_compliant", "wave_0_complete"):
            if key_values(front, key) != ["true"]:
                problems.append(_problem("val", path, f"{key} is {key_values(front, key)}"))
    return problems


# --------------------------------------------------------------------------- R-INST


def rule_inst_a(view: View, *, midnight: Callable[[str], bool] = is_midnight) -> list[str]:
    problems: list[str] = []
    for path, (pairs, primary) in view.inst_files().items():
        for key, values in pairs:
            if primary and len(values) != 1:
                problems.append(
                    _problem("inst_a", path, f"(a) {len(values)} {key}: lines, expected 1")
                )
        if not primary and not pairs and path not in INST_NO_KEY_ALLOWED:
            problems.append(_problem("inst_a", path, "(a) no verified: or reviewed: line"))
        for key, values in pairs:
            for value in values:
                # 85-06, CR84G-IN-01: is_midnight subsumes PLACEHOLDER_SUFFIXES
                if parse_instant(value) is None or midnight(value):
                    problems.append(
                        _problem("inst_a", path, f"(a) {key}: {value} is not an instant")
                    )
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
    for path, (pairs, _) in view.inst_files().items():
        entries = view.history.get(path, [])
        texts = blobs_at([(sha, path) for sha, _ in entries])
        for key, values in pairs:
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
                        _problem(
                            "inst_b", path, f"(b) {key}: {value} later than setter {found[0]}"
                        )
                    )
    return problems


def rule_inst_c(view: View) -> list[str]:
    problems: list[str] = []
    for path, (pairs, _) in view.inst_files().items():
        if not any(values for _, values in pairs):
            continue
        body = split_record(view.text(path) or "")[1]
        cited = resolve_cited(sorted({token.lower() for token in CITED_TOKEN.findall(body)}))
        for key, values in pairs:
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
        path
        for path, (pairs, primary) in inst.items()
        if not primary and not any(values for _, values in pairs)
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


def coarse_verification(
    commit: str, floor: int, overlay: dict[str, str] | None = None
) -> tuple[int, list[str]]:
    """(passed count, paths whose status is outside VERIFICATION_STATUSES), parsed on its own.

    Independent of the judged path (84-05, CR-03): its own frontmatter regex and inline
    normalisation, never split_record, key_values or normalised_status.
    """
    passed = 0
    unknown: list[str] = []
    for path, (_, blob) in sorted(tree_at(commit).items()):
        parts = path.split("/")
        if len(parts) != 4 or "/".join(parts[:2]) != PHASES_PREFIX:
            continue
        try:
            number = float(parts[2].split("-")[0])
        except ValueError:
            continue
        if number < floor or not parts[3].endswith("-VERIFICATION.md"):
            continue
        text = (overlay or {}).get(path)
        if text is None:
            text = blob_text(blob)
        head = re.match(r"(?s)---\n(.*?)\n---(?:\n|\Z)", text.replace("\r\n", "\n"))
        raw = [] if head is None else re.findall(r"(?m)^status:(.*)$", head.group(1))
        values = [v.split("#", 1)[0].strip().strip("'\"").strip().lower() for v in raw]
        if len(values) != 1 or values[0] not in VERIFICATION_STATUSES:
            unknown.append(path)
        elif values[0] == "passed":
            passed += 1
    return passed, unknown


def unallowed_unjudged(unjudged: list[str]) -> list[str]:
    """The key-less secondary inst files not in the pinned INST_NO_KEY_ALLOWED (84-05, CR-04)."""
    return [path for path in unjudged if path not in INST_NO_KEY_ALLOWED]


def coarse_scope_counts(
    paths: Iterable[str], floor: int = FIRST_CHECKED_PHASE
) -> tuple[int, int]:
    """(SUMMARY files, REVIEW/VERIFICATION files) under phase directories N >= floor (85-08)."""
    summaries = inst = 0
    for path in paths:
        parts = path.split("/")
        if len(parts) < 4 or "/".join(parts[:2]) != PHASES_PREFIX:
            continue
        try:
            number = float(parts[2].split("-")[0])
        except ValueError:
            continue
        if number < floor:
            continue
        name = parts[-1].lower()  # IN-04: any case, any depth under the phase directory
        summaries += name.endswith("-summary.md")
        inst += name.endswith(".md") and ("-verification" in name or "-review" in name)
    return summaries, inst


PassedCounter = Callable[[str, int, dict[str, str] | None], int]


def floor_counts(
    commit: str,
    floor: int,
    overlay: dict[str, str] | None = None,
    passed_counter: PassedCounter | None = None,
) -> dict[str, Any]:
    """The floor comparison's judged and coarse counts at `commit` (85-08, CR84G2-WR-03)."""
    _, judged, unjudged = judge(commit, floor, overlay=overlay)
    coarse_summaries, coarse_inst = coarse_scope_counts(tree_at(commit), floor)
    verified_passed, unknown = coarse_verification(commit, floor, overlay)  # CR84G2-IN-01
    if passed_counter is not None:
        coarse_passed = passed_counter(commit, floor, overlay)
    else:
        coarse_passed = verified_passed
    passed = verified_passed
    return {
        "judged": judged,
        "unjudged": unjudged,
        "coarse_summaries": coarse_summaries,
        "coarse_inst": coarse_inst,
        "coarse_passed": coarse_passed,
        "passed": passed,
        "unknown": unknown,
    }


def substring_passed_count(
    commit: str, floor: int, overlay: dict[str, str] | None = None
) -> int:
    """Mutant: the pre-84-06 floor counter, a body substring instead of the status (85-08)."""
    count = 0
    for path, (_, blob) in sorted(tree_at(commit).items()):
        parts = path.split("/")
        if len(parts) != 4 or "/".join(parts[:2]) != PHASES_PREFIX:
            continue
        try:
            number = float(parts[2].split("-")[0])
        except ValueError:
            continue
        if number < floor or not parts[3].endswith("-VERIFICATION.md"):
            continue
        text = (overlay or {}).get(path)
        if text is None:
            text = blob_text(blob)
        count += "status: passed" in text
    return count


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
    counts = floor_counts(head, FIRST_CHECKED_PHASE)
    judged, unjudged = counts["judged"], counts["unjudged"]
    coarse_summaries, coarse_inst = counts["coarse_summaries"], counts["coarse_inst"]
    coarse_passed = counts["coarse_passed"]  # 84-06, CR84G-WR-01
    assert judged["sum"] == coarse_summaries
    assert judged["val"] == coarse_passed
    assert judged["inst_a"] == coarse_inst - len(unjudged), f"unjudged: {unjudged}"
    # 84-05 guards at HEAD (CR-03, CR-04); their helpers are shown to fire at PINNED below
    passed, unknown = counts["passed"], counts["unknown"]
    assert unknown == []
    # duplicates the coarse_passed assertion (CR84G2-IN-01); removal needs a ruling (T-84-58)
    assert judged["val"] == passed
    assert unallowed_unjudged(unjudged) == []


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
    # 85-07 plants (D85-01, WR-02): dropped or partly-done requirements without "contribut"
    sum_missed: list[str] = []
    for label, front_lines, kind in (
        ("sum-completed-empty", ("requirements-completed: []",), "uncovered: CLEND-01"),
        ("sum-partial-key",
         ("requirements-completed: [CLEND-01]", "requirements-partial: [CLEND-01]"),
         "form: forbidden key line"),
        ("sum-status-not-complete",
         ("requirements-completed: []",
          "requirements_status: CLEND-01 partly done; not complete"),
         "form: forbidden key line"),
        ("sum-legacy-requirements",
         ("requirements-completed: [CLEND-01]", "requirements: [CLEND-01]"),
         "form: forbidden key line"),
        ("sum-partial-word", ("requirements-completed: [CLEND-01]", "notes: partial"),
         "form: partial or not-complete line"),
    ):
        if not any(kind in p for p in planted(*front_lines)):
            sum_missed.append(label)
    assert sum_missed == [], f"sum plants not caught: {sum_missed}"


def test_r_val_is_load_bearing(rules: tuple[tuple[str, Rule], ...] = RULES) -> None:
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=rules)
    expected = {f"{PHASE_DIRS_AT_PINNED[n]}/{n}-VALIDATION.md" for n in VAL_TARGETS}
    assert problem_files(problems, "val") == expected
    problems, _, _ = judge(PINNED, PINNED_FLOOR, rules=_without(rules, "val"))
    assert problem_files(problems, "val") == set()

    # 84-05 plants (CR-02, CR-03), in memory over the real 82 blobs at PINNED
    only_val = tuple(rule for rule in rules if rule[0] == "val")
    pinned_view = View(PINNED, PINNED_FLOOR)
    validation = _at_pinned("82-VALIDATION.md")
    verification = _at_pinned("82-VERIFICATION.md")
    validation_text = pinned_view.text(validation) or ""
    verification_text = pinned_view.text(verification) or ""
    validation_line = "\nstatus: approved\n"
    verification_line = "\nstatus: passed\n"
    assert validation_text.count(validation_line) == 1
    assert verification_text.count(verification_line) == 1

    def validation_as(line: str) -> str:
        return validation_text.replace(validation_line, f"\n{line}\n", 1)

    def verification_as(line: str) -> str:
        return verification_text.replace(verification_line, f"\n{line}\n", 1)

    draft = validation_as("status: draft")
    plants: tuple[tuple[str, dict[str, str]], ...] = (
        ("val-plain-draft (control)", {validation: draft}),
        ("val-quoted-draft", {validation: validation_as('status: "draft"')}),
        ("val-commented-draft", {validation: validation_as("status: draft  # wip")}),
        ("val-capital-draft", {validation: validation_as("status: Draft")}),
        ("ver-double-quoted-passed",
         {validation: draft, verification: verification_as('status: "passed"')}),
        ("ver-single-quoted-passed",
         {validation: draft, verification: verification_as("status: 'passed'")}),
        ("ver-commented-passed",
         {validation: draft, verification: verification_as("status: passed  # ok")}),
        ("ver-capital-passed",
         {validation: draft, verification: verification_as("status: Passed")}),
        ("val-block-scalar", {validation: validation_as("status: |")}),
        ("val-tagged-draft", {validation: validation_as("status: !!str draft")}),
    )
    missed: list[str] = []
    for label, overlay in plants:
        found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_val, overlay=overlay)
        if validation not in problem_files(found, "val"):
            missed.append(label)
    quoted = {verification: verification_as('status: "passed"')}
    coarse_passed, _ = coarse_verification(PINNED, PINNED_FLOOR, quoted)
    _, quoted_judged, _ = judge(PINNED, PINNED_FLOOR, rules=only_val, overlay=quoted)
    if coarse_passed != quoted_judged["val"]:
        missed.append("coarse-quoted-passed")
    assert missed == [], f"plants not caught: {missed}"
    # ver-unknown-complete: the unknown-status refusal the floor test relies on fires
    complete = {verification: verification_as("status: complete")}
    assert coarse_verification(PINNED, PINNED_FLOOR, complete)[1] == [verification]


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

    if clause == "a":
        # 84-05 plants (CR-04, CR-05), in memory over the real 82 blobs at PINNED
        only_a = tuple(rule for rule in rules if rule[0] == "inst_a")
        pinned_view = View(PINNED, PINNED_FLOOR)
        gaps = _at_pinned("82-REVIEW-GAPS.md")
        review = _at_pinned("82-REVIEW.md")
        gaps_text = pinned_view.text(gaps) or ""
        review_text = pinned_view.text(review) or ""
        gaps_line = "\nreviewed: 2026-12-10T00:00:00Z\n"
        review_line = "\nreviewed: 2026-12-10T20:02:02Z\n"
        assert gaps_text.count(gaps_line) == 1
        assert review_text.count(review_line) == 1

        def review_as(value: str) -> dict[str, str]:
            return {review: review_text.replace(review_line, f"\nreviewed: {value}\n", 1)}

        no_key = {gaps: gaps_text.replace(gaps_line, "\n", 1)}
        inst_plants: tuple[tuple[str, str, dict[str, str]], ...] = (
            ("inst-no-key", gaps, no_key),
            ("inst-reviewed_at", gaps,
             {gaps: gaps_text.replace(gaps_line, "\nreviewed_at: 2026-12-10T12:00:00Z\n", 1)}),
            ("inst-capital-Reviewed", gaps,
             {gaps: gaps_text.replace(gaps_line, "\nReviewed: 2026-12-10T12:00:00Z\n", 1)}),
            ("inst-midnight-ms-Z", review, review_as("2026-12-10T00:00:00.000Z")),
            ("inst-midnight-minus-zero", review, review_as("2026-12-10T00:00:00-00:00")),
            ("inst-midnight-tenths-Z", review, review_as("2026-12-10T00:00:00.0Z")),
            ("inst-midnight-utc-in-offset", review, review_as("2026-12-09T19:00:00-05:00")),
            # 85-06 plants (D85-01): WR-01, IN-01, CR84G2-WR-01, CR84G2-WR-02
            ("inst-secondary-both-keys", gaps,
             {gaps: gaps_text.replace(
                 gaps_line, "\nverified: 2026-12-12T12:00:00Z\nreviewed: 2026-12-10T00:00:00Z\n", 1
             )}),
            ("inst-impossible-date", review, review_as("2026-02-30T10:00:00Z")),
            ("inst-overflow-own-midnight", review, review_as("0001-01-01T00:00:00+05:00")),
            ("inst-midnight-own-offset", review, review_as("2026-12-10T00:00:00+05:00")),
        )
        missed: list[str] = []
        for label, path, overlay in inst_plants:
            try:
                found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_a, overlay=overlay)
            except (ValueError, OverflowError) as exc:
                missed.append(f"{label}: {type(exc).__name__}")
                continue
            mine = [p for p in found if p.startswith(f"inst_a {path}: ")]
            if path not in problem_files(found, "inst_a") or not all(": (a) " in p for p in mine):
                missed.append(label)
        assert missed == [], f"plants not caught: {missed}"
        # control: one second past midnight is not a placeholder
        found, _, _ = judge(
            PINNED, PINNED_FLOOR, rules=only_a, overlay=review_as("2026-12-10T00:00:01.000Z")
        )
        assert review not in problem_files(found, "inst_a")
        # 85-06 quiet controls (CR84G2-WR-01): real instants judged without raising, not reported
        quiet: list[str] = []
        for label, value in (
            ("quiet-0001-03h", "0001-01-01T03:00:00+05:00"),
            ("quiet-9999-23h", "9999-12-31T23:00:00-05:00"),
        ):
            try:
                found, _, _ = judge(PINNED, PINNED_FLOOR, rules=only_a, overlay=review_as(value))
            except (ValueError, OverflowError) as exc:
                quiet.append(f"{label}: {type(exc).__name__}")
                continue
            if review in problem_files(found, "inst_a"):
                quiet.append(label)
        assert quiet == [], f"quiet controls failed: {quiet}"
        # 85-06 mutant leg (CR84G2-WR-02): a UTC-only is_midnight misses the own-offset plant,
        # so inst-midnight-own-offset is what pins the own-offset leg
        mutant = (("inst_a", functools.partial(rule_inst_a, midnight=utc_only)),)
        found, _, _ = judge(
            PINNED, PINNED_FLOOR, rules=mutant, overlay=review_as("2026-12-10T00:00:00+05:00")
        )
        assert review not in problem_files(found, "inst_a")
        # disarm leg, not a RED (true at BASE and after the fix): the helper the floor test
        # calls at HEAD fires on a key-less secondary file outside INST_NO_KEY_ALLOWED
        assert unallowed_unjudged(judge(PINNED, PINNED_FLOOR, overlay=no_key)[2]) == [gaps]

    if clause == "c":
        # 85-07 plants (D85-01, IN-02): a 7-hex or uppercase citation of a later commit
        only_c = tuple(rule for rule in rules if rule[0] == "inst_c")
        review = _at_pinned("82-REVIEW.md")
        review_text = View(PINNED, PINNED_FLOOR).text(review) or ""
        cite_plants: tuple[tuple[str, str], ...] = (
            ("cite-7-hex", "\nSee " + PINNED[:7] + ".\n"),
            ("cite-upper-hex", "\nSee " + PINNED[:10].upper() + ".\n"),
        )
        missed = []
        for label, line in cite_plants:
            found, _, _ = judge(
                PINNED, PINNED_FLOOR, rules=only_c, overlay={review: review_text + line}
            )
            if review not in problem_files(found, "inst_c"):
                missed.append(label)
        assert missed == [], f"plants not caught: {missed}"


def test_placeholder_suffixes_are_subsumed_by_is_midnight() -> None:
    """85-06 (CR84G-IN-01): every placeholder suffix is midnight; rule_inst_a has no suffix test."""
    assert all(is_midnight("2026-12-10" + suffix) for suffix in PLACEHOLDER_SUFFIXES)
    tree = ast.parse(inspect.getsource(rule_inst_a))
    named = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Name) and node.id == "PLACEHOLDER_SUFFIXES"
    ]
    assert named == [], "rule_inst_a still tests PLACEHOLDER_SUFFIXES beside is_midnight"


def test_the_floor_is_load_bearing() -> None:
    problems, judged, _ = judge(PINNED, PINNED_FLOOR)
    assert problems and all(count > 0 for count in judged.values())
    problems, judged, unjudged = judge(PINNED, FIRST_CHECKED_PHASE)
    assert problems == [] and unjudged == []
    assert all(count == 0 for count in judged.values())


# --------------------------------------------------------------------------- 85-08 plants


def test_the_coarse_scope_count_sees_lowercase_and_nested_paths() -> None:
    """IN-04: a lowercase or nested record is counted, so the floor equalities fail closed."""
    paths = (
        ".planning/phases/84-x/84-01-SUMMARY.md",
        ".planning/phases/84-x/84-01-summary.md",
        ".planning/phases/84-x/sub/84-01-SUMMARY.md",
        ".planning/phases/84-x/84-review.md",
        ".planning/phases/83-x/83-01-SUMMARY.md",
    )
    assert coarse_scope_counts(paths) == (3, 1)


def test_the_floor_val_count_follows_the_frontmatter(
    passed_counter: PassedCounter | None = None,
) -> None:
    """CR84G2-WR-03: the floor's passed count follows the status, not a body substring."""
    verification = _at_pinned("82-VERIFICATION.md")
    text = View(PINNED, PINNED_FLOOR).text(verification) or ""
    line = "\nstatus: passed\n"
    assert text.count(line) == 1
    overlays = {
        "quoted-passed": text.replace(line, '\nstatus: "passed"\n', 1),
        "gaps-found-quoting-passed": text.replace(line, "\nstatus: gaps_found\n", 1)
        + "\nEarlier text said `status: passed`.\n",
    }
    for label, planted in overlays.items():
        counts = floor_counts(PINNED, PINNED_FLOOR, {verification: planted}, passed_counter)
        assert counts["judged"]["val"] == counts["coarse_passed"], label


def test_the_floor_comparison_calls_coarse_verification_once() -> None:
    """CR84G2-IN-01: the floor's two passed values come from one coarse_verification call."""
    calls = 0
    for function in (floor_counts, test_the_recurrence_floor_is_pinned):
        tree = ast.parse(inspect.getsource(function))
        calls += sum(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "coarse_verification"
            for node in ast.walk(tree)
        )
    assert calls == 1


def test_the_module_docstring_dates_the_utc_judgement_to_84_06() -> None:
    """CR84G2-IN-02: only the 84-06 paragraph credits the UTC midnight judgement."""
    paragraphs = (__doc__ or "").split("\n\n")
    p05 = [p for p in paragraphs if p.startswith("84-05")]
    p06 = [p for p in paragraphs if p.startswith("84-06")]
    assert len(p05) == 1 and len(p06) == 1
    assert "UTC" not in p05[0]
    assert "UTC" in p06[0]
