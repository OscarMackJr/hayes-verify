---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 05
subsystem: governance
tags: [fix, DRED-01, F14a]
requirements: [DRED-01]
key-files:
  modified:
    - tests/test_v62_closing_packet.py
    - tests/v62_closing_packet.py
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-05-SUMMARY.md
metrics:
  completed: 2026-11-28
  tasks: 2
---

# 66-05 SUMMARY -- F14a binds the v6.2 packet's code section to packet_commit() (C66-V)

The ruled F14a texts were applied byte for byte from the 66-DIAGNOSIS.md EXACT pairs: M1 to the render
`tests/v62_closing_packet.py` and T1 to the sweep `tests/test_v62_closing_packet.py`. #14 and #15 now pass in the REAL
tree, in one run that held the whole sweep file (R66-E5). No other set-v node changed its outcome. The closed v6.2
packet and `64-WOUT-EDITS.json` were not touched (D64-10). C66-V contains exactly the two files.

## Identity

- **Cited rule:** `.planning/v6.6-DISPATCH-RULE.md`.
- **P1:** `1902c6b3f0afb89b4bbc872d00c638f04144cbf7`.
- **PLANS2:** `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9`.
- **PLAN_BASE:** `243e6964c3c26d0f849f131fe564819d1ce3327d` (HEAD at the start of Task 1, the 66-04 SUMMARY commit).
- **66-05-PLAN.md sha256:** `5e5ae0f93a83cd4ed7e1a63380b7c04cd75bb0d96adaf77bb12924b70776913e`.
- **Ancestry:** `git rev-list HEAD | grep -cx "$PLANS2"` printed 1, and `git rev-list "$PLANS2" | grep -cx "$P1"` printed 1.
  `git log --format=%s "$PLANS2..HEAD" -- . ':!.planning'` printed exactly one line:
  `fix(66-04): F7a + F8a in test_demo1a_profile_boundaries (DRED-01, R66-C07, R66-C08, R66-P02)`.
- **C66-V:** `e34cb82caccd847f8db71bed2c87dd6c34aec3e2`. The subject is `fix(66-05): F14a binds the v6.2 packet's code
  section to packet_commit() (DRED-01, R66-C14, R66-C15, R66-P03, R66-P04)`.

## Ruling map (verbatim from 66-RULINGS-CHECKPOINT.md, C66-R `6c05dee9f0187bb039280de67b20c77cc0637ef5`, and 66-RULINGS-EXECUTE.md)

- **R66-C14 -> F14a** (`test_the_committed_packet_is_the_render_of_the_committed_inputs`). Selected (verbatim): "Fix F14a
  (Recommended)".
- **R66-C15 -> F14a** (`test_the_committed_packet_passes_every_sweep`). Selected (verbatim): "Fix F14a (Recommended)".
- **R66-P03 -> `tests/test_v62_closing_packet.py`** ("Permit exactly the F14a sweep change (WOUT P01's path, kind packet,
  edits []), superseding R64-03 for Phase 66."). Selected (verbatim): "Permit (Recommended)".
- **R66-P04 -> `tests/v62_closing_packet.py`** ("Permit exactly the F14a render change, superseding R64-03 for Phase
  66."). Selected (verbatim): "Permit (Recommended)".
- **R66-E5 -> the real-tree whole-file run.** Selected (verbatim): "Pin #14 + E-line audit (Recommended)". The plan
  requires #14 PASSED in the real tree, in a run holding the whole sweep file, or a STOP. It was PASSED (below).
- R64-03 is superseded for Phase 66 only, and only by R66-P03 and R66-P04. D64-10 held: the packet under
  `.planning/phases/55-*` is byte-unchanged (`PACKET_SAME`, packet porcelain 0).
- **Agent pick (not a ruling):** the set-v composition (the six files of `#### EXACT set-v`) is the planner's, copied
  by extraction, not chosen here.
- **Agent pick (not a ruling):** render-first apply order (the plan's order).
- **Agent reading (not a ruling):** existing tests in set-v may read the sibling clone read-only, as every suite run
  does (R66-07, 66-04 § Common additions). No command named it and no script opens it (`NO_EMS_TOKEN`).

## Task 1

### Extraction

The BOOTSTRAP block was copied with the Write tool. Its sha256 is
`8b1c9235273693dba048c5c17005fd92a7e4b41d553a7b2c4cb252fa9f9851c1`, which equals the heading. All four `EXTRACTED`
lines equal the pre-registered digests (the extraction rewrote the 66-04 scratch copies of judge and apply with
identical bytes; their sha256 matched before and after):

```text
EXTRACTED 66-05-gate.py 4c5091f4c7029bb1bc8d3f892f9f07d75beca1c75d0466ea8c87cf27f0a932b1
EXTRACTED 66-04-judge.py 21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84
EXTRACTED 66-04-apply.py 9573974b347579211e6afb826ed778e3b31333fc17e0a5cfba9ffd0122ef5630
EXTRACTED 66-05-set-v.txt f0ba6cadebc4e4a4670a5e66d39a4c795637bd5e3bff18a86bfb401cd55e3ace
```

### Gate output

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
PLANS 20
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

### Before facts (all equal to the pre-registered P1 values)

Measured by the scratch helper `66-05-facts.py` (bytes, sha256, lines holding `subprocess`, CR bytes, lines over 100
columns):

```text
FACT tests/test_v62_closing_packet.py 64016 fb40391dcc97157568b37607aac70ebc5162b2e55672f1ed8acc6a97fb535d35 subprocess 4 cr 0 over100 0
FACT tests/v62_closing_packet.py 79892 479519133329f3e8f21aa7a81776f540508becd6577ac94ba2e58f4cf74a18aa subprocess 0 cr 0 over100 0
```

### Apply output (render first, then the sweep)

```text
SINGLE F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLIED F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLY_OK
```

```text
SINGLE F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLIED F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLY_OK
```

The resulting change (`git show --format= -U0 HEAD`), one line in each file:

```text
tests/test_v62_closing_packet.py @@ -1349 +1349 @@
-    assert p.packet_problems(text, inputs=inputs) == []
+    assert p.packet_problems(text, inputs=inputs, commit=p.packet_commit()) == []
tests/v62_closing_packet.py @@ -1736 +1736 @@
-        render_code_section(),
+        render_code_section(packet_commit(root)),
```

### After facts

- `ruff check tests/v62_closing_packet.py tests/test_v62_closing_packet.py` printed "All checks passed!", `RUFF_EXIT=0`.

```text
FACT tests/test_v62_closing_packet.py 64042 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04 subprocess 4 cr 0 over100 0
FACT tests/v62_closing_packet.py 79911 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18 subprocess 0 cr 0 over100 0
```

### Real-tree run R=v (set-v, 6 files, the whole sweep file)

- **Process check:** 0 (`66-05-v-procs.txt`).
- **Command:** `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <set-v files>`, run in the
  background and unpiped. No basetemp option.
- **Exit:** `PYTEST_EXIT=0`.
- **Last line:** `166 passed in 733.50s (0:12:13)`. 166 `PASSED` lines.
- **`FAILED`/`ERROR` lines:** 0.
- **Output sha256:** `9b2517859069dcb6971448b74b6efb5fda598acdac98d7939d933b2e1677b349` (`66-05-v-out.txt`).
- **The five named nodes (each count 1):**
  - `PASSED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs` (#14)
  - `PASSED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep` (#15)
  - `PASSED tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet` (R66-E3)
  - `PASSED tests/test_v62_closing_packet.py::test_the_disclosures_are_present` (R66-E3)
  - `PASSED tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways` (R66-E3)

### Judge output (full, CR stripped; sha256 `72aa317cfe48754219902f5813432420f3375692efa26a5a509f457c9aba29e6`)

Command: `66-04-judge.py real 66-05-set-v.txt 66-05-v-out.txt --flip <#14> --flip <#15> --new-node
tests/test_ems_v2_output_regen.py::test_the_admission_chain_is_load_bearing`.

```text
SUMMARY 166 passed in 733.50s (0:12:13)
NODES BASE65 165 RUN 166 NEW 1 FLIPS 2 DESELECTED 0
REAL_OK
```

No `DIFF` line.

### Packet and WOUT

- `git ls-files -s -- '.planning/phases/55-*' | sha256sum` equals the before file
  (`9d6dd36b202e28b4fde0a7a96c2bebf53ad75285a91281d256bc6a9b5727ded0`): `PACKET_SAME`.
- `git status --porcelain -- '.planning/phases/55-*'` printed nothing (0 lines).
- `64-WOUT-EDITS.json` sha256 `9a2ffda67898f292838fece74a47582e58a2dff1cf41d1db3b0c2c5981cfeb68` equals the before file:
  `WOUT_SAME`.

### C66-V

- `e34cb82caccd847f8db71bed2c87dd6c34aec3e2`. `git show --name-status --format= HEAD` printed exactly:

```text
M	tests/test_v62_closing_packet.py
M	tests/v62_closing_packet.py
```

- `git show HEAD:tests/v62_closing_packet.py | sha256sum` gave
  `16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18`, and `git show HEAD:tests/test_v62_closing_packet.py
  | sha256sum` gave `3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04`. Both equal the tree files.
- Since PLAN_BASE there is exactly 1 `fix(66-05):` commit. Porcelain count after the commit: 268.

## Task 2: snapshots and delta checks

- **Snapshot pairs (`-before` / `-after`):** all six `cmp` equal (porc, count, diff, srctests, srcdiff, refs).
  - That gives `SRCTESTS_SAME`, `SRCDIFF_SAME` and `REFS_SAME`, with no `WORKTREE_CHANGED`.
  - Porcelain count: 268 before and 268 after. There are 16 src/tests lines, and 292 lines with `-uall`.
- **`NO_EMS_TOKEN`:** `grep -c '\.\./ems'` printed 0 for every `66-05-*.py` in SCRATCH (extract, gate, facts, append)
  and for `66-04-judge.py` and `66-04-apply.py`.
- **Paths changed outside `.planning/`:** `git diff --name-only "$PLAN_BASE" HEAD -- . ':!.planning'` printed only
  `tests/test_v62_closing_packet.py` and `tests/v62_closing_packet.py`.
- **Tracking files:** `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` were not touched. No
  `state.*`, `roadmap.*`, `requirements.*` or `phase.*` helper was called.

## Deviations from Plan

None. The plan was executed exactly as written. No STOP condition arose. The only additions are scratch helpers outside
the repository: `66-05-env.sh` and `66-05-snap.sh` (the variables and the six snapshots), `66-05-facts.py` (the
before/after facts), and `66-05-append.py` (appends the scripts below). None of them edits the repository except the
append into this SUMMARY.

## Scripts

`66-04-judge.py` sha256 `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` and `66-04-apply.py` sha256
`9573974b347579211e6afb826ed778e3b31333fc17e0a5cfba9ffd0122ef5630`. Their full text is in 66-04-SUMMARY.md.

## Scripts (appended from their own bytes)

### 66-05-extract.py

sha256 `8b1c9235273693dba048c5c17005fd92a7e4b41d553a7b2c4cb252fa9f9851c1`, 1332 bytes.

````python
"""66-05 extraction (66-01 Common additions convention): reads the named Phase 66 PLAN files as
bytes and writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {
    "gate": ("66-05", "66-05-gate.py"),
    "judge": ("66-04", "66-04-judge.py"),
    "apply": ("66-04", "66-04-apply.py"),
    "set-v": ("66-05", "66-05-set-v.txt"),
}


def exact(plan, name):
    lines = (PH66 / f"{plan}-PLAN.md").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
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
    plan, fname = FILES[name]
    data = exact(plan, name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / fname
    out.write_bytes(data)
    print("EXTRACTED", fname, hashlib.sha256(out.read_bytes()).hexdigest())
````

### 66-05-gate.py

sha256 `4c5091f4c7029bb1bc8d3f892f9f07d75beca1c75d0466ea8c87cf27f0a932b1`, 1630 bytes.

````python
"""66-05 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-05-PLAN.md"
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
````
