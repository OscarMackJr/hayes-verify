---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 04
subsystem: run-service profile re-pin (EMS 2.0.3)
tags: [DPIN-02, checkpoint-2-packet, profile-digest, agent-prepared]
requires: [67-03 (C67-R1 d3d1d04f9a, "New profile file (Recommended)"), 67-03-recordform.py]
provides: [67-CP2-PACKET.md (C67-P2 6dcb5f39407e0e774b6ef37df6d88e23573c92e4), 2.0.3 profile candidate bytes and digest]
affects: [67-05 (asks CP2 from this packet), 67-06 (writes the profile from the EXACT block)]
tech-stack:
  added: []
  patterns: [derived-not-hand-written candidate, exact-bytes-in-packet, re-extract-and-compare]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP2-PACKET.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-04-SUMMARY.md
  modified: []
decisions:
  - "None ruled here. The candidate follows R67-05 (Copy DEMO-1A block) and C67-R1 (new file); CP2 is not asked or recorded by this plan."
metrics:
  completed: 2026-11-29
  tasks: 2
  files: 2
requirements: [DPIN-02]
---

# Phase 67 Plan 04: 2.0.3 profile candidate and checkpoint 2 packet Summary

The 2.0.3 profile candidate is the DEMO-1A profile with only `ems_pin.ems_commit` changed
(`62a8955dc28d9458cd1167fad314926e057c31fc` -> `1544dc19ba235d732c832d1651895550ed5a265d`), 8107 bytes, raw sha256 =
canonical `document_sha256` = `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`. Its exact bytes,
the one-line diff and the agent-prepared CP2 question are in 67-CP2-PACKET.md, committed alone as C67-P2. Nothing
outside `.planning/` was written, `APPROVED_PROFILE_DIGEST` did not move, and CP2 was neither asked nor recorded.

**Rule citation.** Dispatch rule `.planning/v6.6-DISPATCH-RULE.md` (sha256 `2b91fb94...4330`, matched at setup);
67 § Common (67-01-PLAN.md). PLAN file sha256 `c808390f...0d88` (matched). P0 `bed63b0bfd`, PLANS_COMMIT
`89b2ffca2d` (ancestry `grep -cx` 1), PLAN_BASE = HEAD at dispatch `b28ba9112033d597c56f75dbc642b4369df871a6`.
Developer rulings in force: R67-05 "Copy DEMO-1A block (Recommended)"; C67-R1; X67-02.

## Commits

| Task | Commit | Name-status |
|------|--------|-------------|
| 1 | none (measurement only; the plan writes no file in Task 1) | -- |
| 2 (packet, C67-P2) | `6dcb5f39407e0e774b6ef37df6d88e23573c92e4` | `A	.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP2-PACKET.md` |
| 2 (summary) | this commit | `A	.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-04-SUMMARY.md` |

## Task 1 -- CP1 assumption and the two builds

- `grep -cx '\*\*Selected (verbatim):\*\* "New profile file (Recommended)"' "$PH67/67-CHECKPOINT-1-FILE-CHOICE.md"` -> `1`.
- Two builds into `$SCRATCH/67-04-profile-a.json` and `-b.json`: `cmp` -> `BUILDS_SAME`; the two build outputs are
  also byte-identical.
- `PORC_SAME` after both builds; `../ems` count in `67-04-build.py` `0`.

Build output (`$SCRATCH/67-04-build-a.txt`, exit 0):

````text
MODULE C:\temp\standars\hayes-verify\src\hayes_verify\demo1a_contracts.py
DEMO1A_LENGTH 8107
DEMO1A_RAW 347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74
DEMO1A_CR 0
LENGTH 8107
RAW 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c
CANONICAL 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c
CR 0
APPROVAL_SAME True
OTHERS_SAME True
DIFF_LINES -1 +1
DIFF_BEGIN
--- docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json
+++ docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json
@@ -241,7 +241,7 @@
     }
   ],
   "ems_pin": {
-    "ems_commit": "62a8955dc28d9458cd1167fad314926e057c31fc"
+    "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d"
   },
   "evidence_source_classes": [
     "EMS_APPLICATION_EVIDENCE",
DIFF_END
SCHEMA_ERRORS 0
NEGATIVE_CONTROL_ERRORS 2
SEMANTIC_PROBLEMS 0
BUILD_OK
````

## Task 2 -- packet, record-form rehearsal

`67-04-packet.py` output (exit 0): the EXACT block re-extracted from the packet text has sha256 equal to the candidate's
before the packet was written (T-67-04-03), and the 67-03 checker re-extracted from 67-03-SUMMARY.md has sha256
`a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5` (equal to the recorded one; also `cmp`-equal to
`$SCRATCH/67-03-recordform.py`).

````text
EXACT_BLOCK_SHA 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c
RECORDFORM_SHA a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5
PACKET_BYTES 14039
PACKET_SHA e9407320cd910a32614228ea5f8ad91a488b86b5cfe28a9dc75fd54e3659f5a7
PACKET_OK
````

Packet checks: `#### EXACT profile` `grep -cx` `1`; the digest-shown line with the measured digest `1`;
`Reject the digest` `3`; CR count `0`.

Rehearsal (`$SCRATCH/67-04-recordform.py rehearse "$PH67/67-CP2-PACKET.md" 2 7f1d625f...aa9c`, exit 0):

````text
CASE a unruled skeleton: problems=1 expected=1 OK [P5 the selection is 'Not ruled.' or the section holds 'Not ruled.']
CASE b answered with first offered label: problems=0 expected=0 OK [none]
CASE c answered with second offered label: problems=0 expected=0 OK [none]
CASE d answered with a label not offered: problems=1 expected=1 OK [P4 the selection is not exactly one of the offered labels]
CASE e two CP sections: problems=1 expected=1 OK [P1 the record does not hold exactly one line starting '## CP2 -- ' (found 2)]
CASE f source lacks AskUserQuestion: problems=1 expected=1 OK [P6 the source paragraph does not contain 'AskUserQuestion']
CASE g digest shown differs by one hex character: problems=1 expected=1 OK [P7 the digest shown does not equal the packet's measured digest]
RECORDFORM_REHEARSAL_OK
````

Additional scratch-only exercise (`$SCRATCH/67-04-extra.txt`): the packet's skeleton de-indented by
`67-04-skeleton.py`, then `check` against the packet with the digest. Unruled gives `P5` only; filled with either
offered label gives `RECORD_OK`. These are rehearsal inputs in SCRATCH, not records.

````text
SKELETONS_WRITTEN
== unruled
P5 the selection is 'Not ruled.' or the section holds 'Not ruled.'
ROUTE Not ruled.
RECORD_PROBLEMS 1
exit=1
== approve
ROUTE Approve the digest (Recommended)
RECORD_OK
exit=0
== reject
ROUTE Reject the digest
RECORD_OK
exit=0
````

## Delta checks

| Check | Reading |
|-------|---------|
| ancestry `git rev-list HEAD \| grep -cx 89b2ffca2d...` | 1 |
| paths outside `.planning` changed since PLANS_COMMIT | 0 |
| CHECK66 | `PLANS 34` / `PROBLEMS 0` |
| full porcelain vs `67-04-porc-before.txt` (268 lines), after the packet commit | `PORC_SAME` |
| `refs/remotes/origin/main` vs `67-04-refs-before.txt` (`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`) | `REFS_SAME` |
| `git diff --name-only HEAD -- src tests schemas docs` | `tests/demo3_run_request_draft.py` only (X67-02, below) |
| `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` sha256 | `347364b8...9d74` (unchanged) |
| `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` | does not exist (D67-03) |
| NO_EMS_TOKEN scan of `67-04-build.py`, `67-04-packet.py`, `67-04-skeleton.py` | 0, 0, 0 |

## Scripts

| Script | sha256 |
|--------|--------|
| `$SCRATCH/67-04-build.py` | `778f78058651a937dd02e3e15afaf03caccfeecec0f4018a4b2b24891410b083` |
| `$SCRATCH/67-04-packet.py` | `9255db2ac6ee6deaf7a51c66e13cab9dcdad782c9a62755674a1967adc431f8d` |
| `$SCRATCH/67-04-skeleton.py` | `f6ba7f2b14be5a5637e247de46fdbc38108c9375366e5719a7fb5574cda0d637` |
| `$SCRATCH/67-04-recordform.py` (extracted 67-03 checker) | `a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5` |

Each script below is fenced with four backticks because `67-04-packet.py` contains a triple-backtick literal.

#### 67-04-build.py

````python
"""67-04 Task 1: build the 2.0.3 profile candidate (R67-05) into a SCRATCH path.

Reads the DEMO-1A profile, deep-copies it, changes only ems_pin.ems_commit, serializes with
aa4_run_record_sink.serialize_record + UTF-8, writes the bytes to argv[1] (refused if inside the
repository), and prints LENGTH, RAW, CANONICAL, APPROVAL_SAME, DIFF_LINES, the diff,
SCHEMA_ERRORS, NEGATIVE_CONTROL_ERRORS, and BUILD_OK last only when every condition holds.
Writes nothing in the repository.
"""
from __future__ import annotations

import copy
import difflib
import hashlib
import json
import pathlib
import sys

REPO = pathlib.Path(r"C:\temp\standars\hayes-verify").resolve()
sys.path.insert(0, str(REPO / "src"))

from jsonschema import Draft202012Validator  # noqa: E402

from hayes_verify import aa4_run_record_sink, demo1a_contracts  # noqa: E402

OLD_COMMIT = "62a8955dc28d9458cd1167fad314926e057c31fc"
NEW_COMMIT = "1544dc19ba235d732c832d1651895550ed5a265d"
DEMO1A_DIGEST = "347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74"
PROFILE = REPO / "docs" / "demo1a" / "DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
SCHEMA_NAME = "demo1a_supported_control_profile.schema.json"


def main() -> int:
    out = pathlib.Path(sys.argv[1]).resolve()
    if out == REPO or REPO in out.parents:
        print(f"REFUSED: output path is inside the repository: {out}")
        return 2

    loaded = demo1a_contracts.__file__
    if REPO not in pathlib.Path(loaded).resolve().parents:
        print(f"REFUSED: hayes_verify resolved outside this repository: {loaded}")
        return 2
    print(f"MODULE {pathlib.Path(loaded).resolve()}")

    old_bytes = PROFILE.read_bytes()
    old_doc = json.loads(old_bytes.decode("utf-8"))
    print(f"DEMO1A_LENGTH {len(old_bytes)}")
    print(f"DEMO1A_RAW {hashlib.sha256(old_bytes).hexdigest()}")
    print(f"DEMO1A_CR {old_bytes.count(b'\r')}")
    assert old_doc["ems_pin"] == {"ems_commit": OLD_COMMIT}, old_doc["ems_pin"]

    cand = copy.deepcopy(old_doc)
    cand["ems_pin"]["ems_commit"] = NEW_COMMIT
    cand_bytes = aa4_run_record_sink.serialize_record(cand).encode("utf-8")
    out.write_bytes(cand_bytes)

    raw = hashlib.sha256(cand_bytes).hexdigest()
    reparsed = json.loads(cand_bytes.decode("utf-8"))
    canonical = demo1a_contracts.document_sha256(reparsed)

    approval_eq = reparsed["approval"] == old_doc["approval"]
    approval_bytes_eq = aa4_run_record_sink.serialize_record(
        reparsed["approval"]
    ) == aa4_run_record_sink.serialize_record(old_doc["approval"])
    approval_same = approval_eq and approval_bytes_eq

    # Every key other than ems_pin is equal by value, and ems_pin differs only in ems_commit.
    others_same = all(
        reparsed[k] == old_doc[k] for k in set(old_doc) | set(reparsed) if k != "ems_pin"
    ) and set(old_doc) == set(reparsed) and reparsed["ems_pin"] == {"ems_commit": NEW_COMMIT}

    diff = list(
        difflib.unified_diff(
            old_bytes.decode("utf-8").splitlines(keepends=True),
            cand_bytes.decode("utf-8").splitlines(keepends=True),
            fromfile="docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json",
            tofile="docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json",
            n=3,
        )
    )
    minus = sum(1 for d in diff if d.startswith("-") and not d.startswith("---"))
    plus = sum(1 for d in diff if d.startswith("+") and not d.startswith("+++"))

    schema = demo1a_contracts.load_schema(SCHEMA_NAME)
    registry = demo1a_contracts.build_registry()
    validator = Draft202012Validator(schema, registry=registry)
    errors = sorted(f"{e.json_path}: {e.message}" for e in validator.iter_errors(reparsed))
    # Negative control: the same validator rejects a non-commit ems_commit (proves $ref resolves).
    bad = copy.deepcopy(reparsed)
    bad["ems_pin"]["ems_commit"] = "not-a-commit"
    neg_errors = list(validator.iter_errors(bad))
    semantic = demo1a_contracts.profile_semantic_problems(reparsed)

    print(f"LENGTH {len(cand_bytes)}")
    print(f"RAW {raw}")
    print(f"CANONICAL {canonical}")
    print(f"CR {cand_bytes.count(b'\r')}")
    print(f"APPROVAL_SAME {approval_same}")
    print(f"OTHERS_SAME {others_same}")
    print(f"DIFF_LINES -{minus} +{plus}")
    print("DIFF_BEGIN")
    sys.stdout.write("".join(diff))
    print("DIFF_END")
    print(f"SCHEMA_ERRORS {len(errors)}")
    for e in errors:
        print(f"  {e}")
    print(f"NEGATIVE_CONTROL_ERRORS {len(neg_errors)}")
    print(f"SEMANTIC_PROBLEMS {len(semantic)}")

    ok = (
        raw == canonical
        and raw != DEMO1A_DIGEST
        and approval_same
        and others_same
        and (minus, plus) == (1, 1)
        and not errors
        and len(neg_errors) > 0
        and not semantic
        and cand_bytes.count(b"\r") == 0
    )
    print("BUILD_OK" if ok else "BUILD_FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
````

#### 67-04-packet.py

````python
"""67-04 Task 2: write 67-CP2-PACKET.md from measured values; re-create the record-form checker.

argv: <candidate profile path (SCRATCH)> <build output path (SCRATCH)> <recordform output path (SCRATCH)>
Copies the candidate bytes into the packet's `#### EXACT profile` block (never retyped), copies the
CP2 question and option descriptions from 67-04-PLAN.md § The CP2 question (placeholders filled from
the build output), copies the diff from the build output, re-extracts the EXACT block and compares
sha256 with the candidate's before writing, and extracts the 67-03 checker from 67-03-SUMMARY.md
(sha256 must equal the recorded one). The only repository write is the packet path.
"""
from __future__ import annotations

import hashlib
import pathlib
import re
import sys

REPO = pathlib.Path(r"C:\temp\standars\hayes-verify").resolve()
PH67 = REPO / ".planning" / "phases" / "67-full-2-0-3-re-pin-request-profile-ruled-outputs"
PACKET = PH67 / "67-CP2-PACKET.md"
PLAN = PH67 / "67-04-PLAN.md"
SUMMARY03 = PH67 / "67-03-SUMMARY.md"
RECORDFORM_SHA = "a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5"
FENCE = "```"


def outside_repo(p: pathlib.Path) -> pathlib.Path:
    r = p.resolve()
    if r == REPO or REPO in r.parents:
        raise SystemExit(f"REFUSED: scratch path is inside the repository: {r}")
    return r


def extract_recordform(out: pathlib.Path) -> None:
    lines = SUMMARY03.read_bytes().decode("utf-8").split("\n")
    i = lines.index("#### 67-03-recordform.py")
    j = next(k for k in range(i + 1, len(lines)) if lines[k] == FENCE + "python")
    e = next(k for k in range(j + 1, len(lines)) if lines[k] == FENCE)
    body = ("\n".join(lines[j + 1:e]) + "\n").encode("utf-8")
    sha = hashlib.sha256(body).hexdigest()
    print(f"RECORDFORM_SHA {sha}")
    if sha != RECORDFORM_SHA:
        raise SystemExit("RECORDFORM_SHA_MISMATCH")
    out.write_bytes(body)


def plan_cp2_section() -> str:
    text = PLAN.read_bytes().decode("utf-8")
    start = text.index("## The CP2 question")
    end = text.index("</context>", start)
    return " ".join(text[start:end].split("\n"))


def main() -> int:
    cand_path, build_path, rf_path = (outside_repo(pathlib.Path(a)) for a in sys.argv[1:4])
    cand = cand_path.read_bytes()
    build = build_path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    blines = build.split("\n")
    if blines[-2:] != ["BUILD_OK", ""]:
        raise SystemExit("BUILD_NOT_OK")
    length = int(next(x for x in blines if x.startswith("LENGTH ")).split()[1])
    raw = next(x for x in blines if x.startswith("RAW ")).split()[1]
    canonical = next(x for x in blines if x.startswith("CANONICAL ")).split()[1]
    assert length == len(cand), (length, len(cand))
    assert raw == canonical == hashlib.sha256(cand).hexdigest()
    diff = "\n".join(blines[blines.index("DIFF_BEGIN") + 1:blines.index("DIFF_END")]) + "\n"

    sec = plan_cp2_section()
    question = re.search(r'Question: "(.*?)" Options, in order:', sec).group(1)
    approve = re.search(r'`Approve the digest \(Recommended\)` -- "(.*?)";', sec).group(1)
    reject = re.search(r'`Reject the digest` -- "(.*?)" `<LENGTH>`', sec).group(1)

    def fill(s: str) -> str:
        return s.replace("<LENGTH>", str(length)).replace("<DIGEST>", raw)

    question, approve, reject = fill(question), fill(approve), fill(reject)
    for s in (question, approve, reject):
        assert "<LENGTH>" not in s and "<DIGEST>" not in s and "  " not in s, s

    q_line = f'**Question (verbatim):** "{question}"'
    o_line = "**Options offered, in order:** `Approve the digest (Recommended)`; `Reject the digest`."
    d_line = f"**Digest shown:** `{raw}`"
    rel_packet = PACKET.relative_to(REPO).as_posix()

    skeleton = [
        "# Phase 67 -- checkpoint 2 record (profile digest approval)",
        "",
        "**Source.** The developer's selection in the orchestrator's own AskUserQuestion during "
        "/gsd-execute-phase 67 (plan 67-05, Task 1), <date>. Packet: " + rel_packet
        + " at commit <C67-P2 hash>. Options are agent-prepared; (Recommended) marks the orchestrator's "
        "recommendation.",
        "",
        "## CP2 -- profile digest approval",
        "",
        q_line,
        "",
        o_line,
        "",
        d_line,
        "",
        "**Selected (verbatim):** Not ruled.",
        "",
        "**Free-text notes (verbatim):** Not ruled.",
    ]

    out: list[str] = [
        "# Phase 67 -- checkpoint 2 packet (agent-prepared, not a ruling)",
        "",
        "**Status.** This packet is agent-prepared by the 67-04 executor, Task 2. It is not a ruling and records no",
        "selection. Checkpoint 2 (D67-01: approval of the 2.0.3 profile digest, shown with the diff) is a blocking",
        "`checkpoint:human-verify`, run by the orchestrator in its own AskUserQuestion at 67-05 Task 1, never",
        "auto-approved, and satisfied by no agent text (CLAUDE.md § Human checkpoints). \"(Recommended)\" marks the",
        "orchestrator's recommendation, not a ruling. In force: C67-R1 `d3d1d04f9a` selected \"New profile file",
        "(Recommended)\" (R67-02); R67-05 \"Copy DEMO-1A block (Recommended)\" (67-PLAN-RULINGS.md); D67-01 and D67-03",
        "(67-CONTEXT.md). The question, the options in order and each description below are copied from 67-04-PLAN.md",
        "§ The CP2 question, with `<LENGTH>` and `<DIGEST>` replaced by the measured values. No file outside",
        "`.planning/` has been written and APPROVED_PROFILE_DIGEST has not moved.",
        "",
        "## CP2 -- profile digest approval",
        "",
        "**Header:** `CP2 digest`",
        "",
        q_line,
        "",
        o_line,
        "",
        "**Option descriptions, in order:**",
        "",
        f'1. `Approve the digest (Recommended)` -- "{approve}"',
        f'2. `Reject the digest` -- "{reject}"',
        "",
        d_line,
        "",
        f"**Length shown:** {length} bytes (raw sha256 = canonical `document_sha256`; no CR; ends in one LF).",
        "",
        "## Diff",
        "",
        "Unified diff (difflib, 3 lines of context) of the DEMO-1A profile bytes against the candidate bytes below:",
        "one removed and one added content line, `ems_pin.ems_commit` only. The candidate's `approval` block equals",
        "the DEMO-1A block by value and by serialized bytes; every other key is equal by value; it validates against",
        "`schemas/demo1a_supported_control_profile.schema.json` with 0 errors (registry-bound Draft 2020-12; the same",
        "validator rejects a non-commit `ems_commit`, 2 errors) and has 0 semantic problems. Two builds were",
        "byte-identical.",
        "",
        FENCE + "diff",
        diff.rstrip("\n"),
        FENCE,
        "",
        "## Candidate profile",
        "",
        "The block below is the candidate's exact bytes: its text plus one LF equals the file 67-06 writes to",
        "`docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` if, and only if, CP2 approves the digest above.",
        "It was copied from the build output, never retyped. `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`",
        "stays byte-unchanged (8107 bytes, `347364b8...`).",
        "",
        "#### EXACT profile",
        "",
        FENCE + "json",
    ]
    head = "\n".join(out) + "\n"
    exact = cand.decode("utf-8")  # ends in exactly one LF
    assert exact.endswith("\n") and not exact.endswith("\n\n") and FENCE not in exact
    tail = [
        FENCE,
        "",
        "## Record skeleton (unruled; for the orchestrator to fill)",
        "",
        "The orchestrator alone writes `67-CHECKPOINT-2-DIGEST.md` (UTF-8, LF) in the 67-03-PLAN.md § Record form.",
        "The skeleton below is indented by four spaces so that this packet holds exactly one CP2 section and one",
        "digest-shown line; remove the four-space indent from every line when writing the record. The question,",
        "options and digest-shown lines must stay byte-for-byte equal to the packet's lines above. Fill `<date>`,",
        "`<C67-P2 hash>`, the selected label (in double quotes, exactly as offered) and the free-text notes",
        "(verbatim, or `none`).",
        "",
        FENCE + "text",
        *["    " + s if s else "" for s in skeleton],
        FENCE,
        "",
    ]
    text = head + exact + "\n".join(tail)
    data = text.encode("utf-8")
    assert b"\r" not in data

    # Re-extract the EXACT block and compare with the candidate before writing (T-67-04-03).
    lines = text.split("\n")
    k = lines.index("#### EXACT profile")
    s = next(i for i in range(k + 1, len(lines)) if lines[i] == FENCE + "json")
    e = next(i for i in range(s + 1, len(lines)) if lines[i] == FENCE)
    block = "\n".join(lines[s + 1:e])
    reextracted = (block + "\n").encode("utf-8")
    rsha = hashlib.sha256(reextracted).hexdigest()
    print(f"EXACT_BLOCK_SHA {rsha}")
    if reextracted != cand or rsha != raw:
        raise SystemExit("EXACT_BLOCK_MISMATCH")
    assert sum(1 for x in lines if x == "#### EXACT profile") == 1
    assert sum(1 for x in lines if x == d_line) == 1
    assert sum(1 for x in lines if x.startswith("## CP2 -- ")) == 1

    extract_recordform(rf_path)
    PACKET.write_bytes(data)
    print(f"PACKET_BYTES {len(data)}")
    print(f"PACKET_SHA {hashlib.sha256(data).hexdigest()}")
    print("PACKET_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
````

#### 67-04-skeleton.py

````python
"""67-04: de-indent the packet's CP2 skeleton into SCRATCH files (unruled, approve-filled, reject-filled).

argv: <packet> <out-dir (SCRATCH)>. Writes only under out-dir; these are rehearsal inputs, not records.
"""
from __future__ import annotations

import pathlib
import sys

REPO = pathlib.Path(r"C:\temp\standars\hayes-verify").resolve()
packet = pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8")
out = pathlib.Path(sys.argv[2]).resolve()
if out == REPO or REPO in out.parents:
    raise SystemExit("REFUSED: inside repository")
lines = packet.split("\n")
k = lines.index("## Record skeleton (unruled; for the orchestrator to fill)")
s = next(i for i in range(k, len(lines)) if lines[i] == "```text")
e = next(i for i in range(s + 1, len(lines)) if lines[i] == "```")
sk = "\n".join(x[4:] if x.startswith("    ") else x for x in lines[s + 1:e]) + "\n"
(out / "67-04-skel-unruled.md").write_bytes(sk.encode("utf-8"))
for name, label in (("approve", "Approve the digest (Recommended)"), ("reject", "Reject the digest")):
    t = sk.replace("**Selected (verbatim):** Not ruled.", f'**Selected (verbatim):** "{label}"')
    t = t.replace("**Free-text notes (verbatim):** Not ruled.", "**Free-text notes (verbatim):** none")
    (out / f"67-04-skel-{name}.md").write_bytes(t.encode("utf-8"))
print("SKELETONS_WRITTEN")
````

## Deviations from Plan

**1. [Disclosed, X67-02] pre-existing modified path in the end-of-plan diff check.**
`git diff --name-only HEAD -- src tests schemas docs` prints `tests/demo3_run_request_draft.py`. That file was modified
in the worktree before Phase 67 started, and 67-04 never touched it. Under X67-02 ("Exempt this path, all plans
(Recommended)") the check passes because that path is its only output and its porcelain line is unchanged (PORC_SAME).

**2. [Additive checks in the build script] the BUILD_OK conditions are stricter than the plan lists.**
`67-04-build.py` also requires: every key other than `ems_pin` equal by value (`OTHERS_SAME True`); a negative
control showing the registry-bound validator rejects a non-commit `ems_commit` (2 errors), so `SCHEMA_ERRORS 0`
cannot be vacuous (the `$ref` vacuity trap in demo1a_contracts.py's docstring); `profile_semantic_problems` empty; no
CR; and `hayes_verify` resolved inside this repository (T-1-28). The schema is validated with `Draft202012Validator`
and `demo1a_contracts.build_registry()`, because the profile schema `$ref`s `demo1a_contract_defs.schema.json`. All
held. Plan-listed conditions are unchanged.

**3. [Additive rehearsal] the de-indented skeleton was also checked** (unruled / approve / reject) in SCRATCH. The plan
did not ask for this. It writes nothing in the repository.

No other deviations. No pytest ran. The byte-pinned `demo1a_profile_approval_gate` was not run on the candidate. No
file outside `.planning/` was written, and no constant moved. No state, roadmap, requirements or phase helper was
called. STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched; the orchestrator updates them by hand.

## Known Stubs

None. The packet's `Not ruled.` lines are the intended unruled skeleton (67-03-PLAN.md § Record form), not a stub.

## Threat register coverage

T-67-04-01 and -02: `BUILD_OK` printed with `DIFF_LINES -1 +1`, `APPROVAL_SAME True` and RAW == CANONICAL.
T-67-04-03: `EXACT_BLOCK_SHA` equals the candidate's sha256, checked before the packet was written.
T-67-04-04: CHECK66 `PROBLEMS 0`, and 0 paths changed outside `.planning`.
T-67-04-05: no pytest ran; `67-04-build.py` imports only `jsonschema`, `aa4_run_record_sink` and `demo1a_contracts`
(plus the standard library).
T-67-04-06: rehearsal case g (digest off by one hex character) gives P7; `RECORDFORM_REHEARSAL_OK`.

## Self-Check: PASSED

- 67-CP2-PACKET.md is present at C67-P2 `6dcb5f39407e0e774b6ef37df6d88e23573c92e4` (`git show --name-status` shows a single `A` line).
- `$SCRATCH/67-04-profile-a.json` / `-b.json`, `67-04-build-a.txt`, `67-04-rehearse.txt` and `67-04-recordform.py`
  are present. The fenced blocks above were assembled from those files by script, not retyped.
