---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 01
subsystem: governance / v6.6 dispatch rule
tags: [dispatch-rule, seam, R67-01, R67-02]
requires: []
provides: ["## Seam -- Phase 67 in .planning/v6.6-DISPATCH-RULE.md (27 existing, 3 new paths)"]
affects: [67-02, 67-03, 67-04, 67-05, 67-06, 67-07, 67-08, 67-09, 67-10, 67-11, 67-12]
tech-stack:
  added: []
  patterns: ["append-only rule edit by a bytes-I/O script with pre-registered digests"]
key-files:
  created: []
  modified: [.planning/v6.6-DISPATCH-RULE.md]
decisions:
  - "R67-01 \"Maximal seam now (Recommended)\" -> rule-append (amendment + ## Seam -- Phase 67)"
  - "R67-02 \"Seam carries new-file branch (Recommended)\" -> the seam's new line"
  - "X67-01 and X67-02 (919fe5cc5e) are disclosed deviations below"
metrics:
  tasks: 2
  files: 2
  completed: 2026-11-29
---

# Phase 67 Plan 01: Phase 67 seam append Summary

I appended the ruled R67-01 amendment paragraph and the `## Seam -- Phase 67` section to
`.planning/v6.6-DISPATCH-RULE.md`. The section lists 27 existing and 3 new paths, byte-for-byte from 67-RESEARCH.md § 2.4.
The append is one commit, C67-S, and that commit contains only the rule. CHECK66 now reads PLANS 34 / PROBLEMS 0, and
its self-test stdout is byte-identical to the stdout before the append.

## Values

- Cited rule: `.planning/v6.6-DISPATCH-RULE.md`
- P0 = `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`
- PLANS_COMMIT = `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`
- PLAN_BASE = `a90b71c57482436b4532708b64dcd64063fae9eb`
- PLAN sha256 = `be0c5d2d6b4d7b3332714d90ea90c6e5cda830e66051941422d5801df77e272b` (matches dispatch)

## Ruling map

| Ruling | Selection (verbatim) | Landed as |
|--------|----------------------|-----------|
| R67-01 | "Maximal seam now (Recommended)" | `rule-append`: amendment paragraph and `## Seam -- Phase 67` |
| R67-02 | "Seam carries new-file branch (Recommended)" | the seam's `- new:` line (3 paths); R65-02 not lifted |

## C67-S

`fad346c69f5b9b9dcf8ef542f69fba9ef8454dfd`, `docs(67-01): append the Phase 67 seam (R67-01, R67-02)`

```text
M	.planning/v6.6-DISPATCH-RULE.md
```

- Rule before: 16404 B, sha256 `697858992e8a5641765268c58560f6291dede67ceea183a8c2d1a222993ef52f`, 0 CR
- Rule after: 18511 B, sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330`, no CR, `RULE_PREFIX_SAME`
- CHECK66 (`.planning/v6.6-DISPATCH-CHECK.py.txt`, sha256 `ebeaef91...5a70`): `CHECK_UNCHANGED`

## Gate readings

- Before: `PLANS 34` / `PROBLEMS 32`, and `SELF-TEST 58/58` with stdout sha256
  `7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091`
- dry run: `SEAM_VERBATIM 3`, `APPLY_OK`, and the rule was unchanged
- write run: `SEAM_VERBATIM 3`, `WROTE 18511 2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330`, `APPLY_OK`.
  No `.67-01.tmp` file was left behind.
- After: 0 `PROBLEM ` lines. Self-test last line and stdout sha256:

```text
SELF-TEST 58/58
7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
```

The after self-test file is `cmp`-identical to the before file.

Full gate-after output (CR stripped):

```text
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-01-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-02-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-04-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-01-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-02-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-03-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-04-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-06-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-07-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-05-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-06-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-09-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-01-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-02-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-03-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-04-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-05-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-06-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-07-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-08-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-09-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-10-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-11-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-12-PLAN.md OK
PLANS 34
PROBLEMS 0
```

## 67-01-apply.py (enforcing check cited by T-67-01-01 and T-67-01-02)

sha256 `fac09158e9e84e4067df433963101fdba117aba0a6447d828e71484d3d584547`. I wrote it with the Write tool, copying the
plan's `EXACT apply` block. `grep -c '\.\./ems'` prints 0.

```python
"""67-01 bytes-I/O apply (R67-01, R67-02). Usage: ./.venv/Scripts/python.exe -B 67-01-apply.py
<mode> where <mode> is `dry` (writes nothing) or `write`. The appended text is the
`#### EXACT rule-append` block of 67-01-PLAN.md, read as bytes; nothing is retyped. Refuses,
writing nothing, unless: the rule has its pre-registered before digest; the block's seam lines
equal the `## Seam -- Phase 67` section of 67-RESEARCH.md § 2.4 byte for byte; the result has
its pre-registered size and sha256, no CR, and keeps the committed bytes as a prefix. Writes a
temp file beside the rule, then os.replace."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH67 = ROOT / ".planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs"
PLAN = PH67 / "67-01-PLAN.md"
RESEARCH = PH67 / "67-RESEARCH.md"
RULE = ROOT / ".planning/v6.6-DISPATCH-RULE.md"
BEFORE = (16404, "697858992e8a5641765268c58560f6291dede67ceea183a8c2d1a222993ef52f")
AFTER = (18511, "2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330")


def block(path, heading):
    lines = path.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count(heading) == 1, heading
    i = lines.index(heading)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return lines[i + 2:j]


def research_seam():
    lines = RESEARCH.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    i = lines.index("## Seam -- Phase 67")
    return lines[i:i + 3]


def digest(data):
    return (len(data), hashlib.sha256(data).hexdigest())


def main(argv):
    if argv not in (["dry"], ["write"]):
        print("USAGE: dry|write")
        return 2
    old = RULE.read_bytes()
    if digest(old) != BEFORE:
        print("BEFORE_DIFFERS", *digest(old))
        return 1
    text = block(PLAN, "#### EXACT rule-append")
    seam = text[text.index("## Seam -- Phase 67"):]
    if seam != research_seam():
        print("SEAM_NOT_VERBATIM")
        return 1
    new = old + b"\n" + ("\n".join(text) + "\n").encode("utf-8")
    if digest(new) != AFTER or b"\r" in new or new[:len(old)] != old:
        print("AFTER_DIFFERS", *digest(new))
        return 1
    print("SEAM_VERBATIM", len(seam))
    if argv == ["write"]:
        temp = RULE.with_name(RULE.name + ".67-01.tmp")
        temp.write_bytes(new)
        os.replace(temp, RULE)
        print("WROTE", *digest(RULE.read_bytes()))
    print("APPLY_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Delta checks

- Ancestry: `git rev-list HEAD | grep -cx 89b2ffca2d...` prints 1.
- Commits after PLANS_COMMIT, in order: a90b71c574 (tracking only), C67-S fad346c69f,
  919fe5cc5e (X67-01/X67-02 rulings record, `A .planning/phases/67-.../67-EXECUTE-RULINGS.md` only), and this summary
  commit. That is 4 after this commit. No commit except C67-S touches the rule: `git diff --quiet fad346c69f HEAD --
  .planning/v6.6-DISPATCH-RULE.md` exits 0.
- Paths outside `.planning/` changed since PLANS_COMMIT: 0.
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`. That file is
  pre-existing and was exempted by X67-02 while PORC_SAME holds.
- PORC_SAME (268 lines) and REFS_SAME (origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`).
- No pytest ran, no lint ran (no Python file was edited), and no network was used.

## Agent picks

- Agent pick (not a ruling): the amendment paragraph's wording. It is the planner-authored `rule-append` block, copied
  by script, not retyped.
- Agent pick (not a ruling): CHECK66 is not edited. The R66-02 free-id self-test stays non-vacuous with the real
  Phase 67 seam, as the identical stdout sha256 shows.

## Deviations from Plan

**1. X67-01: tracking commit between PLANS_COMMIT and C67-S (developer ruling, 2026-11-29, recorded in 919fe5cc5e).**
Selected (verbatim): "Proceed, disclose (Recommended)" -- "Dispatch 67-01 stating a90b71c574 as the one known
tracking-only commit between PLANS_COMMIT and C67-S (expected counts 1 before, 2 after; the executor asserts a90b71c574
touches only STATE.md/ROADMAP.md). Disclosed as a deviation in 67-01-SUMMARY. No plan edit."

- Measured before: count 1. The commit was a90b71c57482436b4532708b64dcd64063fae9eb, and its name-status was exactly
  `M .planning/ROADMAP.md` and `M .planning/STATE.md`.
- Measured after C67-S: count 2.
- The plan was not edited.

**2. X67-02: pre-existing modified path in the end-of-plan delta check (developer ruling, 2026-11-29, recorded in
919fe5cc5e).**

- After C67-S, the § Common check `git diff --name-only HEAD -- src tests schemas docs` printed
  `tests/demo3_run_request_draft.py`. That file was already modified before this plan began: it is porcelain-before
  line 9 (` M tests/demo3_run_request_draft.py`), and its last commit is 1ff4c65722. The plan never touched it, so
  PORC_SAME held.
- I stopped and reported. The orchestrator then asked the developer.
- Selected (verbatim): "Exempt this path, all plans (Recommended)" -- "For 67-01..67-12, the check passes if its only
  output is the pre-existing ` M tests/demo3_run_request_draft.py`, and only while that file's porcelain line is
  unchanged (PORC_SAME). Any other path is still a STOP. Each SUMMARY records this as a disclosed deviation. 67-01's
  SUMMARY gets committed and the phase continues."
- The rulings commit 919fe5cc5e therefore sits between C67-S and this summary commit. It does not touch the rule.

## Self-Check: PASSED

- The rule is on disk at 18511 B, sha256 2b91fb94...4330.
- Commits fad346c69f and 919fe5cc5e exist in `git log`.
