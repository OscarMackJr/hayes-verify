"""v6.6 dispatch check (DGOV-01, D65-05..07, R65-01..03).

Reads only plan text, the rule file `.planning/v6.6-DISPATCH-RULE.md` and one
`git ls-tree -r --name-only -z` listing at the pinned v6.6 base. It never names HEAD.

Usage: `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py [--self-test]`.
The default run prints `PLAN <path> OK` per clean plan, `PROBLEM <sid> <where> <detail>` per
problem, `PLANS <n>` and last `PROBLEMS <n>`.
"""
from __future__ import annotations

import fnmatch
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "fdd84a4be90902d9365e6bfad4857f6ca974ddb8"
RULE = ".planning/v6.6-DISPATCH-RULE.md"
RULE_PREFIX_LENGTH = 11308
RULE_PREFIX_SHA256 = "5bfa5c8556c4637c5cf3a7562d317caa005df2553910939b4d08e0eb326b4be8"
HEADING = "## Permitted paths (v6.6 dispatch rule)"
PREFIXES = (
    ("- src/: ", "src/"),
    ("- schemas/: ", "schemas/"),
    ("- tests/: ", "tests/"),
    ("- docs/: ", "docs/"),
    ("- scripts/: ", "scripts/"),
    ("- .planning/ (only these): ", ".planning/"),
)
PLAN_RE = re.compile(
    r"^\.planning/phases/(6[5-9](?:\.[0-9]+)?)-[^/]+/(6[5-9](?:\.[0-9]+)?)-[0-9]{2}-PLAN\.md$"
)
PHASE_DIR_RE = re.compile(r"^6[5-9]")
NEVER_GLOBS = (
    ("src/hayes_verify/aa4_*.py", 8),
    ("src/hayes_verify/demo1a_*.py", 19),
    ("src/hayes_verify/demo1b_*.py", 9),
    ("src/hayes_verify/demo2_*.py", 2),
    ("src/hayes_verify/demo3_*.py", 5),
    ("docs/demo1a/*", 24),
    ("docs/demo1b/*", 12),
    ("schemas/demo1a_*", 6),
    ("schemas/demo1b_*", 2),
)
NEVER_PATHS = (
    "src/hayes_verify/fixture_package_launcher.py",
    "schemas/aa4_sealed_run_record.schema.json",
    ".gitignore",
    "CLAUDE.md",
    ".planning/v4.1-DEMO1B-CONSUMPTION.json",
    ".planning/v4.1-MILESTONE-AUDIT.md",
    ".planning/milestones/v4.1-MILESTONE-AUDIT.md",
)
NEVER_ABSENT = ".planning/milestones/v4.1-MILESTONE-AUDIT.md"
RUN_SERVICE_RE = re.compile(r"^src/hayes_verify/run_service_[^/]*\.py$")
PATH_LIST_RE = re.compile(r"^`[^`]+`(, `[^`]+`)*$")
SEAM_HEAD = "## Seam -- Phase "
SEAM_HEAD_RE = re.compile(r"^## Seam -- Phase (6[5-9](?:\.[0-9]+)?)$")
NEXT_HEADING_RE = re.compile(r"^#{1,6} ")
GIT_ARGV = ["git", "ls-tree", "-r", "--name-only", "-z", BASE]
SUBRULES = (
    "D.census", "D.heading", "D.lines", "D.form", "D.dir", "D.scripts", "D.union", "D.cite",
    "D.never", "D.seam", "D.new", "R.prefix", "R.seam",
)


def _g(off: frozenset[str], sid: str) -> bool:
    return sid not in off


def base_paths(run=subprocess.run) -> set[str]:
    done = run(list(GIT_ARGV), cwd=str(ROOT), capture_output=True, check=True)
    return {p for p in done.stdout.decode("utf-8").split("\x00") if p}


def is_never(path: str) -> bool:
    if path in NEVER_PATHS:
        return True
    return any(fnmatch.fnmatchcase(path, glob) for glob, _ in NEVER_GLOBS)


def parse_list(value: str) -> list[str] | None:
    if value == "none":
        return []
    if not PATH_LIST_RE.match(value):
        return None
    return [item[1:-1] for item in value.split(", ")]


def bad_form(path: str) -> str | None:
    if path.startswith("/") or "\\" in path:
        return "absolute or backslash"
    if any(seg in ("", "..", ".") for seg in path.split("/")):
        return "empty, '.' or '..' segment"
    return None


def parse_seams(rule_text: str, errors: list[str] | None = None) -> dict:
    errs = errors if errors is not None else []
    seams: dict[str, tuple[set[str], set[str]]] = {}
    lines = rule_text.split("\n")
    for i, line in enumerate(lines):
        if not line.startswith(SEAM_HEAD):
            continue
        m = SEAM_HEAD_RE.match(line)
        rest = lines[i + 1:i + 4]
        if not m or len(rest) < 2:
            errs.append(f"malformed seam heading or truncated section at line {i + 1}")
            continue
        parts = []
        for line2, pre in zip(rest[:2], ("- existing: ", "- new: ")):
            got = parse_list(line2[len(pre):]) if line2.startswith(pre) else None
            if got is None or any(bad_form(p) for p in got):
                errs.append(f"phase {m.group(1)}: bad {pre.strip()!r} line")
                got = []
            parts.append(set(got))
        if len(rest) > 2 and rest[2] != "":
            errs.append(f"phase {m.group(1)}: extra line after the seam section")
        if m.group(1) in seams:
            errs.append(f"phase {m.group(1)}: seam heading appears twice")
            continue
        for p in sorted(parts[0] | parts[1]):
            if is_never(p):
                errs.append(f"phase {m.group(1)}: seam lists never-edited path {p}")
        seams[m.group(1)] = (parts[0], parts[1])
    return seams


def check_rule(rule_bytes: bytes, off: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if _g(off, "R.prefix"):
        if len(rule_bytes) < RULE_PREFIX_LENGTH:
            out.append(("R.prefix", f"rule has {len(rule_bytes)} bytes, prefix pin needs more"))
        elif hashlib.sha256(rule_bytes[:RULE_PREFIX_LENGTH]).hexdigest() != RULE_PREFIX_SHA256:
            out.append(("R.prefix", "the pinned Phase 65 prefix changed (append-only rule)"))
        if b"\r" in rule_bytes:
            out.append(("R.prefix", "CR byte in the rule file"))
    errs: list[str] = []
    parse_seams(rule_bytes.decode("utf-8", "replace"), errs)
    if _g(off, "R.seam"):
        out.extend(("R.seam", e) for e in errs)
    return out


def census(rels: list[str], off: frozenset[str] = frozenset()):
    plans, out = [], []
    for rel in rels:
        m = PLAN_RE.match(rel)
        if m and m.group(1) == m.group(2):
            plans.append(rel)
        elif _g(off, "D.census"):
            out.append(("D.census", f"{rel} is not a well-numbered v6.6 plan file"))
    if not plans and _g(off, "D.census"):
        out.append(("D.census", "zero v6.6 plans found"))
    return plans, out


def parse_frontmatter_files(plan_text: str) -> list[str] | None:
    if not plan_text.startswith("---\n"):
        return None
    end = plan_text.find("\n---\n", 3)
    if end < 0:
        return None
    lines = plan_text[4:end].split("\n")
    for i, line in enumerate(lines):
        if line == "files_modified: []":
            return []
        if line == "files_modified:":
            got = []
            for item in lines[i + 1:]:
                if not item.startswith("  - "):
                    break
                got.append(item[4:].strip())
            return got
    return None


def check_plan(rel, text, base, seams, off=frozenset()) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    m = PLAN_RE.match(rel)
    phase = m.group(1) if m else ""
    seam_existing, seam_new = seams.get(phase, (set(), set()))
    if _g(off, "D.cite") and ".planning/v6.6-DISPATCH-RULE.md" not in text:
        out.append(("D.cite", "the plan does not cite .planning/v6.6-DISPATCH-RULE.md"))
    lines = text.split("\n")
    heads = [i for i, line in enumerate(lines) if line == HEADING]
    if len(heads) != 1 and _g(off, "D.heading"):
        out.append(("D.heading", f"{len(heads)} permitted-paths heading lines, need 1"))
    if not heads:
        return out
    body = []
    for line in lines[heads[0] + 1:]:
        if NEXT_HEADING_RE.match(line):
            break
        if line.strip():
            body.append(line)
    order = [next((k for k, (pre, _) in enumerate(PREFIXES) if b.startswith(pre)), -1)
             for b in body]
    if order != list(range(len(PREFIXES))) and _g(off, "D.lines"):
        out.append(("D.lines", f"section lines are not the six prefixed lines in order: {order}"))
    listed: list[str] = []
    for b, k in zip(body, order):
        if k < 0:
            continue
        pre, directory = PREFIXES[k]
        got = parse_list(b[len(pre):])
        if got is None:
            if _g(off, "D.form"):
                out.append(("D.form", f"line {pre.strip()!r} is not none or backticked paths"))
            continue
        if directory == "scripts/" and got and _g(off, "D.scripts"):
            out.append(("D.scripts", "the scripts/ line must be none"))
        for p in got:
            if p in listed and _g(off, "D.form"):
                out.append(("D.form", f"duplicate path {p}"))
            listed.append(p)
            if is_never(p) and _g(off, "D.never"):
                out.append(("D.never", f"never-edited path {p}"))
                continue
            why = bad_form(p)
            if why and _g(off, "D.form"):
                out.append(("D.form", f"{p}: {why}"))
            if not p.startswith(directory) and _g(off, "D.dir"):
                out.append(("D.dir", f"{p} is not under {directory}"))
            if p in base:
                if p not in seam_existing and _g(off, "D.seam"):
                    out.append(("D.seam", f"existing {p} is not in the Phase {phase} seam"))
            elif RUN_SERVICE_RE.match(p):
                if _g(off, "D.new"):
                    out.append(("D.new", f"new run_service module {p} (R45-04)"))
            elif not p.startswith(".planning/") and p not in seam_new and _g(off, "D.new"):
                out.append(("D.new", f"new {p} is not in the Phase {phase} seam"))
    files = parse_frontmatter_files(text)
    if (files is None or set(files) != set(listed)) and _g(off, "D.union"):
        out.append(("D.union", f"listed {sorted(set(listed))} != files_modified {files}"))
    return out


def walk_plans() -> list[str]:
    rels = []
    for d in sorted((ROOT / ".planning" / "phases").iterdir()):
        if d.is_dir() and PHASE_DIR_RE.match(d.name):
            rels.extend(f.relative_to(ROOT).as_posix() for f in sorted(d.rglob("*-PLAN.md")))
    return rels


def default_run() -> int:
    rule_bytes = (ROOT / RULE).read_bytes()
    problems = [(s, "RULE", d) for s, d in check_rule(rule_bytes)]
    seams = parse_seams(rule_bytes.decode("utf-8", "replace"))
    plans, cen = census(walk_plans())
    problems += [(s, "CENSUS", d) for s, d in cen]
    base = base_paths()
    for rel in plans:
        got = check_plan(rel, (ROOT / rel).read_bytes().decode("utf-8"), base, seams)
        problems += [(s, rel, d) for s, d in got]
        if not got:
            print(f"PLAN {rel} OK")
    for sid, where, detail in problems:
        print(f"PROBLEM {sid} {where} {detail}")
    print(f"PLANS {len(plans)}")
    print(f"PROBLEMS {len(problems)}")
    return 0 if not problems and plans else 1


# ---------------------------------------------------------------- self-test (in memory)
SEAMS65 = {"65": ({"src/hayes_verify/run_service_entry.py",
                   "tests/test_run_service_applicability_pin.py",
                   "tests/test_run_service_crash_matrix.py"}, set())}
SYNTH_BASE = {"src/hayes_verify/run_service_entry.py", "src/hayes_verify/run_service_store.py",
              "tests/test_run_service_applicability_pin.py",
              "tests/test_run_service_crash_matrix.py", ".planning/STATE.md", "CLAUDE.md"}
P65 = ".planning/phases/65-x/65-01-PLAN.md"
P66 = ".planning/phases/66-x/66-01-PLAN.md"


def synth(entries=None, files=None, cite=True, section=None, drop=(), swap=False):
    vals = {k: [] for k in range(len(PREFIXES))}
    vals.update(entries or {})
    rows = []
    for k, (pre, _) in enumerate(PREFIXES):
        v = vals[k]
        rows.append(pre + (v if isinstance(v, str) else
                           (", ".join(f"`{p}`" for p in v) if v else "none")))
    if swap:
        rows[0], rows[1] = rows[1], rows[0]
    rows = [r for k, r in enumerate(rows) if k not in drop]
    if section is None:
        section = HEADING + "\n\n" + "\n".join(rows) + "\n"
    if files is None:
        files = [p for v in vals.values() if not isinstance(v, str) for p in v]
    fm = "files_modified:\n" + "".join(f"  - {p}\n" for p in files) if files else \
        "files_modified: []\n"
    cites = "Dispatch cites `.planning/v6.6-DISPATCH-RULE.md`.\n\n" if cite else ""
    return "---\nphase: x\n" + fm + "autonomous: true\n---\n\n" + cites + section + \
        "\n## Dispatch\n\nx\n"


def run_plan(text, rel=P65, base=None, off=frozenset()):
    return check_plan(rel, text, SYNTH_BASE if base is None else base, SEAMS65, off)


def self_test() -> int:
    real_base = base_paths()
    real_rule = (ROOT / RULE).read_bytes()
    results: list[tuple[str, bool]] = []

    def case(name, fn):
        try:
            ok = bool(fn())
        except Exception as exc:  # noqa: BLE001 - an exception in a case is a FAIL
            print(f"  exception in {name}: {exc!r}")
            ok = False
        results.append((name, ok))
        print(f"CASE {name} {'ok' if ok else 'FAIL'}")

    def sids(problems):
        return {s for s, _ in problems}

    entry = "src/hayes_verify/run_service_entry.py"
    pin = "tests/test_run_service_applicability_pin.py"
    case("positive-control", lambda: run_plan(
        synth({0: [entry], 2: [pin], 5: [".planning/phases/65-x/65-NOTE.md"]})) == [])
    line_of = {"src/": 0, "schemas/": 1, "docs/": 3, ".planning/": 5}
    never_cases = []
    for glob, _ in NEVER_GLOBS:
        never_cases.append(min(p for p in real_base if fnmatch.fnmatchcase(p, glob)))
    never_cases.extend(NEVER_PATHS)
    for p in never_cases:
        k = next((v for d, v in line_of.items() if p.startswith(d)), 3)
        case(f"never {p}", lambda p=p, k=k: run_plan(synth({k: [p]}), base=real_base)
             == [("D.never", f"never-edited path {p}")])
    neg = {
        "D.seam": lambda off=frozenset(): run_plan(
            synth({0: ["src/hayes_verify/run_service_store.py"]}), off=off),
        "D.new": lambda off=frozenset(): run_plan(
            synth({0: ["src/hayes_verify/run_service_new.py"]}), off=off),
        "D.never": lambda off=frozenset(): run_plan(synth({3: ["CLAUDE.md"]}), off=off),
        "D.heading": lambda off=frozenset(): run_plan(synth(section="no section\n"), off=off),
        "D.lines": lambda off=frozenset(): run_plan(synth(drop=(3,)), off=off),
        "D.scripts": lambda off=frozenset(): run_plan(
            synth({4: [".planning/phases/65-x/n.md"]}), off=off),
        "D.dir": lambda off=frozenset(): run_plan(synth({2: [entry]}), off=off),
        "D.form": lambda off=frozenset(): run_plan(synth({5: [".planning/../x.md"]}), off=off),
        "D.union": lambda off=frozenset(): run_plan(synth({0: [entry]}, files=[pin]), off=off),
        "D.cite": lambda off=frozenset(): run_plan(synth(cite=False), off=off),
        "D.census": lambda off=frozenset(): census(
            [P65, ".planning/phases/65-x/66-01-PLAN.md"], off)[1],
        "R.prefix": lambda off=frozenset(): check_rule(
            real_rule[:100] + bytes([real_rule[100] ^ 1]) + real_rule[101:], off),
        "R.seam": lambda off=frozenset(): check_rule(
            real_rule + b"\n## Seam -- Phase 66\n- existing: none\n", off),
    }
    for sid in ("D.seam", "D.new"):
        case(f"out-of-seam {sid}", lambda sid=sid: sid in sids(neg[sid]()))
    case("new other_new.py -> D.new", lambda: "D.new" in sids(run_plan(
        synth({0: ["src/hayes_verify/other_new.py"]}))))
    case("crash matrix in a Phase 66 plan -> D.seam", lambda: "D.seam" in sids(run_plan(
        synth({2: ["tests/test_run_service_crash_matrix.py"]}), rel=P66)))
    case("existing .planning/STATE.md -> D.seam", lambda: "D.seam" in sids(run_plan(
        synth({5: [".planning/STATE.md"]}))))
    twice = HEADING + "\n\n" + "\n".join(p + "none" for p, _ in PREFIXES) + "\n"
    shape = [
        ("no heading", "D.heading", lambda: neg["D.heading"]()),
        ("two headings", "D.heading", lambda: run_plan(synth(section=twice + "\n" + twice))),
        ("five lines", "D.lines", lambda: neg["D.lines"]()),
        ("two lines swapped", "D.lines", lambda: run_plan(synth(swap=True))),
        ("scripts not none", "D.scripts", lambda: neg["D.scripts"]()),
        ("path under the wrong line", "D.dir", lambda: neg["D.dir"]()),
        ("dotdot path", "D.form", lambda: neg["D.form"]()),
        ("unbackticked entry", "D.form", lambda: run_plan(synth({0: "src/x.py"}))),
        ("duplicate path", "D.form", lambda: run_plan(synth({0: [entry, entry]}))),
        ("union unequal", "D.union", lambda: neg["D.union"]()),
        ("no citation", "D.cite", lambda: neg["D.cite"]()),
        ("mis-numbered plan file", "D.census", lambda: neg["D.census"]()),
        ("zero plans", "D.census", lambda: census([])[1]),
    ]
    for name, sid, fn in shape:
        case(f"shape {name} -> {sid}", lambda sid=sid, fn=fn: sid in sids(fn()))

    def non_vacuity():
        ok = True
        for glob, want in NEVER_GLOBS:
            got = sum(1 for p in real_base if fnmatch.fnmatchcase(p, glob))
            if got != want:
                print(f"  {glob}: {got} at the base, pinned {want}")
                ok = False
        present = [p for p in NEVER_PATHS if p != NEVER_ABSENT]
        return ok and len(present) == 6 and all(p in real_base for p in present) \
            and NEVER_ABSENT not in real_base
    case("non-vacuity on the real base", non_vacuity)

    def base_relativity():
        calls = []

        class Done:
            stdout = b"a/b.py\x00c.md\x00"

        def fake(argv, **kw):
            calls.append(list(argv))
            return Done()
        got = base_paths(fake)
        return calls == [GIT_ARGV] and not any("HEAD" in a for a in calls[0]) \
            and got == {"a/b.py", "c.md"}
    case("base-relativity", base_relativity)
    case("rule real passes", lambda: check_rule(real_rule) == [])
    case("rule changed prefix byte -> R.prefix", lambda: "R.prefix" in sids(neg["R.prefix"]()))
    case("rule appended Phase 66 seam -> no problem", lambda: check_rule(
        real_rule + b"\n## Seam -- Phase 66\n- existing: none\n- new: none\n") == [])
    case("rule malformed seam -> R.seam", lambda: "R.seam" in sids(neg["R.seam"]()))
    case("rule seam naming a never-edited path -> R.seam", lambda: "R.seam" in sids(check_rule(
        real_rule + b"\n## Seam -- Phase 66\n- existing: `.gitignore`\n- new: none\n")))
    case("rule Phase 65 seam parses as pinned", lambda: parse_seams(
        real_rule.decode("utf-8")) == SEAMS65)
    for sid in SUBRULES:
        if sid in neg:
            case(f"strict {sid}", lambda sid=sid: sid in sids(neg[sid]())
                 and sid not in sids(neg[sid](frozenset({sid}))))
    if all(sid in neg for sid in SUBRULES):
        print("COVERAGE OK")
    else:
        print("COVERAGE MISSING", [s for s in SUBRULES if s not in neg])
        results.append(("coverage", False))
    passed = sum(1 for _, ok in results if ok)
    print(f"SELF-TEST {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


def main(argv: list[str]) -> int:
    if not argv:
        return default_run()
    if argv == ["--self-test"]:
        return self_test()
    print("usage: v6.6-DISPATCH-CHECK.py [--self-test]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
