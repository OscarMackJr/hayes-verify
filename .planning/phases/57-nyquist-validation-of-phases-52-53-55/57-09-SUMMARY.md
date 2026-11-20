---
phase: 57-nyquist-validation-of-phases-52-53-55
plan: 09
subsystem: nyquist-validation
tags: [gap-closure, self-test, CR57R2-01, CR57R2-02, CR57R2-03, CR57R2-04, LNYQ-01]
requirements: [LNYQ-01]
key-files:
  modified:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt
  created:
    - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-SC3-GATE-RECORD.md
completed: 2026-11-19
---

Dispatch rule: .planning/v6.3-DISPATCH-RULE.md

# Phase 57 Plan 09: Call-site self-tests and the SC3 gate record Summary

CR57R2-01..04 are closed under R57E-01: call-site self-test cases s29 (NYQUIST) and c18-c20 (CHECKPOINT) that turn red when run_map, run_render, require_performed_lines or main lose their protection, plus a committed record naming `--require-performed` as the SC3 gate.

## Variables and baselines

- PLAN_BASE = P0 = fc251a7a29f073c7264deeeeb5eaefacc93a6df9. N0 = 268 (tracked-modified 9).
- C9a = e60c1853cbc04913e7d3edf55025cc4f8a024624 (57-NYQUIST-CHECK, s29)
- C9b = 5a0b5953d66a6e6a402ae19eba3317b5ac812258 (57-CHECKPOINT-NYQ-CHECK, c18-c20)
- C9c = 3b72a544311725254ffdc1a1a0d9e77a011cd152 (57-SC3-GATE-RECORD.md)
- Pins: 8 of 8 `: OK`, enforced by `test "$(sha256sum -c plan5709/pins.sha256 | grep -c ': OK$')" = 8 || { echo PINS_BAD; exit 1; }` (plan-checker warning 1, applied as a failing assertion, as were both starting hashes). PIN F c3074e06d07d5895..., PIN CP 5ef65a82bad058dd....

## RED evidence

red-pre (8 lines, all green, the defect, cmp-equal to red-pre-expected): every line `SELF-TEST 29/29 exit 0 FAIL: none` for nyq_mw, nyq_present, nyq_head and `SELF-TEST 17/17 exit 0 FAIL: none` for cp_both, cp_guard, cp_xb, cp_rp, cp_flag.

red-mid (after C9a): first 3 lines equal red-post's first 3; last 5 equal red-pre's last 5.

red-post (cmp-equal to red-post-expected, 0 TARGET-COUNT):
- RED nyq_mw SELF-TEST 29/30 exit 1 FAIL: s29 FAIL armed (effect not caught)
- RED nyq_present SELF-TEST 29/30 exit 1 FAIL: s29 FAIL armed (effect not caught)
- RED nyq_head SELF-TEST 29/30 exit 1 FAIL: s29 FAIL armed (effect not caught)
- RED cp_both SELF-TEST 19/20 exit 1 FAIL: c18 FAIL armed
- RED cp_guard SELF-TEST 19/20 exit 1 FAIL: c18 FAIL armed
- RED cp_xb SELF-TEST 19/20 exit 1 FAIL: c18 FAIL armed
- RED cp_rp SELF-TEST 18/20 exit 1 FAIL: c19 FAIL armed | c20 FAIL armed
- RED cp_flag SELF-TEST 19/20 exit 1 FAIL: c20 FAIL armed

repro_r2 first lines, pre then post: nyq_mw 29/29 exit 0 then 29/30 exit 1; cp_render 17/17 exit 0 then 19/20 exit 1; cp_rp 17/17 exit 0 then 18/20 exit 1, with line 4 `MUT(main branch renamed)` 17/17 exit 0 then 19/20 exit 1. nyq_mw post last line `REAL run_map exit 1 NOTHING WRITTEN sentinel kept? True`. CPR_REST_SAME=0, CPRP_MID_SAME=0.

## Applied checks

- F sha256 6ef4ef73ae7cf3e55601604baf5a9ad773f4c54dacc7889ed0fac09a72972330 (APPLIED nyq 68996 bytes); removed lines 0; CR 0; SELF-TEST 30/30; s29 line `armed caught disarmed missed restored caught`.
- CP sha256 cc68713c2f9716978c1bbb74065dea0dc77e353bc75d6f95e4319f356a4a07e9 (APPLIED cp 71048 bytes); removed lines exactly `-    total = 17`; CR 0; SELF-TEST 20/20; c18, c19, c20 each `armed caught disarmed missed restored caught`.

## Gate at HEAD (all exit 0)

- NA --end HEAD: PROBLEMS 0 (cmp same); NA --self-test: SELF-TEST 14/14
- NYQUIST default: PROBLEMS 0 (cmp same); --self-test: SELF-TEST 30/30
- CP default: PROBLEMS 0 (cmp same); --require-performed: STATUS PERFORMED / PROBLEMS 0 (cmp same); --self-test: SELF-TEST 20/20; --rehearse: REHEARSE 5/5 (cmp same); --packet: PROBLEMS 0 (cmp same)
- Dispatch check: PLANS 13, PROBLEMS 0
- MAP=0, TRANSCRIPTS=0, RECORD=0, UNTOUCHED=0, PH_CLEAN=0, SCOPE=0, TMP_LEFT 0, SNAPSHOT=0, porcelain 268.
- SC3 command measured at C9b: exit 0, 19 lines; the record's block is byte-equal (BLOCK_SAME=0); C9c's parent is C9b; no `Option selected` in the record.

## Deviations from Plan

None. The plan executed as written. Plan-checker warning 1 was applied (failing pin assertions).

## Status of findings

CR57R2-01..04 are closed. The round-3 review of the PLAN_BASE..C9c diff is the orchestrator's. CR57R2-05..12 and CR57-08..16 remain open information, not in scope under R57E-01. STATE.md, ROADMAP.md, REQUIREMENTS.md, 57-VALIDATION.md and 57-06-PLAN.md were not touched.

## Self-Check: PASSED

C9a, C9b, C9c exist in git; F, CP and the SC3 record exist.
