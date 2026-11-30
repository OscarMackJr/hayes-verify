---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 10
subsystem: regen harness (DOUT-01) / output checkpoint (D67-02)
tags: [regen, DOUT-01, D67-02, D67-03, R67-06, R67-07, R67-08, X67-02, X67-12]
requires: ["C67-G2 5eeb4bdc97 and C67-G2b 1798462 (67-09)", "67-PREREG-2.md", "67-WOUT-RULINGS.md (C67-RW, orchestrator)"]
provides: ["67-WOUT-EDITS.json (harness --emit67, C67-E)", "67-WOUT-PACKET.md (agent-prepared, C67-E)", "the harness parse of the committed record: 13 of 13 ids admitted, no halt"]
affects: [67-11]
tech-stack:
  added: []
  patterns: ["record parse rehearsed over answered forms before asking (Task 1), then re-run over the committed record (Task 3)", "record-versus-packet byte equality per section (heading, question, options)"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-EDITS.json
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-PACKET.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-10-SUMMARY.md
  modified: []
decisions:
  - "No ruling was made here. The 13 output rulings are the developer's, recorded verbatim by the orchestrator in 67-WOUT-RULINGS.md (C67-RW); X67-12 is the developer's execute ruling on the Task 1 acceptance count."
requirements-completed: []
metrics:
  tasks: 3
  files: 3
  completed: 2026-11-30
---

# Phase 67 Plan 10: edits table, output packet, output checkpoint -- Summary

The Phase 67 edits table was emitted by the harness (`--emit67`, twice, byte-identical) and the
per-file output packet was built from it (C67-E). The developer then ruled every one of the 13
packet questions through the orchestrator's own AskUserQuestion, in four batches, each committed
alone (C67-RW). Every selection is `"Accept (Recommended)"`. The harness's own record parse, run
in memory over the committed record, admits all 13 ids and returns no halt reason. Every record
section's question and option lines equal the packet's byte for byte. Under D67-03 nothing stops
the phase, and 67-11 may apply the 13 admitted ids with `--apply67`.

No agent text ruled anything. Task 2 was run by the orchestrator, not by an executor.

## Values and rulings

- Rule: `.planning/v6.6-DISPATCH-RULE.md`. CHECK66 at HEAD `3bdd6d51e9` (before the SUMMARY): `PLANS 34`, `PROBLEMS 0`.
- PLAN sha256 `829b584f8f44942b4e6cdaecf36c34d69c7894e61826a430ac9f1856ee0d1820` (measured, matched).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`. PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`
  (`git rev-list HEAD | grep -cx` = 1).
- C67-G2 `5eeb4bdc97671ebb4dfa792db8793cef50841512`. C67-G2b `17984620d323b8627262bcfa9914049e59733714`
  (`test(67-09): regen harness CLEAN_MANIFEST_LENGTH derived site (X67-11, R67-06)`).
- START_COMMIT_67 `47de79251a061e1d98b2b797a1247b1843721f37`.
- PLAN_BASE for Task 3 = HEAD at dispatch = `3bdd6d51e917d70ebf5123308c94b3e9e3a7899d` (measured).
- Checkpoint 1 (assumed per R67-02, confirmed): `**Selected (verbatim):** "New profile file (Recommended)"`, `grep -c` = 1.

### Commits

| Id | Hash | Content |
|----|------|---------|
| C67-E | `31b95fe8cb31d05b98862a9dd56f8f5b8c2240a0` | `A` 67-WOUT-EDITS.json, `A` 67-WOUT-PACKET.md (Task 1, executor) |
| C67-RW batch 1 | `1a9d415527c6bc4a0aefaa6536a62b26bce2dcf8` | `A` 67-WOUT-RULINGS.md (X02-X05), orchestrator |
| C67-RW batch 2 | `60875ea618188e4ae033844319de0fe0881fd582` | `M` 67-WOUT-RULINGS.md (X07, X08, X09, X12), orchestrator |
| C67-RW batch 3 | `39715f21ae23b4a895f99dd799235cae176193c4` | `M` 67-WOUT-RULINGS.md (X13, X15, X16, X17), orchestrator |
| C67-RW batch 4 | `97d6b90fc74c33be32edf2fcfa466e3ba6daf779` | `M` 67-WOUT-RULINGS.md (X18), orchestrator |
| X67-12 | `3bdd6d51e917d70ebf5123308c94b3e9e3a7899d` | `M` 67-EXECUTE-RULINGS.md only, orchestrator |
| SUMMARY | this commit | `A` 67-10-SUMMARY.md only |

Each C67-RW commit was audited with `git show --name-status`: each lists exactly the one path
`.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-WOUT-RULINGS.md` (`A` once,
then `M` three times). `git log --format=%H -- <record>` lists exactly those four hashes.

### Decisions in force (verbatim)

From 67-CONTEXT.md:

- **D67-02 -- Output rulings at their own, later checkpoint.** After the digest is approved and the regen script has
  run, a separate blocking `checkpoint:human-verify` shows every regenerated output's before/after diff, one ruling
  per file (mirrors Phase 64's WOUT checkpoint). [Selected: "Separate, after digest (Recommended)"]
- **D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that
  file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan.
  Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]

From 67-PLAN-RULINGS.md (question and selection; effects are in the source):

- **R67-06** -- **Question (verbatim):** "OQ6 — How the regen harness is extended (D67-07). Measured: the harness takes its expected bytes from a fresh regeneration, so once the constants move, 3 of its 18 nodes go red. 20 terminal_sha256 sites in 8 modules plus W02 change. Derived literals it does not regenerate also move: 8 run-id lines, 4 manifest-sha lines, terminal.py:84, and about 36 crash-matrix terminal digests."
  **Options offered, in order:** `Generation 2 in same file (Recommended)`; `Separate harness file`; `Hand-edit derived literals`.
  **Selected (verbatim):** "Generation 2 in same file (Recommended)"
- **R67-07** -- **Question (verbatim):** "OQ6b — Restating D67-03 for the output checkpoint: if a module whose assertions are tied to the new values is ruled 'keep old', the tree stays red. Under D67-03 the phase then stops and routes to a gap plan. Should the output checkpoint state that on every ruling?"
  **Options offered, in order:** `State it at the checkpoint (Recommended)`; `No restatement`.
  **Selected (verbatim):** "State it at the checkpoint (Recommended)"
- **R67-08** -- **Question (verbatim):** "OQ7 — Per-file dispositions that D67-08 leaves open. Which of these stay unchanged, with the reason recorded? Measured: the 3 phase26 demo1a goldens are blob-pinned by DEMO_1A_CERTIFICATION.json. scripts/preflight.ps1 cannot be written and stays true under the new-file option. Leaving docs/demo3/PER_CONTROL_DESIGN_RECORD.json and W01 bindings.ems_pin unchanged keeps W01 byte-identical. Selected items stay unchanged; unselected items get regenerated or edited under a ruling."
  **Options offered, in order:** `3 phase26 goldens`; `scripts/preflight.ps1`; `demo3 design record + W01 ems_pin`.
  **Selected (verbatim):** "3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"

From 67-EXECUTE-RULINGS.md (selection and effect lines, verbatim; the full questions are in the source):

- **X67-02:** "Exempt this path, all plans (Recommended)" -- "For 67-01..67-12, the check passes if its only output is the pre-existing ` M tests/demo3_run_request_draft.py`, and only while that file's porcelain line is unchanged (PORC_SAME). Any other path is still a STOP. Each SUMMARY records this as a disclosed deviation. 67-01's SUMMARY gets committed and the phase continues."
- **X67-03:** "Plug in, resume (Recommended)" -- "Keep the 900 s limit. You connect mains power. The same executor resumes and keeps the measurements it has (the 971 s run is disclosed, and its outcomes stand as measured). It finishes G4-runid, G5 and the harness, each still held to 900 s."
- **X67-04:** "DERIVED, file-level (Recommended)" -- "Accept the executor's reading. The 12 nodes are recorded with `basis=6.3-resume-file-level-outside-the-named-families`. The count gap is recorded as `DIVERGES_FROM_RESEARCH resume research 36 measured 39`. No STOP."
- **X67-05:** "Amend seam, edit to 21 (Recommended)" -- "Record an execute ruling that adds tests/test_run_service_chain.py to the 67-06 seam for this one assert only (20 -> 21, R67-10 class: kept name, count moved by the new stop). No other line of the file changes."
- **X67-06:** "Update both counts (Recommended)" -- "Edit :327 to add the one new code to the sum, and :395 to 63/21, same R67-10 class. Disclosed in the SUMMARY."
- **X67-07:** "DERIVED by import (Recommended)" -- "Class it DERIVED, the resume-import family under X67-04. Record that the pre-registration missed it, and have 67-08's regeneration heal it like the other resume nodes."
- **X67-08:** "Serial groups, 900 s each (Recommended)" -- "The 900 s limit applies per group. Split group C per file so each run fits, run any file that alone exceeds 900 s (the slow subprocess-build and mutation_kills files) as its own background run with a 3,600 s cap, and judge every node. Applies to 67-06, 67-11 and 67-12."
- **X67-09:** "Accept, covered by R66-C01..03 (Recommended)" -- "These three nodes count as pre-existing environmental reds under R66-C01..C03 for 67-06..67-12, but only while they also fail in BASE65 with the same cause. Any other unlisted red is still a STOP. Recorded as X67-09; the 67-06 commits stand."
- **X67-10:** "Stands: 11 DERIVED, disclose (Recommended)" -- "The acceptance line is read as 'no red here beyond 67-PREREG-2 DERIVED nodes'. The 11 DERIVED applicability_pin nodes are expected to heal in 67-08's regeneration. Recorded as X67-10; 67-08 dispatches."
- **X67-11:** "Add a site before 67-10 (Recommended)" -- "A follow-up harness-only commit adds one STORE_SEALED CLEAN_MANIFEST_LENGTH site, with _p67_manifest_sha_1 also returning the manifest length it measures. Same permitted paths, same rules, re-run harness, judge and delta checks. Disclosed as a pre-registration miss (RESEARCH § 5.4). Then 67-10 emits with it included."
- **X67-12:** "Stands: per-option count 13 (Recommended)" -- "The item is read as one Keep old option per section carrying both phrases (13 = 13). Recorded as X67-12 and disclosed in 67-10-SUMMARY; the packet is not changed."

## Task 3: the harness parse of the committed record

`$SCRATCH/67-10-parse.py` execs `tests/test_ems_v2_output_regen.py` in memory, with `tests/`, the
repo root and `src/` on `sys.path`. It reads the packet and the record as HEAD blobs (`git show
HEAD:<path>`) and calls the harness's own `admitted_ids_67` / `halt_reasons_67` on the record
text. It then compares each record section with the packet section of the same id, in packet
order. Three parts must match byte for byte: the heading, the question text between the record's
`**Question as asked (verbatim):** "` and its closing quote (packet: the line between the QUESTION
markers), and the three option list lines. It writes nothing. Exit code 0.

Output (`$SCRATCH/67-10-parse.txt`, sha256 `0ddb341b0e3e18702db25abb0d2ea148f19d7d13b548dd41a84fcba320a7e890`), in full:

```text
PACKET sections 13: X02 X03 X04 X05 X07 X08 X09 X12 X13 X15 X16 X17 X18
RECORD sections 13: X02 X03 X04 X05 X07 X08 X09 X12 X13 X15 X16 X17 X18
ADMITTED 13: X02 X03 X04 X05 X07 X08 X09 X12 X13 X15 X16 X17 X18
HALT_REASONS 0: []
ALL_ADMITTED
SECTION X02: question = options 3/3 =
SECTION X03: question = options 3/3 =
SECTION X04: question = options 3/3 =
SECTION X05: question = options 3/3 =
SECTION X07: question = options 3/3 =
SECTION X08: question = options 3/3 =
SECTION X09: question = options 3/3 =
SECTION X12: question = options 3/3 =
SECTION X13: question = options 3/3 =
SECTION X15: question = options 3/3 =
SECTION X16: question = options 3/3 =
SECTION X17: question = options 3/3 =
SECTION X18: question = options 3/3 =
RECORD_MATCHES_PACKET
```

There is no `HALT ` line, so no Keep old or Stop was selected and D67-03 does not trigger. The
result matches the orchestrator's in-memory measurement given at dispatch: 13 admitted, `[]`
halts.

Admitted ids, with their paths (from the packet headings), all `"Accept (Recommended)"`:

| Id | Path | Batch |
|----|------|-------|
| X02 | docs/run_service/TERMINAL_RECORD_GOLDEN.json | 1 |
| X03 | tests/test_run_service_entry.py | 1 |
| X04 | tests/test_run_service_replay.py | 1 |
| X05 | tests/test_run_service_resume.py | 1 |
| X07 | tests/test_run_service_crash_matrix.py | 2 |
| X08 | tests/test_run_service_retained_seal.py | 2 |
| X09 | tests/test_run_service_command.py | 2 |
| X12 | tests/test_run_service_duplicate.py | 2 |
| X13 | tests/test_run_service_ledger.py | 3 |
| X15 | tests/test_run_service_identity.py | 3 |
| X16 | tests/test_run_service_single_use.py | 3 |
| X17 | tests/test_run_service_store_sealed.py | 3 |
| X18 | tests/test_run_service_terminal.py | 4 |

The free-text notes are `none` for all 13. Ids X01, X06, X10, X11 and X14 have no question (the
packet's `## Unchanged outputs` section; W01 per R67-08).

### Script and artifact hashes

| File | sha256 |
|------|--------|
| `$SCRATCH/67-10-parse.py` (Task 3) | `309e7efc7728299b65a12862cdb4d399269d79611facef8735383b8e1d27ff29` |
| `$SCRATCH/67-10-parse.txt` (Task 3) | `0ddb341b0e3e18702db25abb0d2ea148f19d7d13b548dd41a84fcba320a7e890` |
| `$SCRATCH/67-10-rehearse.py` (Task 1) | `1738bf96cf568e047277090ae9973cafc2550c76e33ff4997c5590feec649a2f` |
| `$SCRATCH/67-10-packet.py` (Task 1) | `ed01cf58c5832a33a87e769c7822107f876b9598d386410b7b2c409994115673` |
| `$SCRATCH/67-10-check.py` (Task 1) | `430bda8314f2884f89f4e7d1947e81668747188f63ee6fb7052da51bd87799ee` |
| 67-WOUT-EDITS.json (HEAD) | `94fffa161cf6f230dff46bf82bdd0ab62be7f6888cb8c2f4f9c9848d6eab7e43` |
| 67-WOUT-PACKET.md (HEAD) | `22c26b81a7cd781a2c876f3c416a4e442505a99e610482d85817150c9a156ea2` |
| 67-WOUT-RULINGS.md (HEAD) | `a415ba7b887e8997b6eed939c1d06cfd21045e3042ef587b67c41d9d49cd5725` |

The Task 1 outputs still read `PREREG2_VALUES_SAME` (67-10-check.txt last line) and
`RULINGS_REHEARSAL_OK` (67-10-rehearse.txt last line). In that rehearsal every all-Accept, Keep old,
Stop and unruled form gave the expected result.

`$SCRATCH/67-10-parse.py` text:

```python
"""67-10 Task 3 parse (T-67-10-03). Usage: ./.venv/Scripts/python.exe -B 67-10-parse.py > 67-10-parse.txt

Execs the harness in memory (tests/ and the repo root on sys.path, plus src/) and runs its record
parse, `admitted_ids_67` / `halt_reasons_67`, over the committed 67-WOUT-RULINGS.md read from HEAD
bytes. Prints the admitted ids, the halt reasons (one `HALT <reason>` line each), `ALL_ADMITTED`
when every packet id is admitted and there is no halt, and `RECORD_MATCHES_PACKET` when every record
section's heading, question text and option lines equal the packet's byte for byte, in packet
order. Nothing is written.
"""
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH67_REL = ".planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs"
PACKET_REL = f"{PH67_REL}/67-WOUT-PACKET.md"
RECORD_REL = f"{PH67_REL}/67-WOUT-RULINGS.md"


def head_bytes(rel):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"],
                          capture_output=True, check=True).stdout


def load_harness():
    os.chdir(ROOT)
    sys.path[:0] = [str(ROOT / "tests"), str(ROOT), str(ROOT / "src")]
    spec = importlib.util.spec_from_file_location(
        "regen67_harness", ROOT / "tests/test_ems_v2_output_regen.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def split_sections(text):
    lines = text.split("\n")
    out = []
    for i, line in enumerate(lines):
        match = re.match(r"^## (X[0-9]{2}) -- (\S+)$", line)
        if not match:
            continue
        body = []
        for x in lines[i + 1:]:
            if x.startswith("## "):
                break
            body.append(x)
        out.append((match.group(1), line, body))
    return out


def packet_sections(raw):
    sections = []
    for qid, heading, body in split_sections(raw.decode("utf-8")):
        begin = body.index(f"<!-- QUESTION {qid} BEGIN -->")
        end = body.index(f"<!-- QUESTION {qid} END -->")
        assert end == begin + 2, qid
        options = [x for x in body if x.startswith("- `") and "` -- \"" in x]
        sections.append(dict(qid=qid, heading=heading, question=body[begin + 1], options=options))
    return sections


def record_sections(raw):
    sections = []
    prefix = "**Question as asked (verbatim):** \""
    for qid, heading, body in split_sections(raw.decode("utf-8")):
        qlines = [x for x in body if x.startswith(prefix)]
        question = qlines[0][len(prefix):] if len(qlines) == 1 else None
        if question is not None:
            question = question[:-1] if question.endswith("\"") else None
        start = body.index("**Options offered, in order:**")
        options = []
        for x in body[start + 1:]:
            if x.startswith("**"):
                break
            if x.startswith("- `"):
                options.append(x)
        sections.append(dict(qid=qid, heading=heading, question=question, options=options))
    return sections


def main():
    harness = load_harness()
    packet_raw = head_bytes(PACKET_REL)
    record_raw = head_bytes(RECORD_REL)
    record_text = record_raw.decode("utf-8")
    packet = packet_sections(packet_raw)
    record = record_sections(record_raw)
    packet_ids = [s["qid"] for s in packet]
    print(f"PACKET sections {len(packet)}: {' '.join(packet_ids)}")
    print(f"RECORD sections {len(record)}: {' '.join(s['qid'] for s in record)}")

    admitted = harness.admitted_ids_67(record_text)
    halts = harness.halt_reasons_67(record_text)
    print(f"ADMITTED {len(admitted)}: {' '.join(sorted(admitted))}")
    print(f"HALT_REASONS {len(halts)}: {halts!r}")
    for reason in halts:
        print(f"HALT {reason}")
    if admitted == set(packet_ids) and not halts:
        print("ALL_ADMITTED")
    else:
        print(f"NOT_ALL_ADMITTED missing {sorted(set(packet_ids) - admitted)}")

    problems = []
    if [s["qid"] for s in record] != packet_ids:
        problems.append("record ids/order differ from the packet's")
    for p, r in zip(packet, record):
        if p["heading"].encode("utf-8") != r["heading"].encode("utf-8"):
            problems.append(f"{p['qid']}: heading differs")
        if r["question"] is None or p["question"].encode("utf-8") != r["question"].encode("utf-8"):
            problems.append(f"{p['qid']}: question text differs")
        if len(p["options"]) != 3 or [o.encode("utf-8") for o in p["options"]] != [
            o.encode("utf-8") for o in r["options"]
        ]:
            problems.append(f"{p['qid']}: options differ")
        print(f"SECTION {p['qid']}: question {'=' if r['question'] == p['question'] else '!='} "
              f"options {len(r['options'])}/{len(p['options'])} "
              f"{'=' if r['options'] == p['options'] else '!='}")
    for problem in problems:
        print("MISMATCH " + problem)
    print("RECORD_MATCHES_PACKET" if not problems else "RECORD_DIFFERS_FROM_PACKET")
    return 0 if (not problems and not halts and admitted == set(packet_ids)) else 1


if __name__ == "__main__":
    sys.exit(main())
```

## Delta checks (measured at HEAD `3bdd6d51e9`, before this SUMMARY was written)

| Check | Result |
|-------|--------|
| `$SCRATCH/67-10-porc-before.txt` still 268 lines; `67-10-refs-before.txt` still `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | yes, both |
| `git status --porcelain` vs `67-10-porc-before.txt` | `PORC_SAME` |
| `git rev-parse refs/remotes/origin/main` vs `67-10-refs-before.txt` | `REFS_SAME` |
| CHECK66 `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` | `PLANS 34`, `PROBLEMS 0` |
| `git diff --name-only PLANS_COMMIT HEAD -- . ':!.planning'` outside the Phase 67 seam filter | `0` |
| `git diff --name-only HEAD -- src tests schemas docs` | only `tests/demo3_run_request_draft.py` (pre-existing, X67-02) |
| `ps -W \| grep -i venv \| grep -ic "pytho[n]"` | `0` |
| pytest runs in Task 3 | none |

The post-commit re-checks (HEAD lists only this SUMMARY; PORC_SAME; REFS_SAME; CHECK66) are in the
executor's report to the orchestrator. They cannot be written into the file they audit.

## Deviations from Plan

1. **[X67-02, disclosed] Pre-existing modified path.** `git diff --name-only HEAD -- src tests
   schemas docs` prints ` M tests/demo3_run_request_draft.py`. That file was modified before Phase 67
   and is untouched here. Its porcelain line is unchanged (PORC_SAME). It passes under X67-02.
2. **[X67-12, disclosed] Task 1 acceptance count.** Task 1's acceptance item says the count of
   `tree stays red` lines must equal the number of question sections. It reads 26 against 13
   sections. The plan's mandated question wording contains "the tree stays red", and so does every
   Keep old option, so each section carries the phrase twice. The developer ruled X67-12 "Stands:
   per-option count 13 (Recommended)". The item is read as one Keep old option per section carrying
   both `tree stays red` and `gap plan` (13 = 13). C67-E stands and the packet is not changed.
3. **Task 3 script reads HEAD blobs.** `67-10-parse.py` reads the packet and the record with `git
   show HEAD:<path>`, not from the working tree, so the parse is of the committed record. The
   working-tree copies equal HEAD (PORC_SAME shows neither as modified), so this changes no result.
4. **Task split.** Task 1 was done by an earlier executor as C67-E. Task 2 was run by the
   orchestrator. This executor ran Task 3 only and wrote only this SUMMARY. STATE.md, ROADMAP.md and
   REQUIREMENTS.md are not touched and no gsd-sdk helper was called (dispatch rule). DOUT-01 is not
   marked complete here: the outputs are written by 67-11.

## Known Stubs

None.

## Next

67-11 applies the 13 admitted ids with `--apply67`. No STOP rule of the plan's § Dispatch list fired
in Task 3.

## Self-Check: PASSED

- FOUND: 67-WOUT-EDITS.json, 67-WOUT-PACKET.md, 67-WOUT-RULINGS.md at HEAD.
- FOUND commits: 31b95fe8cb, 1a9d415527, 60875ea618, 39715f21ae, 97d6b90fc7, 3bdd6d51e9, 5eeb4bdc97, 17984620d3.
