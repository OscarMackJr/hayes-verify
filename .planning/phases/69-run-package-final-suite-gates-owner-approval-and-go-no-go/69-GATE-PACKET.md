# Phase 69 -- owner-approval gate packet (DGATE-01, D69-03)

Plan: 69-12 (`.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-12-PLAN.md`, sha256
`398aa6ac76703aab0df3b530cb63a73756dbf8df0ee2420a83dc0cbb6043265e`, not edited). Dispatch rule:
`.planning/v6.6-DISPATCH-RULE.md`. Rules: 69 § Common (69-01-PLAN.md). Prepared 2026-12-04 at HEAD
`55312edd1532eeb81bd405002538628e2a586d35` (the R69-17 record).

This packet is what the developer reads before answering the owner-approval question. It is agent-prepared and rules
nothing. The question and options below are agent-prepared; none is marked Recommended, because the decision is the
owner's. The answer is recorded verbatim by the orchestrator in its own record, 69-CHECKPOINT-OWNER.md. No answer
applies anything or authorizes a run in v6.6.

## 1. The run package (DPKG-01), sha256 measured 2026-12-04

Added by C69-P `ce9ea1516883216bd19b906cba074ae352deb469` (the five drafts) and C69-T
`ee72c4e29490165da79778d3d52a30c08e512336` (the test). Each working-tree copy equals HEAD, and each digest equals the
one 69-08-SUMMARY.md recorded.

| File | Bytes | sha256 |
|------|-------|--------|
| `docs/v66_run_package/RUN_REQUEST_DRAFT.json` | 959 | `2d4f1b93ee86e2afa09f3a6b65171ca5259d3f91f7266d0da363cdd4e8349835` |
| `docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json` | 339 | `4f1ec74b61e6cf3c48ad3293e2b626fc93b58e36773d3a85c786dc1d14192956` |
| `docs/v66_run_package/RUN_PACKAGE.md` | 3427 | `fd75ff872172ae292f6942feacd6e9fed1875940ef5420e5bb7c227bef487399` |
| `docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md` | 1832 | `91b9661f6e5bcb475d2a436ead53fd459b35c5c3c1f9db737e099160353b8331` |
| `docs/v66_run_package/WALKTHROUGH.md` | 2594 | `c4e6e30b694c4a69eb1942d0d1176a1f5dd07fda5815508df891712ae49ddd09` |
| `tests/test_v66_run_package.py` | 12419 | `43ee40eb3ce49e67c7874f53d8a2789741108f52d4ab2a3e9f9927e0601f1907` |

For reference, the module the drafted `!` fetch command runs, `src/hayes_verify/riskmvp_fetch.py`, is 34204 bytes,
sha256 `3fb00b51c5bb72f2ffdd302132b7f156c5eee78919abe697da4c30cb1ce26e86` (last changed by 69-16, `eed37552e7`).

What the package holds (from `RUN_PACKAGE.md`): a run request for `https://github.com/oscarmackjr-twg/RiskMVP` at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7` under the 2.0.3 profile and its 21 controls; the run authorization draft
`RSA-V66-RISKMVP-42AA362C` without `window_start_utc` / `window_end_utc` (D69-01), so the run's stage 3 refuses it
as drafted; the two `!` command lines (fetch, then run) for the developer to start in a later milestone; an agent draft
of a one-run CLAUDE.md amendment, not adopted; and a walkthrough.

## 2. The synthetic-controls label (DSYN-01, R69-01)

Byte-equal in `RUN_PACKAGE.md`, `WALKTHROUGH.md` and the `synthetic_controls_label` field of
`docs/run_service/TERMINAL_RECORD_GOLDEN.json`:

> Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.

R69-01: the assessment package (`package.json`) built by the run stays unlabelled; the label is carried by the run
package, the terminal record and the walkthrough.

## 3. The final six-shard suite (DREG-01, SC3)

69-COMPARE.md, commit C69-C `f03b4a4b5a723d97793351406c717cff6050614c` (`docs(69-11): final-suite comparison with
BASE65 (DREG-01, SC3)`), sha256 `810883366edcfbc26081521a6e56199d33f313bd08dd3c7d736e132ce83cf256`. Its result line,
verbatim:

`FINDINGS 1 (R69-07: the one pre-registered GONE node)`

- The one finding is the single `CLASS.baselined` line for
  `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place`, pre-registered as `# GONE` in
  C69-X. R69-07 (`9d1350c057800f85ab3f928363589404767c27b0`) admits exactly that one finding for 69-11.
- R69-17 (`55312edd1532eeb81bd405002538628e2a586d35`, developer selection "Extend R69-07 (Recommended)"): in 69-12
  and 69-13 this recorded line satisfies the `FINDINGS 0` precondition and STOP rule. No plan or test is edited. The
  string `FINDINGS 0` occurs in 69-COMPARE.md only in its line-12 sentence citing the 69-11 plan's requirement; no
  result line in the file reads `FINDINGS 0`.
- Judge result: BASE65 judge `REAL_OK`, 0 `DIFF` lines, judge exit 0.
- Suite: `SUMMARY 10 failed, 9524 passed, 1 skipped in 8837.27s`; `NODES BASE65 9395 RUN 9535 NEW 141 FLIPS 5
  DESELECTED 1`. All six shards ran at FROZEN `f82ae03ab0d720686e0618b8dfb08e07c66a580e`. 69-11 SUMMARY:
  `8535dff19851a6ccab4aa8c5bbf167ad0f3e1b90`.

## 4. DOUT-01 files applied in 69-07

C69-A `f3eb710b1d0825b3cbb2faac315f3ace14244224` (`test(69-07): apply the ruled Phase 69 outputs (DOUT-01,
DSYN-01)`) wrote exactly the ten admitted files Y01..Y10 at their ruled afters:

| Id | Path |
|----|------|
| Y01 | `docs/run_service/TERMINAL_RECORD_GOLDEN.json` |
| Y02 | `tests/test_run_service_entry.py` |
| Y03 | `tests/test_run_service_replay.py` |
| Y04 | `tests/test_run_service_resume.py` |
| Y05 | `tests/test_run_service_crash_matrix.py` |
| Y06 | `tests/test_run_service_retained_seal.py` |
| Y07 | `tests/test_run_service_command.py` |
| Y08 | `tests/test_run_service_duplicate.py` |
| Y09 | `tests/test_run_service_ledger.py` |
| Y10 | `tests/test_run_service_terminal.py` |

## 5. GATE-02

`docs/demo3/RUN_REQUEST_RULING_RECORD.json`: 18636 bytes, sha256
`38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0` (equal to the P0 pin), `authorization_status`
`NO_RUN_AUTHORIZED`. It stands whatever the owner answers
(`tests/test_v66_gate_records.py::test_gate_02_ruling_record_is_unchanged_and_no_run_authorized`).

## 6. The gate questions (extracted from 69-09-PLAN.md `#### EXACT gate-questions`, not retyped)

Extracted with the 69 § Common EXTRACT command to `69-12-gate-questions.txt`. The four lines, verbatim:

```text
OWNER_QUESTION: Owner approval (DGATE-01). The Phase 69 run package in docs/v66_run_package/ drafts one later run against https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7 under the 2.0.3 profile and its 21 controls: a run request, an RSA-V66-RISKMVP-42AA362C authorization draft with its window unset, the exact ! fetch and run commands, a CLAUDE.md amendment drafted and not adopted, and a walkthrough. Controls 030, 052, 062 and 075 are labelled synthetic. The final six-shard suite is recorded in 69-COMPARE.md. As owner of the target repository, do you approve this package for a run in a later milestone? Approval applies nothing and authorizes no run in v6.6; GATE-02's NO_RUN_AUTHORIZED stands. Options are agent-prepared.
OWNER_OPTIONS: `Approve the run package`; `Do not approve`.
GONOGO_QUESTION: Go/no-go (DGATE-01). Your owner-approval answer is recorded in 69-CHECKPOINT-OWNER.md. Go means a later milestone may open for the one run, with the drafted CLAUDE.md amendment appended then, the RSA- window filled by you and both ! commands run by you. No-go means no run is prepared further. Milestone v6.6 ends at this record whatever the answer, and no run, fetch or network access happens in v6.6. Go or no-go? Options are agent-prepared.
GONOGO_OPTIONS: `Go`; `No-go`.
```

- Asked now, in 69-12: `OWNER_QUESTION` with `OWNER_OPTIONS`, the options in the order shown.
- For reference only: `GONOGO_QUESTION` with `GONOGO_OPTIONS` is asked only in 69-13, after the owner-approval record
  exists.
