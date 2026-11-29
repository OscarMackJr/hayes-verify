---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 03
subsystem: planning-governance
tags: [checkpoint, DPIN-02, D67-01, R67-02]
requires: [67-02]
provides: [67-CP1-PACKET.md, 67-CHECKPOINT-1-FILE-CHOICE.md (orchestrator), 67-03-recordform.py (embedded below)]
affects: [67-04, 67-05, 67-06]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CP1-PACKET.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-03-SUMMARY.md
  modified: []
decisions:
  - "Checkpoint 1 (D67-01) selected verbatim by the developer: \"New profile file (Recommended)\" (C67-R1 d3d1d04f9a); 67-04 may build docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json"
completed: 2026-11-29
---

# Phase 67 Plan 03: Checkpoint 1 -- profile file choice Summary

Checkpoint 1 of D67-01 is ruled and recorded verbatim. The developer selected "New profile file (Recommended)", the
record passes the rehearsed record-form check, and the route is `NEW_FILE`. This summary is agent-written; it rules
nothing and restates the selection only as the record holds it.

## Rule citation

- Dispatch rule `.planning/v6.6-DISPATCH-RULE.md`, sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330` (measured at setup).
- 67-03-PLAN.md sha256 `959568e1b1de8a2ce09197ff48dc01a75f64390bc9321909a43bc2206797f5fe` (measured at setup).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`; PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`; C67-PR `6546d86c1c46f58fdf3b492091d339025b97da0a`; PLAN_BASE `bddc628e33c8812e9460872b32129a8f336f4e95`.
- In force: R67-02 "Seam carries new-file branch (Recommended)"; D67-01 and D67-03 (confirmed in 67-CONTEXT.md § Checkpoint order and 67-PLAN-RULINGS.md); X67-02 (67-EXECUTE-RULINGS.md).

## Commits

| Id | Hash | Content | Author |
|----|------|---------|--------|
| C67-P1 | `fcea6c63c1a0a3e4b00905a68fef79669246de20` | `A .../67-CP1-PACKET.md` only | executor (Task 1) |
| C67-R1 | `d3d1d04f9a26791035933cd97188b5481006edef` | `A .../67-CHECKPOINT-1-FILE-CHOICE.md` only | orchestrator (Task 2) |
| summary | this commit | `A .../67-03-SUMMARY.md` only | executor (Task 3) |

`git show --name-status --format= d3d1d04f9a26791035933cd97188b5481006edef` printed exactly
`A	.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CHECKPOINT-1-FILE-CHOICE.md`, and that is the
only commit touching the record.

## Selection (quoted from the record)

**Selected (verbatim):** "New profile file (Recommended)"

**Free-text notes (verbatim):** none

Route: `NEW_FILE`. Under R67-02 and 67 § Common (checkpoint-1 assumption), 67-04 may proceed; each of 67-04..67-11
still runs its own `grep -cx` of this selection line first (T-67-03-03).

## Record-form checker

The checker lives at `$SCRATCH/67-03-recordform.py` (outside the repository). It is the enforcing check threat row
T-67-03-02 cites. Its problem strings are P1-P7 as fixed in the text below. Two reading choices, stated here so later
plans apply them knowingly: predicate 4 is judged only when the selection is not `Not ruled.` (that case is predicate
5's, so the unruled skeleton yields exactly one problem); the selection line must be exactly `"<label>"` with nothing
after it. For n=1, `check` routes fail-closed: `ROUTE NEW_FILE` only for the exact offered label
`"New profile file (Recommended)"`, anything else `ROUTE EDIT_EXISTING`. For n=2, predicate 7 requires the CLI digest to
be present in the packet text and the record's `**Digest shown:**` to equal it in backticks.

sha256 of `67-03-recordform.py`: `a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5`

#### 67-03-recordform.py

```python
"""67-03 record-form checker (Phase 67 checkpoint records, 67-03-PLAN.md § Record form).

CLI (fixed; 67-04 and 67-05 extract this file by sha256):
    rehearse <packet> <n> [digest]
    check <record> <packet> <n> [digest]
<n> is 1 or 2; [digest] (64 lowercase hex) is required when <n> is 2 and refused when <n> is 1.

Reads files only. Writes nothing. Exit: 0 ok, 1 problems / rehearsal failed, 2 usage or malformed packet.
"""
from __future__ import annotations

import re
import sys

Q_PREFIX = "**Question (verbatim):** "
O_PREFIX = "**Options offered, in order:** "
D_PREFIX = "**Digest shown:** "
S_PREFIX = "**Selected (verbatim):** "
N_PREFIX = "**Free-text notes (verbatim):** "
SOURCE_PREFIX = "**Source.**"
NOT_RULED = "Not ruled."
HEX64 = re.compile(r"[0-9a-f]{64}")

P1 = "P1 the record does not hold exactly one line starting '## CP{n} -- ' (found {count})"
P2 = "P2 the record's question line does not equal the packet's question line byte for byte"
P3 = "P3 the record's options line does not equal the packet's options line byte for byte"
P4 = "P4 the selection is not exactly one of the offered labels"
P5 = "P5 the selection is 'Not ruled.' or the section holds 'Not ruled.'"
P6 = "P6 the source paragraph does not contain 'AskUserQuestion'"
P7 = "P7 the digest shown does not equal the packet's measured digest"

NEW_FILE_LABEL = "New profile file (Recommended)"


class PacketError(Exception):
    pass


def _heading(n: int) -> str:
    return f"## CP{n} -- "


def _section_bounds(lines: list[str], n: int) -> tuple[int, int] | None:
    """First '## CP<n> -- ' line to the next column-0 '# ' or '## ' line (exclusive)."""
    head = _heading(n)
    start = None
    for i, line in enumerate(lines):
        if line.startswith(head):
            start = i
            break
    if start is None:
        return None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## ") or lines[j].startswith("# "):
            end = j
            break
    return start, end


def _lines_with(lines: list[str], prefix: str) -> list[str]:
    return [line for line in lines if line.startswith(prefix)]


def parse_labels(options_line: str) -> list[str] | None:
    if not options_line.startswith(O_PREFIX) or not options_line.endswith("."):
        return None
    body = options_line[len(O_PREFIX):-1]
    labels = []
    for part in body.split("; "):
        if len(part) < 3 or not (part.startswith("`") and part.endswith("`")) or "`" in part[1:-1]:
            return None
        labels.append(part[1:-1])
    return labels or None


def parse_packet(packet_text: str, n: int) -> dict:
    lines = packet_text.split("\n")
    head = _heading(n)
    heads = [line for line in lines if line.startswith(head)]
    if len(heads) != 1:
        raise PacketError(f"packet holds {len(heads)} lines starting '{head}', expected 1")
    start, end = _section_bounds(lines, n)
    section = lines[start:end]
    qs = _lines_with(section, Q_PREFIX)
    os_ = _lines_with(section, O_PREFIX)
    if len(qs) != 1:
        raise PacketError(f"packet CP{n} section holds {len(qs)} question lines, expected 1")
    if len(os_) != 1:
        raise PacketError(f"packet CP{n} section holds {len(os_)} options lines, expected 1")
    labels = parse_labels(os_[0])
    if labels is None:
        raise PacketError("packet options line is not backticked labels joined by '; ' with a final '.'")
    return {
        "heading": lines[start],
        "title": lines[start][len(head):],
        "question_line": qs[0],
        "options_line": os_[0],
        "labels": labels,
    }


def _selected_label(section: list[str]) -> tuple[str | None, str | None]:
    """(raw value, label) of the single selected line; (None, None) if not exactly one."""
    sel = _lines_with(section, S_PREFIX)
    if len(sel) != 1:
        return None, None
    raw = sel[0][len(S_PREFIX):]
    if len(raw) >= 2 and raw.startswith('"') and raw.endswith('"'):
        return raw, raw[1:-1]
    return raw, raw


def record_problems(record_text: str, packet_text: str, n: int, digest: str | None = None) -> list[str]:
    """The seven § Record form predicates. Empty list means well formed.

    Each predicate yields at most one problem string. Predicate 4 is judged only when the selection is not
    'Not ruled.' (that case is predicate 5's), so the unruled skeleton gives exactly one problem.
    Raises PacketError if the packet itself is malformed.
    """
    packet = parse_packet(packet_text, n)
    problems: list[str] = []
    lines = record_text.split("\n")
    head = _heading(n)

    # 1. exactly one '## CP<n> -- ' line
    count = sum(1 for line in lines if line.startswith(head))
    if count != 1:
        problems.append(P1.format(n=n, count=count))
    bounds = _section_bounds(lines, n)
    section = lines[bounds[0]:bounds[1]] if bounds else []

    # 2. question equals packet's byte for byte
    qs = _lines_with(section, Q_PREFIX)
    if len(qs) != 1 or qs[0] != packet["question_line"]:
        problems.append(P2)

    # 3. options line equals packet's byte for byte
    os_ = _lines_with(section, O_PREFIX)
    if len(os_) != 1 or os_[0] != packet["options_line"]:
        problems.append(P3)

    # 4 and 5. selection
    raw, label = _selected_label(section)
    section_has_not_ruled = any(NOT_RULED in line for line in section)
    if raw == NOT_RULED or section_has_not_ruled:
        problems.append(P5)
    if raw != NOT_RULED and (label is None or label not in packet["labels"] or raw != f'"{label}"'):
        problems.append(P4)

    # 6. source paragraph contains AskUserQuestion
    src_idx = None
    for i, line in enumerate(lines):
        if line.startswith(SOURCE_PREFIX):
            src_idx = i
            break
    paragraph = ""
    if src_idx is not None:
        para = []
        for line in lines[src_idx:]:
            if line.strip() == "":
                break
            para.append(line)
        paragraph = "\n".join(para)
    if "AskUserQuestion" not in paragraph:
        problems.append(P6)

    # 7. CP2 only: digest shown equals the packet's measured digest (given on the CLI, and present in the packet)
    if n == 2:
        ds = _lines_with(section, D_PREFIX)
        expected = f"`{digest}`" if digest else None
        if (
            digest is None
            or digest not in packet_text
            or len(ds) != 1
            or ds[0][len(D_PREFIX):] != expected
        ):
            problems.append(P7)
    return problems


def route_lines(record_text: str, packet_text: str, n: int) -> list[str]:
    packet = parse_packet(packet_text, n)
    lines = record_text.split("\n")
    bounds = _section_bounds(lines, n)
    section = lines[bounds[0]:bounds[1]] if bounds else []
    raw, label = _selected_label(section)
    out = [f"ROUTE {label if label is not None else '<none>'}"]
    if n == 1:
        # Fail closed: NEW_FILE only for the exact offered new-file label; anything else stops (R67-02).
        ok = label == NEW_FILE_LABEL and label in packet["labels"] and raw == f'"{label}"'
        out.append("ROUTE NEW_FILE" if ok else "ROUTE EDIT_EXISTING")
    return out


def build_record(packet: dict, n: int, selected_raw: str, *, source_ok: bool = True,
                 digest: str | None = None, sections: int = 1) -> str:
    source = (
        "**Source.** The developer's selection in the orchestrator's own AskUserQuestion during "
        "/gsd-execute-phase 67, 2026-11-29. Packet: <packet path> at commit <hash>. Options are agent-prepared; "
        "(Recommended) marks the orchestrator's recommendation."
    )
    if not source_ok:
        source = source.replace("orchestrator's own AskUserQuestion", "orchestrator's own question tool")
    sec = [packet["heading"], "", packet["question_line"], "", packet["options_line"], ""]
    if n == 2:
        sec += [f"{D_PREFIX}`{digest}`", ""]
    notes = NOT_RULED if selected_raw == NOT_RULED else "none"
    sec += [f"{S_PREFIX}{selected_raw}", "", f"{N_PREFIX}{notes}", ""]
    out = [f"# Phase 67 -- checkpoint {n} record ({packet['title']})", "", source, ""]
    for _ in range(sections):
        out += sec
    return "\n".join(out)


def _flip_hex(d: str) -> str:
    c = d[-1]
    return d[:-1] + ("0" if c != "0" else "1")


def rehearse(packet_text: str, n: int, digest: str | None) -> bool:
    packet = parse_packet(packet_text, n)
    labels = packet["labels"]
    if len(labels) < 2:
        print(f"PACKET_MALFORMED fewer than two offered labels ({len(labels)})")
        return False
    cases = [
        ("a", "unruled skeleton", build_record(packet, n, NOT_RULED, digest=digest), 1),
        ("b", "answered with first offered label", build_record(packet, n, f'"{labels[0]}"', digest=digest), 0),
        ("c", "answered with second offered label", build_record(packet, n, f'"{labels[1]}"', digest=digest), 0),
        ("d", "answered with a label not offered", build_record(packet, n, '"Not an option"', digest=digest), 1),
        ("e", "two CP sections", build_record(packet, n, f'"{labels[0]}"', digest=digest, sections=2), 1),
        ("f", "source lacks AskUserQuestion",
         build_record(packet, n, f'"{labels[0]}"', digest=digest, source_ok=False), 1),
    ]
    if digest is not None:
        cases.append(("g", "digest shown differs by one hex character",
                      build_record(packet, n, f'"{labels[0]}"', digest=_flip_hex(digest)), 1))
    all_ok = True
    for key, name, text, expected in cases:
        probs = record_problems(text, packet_text, n, digest)
        ok = len(probs) == expected
        all_ok = all_ok and ok
        detail = " | ".join(probs) if probs else "none"
        print(f"CASE {key} {name}: problems={len(probs)} expected={expected} {'OK' if ok else 'FAIL'} [{detail}]")
    if all_ok:
        print("RECORDFORM_REHEARSAL_OK")
    else:
        print("RECORDFORM_REHEARSAL_FAILED")
    return all_ok


def _read(path: str) -> str:
    with open(path, "rb") as fh:
        return fh.read().decode("utf-8")


def _parse_n_digest(args: list[str]) -> tuple[int, str | None] | None:
    if not args or args[0] not in ("1", "2"):
        return None
    n = int(args[0])
    rest = args[1:]
    if n == 1:
        return (1, None) if not rest else None
    if len(rest) != 1 or not HEX64.fullmatch(rest[0]):
        return None
    return 2, rest[0]


USAGE = "usage: 67-03-recordform.py rehearse <packet> <n> [digest] | check <record> <packet> <n> [digest]"


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[0] == "rehearse":
        nd = _parse_n_digest(argv[2:])
        if nd is None:
            print(USAGE)
            return 2
        try:
            return 0 if rehearse(_read(argv[1]), nd[0], nd[1]) else 1
        except (PacketError, UnicodeDecodeError, OSError) as exc:
            print(f"PACKET_MALFORMED {exc}")
            return 2
    if len(argv) >= 4 and argv[0] == "check":
        nd = _parse_n_digest(argv[3:])
        if nd is None:
            print(USAGE)
            return 2
        try:
            record_text, packet_text = _read(argv[1]), _read(argv[2])
            probs = record_problems(record_text, packet_text, nd[0], nd[1])
            routes = route_lines(record_text, packet_text, nd[0])
        except (PacketError, UnicodeDecodeError, OSError) as exc:
            print(f"PACKET_MALFORMED {exc}")
            return 2
        for p in probs:
            print(p)
        for r in routes:
            print(r)
        print("RECORD_OK" if not probs else f"RECORD_PROBLEMS {len(probs)}")
        return 0 if not probs else 1
    print(USAGE)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Rehearsal output (Task 1, `rehearse "$PH67/67-CP1-PACKET.md" 1`, exit 0)

```text
CASE a unruled skeleton: problems=1 expected=1 OK [P5 the selection is 'Not ruled.' or the section holds 'Not ruled.']
CASE b answered with first offered label: problems=0 expected=0 OK [none]
CASE c answered with second offered label: problems=0 expected=0 OK [none]
CASE d answered with a label not offered: problems=1 expected=1 OK [P4 the selection is not exactly one of the offered labels]
CASE e two CP sections: problems=1 expected=1 OK [P1 the record does not hold exactly one line starting '## CP1 -- ' (found 2)]
CASE f source lacks AskUserQuestion: problems=1 expected=1 OK [P6 the source paragraph does not contain 'AskUserQuestion']
RECORDFORM_REHEARSAL_OK
```

Additional scratch-only exercise (Task 1, `$SCRATCH/67-03-extra.txt`): `check` over the packet's de-indented skeleton
printed `P5` / `RECORD_PROBLEMS 1`; filled with the new-file label, `ROUTE NEW_FILE` / `RECORD_OK`; filled with the edit
label, `ROUTE EDIT_EXISTING` / `RECORD_OK`. `rehearse` over a synthetic CP2 packet with a digest printed cases a-g all
OK and `RECORDFORM_REHEARSAL_OK`; n=2 without a digest printed the usage line, exit 2.

## Check output (Task 3, `check "$PH67/67-CHECKPOINT-1-FILE-CHOICE.md" "$PH67/67-CP1-PACKET.md" 1`, exit 0)

```text
ROUTE New profile file (Recommended)
ROUTE NEW_FILE
RECORD_OK
```

## Delta checks

| Check | Reading |
|-------|---------|
| ancestry `git rev-list HEAD \| grep -cx 89b2ffca2d...` | 1 |
| paths outside `.planning` changed since PLANS_COMMIT | 0 |
| CHECK66 | `PROBLEMS 0` |
| full porcelain vs `67-03-porc-before.txt` (268 lines) | `PORC_SAME` |
| `refs/remotes/origin/main` vs `67-03-refs-before.txt` (`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`) | `REFS_SAME` |
| `git diff --name-only HEAD -- src tests schemas docs` | `tests/demo3_run_request_draft.py` only (X67-02, below) |
| NO_EMS_TOKEN scan (67 § Common) of each 67-03 scratch script | 0 |

## Deviations from Plan

**1. [Disclosed, X67-02] pre-existing modified path in the end-of-plan diff check.**
`git diff --name-only HEAD -- src tests schemas docs` prints `tests/demo3_run_request_draft.py`. That file was modified
in the worktree before Phase 67 started and 67-03 never touched it; under X67-02 ("Exempt this path, all plans
(Recommended)") the check passes because it is the only output and its porcelain line is unchanged (PORC_SAME).

**2. [Packet layout] the record skeleton in the packet is indented four spaces inside its fence.** Without the indent the
skeleton's own `## CP1 -- profile file choice` line would make the acceptance count `grep -cx` print 2 instead of 1. The
packet tells the orchestrator to remove the indent; the orchestrator's record is de-indented and passes the check.

No other deviations. No pytest ran; nothing outside `.planning/` was written; no state, roadmap, requirements or phase
helper was called; STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched (the orchestrator updates them by hand).

## Known Stubs

None. The packet's `Not ruled.` lines are the intended unruled skeleton (§ Record form), not a stub.

## Self-Check: PASSED

- 67-CP1-PACKET.md present at C67-P1 `fcea6c63c1`; 67-CHECKPOINT-1-FILE-CHOICE.md present at C67-R1 `d3d1d04f9a`.
- The fenced `python` block above was extracted after writing and its sha256 compared with `a87948e9...10f5`.
