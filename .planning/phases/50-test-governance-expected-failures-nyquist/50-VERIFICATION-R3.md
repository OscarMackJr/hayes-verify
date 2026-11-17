---
phase: 50-test-governance-expected-failures-nyquist
round: 3
verified: 2026-11-17T16:52:36Z
head_at_verification: aa53b1c308
status: human_needed
score: 5/5 roadmap success criteria verified (SC5 at the Phase 50 close commit eb5d857f8d; its committed check is red at HEAD, finding V50R3-01)
previous_report: 8bedd97216
overrides_applied: 0
re_verification:
  previous_report: 8bedd97216
  previous_status: human_needed
  previous_score: 4/5 (SC2 not fully closed, as ruled under R50-27)
  gaps_closed:
    - "SC2 / HTST-04: carried open by R50-27, left unticked at Phase 50 close by R50-29, closed by the 51-01 commit 3e187430b5 and ticked by hand under D51-03"
    - "Round-2 human item 1 (HTST-04 requirement state): answered by R50-29 at Phase 50 close, then ticked under D51-03 after the 51-01 fix"
    - "Round-2 human item 2 (T-50-114, T-50-115, T-50-122): R50-30 recorded it as Phase 51 governance debt; gate item R50_30 answered for exactly those three ids"
  gaps_remaining: []
  regressions:
    - "50-SC5-RECONFIRM-CHECK.py.txt prints PROBLEMS 321 at HEAD (all p6, tests/test_run_service_store_gates.py changed by Phase 51); green when rebound to eb5d857f8d (V50R3-01)"
gaps: []
human_verification:
  - test: "Decide how the HEAD-red SC5 re-confirmation check is to be read (V50R3-01)"
    expected: "The developer says whether SC5 evidence is judged at the Phase 50 close commit (where the check prints PROBLEMS 0 and SELF-TEST 10/10), or whether the check, or a record, must be brought in line with HEAD"
    why_human: "The check compares re-run node lists to HEAD bytes by design. Phase 51 code commits made it red. No ruling found names this; the verifier does not decide it"
---

# Phase 50: Test Governance, Expected Failures & Nyquist -- Verification Report (round 3)

**Phase goal (ROADMAP § Phase 50):** The test-governance debt is closed or ruled (crash-matrix
T-44-118/119/120 with IN41-05, the remaining DEBT_ALL test-governance items, the estimate-row suffix).
Each of the 13 `EXPECTED_FAILED_IDS` is diagnosed before any fix, then fixed or kept by ruling, with
`../ems` unchanged. Then each v6.0 VALIDATION.md is brought to Nyquist compliance, or its gaps are
recorded as ruled residuals.

**Verified:** 2026-11-17T16:52:36Z at HEAD `aa53b1c308`, porcelain 268 (before and after).
**Status:** human_needed
**Re-verification:** Yes, round 3. Round 2 is `8bedd97216` (human_needed 4/5). This file does not edit it.
Authority: v6.2 start ruling Q13, selected option "Round-3 re-verification (Recommended)"
(`.planning/v6.2-MILESTONE-START-RULINGS.md:214-226`), and D52-03 "Record, carry to gate (Recommended)"
(`52-CONTEXT.md:56-57`).

This verifier rules on nothing. It is an agent. Where a developer judgement is needed, it says so and
carries the item as a finding. It treats no item as approved beyond what the cited ruling's question named.
Python was invoked only as `./.venv/Scripts/python.exe`. Scratch files are only `v3-*` in this session's
scratchpad (`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\da116460-eb6d-4d13-9716-ffd91aea5d61\scratchpad`).
**No pytest was run.** Two foreign Python processes stayed up through the session (`ps -W | grep -ic "pytho[n]"`
printed 2, from another session's sibling EMS work), so the precondition was never met. Test evidence comes
from committed node lists, committed checks and an in-memory AST probe that imports the test module and does
not run it.

## What changed since round 2

`git log 8bedd97216..HEAD -- .planning/phases/50-test-governance-expected-failures-nyquist` lists:
- `00c6504ab1`: code review round 3 (CR50R3-W1, W2, I1-I3).
- `2b7b2c0f93`: rulings R50-28..R50-30 (`50-RULINGS-EXECUTE.md:358-400`).
- `137021dae0`: gap plan 50-16.
- `418bf1eaee` (50-16, CR50R3-W2, R50-28): `real_inputs()` in `50-SC5-RECONFIRM-CHECK.py.txt` refuses a
  non-zero `git diff` exit, and a new self-test case s10 covers it. It changes only that file (+32/-6).
- `eb5d857f8d`: the 50-16 SUMMARY. This is the last Phase 50 commit.
- `6f573646a6`: 52-02's metadata back-fill of SUMMARY frontmatter.

Phase 51 then changed `tests/test_run_service_store_gates.py`, starting at `3e187430b5` (51-01), then
`2e14f34eec` (51-12), `3def60c227` (51-16) and later commits. It also changed `tests/suite_estimates.json`
and `tests/suite_shards.json`. `tests/test_run_service_crash_matrix.py` and `tests/test_run_service_pins.py`
are unchanged since `8bedd97216`.

## Coverage of 418bf1eaee (plan 50-16)

Run unpiped from the repo root at HEAD `aa53b1c308`:

`./.venv/Scripts/python.exe .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt`
(EXIT=1). It printed 321 identical-form lines, each:

```
PROBLEM p6 42:46: .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt taken at other bytes of tests/test_run_service_store_gates.py
```

and then, verbatim:

```
MAPPED 86
ROWS ON CHANGED FILES 15
ROWS ON RERUN FILES 38
PROBLEMS 321
```

`... 50-SC5-RECONFIRM-CHECK.py.txt --self-test` (EXIT=1) printed one line, verbatim (list truncated by the
check itself to three entries):

```
SELF-TEST real inputs give problems: ['p6 42:46: .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt taken at other bytes of tests/test_run_service_store_gates.py', 'p6 42:46: .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt taken at other bytes of tests/test_run_service_store_gates.py', 'p6 42:46: .planning/phases/50-test-governance-expected-failures-nyquist/50-15-RERUN-NODES.txt taken at other bytes of tests/test_run_service_store_gates.py']
```

So at HEAD the check refuses, and it gives no s1..s10 verdict. The only problem kind is p6, which compares
the 50-15 re-run node list's commit `9fb0866630` bytes of `tests/test_run_service_store_gates.py` with HEAD's
bytes. Round 2's Caveat (`50-VERIFICATION.md`, § Caveat) predicted exactly this for any later code commit.
The commits that caused it are Phase 51's, not 50-16's.

**Rebound to the Phase 50 close.** Scratch `v3-sc5-at-commit.py` loads the committed check by `runpy`. It
rebinds the module's `git` in memory so that every `HEAD` read means a given commit. It changes no logic and
writes nothing.
- At `eb5d857f8d`: `MAPPED 86`, `ROWS ON CHANGED FILES 15`, `ROWS ON RERUN FILES 38`, `PROBLEMS 0`, EXIT=0.
- `--self-test` at `eb5d857f8d`: s1..s9 each `ok` with its own kind (p1, p2, p3, p4, p5, p6, p7, p8, p7),
  `s10 ok refusal: REFUSED git diff on a non-zero exit`, `SELF-TEST 10/10`, EXIT=0.

This reproduces the 50-16 SUMMARY's claim (`SELF-TEST 10/10`, PROBLEMS 0) at the commit it was made at. The
s10 body (`:267-283`) rebinds `git` so that `diff` returns `(128, b"")` and requires the `REFUSED git diff`
SystemExit, and `real_inputs()` raises it at `:157-159`. CR50R3-W2's fail-open is closed in the code. The
50-16 threat rows were audited from the last `<threat_model>` block: 5 rows, 3 `mitigate`, 2 `accept`.
T-50-126 names the `--self-test`. T-50-127 names the no-argument run "must print ... PROBLEMS 0". That named
command fails at HEAD today (V50R3-01). T-50-129 accepts under R50-28, quoted verbatim. T-50-SC accepts
because the plan installs nothing.

## Round-2 human items, as settled later

**1. HTST-04's requirement state.** At Phase 50 close, R50-29 answered it with the selected option
(verbatim) "Leave HTST-04 unticked; close Phase 50 (Recommended)" (`50-RULINGS-EXECUTE.md:372-384`). It was
then settled under D51-03.
- `51-CONTEXT.md:73` reads: "**D51-03 HTST-04 is ticked by hand once the fix is verified:** "By hand after
  fix + verify (Recommended)"".
- `.planning/milestones/v6.1-REQUIREMENTS.md:179` reads: "| HTST-04 | Phase 50 | Complete (2026-11-10, by
  hand, D51-03): the self-key rule-(c) escape that R50-29 left not fully closed and R50-27 carried open to
  the Phase 51 gate is closed by the 51-01 commit 3e187430b5ef230ca0c6f200f2c168e829721bc5 ...". The box is
  ticked at `:113`.
- `51-VERIFICATION.md:77` reads: "| HTST-04 | SATISFIED (closed in 51-01, 3e187430b5) | REQUIREMENTS.md:153
  derivation. ...". The `:153` it cites is the live REQUIREMENTS.md line before archiving. Its archived copy
  is `v6.1-REQUIREMENTS.md:179`.
- Commit `3e187430b5` (`test(51-01): rule-(c) namespace allowlist beside the denylist, 33 family plants,
  R1b (D51-01, R51-01, HTST-04)`) adds 355 lines to `tests/test_run_service_store_gates.py` and adds
  `51-RED-OBSERVATIONS.md`.
- In-memory probe at HEAD (`v3-selfkey-probe.py`; it imports the test module and does not run it):
  `namespace_allowlist_problems` on the store module gives `[]` with inventory equal to
  `STORE_NAMESPACE_SHAPES`. The four self-key forms are `globals()['namespace']`, `namespace['namespace']`,
  `vars()['namespace']` and `locals()['namespace']`. `_allowlist_on` refuses each one: `SELFKEY 4/4 caught`.
  The four named tests exist at `tests/test_run_service_store_gates.py:2801, :2808, :2817, :2840`.
- Because no pytest ran, their green status rests on the derivation at `v6.1-REQUIREMENTS.md:179` and on
  `51-VERIFICATION.md:77`, not on this verifier.

**2. T-50-114, T-50-115 and T-50-122 (session-scratchpad scripts named as checks).**
- R50-30 selected (verbatim) "Record it as Phase 51 governance debt (Recommended)"
  (`50-RULINGS-EXECUTE.md:386-398`).
- At the v6.1 gate the item was put as R50_30 in `51-CHECKPOINT-CLOSING-GATE.md` (`:129`), with
  "**Covers ids:** T-50-114, T-50-115, T-50-122" (`:133`). The ruling line (`:141`) reads, verbatim:

  **Option selected (verbatim):** "Accept the outcome as recorded"

- Its question says "An answer covers only the ids this question names". So this answer covers only
  T-50-114, T-50-115 and T-50-122. It does not cover the same scratch-script pattern used by some 50-13 and
  50-14 rows, which R50-30's question mentions. This report does not extend it to them.

## Goal Achievement

### Observable truths (ROADMAP success criteria SC1..SC5)

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| SC1 | Non-3.12 interpreter fails the label-set check by name (T-44-118); introspection class widened with named tests or acceptance recorded (T-44-119) | VERIFIED | `tests/test_run_service_crash_matrix.py` is unchanged since `8bedd97216` (`git diff --stat` lists only suite_estimates/suite_shards). `test_the_enumeration_label_set_fails_closed_off_win32_3_12` is at `:8523`. Round-2 evidence stands. CR50R2-W1 was carried under R50-20 and answered at the gate in P50_15 (`51-CHECKPOINT-CLOSING-GATE.md:97-111`, "Accept the outcome as recorded", for the ids it names only). |
| SC2 | CRLF-only change detected unless allowlisted (T-44-120) with the IN41-05 HEAD leg; porcelain unchanged; DEBT_ALL items each fixed with a named test or recorded; UR44-07 rows name a check or `accept` | VERIFIED (ruled within Phase 50, closed in Phase 51) | `tests/test_run_service_pins.py` is unchanged since round 2. `test_the_crlf_allowlist_is_load_bearing` is at `pins.py:202` and `test_every_pinned_file_has_its_opening_blob_at_head` at `:259`. `test_the_head_blob_allowlist_is_load_bearing` is at `crash_matrix.py:8800`. Porcelain is 268. `50-RECORD-CHECK` prints PROBLEMS 0 / SELF-TEST 6/6, and `47-DEBT-ALL-CHECK` prints ENTRIES 67/67, IDS 107/107, PROBLEMS 0 / 5/5. Round 2's shortfall (self-key, R50-27) was ruled within Phase 50 (R50-27, R50-29) and closed by `3e187430b5`. HTST-04 was ticked under D51-03, and the verifier's probe catches 4/4 self-key forms (above). |
| SC3 | No `(h:mm:ss)` suffix in `tests/suite_estimates.json`; through the shard procedure; partition test passes | VERIFIED | `grep -cE '\([0-9]+:[0-9]{2}:[0-9]{2}\)' tests/suite_estimates.json` gives 0 at HEAD. That file and `suite_shards.json` gained Phase 51 rows (+10, +3/-1). `test_no_estimate_summary_line_carries_a_clock_suffix` is at `tests/test_suite_shard_six_tools.py:355`. The partition test was not re-run (no pytest, see above). |
| SC4 | Diagnosis of all 13 committed before any fix; each fixed or kept by ruling; list changes only as ruled; `../ems` HEAD and status equal | VERIFIED | Re-run unpiped at HEAD: `50-XF-CHECK` PROBLEMS 0 / 10/10; `50-XF-KEPT-CHECK` 0 / 4/4; `50-CHECKPOINT-XF-CHECK` 0 / 9/9; `50-EMS-CHECK` RECORDS EQUAL, 0 / 5/5; `50-EXTRA-RUN-CHECK` 0 / 11/11; `50-GATE-CHECK` 0 / 10/10. The verifier did not touch the EMS tree; the check reads the committed records. |
| SC5 | 40..46-VALIDATION.md each compliant, or each gap a developer-ruled residual citing the ruling, written after the last code commit of phases 48-50; any added test in `tests/suite_shards.json` | VERIFIED at the Phase 50 close (`eb5d857f8d`); committed check red at HEAD (V50R3-01) | All seven 40..46-VALIDATION.md files are byte-unchanged since `8bedd97216` (`git diff --quiet`, each exit 0). `50-NYQUIST-CHECK` 0 / 11/11 and `50-CHECKPOINT-NYQ-CHECK` 0 / 10/10 at HEAD. For the ordering leg, R50-21 (verbatim "Record-only re-confirmation (Recommended)") rests on `50-SC5-RECONFIRM-CHECK`. That check prints PROBLEMS 0 and SELF-TEST 10/10 when rebound to `eb5d857f8d`, but PROBLEMS 321 at HEAD, because of Phase 51 edits to store_gates (not Phase 48-50 code). Whether SC5 is judged at the close commit or at HEAD is a developer judgement, carried as V50R3-01. |

**Score:** 5/5 verified, with SC5 verified at the Phase 50 close commit. The HEAD reading is carried as a finding.

### Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| HTST-01, HTST-02, HTST-03, HTST-05 | SATISFIED | SC1-SC3 above; archived derivations at `v6.1-REQUIREMENTS.md:176-178, :180` |
| HTST-04 | SATISFIED (closed in Phase 51, ticked under D51-03) | `v6.1-REQUIREMENTS.md:179`; `51-VERIFICATION.md:77`; `3e187430b5`; probe SELFKEY 4/4 |
| HXF-01, HXF-02 | SATISFIED | SC4 above |
| HNYQ-01 | SATISFIED at `eb5d857f8d`; see V50R3-01 | SC5 above; the 50-16 SUMMARY lists `requirements-completed: [HNYQ-01]` |

### Behavioral spot-checks and probe execution (unpiped, outputs in `v3-*.out`)

| Check | Record mode | `--self-test` | Status |
|---|---|---|---|
| `50-XF-CHECK` | PROBLEMS 0 | SELF-TEST 10/10 | PASS |
| `50-XF-KEPT-CHECK` | PROBLEMS 0 | 4/4 | PASS |
| `50-CHECKPOINT-XF-CHECK` | PROBLEMS 0 | 9/9 | PASS |
| `50-EMS-CHECK` | RECORDS EQUAL, PROBLEMS 0 | 5/5 | PASS |
| `50-EXTRA-RUN-CHECK` | PROBLEMS 0 | 11/11 | PASS |
| `50-GATE-CHECK` | PROBLEMS 0 | 10/10 | PASS |
| `50-RECORD-CHECK` | PROBLEMS 0 | 6/6 | PASS |
| `50-NYQUIST-CHECK` | PROBLEMS 0 | 11/11 | PASS |
| `50-CHECKPOINT-NYQ-CHECK` | PROBLEMS 0 | 10/10 | PASS |
| `47-DEBT-ALL-CHECK` | ENTRIES 67/67, IDS 107/107, PROBLEMS 0 | 5/5 | PASS |
| `50-SC5-RECONFIRM-CHECK` at HEAD | PROBLEMS 321 (all p6) | refuses: "real inputs give problems" | FAILED at HEAD (V50R3-01) |
| `50-SC5-RECONFIRM-CHECK` rebound to `eb5d857f8d` | PROBLEMS 0 | 10/10 | PASS |
| `v3-selfkey-probe.py` | store `[]`, inventory pinned | SELFKEY 4/4 caught | PASS |

### Gate answers bearing on Phase 50 (each covers only its named ids)

| Gate item | Covers ids | Selected (verbatim) | Line |
|---|---|---|---|
| SELFKEY | R50-27 | "Accept the outcome as recorded" | `51-CHECKPOINT-CLOSING-GATE.md:17-31` |
| P50_15 | R50-25, CR50R2-W1, CR50R2-I1, CR50R2-I2 | "Accept the outcome as recorded" | `:97-111` |
| P50_16 | CR50R3-W1, CR50R3-I1, CR50R3-I2, CR50R3-I3 | "Accept the outcome as recorded" | `:113-127` |
| R50_30 | T-50-114, T-50-115, T-50-122 | "Accept the outcome as recorded" | `:129-143` |
| G_P50 | the Phase 50 owned DEBT_ALL ids and rulings it lists (including R50-21, R50-28, R50-29, R50-30) | "Accept the outcome as recorded" | `:257-271` |

None of these questions named the SC5 check's HEAD reading after Phase 51. That is why V50R3-01 is carried.

### Anti-patterns

| File | Pattern | Severity |
|---|---|---|
| `50-SC5-RECONFIRM-CHECK.py.txt` lines added by `418bf1eaee` | no TBD/FIXME/XXX/TODO/HACK | none |
| `50-SC5-RECONFIRM-CHECK.py.txt` p6 | HEAD-relative pin; any later code commit to a re-run file turns the committed check red (now does) | WARNING (V50R3-01) |
| `tests/test_run_service_store_gates.py` | the allowlist runs beside the denylist as its own tests (`:2801-2840`, `:3238-3273`), not inside `record_mutation_problems` (`:933`, which still extends `namespace_binding_problems`) | info; the "beside the denylist" design is the 51-01 commit's own wording; Phase 51 scope |

## Disclosures

- Round 2's disclosures stand as written in `50-VERIFICATION.md`. This round does not restate or close them,
  except where noted above.
- No pytest ran. No full suite ran. There was no network action, run, or run request.
- The SC5 rebinding and the self-key probe are agent scripts in the session scratchpad. A later reader cannot
  re-run them from the tree. Their method is described above so they can be reproduced.

## Carried to the Phase 55 gate (D52-03)

- V50R3-01 The committed 50-SC5-RECONFIRM-CHECK.py.txt (the R50-21 SC5 evidence, and the command named by 50-16 threat row T-50-127) prints PROBLEMS 321 at HEAD aa53b1c308 and its --self-test refuses ("real inputs give problems"). Every problem is p6 against tests/test_run_service_store_gates.py, which Phase 51 changed from 3e187430b5 on. Rebound to eb5d857f8d, it prints PROBLEMS 0 and SELF-TEST 10/10. Developer judgement needed: whether SC5/HNYQ-01 is judged at the Phase 50 close or at HEAD, and whether the check or a record should change. No ruling found names it -- .planning/phases/50-test-governance-expected-failures-nyquist/50-SC5-RECONFIRM-CHECK.py.txt:133

---

_Verified: 2026-11-17T16:52:36Z_
_Verifier: Claude (gsd-verifier), round 3_
