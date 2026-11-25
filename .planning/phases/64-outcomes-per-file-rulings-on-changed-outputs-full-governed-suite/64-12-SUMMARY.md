---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 12
subsystem: v6.5 dispatch check (CHECK64R2)
tags: [gap-closure, dispatch-check, CR64-01, WR64-01, WR64-02, IN64-04, G00, G03]
requires: [64-11 (G00..G03 rulings, a9e8dc19d5)]
provides: [CHECK64R2 = 64-DISPATCH-CHECK-R2.py.txt, the check of record from C64-G1 57ed81376b; dispatch-rule section "The Phase 64 gap closure (plan 64-12)"]
affects: [every later Phase 64 dispatch reads CHECK64R2]
tech-stack:
  added: []
  patterns: [fixed-rev hybrid self-test (G03), byte-prefix append-only rule, difflib diff-sha256 binding]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK-R2.py.txt
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-12-SUMMARY.md
  modified:
    - .planning/v6.5-DISPATCH-RULE.md
decisions:
  - "Self-test form per G03 'Fixed-rev hybrid in R2' (developer ruling, 64-GAP-RULINGS.md): SELF_ARGS=--self-test at HEAD."
  - "RULED_SHA256[G00] = 2cbcf95a480854f90317a12c08b976e535c6a44dd5499e274f00ffe900134ee3 (executor measure, CHECK64R2 section() at 4e11a5d976)."
metrics:
  duration: about 50 min
  completed: 2026-11-25
---

# Phase 64 Plan 12: CHECK64R2 gap closure Summary

CHECK64R2 is a copy of CHECK64 with five additions. It reports malformed `## ` headings and halts on any selected Stop (CR64-01, in both the WOUT and the suite records). It enforces append-only on all three rulings records (WR64-01) and binds the diff sha256 of every admitted id (WR64-02). It rejects bad arguments with exit 2 (IN64-04). Its self-test uses the G03-ruled fixed-rev hybrid form and reads 132/132 at HEAD. CHECK64R2 reads PROBLEMS 0 at all 45 commits from C64-1 to C64-G1.

PLAN_BASE = `4e11a5d976536cfcc5ec2699e6a7683b0ba1d7e2` (orchestrator measure confirmed). G0 = `6868b854b4...`: `git rev-list G0 | grep -cx 6b882d6e64...` printed 1, and `git rev-list HEAD | grep -cx G0` printed 1.

## Commits

| Commit | Paths |
|---|---|
| `57ed81376be83de5d5abedd31b0428adabad767f` C64-G1 `docs(64-12): CHECK64R2 -- malformed-heading refusal and Stop halt (CR64-01), append-only (WR64-01), diff binding (WR64-02), argv (IN64-04), self-test per G03 ("fixed-rev self-test"); gap-closure rule section` | `A` 64-DISPATCH-CHECK-R2.py.txt, `M` .planning/v6.5-DISPATCH-RULE.md |
| this SUMMARY commit | `A` 64-12-SUMMARY.md |

Task 1 made no commit, as the plan requires.

## What changed in CHECK64R2 (relative to CHECK64 bytes ad0f2cd1...57ce, copied by 64-12-copy.py)

| Sub-rule / item | Finding | Change |
|---|---|---|
| `D11.record_parse` (existing sid) | CR64-01 | New `malformed_headings(text)` lists each CR-stripped `## ` line that fails `^## (\S+) -- `. `parse_record` reports each one as `malformed section heading ... (not \`## <ID> -- \`)`. `record_sections` and `packet_question` are unchanged. |
| `D11.stop` (existing sid) | CR64-01 | `record_halts` also returns True for any line `**Option selected (verbatim):** "<label>"` where `norm_label(label) == "Stop"`, in any section or in none. |
| `D7.record_heading` (new) | CR64-01, suite record | `leg_d7` reports each malformed `## ` line of 64-SUITE-RULINGS.md. These findings are collected first, into a `heads` list that every early return of `leg_d7` keeps. |
| `D11.append_only` (new) | WR64-01 | `prefix_breaks` checks consecutive `rulings_commits`, oldest first. |
| `D7.append_only` (new) | W8 | Same prefix rule, over the new load fact `suite_rulings_commits`. |
| `D2.gap_append_only` (new) | W8 | Same prefix rule, over the new load fact `gap_rulings_commits`. Not gated on `r2_present`. |
| `D11.diff_binding` (new) | WR64-02 | `binding_quote(entry, e63)` (the 64-05 `udiff` form, cached) and `binding_results`. The selected bullet's description must hold the quote exactly once and exactly one quote of its form. |
| `D2.gap64` (new) | G00 | When `r2_present`, the rule must contain `GAP64_SENTENCE`. |
| D1 over `G00` | W7 | `LABELS["G00"]`, `LABEL_SOURCE["G00"]="gap_rulings"`, `RULED_SHA256["G00"]`. D1 evaluates G00 only when `r2_present`. A `None` source is reported as `D1.section`. |
| `parse_args` + `main` | IN64-04 | Accepts only `[--end <rev>] [--self-test]`, each at most once. Anything else prints `usage: <this file> [--end <rev>] [--self-test]` and exits 2. |
| self-test | G03 | `checked = load(end)` must read 0 problems. Then `base = load(FIXTURE_REV)` with `rule`, `r2_present` and `gap_rulings` overlaid from `checked`. The self-test prints `FIXTURE-REV <rev> FIXTURE-BASELINE <n>`. `phase_dirs()` now reads FIXTURE_REV's tree, so the absent names match the fixture facts. |
| `infos` | | Adds `INFO D11.diff_binding <k> bound`, `INFO D11.append_only <m> rulings commits`, `INFO D7.append_only <n> ...` and `INFO D2.gap_append_only <n> ...`. |

`rulings_commits` order: `load` builds it as `reversed(touching_commits(WOUT_RULINGS, rev))`, and `touching_commits` returns `git log` output, which is newest first. The list is therefore oldest first, and the two new record-commit facts are built the same way. At HEAD the order is fe5497038f, 436410322d, a763311ef8, f1138531ec, 1f9f773b3b, 6392f7550d.

`mutant-diff-unbound` mutates `DIFF-UNBOUND-ID W03`, which is the first id admitted under `r64_labels` that has line edits.

CR64-01 D7 reach, as found by reading `suite_items` and `s1_admits`: both read only well-formed `## S2 -- ` / `## S1 -- ` sections. A malformed `## S2 – ` section is dropped. Admission through a malformed S1 fails closed, because the row is not admitted. A duplicate or later Stop under a malformed S2 heading failed open, because the well-formed S2 kept admitting its items. `D7.record_heading` now reports that case.

CHECK64 (`64-DISPATCH-CHECK.py.txt`) is not edited (`CHECK64_UNCHANGED`). It is the check of record for every commit before C64-G1, and it still reads `PROBLEMS 0` at HEAD.

## Task 1 verify (run as written; `$SCRATCH/64-12-t1-verify.sh`, sha256 fa373046466fc17f2ec93eab3d17452f14aa5db565e81aabc958ea48b96b12e7)

```
PARSE_OK
END_EXIT=0
PROBLEMS 0
SELF_ARGS=--self-test
G03 Fixed-rev hybrid in R2 G03_ARGS_OK
SELF_EXIT=0
FIXTURE-REV e68dee1dd0c1272b1a6280690bc0d14d85fd8d79 FIXTURE-BASELINE 0
COVERAGE OK sub-rules=91 mutated=90 unreachable=1
SELF-TEST 125/125
4
1
1
0
TYPO_EXIT=2
CHECK64_UNCHANGED
```

## Task 2 verify (run as written after C64-G1; `$SCRATCH/64-12-t2-verify.sh`, sha256 bac3f4d03c3883087b80dfc58c90574d014f4d80377475dac2c9aff7d9f281c8)

```
END_EXIT=0
INFO D11.diff_binding 21 bound
INFO D11.append_only 6 rulings commits
INFO D7.append_only 2 rulings commits
INFO D2.gap_append_only 2 rulings commits
PROBLEMS 0
2
SELF_EXIT=0
FIXTURE-REV e68dee1dd0c1272b1a6280690bc0d14d85fd8d79 FIXTURE-BASELINE 0
COVERAGE OK sub-rules=96 mutated=95 unreachable=1
SELF-TEST 132/132
7
2
0
RULE_APPEND_ONLY
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK-R2.py.txt
M	.planning/v6.5-DISPATCH-RULE.md
PROBLEMS 0
```

`D11.diff_binding 21 bound` matches the planner's pre-registered `BINDING 21/21`. The gap_append_only count (2) equals the `git log ... | wc -l` count (2). The last line is CHECK64 `--end HEAD`.

The pre-commit working-tree run (`$SCRATCH/64-12-t2-pre-wt.txt`, no `--end`) also read `PROBLEMS 0` with the same four INFO lines. The pre-commit self-test read `SELF-TEST 132/132`.

## New strict mutants and controls (from `$SCRATCH/64-12-t2-self.txt`)

The harness accepts a mutant only when three readings hold. Armed: the sids equal exactly the expected list. Disarmed: with only the target sid in `off`, in memory, the sids equal the expected list minus the target, and the list is strictly shorter. Restored: a re-run equals the armed run. An exception is a FAIL. Every mutant below printed `<name> <sid> armed disarmed restored`.

| Mutant | Target | Armed (expected = measured) | Disarmed |
|---|---|---|---|
| mutant-record-bad-heading-hyphen | D11.record_parse | [D11.record_parse] | [] |
| mutant-record-bad-heading-endash | D11.record_parse | [D11.record_parse] | [] |
| mutant-stop-bad-heading-hyphen | D11.stop | [D11.record_parse, D11.stop] | [D11.record_parse] |
| mutant-stop-bad-heading-endash | D11.stop | [D11.record_parse, D11.stop] | [D11.record_parse] |
| mutant-suite-bad-heading | D7.record_heading | [D7.record_heading] | [] |
| mutant-record-edited | D11.append_only | [D11.append_only] | [] |
| mutant-diff-unbound (W03) | D11.diff_binding | [D11.diff_binding] | [] |
| mutant-whole-unbound (W01) | D11.diff_binding | [D11.diff_binding] | [] |
| s98 | D2.gap64 | [D2.gap64] | [] |
| s99 | D1.desc | [D1.desc] | [] |
| mutant-suite-edited | D7.append_only | [D7.append_only] | [] |
| mutant-gap-edited | D2.gap_append_only | [D2.gap_append_only] | [] |

Accepting controls: `control-append OK` (a batch-1 W01..W04 record, then the full record), and `control-argv OK 9 cases` (`--self-tset`, `--end`, `--end --self-test`, `x` and a doubled `--self-test` all give None; `[]`, `--end HEAD`, `--self-test` and `--self-test --end abc` give the exact tuples). Every earlier mutant and control kept its expected list: 120 of them, with 0 ` FAIL` lines.

## Task 3: sweep (`$SCRATCH/64-12-sweep.txt`, sha256 33df813d66872b5e70576733e499bed3efc37c65004294d50f4308bd5633a659)

`git rev-list --count 85d234faee^..HEAD` printed 45 at sweep time (HEAD = C64-G1). Each line below is `<commit> exit=<rc> <last line>`. The sweep produced no PROBLEM lines.

```
85d234faee7f9badf800c5ca96e509b88b3404a5 exit=0 PROBLEMS 0
a089f88155e3f13e2ec4b23739a16e878f5fb4f3 exit=0 PROBLEMS 0
693a1aa0e788d700d4f413d350ec06f80dbe1cad exit=0 PROBLEMS 0
59629480c70f0885f22a28b89084ba0b41700265 exit=0 PROBLEMS 0
e68dee1dd0c1272b1a6280690bc0d14d85fd8d79 exit=0 PROBLEMS 0
1ba442ad0552cec37eb0e2b74f637a832553d54d exit=0 PROBLEMS 0
4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e exit=0 PROBLEMS 0
b31009fc0e11c385c3954fa291d207e50adda444 exit=0 PROBLEMS 0
168af35e22cd86c750d8b46a3e9e0ac3cb39576b exit=0 PROBLEMS 0
a3231e38235d83f86cc589409af642d21de0c6be exit=0 PROBLEMS 0
650fb6b0515636ef704547ed8cd212d1b8758e11 exit=0 PROBLEMS 0
fe5497038f5b841d756522efab0551c41cbe7e40 exit=0 PROBLEMS 0
436410322d2910de42a00fdfb4d4f840196ce15b exit=0 PROBLEMS 0
a763311ef8628f721cc863441b4ce06dcfa0cee7 exit=0 PROBLEMS 0
f1138531ecf4c6d369bcbc96ce232d584649c956 exit=0 PROBLEMS 0
1f9f773b3b7a83f5f6e1559a75f06686c444fd37 exit=0 PROBLEMS 0
6392f7550d282cdcfda2510b9062edaecd1a1b3a exit=0 PROBLEMS 0
2856998374199fc22ebbbab71e22bf9cfe9e6915 exit=0 PROBLEMS 0
0726c0d32862b8574c8e3bde32c5241cb7919321 exit=0 PROBLEMS 0
3450876fe722e4a895527348876a2d82b163b694 exit=0 PROBLEMS 0
04acb9bf12ec10a6133a4bb4a544a70e9a2baf3c exit=0 PROBLEMS 0
3352155ddf060b945bb90b13ca6c578f7af9caa4 exit=0 PROBLEMS 0
a74ba11372830d6c3ecbf31f5bd552474f42b581 exit=0 PROBLEMS 0
30c97d15ebc34e7c2aee33f1384142817215fb9a exit=0 PROBLEMS 0
f4620eebcf8d6e5baf8cfe7fc0fcfedf0be31931 exit=0 PROBLEMS 0
57be9da609604013c52253115420ebd64b69ee75 exit=0 PROBLEMS 0
a8d201e77f37c047cd86c336582b7156c2c1f1e2 exit=0 PROBLEMS 0
371e166ac9421b51e6961ed260e58bee3e484377 exit=0 PROBLEMS 0
709b9ac6a52e18d49c1f6d64322b588500c6eba7 exit=0 PROBLEMS 0
1cb66aedb3a080931ca9c1d016c0dc3d9cffdfb2 exit=0 PROBLEMS 0
2fa5dfca9df35b5c127096916c26a86df8adbafd exit=0 PROBLEMS 0
3905c43e15e747a7bdb744b73ed48fd138e9a919 exit=0 PROBLEMS 0
150eec8b0721181c57d60d78c1f9d934db292cb7 exit=0 PROBLEMS 0
901b09c6ef0727af665dde181a0fa11f1025c76e exit=0 PROBLEMS 0
2a9ca2974401988e747e316928ab75da8f73474c exit=0 PROBLEMS 0
24765999d7a677a223c2542cb95a39065ed47a56 exit=0 PROBLEMS 0
7e6bfc3242eee06c7e18e0ecad2729065009874c exit=0 PROBLEMS 0
cc6162b7208ea4d5db42fae20e211d8213663c9b exit=0 PROBLEMS 0
6b882d6e64b8ffda08c0f2e79608549b630f4207 exit=0 PROBLEMS 0
6868b854b451f22c33bfa418f67d033703b72200 exit=0 PROBLEMS 0
7a4877405755690e2f2fffa5792af16e937abcbf exit=0 PROBLEMS 0
327d32e2bde18afcbfe9203b580c861ff04c1a9b exit=0 PROBLEMS 0
a9e8dc19d5bc2b24caa4fcb0b0055034eaab6c74 exit=0 PROBLEMS 0
4e11a5d976536cfcc5ec2699e6a7683b0ba1d7e2 exit=0 PROBLEMS 0
57ed81376be83de5d5abedd31b0428adabad767f exit=0 PROBLEMS 0
SWEEP_DONE 45
```

Before C64-G1, `r2_present` is false, so D2.gap64 and the D1 G00 pin do not apply. At C64-G1 both are live, and that commit reads PROBLEMS 0.

## RULED_SHA256["G00"] measure

Command: `./.venv/Scripts/python.exe -B <SCRATCH>/64-12-g00-measure.py C:/temp/standars/hayes-verify 4e11a5d976536cfcc5ec2699e6a7683b0ba1d7e2`. Output: `G00_LINES 15`, `G00_SHA256 2cbcf95a480854f90317a12c08b976e535c6a44dd5499e274f00ffe900134ee3`. This was measured with CHECK64R2's own `section()` over `git show PLAN_BASE:64-GAP-RULINGS.md`, after G01..G03 were appended.

## Deviations from Plan

1. **[Rule 1 - Bug] The `leg_d7` early returns dropped the new findings.** The three `return [...]` paths (D7.parse, and D7.shape twice) build a fresh list. A `D7.record_heading` or `D7.append_only` finding placed at the top would therefore have been lost whenever the manifest failed to parse. Those findings now go into a `heads` list, which each early return prepends. The inherited q_bad and item_bad behaviour of those returns is unchanged.
2. **The `history` items are tuples.** The plan describes `wout_world(history: list[dict])`, but `control-append` needs `only=` per history record. Each item is therefore `(labels, only|None)`. No expected list changes.
3. **`binding_quote` has a memo cache (`_QUOTE_CACHE`).** It holds results only, and every result is a pure function of the key (the edits plus the sha256 of the E63 bytes). It was added for self-test runtime.
4. **The rule section's layout.** The question line and the `"<label>" -- "<desc>"` line follow the layout of the R63-03 and R64 quotes above them ("Option selected (verbatim), with the description it was offered with:"). The question line, label and description are byte-for-byte from the committed G00 section, extracted by the append script.
5. **SCRATCH path substitution.** Python path arguments used `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64` in place of `/c/Users/...`.

No STOP was triggered. Every expected-sid list matched its measured armed list.

## Known Stubs

None.

## Enforcing scratch scripts (sha256 and full text)

### 64-12-sweep.sh, sha256 c1297d2ac8e98288858257e90f5443e6194b4c75ea459839bad454fa75a198f7

```sh
# 64-12 Task 3: the working-tree CHECK64R2 over every commit from C64-1 (85d234faee) to HEAD, oldest first.
# One line `<c> exit=<rc> <last line>` per commit plus every `PROBLEM ` line; last line `SWEEP_DONE <n>`.
G0=6868b854b451f22c33bfa418f67d033703b72200
PLAN_BASE=4e11a5d976536cfcc5ec2699e6a7683b0ba1d7e2
SCRATCH=/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64
PH64=.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
cd /c/temp/standars/hayes-verify || exit 1
test -n "$G0" && test -n "$PLAN_BASE" && test -n "$SCRATCH" && test -n "$PH64" || { echo VARS_UNSET; exit 1; }
R2="$PH64/64-DISPATCH-CHECK-R2.py.txt"
OUT="$SCRATCH/64-12-sweep.txt"
TMP="$SCRATCH/64-12-sweep-one.txt"
: > "$OUT"
n=0
for c in $(git rev-list --reverse 85d234faee^..HEAD); do
  ./.venv/Scripts/python.exe -B "$R2" --end "$c" > "$TMP" 2>&1
  rc=$?
  echo "$c exit=$rc $(tail -n 1 "$TMP")" >> "$OUT"
  grep '^PROBLEM ' "$TMP" >> "$OUT"
  n=$((n + 1))
done
rm -f "$TMP"
echo "SWEEP_DONE $n" >> "$OUT"
```

### 64-12-copy.py, sha256 af50ff4a895664073aacfe188c92fc6ec15962e1d7d306fea12f2e0e77dd6795

Output: `COPY_OK 131186 ad0f2cd1334f3bb6c7e622e9746342d258ed395bf957b28ca91e9923c54957ce 0`, which equals `git show PLAN_BASE:64-DISPATCH-CHECK.py.txt | sha256sum`.

```python
# 64-12 Task 1: copy CHECK64's bytes to CHECK64R2 (bytes I/O, never re-encoded). Refuses to overwrite.
import hashlib
import sys
from pathlib import Path

PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
root = Path(sys.argv[1])
src = root / PH64 / "64-DISPATCH-CHECK.py.txt"
dst = root / PH64 / "64-DISPATCH-CHECK-R2.py.txt"
if dst.exists():
    print("DST_EXISTS")
    sys.exit(1)
data = src.read_bytes()
dst.write_bytes(data)
back = dst.read_bytes()
print("COPY_OK" if back == data else "COPY_BAD", len(data), hashlib.sha256(data).hexdigest(), data.count(b"\r"))
```

### 64-12-rule-append.py, sha256 723bf5244b0cd0d59653f1d611e0f027bad6b5ba0b3895bd4dbb1add86ecf291

Output: `RULE_APPENDED 21835 24018 0`.

```python
# 64-12 Task 2: append `## The Phase 64 gap closure (plan 64-12)` to .planning/v6.5-DISPATCH-RULE.md.
# The G00 question line, selected label and selected option description are copied byte for byte from
# 64-GAP-RULINGS.md at PLAN_BASE (git bytes); GAP64_SENTENCE is taken from CHECK64R2 itself. The working-tree rule must
# equal the PLAN_BASE bytes before the append (append-only); the new bytes must start with the old, LF only, 0 CR.
import importlib.machinery
import importlib.util
import subprocess
import sys
from pathlib import Path

PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
RULE = ".planning/v6.5-DISPATCH-RULE.md"
GAP = PH64 + "/64-GAP-RULINGS.md"
root, plan_base = sys.argv[1], sys.argv[2]


def git_bytes(*args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, check=True).stdout


loader = importlib.machinery.SourceFileLoader("check64r2", root + "/" + PH64 + "/64-DISPATCH-CHECK-R2.py.txt")
spec = importlib.util.spec_from_loader("check64r2", loader)
mod = importlib.util.module_from_spec(spec)
loader.exec_module(mod)

old = git_bytes("show", f"{plan_base}:{RULE}")
rule_path = Path(root) / RULE
have = rule_path.read_bytes()
if have != old:
    print("RULE_NOT_AT_PLAN_BASE")
    sys.exit(1)
if not old.endswith(b"\n"):
    print("RULE_NO_FINAL_LF")
    sys.exit(1)

gap = git_bytes("show", f"{plan_base}:{GAP}").decode("utf-8")
body = mod.section(gap, "## G00 -- ")
if body is None:
    print("G00_NOT_UNIQUE")
    sys.exit(1)
heads = [x for x in gap.split("\n") if x.startswith("## G00 -- ")]
qs = [x for x in body if x.startswith('**Question as asked (verbatim):** "')]
sel = [x for x in body if x.startswith('**Option selected (verbatim):** "')]
notes = [x for x in body if x.startswith("**Free-text notes (verbatim):** ")]
if len(heads) != 1 or len(qs) != 1 or len(sel) != 1 or len(notes) != 1:
    print("G00_LINES_NOT_UNIQUE", len(heads), len(qs), len(sel), len(notes))
    sys.exit(1)
label = sel[0].split('"', 1)[1].rsplit('"', 1)[0]
if label != mod.LABELS["G00"]:
    print("G00_LABEL_MISMATCH", repr(label))
    sys.exit(1)
bullets = [x for x in body if x.startswith(f'- `{label}` -- "')]
if len(bullets) != 1:
    print("G00_BULLET_NOT_UNIQUE")
    sys.exit(1)
desc = bullets[0].split('-- "', 1)[1].rsplit('"', 1)[0]
note = notes[0][len("**Free-text notes (verbatim):** "):]

section_text = (
    "\n## The Phase 64 gap closure (plan 64-12)\n\n"
    f"From `{GAP}` § G00 -- gap-closure scope:\n\n"
    f"{qs[0]}\n\n"
    "Option selected (verbatim), with the description it was offered with:\n\n"
    f'"{label}" -- "{desc}"\n\n'
    f"Free-text notes: {note}\n\n"
    f"{mod.GAP64_SENTENCE}\n\n"
    "`64-DISPATCH-CHECK.py.txt` is not edited; it is the check the commits before `64-DISPATCH-CHECK-R2.py.txt` were"
    " read under.\n\n"
    "Recorded by an agent (plan 64-12 Task 2) from G00. It records that ruling and adds none.\n"
)
new = old + section_text.encode("utf-8")
if not new.startswith(old) or b"\r" in new:
    print("RULE_BAD")
    sys.exit(1)
rule_path.write_bytes(new)
back = rule_path.read_bytes()
print("RULE_APPENDED" if back == new else "RULE_WRITE_MISMATCH", len(old), len(new), back.count(b"\r"))
```

### 64-12-g00-measure.py, sha256 64e511a7b42b3887de535646893263fcaccba9f76fd4e7dd9bdc1e7858e41f63

```python
# 64-12 Task 2: RULED_SHA256["G00"] measured with CHECK64R2's own section() over 64-GAP-RULINGS.md at PLAN_BASE.
# Read-only: loads CHECK64R2 as a module (main is guarded) and reads git bytes; writes nothing.
import hashlib
import importlib.machinery
import importlib.util
import subprocess
import sys

PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
root, plan_base = sys.argv[1], sys.argv[2]
r2_path = root + "/" + PH64 + "/64-DISPATCH-CHECK-R2.py.txt"
loader = importlib.machinery.SourceFileLoader("check64r2", r2_path)
spec = importlib.util.spec_from_loader("check64r2", loader)
mod = importlib.util.module_from_spec(spec)
loader.exec_module(mod)
raw = subprocess.run(["git", "show", f"{plan_base}:{PH64}/64-GAP-RULINGS.md"], cwd=root, capture_output=True,
                     check=True).stdout
text = raw.decode("utf-8")
body = mod.section(text, "## G00 -- ")
if body is None:
    print("G00_SECTION_NOT_UNIQUE")
    sys.exit(1)
print("G00_LINES", len(body))
print("G00_SHA256", hashlib.sha256("\n".join(body).encode("utf-8")).hexdigest())
```

### 64-12-sentence-check.py, sha256 a273b34d38242355b8954558a9e1d89dbc3645532a9f8a82fb9755b41f6f084c

Output: `PARSE_OK 0 CR`, `SENTENCE_OK` (GAP64_SENTENCE equals the plan's quoted text) and `SUBRULES 96 96`.

```python
# 64-12 Task 2: GAP64_SENTENCE in CHECK64R2 equals the plan's quoted sentence (64-12-PLAN.md Task 2 item 3). Read-only.
import ast
import importlib.machinery
import importlib.util
import sys

PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
root = sys.argv[1]
r2 = root + "/" + PH64 + "/64-DISPATCH-CHECK-R2.py.txt"
ast.parse(open(r2, "rb").read())
print("PARSE_OK", open(r2, "rb").read().count(b"\r"), "CR")
loader = importlib.machinery.SourceFileLoader("check64r2", r2)
spec = importlib.util.spec_from_loader("check64r2", loader)
mod = importlib.util.module_from_spec(spec)
loader.exec_module(mod)
plan = open(root + "/" + PH64 + "/64-12-PLAN.md", "rb").read().decode("utf-8")
marker = '`GAP64_SENTENCE` =\n   "'
i = plan.index(marker) + len(marker)
j = plan.index('"\n', i)
want = plan[i:j]
print("SENTENCE_OK" if mod.GAP64_SENTENCE == want else "SENTENCE_BAD")
if mod.GAP64_SENTENCE != want:
    print(repr(mod.GAP64_SENTENCE))
    print(repr(want))
print("SUBRULES", len(mod.SUBRULES), len(set(mod.SUBRULES)))
```

The two verify runners (64-12-t1-verify.sh and 64-12-t2-verify.sh) are each the plan's `<automated>` one-liner verbatim, preceded by the five variable assignments `G0=6868b854b451f22c33bfa418f67d033703b72200`, `PLAN_BASE=4e11a5d976536cfcc5ec2699e6a7683b0ba1d7e2`, `SCRATCH=/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`, `PH64=.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite` and `SELF_ARGS=--self-test`. Their sha256 values are given above.

## Artifact hashes at C64-G1

- 64-DISPATCH-CHECK-R2.py.txt: sha256 51d8a2352d022e06bee15a4d0f04c75e8cc4d673d84f861a792a7a0ef2c17ae4, 3022 lines, 0 CR.
- .planning/v6.5-DISPATCH-RULE.md: sha256 a9c7ea663f9ab563703fceea912941cbe5101619bedbbec2db8524b727c1ef62, 24018 B. The PLAN_BASE bytes (21835 B) are an exact prefix.

STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched. No gsd-sdk state, roadmap, requirements or phase helper was called.

## Self-Check: PASSED

- The CHECK64R2 and rule paths exist and are committed at 57ed81376b (`git show --name-status` lists exactly A and M).
- The sweep script's sha256 appears in this SUMMARY.
