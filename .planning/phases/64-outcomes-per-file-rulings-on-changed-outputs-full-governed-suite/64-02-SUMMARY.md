---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 02
subsystem: governance (D64-09 manifest row ruling)
tags: [checkpoint, ruling, suite-shards, D64-09, R64-05]
requires: [64-01]
provides: [64-SUITE-RULINGS.md § S1]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-SUITE-RULINGS.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-02-SUMMARY.md
  modified: []
requirements: [WREG-01, WOUT-01]
completed: 2026-11-24
---

# Phase 64 Plan 02: S1 shard-row ruling -- Summary

The developer ruled S1 "Add the row (Recommended)". Plan 64-03 may proceed and must commit
`tests/test_ems_v2_output_regen.py` together with the one shard-3 manifest line (16280 B, sha256 `f814d39c...8c1b`).

## Dispatch

Orchestrator plan, run in the main session (64-02 § Dispatch), so no dispatch prompt. Governed by
`.planning/v6.5-DISPATCH-RULE.md` (as appended at C64-1 `85d234faee`). The only paths written were the two plan
paths: `64-SUITE-RULINGS.md` and this SUMMARY.

PLAN_BASE `693a1aa0e788d700d4f413d350ec06f80dbe1cad`. P0 `065d493be482a22c505c8203153b5ad3bcedc119`.
SCRATCH `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64`.

## Task 1 -- bytes and rehearsal (no commit)

`$SCRATCH/64-02-rehearse.py` loads CHECK64 by `runpy.run_path`. It builds
`insert_row(HEAD manifest, "shard-3", "tests/test_ems_v2_output_regen.py")` and rehearses `leg_d7` in memory over three
answered forms of the § S1 heading. Output (`$SCRATCH/64-02-rehearse-out.txt`):

```
HEAD manifest 16235 B sha256 e3fe58a6c18a242da390521da7ae3da1278b5cb9006833ea97b97273740134c7
row manifest  16280 B sha256 f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -110,6 +110,7 @@
         "tests/test_ems_v2_decision_reader.py",
         "tests/test_ems_v2_decision_reader_purity.py",
         "tests/test_ems_v2_decision_view.py",
+        "tests/test_ems_v2_output_regen.py",
         "tests/test_ems_v2_pin_copy.py",
         "tests/test_ems_v2_run_records.py",
         "tests/test_ems_v2_run_records_purity.py",
case answered Add: D7.ruled_row=0 want=0
REHEARSE OK
case answered Stop: D7.ruled_row=1 want=1
REHEARSE OK
case Not ruled: D7.ruled_row=1 want=1
REHEARSE OK
```

Task 1 verify: `REH_EXIT=0`, `REHEARSE OK` x3, `ROW_BYTES_OK`, `MANIFEST_UNTOUCHED`.

## Task 2 -- checkpoint:human-verify (blocking), ruled by the developer

The question was asked through the orchestrator's own AskUserQuestion on 2026-11-24, batch 1, with the text from
`$SCRATCH/64-02-question.txt` byte for byte, after the diff above was shown in the session.

- Ruling: **"Add the row (Recommended)"**, with no free-text notes. Recorded verbatim in `64-SUITE-RULINGS.md` § S1.
- The ruling was committed alone at `59629480c70f0885f22a28b89084ba0b41700265`, `docs(64-02): S1 ruling verbatim (D64-09)`;
  its name-status is `A .../64-SUITE-RULINGS.md` only.
- Over the committed record, CHECK64 `s1_admits(load("HEAD"), "tests/test_ems_v2_output_regen.py")` returns `True`.
- CHECK64 `--end HEAD` after the ruling commit: `END_EXIT=0`, `INFO D11 not yet applicable`,
  `INFO D11.complete not yet applicable`, `PROBLEMS 0`.
- `tests/suite_shards.json` is not edited in this plan; 64-03 writes the row together with the module.

**64-03 may proceed:** yes. The normalised label is `Add the row`.

## Worktree

The before-snapshots were taken at PLAN_BASE: porcelain 268, `-uall` 292, diff sha256 `d84eeab9...6b8e62`. The
after-snapshots and their `cmp` were taken after this SUMMARY's commit (see the verify run of record in the
orchestrator session).

## Deviations

None. The plan's step "show the diff in the session" was done by printing the rehearsal output before the question.

## Enforcing scratch script (64-01 § Common)

`$SCRATCH/64-02-rehearse.py`, sha256 `1132a4e469183893338104ec766049d410d84f0b9fad3318b98a3013907b0298`:

```python
"""64-02 Task 1: measure the S1 manifest bytes and rehearse CHECK64 D7.ruled_row over answered forms in memory.

Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
Writes only $SCRATCH/64-02-manifest-row.bin. Prints REHEARSE OK once per passing case (three cases).
"""
import difflib
import hashlib
import runpy
import subprocess
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent
CHECK = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK.py.txt"
ROW = "tests/test_ems_v2_output_regen.py"
WANT_SHA = "f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b"
HEADING = "## S1 -- tests/suite_shards.json row for tests/test_ems_v2_output_regen.py"

g = runpy.run_path(CHECK, run_name="check64")
head = subprocess.run(["git", "show", "HEAD:tests/suite_shards.json"], capture_output=True, check=True).stdout
new = g["insert_row"](head, "shard-3", ROW)
sha = hashlib.sha256(new).hexdigest()
print(f"HEAD manifest {len(head)} B sha256 {hashlib.sha256(head).hexdigest()}")
print(f"row manifest  {len(new)} B sha256 {sha}")
if len(new) != 16280 or sha != WANT_SHA:
    print("ROW BYTES BAD")
    sys.exit(1)
(SCRATCH / "64-02-manifest-row.bin").write_bytes(new)
diff = list(difflib.unified_diff(head.decode("utf-8").split("\n"), new.decode("utf-8").split("\n"),
                                 "a/tests/suite_shards.json", "b/tests/suite_shards.json", lineterm=""))
print("\n".join(diff))
plus = [x for x in diff if x.startswith("+") and not x.startswith("+++")]
minus = [x for x in diff if x.startswith("-") and not x.startswith("---")]
if len(plus) != 1 or minus or new.split(b"\n").index(plus[0][1:].encode("utf-8")) != 112:
    print("DIFF SHAPE BAD")
    sys.exit(1)


def record(sel_line: str) -> str:
    return (
        "# Phase 64 -- suite rulings (rehearsal)\n\n"
        f"{HEADING}\n\n"
        "**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.\n\n"
        '**Question as asked (verbatim):** "Add the row?"\n\n'
        "**Options offered, in order:**\n\n"
        '- `Add the row (Recommended)` -- "x"\n'
        '- `Stop` -- "y"\n\n'
        f"{sel_line}\n\n"
        "**Free-text notes (verbatim):** none\n"
    )


cases = [
    ("answered Add", record('**Option selected (verbatim):** "Add the row (Recommended)"'), 0),
    ("answered Stop", record('**Option selected (verbatim):** "Stop"'), 1),
    ("Not ruled", record("**Option selected (verbatim):** Not ruled."), 1),
]
ok = 0
for name, text, want in cases:
    t = g["load"](None)
    t["manifest_rev"] = new
    t["suite_rulings"] = text
    probs = g["leg_d7"](t)
    n = sum(1 for p in probs if p.endswith("[D7.ruled_row]"))
    print(f"case {name}: D7.ruled_row={n} want={want}")
    if n == want:
        print("REHEARSE OK")
        ok += 1
    else:
        for p in probs:
            print("  ", p)
sys.exit(0 if ok == 3 else 1)
```

## Self-Check: PASSED
