---
phase: 27-certification-the-closing-review-gate
audited: 2026-09-26
auditor: gsd-security-auditor (adversarial pass)
audit_head: 271a916593
reaudited: 2026-09-26
reaudit_head: 6761b82232
reaudit_scope: gap plan 27-20 (78f84701a3..6761b82232); T-27-129 re-check; new rows T-27-139..T-27-147
threats_total: 147
threats_closed: 147
threats_open: 0
mitigate_rows: 134
accept_rows: 13
transfer_rows: 0
blockers: 0
warnings: 3
warnings_open: 2
warnings_closed_by_27_20: 1
unregistered_flags: 0
asvs_level: not declared for this phase
status: secured
row_status:
  T-27-01: closed
  T-27-02: closed
  T-27-03: closed
  T-27-04: closed
  T-27-05: closed
  T-27-06: closed (accepted)
  T-27-07: closed
  T-27-08: closed
  T-27-09: closed
  T-27-10: closed
  T-27-11: closed
  T-27-12: closed
  T-27-13: closed
  T-27-14: closed
  T-27-15: closed
  T-27-16: closed
  T-27-17: closed
  T-27-18: closed
  T-27-19: closed (accepted)
  T-27-20: closed
  T-27-21: closed
  T-27-22: closed
  T-27-23: closed
  T-27-24: closed
  T-27-25: closed
  T-27-26: closed
  T-27-27: closed
  T-27-28: closed
  T-27-29: closed
  T-27-30: closed
  T-27-31: closed
  T-27-32: closed
  T-27-33: closed
  T-27-34: closed
  T-27-35: closed
  T-27-36: closed
  T-27-37: closed
  T-27-38: closed
  T-27-39: closed
  T-27-40: closed
  T-27-41: closed
  T-27-42: closed (accepted)
  T-27-43: closed
  T-27-44: closed
  T-27-45: closed
  T-27-46: closed
  T-27-47: closed
  T-27-48: closed
  T-27-49: closed
  T-27-50: closed
  T-27-51: closed (accepted; rationale warning W-2)
  T-27-52: closed
  T-27-53: closed
  T-27-54: closed
  T-27-55: closed
  T-27-56: closed
  T-27-57: closed
  T-27-58: closed
  T-27-59: closed
  T-27-60: closed
  T-27-61: closed
  T-27-62: closed
  T-27-63: closed
  T-27-64: closed
  T-27-65: closed
  T-27-66: closed (accepted)
  T-27-67: closed (accepted; high; developer ruled P23-7 "Accept as listed")
  T-27-68: closed
  T-27-69: closed
  T-27-70: closed
  T-27-71: closed
  T-27-72: closed
  T-27-73: closed
  T-27-74: closed
  T-27-75: closed
  T-27-76: closed
  T-27-77: closed
  T-27-78: closed
  T-27-79: closed
  T-27-80: closed
  T-27-81: closed
  T-27-82: closed
  T-27-83: closed
  T-27-84: closed
  T-27-85: closed
  T-27-86: closed
  T-27-87: closed
  T-27-88: closed
  T-27-89: closed
  T-27-90: closed
  T-27-91: closed
  T-27-92: closed
  T-27-93: closed
  T-27-94: closed
  T-27-95: closed
  T-27-96: closed
  T-27-97: closed
  T-27-98: closed
  T-27-99: closed
  T-27-100: closed
  T-27-101: closed
  T-27-102: closed
  T-27-103: closed
  T-27-104: closed
  T-27-105: closed
  T-27-106: closed
  T-27-107: closed
  T-27-108: closed
  T-27-109: closed (accepted)
  T-27-110: closed
  T-27-111: closed
  T-27-112: closed
  T-27-113: closed
  T-27-114: closed
  T-27-115: closed
  T-27-116: closed
  T-27-117: closed
  T-27-118: closed
  T-27-119: closed
  T-27-120: closed
  T-27-121: closed
  T-27-122: closed
  T-27-123: closed (accepted)
  T-27-124: closed (accepted)
  T-27-125: closed
  T-27-126: closed
  T-27-127: closed
  T-27-128: closed (residual GC3-WR-01, warning W-1, closed by 27-20 under T-27-140)
  T-27-129: closed (re-audit; D27-13 half superseded by T-27-139, 27-20)
  T-27-130: closed
  T-27-131: closed
  T-27-132: closed
  T-27-133: closed
  T-27-134: closed
  T-27-135: closed
  T-27-136: closed (accepted)
  T-27-137: closed (accepted)
  T-27-138: closed
  T-27-139: closed
  T-27-140: closed
  T-27-141: closed
  T-27-142: closed
  T-27-143: closed
  T-27-144: closed
  T-27-145: closed
  T-27-146: closed (accepted)
  T-27-147: closed (accepted)
---

# Phase 27 — security audit of the threat register

**What this audits.** Every row of the **last** `<threat_model>` block of each of `27-01-PLAN.md`
.. `27-19-PLAN.md`, against the tree at `271a916593`, under CLAUDE.md § Threat models. A
`mitigate` row is closed only if its named check exists at HEAD **and** can fail on the threat it
names. That was shown by running the check, by an in-memory negative control, or by re-running the
named git command in this session. A `mitigate` row whose check is missing, vacuous, or unable to
fail on its threat is OPEN. For an `accept` row, the rationale was checked. Any accept rated high
or above had to have been put to the developer.

The starting hypothesis was that every row is open. Nothing was closed on the strength of plan
prose, a SUMMARY's self-report, or a reviewer's verdict alone.

## Re-audit after gap plan 27-20 (head `6761b82232`)

The first audit (commit `9e71a1afd4`, tree `271a916593`) recorded 137/138 closed with T-27-129
OPEN. Gap plan 27-20 (`ac6149cc6f` plan; `78f84701a3` RED, `cce50ed201` GREEN, `59338afe8f`
numstat, `6761b82232` SUMMARY) added nine rows, T-27-139..T-27-147, in the last and only
line-anchored `<threat_model>` block of `27-20-PLAN.md` (`:345`). The register is now **147 rows**
with ids T-27-01..T-27-147, none missing and none duplicated: **134 `mitigate`, 13 `accept`, 0
`transfer`**. No 27-20 `accept` row is rated high or critical. T-27-146 is medium and T-27-147 is
low.

The re-audit scope was T-27-129, the nine new rows, and any earlier row whose evidence 27-20 could
move. Every other row keeps the verdict and evidence recorded at `9e71a1afd4`. 27-20 touched only
`tests/test_demo1a_certification_gate_record.py` (`382 0`), the ledger (`156 0`) and its own
SUMMARY (`304 0`). The command-form checks that could have moved were re-run at `6761b82232`:

- `git diff --quiet e92a5c7ad6 HEAD -- 27-CHECKPOINT-DEMO1B-GATE.md` → `EXIT=0` (T-27-73, T-27-106).
- `git diff --quiet 3add4494b7 HEAD -- docs 27-CLOSE-RULINGS.md 27-CHECKPOINT-DEMO1B-GATE.md` →
  `EXIT=0` (T-27-121).
- `git diff --quiet b8d0250ec5 HEAD -- docs GOV 27-CLOSE-RULINGS.md 27-CHECKPOINT-DEMO1B-GATE.md` →
  `EXIT=0` (T-27-134).
- `git diff --numstat b8d0250ec5 HEAD -- tests/` → only GR `1147 0` (T-27-133). This was `765 0`
  at the first audit, and 27-20's `382 0` is the difference, so 0 lines were deleted.
- Summed deletions across the history of `27-CLOSE-RULINGS.md` → `0` (T-27-107).
- Ledger: `git diff --numstat 860f6aa110 HEAD` → `4367 0`, `^DISPOSITION ` count `9`, and 0 CR
  bytes (T-27-93, T-27-124, T-27-137).
- `core.autocrlf` → `file:.git/config false`. Porcelain `265`. `evidence/` is absent.
- No commit in `9e71a1afd4..HEAD` touches `docs`, `.claude`, `scripts`, `CLAUDE.md`,
  `pyproject.toml`, `.gitattributes`, `27-CLOSE-RULINGS.md` or `27-CHECKPOINT-DEMO1B-GATE.md`.

**Targeted run 3** was one process, with the G1 probe at `0` first and no basetemp:
`./.venv/Scripts/python.exe -m pytest -v -p tests.aa4_suite_netblock
tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase27_governance.py
tests/test_demo1a_phase_governance.py tests/test_lint_line_length_regression.py`. Result: **`92
passed in 39.05s`, `EXIT=0`**. All four new 27-20 tests PASSED, along with every cited
governance and ruling-pin node.

**In-memory re-audit controls** used a scratch script outside the repository (session scratchpad,
`sec2720.py`). It imports the gate-record module and writes nothing to disk:

- **The T-27-129 shape, reproduced independently.** The script plants five
  `tests/test_demo0_terminal_determinism.py::test_audit_<i>` failures classified
  `DI-26-06-TIMEOUT`. It shifts `failed`/`passed`/`summary_line` by 5, extends
  `v3_0_bar.failures_outside_the_d2_residuals` by five, and sets `timeout_rerun = None`. **All ten
  earlier measurement-side helpers still return 0** (measurement, recert, replay_output,
  provenance, ledger, labels, prediction_text, strict_ledger, strict_pred, outcome), so the
  unedited defect is still present in them, as disclosed. `_timeout_admission_problems` returns
  **2**: `DI-26-06-TIMEOUT admissions 5 exceed the pre-registered two` and `timeout_rerun None is
  not recorded (D27-13)`. The named test's leg (1) asserts this shape (`GR:4788-4792`).
- Further shapes: k=3 with a full rerun gives 1 (exceed). k=1/k=2 with no rerun gives 1. k=1 with
  `timeout_rerun={}` gives 3. One id duplicated to five entries gives 2, because duplicates count.
  An id outside the prefix gives 1 (`is outside`). Every one of these returns 0 from the ten old
  helpers.
- `head_at_task1` set to `f8d913d32d…`, `11fbac04aa…` or blob `c04c2bee21…` gives 1 each
  (`!= prediction_commit^ 'ca2b3d18f2…'`), while `_strict_prediction_text_problems` gives 0. This
  is the W-1 fail-open, now reported. `--output=x` gives `is not a 40-hex commit id`.
- **Mutation kills.** Each mutant was applied in memory to the module and the named test was run
  under a `MonkeyPatch`. The unmutated tests all pass. Every mutant was killed:

  | Mutant | Test run | Result |
  |---|---|---|
  | `_D27_13_MAX_TIMEOUT_ADMISSIONS = 5` | holding test; cap test | both FAIL |
  | cap branch disabled | cap test | FAIL (leg 1) |
  | rerun requirement disabled | cap test | FAIL (leg 1) |
  | prefix check disabled | cap test | FAIL (leg 8) |
  | command-names-the-file check disabled | cap test | FAIL (leg 7) |
  | non-list `failed_node_ids` raises instead of reporting | cap test | ERROR (leg 10) |
  | parent comparison disabled | head fires-on test | FAIL (leg 1) |
  | shape gate removed, so git is reached first | head fires-on test | FAIL (`git was called`, leg 5) |
  | `CalledProcessError` swallowed silently | head fires-on test | FAIL (leg 4) |
  | wrapper resolves `^^` instead of `^` | head holding test | FAIL |

## Measurement of the register

The parse used each plan's last line-anchored `<threat_model>` block. Every plan carries exactly
one such block.

| Plan | Rows | Plan | Rows | Plan | Rows | Plan | Rows |
|---|---|---|---|---|---|---|---|
| 27-01 | 7 | 27-06 | 7 | 27-11 | 6 | 27-16 | 7 |
| 27-02 | 6 | 27-07 | 9 | 27-12 | 6 | 27-17 | 7 |
| 27-03 | 6 | 27-08 | 9 | 27-13 | 4 | 27-18 | 13 |
| 27-04 | 8 | 27-09 | 8 | 27-14 | 6 | 27-19 | 14 |
| 27-05 | 8 | 27-10 | 4 | 27-15 | 3 | **total** | **138** |
| 27-20 | 9 | | | | | **total after 27-20** | **147** |

(The 138 figures in this paragraph are those of the first audit. The re-audit section above gives
the 147-row figures.) The register has 138 unique ids, T-27-01..T-27-138, with none missing and none duplicated. T-27-110
sits in 27-16's register and T-27-111 in 27-17's; that is how the planner numbered them. There are
127 `mitigate` rows, 11 `accept` rows and 0 `transfer` rows. Two rows are `critical`: T-27-62 and
T-27-105, both `mitigate`. One `accept` row is rated high or above: T-27-67.

## How it was verified

- **Name resolution.** Every `::test_*` name cited in a Mitigation Plan cell was resolved with
  `ast` against `tests/*.py` at HEAD. Two names do not resolve as written, and both are disclosed
  renames made to satisfy the 100-column gate:
  - T-27-90 names `test_every_resolution_sits_on_..._every_phase_27_file_set`. It exists as
    `tests/test_demo1a_certification.py::test_every_resolution_names_developer_commits_outside_the_phase_27_file_set`
    (27-14-SUMMARY key-decisions and Auto-fixed 1).
  - T-27-98, T-27-99, T-27-100 and T-27-102 name `test_the_recertifying_measurement_records_its_supersession_..._every_resolution`.
    It exists as `tests/test_demo1a_certification_gate_record.py::test_the_recertifying_measurement_records_supersession_and_pre_fix_reference`
    (27-16-SUMMARY key-decisions).

  Both bodies were read. Each carries every leg the row describes: role, `is_certifying_run`,
  `head != certifying_commit`, `log_bytes_held`, the "not a developer ruling" interpretation, the
  verbatim summary line in `27-CLOSE-RULINGS.md`, and `record_blob` at `92176e20b2`.
- **Targeted run 1** (one process, `./.venv/Scripts/python.exe -m pytest -v -p
  tests.aa4_suite_netblock`) covered `test_demo1a_certification_gate_record.py` (60),
  `test_demo1a_certification.py` (17), `test_demo1a_phase27_governance.py` (12),
  `test_demo1a_certification_replay.py` (11), `test_demo1a_demo0_byte_unchanged.py` (58),
  `test_aa4_run_record_sink.py` (19), `test_demo1a_profile_ancestry.py` (25),
  `test_demo1a_phase_governance.py` (8) and `test_demo1a_evidence_acquisition.py` (45). Result:
  **`255 passed in 489.19s (0:08:09)`, `EXIT=0`**. Every cited name in those files is PASSED in
  the log.
- **Targeted run 2** covered the seven cited `tests/test_demo1a_reconciliation.py` nodes, all of
  `tests/test_lint_line_length_regression.py`, and the two DI-26-01/02 nodes. Result: **`2 failed,
  15 passed`**. The two failures are exactly DI-26-01 and DI-26-02, the developer-accepted D2
  residuals that T-27-11 requires to stay failing. Everything else passed, including DI-25-03b's
  `test_the_gate_surface_and_the_ruff_config_reach_agree`.
- **In-memory negative controls.** A scratch script outside the repository imports the gate-record
  helpers and plants variants of the committed measurement. The honest record gives 0 problems
  from all ten measurement-side helpers. The table below shows which helpers fire for each variant.

  | Variant | Helpers that fire (problem count) | Rows |
  |---|---|---|
  | `run_head` = `f8d913d32d` or `074858bff6` | provenance 3, recert 1, ledger 1, strict_ledger 1 | T-27-112 |
  | Replay sealed path `"0"` | strict_ledger 3, replay_output 1 | T-27-125 |
  | `head_at_task1` = `"0"` | strict_pred 1 | T-27-128 |
  | Prediction node-id subset | strict_pred 1, outcome 1 | T-27-128 |
  | One failure omitted | measurement 3, labels 1, outcome 1 | T-27-69 |
  | Summary line green-washed to `0 failed` | measurement 3, outcome 1 | T-27-48 |

  The two variants that fire nothing are recorded under Open and Warnings.
- **Re-run git commands.** Every command-form mitigation was re-run with `git
  --no-optional-locks` at HEAD. The outputs are cited per row below.
- **AST proof for T-27-10.** `136f5d6c69^` → `136f5d6c69` was compared by AST dump with
  docstrings masked, for both edited Python files. Both are equal. The negative control, which
  mutates one `assert`, is detected.

## Open threats (BLOCKER)

**At re-audit head `6761b82232`, no threat is open.** The single row below is kept unchanged as
the first audit recorded it at `9e71a1afd4`, as history. Its closure evidence is in the 27-10 ..
27-19 table under T-27-129 and in the 27-20 table under T-27-139.

*As recorded at `9e71a1afd4`, now CLOSED:*

| Threat ID | Category | Mitigation expected | Why OPEN | Files searched |
|---|---|---|---|---|
| T-27-129 | Repudiation | `::test_the_outcome_check_fires_on_a_diverged_result_and_admits_only_the_d27_13_timeout_variant` and `::test_the_measured_outcome_matches_the_pre_registered_prediction` reject "a measured outcome diverging from the pre-registered prediction … or an unpredicted failure passed off under D27-13" | **The check cannot fail on the D27-13 half of its own threat.** `_prediction_outcome_problems` (`tests/test_demo1a_certification_gate_record.py:4178-4194`) admits *every* failed node id that is classified `DI-26-06-TIMEOUT`, sits under `tests/test_demo0_terminal_determinism.py::`, and has `di_26_06_timeout_may_appear is True`. There is no cap and no requirement that `timeout_rerun` be recorded. The pre-registered text the flag binds to says "**Two** `TimeoutExpired` failures … may also appear; if they do, … that file is rerun alone" (27-RED-OBSERVATIONS.md § 27-15 Task 1, step 8). **Reproduced independently in this audit:** five planted determinism-file failures, counts adjusted to match, `v3_0_bar.failures_outside_the_d2_residuals` extended with five `DI-26-06-TIMEOUT`, and `timeout_rerun = None`. Result: **0 problems from all ten helpers**, and `_prediction_outcome_problems` alone returns `[]`. This is carried review finding **GC3-WR-02** (27-REVIEW-GAPCLOSURE-3.md), which no accept row covers because it post-dates 27-19. The honest committed record has zero admissions, so nothing is exploited today. The row's own named instance is still fail-open. | `tests/test_demo1a_certification_gate_record.py`, `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, `27-RED-OBSERVATIONS.md` |

**Next.** Either add the fix GC3-WR-02 describes (additive: cap admissions at the pre-registered
two, and require `timeout_rerun` whenever any admission occurs, each with a planted leg), or have
the developer accept the residual. This audit does neither.

**Re-audit outcome.** 27-20 took the first route, additively. `_prediction_outcome_problems` is
byte-identical. The new `_timeout_admission_problems` (`GR:4629-4686`) caps admissions at
`_D27_13_MAX_TIMEOUT_ADMISSIONS = 2`, confines them to `_D27_13_TIMEOUT_PREFIX`, and requires
`timeout_rerun.command`/`summary_line`/`exit_line`, with the command naming the determinism file.
Two tests enforce it. `::test_the_timeout_admissions_hold_on_the_committed_record` runs it over
the committed record, so a committed record carrying the five-timeout shape turns this test red.
It also binds the cap to the ledger text at `prediction_commit`.
`::test_the_timeout_admission_check_caps_two_requires_the_prefix_and_the_rerun` carries the
planted legs. Both halves of the gap-closure recommendation have a planted leg.

## Accepted risks log

| Threat ID | Severity | Rationale verified | Developer involvement |
|---|---|---|---|
| T-27-06 | medium | The "not a weakening" judgement is carried into the certification's debt register (DI-25-01 → `FIXED_IN_PHASE_27`) and the measurement's `tests_modified_since_phase_start` statement for `tests/test_demo1a_demo0_byte_unchanged.py`. | CERT "Accept as build record" (e92a5c7ad6); R27-02 "Extends to re-certified" (dda9140d23) |
| T-27-19 | low | `tests/test_demo1a_profile_ancestry.py::test_the_phase_24_declared_paths_carry_no_escaping_shape` exists and passed (run 1). Phase-directory files are covered by the predicate's directory leg. | not required (low) |
| T-27-42 | low | `replay.output`, `replay.sealed_file_sha256` and `replay.removed_paths` are committed in the measurement. `evidence/` is absent at HEAD. | not required (low) |
| T-27-51 | medium | **Partly borne out (W-2).** The developer's review at CERT is real: the CERT question names `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`, and R27-02 extends the acceptance. However, the rationale's "labelled as such" is not borne out. Neither the committed measurement nor the superseded one at `92176e20b2` labels the four `tests_modified_since_phase_start[].statement` entries as the agent's judgement. `grep -i judgement` over both finds nothing, and `27-REVIEW-PACKET.md` does not surface the statements. | CERT, R27-02 |
| T-27-66 | medium | No test can compare recorded words with what the developer selected. The label checks fail closed on an altered label (`::test_every_asked_item_records_exactly_its_offered_options_and_an_offered_selection` passed). | not required (medium) |
| T-27-67 | **high** | No executable check can prove that an out-of-repository lookup did not happen. Ruling commit `e92a5c7ad6`'s `--name-status` lists exactly `M 27-CHECKPOINT-DEMO1B-GATE.md`. | **Put to the developer.** `27-CHECKPOINT-DEMO1B-GATE.md` § P23-7: the question lists T-27-67, and the recorded answer is `"Accept as listed"`, asked by the orchestrator's own AskUserQuestion on 2026-09-25. The list is derived by `::test_the_high_risk_list_is_derived_from_the_phase_twenty_seven_threat_registers` (≥40 rows, last block, passed). The only high/critical accept at HEAD is T-27-67. |
| T-27-109 | medium | Same as T-27-66. R27-02's options line and selection are recorded verbatim. | not required |
| T-27-123 | low | Listed under `27-18-SUMMARY.md` § Carried (`:302`). Each item is info-level or would alter an existing assertion (G11). | not required (low) |
| T-27-124 | medium | The append-only ledger has **0 deleted lines** since the phase start (`git diff --numstat 860f6aa110 HEAD -- 27-RED-OBSERVATIONS.md` → `4211 0`). The limit is recorded in 27-18/27-19 SUMMARY. | not required |
| T-27-136 | low | Listed under `27-19-SUMMARY.md` § Carried (`:276`), including GC2-WR-03, which is flagged for the developer (`:281`) and has not been ruled. | not required (low) |
| T-27-137 | medium | Restates T-27-124. The ledger history shows 0 deletions (above). | not required |
| T-27-146 | medium | **Verified (re-audit).** `_timeout_admission_problems` checks the three `timeout_rerun` fields for shape only: each must be a non-empty string, and the command must name the determinism file. A fabricated rerun is accepted. Its bounds were checked: the committed record has 0 admissions and `timeout_rerun` is `null` (`[]` from the helper, run 3). No live run is authorised in this milestone (CLAUDE.md § Scope). The limit is disclosed as a limit and not as a proof, in `27-20-SUMMARY.md:189-195` and in § Carried (`:280-282`). | not required (medium) |
| T-27-147 | low | **Verified (re-audit).** Each carried item is listed under `27-20-SUMMARY.md` § Carried (`:259-282`). The unbounded admission inside `_prediction_outcome_problems` was reproduced here: 0 problems for five planted timeouts. It is superseded in effect, because the new helper runs over the committed record in its own holding test. Altering it would need an existing line changed, which G11/R27-01 reserves for a developer ruling. GC2-WR-03 is carried with no recommendation and has not been ruled. | not required (low) |

No accept rationale was re-ruled here. The P23-7, CERT and R27-02 rulings are recorded as the
developer gave them and are treated as genuine (CLAUDE.md § Never re-open a genuinely-performed
checkpoint).

## Closed threats — evidence per row

Abbreviations: **GR** = `tests/test_demo1a_certification_gate_record.py`; **CE** =
`tests/test_demo1a_certification.py`; **GOV** = `tests/test_demo1a_phase27_governance.py`; **RP**
= `tests/test_demo1a_certification_replay.py`; **R1/R2** = targeted runs 1 and 2 above; **NC** =
this audit's in-memory negative control. "Superseded by" credits a gap plan that strengthened a
27-01..27-09 check after a review finding.

### 27-01 .. 27-09 (pre-gap-closure rows)

| ID | Disp. | Evidence |
|---|---|---|
| T-27-01 | mitigate | `test_demo1a_demo0_byte_unchanged.py::test_a_one_byte_change_is_detected_through_the_pinned_hash_object` and the 10 parametrized `…_raw_carriage_return_count` cases PASSED (R1). Also strengthened by T-27-88 (27-13). |
| T-27-02 | mitigate | `::test_the_pinned_hash_object_reads_a_crlf_copy_as_the_committed_blob` (R1) and `test_demo1a_reconciliation.py::test_the_pinned_hash_object_reads_a_crlf_twin_as_its_lf_blob` (R2) PASSED. |
| T-27-03 | mitigate | `::test_every_hash_object_read_in_this_file_pins_the_clean_filter` PASSED in both files (R1, R2). Carried **IN-02**: the pin inspects named functions and one spelling only, so a *new* ambient read elsewhere would not be caught. The row's threat, reverting an existing call site, is caught. |
| T-27-04 | mitigate | Re-run: `git diff --quiet HEAD -- generated/demo docs/demo` → `EXIT=0`. `git log 860f6aa110..HEAD -- generated/demo docs/demo` → 0 commits. `::test_no_commit_since_the_measurement_commit_touches_a_demo0_artifact` PASSED (R1). |
| T-27-05 | mitigate | Re-run: `git config --show-origin --get core.autocrlf` → `file:.git/config false`. This equals the 27-01 baseline (`27-RED-OBSERVATIONS.md:17`) and every later recorded reading. |
| T-27-07 | mitigate | `test_demo1a_phase_governance.py::test_no_phase_twenty_document_or_test_invokes_a_bare_python` PASSED (R1). Its `_TEST_GLOB = "test_demo1a_*.py"` reaches both edited files. |
| T-27-08 | mitigate | Re-run: `git log 860f6aa110..HEAD -- tests/test_lint_line_length_regression.py` is empty. `::test_no_tracked_python_file_carries_an_over_length_line` PASSED (R2). |
| T-27-09 | mitigate | `test_demo1a_evidence_acquisition.py::test_the_import_closure_gate_states_its_narrower_true_claim_and_names_the_other_half` PASSED (R1). |
| T-27-10 | mitigate | The AST dump with docstrings masked is equal for both files in `136f5d6c69`. The NC detects a code mutation. |
| T-27-11 | mitigate | The two DI-26-01/02 nodes read `2 failed` (R2). `git log 860f6aa110..HEAD` over `14-14-SUMMARY.md` and the three candidate test files is empty. |
| T-27-12 | mitigate | No Phase 27 plan commit touches `.claude`. The only commits touching it since the phase start are `8e99dd42f6` and `95e2d99b2f`: the developer's DI-25-03b resolution, named verbatim in the UNFIXED-DI-25-03b ruling. `CE::test_every_resolution_names_developer_commits_outside_the_phase_27_file_set` PASSED and proves they touch nothing in the Phase 27 file set. |
| T-27-13 | mitigate | Re-run: `grep -c "^DISPOSITION DI-25-03b .* UNFIXED_WITHIN_RULES -- "` on the ledger → `1`. |
| T-27-14 | mitigate | Re-run: `git diff --quiet a1c98a10b4 HEAD -- DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json demo1a_reconciliation.py .gitattributes` → `EXIT=0`. Since the phase start, the only change is 27-02's docstring reflow, proven docstring-only (T-27-10). `test_demo1a_reconciliation.py:788` pins module constant = test constant. Carried **IN-01**: leg (a) compares a commit with itself and is vacuous. The row closes on the command leg and leg (b), not leg (a). |
| T-27-15 | mitigate | `::test_the_supersession_record_is_a_fresh_measurement_of_the_population` and `::test_the_supersession_names_exactly_the_moved_paths` PASSED (R2). |
| T-27-16 | mitigate | `::test_the_supersession_measurement_postdates_the_last_gitattributes_edit` PASSED (R2). `GOV::test_gitattributes_has_not_changed_since_the_phase_start` PASSED. |
| T-27-17 | mitigate | Moved-path test leg (b) and `::test_the_moved_path_check_fires_on_a_planted_move` PASSED (R2). |
| T-27-18 | mitigate | `test_demo1a_profile_ancestry.py::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head` PASSED (R1). |
| T-27-20 | mitigate | `GOV::test_no_phase_twenty_seven_document_invokes_an_unbound_interpreter` and its injected-line control PASSED. The sweep regex reaches `27-NN-PLAN/SUMMARY`, the ledger and the packet. This audit also swept every `27-*.md` and found none. |
| T-27-21 | mitigate | `GOV::test_no_test_function_present_at_the_phase_start_is_missing_at_head` and `::test_the_missing_test_check_fires_on_a_planted_deletion` PASSED. Carried **IN-07**: the check keys on `path::name`, so a same-named method in two classes collapses to one entry, and a body reduced to `pass` passes. |
| T-27-22 | mitigate | `GOV::test_pyproject_toml_is_byte_identical_to_its_v3_0_blob`, `::test_no_demo0_artifact_has_changed_since_v3_0` and `::test_gitattributes_has_not_changed_since_the_phase_start` PASSED. The ambient DEMO-0 leg (WR-08) is **superseded by** T-27-88 (27-13) and T-27-117 (27-18). |
| T-27-23 | mitigate | `RP::test_the_driver_reports_a_non_reproducing_replay` PASSED. **Strengthened by** T-27-82 (27-12, WR-01) and T-27-71 (27-10, CR-03). |
| T-27-24 | mitigate | `RP:315` asserts `(REPO_ROOT / "evidence").exists() is False`. `test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root` asserts `Path("evidence").exists() is False` (all parametrizations PASSED, R1). Also T-27-83. |
| T-27-25 | mitigate | `RP:308` asserts `hayes_verify_origin_in_repository is True`. **Strengthened by** T-27-79/T-27-80 (27-12, R27-01). |
| T-27-26 | mitigate | `RP::test_the_scenarios_are_exactly_the_three_phase_twenty_six_goldens` PASSED. Carried **GC-IN-01** (`main()` exits 0 on a non-empty subset) is mitigated by this pin and by `_replay_output_problems`' exact path tuple. |
| T-27-27 | mitigate | The replay file ran under `-p tests.aa4_suite_netblock` (R1). The measurement's scenario paths are exactly the three `phase26-*` fixture goldens. |
| T-27-28 | mitigate | `CE::test_every_digest_matches_the_committed_blob_at_head` PASSED. Re-run: `git diff --quiet 11fbac04aa HEAD -- <25 digested paths>` → `EXIT=0`. The paths were read from the committed `groups`. |
| T-27-29 | mitigate | `CE::test_every_digest_group_carries_exactly_its_declared_paths` and `::test_the_digest_check_fires_on_a_drifted_or_dropped_entry` PASSED. Carried **IN-03**: the missing-entry branch is unreachable on the real path, but group membership covers a dropped entry. |
| T-27-30 | mitigate | `CE::test_every_close_run_failure_has_exactly_one_disposition` PASSED. **Strengthened by** T-27-87 (27-13, WR-04). |
| T-27-31 | mitigate | `CE::test_the_certification_opens_by_certifying_the_build_not_any_targets_compliance` and `::test_the_certification_carries_no_aggregate_score` PASSED. |
| T-27-32 | mitigate | `CE::test_the_known_limitations_include_the_required_three_and_every_citation_resolves` PASSED. Carried **IN-04**: a `test` citation also resolves to a helper or nested `def`. |
| T-27-33 | mitigate | `CE::test_the_markdown_view_is_generated_from_the_record` PASSED. The row's negative control was a tautology (WR-02) and is **superseded by** T-27-85 (27-13). |
| T-27-34 | mitigate | `CE::test_the_d2_residual_is_exactly_the_v3_0_pair` PASSED. It parses `19-CLOSE-MEASUREMENTS.md` directly (`CE:734`). |
| T-27-35 | mitigate | `CE::test_every_deferred_item_appears_once_in_the_debt_register` PASSED. `CE:724` pins `DI-25-05 == CARRIED_OPEN_DISCLOSED`. **Strengthened by** T-27-86 (WR-03). |
| T-27-36 | mitigate | The 27-06 record is superseded by 27-15/16. The committed `full_suite.summary_line` `3 failed, 4041 passed, 1 skipped in 4266.66s (1:11:06)` occurs verbatim in ledger § 27-16 Task 1. The superseded line `3 failed, 3980 passed, 1 skipped in 4063.47s (1:07:43)` occurs verbatim in § 27-06 Task 2. `exit_line` is `EXIT=1`, bound by T-27-120. Carried GC3-IN-01: the duration clause is bound to no ledger line. |
| T-27-37 | mitigate | Re-run: `grep -ci green docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` → `0`. The whole-file scan at `GR:1527` was restored byte-for-byte under R27-04 (A) (`cbe8695fe2`). `timeout_rerun` is a separate field (`null`). |
| T-27-38 | mitigate | Re-run digested diff `11fbac04aa..HEAD` → `EXIT=0`. The `## CERTIFYING RUN DIVERGED` stop is superseded by T-27-100 and T-27-112..114. |
| T-27-39 | mitigate | The ledger records the process probe and the single `.pytest-temp` before each run (`:15`, § 27-15 Task 1 steps 1-2). `scripts/claude_hooks/guard.py` (tracked, `:29`, `:96-99`) denies `--basetemp` and a concurrent `-m pytest`. It was observed live in this session, where it denied bare interpreter calls. The row cites the pre-relocation path `.claude/hooks/guard.py`, which the developer moved in `95e2d99b2f`. T-27-96 cites the current path. |
| T-27-40 | mitigate | Sink refusal test PASSED (R1). `evidence/` is absent at HEAD. The porcelain count is `265`. |
| T-27-41 | mitigate | The measurement's replay scenario paths are exactly the three `tests/fixtures/demo1a/golden/phase26-*/package.json`, pinned by `_replay_output_problems` (NC honest = 0). The suite command in the ledger carries `-p tests.aa4_suite_netblock`. |
| T-27-43 | mitigate | Re-run: `grep -c "Option selected (verbatim)"` over the skeleton at `6447215ef0` and at `007bc4ddb5` → `0`, `0`. `b254278153` carries 15 `NOT YET RULED`. `GR::test_every_ruling_section_is_unruled_or_carries_verbatim_provenance` PASSED. |
| T-27-44 | mitigate | `GR::test_the_record_carries_one_item_per_unfixed_failure_in_the_certification` PASSED. |
| T-27-45 | mitigate | `GR::test_no_option_label_carries_a_recommendation` PASSED. |
| T-27-46 | mitigate | `GR::test_the_derivation_marks_an_authorization_without_a_named_tuple_incomplete` and `::test_the_derivation_never_reads_an_unruled_item_as_anything_but_not_yet_ruled` PASSED. |
| T-27-47 | mitigate | `GR::test_the_profile_labels_state_the_measured_counts` PASSED. |
| T-27-48 | mitigate | The four named GR tests PASSED. The green-washed NC fires. **Strengthened by** T-27-69/T-27-70/T-27-72 (27-10, CR-01/CR-02/WR-09). |
| T-27-49 | mitigate | `GR::test_the_measurement_lists_every_modified_test_file_since_the_phase_start` PASSED. The recorded four paths equal the four `M` test files in `git diff --numstat 860f6aa110 HEAD -- tests/`. |
| T-27-50 | mitigate | `GR::test_the_measurement_names_the_certifying_commit_and_an_unchanged_certification` PASSED. The certification was last changed at `11fbac04aa` (`git log -1`). |
| T-27-52 | mitigate | `GR::test_the_profile_and_class_sections_list_every_excluded_control`, `::test_the_cert_section_quotes_the_certifying_summary_line_verbatim` and `::test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row` PASSED. **Strengthened by** T-27-76/T-27-77 (WR-05/WR-06). |
| T-27-53 | mitigate | `GR::test_the_questions_section_carries_no_recommendation_and_no_percent_sign` PASSED. |
| T-27-54 | mitigate | `GR::test_the_packet_names_no_candidate_target` PASSED. |
| T-27-55 | mitigate | `GR::test_the_drafts_are_labelled_agent_drafts_and_bind_placeholders` PASSED. Re-run: `git log 860f6aa110..HEAD -- CLAUDE.md` is empty. |
| T-27-56 | mitigate | `GR::test_every_phase_twenty_three_item_is_marked_not_a_demo1b_precondition` PASSED. |
| T-27-57 | mitigate | `GR::test_the_high_risk_list_is_derived_from_the_phase_twenty_seven_threat_registers` PASSED. It asserts ≥40 rows, parsed from the last block. |
| T-27-58 | mitigate | `GR::test_the_packet_presents_every_item_with_its_header_question_and_options_verbatim` PASSED. **Strengthened by** T-27-74 (CR-05). |
| T-27-59 | mitigate | `GR::test_every_class_placement_cites_its_evidence` PASSED. |
| T-27-60 | mitigate | Re-run: the in-tree `_line_has_offending_interpreter` and `_line_has_offending_runner` over every `27-REVIEW-PACKET.md` line → `[]`. The NC fires on an injected line. |
| T-27-61 | mitigate | `27-09-PLAN.md:10` `autonomous: false`; `:119` `checkpoint:human-verify gate="blocking"`. The skeleton was unruled before the gate (T-27-43). Every ruled section carries orchestrator AskUserQuestion provenance. The provenance test PASSED. |
| T-27-62 | mitigate (critical) | As T-27-61. The ruling commit `e92a5c7ad6` lists only the gate record. The orchestrator appended the 27-09 Task 2 status afterwards (`126c6db05d`). No executor-authored selection exists at any pre-ruling commit. |
| T-27-63 | mitigate | Derivation tests (T-27-46) and `GR::test_the_derivation_table_equals_derive_dispositions_over_the_record` PASSED. |
| T-27-64 | mitigate | Re-run: `K=2cdebf0c93` (packet) and `T=f94e9e076b` (last tracking commit before the ruling); `git rev-list --count K..T` → `0`. `git show --name-status e92a5c7ad6` → only the gate record. The three commits between Task 1 and the ruling (`8e99dd42f6`, `95e2d99b2f`, `074858bff6`) are the developer's own chore commits and touch no tracking file. |
| T-27-65 | mitigate | The gate-record file now reads `60 passed` (the row's `30` predates the 27-10..27-19 additions). The provenance-line requirement is enforced, and T-27-73 pins every ruling to `e92a5c7ad6`. |
| T-27-68 | mitigate | No rejection occurred: CERT was accepted, and R27-02 extends it. The gap plans 27-10..27-19 arose from code review and R27-01..R27-04, not from a rejection. `rev-list K..T` → `0` (T-27-64). |

### 27-10 .. 27-19 (gap-closure rows)

| ID | Disp. | Evidence |
|---|---|---|
| T-27-69 | mitigate | `GR::test_the_measurement_check_fires_on_an_omitted_certifying_failure` PASSED. In the NC, omitting a failure fires 3+1+1. The victim-id generalisation was ruled under R27-04 (B). |
| T-27-70 | mitigate | `GR::test_the_measurement_check_fires_on_a_self_supplied_residual_set` PASSED. |
| T-27-71 | mitigate | `GR::test_the_replay_output_check_fires_on_a_shadowed_or_non_reproducing_output` PASSED. `_replay_output_problems` = 0 on the honest record. Carried GC3-IN-02: `replay_exit_code` is checked for shape only. |
| T-27-72 | mitigate | `GR::test_the_summary_line_grammar_flags_unknown_clauses` PASSED. The WR-09 clean-run half is carried under T-27-123. |
| T-27-73 | mitigate | `GR::test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_ruling_commit` and its fires-on control PASSED. Re-run: `git diff --quiet e92a5c7ad6 HEAD -- 27-CHECKPOINT-DEMO1B-GATE.md` → `EXIT=0`. Carried GC-IN-05: text appended under another sub-heading is not pinned. |
| T-27-74 | mitigate | `GR::test_every_asked_item_records_exactly_its_offered_options_and_an_offered_selection` and `::test_the_offered_selected_and_table_checks_fire_on_a_tampered_record` PASSED. Carried GC-IN-04 is not exposed today, because every item is pinned at `e92a5c7ad6`. |
| T-27-75 | mitigate | `GR::test_the_derivation_table_equals_derive_dispositions_over_the_record` PASSED. |
| T-27-76 | mitigate | `GR::test_the_cert_section_quotes_the_v3_0_comparison_line_exactly` and `::test_the_cert_bar_check_fires_on_an_altered_comparison_line` PASSED. |
| T-27-77 | mitigate | `GR::test_the_packet_and_its_source_measurement_are_unchanged_since_the_ruling` and `::test_the_committed_packet_passes_the_fidelity_helper` PASSED. |
| T-27-78 | mitigate | Re-run: `git diff --numstat 21935cd43b b3ff32f67c -- GR` → `477 1`. The one deleted line is `-    measurement = _measurement()`, which is R27-03 (2). |
| T-27-79 | mitigate | `RP::test_main_exits_non_zero_under_a_shadowed_hayes_verify` and `::test_main_exits_non_zero_when_hayes_verify_resolves_outside_src_in_process` PASSED. |
| T-27-80 | mitigate | The three `RP::test_main_exits_non_zero_…` (empty set, unsealed, outside origin) PASSED. |
| T-27-81 | mitigate | `RP:446-448` asserts `"FAKE-REPLAY-CALLED" not in completed.stderr`, `run_root.exists() is False` and `evidence` absent. PASSED. |
| T-27-82 | mitigate | `RP::test_an_unplanted_fake_replay_reproduces_every_golden` and `::test_a_planted_marker_alone_makes_the_stripped_fake_not_reproduce` PASSED. |
| T-27-83 | mitigate | The sink test asserts `evidence` absent after the replay file (R1 order). `evidence/` is absent at HEAD. |
| T-27-84 | mitigate | Re-run: `git diff --numstat 9f513ac09b da2086797c -- RP` → `275 13`. All 13 removed lines occur in ledger § 27-12. `0` of them are `assert` lines. `GOV` missing-test check PASSED. |
| T-27-85 | mitigate | `CE::test_the_markdown_problems_helper_fires_on_an_edit_anywhere` PASSED. |
| T-27-86 | mitigate | `CE::test_every_debt_register_entry_is_covered_by_a_rule_and_the_closed_vocabulary` PASSED. |
| T-27-87 | mitigate | `CE::test_the_ledger_carries_exactly_one_disposition_per_failure` PASSED. |
| T-27-88 | mitigate | `GOV::test_every_tracked_demo0_artifact_hashes_to_its_v3_0_blob_under_the_pinned_clean_filter`, `::test_the_pinned_clean_filter_is_load_bearing_for_the_demo0_tree` and `::test_no_untracked_file_exists_under_the_demo0_directories` PASSED. The first compares per-path pinned hashes with v3.0 blobs, so it detects a real content change. The load-bearing control depends on one CRLF working copy (see T-27-117 and GC2-WR-03). |
| T-27-89 | mitigate | `CE::test_the_certification_supersedes_the_accepted_package_by_record` PASSED. The `supersedes` block names `f8d913d32d` and `e92a5c7ad6`, and states that it "does not state or assume that the CERT acceptance extends". R27-02 asked this. |
| T-27-90 | mitigate | Renamed test `CE::test_every_resolution_names_developer_commits_outside_the_phase_27_file_set` PASSED. It asserts that each developer commit's touched paths are outside the 27-01..27-17 file set. |
| T-27-91 | mitigate | `GR::test_every_certification_resolution_cites_the_developers_ruled_text` PASSED. Carried GC-IN-06: the citation is read from the record under test. The committed values are correct. |
| T-27-92 | mitigate | `GR::test_the_gate_item_set_and_unfixed_questions_are_unchanged_since_the_ruling` and `::test_the_gate_projection_check_fires_on_a_changed_unfixed_entry` PASSED. The gate record is unchanged since `e92a5c7ad6`. |
| T-27-93 | mitigate | Re-run: `grep -c "^DISPOSITION "` on the ledger at `ca2b3d18f2` → `9`, and at HEAD → `9`. |
| T-27-94 | mitigate | As T-27-28: `11fbac04aa..HEAD` over the 25 digested paths → `EXIT=0`. |
| T-27-95 | mitigate | Re-run: `git log -1 -- ledger` at `4e5478e136` equals itself. `git diff --name-only 4e5478e136 7d4bd9dbba` → only `27-15-SUMMARY.md`. The run-result commit `7b262ed14a` is the child of `7d4bd9dbba`. `GR::test_the_prediction_is_the_text_committed_at_the_prediction_commit` PASSED. |
| T-27-96 | mitigate | Ledger § 27-15 Task 1 steps 1-2: `ps -W … .venv` → `0`, and only `.pytest-temp` present. `scripts/claude_hooks/guard.py` denies basetemp and concurrent test runs (see T-27-39). |
| T-27-97 | mitigate | Re-run: `git diff --quiet 11fbac04aa 7d4bd9dbba -- <25 paths>` → `EXIT=0`. The negative control `11fbac04aa..074858bff6` → `EXIT=1`. |
| T-27-98 | mitigate | The renamed `GR::test_the_recertifying_measurement_records_supersession_and_pre_fix_reference` and `::test_the_recertification_measurement_check_fires_on_a_planted_inconsistency` leg (vii) PASSED. The helper pins `role`, `is_certifying_run is False` and `head != certifying_commit` (`GR:1175-1196`). |
| T-27-99 | mitigate | Legs (vi), (viii) and (ix) PASSED. The helper checks the summary line verbatim in `27-CLOSE-RULINGS.md`, `log_bytes_held`, and "not a developer ruling". |
| T-27-100 | mitigate | Leg (v) PASSED. DI-25-03b's lint node passes at HEAD (R2). |
| T-27-101 | mitigate | Legs (i)-(iv) PASSED. Carried GC-IN-07 (1): the PENDING branch has no end date but admits only the pinned node and predicted line. |
| T-27-102 | mitigate | Leg (x) PASSED. The helper compares `record_blob` with `git` at `92176e20b2`. |
| T-27-103 | mitigate | Re-run at HEAD: porcelain `265`, `evidence/` absent. The sink test PASSED. |
| T-27-104 | mitigate | `27-17-PLAN.md:11` `autonomous: false`; `:164` blocking gate. Re-run: `grep -c "^## R27-02"` over `27-CLOSE-RULINGS.md` at `37c845dc4b` (the last pre-gate commit) → `0`. R27-02 carries orchestrator AskUserQuestion provenance. |
| T-27-105 | mitigate (critical) | As T-27-104. The `supersedes.statement` (printed above) claims no acceptance. The extension was asked and ruled (`dda9140d23`, "Extends to re-certified"). |
| T-27-106 | mitigate | Re-run: `git diff --quiet e92a5c7ad6 HEAD -- 27-CHECKPOINT-DEMO1B-GATE.md` → `EXIT=0`. `git show --name-status dda9140d23` → only `27-CLOSE-RULINGS.md`. |
| T-27-107 | mitigate | Re-run: `git diff --numstat dda9140d23^ dda9140d23` → `20 0`. Summed deleted lines across the whole history of `27-CLOSE-RULINGS.md` → `0`. |
| T-27-108 | mitigate | Re-run: the parent of `dda9140d23` is `37c845dc4b`. The last tracking commit before it is `d7bfdf599e`, which is an ancestor, so `rev-list` → `0`. `--name-status` shows the rulings file only. |
| T-27-110 | mitigate | Re-run: `git diff --numstat 7d4bd9dbba 85ffebb1a9 -- GR` → `484 0`. The later deletions (`1be633926d` `32 10`, `cbe8695fe2` `2 14`) are outside `_measurement_problems` and were ruled by the developer under R27-04 (A restore, B allow). The net `85ffebb1a9..cbe8695fe2` deletion is only the R27-04 (B) victim-id lines. |
| T-27-111 | mitigate | Re-run over R27-02's recorded question and options: `grep -ci -e recommend -e prefer -e suggest` → `0`. The counts for `R27-03`, `MEASUREMENT-RECORD-PENDING` and `e92a5c7ad6` are `2`, `2` and `2`. |
| T-27-112 | mitigate | `GR::test_the_provenance_check_fires_on_a_pre_fix_run_or_a_transplanted_replay` PASSED. In the NC, `run_head` = either pre-fix commit fires provenance 3. |
| T-27-113 | mitigate | Same test (legs 1, 4, 5, 7, 10-14) and `::test_the_certifying_run_and_the_replay_ran_on_the_recertified_tree` PASSED. The short-token weakness GC2-CR-01 is **superseded by** T-27-125..127 (27-19). |
| T-27-114 | mitigate | Leg (2) asserts the `tests/test_demo1a_certification_replay.py` token. The re-run negative `11fbac04aa..074858bff6` → `EXIT=1`, differing in that path. |
| T-27-115 | mitigate | `GR::test_the_label_check_fires_on_a_swapped_or_invented_label` and `::test_every_failure_label_is_the_certifications_failure_id_for_its_node` PASSED. |
| T-27-116 | mitigate | `GR::test_the_prediction_check_fires_on_a_rewritten_prediction` and `::test_the_prediction_is_the_text_committed_at_the_prediction_commit` PASSED. The prediction text is read at `prediction_commit` through `git show`. The GC3-WR-01 residual concerns a precondition field, not the prediction text (see T-27-128). |
| T-27-117 | mitigate | `GOV::test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing` PASSED. **Carried GC2-WR-03 (W-3):** the `autocrlf="false"` leg is non-zero only because `generated/demo/demo_0_external_target_criteria.json` is a CRLF working copy of an LF blob. On a fresh LF checkout the leg goes red, which fails closed, and it proves only that config matters. The pin itself does not rest on the stat cache. Flagged for the developer in 27-19-SUMMARY § Carried and not ruled. |
| T-27-118 | mitigate | Re-run: `git diff --numstat 3add4494b7 d0976aa056` → GR `640 0`, GOV `92 0`. |
| T-27-119 | mitigate | `GOV:458-499` compares the real index bytes before and after, checks the scratch dir is outside `REPO_ROOT`, and checks the scratch index exists. PASSED. `core.autocrlf` is unchanged (`false`). Porcelain is `265`. Carried GC2-IN-03: a concurrent git writer can cause a false red. |
| T-27-120 | mitigate | Provenance test legs (8) and (9) PASSED. |
| T-27-121 | mitigate | Re-run: `git diff --quiet 3add4494b7 HEAD -- docs 27-CLOSE-RULINGS.md 27-CHECKPOINT-DEMO1B-GATE.md` → `EXIT=0`. The ruling pin test PASSED. |
| T-27-122 | mitigate | As T-27-20. The sweep regex covers `27-18-PLAN/SUMMARY` and the ledger. |
| T-27-125 | mitigate | `GR::test_the_strict_ledger_binding_fires_on_short_tokens_swapped_digests_and_malformed_records` and `::test_the_strict_ledger_binding_holds_on_the_committed_record` PASSED. In the NC, sealed path `"0"` fires strict_ledger 3. |
| T-27-126 | mitigate | The same test's legs (5), (6), (18) and (19) PASSED. |
| T-27-127 | mitigate | The same test's legs (7)-(10), (15) and (16) PASSED. |
| T-27-128 | mitigate | `GR::test_the_strict_prediction_binding_fires_on_trivial_tokens_or_a_partial_node_id_list` and `::test_the_strict_prediction_binding_holds_on_the_committed_record` PASSED. In the NC, `head_at_task1="0"` fires, and the node-id subset fires. **Residual GC3-WR-01 (W-1), reproduced:** `head_at_task1` set to the pre-fix certifying commit `f8d913d32d…` or to `11fbac04aa…` gives **0 problems from all ten helpers**. The binding accepts *any* 40-hex span of the 27-15 Task 1 section. That is outside the row's named instances (short spans, subsets, supersets, reorderings), and it is a record-field-only fail-open of the precondition claim, not of the suite or replay provenance. The row closes on what it names, and the residual is reported. **Re-audit: the residual is closed by 27-20 (GC3-WR-01, T-27-140).** `_head_at_task1_parent_problems` (`GR:4689-4726`) requires `head_at_task1 == git rev-parse --verify <prediction_commit>^`. All three values above now give 1 problem each, while `_strict_prediction_text_problems` still gives 0. The shape gate runs before git. |
| T-27-129 | mitigate | **CLOSED at re-audit (OPEN at `9e71a1afd4`).** The row's named outcome tests are unchanged and still pass. The D27-13 half they could not enforce is **superseded by T-27-139**: `GR::test_the_timeout_admission_check_caps_two_requires_the_prefix_and_the_rerun` leg (1) is exactly the five-planted/no-rerun shape, and it asserts 2 problems (`exceed the pre-registered two`, `timeout_rerun`). `::test_the_timeout_admissions_hold_on_the_committed_record` applies the cap to the committed record. Both PASSED (run 3). RED at `78f84701a3` failed on the stub (`assert 0 == 2`, ledger § 27-20 Task 1 step 10). The re-audit reproduction and mutation kills are in § Re-audit. `_prediction_outcome_problems` alone still admits any count (T-27-147, accepted low). |
| T-27-130 | mitigate | The named legs PASSED. Carried GC3-IN-03: an unhashable `failed_node_ids` entry still raises in `_prediction_outcome_problems`, which fails closed. |
| T-27-131 | mitigate | The `prediction_commit = "--output=x"` leg with a raising `subprocess.run` recorder, and the purity legs, PASSED. |
| T-27-132 | mitigate | Leg (17), token `unpaired backtick`, PASSED. |
| T-27-133 | mitigate | Re-run: `git diff --numstat b8d0250ec5 c5dddbb4ff` → GR `765 0`. `b8d0250ec5..HEAD -- tests/` shows only GR `765 0`. The missing-test check PASSED. Re-audit: at `6761b82232` the same range reads GR `1147 0`. The difference is 27-20's `382 0`, and deletions are still `0`. |
| T-27-134 | mitigate | Re-run: `git diff --quiet b8d0250ec5 HEAD -- docs GOV 27-CLOSE-RULINGS.md 27-CHECKPOINT-DEMO1B-GATE.md` → `EXIT=0`. |
| T-27-135 | mitigate | As T-27-20. The sweep covers `27-19-PLAN/SUMMARY`. |
| T-27-138 | mitigate | Leg (20), `removed_paths` equality, PASSED. |

### 27-20 (gap-closure rows, re-audit)

| ID | Disp. | Evidence |
|---|---|---|
| T-27-139 | mitigate | Both named tests exist (`GR:4729`, `GR:4749`) and PASSED (run 3). Legs (1)-(8) and (11) assert exact counts and tokens. The five-planted/no-rerun shape was reproduced independently and gives 2. The holding test reads `## 27-15 Task 1` at `prediction_commit` through `_git_show_text` and asserts the phrase "Two `TimeoutExpired` failures in `tests/test_demo0_terminal_determinism.py`". The mutants cap=5, no cap, no rerun, no prefix and no file-name check are each killed. RED on the stub is in ledger § 27-20 Task 1 step 10. |
| T-27-140 | mitigate | `GR::test_the_head_at_task1_check_fires_on_a_non_parent_commit_or_an_unvalidated_value` legs (1)-(4) and `::test_head_at_task1_is_the_first_parent_of_the_prediction_commit` PASSED. Independently, `f8d913d32d…`, `11fbac04aa…` and blob `c04c2bee21…` each give 1 problem. Re-run: `git rev-parse 4e5478e136…^` equals the committed `ca2b3d18f2…` (ledger step 5, and the helper returns `[]` on the record). The no-compare, swallowed-error and `^^` mutants are killed. Uppercase hex is rejected by `_HEX40_RE`, which fails closed. |
| T-27-141 | mitigate | Leg (5) swaps `subprocess.run` and the module-global `_git_show_text` for a raising recorder, then asserts the exact `is not a 40-hex commit id` wording for both fields and `recorded == []`. Leg (12) of the cap test does the same for `_timeout_admission_problems`, which contains no git call (`GR:4629-4686`). The shape-gate-removed mutant is killed with `git was called`. `_git_rev_parse_parent` passes argv as a list with no shell, and its only caller runs the shape gate first (`GR:4707-4718`). |
| T-27-142 | mitigate | Cap-test legs (9) and (10) (including `{}`) and head-test leg (6) (`{}` → exactly 2) PASSED. The raises-instead-of-reports mutant errors the test. |
| T-27-143 | mitigate | Re-run: `git diff --numstat ac6149cc6f cce50ed201 -- GR GOV` → `382 0 GR` only, with no GOV line. `ac6149cc6f..HEAD -- tests/` gives the same. `GOV::test_no_test_function_present_at_the_phase_start_is_missing_at_head` PASSED. The new block begins after the former last line (`GR:4587`, banner `:4590`). |
| T-27-144 | mitigate | Re-run: `git diff --quiet ac6149cc6f HEAD -- docs GOV 27-CLOSE-RULINGS.md 27-CHECKPOINT-DEMO1B-GATE.md 27-SECURITY.md` → `EXIT=0`. This was taken before this re-audit edited 27-SECURITY.md, which is the one file the orchestrator dispatched it to write. `GR::test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_ruling_commit` PASSED. GC2-WR-03 remains unruled. |
| T-27-145 | mitigate | `GOV::test_no_phase_twenty_seven_document_invokes_an_unbound_interpreter` PASSED (run 3). `_SWEPT_DOCUMENT_RE` `^27-(?:\d{2}-(?:PLAN\|SUMMARY)\|RED-OBSERVATIONS\|REVIEW-PACKET)\.md$` reaches `27-20-PLAN.md`, `27-20-SUMMARY.md` and the ledger. Its injected-line control PASSED. |
| T-27-146 | accept (medium) | See Accepted risks log. |
| T-27-147 | accept (low) | See Accepted risks log. |

## Warnings

- **W-1 (GC3-WR-01, bears on T-27-128/T-27-116).** Reproduced here. `head_at_task1` binds to any
  40-hex code span of the prediction section, including the superseded pre-fix certifying commit
  and blob ids. It is not a fail-open of suite or replay provenance. No accept row covers it
  because it post-dates 27-19.
  **Closed by 27-20 (re-audit).** GC3-WR-01 is closed by `_head_at_task1_parent_problems`, whose
  named checks are those of T-27-140 and T-27-141. The three reproduced values now each give 1
  problem, the mutants that disable the comparison are killed, and the committed record passes.
  This bears on T-27-128: its residual is no longer carried. T-27-116 is unaffected, because it
  concerns the prediction text.
- **W-2 (T-27-51 rationale).** The accept rationale says each modified-test statement is "the
  agent's judgement, labelled as such". No such label exists in either measurement record. The
  developer's CERT and R27-02 acceptances do cover the measurement record by name. The orchestrator
  may want to correct the rationale or add the label (additively) in a later phase.
- **W-3 (GC2-WR-03, bears on T-27-117/T-27-88).** The "load-bearing" DEMO-0 controls depend on one
  CRLF working-tree copy. This fails closed on other checkouts. It is carried and flagged for the
  developer, and has not been ruled.

Re-audit status: W-1 is closed by 27-20. W-2 and W-3 are unchanged and still open as warnings;
neither is a blocker. The re-audit raised no new warning. Two informational notes follow, and
neither is a fail-open. First, the new cap is enforced by its holding test over the committed
record, not inside `_measurement_problems`. That is the effective gate, and T-27-147 discloses it.
Second, `_HEX40_RE` rejects uppercase hex that git would accept, which fails closed.

## Unregistered flags

None. Every `## Threat Flags` section in 27-05, 27-07, 27-09..27-11 and 27-14..27-19 SUMMARY reads
"None", and each maps its surface to its own register.

One informational note, which is not a flag: DI-25-03b's developer resolution moved the enforcing
hook to `scripts/claude_hooks/guard.py`. It is tracked, and its registration lives in the
developer's user-level settings outside the repository. T-27-39 still cites the old path, and
T-27-96 cites the new one.

Re-audit: `27-20-SUMMARY.md` § Threat Flags reads "None beyond this plan's own threat register"
and maps its surface to T-27-139..T-27-147. The one new subprocess surface,
`_git_rev_parse_parent`, is registered as T-27-141 and verified above. No unregistered flag was
found.

## Audit hygiene

- Only this file was written. The probes and outputs live in the session scratchpad.
- Interpreter: `./.venv/Scripts/python.exe` only. There were two targeted pytest processes, run
  sequentially, with no `--basetemp`. The full suite was not run.
- `evidence/` is absent. The porcelain count was `265` before this file was added.
- No ruling was re-ruled, questioned or edited. `27-CHECKPOINT-DEMO1B-GATE.md` and
  `27-CLOSE-RULINGS.md` were read only.
- Re-audit: only this file was modified. There was one targeted pytest process (run 3), with the
  G1 probe at `0` beforehand and no basetemp. The in-memory script lives in the session
  scratchpad. Porcelain was `265` and `evidence/` was absent before the edit. No ruling (P23-7,
  CERT, R27-01..R27-04) was re-ruled, questioned or edited.
