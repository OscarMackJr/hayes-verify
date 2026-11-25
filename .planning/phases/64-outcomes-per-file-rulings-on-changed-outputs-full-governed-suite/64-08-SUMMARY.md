---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 08
subsystem: governance (D64-09 manifest numbers; full-run comparison basis)
tags: [checkpoint, ruling, suite-shards, D64-09, D64-14, F2]
requires: [64-07]
provides: [64-SUITE-PACKET.md, 64-SUITE-RULINGS.md § S2/B1/B2, tests/suite_shards.json per S2]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-SUITE-PACKET.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-08-SUMMARY.md
  modified:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-SUITE-RULINGS.md
    - tests/suite_shards.json
requirements: [WREG-01]
completed: 2026-11-24
---

# Phase 64 Plan 08: S2 / B1 / B2 -- Summary

The developer ruled:
- **S2:** "Minimal: shard-6 and the sum"
- **B1:** "Baselined + no-baseline split (Recommended)"
- **B2:** "Ask per test, grouped by file (Recommended)"

The manifest now holds exactly the Minimal option's bytes. As that option's measured consequence line printed before
the ruling, **the F2 node stays red** (`shard counts sum to 8863, not 9387`). It no longer fails on the floor. Plan
64-09 may proceed.

## Dispatch

Orchestrator plan, run in the main session (64-08 § Dispatch). Governed by `.planning/v6.5-DISPATCH-RULE.md`.
- Paths written: `64-SUITE-PACKET.md`, `64-SUITE-RULINGS.md`, `tests/suite_shards.json` and this SUMMARY.
- `scripts/` was not written: `suite_shard_tools.py collect-check` was used read-only; `measure-record` and
  `union-check` were not used.
- PLAN_BASE: `57be9da609604013c52253115420ebd64b69ee75`
- P0: `065d493be482a22c505c8203153b5ad3bcedc119`

## Task 1 -- measure, build the options, rehearse, packet

- Collect-only at HEAD: `9387 tests collected in 9.80s`, exit 0. UNASSIGNED 0.
- Per shard, collected now vs recorded (AST floor):

  | Shard | Recorded | Collected now | AST floor |
  |---|---|---|---|
  | shard-1 | 46 | 57 | 19 |
  | shard-2 | 1493 | 1534 | 786 |
  | shard-3 | 1151 | 1622 | 1096 |
  | shard-4 | 1497 | 1498 | 897 |
  | shard-5 | 1305 | 1305 | 806 |
  | shard-6 | 1735 | 3371 | 1748 |

- The research § F2 measure (9375) predates REGEN's 12 tests.
- `$SCRATCH/64-08-counts.py` built the three candidates by a bytes edit of scalar lines only. Their measured
  consequences, from the partition test's own functions:
  - Option 1, Minimal, `cc729635...ffce`: counts `["shard counts sum to 8863, not 9387"]`.
  - Option 2, Numbers only, all six, `193eb02e...af29`: no problem.
  - Option 3, Unmeasured form, `6561881b...0aed`: no partition problem.
- **Finding against research § F2:** Minimal does not clear F2.
- D7 rehearsal: `REHEARSALS 7/7`, `COUNTS_EXIT=0`. Each candidate was accepted under an answered record (3). The
  partial case gave `D7.ruled_values`, the off-description case `D7.object` + `D7.lines`, and the question mismatch
  `D7.question`; HEAD as committed gave 0 problems.
- The rehearsal was repeated over the real packet's question and items: 0 D7 problems for each of the 3 options.
- **Addition beyond the plan (orchestrator):** `$SCRATCH/64-08-clonerun.py` committed each candidate in a scratch
  clone at HEAD and ran the nine test files that read the manifest. Off-tree measure; the real repository was not
  written.
  - The clone's own HEAD state gave `8 failed, 204 passed`. These are clone artifacts: the manifest lists 13 untracked
    Wave 2D test files the clone lacks, and the v61/v62 packet nodes are also red there.
  - Delta per option: Minimal none; Numbers only none; Unmeasured form newly red
    `tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them`.
  - These deltas were printed in each option's description.
- Packet: `64-SUITE-PACKET.md` was rendered by `$SCRATCH/64-08-packet.py` and committed alone at
  `a8d201e77f37c047cd86c336582b7156c2c1f1e2`. Task 1 verify: 3 questions, 3 sections, 3 items lines,
  3 consequence-line descriptions, and `MANIFEST_UNTOUCHED`.

## Task 2 -- checkpoint:human-verify (blocking), ruled by the developer, 2026-11-24

Before asking, the orchestrator showed the measured table and each option's measured effect in the session. The three
questions were then asked in one AskUserQuestion call, byte for byte from the packet.

| Id | Selected (verbatim) | Free-text notes |
|---|---|---|
| S2 | "Minimal: shard-6 and the sum" | none |
| B1 | "Baselined + no-baseline split (Recommended)" | none |
| B2 | "Ask per test, grouped by file (Recommended)" | none |

- `$SCRATCH/64-08-record.py` appended the rulings, byte-copying the packet's text. They were committed alone at
  `371e166ac9421b51e6961ed260e58bee3e484377`.
- Task 2 verify: 4 sections (S1, S2, B1, B2), 0 `Not ruled.`, and the record's commit lists only the record.
- The S2 recommendation was option 2. The developer selected option 1. A recommendation is not a ruling, and option
  1's consequences were shown before the ruling.

## Task 3 -- manifest, shard tests, collect-check

- C64-S `709b9ac6a52e18d49c1f6d64322b588500c6eba7` "test(64-08): shard manifest per S2 ruling (D64-09)": name-status
  `M tests/suite_shards.json` only.
  - Before: 16280 B sha256 `f814d39c...8c1b`.
  - After: 16280 B sha256 `cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce`, the packet's
    option 1 hash.
  - The write script asserted both hashes.
- `tests/test_suite_shard_partition.py` + `tests/test_suite_shard_completeness.py` gave `1 failed, 14 passed in
  23.31s`, `PYTEST_EXIT=1`. The FAILED set is exactly
  `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`
  (`'shard counts sum to 8863, not 9387'`), the set option 1's consequence line implied. There is no other red.
- `scripts/suite_shard_tools.py collect-check` (via `$SCRATCH/64-08-collectcheck.py`): all collect exits 0;
  `whole 9387 shards [57, 1534, 1622, 1498, 1305, 3371]`; `PROBLEMS 0`.
- CHECK64 `--end HEAD` after C64-S: `PROBLEMS 0`. D7.question and D7.ruled_values hold, and the inherited D7
  comparisons pass over the reverted manifest.

## For plan 64-09

- F2 stays red under the S2 ruling, which is what the ruling's printed consequence says. 64-09 lists it as
  `PRIOR <node> ## S2 "Minimal: shard-6 and the sum" (371e166ac9)`.
- B1 fixes the classifier basis to BASELINED / NO_BASELINE-PASS / NO_BASELINE-RED.
- B2 fixes NO_BASELINE reds to per-test asks grouped by file (R64-07 pair form).
- The manifest `seconds` remain unmeasured since Phase 33/45 (Phase 55 measured shard-6 at 4121 s).

## Deviations

- The scratch-clone reader-test measure (above) was added by the orchestrator so that each option's consequences
  covered every reader of the manifest, not only the partition functions.
- The S2 question's collect-only figure is 9387 (measured at HEAD), not research's 9375.

## Enforcing scratch scripts (64-01 § Common)

`$SCRATCH/64-08-counts.py`, sha256 `dbfe16e9882e2ea2544dca4cf1b0b726bf9be5c678abbe46f974fec01454d055`:

```python
"""Scratch (64-08 Task 1, orchestrator): measure shard counts at HEAD, build the three S2 candidate manifests by a
bytes edit of scalar lines only, print each candidate's measured consequences under the partition test's own
functions, and rehearse CHECK64 leg_d7 in memory over answered S2 records.

Inputs: $SCRATCH/64-08-collect.txt (`pytest -q --collect-only -p tests.aa4_suite_netblock` at HEAD).
Writes only into SCRATCH: 64-08-cand-<k>.json (k = 1..3) and 64-08-options.json.
Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
"""

import difflib
import hashlib
import json
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
MANIFEST = "tests/suite_shards.json"
QUESTION = "PLACEHOLDER-QUESTION"  # the rehearsal uses its own synthetic question line; the packet renders the real one

part = runpy.run_path(str(ROOT / "tests" / "test_suite_shard_partition.py"), run_name="partition")
check64 = runpy.run_path(str(ROOT / PH64 / "64-DISPATCH-CHECK.py.txt"), run_name="check64")

head_raw = subprocess.run(["git", "show", f"HEAD:{MANIFEST}"], capture_output=True, check=True, cwd=ROOT).stdout
tree_raw = (ROOT / MANIFEST).read_bytes()
assert head_raw == tree_raw, "the tree's manifest differs from HEAD"
head = json.loads(head_raw.decode("utf-8"))
print(f"HEAD manifest {len(head_raw)} B sha256 {hashlib.sha256(head_raw).hexdigest()}")

# ---- measured counts: partition the collected ids by the manifest's file lists
text = (SCRATCH / "64-08-collect.txt").read_bytes().decode("utf-8")
ids = [line.strip() for line in text.splitlines() if "::" in line]
total_line = [line for line in text.splitlines() if "tests collected" in line]
assert len(ids) == len(set(ids)), "duplicate collected ids"
owner = {f: s["name"] for s in head["shards"] for f in s["files"]}
counts = {s["name"]: 0 for s in head["shards"]}
unassigned = []
for nid in ids:
    f = nid.split("::", 1)[0]
    if f in owner:
        counts[owner[f]] += 1
    else:
        unassigned.append(nid)
floors = [part["ast_floor"](s["files"], ROOT) for s in head["shards"]]
measured_total = len(ids)
print(f"collect-only: {total_line}; ids {measured_total}; UNASSIGNED {len(unassigned)}")
table = []
for s, fl in zip(head["shards"], floors):
    row = (s["name"], s["collected"], counts[s["name"]], fl, counts[s["name"]] - s["collected"])
    table.append(row)
    print("TABLE %s recorded %d collected %d floor %d delta %+d" % row)
print(f"TABLE sum recorded {head['unsharded_collected']} collected {measured_total}")
assert not unassigned and sum(counts.values()) == measured_total


# ---- candidate bytes: edit only the scalar lines
def set_top(lines, key, lit):
    want = [i for i, x in enumerate(lines) if x.startswith(f'  "{key}": '.encode())]
    assert len(want) == 1, key
    lines[want[0]] = f'  "{key}": {lit},'.encode()


def set_shard(lines, i, key, lit):
    name = [j for j, x in enumerate(lines) if x == f'      "name": "shard-{i + 1}",'.encode()]
    assert len(name) == 1
    prefix = f'      "{key}": '.encode()
    hit = [j for j in range(name[0] + 1, len(lines)) if lines[j].startswith(prefix)][0]
    comma = b"," if lines[hit].endswith(b",") else b""
    lines[hit] = prefix + lit.encode() + comma


def lit(v):
    return json.dumps(v)


def build(changes):
    """changes: list of (path, new value); returns bytes and the D7 item list (changed items only)."""
    lines = head_raw.split(b"\n")
    items = []
    for path, new in changes:
        if path.startswith("shards["):
            i = int(path[7:path.index("]")])
            key = path[path.index("].") + 2:]
            old = head["shards"][i][key]
            if old == new and type(old) is type(new):
                continue
            set_shard(lines, i, key, lit(new))
        else:
            old = head[path]
            if old == new and type(old) is type(new):
                continue
            set_top(lines, path, lit(new))
        items.append((path, lit(old), lit(new)))
    return b"\n".join(lines), items


names = [s["name"] for s in head["shards"]]
opts = {
    1: ("Minimal: shard-6 and the sum",
        [("shards[5].collected", counts["shard-6"]), ("unsharded_collected", measured_total)]),
    2: ("Numbers only, all six",
        [(f"shards[{i}].collected", counts[n]) for i, n in enumerate(names)]
        + [("unsharded_collected", measured_total)]),
    3: ("Unmeasured form",
        [("measured", False), ("unsharded_collected", None)]
        + [(f"shards[{i}].collected", None) for i in range(6)]
        + [(f"shards[{i}].seconds", None) for i in range(6)]),
}

disk = part["discover_test_files"](ROOT)
RED = {
    "shape": "test_the_manifest_has_the_pinned_shape_and_three_shards",
    "counts": "test_the_recorded_collected_counts_sum_and_clear_the_ast_floor",
    "ceiling": "test_every_measured_shard_is_under_the_sixty_minute_ceiling",
    "partition": "test_every_test_file_is_assigned_to_exactly_one_shard",
}


def consequences(raw):
    m = json.loads(raw.decode("utf-8"))
    res = {
        "shape": part["manifest_shape_problems"](m),
        "counts": part["count_problems"](m, floors),
        "ceiling": part["ceiling_problems"](m),
        "partition": part["partition_problems"](m, disk),
    }
    red = [RED[k] for k in ("shape", "counts", "ceiling", "partition") if res[k]]
    line = (f"shape {json.dumps(res['shape'])}; counts {json.dumps(res['counts'])}; "
            f"ceiling {json.dumps(res['ceiling'])}; partition {json.dumps(res['partition'])}; "
            f"partition tests red: {', '.join(red) if red else 'none'}")
    return line, red


head_line, head_red = consequences(head_raw)
print(f"CONSEQ head (no change / Stop): {head_line}")
out = {"head": {"sha256": hashlib.sha256(head_raw).hexdigest(), "length": len(head_raw), "consequence": head_line,
                "red": head_red},
       "table": table, "measured_total": measured_total, "collect_line": total_line,
       "recorded_total": head["unsharded_collected"], "options": {}}
for k, (label, changes) in opts.items():
    raw, items = build(changes)
    cand = json.loads(raw.decode("utf-8"))
    assert [s["files"] for s in cand["shards"]] == [s["files"] for s in head["shards"]], "files changed"
    (SCRATCH / f"64-08-cand-{k}.json").write_bytes(raw)
    line, red = consequences(raw)
    diff = "\n".join(difflib.unified_diff(head_raw.decode().split("\n"), raw.decode().split("\n"),
                                          f"a/{MANIFEST}", f"b/{MANIFEST}", lineterm=""))
    item_line = "; ".join(f"{p} {o} -> {n}" for p, o, n in items)
    sha = hashlib.sha256(raw).hexdigest()
    out["options"][str(k)] = {"label": label, "sha256": sha, "length": len(raw), "items": item_line,
                              "consequence": line, "red": red, "diff": diff}
    print(f"OPTION {k} {label!r}: {len(raw)} B sha256 {sha}")
    print(f"  items: {item_line}")
    print(f"  {line}")

# ---- rehearse CHECK64 leg_d7 over answered S2 records (in memory)
s1 = (ROOT / PH64 / "64-SUITE-RULINGS.md").read_bytes().decode("utf-8")


def packet(item_lines):
    body = ["# synthetic suite packet (rehearsal)", "", "## S2 -- tests/suite_shards.json numbers", "",
            "- Header: S2 numbers", f"- Question: {QUESTION}"]
    for k in (1, 2, 3):
        body += [f"- Option {k} label: {opts[k][0]}", f"- Option {k} description: d", f"- Option {k} items: {item_lines[k]}"]
    body += ["- Option 4 label: Stop", "- Option 4 description: d", ""]
    return "\n".join(body)


def record(label, question=QUESTION):
    return (s1 + "\n## S2 -- tests/suite_shards.json numbers\n\n"
            "**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.\n\n"
            f'**Question as asked (verbatim):** "{question}"\n\n**Options offered, in order:**\n\n'
            + "".join(f'- `{opts[k][0]}` -- "d"\n' for k in (1, 2, 3)) + '- `Stop` -- "d"\n\n'
            f'**Option selected (verbatim):** "{label}"\n\n**Free-text notes (verbatim):** none\n')


item_lines = {k: out["options"][str(k)]["items"] for k in (1, 2, 3)}
base = check64["load"]("HEAD")


def d7(raw, label, question=QUESTION):
    t = dict(base)
    t["manifest_rev"] = raw
    t["suite_packet"] = packet(item_lines)
    t["suite_rulings"] = record(label, question)
    t["off"] = frozenset()
    return check64["leg_d7"](t)


def sids(problems):
    return sorted({p.rsplit("[", 1)[1].rstrip("]") for p in problems if p.endswith("]")})


ok = 0
for k in (1, 2, 3):
    raw = (SCRATCH / f"64-08-cand-{k}.json").read_bytes()
    pr = d7(raw, opts[k][0])
    print(f"rehearse accept option {k}: problems {len(pr)} {sids(pr)}")
    for p in pr:
        print("   ", p)
    if not pr:
        print("REHEARSE OK")
        ok += 1
# partial: option 2 with one item left at old
p2, o2, n2 = out["options"]["2"]["items"].split("; ")[0].split(" ")[0], None, None
cand2 = json.loads((SCRATCH / "64-08-cand-2.json").read_bytes())
first_path, first_old, _arrow, first_new = out["options"]["2"]["items"].split("; ")[0].split(" ")
partial, _ = build([(path, json.loads(new)) for path, _o, new in
                    [tuple(x.replace(" -> ", " ").split(" ")) for x in out["options"]["2"]["items"].split("; ")][1:]])
pr = d7(partial, opts[2][0])
print(f"rehearse partial (option 2 minus {first_path}): {sids(pr)}")
if "D7.ruled_values" in sids(pr):
    print("REHEARSE OK")
    ok += 1
# off-description: option 1 plus a change to shards[0].collected that is not in option 1's items
raw1, _ = build(opts[1][1] + [("shards[0].collected", head["shards"][0]["collected"] + 1)])
pr = d7(raw1, opts[1][0])
print(f"rehearse off-description (option 1 + shards[0].collected): {sids(pr)}")
if {"D7.object", "D7.lines"} <= set(sids(pr)):
    print("REHEARSE OK")
    ok += 1
# question mismatch
pr = d7((SCRATCH / "64-08-cand-1.json").read_bytes(), opts[1][0], question=QUESTION + "x")
print(f"rehearse question mismatch: {sids(pr)}")
if "D7.question" in sids(pr):
    print("REHEARSE OK")
    ok += 1
# HEAD manifest (no change) under the real record so far (S1 only)
t = dict(base)
t["off"] = frozenset()
pr = check64["leg_d7"](t)
print(f"rehearse HEAD as committed: {sids(pr)}")
if not pr:
    print("REHEARSE OK")
    ok += 1

(SCRATCH / "64-08-options.json").write_bytes((json.dumps(out, indent=2) + "\n").encode("utf-8"))
print(f"REHEARSALS {ok}/7")
sys.exit(0 if ok == 7 else 1)
```

`$SCRATCH/64-08-clonerun.py`, sha256 `530efdd0fa198322ff0b5145c76a1cf9d11dbba20729631b6709c7fcf75e6807`:

```python
"""Scratch (64-08 Task 1 addition, orchestrator): measure, off-tree, each S2 candidate's effect on every test file
that reads tests/suite_shards.json. A scratch clone at HEAD gets each candidate committed in turn (clone-local commits
only; the real repository is never written) and the reader files are run there with the repository's venv.

Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
CLONE = SCRATCH / "64-08-clone"
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
READERS = [
    "tests/test_suite_shard_partition.py",
    "tests/test_suite_shard_completeness.py",
    "tests/test_suite_shard_six_measurement.py",
    "tests/test_suite_shard_six_tools.py",
    "tests/test_suite_shard_signed_list.py",
    "tests/test_demo3_debt_pins.py",
    "tests/test_demo3_debt_suite_measurement.py",
    "tests/test_v61_closing_packet.py",
    "tests/test_v62_closing_packet.py",
]


def git(*args, cwd=CLONE):
    return subprocess.run(["git", *args], capture_output=True, check=True, cwd=cwd).stdout


head = git("rev-parse", "HEAD", cwd=ROOT).decode().strip()
if CLONE.exists():
    shutil.rmtree(CLONE)
subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=false", "--no-hardlinks", str(ROOT), str(CLONE)],
               check=True)
assert git("rev-parse", "HEAD").decode().strip() == head
git("config", "user.name", "scratch")
git("config", "user.email", "scratch@invalid")
print(f"clone at {head}")

states = [("head", None)] + [(f"option-{k}", SCRATCH / f"64-08-cand-{k}.json") for k in (1, 2, 3)]
results = {}
for name, cand in states:
    if cand is not None:
        git("checkout", "-q", head)  # clone-local, detached at the real HEAD each time
        (CLONE / "tests" / "suite_shards.json").write_bytes(cand.read_bytes())
        git("add", "--", "tests/suite_shards.json")
        git("commit", "-q", "-m", f"scratch {name}")
    out = SCRATCH / f"64-08-clone-{name}-out.txt"
    r = subprocess.run([PY, "-m", "pytest", "-q", "-rA", "-p", "tests.aa4_suite_netblock", *READERS],
                       capture_output=True, cwd=CLONE)
    out.write_bytes(r.stdout + r.stderr)
    text = (r.stdout + r.stderr).decode("utf-8", errors="replace")
    failed = sorted({m.group(2) for m in re.finditer(r"^(FAILED|ERROR) (\S+)", text, re.M)})
    summary = [line for line in text.splitlines() if re.search(r"\d+ (passed|failed)", line)][-1:]
    results[name] = failed
    print(f"STATE {name}: exit {r.returncode} {summary}")
    for f in failed:
        print(f"   red {f}")
base = set(results["head"])
for name in ("option-1", "option-2", "option-3"):
    now = set(results[name])
    print(f"DELTA {name}: newly red {sorted(now - base)}; newly green {sorted(base - now)}")
sys.exit(0)
```

`$SCRATCH/64-08-packet.py`, sha256 `e466542afc9616ff26357ca146e3e44aa555a25922073dc3354105eb9ba0001b`:

```python
"""Scratch (64-08 Task 1, orchestrator): render 64-SUITE-PACKET.md from $SCRATCH/64-08-options.json and the clone
reader-test deltas. Agent-written; it rules on nothing. Run from the repository root:
./.venv/Scripts/python.exe -B <this file>
"""

import json
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ROOT / ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
o = json.loads((SCRATCH / "64-08-options.json").read_bytes().decode("utf-8"))
HEADC = "57be9da609"
OTHER = {
    "1": "other manifest readers (clone delta vs HEAD): none",
    "2": "other manifest readers (clone delta vs HEAD): none",
    "3": "other manifest readers (clone delta vs HEAD): newly red "
         "tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them",
}
REC = {"1": "", "2": " (Recommended)", "3": ""}

L = []
add = L.append
add("# Phase 64 -- suite packet (D64-09 manifest numbers; B1/B2 full-run basis)")
add("")
add("Agent-written by the orchestrator in plan 64-08 Task 1. It records measurements and offers options; it rules on")
add("nothing. Rulings are recorded only in `64-SUITE-RULINGS.md`, from the orchestrator's own AskUserQuestion. An option")
add('marked "(Recommended)" is an agent recommendation with its basis stated; selecting it is the developer\'s act.')
add("")
add("## Measured at HEAD")
add("")
add(f"HEAD `{HEADC}`. `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock` printed "
    f"`{o['collect_line'][0]}` (exit 0); the collected ids are partitioned by the manifest's file lists; floors are the "
    "partition test's own `ast_floor` over the HEAD tree. UNASSIGNED 0. HEAD manifest "
    f"{o['head']['length']} B sha256 `{o['head']['sha256']}`.")
add("")
add("| Shard | Recorded `collected` | Collected now | AST floor | Delta |")
add("|---|---|---|---|---|")
for name, rec, now, floor, delta in o["table"]:
    add(f"| {name} | {rec} | {now} | {floor} | {delta:+d} |")
add(f"| sum | {o['recorded_total']} (`unsharded_collected`) | {o['measured_total']} | | "
    f"{o['measured_total'] - o['recorded_total']:+d} |")
add("")
add(f"No change (the Stop state) reads: {o['head']['consequence']}. That red is the carried F2 node.")
add("")
add("Facts for every option:")
add("")
add("- `seconds` is not re-measured by any option. The last whole-suite measure "
    "(`.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json`, 2026-11-18) put shard-6 at 4121.48 s, over the 3600 s "
    "ceiling; the manifest's recorded seconds are older and all under it.")
add("- Files lists are unchanged by every option (membership is complete: research § F2).")
add("- Consequences are measured with the partition test's own functions (`manifest_shape_problems`, `count_problems`, "
    "`ceiling_problems`, `partition_problems`) over each candidate's bytes. Separately, each candidate was committed in "
    "a scratch clone at HEAD and the nine test files that read the manifest were run there; the clone lacks the 13 "
    "untracked Wave 2D test files the manifest lists, so its own HEAD state is the comparison (`8 failed, 204 passed` "
    "at HEAD; the per-option delta is what is quoted). Off-tree measure, named as such.")
add("- A finding against research § F2: option 1 (`Minimal`) does not clear F2. With only shard-6 and the sum moved, the "
    "six counts sum to 8863, not 9387, so the counts test stays red.")
add("")
add("## S2 -- tests/suite_shards.json numbers")
add("")
q = (f"Phase 64, D64-09 (F2): tests/suite_shards.json records stale counts (unsharded_collected 7227; collect-only at "
     f"HEAD {HEADC} now {o['measured_total']}; shard-6 records 1735 below its AST floor 1748, the carried F2 red). Which "
     "manifest numbers go in before the full run? Exact bytes, diffs and measured consequences are in "
     "64-SUITE-PACKET.md section S2. No option re-measures seconds (Phase 55 measured shard-6 at 4121 s, over the "
     "3600 s ceiling).")
add("- Header: S2 numbers")
add(f"- Question: {q}")
for k in ("1", "2", "3"):
    op = o["options"][k]
    add(f"- Option {k} label: {op['label']}{REC[k]}")
    add(f"- Option {k} description: Manifest becomes {op['length']} B sha256 {op['sha256'][:16]}; files unchanged; "
        f"{OTHER[k]}; {op['consequence']}")
    add(f"- Option {k} items: {op['items']}")
add("- Option 4 label: Stop")
add("- Option 4 description: No manifest change; the phase pauses before the full run.")
add("")
add("Recommendation basis (agent, not a ruling): option 2 is the only measured form that clears F2 with no partition "
    "red and no other reader turning red; it follows the Phase 33 \"S\" precedent (numbers only). Its caveat is the "
    "stale `seconds` (fact above).")
add("")
for k in ("1", "2", "3"):
    op = o["options"][k]
    add(f"### Option {k} -- {op['label']}: {op['length']} B sha256 `{op['sha256']}`")
    add("")
    add("```diff")
    add(op["diff"])
    add("```")
    add("")
add("## B1 -- full-run comparison basis")
add("")
add("- Header: B1 basis")
add("- Question: Phase 64, full-run comparison basis (64-RESEARCH.md, Comparison basis for the full run): the WGOV-01 "
    "baseline (62-WREG-BASELINE-RUN.txt runs A/B/C at 09c6665017) covers 98 of the suite's test files; for about "
    "two-thirds of the nodes there is no node-level before. How should the 64-09 classifier judge each node of the "
    "full run?")
add("- Option 1 label: Baselined + no-baseline split (Recommended)")
add("- Option 1 description: BASELINED nodes (files in runs A/B/C) are compared with A/B/C and any changed outcome is a "
    "finding; NO_BASELINE-PASS nodes are info only; NO_BASELINE-RED nodes are reported with their Phase 55 status (in "
    "its 9 failed ids, not failed at v6.2, or file absent at v6.2) and handled per B2.")
add("- Option 2 label: Baselined files only")
add("- Option 2 description: Only nodes in the baselined files are judged against A/B/C; every other node's outcome is "
    "listed in the run record without a comparison or a question.")
add("- Option 3 label: Stop")
add("- Option 3 description: No full run; the phase pauses before 64-09.")
add("")
add("Recommendation basis (agent, not a ruling): research's recommendation; it is the only option under which a red with "
    "no baseline is still seen and classified.")
add("")
add("## B2 -- NO_BASELINE reds")
add("")
add("- Header: B2 no-base")
add("- Question: Phase 64, D64-14: how are NO_BASELINE reds (red in the full run, with no node-level baseline) "
    "handled?")
add("- Option 1 label: Ask per test, grouped by file (Recommended)")
add("- Option 1 description: Each such red is put to you through AskUserQuestion in the Accept/Carry pair form "
    "(R64-07), grouped by file, before the phase closes.")
add("- Option 2 label: List in the record, no ask")
add("- Option 2 description: They are listed in 64-WREG-RESULT.md with their Phase 55 status and carried; no question "
    "is asked.")
add("- Option 3 label: Stop")
add("- Option 3 description: No full run; the phase pauses before 64-09.")
add("")
add("Recommendation basis (agent, not a ruling): D64-14 already rules per-test asks grouped by file for full-run reds.")
add("")
data = ("\n".join(L)).encode("utf-8")
assert b"\r" not in data
(PH64 / "64-SUITE-PACKET.md").write_bytes(data)
print(f"PACKET {len(data)} B")
```

`$SCRATCH/64-08-record.py`, sha256 `d672261e1d1069e9894019cce40213565890fa3009955eeb02e845ab1f071dfe`:

```python
"""Scratch (64-08 Task 2, orchestrator): append the S2, B1 and B2 rulings to 64-SUITE-RULINGS.md, byte-copying the
question and option text from the committed 64-SUITE-PACKET.md. Usage:
./.venv/Scripts/python.exe -B <this> "<S2 label>" "<B1 label>" "<B2 label>"
Each label is the exact string returned by the orchestrator's AskUserQuestion. Appends only; UTF-8, LF.
"""

import re
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
PH64 = ROOT / ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
REC = PH64 / "64-SUITE-RULINGS.md"
packet = (PH64 / "64-SUITE-PACKET.md").read_bytes().decode("utf-8").split("\n")


def section(sid):
    i = [n for n, x in enumerate(packet) if x.startswith(f"## {sid} -- ")]
    assert len(i) == 1, sid
    body = []
    for x in packet[i[0] + 1:]:
        if x.startswith("## "):
            break
        body.append(x)
    q = [x[len("- Question: "):] for x in body if x.startswith("- Question: ")]
    labels = {int(m.group(1)): m.group(2) for x in body for m in [re.match(r"^- Option (\d+) label: (.*)$", x)] if m}
    descs = {int(m.group(1)): m.group(2) for x in body
             for m in [re.match(r"^- Option (\d+) description: (.*)$", x)] if m}
    assert len(q) == 1 and sorted(labels) == sorted(descs)
    return packet[i[0]], q[0], [(labels[k], descs[k]) for k in sorted(labels)]


picks = sys.argv[1:]
assert len(picks) == 3
old = REC.read_bytes()
out = []
for sid, pick in zip(("S2", "B1", "B2"), picks):
    head, q, opts = section(sid)
    assert pick in [lab for lab, _d in opts], (sid, pick)
    out += [head, "", "**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 2.", "",
            f'**Question as asked (verbatim):** "{q}"', "", "**Options offered, in order:**", ""]
    out += [f'- `{lab}` -- "{desc}"' for lab, desc in opts]
    out += ["", f'**Option selected (verbatim):** "{pick}"', "", "**Free-text notes (verbatim):** none", ""]
data = old + ("\n" + "\n".join(out)).encode("utf-8")
assert b"\r" not in data and data.startswith(old)
REC.write_bytes(data)
print(f"RECORDED S2/B1/B2 {len(data)} B")
```

`$SCRATCH/64-08-collectcheck.py`, sha256 `d52f76fdb4c48849637037a77522131218b4e4c84b729457b5660468eafaee28`:

```python
"""Scratch (64-08 Task 3, orchestrator): the procedure's collection check -- collect-only of the whole tree and of each
of the six shards' file lists (from the committed manifest), then scripts/suite_shard_tools.py collect-check
(read-only use of scripts/). Outputs only into SCRATCH. Run from the repository root after no other pytest runs:
./.venv/Scripts/python.exe -B <this file>
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
P = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PY = "./.venv/Scripts/python.exe"
manifest = json.loads((ROOT / "tests" / "suite_shards.json").read_bytes().decode("utf-8"))


def collect(args, out):
    r = subprocess.run([PY, "-m", "pytest", "-q", "--collect-only", "-p", "tests.aa4_suite_netblock", *args],
                       capture_output=True, cwd=ROOT)
    (P / out).write_bytes(r.stdout + r.stderr)
    return r.returncode


rc = [collect([], "64-08-collect-whole.txt")]
for i, shard in enumerate(manifest["shards"], start=1):
    rc.append(collect(shard["files"], f"64-08-collect-shard-{i}.txt"))
print("collect exits", rc)
args = [PY, "scripts/suite_shard_tools.py", "collect-check", "--whole", str(P / "64-08-collect-whole.txt")]
for i in range(1, 7):
    args += ["--shard", str(P / f"64-08-collect-shard-{i}.txt")]
r = subprocess.run(args, capture_output=True, cwd=ROOT)
(P / "64-08-collectcheck.txt").write_bytes(r.stdout + r.stderr)
sys.stdout.write((r.stdout + r.stderr).decode("utf-8", errors="replace"))
print(f"COLLECT_CHECK_EXIT={r.returncode}")
sys.exit(0)
```

## Self-Check: PASSED
