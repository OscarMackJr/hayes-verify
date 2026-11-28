---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 03
subsystem: governance
tags: [checkpoint, rulings, DRED-01]
requirements: [DRED-01]
key-files:
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-RULINGS-CHECKPOINT.md
---

# 66-03 SUMMARY -- the per-test checkpoint (D66-04, D66-05)

## Identity

- **Cited rule:** `.planning/v6.6-DISPATCH-RULE.md`.
- **Commits:**
  - P0 `60db307156e339c9ba4a45324dcc4c4f88be07c9`.
  - PLANS_COMMIT `239aaadcb1e071d0a6764bc89f98e76e0dbeba21`. The plans were revised at `8caf9e4bf3` under R66-E2.
  - C66-D `9155463335`.
  - C66-R `6c05dee9f0187bb039280de67b20c77cc0637ef5`.
  - PLAN_BASE `41f7c470139ad34bfa311c23ba30e421d15b656d`.
- **Who ran it:** the orchestrator, in the main session. The checkpoint was blocking and was not auto-approved.
- **Answers:** every one of the 20 answers is the developer's own selection in the orchestrator's `AskUserQuestion`, in six batches. There were no free-text notes (`free_text`: `none`).

## Task 1 (gate, extraction, fill, rehearse)

- **Bootstrap and extraction.** The BOOTSTRAP extract was copied by `boot.py` (sha256 `c9d95b3dadf2c6de43ddc500b52f64c44e8419a150ecb0c8d5a09f471288127d`, agent pick) and equals the heading `d697853f...5830`. The 3 `EXTRACTED` lines equal the pre-registered digests.
- **Gate and fill.** `GATE_OK`; `FILL_OK`; `FILL_STABLE`; `FILLCHECK_OK`.
- **Rehearse.** sha256 `658db18c55d7e2f3ed10234b619c270a23d7ad87e31fdbe7b93c9190ad131727`, last line `REHEARSE_OK`.
- **Batches.** `66-03-batches.txt` holds 15 `R66-C` lines.

## Task 2 (asking)

The batches were asked in this order:
1. EMS: C01-C03.
2. EVIDENCE: C04-C06.
3. PROFILE+SHARD: C07, C08, C13.
4. REFLOG: C09-C12.
5. V62: C14, C15.
6. The items made necessary by render plus parse over the partial answers: P01-P04 (one call) and D13 (one call). P05 was not needed, because F4a was not selected.

- **How the payloads were built.** Each payload was printed by `66-03-batches.py` from `66-03-filled.json` and copied into the call unchanged.
- **How the answers were recorded.** After each call, the selections were written as returned by `66-03-answer.py` (agent pick). It refuses any label that is not one of the item's filled options.
- **Disclosure shown beside batch 5.** The orchestrator's message showed the 66-DIAGNOSIS.md R66-E3/R66-E5 disclosure for #14 and #15, because the pinned question text cannot carry it (plan § Asking allows the row to be shown):
  - the clone cannot prove F14a for #14;
  - #14 is backed only by research's in-memory real-tree rehearsal;
  - #15 flipped in the clone;
  - the fix plan must show #14 PASSED and run the whole of `tests/test_v62_closing_packet.py` in the real tree, or STOP.
- **Bash failures.** Git Bash failed to start four times (exit 5, `add_item`). Nothing ran on any of those attempts; each was retried, or moved to PowerShell for the answer-recording steps.

The answers file `66-03-answers.json` has sha256 `dba9f72764d5400e80881b3e49e89d078498c77f7c2774787a3ccd1fb516e182`, with 20 answers, `UNKNOWN []`, and keys `['answers', 'date', 'diagnosis_commit', 'free_text']`.

## Task 3 (record)

`render` gave `RENDER_OK`. `parse` gave `PARSE_OK`. The re-render matches (`RENDER_STABLE`). There are 20 `Selected (verbatim)` lines, equal to the 20 answered items. C66-R was committed alone.

Parse output. This is derived by `66-03-rulings.py parse`; it is not a ruling:

```text
TEST #1 R66-C01 REBASELINE ENVIRONMENTAL
TEST #2 R66-C02 REBASELINE ENVIRONMENTAL
TEST #3 R66-C03 REBASELINE ENVIRONMENTAL
TEST #4 R66-C04 REBASELINE ENVIRONMENTAL
TEST #5 R66-C05 REBASELINE ENVIRONMENTAL
TEST #6 R66-C06 REBASELINE ENVIRONMENTAL
TEST #7 R66-C07 FIX F7a
TEST #8 R66-C08 FIX F8a
TEST #9 R66-C09 REBASELINE ENVIRONMENTAL
TEST #10 R66-C10 REBASELINE ENVIRONMENTAL
TEST #11 R66-C11 REBASELINE ENVIRONMENTAL
TEST #12 R66-C12 REBASELINE ENVIRONMENTAL
TEST #13 R66-C13 FIX F13a
TEST #14 R66-C14 FIX F14a
TEST #15 R66-C15 FIX F14a
FILE R66-P01 tests/suite_shards.json PERMIT
FILE R66-P02 tests/test_demo1a_profile_boundaries.py PERMIT
FILE R66-P03 tests/test_v62_closing_packet.py PERMIT
FILE R66-P04 tests/v62_closing_packet.py PERMIT
FILE R66-P05 tests/test_demo1a_certification_gate_record.py NOT_ASKED
DURABILITY R66-D13 Standing re-record rule (Recommended)
COUNTS FIXED 5 REBASELINED 10 OTHER 0
PHASE PROCEED
PARSE_OK
```

## Derived next steps (from the parse output only; not rulings)

`PHASE PROCEED`. Nothing is paused.

- **Re-baselined, with registry rows of cause ENVIRONMENTAL:** #1-#6 and #9-#12. #4 is re-baselined "as #5/#6", so F4a is not applied and R66-P05 was not asked.
- **Fixed, all unblocked and all per-file items permitted:**
  - #7 F7a and #8 F8a. R66-P02 permits `tests/test_demo1a_profile_boundaries.py`.
  - #13 F13a. R66-P01 permits `tests/suite_shards.json`, in one manifest edit in the same commit as the new test file, with the final-tree re-measure or STOP.
  - #14 and #15 F14a. R66-P03 permits `tests/test_v62_closing_packet.py`, and R66-P04 permits `tests/v62_closing_packet.py`. This supersedes R64-03 for Phase 66.
- **R66-D13: "Standing re-record rule (Recommended)".** Each of Phases 67-69 that adds or removes a test node re-records the six counts and `unsharded_collected` in the same commit.
- **The plans that may now be planned:**
  - one fix plan for F7a+F8a;
  - one fix plan for F14a, which must show #14 PASSED in the real tree and run the whole of `tests/test_v62_closing_packet.py` there (R66-E5);
  - the registry and manifest plan. It carries F13a and the R66-03 row, together with `tests/test_v66_ruled_reds.py` in one commit. It must show `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` PASSED in the real tree (R66-E4), and the final-tree collect must reproduce F13a, or STOP;
  - the TARGETED66 compare plan.

## Deviations

- **Agent picks (not rulings):** `boot.py`, which copies the bootstrap by regex rather than by the Write tool, so the bytes are exact; `66-03-answer.py`; `66-03-batches.py`; and the `66-03-vars.sh` variables.
- **A corrected variable.** The first PLAN_BASE value written to the vars file was wrong. It was corrected to the full hash before any command used it.
- **The #14/#15 disclosure was shown beside the batch, not inside the question text.** See Task 2.

## Delta checks

- The `porc`, `count` and `diff` snapshot pairs are all the same, so there is no WORKTREE_CHANGED.
- `REFS_SAME`, `SRCTESTS_SAME` and `SRCDIFF_SAME` all hold.
- 0 paths outside `.planning/` changed.

## Scripts (full text and sha256)

### 66-03-extract.py, sha256 `d697853fd207c8b7d6d740817dd5794b74d77f5b0d3bed8066c493e71db65830`

```python
"""66-03 extraction (66-01 Common additions convention): reads 66-03-PLAN.md as bytes and
writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md"
HERE = Path(__file__).resolve().parent
FILES = {"gate": "66-03-gate.py", "rulings": "66-03-rulings.py", "questions": "66-03-questions.json"}


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


names = sys.argv[1:]
if not names or any(n not in FILES for n in names):
    print("USAGE:", " ".join(FILES))
    sys.exit(2)
for name in names:
    data = exact(name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / FILES[name]
    out.write_bytes(data)
    print("EXTRACTED", FILES[name], hashlib.sha256(out.read_bytes()).hexdigest())
```

### 66-03-gate.py, sha256 `43cbbf8da52c8bcad6f6a1a01125d2e9acf834643fd5ee6312d25cf0f9d9275b`

```python
"""66-03 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md"
SELFTEST_SHA = "7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091"


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def check(*extra):
    proc = subprocess.run(
        [str(ROOT / ".venv/Scripts/python.exe"), "-B", ".planning/v6.6-DISPATCH-CHECK.py.txt", *extra],
        cwd=str(ROOT), capture_output=True,
    )
    return proc.stdout.decode("utf-8").replace("\r", ""), proc.stderr


got, err = check()
st, st_err = check("--self-test")
print(got, end="")
print("STDERR_BYTES", len(err))
print("SELFTEST_LAST", st.rstrip("\n").split("\n")[-1])
print("SELFTEST_SHA", hashlib.sha256(st.encode("utf-8")).hexdigest())
print("SELFTEST_STDERR_BYTES", len(st_err))
ok = got == exact("gate-output") and not err and not st_err
ok = ok and hashlib.sha256(st.encode("utf-8")).hexdigest() == SELFTEST_SHA
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
```

### 66-03-rulings.py, sha256 `5f7b00c50b7594e23615571e33224d60666d8048882d2a391e6a46bf66879c72`

```python
"""66-03 rulings tool (D66-04, D66-05). Agent-prepared mechanics; it rules on nothing.
  fill <questions.json> <66-DIAGNOSIS.md> <out.json>   fill placeholders from the record's machine-read values
  synth <filled.json> <mix> <out.json>                 a synthetic answers file (rehearsal only, never a ruling)
  render <filled.json> <answers.json> <out.md>         the verbatim record from an answers file
  parse <filled.json> <record.md>                      validate the record and derive each item's disposition
  rehearse <filled.json> <workdir>                     every synthetic mix + three tampered records (no ruling)
  fillcheck <questions.json> <66-DIAGNOSIS.md> <dir>   fill over the record and three tampered binding forms
All I/O is bytes, UTF-8, LF. Each mode prints its result lines and a final *_OK or *_REFUSED line."""
import hashlib
import json
import re
import sys
from pathlib import Path

FIXES = {"F4a": ["tests/test_demo1a_certification_gate_record.py"],
         "F7a": ["tests/test_demo1a_profile_boundaries.py"],
         "F8a": ["tests/test_demo1a_profile_boundaries.py"],
         "F13a": ["tests/suite_shards.json"],
         "F14a": ["tests/test_v62_closing_packet.py", "tests/v62_closing_packet.py"]}
PERMIT = "Permit (Recommended)"
HEX = re.compile(r"^[0-9a-f]{64}$")
MIXES = ("all-fix", "all-rebaseline", "recommended", "recommended-f4a", "label-disagree", "partial",
         "refuse-file", "pause-one", "no-durability", "split-f14a", "request-fix")


def load(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


def dump(obj, path):
    Path(path).write_bytes((json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def binding_lines(text):
    """Presence gate only: the exact lines APPLIED_OK and DELTA_OK inside a fenced block of the record's
    `## Rehearsals` section. The binding itself is 66-02-applied.py's APPLIED_OK, asserted in 66-02 Task 3."""
    m = re.search(r"\n## Rehearsals\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        return False
    inside, fenced = False, set()
    for line in m.group(1).split("\n"):
        if line.startswith("```"):
            inside = not inside
            continue
        if inside:
            fenced.add(line.rstrip())
    return "APPLIED_OK" in fenced and "DELTA_OK" in fenced


def fillcheck(qpath, dpath, work):
    """fill over the record, then over three tampered copies that must be refused."""
    w = Path(work)
    w.mkdir(parents=True, exist_ok=True)
    text = Path(dpath).read_bytes().decode("utf-8")
    lines = [f"FILLCHECK real {fill(qpath, dpath, w / 'f-real.json')[-1].split(' ')[0]}"]
    sec = re.search(r"\n## Rehearsals\n(.*?)(?=\n## |\Z)", text, re.S)
    rest = text.replace("\nAPPLIED_OK\n", "\n").replace("\nDELTA_OK\n", "\n")
    tampered = {
        "one-line": rest.replace("\n## Rehearsals\n", "\n## Rehearsals\n\n```text\nAPPLIED_OK DELTA_OK\n```\n", 1),
        "unfenced": rest.replace("\n## Rehearsals\n", "\n## Rehearsals\n\nAPPLIED_OK\nDELTA_OK\n", 1),
        "outside-section": rest.replace("\n## Rehearsals\n",
                                        "\n```text\nAPPLIED_OK\nDELTA_OK\n```\n\n## Rehearsals\n", 1),
    }
    for name, data in tampered.items():
        (w / f"t-{name}.md").write_bytes(data.encode("utf-8"))
        res = fill(qpath, w / f"t-{name}.md", w / f"f-{name}.json")[-1].split(" ")[0]
        lines.append(f"FILLCHECK {name} {res}")
    ok = sec is not None and lines[0].endswith("FILL_OK") and all(x.endswith("FILL_REFUSED") for x in lines[1:])
    return lines + ["FILLCHECK_OK" if ok else "FILLCHECK_REFUSED"]


def fill(qpath, dpath, out):
    text = Path(dpath).read_bytes().decode("utf-8")
    if "\r" in text:
        return ["FILL_REFUSED CR in the diagnosis record"]
    if not binding_lines(text):
        return ["FILL_REFUSED no exact APPLIED_OK and DELTA_OK lines in a ## Rehearsals fenced block"]
    m = re.search(r"\n## Machine-read values\n\n```text\n(.*?)\n```\n", text, re.S)
    if not m:
        return ["FILL_REFUSED no machine-read block"]
    digests, values = {}, {}
    for line in m.group(1).split("\n"):
        parts = line.split(" ")
        if parts[0] == "FIXDIGEST" and len(parts) == 6 and all(HEX.match(p) for p in parts[3:]):
            digests.setdefault(parts[1], []).append(parts[2:])
        elif parts[0] in ("MID23", "SHARDNOTE") and len(parts) > 1 and parts[0] not in values:
            values[parts[0]] = line[len(parts[0]) + 1:]
        elif not (parts[0] == "COMBINED" and len(parts) == 4 and HEX.match(parts[3])):
            return [f"FILL_REFUSED bad machine-read line {line!r}"]
    for fid, paths in FIXES.items():
        if sorted(p[0] for p in digests.get(fid, [])) != sorted(paths):
            return [f"FILL_REFUSED {fid} files {sorted(p[0] for p in digests.get(fid, []))} != {sorted(paths)}"]
    if sorted(values) != ["MID23", "SHARDNOTE"]:
        return [f"FILL_REFUSED values {sorted(values)}"]
    subs = {fid: "; ".join(f"`{p}` {b[:12]} -> {a[:12]}, diff {d[:12]}" for p, b, a, d in sorted(rows))
            for fid, rows in digests.items()}
    subs.update(values)
    raw = Path(qpath).read_bytes().decode("utf-8")
    for k, v in subs.items():
        raw = raw.replace("{" + k + "}", v.replace("\\", "\\\\").replace('"', '\\"'))
    left = sorted(set(re.findall(r"\{(F4a|F7a|F8a|F13a|F14a|MID23|SHARDNOTE)\}", raw)))
    if left:
        return [f"FILL_REFUSED unfilled {left}"]
    return [f"FILLED {dump(json.loads(raw), out)}", "FILL_OK"]


def labels(item):
    return [o["label"] for o in item["options"]]


def required_files(q, fixes):
    return [f for f in q["files"] if any(x in fixes for x in f["fixes"])]


def synth(fpath, mix, out):
    q = load(fpath)
    if mix not in MIXES:
        return [f"SYNTH_REFUSED mix {mix}"]
    ans = {}
    for t in q["tests"]:
        ls = labels(t)
        rec = next(x for x in ls if x.endswith("(Recommended)"))
        fix = next((x for x in ls if x.startswith("Fix ")), None)
        rebase = next(x for x in ls if x.startswith("Re-baseline"))
        pick = {"all-fix": fix or rec, "all-rebaseline": rebase}.get(mix, rec)
        if mix == "recommended-f4a" and t["n"] == 4:
            pick = "Fix F4a"
        if mix == "label-disagree" and t["n"] == 7:
            pick = "Fix F7a, please"
        if mix == "pause-one" and t["n"] == 9:
            pick = "Leave and pause"
        if mix == "split-f14a" and t["n"] == 15:
            pick = rebase
        if mix == "request-fix" and t["n"] == 2:
            pick = "Request a pinned fix (pauses)"
        if mix == "partial" and t["n"] > 7:
            continue
        ans[t["id"]] = pick
    chosen = {a.split(" ")[1] for a in ans.values() if a.startswith("Fix ") and a.split(" ")[1] in FIXES}
    for f in required_files(q, chosen):
        ans[f["id"]] = "Refuse" if (mix == "refuse-file" and f["id"] == "R66-P01") else PERMIT
    if "F13a" in chosen and mix != "no-durability":
        ans[q["durability"]["id"]] = "Standing re-record rule (Recommended)"
    record = {"answers": ans, "date": "SYNTHETIC", "diagnosis_commit": "SYNTHETIC", "free_text": "none"}
    return [f"SYNTH {mix} {dump(record, out)}", "SYNTH_OK"]


def items(q):
    out = [(t["id"], t["node"], t) for t in q["tests"]]
    out += [(f["id"], f["path"], f) for f in q["files"]]
    out.append((q["durability"]["id"], "tests/suite_shards.json durability", q["durability"]))
    return out


def render(fpath, apath, out):
    q, a = load(fpath), load(apath)
    ans = a["answers"]
    known = {i for i, _, _ in items(q)}
    if set(ans) - known:
        return [f"RENDER_REFUSED unknown ids {sorted(set(ans) - known)}"]
    lines = ["# Phase 66 -- per-test checkpoint rulings (D66-04, D66-05)", "",
             "**Source.** The developer's selections in the orchestrator's own `AskUserQuestion` during "
             "`/gsd-execute-phase 66` (plan 66-03), " + a["date"] + ". The options were agent-prepared from "
             "`66-DIAGNOSIS.md` (C66-D `" + a["diagnosis_commit"] + "`), and \"(Recommended)\" marks the "
             "orchestrator's recommendation. Free-text notes (verbatim): " + a["free_text"] + ".", ""]
    for rid, subject, item in items(q):
        if rid not in ans:
            continue
        opts = "; ".join(f"`{x}`" for x in labels(item))
        lines += [f"## {rid} -- {subject}", "", f"**Question (verbatim):** \"{item['question']}\"", "",
                  f"**Options offered, in order:** {opts}.", "", f"**Selected (verbatim):** \"{ans[rid]}\"", ""]
    chosen = {v.split(" ")[1] for k, v in ans.items() if k.startswith("R66-C") and v.startswith("Fix ")}
    need = {f["id"] for f in required_files(q, chosen)}
    if "F13a" in chosen:
        need.add(q["durability"]["id"])
    not_asked = [f"- {f['id']} -- {f['path']}: not asked; no selected fix edits it."
                 for f in q["files"] if f["id"] not in need]
    if "F13a" not in chosen:
        not_asked.append(f"- {q['durability']['id']}: not asked; F13a was not selected.")
    unanswered = [f"- {t['id']} -- {t['node']}" for t in q["tests"] if t["id"] not in ans]
    unanswered += [f"- {i}" for i in sorted(need) if i not in ans]
    lines += ["## Not asked", ""] + (not_asked or ["- none"]) + ["", "## Unanswered", ""]
    lines += (unanswered or ["- none"]) + [""]
    Path(out).write_bytes("\n".join(lines).encode("utf-8"))
    return [f"RENDERED {hashlib.sha256(Path(out).read_bytes()).hexdigest()}", "RENDER_OK"]


SEC = re.compile(r"^## (R66-[CPD]\d\d) -- (.+)\n\n\*\*Question \(verbatim\):\*\* \"(.*)\"\n\n"
                 r"\*\*Options offered, in order:\*\* (.*)\.\n\n\*\*Selected \(verbatim\):\*\* \"(.*)\"$", re.S)


def parse(fpath, rpath):
    q = load(fpath)
    text = Path(rpath).read_bytes().decode("utf-8")
    if "\r" in text:
        return ["PARSE_REFUSED CR byte"]
    by = {i: (s, it) for i, s, it in items(q)}
    got = {}
    for chunk in text.split("\n## ")[1:]:
        chunk = "## " + chunk.rstrip("\n")
        if chunk.startswith("## Not asked") or chunk.startswith("## Unanswered"):
            continue
        m = SEC.match(chunk)
        if not m:
            return [f"PARSE_REFUSED malformed section {chunk.split(chr(10))[0]!r}"]
        rid, subject, question, opts, sel = m.groups()
        if rid not in by or rid in got:
            return [f"PARSE_REFUSED unknown or repeated id {rid}"]
        s, it = by[rid]
        if subject != s or question != it["question"] or opts != "; ".join(f"`{x}`" for x in labels(it)):
            return [f"PARSE_REFUSED {rid} subject, question or options differ from the question set"]
        got[rid] = sel
    out, paused = [], []
    fixes_sel = {}
    for t in q["tests"]:
        sel = got.get(t["id"])
        if sel is None:
            d = "UNRULED"
        elif sel not in labels(t):
            d = "OTHER (not an offered label; ask again)"
        elif sel.startswith("Fix "):
            d = "FIX " + sel.split(" ")[1]
            fixes_sel[t["id"]] = sel.split(" ")[1]
        elif sel.startswith("Re-baseline"):
            kind = sel.split(": ", 1)[1].split(",")[0].replace(" (Recommended)", "")
            d = "REBASELINE " + {"environmental": "ENVIRONMENTAL", "stale pin": "STALE_PIN",
                                 "test defect": "TEST_DEFECT"}[kind]
        elif sel.startswith("Request "):
            d = "REQUEST_FIX (pauses; a later checkpoint)"
        else:
            d = "PAUSE"
        out.append([t, d])
    file_state = {}
    for f in q["files"]:
        sel = got.get(f["id"])
        needed = any(x in fixes_sel.values() for x in f["fixes"])
        st = ("NOT_ASKED" if not needed else "UNRULED") if sel is None else \
            ("PERMIT" if sel == PERMIT else "REFUSE" if sel == "Refuse" else "OTHER")
        if sel is not None and not needed:
            return [f"PARSE_REFUSED {f['id']} asked although no selected fix edits {f['path']}"]
        file_state[f["id"]] = st
    lines = []
    for row in out:
        t, d = row
        if d.startswith("FIX "):
            fid = d.split(" ")[1]
            bad = [f["id"] for f in q["files"] if fid in f["fixes"] and file_state[f["id"]] != "PERMIT"]
            if bad:
                d += " BLOCKED " + ",".join(bad)
                row[1] = d
        if not (d.startswith("REBASELINE") or (d.startswith("FIX ") and "BLOCKED" not in d)):
            paused.append(t["id"])
        lines.append(f"TEST #{t['n']} {t['id']} {d}")
    for f in q["files"]:
        lines.append(f"FILE {f['id']} {f['path']} {file_state[f['id']]}")
    dur = q["durability"]
    dsel = got.get(dur["id"])
    if "F13a" in fixes_sel.values():
        ds = "UNRULED" if dsel is None else (dsel if dsel in labels(dur) else "OTHER")
        if ds in ("UNRULED", "OTHER"):
            paused.append(dur["id"])
    else:
        if dsel is not None:
            return ["PARSE_REFUSED R66-D13 asked although F13a was not selected"]
        ds = "NOT_ASKED"
    lines.append(f"DURABILITY {dur['id']} {ds}")
    for fid in FIXES:
        serves = [t["id"] for t in q["tests"] if f"Fix {fid}" in [x.replace(" (Recommended)", "")
                                                              for x in labels(t)]]
        picked = [i for i in serves if fixes_sel.get(i) == fid]
        if picked and picked != serves:
            lines.append(f"SPLIT {fid} selected for {','.join(picked)} of {','.join(serves)}")
            paused.extend(i for i in serves if i not in paused)
    kinds = [d.split(" ")[0] for _, d in out]
    fixed = sum(1 for _, d in out if d.startswith("FIX ") and "BLOCKED" not in d)
    lines.append(f"COUNTS FIXED {fixed} REBASELINED {kinds.count('REBASELINE')} "
                 f"OTHER {len(out) - fixed - kinds.count('REBASELINE')}")
    lines.append("PHASE PROCEED" if not paused else "PHASE PAUSE " + ",".join(paused))
    return lines + ["PARSE_OK"]


def rehearse(fpath, work):
    """Every synthetic mix rendered and parsed, plus three tampered records that must be refused."""
    w = Path(work)
    w.mkdir(parents=True, exist_ok=True)
    lines = []
    for mix in MIXES:
        synth(fpath, mix, w / f"a-{mix}.json")
        render(fpath, w / f"a-{mix}.json", w / f"r-{mix}.md")
        res = parse(fpath, w / f"r-{mix}.md")
        lines.append(f"MIX {mix} " + " | ".join(x for x in res if x.split(" ")[0] in
                                                ("SPLIT", "COUNTS", "PHASE", "DURABILITY", "PARSE_OK")))
        lines += [f"  {x}" for x in res if x.startswith("TEST ") and "REBASELINE" not in x]
    base = (w / "r-recommended.md").read_bytes()
    tampered = {
        "question-edited": base.replace(b"Fix, re-baseline, or leave and pause?", b"Fix or pause?", 1),
        "cr-byte": base.replace(b"\n", b"\r\n", 1),
        "file-item-unneeded": (w / "r-all-rebaseline.md").read_bytes().replace(
            b"## Not asked", b"## R66-P01" + base.split(b"## R66-P01", 1)[1].split(b"\n## ", 1)[0]
            + b"\n\n## Not asked", 1),
    }
    for name, data in tampered.items():
        (w / f"t-{name}.md").write_bytes(data)
        lines.append(f"TAMPER {name} {parse(fpath, w / f't-{name}.md')[-1]}")
    ok = all(x.split(" ")[-1] != "PARSE_OK" for x in lines if x.startswith("TAMPER"))
    return lines + ["REHEARSE_OK" if ok else "REHEARSE_REFUSED"]


def main(argv):
    modes = {"fill": (fill, 3), "synth": (synth, 3), "render": (render, 3), "parse": (parse, 2),
             "rehearse": (rehearse, 2), "fillcheck": (fillcheck, 3)}
    if not argv or argv[0] not in modes or len(argv) - 1 != modes[argv[0]][1]:
        print("USAGE: fill|synth|render|parse|rehearse|fillcheck ...")
        return 2
    res = modes[argv[0]][0](*argv[1:])
    for line in res:
        print(line)
    return 0 if res[-1].endswith("_OK") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 66-03-batches.py, sha256 `229024c10a5527a5042d542a65f1eafd35cc6c5d1ff374c46d82379c574799a7`

```python
"""66-03 batch printer (orchestrator, Task 1): reads 66-03-filled.json and prints each § Asking batch as the exact
AskUserQuestion payload (question text, header, option labels and descriptions in order). Never edits a text."""
import json
import sys
from pathlib import Path

filled = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
tests = {t["id"]: t for t in filled["tests"]}
BATCHES = [
    ("1 EMS", ["R66-C01", "R66-C02", "R66-C03"]),
    ("2 EVIDENCE", ["R66-C04", "R66-C05", "R66-C06"]),
    ("3 PROFILE+SHARD", ["R66-C07", "R66-C08", "R66-C13"]),
    ("4 REFLOG", ["R66-C09", "R66-C10", "R66-C11", "R66-C12"]),
    ("5 V62", ["R66-C14", "R66-C15"]),
]
out = []
payloads = {}
for name, ids in BATCHES:
    out.append("=== BATCH " + name)
    qs = []
    for i in ids:
        t = tests[i]
        out.append(i + " " + t["question"])
        qs.append({"question": t["question"], "header": t["header"], "multiSelect": False,
                   "options": [{"label": o["label"], "description": o["description"]} for o in t["options"]]})
    payloads[name] = qs
Path(sys.argv[2]).write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
Path(sys.argv[3]).write_text(json.dumps(payloads, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("BATCHES", len(BATCHES), "QUESTIONS", sum(len(b[1]) for b in BATCHES))
```

### 66-03-answer.py, sha256 `7685e69392db91197b6a65c8e28ff1e014937380799737985f671f55b1ccfb83`

```python
"""Orchestrator helper (66-03 Task 2): record the developer's returned selections, as returned, into
66-03-answers.json. Refuses a selection that is not exactly one of the item's filled option labels (free text is
recorded only through the explicit `free` mode, verbatim). Never chooses or edits a selection.
Usage: 66-03-answer.py <filled.json> <answers.json> <diagnosis_commit> set <ID>=<label> [<ID>=<label> ...]
       66-03-answer.py <filled.json> <answers.json> <diagnosis_commit> free <ID>=<verbatim text>"""
import json
import sys
from pathlib import Path

filled = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
ans_path = Path(sys.argv[2])
commit = sys.argv[3]
mode = sys.argv[4]
items = {t["id"]: t for t in filled["tests"]}
items.update({f["id"]: f for f in filled["files"]})
items[filled["durability"]["id"]] = filled["durability"]
data = json.loads(ans_path.read_text(encoding="utf-8")) if ans_path.exists() else {
    "answers": {}, "free_text": "none", "date": "2026-11-28", "diagnosis_commit": commit}
assert data["diagnosis_commit"] == commit
for pair in sys.argv[5:]:
    key, _, value = pair.partition("=")
    assert key in items, ("UNKNOWN_ITEM", key)
    assert key not in data["answers"], ("ALREADY_ANSWERED", key)
    if mode == "set":
        labels = [o["label"] for o in items[key]["options"]]
        assert value in labels, ("NOT_AN_OPTION", key, value, labels)
    elif mode != "free":
        raise SystemExit("BAD_MODE")
    data["answers"][key] = value
    print("RECORDED", key, repr(value))
ans_path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
print("ANSWERS", len(data["answers"]))
```
