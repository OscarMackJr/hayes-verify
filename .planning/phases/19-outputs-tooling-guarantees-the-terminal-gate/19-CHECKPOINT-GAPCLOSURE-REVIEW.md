# Phase 19 -- Developer rulings on the gap-closure re-review findings (2026-09-15)

## What this record is

On 2026-09-15, after gap-closure plans 19-10..19-13 executed, the gap-closure re-review
(`19-REVIEW-GAPCLOSURE.md`, commit `aaeb39417c`) reported 0 critical, 3 warnings and 4 info items, and the
security re-audit returned `## SECURED` (`threats_open: 0`). The orchestrator independently reproduced
GC-WR-01 (a junction into a case-variant `generated/DEMO` in a case-sensitive directory resolved
`CASE-SIBLING`) and GC-WR-02 (a two-symlink cycle raised an uncaught `RuntimeError`), then asked the
developer three questions. This file records the developer's answers verbatim.

**Relay path.** The developer answered the orchestrating session's own `AskUserQuestion` tool directly.
No subagent sat between the question and the answer.

**Form.** Three labelled option selections, not typed free-text prose. The option marked
"(Recommended)" in each question was the orchestrator's own recommendation, presented as such ("Agent
recommendation: ..."). A selection of that option is the developer's ruling, not the agent's.

**What this record does not contain.** No outcome of `HUMAN_DEMO_0_RECONCILIATION_REVIEW`, which stays
reached and not performed (deferred by the developer on 2026-09-15, `19-CHECKPOINT-DEMO0-REVIEW.md`
Question 1). No risk acceptance of any register row: GC-WR-01..03 map to no register row and are carried
as disclosed debt, not accepted.

State when asked: HEAD `aaeb39417c`; plans 19-01..19-13 executed; run 2 `2 failed, 2481 passed in
927.23s`, `R2_D19_36_VERDICT: MET` (`19-CLOSE-MEASUREMENTS.md` § N); `19-VERIFICATION.md` still gaps_found
3 of 5 pending re-verification.

---

## Question 1 -- GC-WR-01 and GC-WR-02

Header "GC-WR-01/02":

> GC-WR-01 (confinement check bypassed by letter case: a junction into generated/DEMO in a case-sensitive
> directory escapes; reproduced by me) and GC-WR-02 (a symlink cycle raises an uncaught RuntimeError;
> fails closed, nothing written; reproduced by me) are defects in the CR-01 fix you authorized. How should
> they be handled? Note: any code change now comes after run 2, so run 2's D19-36 MET would no longer
> measure the final code.

Offered options, in order:
1. `Carry as disclosed debt (Recommended)` -- Agent recommendation: record both as open debt in 19-SECURITY.md, 19-VALIDATION.md and the verification. Exploiting GC-WR-01 needs write access to generated/demo, which already lets an attacker edit the committed artifacts directly. GC-WR-02 fails closed. Run 2 stays valid for the final code.
2. `Authorize a fix plan now` -- A 19-14 gap-closure plan: exact-case comparison of the resolved path (e.g. os.path.samefile) and catching RuntimeError, each with a RED-first test and a mutant, then the DEMO-0 gate again. Run 2 would then predate the final code; TEST-03 would need a further ruling.
3. `Fix later, new phase` -- Record both as debt now, and schedule the fix for a later phase or milestone, where it gets its own governed test run.

Selected, verbatim: **`Carry as disclosed debt (Recommended)`**

## Question 2 -- GC-WR-03

Header "GC-WR-03":

> GC-WR-03: nulls nested below the declared pointers of the schema-less evaluator_code_manifest
> (files[*].path, sha256, size_bytes, and several top-level fields) are still accepted. Most tip
> compare_manifest_to_tree to DIFFERENT (fail closed), but size_bytes: null returns a silent MATCH. Your
> 2026-09-15 ruling covered only 'None is treated as empty; files must be a list'. How should it be
> handled?

Offered options, in order:
1. `Carry as disclosed debt (Recommended)` -- Agent recommendation: record it as open debt beside the out-of-scope file_count: 11.0 and file_count: true findings. A fix would reach into compare_manifest_to_tree (a Phase 17 module) and needs its own plan and test run.
2. `Authorize a fix plan now` -- A gap-closure plan adding per-entry type checks to the manifest structure check, RED-first. Same consequence as above: run 2 would predate the final code.
3. `Fix later, new phase` -- Record as debt now; schedule a manifest-hardening fix for a later phase or milestone.

Selected, verbatim: **`Carry as disclosed debt (Recommended)`**

## Question 3 -- T-19-35 severity

Header "T-19-35 sev":

> T-19-35 (the CR-01 citation confinement threat) is now CLOSED by the security re-audit, still at
> severity 'low'. The auditor has twice recommended reconsidering 'low', since this was a real
> path-traversal bypass of the check meant to prevent it. What severity should the record carry?

Offered options, in order:
1. `Keep low (Recommended)` -- Agent recommendation: the row is closed. Its reach is reading repository files through a report citation, and only someone who can already edit report text can trigger it. Recording the auditor's note is enough.
2. `Raise to medium` -- Re-classify T-19-35 as medium in 19-SECURITY.md. It stays closed; below the high block threshold either way.
3. `Raise to high` -- Re-classify as high. It is closed, so it does not block, but GC-WR-01 then reads as a residual against a high-severity row.

Selected, verbatim: **`Keep low (Recommended)`**

---

## What the selections say, and nothing more

- GC-WR-01 and GC-WR-02 are carried as disclosed debt; no fix plan is authorized for them in Phase 19.
- GC-WR-03 is carried as disclosed debt; no fix plan is authorized for it in Phase 19.
- T-19-35 keeps severity `low`; the auditor's recommendation to reconsider it is recorded, not adopted.
- GC-IN-01..GC-IN-04 were not asked about; they remain informational findings in `19-REVIEW-GAPCLOSURE.md`.
- Nothing here is a risk acceptance, a verification outcome, or an outcome of
  `HUMAN_DEMO_0_RECONCILIATION_REVIEW`.
