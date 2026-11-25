---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 07
subsystem: governance (WOUT-01 apply; WREG-01 real-tree judge)
tags: [apply, WOUT-01, WREG-01, D64-07, R64-01, R64-03, R64-04, R64-06]
requires: [64-06]
provides: [C64-A1..C64-A6, 64-APPLY-RESULT.md]
key-files:
  created:
    - docs/ems_v2/ems_v2_run_service_package_golden.json
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-APPLY-RESULT.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-07-SUMMARY.md
  modified:
    - docs/run_service/TERMINAL_RECORD_GOLDEN.json
    - tests/test_run_service_entry.py
    - tests/test_run_service_entry_sources.py
    - tests/test_run_service_replay.py
    - tests/test_run_service_resume.py
    - tests/test_run_service_retained_gaps.py
    - tests/test_run_service_crash_matrix.py
    - tests/test_run_service_retained_seal.py
    - tests/test_run_service_command.py
    - tests/test_run_service_retained_recovery.py
    - tests/test_run_service_retained_entry.py
    - tests/test_run_service_duplicate.py
    - tests/test_run_service_ledger.py
    - tests/test_run_service_retained_gaps_two.py
requirements: [WOUT-01, WREG-01]
completed: 2026-11-24
---

# Phase 64 Plan 07: Apply the WOUT-01 rulings, then judge the real tree -- Summary

The committed script's `--apply` wrote the 21 admitted ids (W01..W14 Accept, N01..N07 Rewrite), and nothing else, in
six commits, one per ruling batch. P01 (`Keep old`) was not written. A real-tree run of the 98 carried nodes, the 7 N
nodes and the phase set read `3 failed, 468 passed`. The judge read `JUDGE_OK`: the only reds are the two P01 nodes
and the F2 partition node, exactly as the rulings imply. CHECK64 read `PROBLEMS 0` after every commit, including
D11.complete once 64-APPLY-RESULT.md was committed.

## Dispatch

Executor plan, governed by `.planning/v6.5-DISPATCH-RULE.md`. Writes stayed inside the permitted paths: 15 outputs,
written only by `--apply`, plus 64-APPLY-RESULT.md and this SUMMARY.

- P0: `065d493be482a22c505c8203153b5ad3bcedc119`
- PLAN_BASE: `2856998374199fc22ebbbab71e22bf9cfe9e6915` (measured at the start of Task 1, equal to the dispatch value)
- Start figures: porcelain 268, `-uall` 292, `git diff | sha256sum` `d84eeab9...8e62`. All equal to the dispatch.
- Rulings record at HEAD: sha256 `2dfe73cf4e8ff70cbaefd987ea234c267a1ab50a5dc76c0b8762cb30bd319ce3`. I checked the ids
  each rulings commit added against the dispatch's admitted sets (`git show <commit> -- 64-WOUT-RULINGS.md`), and all
  six sets match.

## Task 1 -- apply commits

For every batch: `./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <SCRATCH>/64-07-work-<k>
--apply <ids>` gave `APPLY_EXIT=0`. After each apply, `git status --porcelain -uall` differed from the before-snapshot
only by the batch's paths. Ruff on the edited `.py` files gave `All checks passed!`, and the line-length gate gave
`8 passed`. After each commit, `git show --name-status --format= HEAD` held exactly the batch's paths, and CHECK64
`--end HEAD` gave `END_EXIT=0`, `PLANS 28`, `INFO D11.complete not yet applicable`, `PROBLEMS 0`.

| Commit | Ids | Ruled in | Paths |
|---|---|---|---|
| C64-A1 `0726c0d32862b8574c8e3bde32c5241cb7919321` | W01 W02 W03 W04 | `fe5497038f` | A `docs/ems_v2/ems_v2_run_service_package_golden.json`; M `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `tests/test_run_service_entry.py`, `tests/test_run_service_replay.py` |
| C64-A2 `3450876fe722e4a895527348876a2d82b163b694` | W05 W06 W07 W08 | `436410322d` | M `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_resume.py`, `tests/test_run_service_retained_gaps.py`, `tests/test_run_service_retained_seal.py` |
| C64-A3 `04acb9bf12ec10a6133a4bb4a544a70e9a2baf3c` | W09 W10 W11 W12 | `a763311ef8` | M `tests/test_run_service_command.py` (numstat `5 5`, R64-04), `tests/test_run_service_duplicate.py`, `tests/test_run_service_retained_entry.py`, `tests/test_run_service_retained_recovery.py` |
| C64-A4 `3352155ddf060b945bb90b13ca6c578f7af9caa4` | W13 W14 N01 | `f1138531ec` | M `tests/test_run_service_entry.py`, `tests/test_run_service_ledger.py`, `tests/test_run_service_retained_gaps_two.py` |
| C64-A5 `a74ba11372830d6c3ecbf31f5bd552474f42b581` | N02 N03 N04 N05 | `1f9f773b3b` | M `tests/test_run_service_entry_sources.py` |
| C64-A6 `30c97d15ebc34e7c2aee33f1384142817215fb9a` | N06 N07 | `6392f7550d` | M `tests/test_run_service_replay.py`, `tests/test_run_service_resume.py` |

P01 (`Keep old`) was not applied, and no P01 path was touched.

Task 1 `<automated>` verify, as written:

```text
6
END_EXIT=0
PROBLEMS 0
PROTECTED_UNCHANGED
All checks passed!
RUFF_EXIT=0
```

## Task 2 -- real-tree judge

- Judge run (background, unpiped): `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock
  <99 node ids> <the 18 files of the plan>`. The node ids are the 98 carried plus the 7 N nodes; 6 of the N nodes are
  also among the 98, which leaves 99 unique ids.
  - Summary line: `3 failed, 468 passed in 394.75s (0:06:34)`, `PYTEST_EXIT=1`.
  - The 471 outcome lines cover 449 unique nodes. 22 nodes ran twice, given both by node id and through their file,
    and both runs of each agree: the judge would print MISMATCH for a mixed set.
- Reds, all expected:
  - `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`: P01, `Keep
    old` (R64-03), carried.
  - `tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep`: P01, `Keep old` (R64-03),
    carried.
  - `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`: F2,
    carried.
- Judge: combination `B` (all W + all N, the measured probe B), so nothing is UNMEASURED. `JUDGE_EXIT=0`, `CUT` count 0,
  449 `OK` lines, last line `JUDGE_OK`. All 98 carried nodes and all 7 N nodes PASSED. N07, which W01 and W03 turn red,
  is cleared by its admitted rewrite and PASSED.
- `PASSED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` (1) and
  `PASSED ...::test_the_regeneration_does_not_depend_on_the_helper_modules_edits` (1). `tests/test_run_service_pins.py`:
  9 PASSED, none failed.
- Real tree, not the clone: `tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run` PASSED
  and `tests/test_run_service_retained.py::test_verify_returns_the_set_view` PASSED. The 64-04 off-tree ERRORs on
  these two nodes were clone artifacts, as the dispatch stated.
- WREG-PIN: commit form (BASE..HEAD) exit 0; worktree form exit 0.
- 64-APPLY-RESULT.md was written by `$SCRATCH/64-07-result.py` from the saved files (52269 B), then committed alone as
  `f4620eebcf8d6e5baf8cfe7fc0fcfedf0be31931` (name-status `A` of that one path). CHECK64 `--end HEAD` then read
  `END_EXIT=0`, `PLANS 28`, `PROBLEMS 0`. The `INFO D11.complete not yet applicable` line is gone, so D11.complete was
  enforced and held.

Task 2 `<automated>` verify, run before this SUMMARY existed (the SUMMARY-sha grep and the `cmp` legs are re-run after
this commit and reported to the orchestrator):

```text
PYTEST_EXIT=1
3 failed, 468 passed in 394.75s (0:06:34)
JSELF_EXIT=0
JUDGE SELF-TEST 3/3
JUDGE_EXIT=0
0
grep: .../64-07-SUMMARY.md: No such file or directory
JUDGE_OK
1
1
9
WREG_PIN_OK
1
PROBLEMS 0
```

## Open item, NOT ruled (carried; no agent decision)

N07's `Rewrite` rules only the rewrite diff `320119a5...1952` (R64-06). The developer did not rule whether a verify
over miscited, unbound applicability records that seals SEALED is acceptable. That question is carried to the
milestone audit as a named open item. The N02..N05 test name still says "masked"; a rename was not asked.

## Deviations

1. **[Dispatch] Windows path form.** Python's `--work` arguments and the paths inside the scratch scripts use
   `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`
   instead of `/c/...`, as the dispatch directs.
2. **[Hygiene] Stray `/tmp/x`.** The first porcelain diff command also redirected `git status --porcelain -uall` into
   `/tmp/x`, which is outside the repository and outside SCRATCH. I deleted it in the next command. It held only
   porcelain text and nothing read it.
3. **[Record] Duplicate node runs.** The plan's command names nodes and also their files, so pytest ran 22 nodes twice.
   The judge merges the outcome sets per node, and they agree.

No STOP. No hand-revert was needed. No path outside the permitted list was written, and STATE.md, ROADMAP.md and
REQUIREMENTS.md are untouched.

## Enforcing scratch scripts (64-01 § Common)

Helper scripts:
- `$SCRATCH/64-07-table.py`, sha256 `343b787cf239e334ec991391f71316f24607222aaf3af499666a7f34cbd60dbe`. It printed the
  edits table and captured the before-bytes; it is not an enforcing check.
- `$SCRATCH/64-07-result.py`, sha256 `9d2260b4feb0fdf49bd35f0170bc8b06cce9a030b768e59161007df07525d4ca`. It writes
  64-APPLY-RESULT.md, and refuses unless the verdict is JUDGE_OK and both REGEN PASSED lines are present.

`$SCRATCH/64-07-judge.py`, sha256 `cb422c0808b7faae0f4dbe06f14da43715a031f202c8c0805288b40141ec27ff`:

```python
"""Scratch (64-07 Task 2): the real-tree judge.

Computes, from the committed rulings record and edits table at HEAD, the expected outcome of every
node of the 64-07 judge run, and compares node by node with a pytest `-q -rA` output.

  ./.venv/Scripts/python.exe -B <this file> --nodes <file>   write the carried + N node ids, one per line
  ./.venv/Scripts/python.exe -B <this file> <pytest output>  judge (JUDGE_OK, exit 0; else exit 1)
  ./.venv/Scripts/python.exe -B <this file> --self-test      prove the CUT sub-rule in memory

Expected outcomes (64-07 Task 2):
- a carried node (R63-02, 98) is PASSED iff every question whose `nodes` lists it is admitted, else FAILED;
- a node in an admitted id's `turns_red` is FAILED unless an admitted N rewrite lists it in `nodes`;
- P01's two nodes FAILED (R64-03 Keep old); a P01 `Stop` means this plan never runs (refused here);
- the carried F2 partition node FAILED; every other node PASSED.
If the admitted combination is neither probe A (all W, no N) nor probe B (all W + all N), every node a
question names is UNMEASURED. If the rule's expectation for a per-node-table row differs from the probe
column of the measured combination, that node is UNMEASURED too. UNMEASURED is a STOP, never a guess.

CUT sub-rule (before judging): the output (CR stripped) must end with pytest's final summary line, and
every expected node (98 carried, 7 N, 2 P01) must have its own -rA outcome line; else `CUT ...`, exit 1.
"""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
PH63 = ".planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate"
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
CARRIED_SHA = "69647bf179bd5967c5565e4bd1384379ec8dfd47ee2244f2be4d202700eefdf4"
F2 = "tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor"
W_IDS = [f"W{k:02d}" for k in range(1, 15)]
N_IDS = [f"N{k:02d}" for k in range(1, 8)]
ALL_IDS = W_IDS + ["P01"] + N_IDS
LABELS = {"W": {"Accept", "Keep old", "Stop"}, "P": {"Keep old", "Stop"}, "N": {"Rewrite", "Keep red", "Stop"}}
ADMITTING = {"Accept", "Rewrite"}
SUMMARY_RE = re.compile(r"^(=+ )?\d+ (passed|failed|errors?|skipped|deselected|xfailed|xpassed|warnings?)\b"
                        r".* in [0-9.]+s( \([0-9:]+\))?( =+)?$")
OUTCOME_RE = re.compile(r"^(PASSED|FAILED|ERROR|XFAIL|XPASS) (.+)$")


def head_text(path: str) -> str:
    raw = subprocess.run(["git", "show", f"HEAD:{path}"], capture_output=True, check=True, cwd=ROOT).stdout
    return raw.decode("utf-8")


def carried_nodes() -> list[str]:
    text = head_text(f"{PH63}/63-04-PLAN.md")
    start = text.index("\n## R63-02 carried red list (98 nodes)\n")
    end = text.index("\n## ", start + 5)
    lines = [x[3:-1] for x in text[start:end].split("\n") if x.startswith("- `") and x.endswith("`")]
    blob = ("\n".join(lines) + "\n").encode("utf-8")
    sha = hashlib.sha256(blob).hexdigest()
    assert sha == CARRIED_SHA and len(lines) == 98 and len(blob) == 10586, (sha, len(lines), len(blob))
    return lines


def selections() -> dict[str, str]:
    text = head_text(f"{PH64}/64-WOUT-RULINGS.md")
    found: dict[str, str] = {}
    current = None
    for line in text.split("\n"):
        m = re.match(r"^## ([WPN]\d\d) -- ", line)
        if m:
            current = m.group(1)
            assert current not in found, f"{current} recorded twice"
            continue
        if line.startswith("**Option selected (verbatim):**"):
            assert current is not None, line
            value = line[len("**Option selected (verbatim):**"):].strip()
            assert value != "Not ruled.", f"{current} not ruled: this plan does not run"
            assert value.startswith('"') and value.endswith('"'), (current, value)
            label = value[1:-1].removesuffix(" (Recommended)")
            assert label in LABELS[current[0]], (current, label)
            assert label != "Stop", f"{current} ruled Stop: this plan does not run"
            found[current] = label
            current = None
    assert sorted(found) == sorted(ALL_IDS), sorted(found)
    return found


def table() -> dict[str, dict]:
    data = json.loads(head_text(f"{PH64}/64-WOUT-EDITS.json"))
    return {q["id"]: q for q in data["questions"]}


def probe_table() -> dict[str, tuple[str, str]]:
    text = head_text(f"{PH64}/64-WOUT-PROBE.md")
    start = text.index("\n## Per-node table\n")
    end = text.index("\n## ", start + 5)
    rows = {}
    for line in text[start:end].split("\n"):
        m = re.match(r"^\| `([^`]+)` \| (PASSED|FAILED|ERROR) \| (PASSED|FAILED|ERROR) \|", line)
        if m:
            rows[m.group(1)] = (m.group(2), m.group(3))
    return rows


def expectations() -> dict:
    carried = carried_nodes()
    picks = selections()
    tab = table()
    admitted = {q for q, label in picks.items() if label in ADMITTING}
    n_nodes = [n for q in N_IDS for n in tab[q]["nodes"]]
    p01_nodes = list(tab["P01"]["nodes"])
    assert len(n_nodes) == 7 and len(p01_nodes) == 2, (n_nodes, p01_nodes)
    combo_a = set(W_IDS)
    combo_b = set(W_IDS) | set(N_IDS)
    measured_combo = "B" if admitted == combo_b else "A" if admitted == combo_a else None
    named = {n for q in tab.values() for n in q["nodes"] + q["turns_red"]}
    expected: dict[str, str] = {}
    unmeasured: set[str] = set()
    for node in carried:
        listers = [q for q, e in tab.items() if node in e["nodes"]]
        expected[node] = "PASSED" if all(q in admitted for q in listers) else "FAILED"
    for qid in sorted(admitted):
        for node in tab[qid]["turns_red"]:
            cleared = any(node in tab[n]["nodes"] for n in N_IDS if n in admitted)
            expected[node] = "PASSED" if cleared else "FAILED"
    for node in n_nodes:
        if node not in expected:
            qid = next(q for q in N_IDS if node in tab[q]["nodes"])
            expected[node] = "PASSED" if qid in admitted else "FAILED"
    for node in p01_nodes:
        expected[node] = "FAILED"
    expected[F2] = "FAILED"
    if measured_combo is None:
        unmeasured |= named
    else:
        column = 0 if measured_combo == "A" else 1
        for node, cols in probe_table().items():
            if node in expected and expected[node] != cols[column]:
                unmeasured.add(node)
    must_see = set(carried) | set(n_nodes) | set(p01_nodes)
    return {"carried": carried, "n_nodes": n_nodes, "p01_nodes": p01_nodes, "expected": expected,
            "unmeasured": unmeasured, "must_see": must_see, "admitted": admitted, "picks": picks,
            "combo": measured_combo}


def parse(text: str) -> tuple[list[str], dict[str, set[str]]]:
    lines = [x.rstrip("\r") for x in text.replace("\r\n", "\n").split("\n")]
    measured: dict[str, set[str]] = {}
    for line in lines:
        m = OUTCOME_RE.match(line)
        if m:
            node = m.group(2).split(" - ", 1)[0].strip()
            measured.setdefault(node, set()).add(m.group(1))
    return lines, measured


def judge(text: str, exp: dict) -> tuple[list[str], int]:
    lines, measured = parse(text)
    nonempty = [x for x in lines if x.strip()]
    out: list[str] = []
    if not nonempty or not SUMMARY_RE.match(nonempty[-1].strip()):
        return ["CUT no summary line"], 1
    missing = sorted(n for n in exp["must_see"] if n not in measured)
    if missing:
        return [f"CUT missing {n}" for n in missing], 1
    problems = []
    for node in sorted(set(measured) | set(exp["expected"])):
        want = exp["expected"].get(node, "PASSED")
        got_set = measured.get(node)
        if node in exp["unmeasured"]:
            problems.append(f"UNMEASURED {node}")
            continue
        if got_set is None:
            continue  # an expected-PASSED "other" node not in this run
        got = "PASSED" if got_set == {"PASSED"} else "+".join(sorted(got_set))
        if want == "FAILED" and got_set & {"FAILED", "ERROR"} and "PASSED" not in got_set:
            out.append(f"OK {node} FAILED")
            continue
        if got != want:
            problems.append(f"MISMATCH {node} expected {want} measured {got}")
        else:
            out.append(f"OK {node} {got}")
    if problems:
        return out + problems, 1
    return out + [f"SUMMARY {nonempty[-1].strip()}", "JUDGE_OK"], 0


def synthetic(exp: dict) -> str:
    lines = ["....F", "=========================== short test summary info ============================"]
    nodes = sorted(exp["must_see"] | set(exp["expected"]) | {"tests/test_other.py::test_other"})
    fails = 0
    for node in nodes:
        want = exp["expected"].get(node, "PASSED")
        if want == "FAILED":
            fails += 1
            lines.append(f"FAILED {node} - AssertionError: synthetic")
        else:
            lines.append(f"PASSED {node}")
    lines.append(f"{fails} failed, {len(nodes) - fails} passed in 1.00s")
    return "\r\n".join(lines) + "\r\n"


def self_test() -> int:
    exp = expectations()
    exp = dict(exp, unmeasured=set())  # the CUT sub-rule is under test, not the combination
    good = synthetic(exp)
    no_summary = "\n".join(good.replace("\r\n", "\n").rstrip("\n").split("\n")[:-1]) + "\n"
    dropped = sorted(exp["must_see"])[0]
    no_node = "\n".join(x for x in good.replace("\r\n", "\n").split("\n")
                        if not x.split(" - ")[0].endswith(" " + dropped))
    passed = 0
    for name, text, want_exit, want_line in (
        ("untouched", good, 0, "JUDGE_OK"),
        ("summary line removed", no_summary, 1, "CUT no summary line"),
        ("expected node removed", no_node, 1, f"CUT missing {dropped}"),
    ):
        lines, code = judge(text, exp)
        ok = code == want_exit and want_line in lines
        print(f"SELF {name}: exit {code} last {lines[-1]!r} -> {'ok' if ok else 'WRONG'}")
        passed += ok
    print(f"JUDGE SELF-TEST {passed}/3")
    return 0 if passed == 3 else 1


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        return self_test()
    exp = expectations()
    if len(argv) == 2 and argv[0] == "--nodes":
        ordered = list(dict.fromkeys(exp["carried"] + exp["n_nodes"]))
        Path(argv[1]).write_bytes(("\n".join(ordered) + "\n").encode("utf-8"))
        print(f"NODES {len(ordered)} combo {exp['combo']} admitted {sorted(exp['admitted'])}")
        return 0
    if len(argv) != 1:
        print(__doc__)
        return 2
    print(f"COMBO {exp['combo']} admitted {len(exp['admitted'])}: {' '.join(sorted(exp['admitted']))}")
    print(f"NOT ADMITTED: {' '.join(sorted(set(ALL_IDS) - exp['admitted']))}")
    print(f"EXPECTED FAILED: {' '.join(sorted(n for n, v in exp['expected'].items() if v == 'FAILED'))}")
    lines, code = judge(Path(argv[0]).read_bytes().decode("utf-8"), exp)
    for line in lines:
        print(line)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

Self-test output (`$SCRATCH/64-07-judge-self.txt`):

```text
SELF untouched: exit 0 last 'JUDGE_OK' -> ok
SELF summary line removed: exit 1 last 'CUT no summary line' -> ok
SELF expected node removed: exit 1 last 'CUT missing tests/test_run_service_command.py::test_every_bound_file_check_has_exactly_one_leg' -> ok
JUDGE SELF-TEST 3/3
```

`$SCRATCH/64-07-result.py`, sha256 `9d2260b4feb0fdf49bd35f0170bc8b06cce9a030b768e59161007df07525d4ca`:

```python
"""Scratch (64-07 Task 2): write 64-APPLY-RESULT.md from the saved files, by script (UTF-8, LF).

Refuses (exit 1, nothing written) unless the verdict ends JUDGE_OK and the judge output holds the
determinism-test PASSED line."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
S = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
PLAN_BASE = "2856998374199fc22ebbbab71e22bf9cfe9e6915"
RULED_IN = {1: "fe5497038f", 2: "436410322d", 3: "a763311ef8", 4: "f1138531ec", 5: "1f9f773b3b", 6: "6392f7550d"}
DET = "PASSED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration"
HELPER = "PASSED tests/test_ems_v2_output_regen.py::test_the_regeneration_does_not_depend_on_the_helper_modules_edits"


def read(name: str) -> str:
    return (S / name).read_bytes().decode("utf-8").replace("\r\n", "\n")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, check=True, cwd=ROOT).stdout.decode("utf-8")


verdict = read("64-07-verdict.txt").rstrip("\n").split("\n")
judge_out = read("64-07-judge-out.txt").split("\n")
if verdict[-1] != "JUDGE_OK" or DET not in judge_out or HELPER not in judge_out:
    print("refused: verdict not JUDGE_OK or a REGEN PASSED line is missing")
    sys.exit(1)
summary = [x for x in judge_out if x.strip()][-1].strip()
commits = []
for line in git("log", "--reverse", "--format=%H%x09%s", f"{PLAN_BASE}..HEAD").strip().split("\n"):
    sha, subject = line.split("\t", 1)
    m = re.search(r"apply WOUT-01 batch (\d)", subject)
    if m:
        paths = git("show", "--name-status", "--format=", sha).strip().split("\n")
        commits.append((int(m.group(1)), sha, subject, paths))
assert [k for k, *_ in commits] == [1, 2, 3, 4, 5, 6], commits

out = ["# Phase 64 -- apply result (64-07)", "",
       "**Status.** Agent-written by the 64-07 executor, by script from saved files. It rules on nothing: the",
       "rulings are the developer's, in `64-WOUT-RULINGS.md` (sha256 `2dfe73cf4e8ff70cbaefd987ea234c267a1ab50a5dc76c0b8762cb30bd319ce3`).",
       "Every output below was written only by `tests/test_ems_v2_output_regen.py --apply`.", "",
       f"- PLAN_BASE: `{PLAN_BASE}`", "",
       "## Apply commits", "",
       "| Commit | Batch | Ruled in | Subject | Paths (name-status) |", "|---|---|---|---|---|"]
for k, sha, subject, paths in commits:
    cell = "<br>".join(f"`{p}`" for p in paths)
    out.append(f"| C64-A{k} `{sha}` | {k} | `{RULED_IN[k]}` | {subject} | {cell} |")
out += ["", "## Admitted and not admitted", "",
        "- Admitted (21): W01 W02 W03 W04 W05 W06 W07 W08 W09 W10 W11 W12 W13 W14 N01 N02 N03 N04 N05 N06 N07.",
        "- Not admitted: P01 (`Keep old`, R64-03): nothing written; its 2 nodes stay red, carried.",
        "- Open, NOT ruled: N07's `Rewrite` rules only the rewrite diff `320119a5...`; whether a verify over",
        "  miscited, unbound applicability records sealing SEALED is acceptable was not ruled. Carried.", "",
        "## Judge run (real tree)", "",
        f"- pytest summary line: `{summary}`",
        f"- exit file: `{read('64-07-judge-exit.txt').strip()}`",
        f"- `{DET}`",
        f"- `{HELPER}`", "",
        "### Judge verdict (`64-07-judge.py`, per node)", "", "```text"]
out += verdict
out += ["```", "", "## CHECK64 after the last apply commit (`--end HEAD`)", "", "```text"]
out += read("64-07-end1.txt").rstrip("\n").split("\n")
out += ["```", "", "## WREG-PIN (64-01 § Common SC5 command)", "", "```text"]
out += read("64-07-wregpin.txt").rstrip("\n").split("\n")
out += ["```", ""]
target = ROOT / PH64 / "64-APPLY-RESULT.md"
target.write_bytes("\n".join(out).encode("utf-8"))
print(f"wrote {target} ({len(chr(10).join(out).encode('utf-8'))} B)")
```

## Self-Check: PASSED

- All six apply commits, `f4620eebcf` and the 15 output paths are present at HEAD. Each name-status matched its batch.
- The two fenced blocks above are checked byte for byte against the scratch files before this SUMMARY is committed.
