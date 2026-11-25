---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 06
subsystem: governance (WOUT-01 per-file and per-node rulings)
tags: [checkpoint, ruling, WOUT-01, D64-04, D64-05, R64-02, R64-03]
requires: [64-05]
provides: [64-WOUT-RULINGS.md]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-RULINGS.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-06-SUMMARY.md
  modified: []
requirements: [WOUT-01, WREG-01]
completed: 2026-11-24
---

# Phase 64 Plan 06: WOUT-01 checkpoint -- Summary

All 22 questions were asked through the orchestrator's own AskUserQuestion in six batches and answered by the
developer, with no `Stop` and no `Not ruled.`. Each batch was recorded verbatim and committed alone. Plan 64-07 may
proceed.

## Dispatch

Orchestrator plan, run in the main session (64-06 § Dispatch). Governed by `.planning/v6.5-DISPATCH-RULE.md`. The
only paths written were `64-WOUT-RULINGS.md` and this SUMMARY.

- PLAN_BASE: `650fb6b0515636ef704547ed8cd212d1b8758e11`
- P0: `065d493be482a22c505c8203153b5ad3bcedc119`
- Packet: C64-5 `a3231e3823`, 165684 B, sha256 `ee3c9a83...4e99`. Before batch 1, the developer was pointed to its
  path, its commit and its § "Facts that hold for every section".

## Task 1 -- rehearsal (no commit)

`$SCRATCH/64-06-rehearse.py` extracted the six batches byte for byte from the committed packet into
`$SCRATCH/64-06-batches.json`. It then ran CHECK64's FULL `leg_d11` over its own `load("HEAD")` facts, with only
these replaced in memory:
- the WOUT_RULINGS blob;
- one simulated rulings commit;
- for case c, one simulated candidate commit;
- for case d, the rev bytes of batch 1's admitted paths.

REGEN `admitted_ids` was fed each record. Results:

- `BATCHES 6 [4, 4, 4, 4, 4, 2]`, `REH_EXIT=0`, `REHEARSE OK` x4, `REHEARSALS 4/4`.
- (a) all 22 answered (mix), tree unchanged: 0 problems; admitted = W01, W03..W14, N01..N06.
- (b) batch 1 only: 0 problems; admitted = W01, W03, W04.
- (c) W05 `Stop` with a simulated candidate commit descending from it: exactly one problem, `[D11.stop]`.
- (d) record (a) with W01, W03 and W04 applied in memory (NEWGOLD, entry.py, replay.py): 0 problems.

## Task 2 -- checkpoint:human-verify (blocking), ruled by the developer, 2026-11-24

Rulings, quoted from each AskUserQuestion result:

| Batch | Commit | Id | Selected (verbatim) |
|---|---|---|---|
| 1 | `fe5497038f` | W01 | "Accept (Recommended)" |
| 1 | | W02 | "Accept (Recommended)" |
| 1 | | W03 | "Accept (Recommended)" |
| 1 | | W04 | "Accept (Recommended)" |
| 2 | `436410322d` | W05 | "Accept (Recommended)" |
| 2 | | W06 | "Accept (Recommended)" |
| 2 | | W07 | "Accept (Recommended)" |
| 2 | | W08 | "Accept (Recommended)" |
| 3 | `a763311ef8` | W09 | "Accept (Recommended)" |
| 3 | | W10 | "Accept (Recommended)" |
| 3 | | W11 | "Accept (Recommended)" |
| 3 | | W12 | "Accept (Recommended)" |
| 4 | `f1138531ec` | W13 | "Accept (Recommended)" |
| 4 | | W14 | "Accept (Recommended)" |
| 4 | | P01 | "Keep old (Recommended)" |
| 4 | | N01 | "Rewrite (Recommended)" |
| 5 | `1f9f773b3b` | N02 | "Rewrite" |
| 5 | | N03 | "Rewrite" |
| 5 | | N04 | "Rewrite" |
| 5 | | N05 | "Rewrite" |
| 6 | `6392f7550d` | N06 | "Rewrite (Recommended)" |
| 6 | | N07 | "Rewrite" |

All free-text notes: none.

- Admitted ids (REGEN `admitted_ids` over the committed record): W01..W14 and N01..N07 (21).
- Carried red: P01 (`Keep old`), its 2 nodes `tests/test_v62_closing_packet.py`: the R63-04 node and P1, carried and
  named (D64-10, R64-03).
- `unattributed` flags: none in the edits table, so none to rule (D64-06).
- After each batch commit, CHECK64 `--end HEAD` read `END_EXIT=0`, `PROBLEMS 0`. After batch 6 it also printed
  `PLANS 28` and `INFO D11.complete not yet applicable`.
- Record: `64-WOUT-RULINGS.md` 29507 B, sha256 `2dfe73cf4e8ff70cbaefd987ea234c267a1ab50a5dc76c0b8762cb30bd319ce3`,
  LF only. It was written by `$SCRATCH/64-06-record.py`, which byte-copies the question, header and option text from
  `64-06-batches.json` and appends only.

## Not ruled by these answers (a ruling covers only what its question named)

N07's question stated: "Whether a miscite sealing is acceptable is yours to rule". The selected option, `Rewrite`,
was described as "It replaces the miscite plant and asserts nothing about the miscite sealing".

- The N07 selection therefore rules exactly the rewrite diff `320119a5...1952` (R64-06).
- It does NOT rule whether a verify over miscited, unbound applicability records sealing SEALED is acceptable.
- That question is open. It is carried to the milestone audit as a named open item, with no agent decision.

The same reading applies to N02..N05: the test name still says "masked", and a rename was not asked.

## Deviations

- The record was written by a scratch script, not by hand. This keeps the text byte-exact; the script is recorded
  below.
- The orchestrator added one prose note before batch 5 and one before batch 6, explaining the judgement each
  involved. The questions themselves were asked byte for byte from the packet.

## Enforcing scratch scripts (64-01 § Common)

`$SCRATCH/64-06-rehearse.py`, sha256 `63db2e77f85022fcb80f35e8722def51282f0b0a7c289d3aa389e41ebba117d1`:

```python
"""Scratch (64-06 Task 1, orchestrator): extract the AskUserQuestion payloads from the committed packet and
rehearse CHECK64's FULL leg_d11 and REGEN's admitted_ids over answered forms of the real 22 questions.

In memory only. CHECK64 facts come from its own load("HEAD"); only the WOUT_RULINGS blob, its touching-commit
facts (one simulated commit "r-synthetic" descending from HEAD), and for case c one simulated candidate commit, and
for case d the rev bytes of batch 1's admitted paths, are replaced. The only file written is 64-06-batches.json.

Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
"""

import hashlib
import json
import re
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
IDS = [f"W{k:02d}" for k in range(1, 15)] + ["P01"] + [f"N{k:02d}" for k in range(1, 8)]
BATCH = {q: 1 + i // 4 for i, q in enumerate(IDS)}

check64 = runpy.run_path(str(ROOT / PH64 / "64-DISPATCH-CHECK.py.txt"), run_name="check64")
for entry in (ROOT / "tests", ROOT / "src"):
    sys.path.insert(0, str(entry))
import aa4_suite_netblock  # noqa: E402

aa4_suite_netblock.install_network_block()
import test_ems_v2_output_regen as regen  # noqa: E402

packet_text = subprocess.run(["git", "show", f"HEAD:{PH64}/64-WOUT-PACKET.md"], capture_output=True,
                             check=True, cwd=ROOT).stdout.decode("utf-8")
base = check64["load"]("HEAD")
assert base["d11"]["packet"] == packet_text, "load('HEAD') packet differs from the committed packet"
head_anc = set(subprocess.run(["git", "rev-list", "HEAD"], capture_output=True, check=True,
                              cwd=ROOT).stdout.decode("utf-8").split())

# ---- payload extraction (byte-copied lines)
secs = {}
for qid, head, body in check64["record_sections"](packet_text):
    if qid not in IDS:
        continue
    one = lambda pre: [x[len(pre):] for x in body if x.startswith(pre)]  # noqa: E731
    hdr, q = one("- Header: "), one("- Question: ")
    assert len(hdr) == 1 and len(q) == 1, qid
    labels = {int(m.group(1)): m.group(2) for x in body for m in [re.match(r"^- Option (\d+) label: (.*)$", x)] if m}
    descs = {int(m.group(1)): m.group(2) for x in body
             for m in [re.match(r"^- Option (\d+) description: (.*)$", x)] if m}
    assert sorted(labels) == sorted(descs) == list(range(1, len(labels) + 1)), qid
    secs[qid] = {"id": qid, "heading": head, "header": hdr[0], "question": q[0],
                 "options": [{"label": labels[k], "description": descs[k]} for k in sorted(labels)]}
assert list(secs) == IDS, list(secs)
batches = [[secs[q] for q in IDS if BATCH[q] == k] for k in range(1, 7)]
(SCRATCH / "64-06-batches.json").write_bytes((json.dumps(batches, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
print("BATCHES", len(batches), [len(b) for b in batches])
for q in IDS:
    print(f"  {q} batch {BATCH[q]} header {secs[q]['header']!r} q-len {len(secs[q]['question'])} "
          f"labels {[o['label'] for o in secs[q]['options']]}")


def record(ids, pick):
    lines = ["# Phase 64 -- WOUT-01 rulings (SYNTHETIC REHEARSAL, never written)", ""]
    for qid in ids:
        s = secs[qid]
        labs = [o["label"] for o in s["options"]]
        lines += [s["heading"], "",
                  f"**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch {BATCH[qid]}.", "",
                  f'**Question as asked (verbatim):** "{s["question"]}"', "",
                  "**Options offered, in order:**", ""]
        lines += [f'- `{o["label"]}` -- "{o["description"]}"' for o in s["options"]]
        lines += ["", f'**Option selected (verbatim):** "{pick(qid, labs)}"', "",
                  "**Free-text notes (verbatim):** none", ""]
    return "\n".join(lines)


def with_norm(labs, want):
    hit = [x for x in labs if check64["norm_label"](x) == want]
    assert len(hit) == 1, (labs, want)
    return hit[0]


def mix(qid, labs):
    if qid in ("W02", "P01"):
        return with_norm(labs, "Keep old")
    if qid == "N07":
        return with_norm(labs, "Keep red")
    return with_norm(labs, "Accept" if qid.startswith("W") else "Rewrite")


def w05_stop(qid, labs):
    return with_norm(labs, "Stop") if qid == "W05" else mix(qid, labs)


def facts(text, rev_over=None, extra_commit=None):
    t = dict(base)
    d = dict(base["d11"])
    d["record"] = text
    d["rulings_commits"] = [["r-synthetic", text]]
    anc = dict(d["ancestors"])
    anc["r-synthetic"] = head_anc | {"r-synthetic"}
    d["content_commits"] = list(d["content_commits"])
    if extra_commit is not None:
        cid, touched = extra_commit
        d["content_commits"].append([cid, touched])
        anc[cid] = head_anc | {"r-synthetic", cid}
    d["ancestors"] = anc
    if rev_over:
        d["rev"] = dict(d["rev"], **rev_over)
    t["d11"] = d
    t["off"] = frozenset()
    return t


def report(name, problems, admitted, want_admitted, want_sids):
    sids = sorted({m.group(1) for p in problems for m in [re.search(r"\[(D11\.[a-z_]+)\]$", p)] if m})
    print(f"CASE {name}: leg_d11 problems {len(problems)} sids {sids}; REGEN admitted {sorted(admitted)}")
    for p in problems:
        print("   ", p)
    ok = admitted == want_admitted and (set(want_sids) <= set(sids) if want_sids else not problems)
    print("REHEARSE OK" if ok else "REHEARSE FAIL", name)
    return ok


W = {q for q in IDS if q.startswith("W")}
N = {q for q in IDS if q.startswith("N")}
results = []

# (a) all 22 answered with the mix; tree unchanged (real-form control-ruled-unapplied)
rec_a = record(IDS, mix)
want_a = (W - {"W02"}) | (N - {"N07"})
results.append(report("a-all-answered-unapplied", check64["leg_d11"](facts(rec_a)), regen.admitted_ids(rec_a),
                      want_a, []))

# (b) batch 1 answered, the rest absent
b1 = [q for q in IDS if BATCH[q] == 1]
rec_b = record(b1, mix)
results.append(report("b-batch1-only", check64["leg_d11"](facts(rec_b)), regen.admitted_ids(rec_b),
                      {"W01", "W03", "W04"}, []))

# (c) batches 1-2 answered with W05 Stop; a simulated candidate commit descending from it -> D11.stop
rec_c = record([q for q in IDS if BATCH[q] <= 2], w05_stop)
results.append(report("c-w05-stop", check64["leg_d11"](facts(rec_c, extra_commit=("c-synthetic",
                      ["tests/test_run_service_replay.py"]))), regen.admitted_ids(rec_c),
                      {"W01", "W03", "W04", "W06", "W07", "W08"}, ["D11.stop"]))

# (d) record (a) with batch 1's admitted ids (W01, W03, W04) applied in memory (real-form control-partial-apply)
st = check64["wout_state"](facts(rec_a))
table = st["table"]
e63 = base["d11"]["e63"]
over = {}
for q in ("W01", "W03", "W04"):
    ent = table[q]
    if ent["whole"]:
        w = ent["whole"]
        new = (SCRATCH / "64-04-out" / w["path"]).read_bytes()
        assert hashlib.sha256(new).hexdigest() == w["new_sha256"] and len(new) == w["new_length"], q
        over[w["path"]] = new
    for p in sorted({e["path"] for e in ent["edits"]}):
        cur = over.get(p, e63[p])
        assert cur == e63[p], (q, p, "two batch-1 ids on one path")
        over[p] = check64["apply_edits"](e63[p], [e for e in ent["edits"] if e["path"] == p])
        assert over[p] is not None and over[p] != e63[p], (q, p)
print("d applied paths:", sorted(over))
results.append(report("d-batch1-applied", check64["leg_d11"](facts(rec_a, rev_over=over)),
                      regen.admitted_ids(rec_a), want_a, []))

print(f"REHEARSALS {sum(results)}/{len(results)}")
sys.exit(0 if all(results) else 1)
```

`$SCRATCH/64-06-record.py`, sha256 `bfdd855dcb33ae680508135f9ea0a96cab27724d4fb73dbb855cf364497df55f`:

```python
"""Scratch (64-06 Task 2, orchestrator): append one batch of developer rulings to 64-WOUT-RULINGS.md.

Usage: ./.venv/Scripts/python.exe -B <this> <k> <selected label for q1> [<label q2> ...]
Each selected label is the exact label string returned by the orchestrator's AskUserQuestion; the literal
token NOT_RULED records `Not ruled.`. Question, header and option text are byte-copied from 64-06-batches.json.
Free-text notes are none unless given as --note <ID>=<text>. Appends only (asserts the old bytes are a prefix),
UTF-8, LF; creates the file with its status paragraph on batch 1.
"""

import json
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ROOT / ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
REC = PH64 / "64-WOUT-RULINGS.md"
DATE = "2026-11-24"

HEAD = (
    "# Phase 64 -- WOUT-01 rulings (per file and per R64-02 node)\n"
    "\n"
    "Written and committed by the orchestrator, one commit per batch, from its own AskUserQuestion, in plan 64-06\n"
    "Task 2 (orchestrator plan; dispatch rule `.planning/v6.5-DISPATCH-RULE.md`). The questions, headers and options\n"
    "are byte-copied from the committed packet `64-WOUT-PACKET.md` (C64-5 `a3231e3823`). An option marked\n"
    "\"(Recommended)\" was an agent recommendation recorded in the packet; selecting it is the developer's act. A\n"
    "recorded section is never edited. CHECK64 leg D11 and REGEN `admitted_ids` read this record.\n"
)


def main(argv):
    notes = {}
    rest = []
    i = 0
    while i < len(argv):
        if argv[i] == "--note":
            k, v = argv[i + 1].split("=", 1)
            notes[k] = v
            i += 2
        else:
            rest.append(argv[i])
            i += 1
    k = int(rest[0])
    picks = rest[1:]
    batches = json.loads((SCRATCH / "64-06-batches.json").read_bytes().decode("utf-8"))
    batch = batches[k - 1]
    if len(picks) != len(batch):
        raise SystemExit(f"batch {k} has {len(batch)} questions, got {len(picks)} selections")
    old = REC.read_bytes() if REC.exists() else None
    if (old is None) != (k == 1):
        raise SystemExit("record presence does not match the batch number")
    out = []
    for s, pick in zip(batch, picks):
        labels = [o["label"] for o in s["options"]]
        if pick != "NOT_RULED" and pick not in labels:
            raise SystemExit(f"{s['id']}: {pick!r} is not an offered label {labels!r}")
        sel = "Not ruled." if pick == "NOT_RULED" else f'"{pick}"'
        out += [s["heading"], "",
                f"**Asked:** {DATE}, by the orchestrator's own AskUserQuestion, batch {k}.", "",
                f'**Question as asked (verbatim):** "{s["question"]}"', "",
                "**Options offered, in order:**", ""]
        out += [f'- `{o["label"]}` -- "{o["description"]}"' for o in s["options"]]
        out += ["", f"**Option selected (verbatim):** {sel}", "",
                f"**Free-text notes (verbatim):** {notes.get(s['id'], 'none')}", ""]
    text = "\n".join(out)
    new = (HEAD + "\n" + text) if old is None else (old.decode("utf-8") + "\n" + text)
    data = new.encode("utf-8")
    assert b"\r" not in data
    if old is not None:
        assert data.startswith(old)
    tmp = REC.with_suffix(".md.tmp")
    tmp.write_bytes(data)
    tmp.replace(REC)
    print(f"BATCH {k} RECORDED {[s['id'] for s in batch]} {len(data)} B")


if __name__ == "__main__":
    main(sys.argv[1:])
```

## Self-Check: PASSED
