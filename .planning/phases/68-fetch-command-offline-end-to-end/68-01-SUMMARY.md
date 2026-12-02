---
phase: 68-fetch-command-offline-end-to-end
plan: 01
subsystem: governance / v6.6 dispatch rule
tags: [dispatch-rule, seam, R68-05, R68-01, CHECK66]
requires: []
provides:
  - "## Seam -- Phase 68 in .planning/v6.6-DISPATCH-RULE.md (existing: tests/suite_shards.json, tests/test_demo1a_profile_boundaries.py; new: src/hayes_verify/riskmvp_fetch.py, tests/test_riskmvp_fetch.py)"
affects: [68-02, 68-03, 68-04]
key-files:
  created:
    - .planning/phases/68-fetch-command-offline-end-to-end/68-01-SUMMARY.md
  modified:
    - .planning/v6.6-DISPATCH-RULE.md
decisions:
  - "None new. R68-05 and R68-01 applied as ruled; agent picks below are labelled and are not rulings."
metrics:
  tasks: 2
  completed: 2026-12-01
---

# Phase 68 Plan 01: Phase 68 seam appended to the v6.6 dispatch rule (R68-05)

I appended the R68-05 amendment paragraph and the three-line `## Seam -- Phase 68` section to the
append-only rule `.planning/v6.6-DISPATCH-RULE.md` (18511 -> 19697 bytes). The extracted apply
script did the write as a bytes append. C68-S holds only the rule. CHECK66 is unedited, and it now
reads `PLANS 40` / `PROBLEMS 0` over all v6.6 plans.

## Cited rule and fixed values

- Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`
- P0 = `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7`
- PLANS_COMMIT = `6697f52546a14e325c611aaa42d02cbe7a622c83`
- PLAN_BASE = `6697f52546a14e325c611aaa42d02cbe7a622c83` (HEAD == PLANS_COMMIT at the start; the commit window was 0)
- 68-01-PLAN.md sha256 at the start: `112665f962aa9b17ab80ce97e3582ec0853532295fa6c98f835fd5cf34c4aba2`, which equals the dispatch prompt's value

## Ruling map

| Ruling | Selected option | Effect in this plan |
|--------|-----------------|---------------------|
| R68-05 | "Adopt seam + bump (Recommended)" | Appended the `#### EXACT rule-append` block: the amendment paragraph, then `## Seam -- Phase 68` in the three-line CHECK66 form. The tripwire bump 61 -> 62 is not done here. Under the ruling it lands in the commit that adds the module (68-02). |
| R68-01 | "New narrowed transport (Recommended)" | `src/hayes_verify/demo1b_github_transport.py` and every LIVE-04 test stay out of the seam. CHECK66 (`.planning/v6.6-DISPATCH-CHECK.py.txt`) is unchanged. |

## Apply script

- `$SCRATCH/68-01-apply.py` has sha256 `b99778f64e0c84423e21928d98a862ff4382f62045a4602d56302e2bb4874e4d`, the pre-registered value. Threat rows T-68-01-01 and T-68-01-02 cite this script as their enforcing check.
- It was **extracted, not retyped**: the 68 § Common EXTRACT command took it from the plan's `#### EXACT apply` block.
- Dry run (`68-01-dry.txt`): `SEAM_AS_RULED 2 2`, `APPLY_OK`. The rule was unchanged afterwards (sha256 `2b91fb94...4330`).
- Write run (`68-01-write.txt`): `SEAM_AS_RULED 2 2`, `WROTE 19697 eb9b74c0398f5c73159578ef5c6ad27f1f0e774c823ee9769a93651efcc17227`, `APPLY_OK`. No `.planning/v6.6-DISPATCH-RULE.md.68-01.tmp` was left over.
- A backup of the rule's before bytes is at `$SCRATCH/68-01-rule.before.bytes` (it `cmp`-equals the committed rule). The hand-revert path was never used.

## Gate readings (CHECK66, CR stripped)

Before the append, the last two lines of the default run were the following. All four PROBLEM lines were the expected D.new and D.seam failures for 68-02 and 68-03.

```text
PLANS 40
PROBLEMS 4
```

After the append, the full default run:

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
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-13-PLAN.md OK
PLAN .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-14-PLAN.md OK
PLAN .planning/phases/68-fetch-command-offline-end-to-end/68-01-PLAN.md OK
PLAN .planning/phases/68-fetch-command-offline-end-to-end/68-02-PLAN.md OK
PLAN .planning/phases/68-fetch-command-offline-end-to-end/68-03-PLAN.md OK
PLAN .planning/phases/68-fetch-command-offline-end-to-end/68-04-PLAN.md OK
PLANS 40
PROBLEMS 0
```

After the append there were 0 `PROBLEM ` lines.

The self-test's last line was the same before and after:

```text
SELF-TEST 58/58
```

```text
SELF-TEST 58/58
```

The CR-stripped self-test stdout sha256 was `7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091` both times, which equals the pre-registered value.

## C68-S

- Hash: `d8431ab4fe7ae6a6710a21520d5b763dc1c0ff52`, subject `docs(68-01): append the Phase 68 seam (R68-05)`
- Name-status: `M	.planning/v6.6-DISPATCH-RULE.md` (only this path)
- It is the first commit after PLANS_COMMIT; the window was `1` after C68-S
- Rule after the append: 19697 bytes, sha256 `eb9b74c0398f5c73159578ef5c6ad27f1f0e774c823ee9769a93651efcc17227`, no CR. `head -c 18511` `cmp`-equals the before bytes (RULE_PREFIX_SAME).
- CHECK66 is unchanged since PLANS_COMMIT (CHECK_UNCHANGED). Its sha256 is `ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70`, 19977 bytes.

## Delta checks (68 § Common)

All of these matched:

- **Ancestry:** `git rev-list HEAD | grep -cx PLANS_COMMIT` printed `1`, and `grep -cx P0` printed `1`.
- **Commits between P0 and PLANS_COMMIT:** exactly b3d44333be, 24e3f42769, bcc3d9db22, a84307bb5c and 6697f52546. Paths changed outside `.planning/` since P0: `0`. SOURCE_AT_P0 holds.
- **Rule before:** 18511 bytes, sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330`, ends in LF, 0 CR.
- **PORC_SAME:** 268 porcelain lines both before and after. The after snapshot was taken after C68-S and before this SUMMARY was written.
- **REFS_SAME:** `refs/remotes/origin/main` = `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- **SCRIPTS_SAME:** the three pre-existing `scripts/` paths have the pre-registered sha256 values (`e1e108e6...4ff4`, `073dcb9f...02e4`, `9702c88f...942a`), and their porcelain lines are unchanged.
- **Source tree:** `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`. That is pre-existing and exempt, and its porcelain line is unchanged.
- **NO_EMS_TOKEN:** `grep -c '\.\./ems'` printed 0 for both `68-01-apply.py` and `68-01-env.sh` in SCRATCH.

## Agent picks

- **Agent pick (not a ruling):** the wording of the amendment paragraph. The planner drafted it and I applied it byte-for-byte from the `rule-append` block. It is not ruled text beyond the R68-05 seam paths.
- **Agent pick (not a ruling):** the ruled preview's two `Tripwire` lines go in the amendment paragraph rather than the seam section, because CHECK66 reads a seam as exactly three lines.
- **Agent pick (not a ruling):** CHECK66 is not edited.
- **Agent pick (not a ruling):** I wrote the 68 § Common variables to `$SCRATCH/68-01-env.sh` and sourced that file in each shell call. Bash state does not persist between calls.

## Deviations from Plan

None. The plan ran exactly as written: every pre-registered figure matched and no STOP condition occurred.

## Threat Flags

None. No network use, no pytest, and no edits outside the two permitted `.planning/` paths.

## Self-Check: PASSED

- `.planning/v6.6-DISPATCH-RULE.md` is present with the after digest.
- Commit `d8431ab4fe` exists on HEAD.
