---
phase: 58-re-verification-of-phases-52-53-55-to-r2-files
plan: 07
subsystem: records
tags: [gap-closure, record-check, self-test, LVER-01]
provides: ["58-R2-CHECK.py.txt with CR58-01, WR58-01..03 and V12 closed (SELF-TEST 43/43)", "58-GATE-RUN-R2.txt"]
affects: []
key-files: {created: [58-GATE-RUN-R2.txt, 58-07-SUMMARY.md], modified: [58-R2-CHECK.py.txt]}
key-decisions: ["R58E-02 'Gap-close all three (Recommended)'", "R58E-03 'Close it too (Recommended)'"]
requirements-completed: [LVER-01]
gap_closure: true
completed: 2026-11-20
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md
(Tasks 1-2 by a dispatched executor; Task 3 orchestrator-run.)

# Phase 58 Plan 07: 58-R2-CHECK gap closure Summary

**The committed check now refuses cite lines inside the disclosures section and requires every token-bearing line of
the original as `> `+line (CR58-01, WR58-01); fourteen new mutants m26-m39 drive the four R6 clauses, the seven WR58-03
sub-legs and the R1 size/sha pin (WR58-02, WR58-03, V12); `SELF-TEST 43/43`, each new mutant proven load-bearing for
its own clause by single-clause removal (42/43). The three -R2 files, the transcript and 58-GATE-RUN.txt are
byte-unchanged and still pass; the gate re-run is green.**

## Identifiers

- P0: `3a0e13b5440f134f18d45459f5140046a10e14cc`; PLAN_BASE (Task 1): the same; N0: 268.
- C7a (the check alone): `17af230a8272a4e79d97f066917e51a1661331a8` (128 insertions, 3 deletions).
- Gate commit: `41b87d0cf14bd123cf7e6a00c07135b194df2237` (adds only `58-GATE-RUN-R2.txt`; run_commit C7a).
- Rulings: R58E-02 at `1b218383a1db11a3133bf91596024e30b5a689a8`, R58E-03 at `72118cf1f046eb57eb05745007bc247fa4aebf91`.

## The three removed lines (`git diff -U0 PLAN_BASE C7a`), all pinned

```
-SELF_TOTAL = 29
-    L += ["> " + " ; ".join([tok] * cnt) for tok, cnt in TOKENS[n].items()]
-        _set_r2(tm, 52, lambda b: _disc_edit(b, lambda d: d.replace("W52-01 ; ", "", 1)))
```

## Executor scratch outputs (verbatim)

Probe on the unedited check (`58-07-probe-pre.txt`, the RED):

```
C0 0
CASEA 0
CASEA_CITE 0
BARE 0
BARE_CARRY 0
OWN m5 1
OWN m22 1
OWN m23 1
OWN m24 1
TOKLINES 52 47/47
TOKLINES 53 30/30
TOKLINES 55 37/37
SINGLE m39 -
```

Probe after Task 1 (`58-07-probe-t1.txt`); after Task 2 (`58-07-probe-t2.txt`) identical except the last line
`SINGLE m39 1`:

```
C0 0
CASEA 8
CASEA_CITE 1
BARE 47
BARE_CARRY 47
OWN m5 1
OWN m22 1
OWN m23 1
OWN m24 1
TOKLINES 52 47/47
TOKLINES 53 30/30
TOKLINES 55 37/37
SINGLE m39 -
```

Self-test after Task 1: `SELF-TEST 29/29`. Self-test at C7a (`58-07-self.txt`, byte-identical to `58-07-self-c7a.txt`,
sha256 `9381a2cd2e49cfd260144df3be81545cc1be6c2792f30ed4c19bf0829b1c6e74`): 4 case lines, 39 mutant lines, 9 guard
lines (`is_sub` m2; `tok_count` m5, m24, m27; `green` m12; `items` m17; `in_history` m18; `has_token` m19, m33), 0 FAIL;
tail:

```
m26 armed caught disarmed missed restored caught
m27 armed caught disarmed missed restored caught guard tok_count stubbed missed restored caught
m28 armed caught disarmed missed restored caught
m29 armed caught disarmed missed restored caught
m30 armed caught disarmed missed restored caught
m31 armed caught disarmed missed restored caught
m32 armed caught disarmed missed restored caught
m33 armed caught disarmed missed restored caught guard has_token stubbed missed restored caught
m34 armed caught disarmed missed restored caught
m35 armed caught disarmed missed restored caught
m36 armed caught disarmed missed restored caught
m37 armed caught disarmed missed restored caught
m38 armed caught disarmed missed restored caught
m39 armed caught disarmed missed restored caught
SELF-TEST 43/43
```

Single-clause removal variants (`58-07-variants.txt`, scratch copies only, deleted after):

```
VARIANT control LAST SELF-TEST 43/43 FAILS - OK
VARIANT m26 LAST SELF-TEST 42/43 FAILS m26 OK
VARIANT m27 LAST SELF-TEST 42/43 FAILS m27 OK
VARIANT m28 LAST SELF-TEST 42/43 FAILS m28 OK
VARIANT m29 LAST SELF-TEST 42/43 FAILS m29 OK
VARIANT m30 LAST SELF-TEST 42/43 FAILS m30 OK
VARIANT m31 LAST SELF-TEST 42/43 FAILS m31 OK
VARIANT m32 LAST SELF-TEST 42/43 FAILS m32 OK
VARIANT m33 LAST SELF-TEST 42/43 FAILS m33 OK
VARIANT m34 LAST SELF-TEST 42/43 FAILS m34 OK
VARIANT m35 LAST SELF-TEST 42/43 FAILS m35 OK
VARIANT m36 LAST SELF-TEST 42/43 FAILS m36 OK
VARIANT m37 LAST SELF-TEST 42/43 FAILS m37 OK
VARIANT m38 LAST SELF-TEST 42/43 FAILS m38 OK
VARIANT m39 LAST SELF-TEST 42/43 FAILS m39 OK
REDUNDANT quoted-only LAST SELF-TEST 43/43
REDUNDANT count-leg LAST SELF-TEST 43/43
VARIANTS_BAD 0
```

Strict at HEAD after Task 1 and at C7a (byte-identical; non-INFO lines): `STATUS 52 passed 53 passed 55 passed`,
`PROBLEMS 0`. Task 1 and Task 2 verify one-liners printed `TASK1_OK` and `TASK2_OK`.

## Gate re-run (`58-GATE-RUN-R2.txt`, lines 6 onward = the driver output, `cmp` equal)

```
RUN ./.venv/Scripts/python.exe -B .planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/58-R2-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD -> EXIT 0 LAST PROBLEMS 0
RUN ./.venv/Scripts/python.exe -B .planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/58-R2-CHECK.py.txt --self-test -> EXIT 0 LAST SELF-TEST 43/43
RUN ./.venv/Scripts/python.exe -B .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISPATCH-CHECK.py.txt -> EXIT 0 LAST PROBLEMS 0
RUN ./.venv/Scripts/python.exe -B .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISCLOSURE-CHECK.py.txt -> EXIT 0 LAST PROBLEMS 0
RUN ./.venv/Scripts/python.exe -B .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD -> EXIT 0 LAST PROBLEMS 0
RUN ./.venv/Scripts/python.exe -B .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NA-CHECK.py.txt --end HEAD -> EXIT 0 LAST PROBLEMS 0
RUN ./.venv/Scripts/python.exe -B .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD -> EXIT 0 LAST PROBLEMS 0
RUN git diff --quiet d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md -> EXIT 0 LAST 
RUN git diff --quiet d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae HEAD -- src schemas tests scripts CLAUDE.md -> EXIT 0 LAST 
RUN git diff --quiet d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae HEAD -- src schemas tests scripts CLAUDE.md pyproject.toml .gitignore -> EXIT 0 LAST 
DETAIL 3 PLANS 21
DETAIL 5 RULED 16 CARRIED 0 NOT_RULED 0 TYPED 0
DETAIL 5 STATUS PERFORMED
DETAIL 7 ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16
STRICT STATUS 52 passed 53 passed 55 passed
```

`DRIVER_EXIT=0`. Every line matched its pre-registered result. Strict check at the gate commit
(`--end 41b87d0cf1...`), exit 0: `STATUS 52 passed 53 passed 55 passed`, `PROBLEMS 0`.

## Closed (R58E-02, R58E-03)

- CR58-01 (R5 section escape by moving cite lines into the section): m26. T-58-52's section scoping is now enforced by
  m22, m26 and m27.
- WR58-01 (R5 never checked that original lines were carried): m27 (with a `tok_count` guard leg).
- WR58-02 (four undriven R6 clauses: k==n, findings==0, the human_verification key, refusing human_needed when every
  passed-condition holds): m28-m31.
- WR58-03 (seven undriven sub-legs: R7 basetemp scan on a body line, R7 needle loop via `has_token`, R3 end-is-HEAD,
  R8 55-directory name-status, R4 q-uniqueness, R7 non-zero exit with an all-passed final, R2 sha256 pin): m32-m38.
  T-58-06's basetemp scan is now enforced by m32.
- V12 (the R1 size/sha256 pin of the originals): m39, under R58E-03.

## Open (ruled: stay open as information)

IN58-01, IN58-02, IN58-03, IN58-04 and IN58-05 of `58-REVIEW.md` stay open as information under R58E-02's scope line.

## Disclosed redundancy

```
REDUNDANT quoted-only LAST SELF-TEST 43/43
REDUNDANT count-leg LAST SELF-TEST 43/43
```

The quoted-only clause of CR58-01 (count tokens only over `> ` lines) and R5's count leg are implied by the carry leg
together with the pin-drift leg, so deleting either alone leaves the self-test at 43/43. The premise is that no pinned
original has a duplicated token-bearing line, measured as `TOKLINES 52 47/47`, `TOKLINES 53 30/30` and
`TOKLINES 55 37/37` (distinct/all). While the originals stay as pinned, no mutant can isolate either clause; if an
original had a duplicated line, the count leg would catch a dropped copy the carry leg misses.

## Deviations

- The executor ran the variants runner, the strict runs and the verify one-liners in the background (the plan's Task 2
  says foreground for the variants), per the dispatch's watchdog rule.
- The executor's probe built its bare-token world by replacing the section directly (the committed check's fixture was
  already bare, so `_disc_edit` raised "changed nothing"); scratch only, the exception propagated, not caught.
- The executor wrote the edit from the plan text without opening the planner's prototype.

## Tracking (by hand, after this plan)

The orchestrator then writes by hand: the ROADMAP Phase 58 plan list (58-07 added) and Progress row (raw-byte Python,
CRLF kept, the 2 bare CRs unchanged); STATE.md; the REQUIREMENTS.md LVER-01 tick with its derivation, before the final
verifier run.
