---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
plan: 02
subsystem: governance / DREG-01 baseline pre-registration
tags: [DREG-01, D65-08, D65-09, pre-registration, classifier]
requires: [65-01 (C66-1 dispatch rule and check)]
provides: [65-WREG-EXPECTED.txt (EV65-E), 65-WREG-CLASSIFY.py.txt (EV65-K)]
affects: [65-03 (baseline shard run classifies against EV65-E with EV65-K)]
tech-stack:
  added: []
  patterns: [expected set written by script from measurement, classifier copied with asserted single replacements]
key-files:
  created:
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-EXPECTED.txt
    - .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-CLASSIFY.py.txt
  modified: []
decisions:
  - "Agent pick (orchestrator default, not a ruling): two EXP65 header lines adapted to the 65-01 rename ruling (the BY CONSTRUCTION and WATCH lines); all other header text as the plan fixes it"
metrics:
  completed: 2026-11-26
  tasks: 2
  files: 3
---

# Phase 65 Plan 02: DREG-01 pre-registration (expected set + classifier copy) Summary

The DREG-01 expected set (15 F641 reds as PRIOR, the eight 64.1 NAMED nodes, measured COLLECTED
57,1534,1627,1498,1305,3374 / WHOLE 9395) and a classifier copy of CLASS641 pinned to it were each
committed alone before shard 1. The classifier rules on nothing.

Governing rule: `.planning/v6.6-DISPATCH-RULE.md`, including its `## Amendment -- check file renamed
(developer ruling, 2026-11-26)`. CHECK66 is `.planning/v6.6-DISPATCH-CHECK.py.txt`.

## Commits

| Record | Hash | Path (only one per commit) |
|--------|------|----------------------------|
| EV65-E | `389f0992e1218c7b3e44a0777e60dd40dbd8bb58` | `A .planning/phases/65-.../65-WREG-EXPECTED.txt` |
| EV65-K | `29920e2f7f66565168dc1ee86b805aa3b66ca302` | `A .planning/phases/65-.../65-WREG-CLASSIFY.py.txt` |
| SUMMARY | this commit | `65-02-SUMMARY.md` |

PLAN_BASE = HEAD at dispatch = `332b229740493d5811a742a91d8588a41bad2316`; P0
`deabeb3f2fa2a8170391b39dafcb44b778bd2021` is an ancestor (`git rev-list HEAD | grep -cx "$P0"` printed 1).

## Dispatch gate

- `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` at PLAN_BASE: `PLANS 5`, last line
  `PROBLEMS 0` (exit 0). Re-run after EV65-K: `PROBLEMS 0`.
- `git diff --name-only fdd84a4be90902d9365e6bfad4857f6ca974ddb8 HEAD -- . ':!.planning' | wc -l` = 0 at
  PLAN_BASE and after EV65-E.

## Task 1: collection and EXP65

- Collection: `./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock`, background,
  unpiped; `PYTEST_EXIT=0`; `9395 tests collected`.
- `65-02-expected.py`: `EXPECTED_EXIT=0`; 8 `ADDED`, 0 `REMOVED`; last line `EXPECTED_OK`.
- ADDED (exactly the eight 64.1 NAMED nodes):
  - `tests/test_ems_v2_output_regen.py::test_admitted_ids_refuses_a_malformed_heading`
  - `tests/test_ems_v2_output_regen.py::test_apply_refuses_a_halting_record`
  - `tests/test_ems_v2_output_regen.py::test_main_apply_refuses_a_halting_record_before_regenerating`
  - `tests/test_ems_v2_output_regen.py::test_the_committed_record_does_not_halt_and_admits_21_ids`
  - `tests/test_ems_v2_output_regen.py::test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings`
  - `tests/test_run_service_applicability_pin.py::test_resume_over_miscited_applicability_records_is_blocked_not_bound`
  - `tests/test_run_service_applicability_pin.py::test_the_verify_applicability_binding_check_is_load_bearing`
  - `tests/test_run_service_applicability_pin.py::test_verify_over_miscited_applicability_records_seals_failed_interrupted`
- Figures vs. planner expectation:

| Figure | Measured | Planner expectation | Result |
|--------|----------|---------------------|--------|
| COLLECTED | 57,1534,1627,1498,1305,3374 | 57,1534,1627,1498,1305,3374 | equal |
| WHOLE | 9395 | 9395 | equal |

  BASEF has 9387 nodes (shard-3 1622, shard-6 3371); 9387 + 8 ADDED = 9395 (shard-3 +5 regen nodes in
  `tests/test_ems_v2_output_regen.py`, shard-6 +3 applicability-pin nodes).
- All 15 PRIOR nodes are FAILED in BASEF and in the stated shard's `files` (no `PRIOR_UNEXPECTED`).
- EXP65: 15 `PRIOR`, 8 `NAMED`, 0 other non-comment lines, no blank line, no CR; re-parsed by CLASS641's
  `parse_expected` with `bad` empty and CARRIED empty.
- `EXPECTED_SHA256 8e1893509545942da7385905a1bf4a9fdd95f6fa589420465ec59874d0c1fabf`

**Agent pick (orchestrator default, not a ruling):** the EXP65 header lines are as the plan fixes them except
two: the `# BY CONSTRUCTION:` line names `.planning/v6.6-DISPATCH-CHECK.py.txt is new` (not `.py`), and the
`# WATCH` line's lint parenthetical reads `(65-01's check was renamed to .planning/v6.6-DISPATCH-CHECK.py.txt by
developer ruling after it turned this test red; green at 332b229740)`. No other header text changed.

## Task 2: CLASS65

`65-02-copy.py` asserted each replacement exactly once and printed `DIFF_LINES 12` and `COPY_OK`.
`BASELINE_PIN_SAME True` (the BASEF_SHA256 string occurs once in CLASS65; `BASELINE_SHA256` and
`CARRIED_SHA256` unchanged).

Diff CLASS641 -> CLASS65 (`-`/`+` lines only, unified n=0):

```
+# Plan 65-02 (D65-08 step 2): copied from 64.1-WREG-CLASSIFY.py.txt, which is not edited; only EXPECTED_SHA256
+# (65-WREG-EXPECTED.txt), the self-test's two real-input paths, the usage text and this paragraph differ;
+# BASELINE_SHA256 and CARRIED_SHA256 are unchanged. It rules on nothing.
+#
-#   ./.venv/Scripts/python.exe -B <this file> --baseline <64.1-WREG-BASELINE-F.txt> --expected <64.1-WREG-EXPECTED.txt>
+#   ./.venv/Scripts/python.exe -B <this file> --baseline <64.1-WREG-BASELINE-F.txt> --expected <65-WREG-EXPECTED.txt>
-EXPECTED_SHA256 = "1ab5d0507054bca977f361c4435afd7b1b07852ee114368270c8d68625dbe601"
+EXPECTED_SHA256 = "8e1893509545942da7385905a1bf4a9fdd95f6fa589420465ec59874d0c1fabf"
-    real_exp = here / "64.1-WREG-EXPECTED.txt"
-    real_base = here / "64.1-WREG-BASELINE-F.txt"
+    real_exp = here / "65-WREG-EXPECTED.txt"
+    real_base = here.parent / "64.1-close-gap-wbind-01-verify-path-citation-binding" / "64.1-WREG-BASELINE-F.txt"
```

Self-test tails (both exit 0):

CLASS641 (`--self-test`):
```
REAL-BASELINE files 302 node-files 302 nodes 9387 lines 9387 runs shard-1=57 shard-2=1534 shard-3=1622 shard-4=1498 shard-5=1305 shard-6=3371
REAL-EXPECTED CARRIED=0 KEEPOLD=0 ACCEPTED=0 NAMED=8 PRIOR=0 ASK_IF_RED=0 P55_FAILED=0 P55_FILE=0
REAL-PINS OK (expected, CARRIED and baseline sha256 equal the pins; 0 CR in the expected file)
COVERAGE OK sub-rules=20 mutated=20
SELF-TEST 31/31
```

CLASS65 (`--self-test`, `ST65_EXIT=0`):
```
REAL-BASELINE files 302 node-files 302 nodes 9387 lines 9387 runs shard-1=57 shard-2=1534 shard-3=1622 shard-4=1498 shard-5=1305 shard-6=3371
REAL-EXPECTED CARRIED=0 KEEPOLD=0 ACCEPTED=0 NAMED=8 PRIOR=15 ASK_IF_RED=0 P55_FAILED=0 P55_FILE=0
REAL-PINS OK (expected, CARRIED and baseline sha256 equal the pins; 0 CR in the expected file)
COVERAGE OK sub-rules=20 mutated=20
SELF-TEST 31/31
```

## Worktree snapshots (T-65-14)

Before (at PLAN_BASE) and after (after EV65-K): `cmp` of `65-02-porc-*`, `65-02-count-*`, `65-02-diff-*` all
exit 0 (`CMP_OK porc`, `CMP_OK count`, `CMP_OK diff`); `git status --porcelain | wc -l` = 268 both times. No
`WORKTREE_CHANGED`. The orchestrator re-takes the comparison after this SUMMARY commit.

## Deviations from Plan

None beyond the labelled agent pick above. No STOP condition fired. No ruling was authored or recorded.
STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched; no `gsd-sdk query` tracking helper was called.

## Enforcing scripts (sha256 and full text)

### `65-02-expected.py` -- sha256 `6f4a895fe76904872f3e7516509e20888dc8b49219234240a07edfc85ba3b358`

```python
"""65-02 Task 1: measure the collection against BASEF, derive per-shard figures, write EXP65 (D65-08 step 2).

Standard library only. Loads CLASS641's source by compile/exec for parse_baseline, parse_expected and norm.
Run from the repository root as ./.venv/Scripts/python.exe -B <this file>. Rules on nothing.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent
ROOT = Path.cwd()
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
PH641 = ROOT / ".planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding"
CLASS641 = PH641 / "64.1-WREG-CLASSIFY.py.txt"
BASEF = PH641 / "64.1-WREG-BASELINE-F.txt"
EXP641 = PH641 / "64.1-WREG-EXPECTED.txt"
SHARDS = ROOT / "tests/suite_shards.json"
COLLECT = SCRATCH / "65-02-collect-out.txt"
EXP65 = PH65 / "65-WREG-EXPECTED.txt"
BASEF_SHA256 = "b3ebd646de6d40109344cb4ef6eadd5b14d3b4f19a54c9ce895e01361a34e691"
PLANNER_COLLECTED = [57, 1534, 1627, 1498, 1305, 3374]
PLANNER_WHOLE = 9395

REDS = {
    2: ["tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
        "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value"],
    3: ["tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
        "tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record",
        "tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim",
        "tests/test_demo1a_readonly_proof.py::"
        "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
        "tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor",
        "tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs",
        "tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep"],
    5: ["tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set",
        "tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set",
        "tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build"],
    6: ["tests/test_demo0_source_classifier.py::"
        "test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible",
        "tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces",
        "tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify"],
}

HEADER = [
    "# 65-WREG-EXPECTED: pre-registered before shard 1 (plan 65-02 Task 1, D65-08 step 2); written by script from "
    "the measured collection and committed records; rules on nothing",
    "# BASELINE: 64.1-WREG-BASELINE-F.txt (the Phase 64 F run 2fa5dfca9d, node level), the reference before-state "
    "for D65-09; F641 (bd3d77e483) classified FINDINGS 0 against it (64.1-WREG-RESULT.md)",
    "# PRIOR: the 15 F641 reds, node level (shard-2 x2, shard-3 x7, shard-5 x3, shard-6 x3), must stay red; one now "
    "passing is a FINDING (CLASS.prior_green, D65-09)",
    "# NAMED: the eight 64.1 NAMED nodes, carried from 64.1-WREG-EXPECTED.txt, all must be PASSED",
    "# BY CONSTRUCTION: no existing test changes outcome before the first DDEBT commit (only .planning/ changed since "
    "fdd84a4be9; .planning/v6.6-DISPATCH-CHECK.py.txt is new). Expected changed outcomes of existing tests: none",
    "# CARRIED: none (CARRIED_SHA256 = _sha([]))",
    "# WATCH (not expected changes; any change is a FINDING for the developer): the two PRIOR "
    "tests/test_demo0_summary.py nodes read live ../ems HEAD (R62-B1); the two tests/test_demo0_terminal_determinism.py"
    " subprocess nodes (Modern Standby); tests/test_lint_line_length_regression.py (65-01's check was renamed to "
    ".planning/v6.6-DISPATCH-CHECK.py.txt by developer ruling after it turned this test red; green at 332b229740); "
    "tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob",
]


def fail(code: str, why: str) -> int:
    print(f"{code} {why}")
    return 1


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ns: dict = {"__name__": "class641", "__file__": str(CLASS641)}
    exec(compile(CLASS641.read_bytes().decode("utf-8"), str(CLASS641), "exec"), ns)
    norm, parse_baseline, parse_expected, sha_list = ns["norm"], ns["parse_baseline"], ns["parse_expected"], ns["_sha"]

    base_text = BASEF.read_bytes().decode("utf-8")
    if hashlib.sha256(norm(base_text).encode("utf-8")).hexdigest() != BASEF_SHA256:
        return fail("BASEF_PIN_MISMATCH", "BASEF does not hash to BASEF_SHA256")
    b = parse_baseline(base_text)
    if b["problems"]:
        return fail("BASEF_PROBLEMS", repr(b["problems"][:3]))
    base_nodes = b["nodes"]

    collected = []
    for x in norm(COLLECT.read_bytes().decode("utf-8")).split("\n"):
        if x.startswith("tests/") and "::" in x:
            collected.append(x)
    cset = set(collected)
    if len(cset) != len(collected):
        return fail("COLLECT_DIFF_UNEXPECTED", "duplicate collected node id")

    e641 = parse_expected(EXP641.read_bytes().decode("utf-8"))
    named = {n for n, (k, _) in e641["exp"].items() if k == "NAMED"}
    named_lines = [x for x in norm(EXP641.read_bytes().decode("utf-8")).split("\n") if x.startswith("NAMED ")]
    if len(named) != 8 or len(named_lines) != 8:
        return fail("COLLECT_DIFF_UNEXPECTED", f"64.1 NAMED count {len(named)}/{len(named_lines)}, not 8")

    added = sorted(cset - set(base_nodes))
    removed = sorted(set(base_nodes) - cset)
    for n in added:
        print(f"ADDED {n}")
    for n in removed:
        print(f"REMOVED {n}")
    if set(added) != named or removed:
        return fail("COLLECT_DIFF_UNEXPECTED", f"added {len(added)} (named {len(named)}), removed {len(removed)}")

    shards = json.loads(SHARDS.read_bytes().decode("utf-8"))["shards"]
    if len(shards) != 6:
        return fail("SHARD_COUNT_UNEXPECTED", str(len(shards)))
    file_shard: dict[str, int] = {}
    for i, s in enumerate(shards, 1):
        for f in s["files"]:
            if f in file_shard:
                return fail("SHARD_OVERLAP", f)
            file_shard[f] = i

    for sh, nodes in REDS.items():
        for n in nodes:
            if base_nodes.get(n) != "FAILED":
                return fail("PRIOR_UNEXPECTED", f"{n} is {base_nodes.get(n)} in BASEF, not FAILED")
            if file_shard.get(n.split("::", 1)[0]) != sh:
                return fail("PRIOR_UNEXPECTED", f"{n} is not in shard-{sh}'s files")
            if n not in cset:
                return fail("PRIOR_UNEXPECTED", f"{n} is not collected")
    if sum(len(v) for v in REDS.values()) != 15:
        return fail("PRIOR_UNEXPECTED", "not 15 reds")

    counts = [0] * 6
    for n in collected:
        f = n.split("::", 1)[0]
        if f not in file_shard:
            return fail("SHARD_UNASSIGNED", n)
        counts[file_shard[f] - 1] += 1
    print("COLLECTED " + ",".join(map(str, counts)))
    print(f"WHOLE {len(collected)}")
    print(f"PLANNER_COLLECTED {'EQUAL' if counts == PLANNER_COLLECTED else 'DIFFERS'} "
          + ",".join(map(str, PLANNER_COLLECTED)))
    print(f"PLANNER_WHOLE {'EQUAL' if len(collected) == PLANNER_WHOLE else 'DIFFERS'} {PLANNER_WHOLE}")
    if sum(counts) != len(collected):
        return fail("SHARD_SUM_MISMATCH", "")

    body = [f"PRIOR {n} ## F641 red, shard-{sh}" for sh, nodes in REDS.items() for n in nodes] + named_lines
    body.sort(key=lambda x: x.partition(" ")[2].partition(" ## ")[0])
    lines = HEADER + ["# COLLECTED " + ",".join(map(str, counts)), f"# WHOLE {len(collected)}"] + body
    data = ("\n".join(lines) + "\n").encode("utf-8")
    EXP65.write_bytes(data)

    text = EXP65.read_bytes().decode("utf-8")
    e = parse_expected(text)
    kinds: dict[str, int] = {}
    for k, _ in e["exp"].values():
        kinds[k] = kinds.get(k, 0) + 1
    if e["bad"] or kinds != {"PRIOR": 15, "NAMED": 8} or e["carried"] or "\r" in text or "\n\n" in text:
        return fail("EXPECTED_REPARSE_FAIL", f"bad {e['bad'][:3]} kinds {kinds}")
    if sha_list(e["carried"]) != sha_list([]):
        return fail("EXPECTED_REPARSE_FAIL", "carried sha")
    print(f"EXPECTED_SHA256 {hashlib.sha256(norm(text).encode('utf-8')).hexdigest()}")
    print("EXPECTED_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### `65-02-copy.py` -- sha256 `d1b12961144e9cd579a5ebbf22c202fdc5e135683b774723460abf2c94638915`

Run as `./.venv/Scripts/python.exe -B "$SCRATCH/65-02-copy.py" 8e1893509545942da7385905a1bf4a9fdd95f6fa589420465ec59874d0c1fabf`.

```python
"""65-02 Task 2: copy CLASS641 to CLASS65 with only the expected pin, the two real-input paths, the usage text and
one lineage paragraph changed. Each replacement is asserted to occur exactly once. Rules on nothing.
Run from the repository root as ./.venv/Scripts/python.exe -B <this file> <EXPECTED_SHA256>.
"""
from __future__ import annotations

import difflib
import hashlib
import sys
from pathlib import Path

ROOT = Path.cwd()
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
PH641 = ROOT / ".planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding"
SRC = PH641 / "64.1-WREG-CLASSIFY.py.txt"
DST = PH65 / "65-WREG-CLASSIFY.py.txt"
EXP65 = PH65 / "65-WREG-EXPECTED.txt"
OLD_EXP_SHA = "1ab5d0507054bca977f361c4435afd7b1b07852ee114368270c8d68625dbe601"

LINEAGE_ANCHOR = (
    "# (64.1-WREG-EXPECTED.txt; CARRIED is empty), the self-test's two real-input paths and the usage text differ.\n"
    "# It rules on nothing.\n"
    "#\n"
)
LINEAGE = (
    "# Plan 65-02 (D65-08 step 2): copied from 64.1-WREG-CLASSIFY.py.txt, which is not edited; only EXPECTED_SHA256\n"
    "# (65-WREG-EXPECTED.txt), the self-test's two real-input paths, the usage text and this paragraph differ;\n"
    "# BASELINE_SHA256 and CARRIED_SHA256 are unchanged. It rules on nothing.\n"
    "#\n"
)


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    new_sha = argv[0]
    have = hashlib.sha256(EXP65.read_bytes().decode("utf-8").replace("\r", "").encode("utf-8")).hexdigest()
    assert new_sha == have, ("EXPECTED_SHA256 given does not match the committed EXP65", new_sha, have)
    src = SRC.read_bytes().decode("utf-8")
    assert "\r" not in src
    reps = [
        (f'EXPECTED_SHA256 = "{OLD_EXP_SHA}"', f'EXPECTED_SHA256 = "{new_sha}"'),
        ('here / "64.1-WREG-EXPECTED.txt"', 'here / "65-WREG-EXPECTED.txt"'),
        ('here / "64.1-WREG-BASELINE-F.txt"',
         'here.parent / "64.1-close-gap-wbind-01-verify-path-citation-binding" / "64.1-WREG-BASELINE-F.txt"'),
        ("--expected <64.1-WREG-EXPECTED.txt>", "--expected <65-WREG-EXPECTED.txt>"),
        (LINEAGE_ANCHOR, LINEAGE_ANCHOR + LINEAGE),
    ]
    out = src
    for old, new in reps:
        n = out.count(old)
        assert n == 1, (old[:60], n)
        out = out.replace(old, new)
    DST.write_bytes(out.encode("utf-8"))
    a = src.split("\n")
    b = DST.read_bytes().decode("utf-8").split("\n")
    d = [x for x in difflib.unified_diff(a, b, lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
    for x in d:
        print(x)
    print(f"DIFF_LINES {len(d)}")
    print("COPY_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Known Stubs

None.

## Self-Check: PASSED

- FOUND `65-WREG-EXPECTED.txt`, FOUND `65-WREG-CLASSIFY.py.txt`.
- FOUND commits `389f0992e1` (EV65-E) and `29920e2f7f` (EV65-K), each listing one `A` path.
