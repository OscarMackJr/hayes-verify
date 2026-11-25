---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 11
subsystem: governance (gap round: G00 scope, G01/G02/G03 rulings)
tags: [gap-closure, checkpoint, ruling, WR64-04, WR64-05, G03]
gap_closure: true
requires: []
provides: [64-GAP-RULINGS.md, 64-GAP-PACKET.md]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-GAP-RULINGS.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-GAP-PACKET.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-11-SUMMARY.md
  modified: []
requirements: [WOUT-01]
completed: 2026-11-25
---

# Phase 64 Plan 11: gap-round rulings -- Summary

G00 was recorded verbatim, and the developer ruled G01 "Carry as named debt", G02 "Carry, latent" and G03 "Fixed-rev
hybrid in R2". No change option was selected, so no new plan is needed before 64-15. The pair is COHERENT. 64-12
follows G03 = Fixed-rev hybrid in R2.

## Dispatch

- Orchestrator plan, run in the main session (64-11 § Dispatch), governed by `.planning/v6.5-DISPATCH-RULE.md`.
- G0 `6868b854b451f22c33bfa418f67d033703b72200` (= PLAN_BASE); `G0_OK`.
- Commits, each listing one path:
  - `docs(64-11): G00 gap-closure ruling verbatim (64-REVIEW.md)`, which adds 64-GAP-RULINGS.md;
  - `327d32e2bd`, the packet;
  - `a9e8dc19d5`, G01..G03;
  - this SUMMARY.

## Task 1 -- G00

- G00 was copied from the orchestrator's own AskUserQuestion of 2026-11-25: the question, all three options and the
  selection "Gap-close CR64-01 first (Recommended)", all verbatim.
- The orchestrator held the full text in its session, so nothing was reconstructed.
- Verify: 1 section, 1 selected line, `CR 0`, the commit holds only the record, `G0_OK`.

## Task 2 -- facts and packet

- `$SCRATCH/64-11-measure.py` first read `MEASURE_BAD 2` (`MEASURE_DIFF`s on two facts), a STOP. It was put to the
  developer through the orchestrator's own AskUserQuestion, 2026-11-25.
  - Question as asked (verbatim): "Plan 64-11 Task 2 STOP (MEASURE_DIFF 2): re-measuring the planner's facts found two
    differences. (1) _plant_effects spans lines 148-157 by AST; the planner wrote 148-158 (the trailing blank line).
    (2) The old test name test_a_missing_source_..._is_masked_by_the_applicability_gate is in 41 tracked files at the
    planning base 6b882d6e64 and 42 at HEAD (the 42nd is 64-11-PLAN.md quoting it), not the planner's 40. That figure
    appears in the G01 'Delete tail and rename' option text. Every other fact matched (4 plants, 4 returning branches,
    tail 326-340, readers, digests, the 4-file literal census). How should 64-11 proceed?"
  - Options offered, in order:
    - `Use measured values (Recommended)` -- "64-11 writes the packet with the measured figures: 148-157, and 42 tracked
      files at HEAD (41 before the gap plans). The two differences and the planner's values are recorded in the
      packet's facts section and the 64-11 SUMMARY as a deviation. Then I ask G01/G02/G03."
    - `Stop for re-plan` -- "Pause 64-11. The planner corrects its facts in 64-11-PLAN.md, which needs a new plan commit,
      and 64-11 restarts."
  - Option selected (verbatim): "Use measured values (Recommended)". Free-text notes: none.
- Per that ruling, the script's two expected values were set to the measured figures, with in-line comments citing the
  ruling. It then reads `MEASURE_EXIT=0` and `MEASURE_OK`.
- Packet `64-GAP-PACKET.md` at `327d32e2bd`: 3 sections, 3 questions, 10 option labels, `Recommended` count 0. It holds
  the FACT lines verbatim and the coherence rule.

## Task 3 -- checkpoint:human-verify (blocking), ruled by the developer, 2026-11-25

The developer was pointed to the packet (path and commit), the G00 record and 64-REVIEW.md § WR64-04 / § WR64-05. G01,
G02 and G03 were asked in one AskUserQuestion, byte for byte from the packet.

| Id | Selected (verbatim) | Consequence |
|---|---|---|
| G01 | "Carry as named debt" | WR64-04 (the unreachable tail, the test name, the docstring) is carried by name to the v6.5 milestone audit, with IN64-01/IN64-02. No byte change, no new plan. |
| G02 | "Carry, latent" | WR64-05 (`CLEAN_DIGESTS[0]` = 94826fc0) is carried by name to the v6.5 milestone audit. No change, no new plan. |
| G03 | "Fixed-rev hybrid in R2" | 64-12 Task 1 item 5 follows the fixed-rev hybrid: `SELF_ARGS` is `--self-test`, run at HEAD. |

- Coherence: `PAIR Carry as named debt / Carry, latent COHERENT`. No re-ask was needed.
- No `Not ruled.`.

## Carried to the v6.5 milestone audit (by name, per G01/G02)

- WR64-04: the unreachable masking tail at tests/test_run_service_entry_sources.py:326-340, the "masked" test name and
  the module docstring.
- WR64-05: the latent CLEAN_DIGESTS[0] (94826fc0) at :91.
- IN64-01 and IN64-02.

## Deviations

- The planner-fact corrections above, as ruled.
- `$SCRATCH/64-11-record.py` (below) wrote the G01..G03 sections by byte-copying the packet.

## Enforcing scratch scripts (64-01 § Common)

`$SCRATCH/64-11-measure.py`, sha256 `2c8c1ca84dd9f7d46dd957a0542080f79b17fc9afb37eb7607d4eeab87e468de`:

```py
"""Scratch (64-11 Task 2, orchestrator): re-measure the 64-11 "Planner-measured facts" at PLAN_BASE (HEAD bytes, git
read as bytes). Prints one FACT line per fact and MEASURE_OK only if every fact equals the planner's value, else
MEASURE_DIFF <fact> lines. Reports (does not act on) the imports that would become unused if the unreachable tail and
its helpers were deleted. Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
"""

import ast
import hashlib
import json
import subprocess
import sys

PATH = "tests/test_run_service_entry_sources.py"
TEST = "test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate"
OLD = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
NEW = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
GOLDEN = "docs/ems_v2/ems_v2_run_service_package_golden.json"


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


head = git("rev-parse", "HEAD").decode().strip()
src = git("show", f"HEAD:{PATH}").decode("utf-8")
tree = ast.parse(src)
facts: dict[str, object] = {}
want: dict[str, object] = {}

top = {n.targets[0].id if isinstance(n, ast.Assign) else n.target.id: n for n in tree.body
       if isinstance(n, (ast.Assign, ast.AnnAssign)) and (isinstance(n, ast.AnnAssign) or len(n.targets) == 1)}
funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}

plants = ast.literal_eval(top["MISSING_SOURCE_PLANTS"].value)
facts["plants"] = len(plants)
want["plants"] = 4

fn = funcs[TEST]
ifs = [s for s in fn.body if isinstance(s, ast.If) and isinstance(s.test, ast.Compare)
       and isinstance(s.test.left, ast.Name) and s.test.left.id == "plant"]
facts["plant_branches_ending_in_return"] = sum(1 for s in ifs if isinstance(s.body[-1], ast.Return))
want["plant_branches_ending_in_return"] = 4
branch_plants = sorted(s.test.comparators[0].value for s in ifs)
facts["branches_cover_every_plant"] = branch_plants == sorted(plants)
want["branches_cover_every_plant"] = True
last_if = max(ifs, key=lambda s: s.lineno)
tail = [s for s in fn.body if s.lineno > last_if.end_lineno]
facts["tail_lines"] = f"{tail[0].lineno}-{tail[-1].end_lineno}" if tail else "none"
want["tail_lines"] = "326-340"


def span(node: ast.AST) -> str:
    return f"{node.lineno}-{node.end_lineno}"


facts["MASKED_ROW_lines"] = span(top["MASKED_ROW"])
want["MASKED_ROW_lines"] = "69-69"
facts["CLEAN_DIGESTS_lines"] = span(top["CLEAN_DIGESTS"])
want["CLEAN_DIGESTS_lines"] = "90-93"
facts["_plant_effects_lines"] = span(funcs["_plant_effects"])
want["_plant_effects_lines"] = "148-157"  # measured (AST end); planner 148-158 counted the blank line. Ruled 2026-11-25 "Use measured values (Recommended)"

tail_ranges = [(t.lineno, t.end_lineno) for t in tail]
pe = funcs["_plant_effects"]


def where_loaded(name: str) -> list[str]:
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == name and isinstance(node.ctx, ast.Load):
            ln = node.lineno
            if any(a <= ln <= b for a, b in tail_ranges):
                out.append("tail")
            elif pe.lineno <= ln <= pe.end_lineno:
                out.append("_plant_effects")
            else:
                out.append(f"other:{ln}")
    return sorted(set(out))


facts["MASKED_ROW_readers"] = where_loaded("MASKED_ROW")
want["MASKED_ROW_readers"] = ["tail"]
facts["_plant_effects_readers"] = where_loaded("_plant_effects")
want["_plant_effects_readers"] = ["tail"]
facts["CLEAN_DIGESTS_readers"] = where_loaded("CLEAN_DIGESTS")
want["CLEAN_DIGESTS_readers"] = ["_plant_effects"]

clean = ast.literal_eval(top["CLEAN_DIGESTS"].value)
golden = git("show", f"HEAD:{GOLDEN}")
facts["CLEAN_DIGESTS_0"] = clean[0]
want["CLEAN_DIGESTS_0"] = OLD
facts["golden_sha256"] = hashlib.sha256(golden).hexdigest()
want["golden_sha256"] = NEW
facts["CLEAN_DIGESTS_1_equals_golden_corpus"] = clean[1] == json.loads(golden)["bindings"]["fixture_corpus_sha256"]
want["CLEAN_DIGESTS_1_equals_golden_corpus"] = True

doc = ast.get_docstring(tree) or ""
facts["docstring_says_no_row_PASS_or_FAIL"] = "no row is PASS or FAIL" in doc and "EVALUATOR_NOT_INVOKED" in doc
want["docstring_says_no_row_PASS_or_FAIL"] = True
pass9 = []
for s in ifs:
    seg = ast.get_source_segment(src, s) or ""
    if '"PASS"' in seg and "9" in seg:
        pass9.append(s.test.comparators[0].value)
facts["branches_asserting_PASS_count_9"] = sorted(pass9)
want["branches_asserting_PASS_count_9"] = sorted(["drop_every_platform_record", "drop_the_first_record"])

lit_files = sorted(x for x in git("grep", "-l", OLD, "HEAD", "--", "tests/*.py").decode().split()
                   if x)
lit_files = sorted(x.split(":", 1)[1] for x in lit_files)
facts["old_literal_test_files"] = lit_files
want["old_literal_test_files"] = sorted(["tests/test_demo3_run_request.py", "tests/test_ems_v2_output_regen.py",
                                         "tests/test_run_service_entry_sources.py", "tests/test_run_service_terminal.py"])
name_files = [x for x in git("grep", "-c", TEST, "HEAD").decode().splitlines() if x]
facts["test_name_tracked_files"] = len(name_files)
want["test_name_tracked_files"] = 42  # measured at HEAD (41 at 6b882d6e64 + 64-11-PLAN.md); planner 40. Ruled 2026-11-25 "Use measured values (Recommended)"

# Report only: imports that become unused if the tail and the three helpers were deleted.
removed = set()
for t in tail:
    removed.update(range(t.lineno, t.end_lineno + 1))
for nm in ("MASKED_ROW", "CLEAN_DIGESTS"):
    removed.update(range(top[nm].lineno, top[nm].end_lineno + 1))
removed.update(range(pe.lineno, pe.end_lineno + 1))
imported = {}
for n in tree.body:
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        for a in n.names:
            imported[(a.asname or a.name).split(".")[0]] = n.lineno
loads_left = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
              and node.lineno not in removed}
attr_roots_left = {node.value.id for node in ast.walk(tree) if isinstance(node, ast.Attribute)
                   and isinstance(node.value, ast.Name) and node.lineno not in removed}
unused = sorted(k for k in imported if k not in loads_left and k not in attr_roots_left and k != "annotations")

print(f"HEAD {head}")
bad = []
for k in want:
    print(f"FACT {k} {facts[k]}")
    if facts[k] != want[k]:
        bad.append(k)
print(f"REPORT imports_unused_if_tail_and_helpers_deleted {unused}")
for k in bad:
    print(f"MEASURE_DIFF {k} planner={want[k]!r}")
print("MEASURE_OK" if not bad else f"MEASURE_BAD {len(bad)}")
sys.exit(0 if not bad else 1)
```

`$SCRATCH/64-11-record.py`, sha256 `959a45862cd3b0fd0e6b50415d86c5d746e3fc6b4db984523f6cb1be965966b8`:

```py
"""Scratch (64-11 Task 3, orchestrator): append the G01, G02, G03 rulings to 64-GAP-RULINGS.md, byte-copying question
and option text from the committed 64-GAP-PACKET.md. Usage:
./.venv/Scripts/python.exe -B <this> "<G01 label>" "<G02 label>" "<G03 label>"   (exact AskUserQuestion labels)
Appends only; UTF-8, LF; batch 2.
"""

import re
import sys
from pathlib import Path

PH64 = Path("C:/temp/standars/hayes-verify/.planning/phases/"
            "64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite")
REC = PH64 / "64-GAP-RULINGS.md"
packet = (PH64 / "64-GAP-PACKET.md").read_bytes().decode("utf-8").split("\n")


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
for sid, pick in zip(("G01", "G02", "G03"), picks):
    head, q, opts = section(sid)
    assert pick in [lab for lab, _d in opts], (sid, pick)
    out += [head, "", "**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.", "",
            f'**Question as asked (verbatim):** "{q}"', "", "**Options offered, in order:**", ""]
    out += [f'- `{lab}` -- "{desc}"' for lab, desc in opts]
    out += ["", f'**Option selected (verbatim):** "{pick}"', "", "**Free-text notes (verbatim):** none", ""]
data = old + ("\n" + "\n".join(out)).encode("utf-8")
assert b"\r" not in data and data.startswith(old)
REC.write_bytes(data)
print(f"RECORDED G01/G02/G03 {len(data)} B")
```

## Self-Check: PASSED
