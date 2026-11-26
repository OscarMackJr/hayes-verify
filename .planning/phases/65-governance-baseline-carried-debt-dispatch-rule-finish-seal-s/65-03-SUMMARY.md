---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
plan: 03
subsystem: governance / DREG-01 baseline
tags: [DREG-01, D65-08, D65-09, D64-13, baseline, classification]
requires: [65-02 (EV65-E expected set, EV65-K classifier)]
provides: [65-WREG-BASELINE.txt (BASE65), 65-RUN-RECORD.md, 65-WREG-RESULT.md (EV65-B)]
affects: [65-04, 65-05 (source edits follow the baseline commit, SC2), Phase 66 diagnosis list (no additions)]
tech-stack:
  added: []
  patterns: [frozen-commit sharded run, strict Kernel-Power window read, records written by script from pytest output]
key-files:
  created:
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-BASELINE.txt
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-RUN-RECORD.md
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-RESULT.md
  modified: []
decisions:
  - "Agent pick (orchestrator default, not a ruling): shards launched from PowerShell through cmd /c with raw redirection (65-03-run.ps1), the Git Bash start-up crash fallback, with --junitxml into scratch"
  - "Agent pick (orchestrator default, not a ruling): the bash Task 1 verify one-liner run as its Python equivalent 65-03-t1-verify.py (Git Bash would not start); same checks, same printed tokens"
  - "Agent pick (orchestrator default, not a ruling): --shard-kp passed once per shard (the classifier's append form, as its header states); the plan's n=... shorthand expanded"
metrics:
  completed: 2026-11-26
  tasks: 3
  files: 4
---

# Phase 65 Plan 03: DREG-01 baseline at F65 Summary

The full governed suite ran at the frozen commit F65 `8b725e0cc1ec47a6211a2d4605a6393338532cc3` in six shards, one at a time, with no edit or commit during the run. Every shard window read 0 Kernel-Power 506/507 events, no output had TimeoutExpired, every output had its summary line, so no D64-13 re-run was needed (`RERUN_OK`). CLASS65 classified all 9395 nodes against BASEF and EXP65 with **FINDINGS 0**.

Governing rule: `.planning/v6.6-DISPATCH-RULE.md`, including its `## Amendment -- check file renamed (developer ruling, 2026-11-26)`. Dispatch gate: CHECK66 (`.planning/v6.6-DISPATCH-CHECK.py.txt`) last line `PROBLEMS 0` at PLAN_BASE = F65 `8b725e0cc1ec47a6211a2d4605a6393338532cc3`, before the before-snapshots.

## Commits

| Record | Hash | Paths |
|--------|------|-------|
| EV65-B | `eeb7e6e813bd3280ff75b27f64939b8be85e0ef2` | `65-WREG-BASELINE.txt`, `65-RUN-RECORD.md`, `65-WREG-RESULT.md` |
| SUMMARY | this commit | `65-03-SUMMARY.md` |

No `65-WREG-RULINGS.md` was created (FINDINGS 0).

## Shards

| Shard | Summary line | KP events | TimeoutExpired | Re-run |
|-------|--------------|-----------|----------------|--------|
| 1 | `57 passed in 526.29s (0:08:46)` | 0 | no | none |
| 2 | `2 failed, 1532 passed in 1234.35s (0:20:34)` | 0 | no | none |
| 3 | `7 failed, 1620 passed in 3490.48s (0:58:10)` | 0 | no | none |
| 4 | `1498 passed in 2109.19s (0:35:09)` | 0 | no | none |
| 5 | `3 failed, 1302 passed in 1532.91s (0:25:32)` | 0 | no | none |
| 6 | `3 failed, 3370 passed, 1 skipped in 3027.75s (0:50:27)` | 0 | no | none |

Collection check: `whole 9395 shards [57, 1534, 1627, 1498, 1305, 3374]`, `PROBLEMS 0` (equal to EXP65's `# COLLECTED`).

## Classification

`COUNTS CARRIED=0 KEEPOLD=0 ACCEPTED=0 NAMED=8 PRIOR=15 ASK_IF_RED=0 BASELINED=9372 NO_BASELINE_PASS=0 NO_BASELINE_RED=0 NO_BASELINE_OTHER=0`

`FINDINGS 0`

- PRIOR 15: the F641 reds pre-registered in EXP65, all still FAILED (listed in 65-WREG-RESULT.md § PRIOR and NAMED).
- NAMED 8: the five 64-13 regen nodes and the three 64.1 applicability-pin nodes, all PASSED.
- BASELINED 9372: same outcome as BASEF.

BASE65 (`65-WREG-BASELINE.txt`): 9395 node lines in six `# run:` blocks, round-tripped through CLASS65's `parse_baseline` with no problem (`BASE65_OK`), no CR, sha256 `a0ca98b95e5b58f7be417d6a5c14e433bdfd9ccfaed6a77c6bb9d06f4ab09768`.

## Checkpoint (Task 3, checkpoint:human-verify)

FINDINGS 0: no divergence from the pre-registration; no question was put to the developer. No approval and no ruling is recorded, and 65-WREG-RULINGS.md does not exist.

Phase 66 diagnosis-list additions: none.

## Verification

- Task 1: six summary lines, six `read ok events 0`, `RERUN SELF-TEST 3/3`, `RERUN_EXIT=0` / `RERUN_OK`, `PROBLEMS 0`, `FROZEN_HEAD_OK`, non-planning diff 0, `SRCTESTS_SAME`, KP sha256 `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5`, `ANC 1` x3, `ORDER_OK`.
- Task 2: classifier last line equals the result's `FINDINGS 0` (FINDINGS_MATCH), FINDING counts 0 and 0, six `## shard-N` sections, six `# run: shard-N` lines, `BASE65_CR 0`, EV65-B lists exactly the three files, non-planning diff 0.
- Task 3: no rulings file; after-snapshots compared with the before-snapshots after this commit.

## Deviations

None beyond the three agent picks above. The first classifier launch exited 2 on an argparse usage error (the `--shard-kp` values passed after one flag); nothing was classified, and the corrected launch is the run of record.

## Scripts

`65-03-rerun-check.py`, sha256 `c8f5b0098b45d3445d24724ae090467e568616dffa224f52e3074d13ba2900e2`:

```python
# Scratch (plan 65-03 Task 1, T-65-21): re-run completeness check over the six shard outputs (D64-13), strict
# Kernel-Power read; the 64.1-04 Task 1 shape (64.1-04-rerun-check.py, sha256 80792e63...) with the file prefix
# 65-03-. For n = 1..6 prints NEEDS_RERUN / RERUN_MISSING / RERUN_UNCLEAN / KP_UNREAD lines, then
# SHARD3_SECONDS, then RERUN_OK last only if nothing needed is missing. Exit 0 with RERUN_OK, else 1.
# Usage: python -B 65-03-rerun-check.py <scratch>   |   python -B 65-03-rerun-check.py --self-test
import re
import sys
from pathlib import Path

PREFIX = "65-03-"
SUMMARY_RE = re.compile(r"^=*\s*(?P<body>.*?) in (?P<sec>[0-9.]+)s(?: \(\d+:\d\d:\d\d\))?\s*=*$")
EVENT_RE = re.compile(r"^Id\s*:\s*(506|507)\s*$", re.MULTILINE)
READ_RE = re.compile(r"^read ok events (\d+)$", re.MULTILINE)


def summary(text):
    nonblank = [ln for ln in text.replace("\r", "").split("\n") if ln.strip()]
    if not nonblank:
        return None
    m = SUMMARY_RE.match(nonblank[-1])
    return m if m and re.search(r"\d+ (passed|failed|error|errors|skipped)", m.group("body")) else None


def kp_state(text):
    """('read', events) for a strict READ text, else ('unread', None)."""
    if text is None:
        return ("unread", None)
    t = text.replace("\r", "")
    m = READ_RE.search(t)
    if not m:
        return ("unread", None)
    n = int(m.group(1))
    if len(EVENT_RE.findall(t)) != n:
        return ("unread", None)
    return ("read", n)


def check(files):
    """files: dict name -> text (or absent). Returns output lines."""
    out = []
    ok = True
    sec3 = None
    for n in range(1, 7):
        shard = files.get(f"{PREFIX}shard-{n}.txt")
        kp = files.get(f"{PREFIX}kp-{n}.txt")
        reasons = []
        st, ev = kp_state(kp)
        if st != "read":
            out.append(f"KP_UNREAD shard-{n}")
            reasons.append("kp unread")
        elif ev:
            reasons.append(f"kp events {ev}")
        if shard is None:
            reasons.append("output missing")
        else:
            if "TimeoutExpired" in shard:
                reasons.append("TimeoutExpired")
            if summary(shard) is None:
                reasons.append("no summary line")
        final = shard
        if reasons:
            out.append(f"NEEDS_RERUN shard-{n} {'; '.join(reasons)}")
            rr = files.get(f"{PREFIX}shard-{n}-rerun.txt")
            if rr is None or summary(rr) is None:
                out.append(f"RERUN_MISSING shard-{n}")
                ok = False
                final = None
            else:
                final = rr
                rst, rev = kp_state(files.get(f"{PREFIX}kp-{n}-rerun.txt"))
                unclean = []
                if rst != "read":
                    out.append(f"KP_UNREAD shard-{n}-rerun")
                    unclean.append("rerun kp unread")
                elif rev:
                    unclean.append(f"rerun kp events {rev}")
                if "TimeoutExpired" in rr:
                    unclean.append("rerun TimeoutExpired")
                if unclean:
                    out.append(f"RERUN_UNCLEAN shard-{n} {'; '.join(unclean)}")
        if n == 3 and final is not None and summary(final):
            sec3 = summary(final).group("sec")
    out.append(f"SHARD3_SECONDS {sec3}")
    if ok:
        out.append("RERUN_OK")
    return out, ok


def self_test():
    good = "..\n= 5 passed in 10.00s =\n"
    clean = "window\nread ok events 0\n"
    event = "window\nread ok events 1\n\nId          : 506\n"
    base = {}
    for n in range(1, 7):
        base[f"{PREFIX}shard-{n}.txt"] = good
        base[f"{PREFIX}kp-{n}.txt"] = clean
    passed = 0
    a = dict(base)
    a[f"{PREFIX}kp-2.txt"] = event
    o, ok = check(a)
    passed += ("RERUN_MISSING shard-2" in o) and not ok
    b = dict(a)
    b[f"{PREFIX}shard-2-rerun.txt"] = good
    b[f"{PREFIX}kp-2-rerun.txt"] = clean
    o, ok = check(b)
    passed += o[-1] == "RERUN_OK" and ok and not any(x.startswith("RERUN_UNCLEAN") for x in o)
    c = dict(b)
    c[f"{PREFIX}kp-2-rerun.txt"] = event
    o, ok = check(c)
    passed += any(x.startswith("RERUN_UNCLEAN shard-2") for x in o) and o[-1] == "RERUN_OK"
    print(f"RERUN SELF-TEST {passed}/3")
    return 0 if passed == 3 else 1


def main(argv):
    if argv == ["--self-test"]:
        return self_test()
    d = Path(argv[0])
    files = {}
    for p in d.glob(f"{PREFIX}*.txt"):
        files[p.name] = p.read_bytes().decode("utf-8", errors="replace")
    out, ok = check(files)
    print("\n".join(out))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

`65-03-records.py`, sha256 `cff149b998f362c201f62b0ed664af06220dcaf3bbd5f447276bc067d4046fcd`:

```python
# Scratch (plan 65-03 Task 2): writes 65-WREG-BASELINE.txt (BASE65), 65-RUN-RECORD.md and 65-WREG-RESULT.md from the
# scratch outputs, the classifier output and git, nothing retyped. The shape of 64.1-04-records.py (sha256 a1dd9bb5...)
# with BASE65 added. Node lines come from CLASS65's own parse_output (loaded by compile/exec from the committed
# 65-WREG-CLASSIFY.py.txt), and BASE65 is round-tripped through CLASS65's parse_baseline. UTF-8, LF only, bytes I/O.
# Usage: python -B 65-03-records.py <scratch>
import hashlib
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(r"C:\temp\standars\hayes-verify")
PH = REPO / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
S = Path(sys.argv[1])
P = "65-03-"
SUMMARY_RE = re.compile(r"^=*\s*(?P<body>.*?) in (?P<sec>[0-9.]+)s(?: \(\d+:\d\d:\d\d\))?\s*=*$")
CMD = "./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 -p tests.aa4_suite_netblock"

ns = {"__name__": "class65"}
exec(compile((PH / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "65-WREG-CLASSIFY.py.txt", "exec"), ns)
parse_output = ns["parse_output"]
parse_baseline = ns["parse_baseline"]


def rd(p):
    return p.read_bytes().decode("utf-8").replace("\r", "")


def git(*a):
    r = subprocess.run(["git", "-C", str(REPO), *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8")


def last_nonblank(t):
    nb = [x for x in t.split("\n") if x.strip()]
    return nb[-1] if nb else ""


windows = rd(S / f"{P}windows.txt").split("\n")
f65 = [x for x in windows if x.startswith("F65 ")][0].split()[1]
_, head = git("rev-parse", "HEAD")
if head.strip() != f65:
    print("HEAD_MOVED", head.strip())
    sys.exit(1)
reruns = sorted(n for n in range(1, 7) if (S / f"{P}shard-{n}-rerun.txt").exists())


def effective(n):
    return S / (f"{P}shard-{n}-rerun.txt" if n in reruns else f"{P}shard-{n}.txt")


# ---- BASE65 ----
B = []
B.append(f"# record: 65 DREG-01 baseline = the full governed run at F65 {f65}, node level (plan 65-03, D65-08 step 3); "
         "written by code from pytest's own output via 65-WREG-CLASSIFY.py.txt parse_output; rules on nothing")
src = "; ".join(f"shard-{n} {hashlib.sha256(effective(n).read_bytes()).hexdigest()}" for n in range(1, 7))
B.append(f"# source: SCRATCH 65-03 shard outputs, sha256 {src}; "
         + (f"shards {', '.join(map(str, reruns))} from their clean D64-13 re-runs" if reruns else "none re-run"))
total = 0
for n in range(1, 7):
    files = " ".join(rd(S / f"{P}files-{n}.lst").split())
    p = parse_output(rd(effective(n)))
    B.append(f"# run: shard-{n}")
    B.append(f"# command: {CMD} {files}")
    B += [f"{p['nodes'][k]} {k}" for k in sorted(p["nodes"])]
    total += len(p["nodes"])
base_bytes = ("\n".join(B) + "\n").encode("utf-8")
pb = parse_baseline(base_bytes.decode("utf-8"))
if pb["problems"] or len(pb["nodes"]) != total or pb["lines"] != total:
    print("BASE65_BAD", pb["problems"][:5], len(pb["nodes"]), total)
    sys.exit(1)

# ---- RUN RECORD ----


def win(name):
    row = [x for x in windows if x.startswith(f"{name} ")]
    if not row:
        return None
    f = row[0].split()
    return {"u0": f[1], "u1": f[2], "l0": f"{f[3]} {f[4]}", "l1": f"{f[5]} {f[6]}", "exit": f[8]}


def shard_block(name, n, suffix):
    out = S / f"{P}shard-{n}{suffix}.txt"
    kp = S / f"{P}kp-{n}{suffix}.txt"
    t = rd(out)
    k = rd(kp)
    m = SUMMARY_RE.match(last_nonblank(t))
    w = win(name)
    kl = [x for x in k.split("\n") if x.startswith("read ")]
    ev = re.findall(r"^Id\s*:\s*(\d+)\s*$", k, re.M)
    lines = [
        f"- Start (UTC; local): {w['u0']}; {w['l0']}",
        f"- End (UTC; local): {w['u1']}; {w['l1']}",
        f"- pytest exit: {w['exit']}",
        f"- Summary line: {('`' + last_nonblank(t) + '`') if m else 'NONE (last non-blank line `' + last_nonblank(t) + '`)'}",
        f"- pytest seconds: {m.group('sec') if m else 'none'}",
        f"- Kernel-Power read ({kp.name}): `{kl[0] if kl else 'NOT READ'}`; events {len(ev)}"
        + (f" (ids {', '.join(ev)})" if ev else ""),
        f"- TimeoutExpired: {'yes' if 'TimeoutExpired' in t else 'no'}",
    ]
    reds = [x for x in t.split("\n") if re.match(r"^(FAILED|ERROR) tests/", x)]
    if reds:
        lines.append("- Red nodes (from the output's short test summary):")
        lines += [f"  - `{x}`" for x in reds]
    return lines


cc = rd(S / f"{P}collect-check.txt").strip().split("\n")
rr = rd(S / f"{P}rerun-check-out.txt").strip()

R = []
R.append("# Phase 65 -- DREG-01 baseline run record (plan 65-03, D65-08 step 3)")
R.append("")
R.append(
    "Orchestrator-run in the main session, six shards one at a time, each in the background, at the frozen commit "
    "below, with no repository edit and no commit between the first launch and the end of the last shard. The run is "
    "in the real working tree: the developer's modified and untracked paths were present throughout and were not "
    "touched. Outputs are in session scratch only, never in the repository. Git Bash would not start in this session "
    "(exit 5, add_item), so each shard was launched from PowerShell through `cmd /c` with raw byte redirection "
    "(`65-03-run.ps1`); the pytest command is the procedure's exactly, plus `--junitxml` into scratch. Before each "
    "shard a pre-check confirmed HEAD equal to F65, no other venv Python process, the porcelain count equal to the "
    "before-snapshot, `git diff --quiet` over pyproject.toml, src, schemas, contracts and .gitignore, no conftest "
    "file and no dangling .pytest-temp link. Each window was read for Kernel-Power 506/507 by the re-created "
    "`64-14-kp-strict.ps1` (sha256 44a09966...). Written by `65-03-records.py` from the scratch outputs and git.")
R.append("")
R.append(f"**Run commit F65:** {f65}")
R.append("")
R.append("**Run order:** " + [x for x in windows if x.startswith("order ")][0][6:])
R.append("")
R.append("**Collection check** (`65-03-collect-check.txt`):")
R.append("")
R.append("```")
R += cc
R.append("```")
R.append("")
for n in range(1, 7):
    R.append(f"## shard-{n}")
    R.append("")
    R += shard_block(f"shard-{n}", n, "")
    if n in reruns:
        R.append("- Re-run (D64-13, alone, once):")
        R += ["  " + x for x in shard_block(f"shard-{n}-rerun", n, "-rerun")]
        k = rd(S / f"{P}kp-{n}-rerun.txt")
        t = rd(S / f"{P}shard-{n}-rerun.txt")
        clean = re.search(r"^read ok events 0$", k, re.M) and "TimeoutExpired" not in t
        R.append(f"  - Re-run status: {'clean' if clean else 'UNCLEAN'}")
    else:
        R.append("- Re-run: none (no Kernel-Power event, no TimeoutExpired, summary line present)")
    R.append("")
R.append("## Re-run completeness check")
R.append("")
R.append("`65-03-rerun-check.py` over the scratch directory (exit 0):")
R.append("")
R.append("```")
R += rr.split("\n")
R.append("```")
R.append("")

# ---- RESULT ----
cls = rd(S / f"{P}class.txt").strip().split("\n")
cls_exit = rd(S / f"{P}class-exit.txt").strip()
info = [x for x in cls if x.startswith(("INFO", "CLASS RERUN", "COUNTS"))]
finding_lines = [x for x in cls if x.startswith("FINDING ")]
findings_last = cls[-1]
prior = [x for x in cls if x.startswith("CLASS PRIOR ")]
named = [x for x in cls if x.startswith("CLASS NAMED ")]
kp_ev = {n: len(re.findall(r"^Id\s*:\s*(506|507)\s*$", rd(S / f"{P}kp-{n}.txt"), re.M)) for n in range(1, 7)}

W = []
W.append("# Phase 65 -- DREG-01 baseline classification (plan 65-03, D65-08 step 3)")
W.append("")
W.append(
    "Every node of the full run at F65 classified by the pre-registered CLASS65 (`65-WREG-CLASSIFY.py.txt`, EV65-K) "
    "against BASEF (`64.1-WREG-BASELINE-F.txt`) and EXP65 (`65-WREG-EXPECTED.txt`, EV65-E), both committed before "
    "shard 1. Written by `65-03-records.py` from the classifier output and git.")
W.append("")
W.append("## Classification")
W.append("")
W.append("Command (run from the repository root, unpiped, output to `65-03-class.txt`):")
W.append("")
W.append("```")
W.append("./.venv/Scripts/python.exe -B $PH65/65-WREG-CLASSIFY.py.txt --baseline $PH641/64.1-WREG-BASELINE-F.txt "
         "--expected $PH65/65-WREG-EXPECTED.txt --shards $SCRATCH/65-03-shard-{1..6}.txt "
         "--shard-kp n=$SCRATCH/65-03-kp-n.txt (once for each n = 1..6) --collected 57,1534,1627,1498,1305,3374"
         + "".join(f" --rerun {n}=$SCRATCH/65-03-shard-{n}-rerun.txt --rerun-kp {n}=$SCRATCH/65-03-kp-{n}-rerun.txt"
                   for n in reruns))
W.append("```")
W.append("")
W.append(f"Exit: `{cls_exit}`. Output lines: {len(cls)}.")
W.append("")
W.append("```")
W += info
W.append("```")
W.append("")
W.append("Classifier finding lines: " + (str(len(finding_lines)) if finding_lines else "none"))
W.append("")
W += finding_lines
if finding_lines:
    W.append("")
W.append(findings_last)
W.append("")
W.append("## PRIOR and NAMED")
W.append("")
W.append(f"PRIOR ({len(prior)}; the F641 reds pre-registered in EXP65), from the classifier's `CLASS PRIOR` lines:")
W.append("")
W += [f"- `{x}`" for x in prior]
W.append("")
W.append(f"NAMED ({len(named)}; must be PASSED, else they are FINDINGs), from the classifier's `CLASS NAMED` lines:")
W.append("")
W += [f"- `{x}`" for x in named]
W.append("")
W.append("## Causes")
W.append("")
if finding_lines:
    for x in finding_lines:
        m = re.search(r"shard-(\d)", x)
        node = re.search(r"tests/\S+?\.py::\S+", x)
        if node and node.group(0).startswith("tests/test_demo0_summary.py::"):
            cause = "R62-B1 (DEMO-0 provenance reads live EMS HEAD)"
        elif m and kp_ev[int(m.group(1))]:
            cause = f"Kernel-Power events in its window: {kp_ev[int(m.group(1))]}"
        else:
            cause = "no cause named"
        W.append(f"- `{node.group(0) if node else x}`: {cause}")
else:
    W.append("None: FINDINGS 0. Kernel-Power events per shard window: "
             + ", ".join(f"shard-{n} {kp_ev[n]}" for n in range(1, 7)) + ".")
W.append("")
W.append("## Question plan")
W.append("")
if finding_lines:
    W.append("One question per finding node in the 65-03 question form (options `Join Phase 66 diagnosis list` / "
             "`Record only, not in Phase 66` / `Stop`), asked by the orchestrator's own AskUserQuestion.")
else:
    W.append("FINDINGS 0: no question")
W.append("")

for name, data in (("65-WREG-BASELINE.txt", base_bytes),
                   ("65-RUN-RECORD.md", ("\n".join(R).rstrip("\n") + "\n").encode("utf-8")),
                   ("65-WREG-RESULT.md", ("\n".join(W).rstrip("\n") + "\n").encode("utf-8"))):
    (PH / name).write_bytes(data)
    print("WROTE", name, len(data), "bytes")
print("BASE65_NODES", total, "RUNS", pb["runs"])
print("BASE65_SHA256", hashlib.sha256(base_bytes).hexdigest())
print("BASE65_OK")
```

Helper scripts, not cited as enforcing checks, with their sha256:

- `65-03-pre.py` `85042312fae1d10aebefaf31b60792271c3e7090d443bf747688142658299d49`
- `65-03-run.ps1` `0fee647476625ee7e68b8d907863c4a56d3dd27edc4f7e5c83e2be001aa4ad2b`
- `65-03-kp-extract.py` `d6090a1b5f07ae2b19dd40ab54781703d1bc0f8ee80326a14f70b11d6c58d2d5`
- `65-03-t1-verify.py` `de3a91460cb5719d69366ccf0c8874df2eaba4a9e08ba27ef8d0d58e6c6f36a4`
- `65-03-summary.py` `2e8cee96c1fc0f528fcb34cc10426c386fd6c9d4a43298d58b6c46a8c978514b`
