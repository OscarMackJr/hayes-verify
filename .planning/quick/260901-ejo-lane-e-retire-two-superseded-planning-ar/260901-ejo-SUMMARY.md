---
phase: quick-260901-ejo
plan: 01
subsystem: planning-records
tags: [lane-e, tech-debt, governance-record, citation-integrity, docs]
requires:
  - "CLAUDE.md § Human checkpoints (the rule this migration is the converse of)"
  - ".planning/phases/02-.../02-06-SUMMARY.md § Task 2 — Checkpoint Status (read-only)"
provides:
  - "CLAUDE.md § Critical anti-patterns — the durable home for Phase 2's four anti-pattern entries"
  - "Nine content-addressed citations replacing nine line-number citations"
  - "A discharge record in .planning/STATE.md replacing a now-false 'deliberately left untouched' note"
affects:
  - ".planning/phases/03-real-evidence-acquisition/03-CONTEXT.md"
  - ".planning/phases/04-run-orchestration/04-CONTEXT.md"
  - ".planning/phases/04-run-orchestration/04-09-PLAN.md"
  - ".planning/phases/05-fixture-test-suite-static-verification/05-CONTEXT.md"
  - ".planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md (incl. threat row T-5-51)"
  - ".planning/STATE.md"
tech-stack:
  added: []
  patterns: ["cite by content, never by line number, in any document that outlives the file it cites"]
key-files:
  created:
    - ".planning/quick/260901-ejo-lane-e-retire-two-superseded-planning-ar/260901-ejo-SUMMARY.md"
  modified:
    - "CLAUDE.md (append-only, +70 lines, lines 1-81 byte-identical)"
    - ".planning/STATE.md"
    - "5 phase documents (9 citation sites)"
  deleted:
    - ".planning/HANDOFF.json"
    - ".planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md"
decisions:
  - "Option 1 (preserve the content, remove the stale carriers), per LaneE.md § 3"
  - "Append-only into CLAUDE.md after § Scope — never weave into existing sections — because CLAUDE.md is itself line-number-cited 15 times up to line 81"
  - "Milestone audit's two hits left deliberately unrepaired (LaneE.md § 7); they are true as historical statements"
metrics:
  tasks: 3
  commits: 3
  duration: "~35 min"
  completed: 2026-09-01
---

# Quick Task 260901-ejo: Lane E — Retire Two Superseded Planning Artifacts Summary

Discharged Lane E by **Option 1** — migrated `.continue-here.md`'s blocking human-checkpoint record
into `CLAUDE.md § Critical anti-patterns`, repaired all 9 line-number citations to cite by content,
then removed both stale carriers; suite unchanged at 776 in both run modes.

## Baseline (measured, not assumed)

`BASE` = `1ccd2e70c69d7c8980d8965500e8dd316337795e`.

**This is not the `5ec76de811` the dispatch brief named.** Lane B merged in the interval
(`5f398c8677`, then `1ccd2e70c6` recording it). All before/after comparisons in this summary are
against `1ccd2e70c6`, and every gate that could have been written against a literal was written
against the measured baseline instead.

| Preflight measurement | Value |
|---|---|
| Interpreter origin (T-1-28) | `C:\temp\standars\hayes-verify\src\hayes_verify`, exit 0 |
| T-5-51's own `git diff --quiet` command | exit 0 |
| Reference scan, total lines | 57 |
| `git status --short` | 7 modified / 250 untracked |
| `pytest -q` | 775 passed, **1 error** (see below) |
| `pytest -q -p tests.aa4_suite_netblock` | 776 passed |

## Commits

| # | Hash | Subject |
|---|---|---|
| 1 | `1d37a42441` | `docs(phase-02): migrate Phase 2 critical anti-patterns into CLAUDE.md` |
| 2 | `de0121708a` | `docs(phase-02): repair 9 .continue-here.md citations to cite CLAUDE.md by content` |
| 3 | `f93b11cec3` | `docs(phase-02): retire HANDOFF.json and phase 02's .continue-here.md` |

All three name Option 1 and its rationale in the message body (LaneE.md § 6). Each stages by
explicit path; `git add -A` was never used, and `git clean`/`reset`/`stash`/`checkout --` never ran.

The **ordering is the control**, not a convenience. Task 3 Step 1 re-ran the seven-token sweep
against the *committed* CLAUDE.md at HEAD as a hard precondition immediately before the `git rm`, so
the carrier could not be deleted while the content was absent.

## The hazard that forced the design — and was not in LaneE.md

LaneE.md tells you to stop citing `.continue-here.md` by line number. It does not tell you that
**the file you are migrating into has the same problem.** `CLAUDE.md` is itself cited by line number
**15 times** from `03-RESEARCH.md`, and the highest line cited is **81** — which was the last line of
the file.

Inserting the migrated content where it topically belongs (next to § Human checkpoints, around line
53) would have shifted every citation below the insertion point and silently broken up to 15 of
them — recreating, inside the fix, the exact blocker Lane E exists to clear. This was found by
scanning for line-number citations of the *target*, not just of the *sources*.

Hence **append-only** after § Scope, enforced by a `head -81` byte-diff gate run twice (Task 1
Gate 2, Task 3 Gate 4). `git diff --numstat` on commit 1 reads `70  0  CLAUDE.md` — 70 insertions,
**zero deletions**. CLAUDE.md went 81 → 151 lines.

## Reference audit (LaneE.md § 4)

Identical command before and after:

```
grep -rn --include='*.md' --include='*.json' --include='*.py' --include='*.ps1' \
  -e 'continue-here' -e 'HANDOFF\.json' . | grep -v '^\./\.git/'
```

**Before: 57 lines. After: 47 lines.** Excluding this quick task's own plan directory:

| File | Before | After |
|---|---|---|
| `.planning/lanes/LaneE.md` | 14 | 14 |
| `.planning/phases/05-.../05-05-PLAN.md` | 4 | 0 |
| `.planning/milestones/v1.0-MILESTONE-AUDIT.md` | 3 | 3 |
| `.planning/phases/05-.../05-CONTEXT.md` | 2 | 0 |
| `.planning/STATE.md` | 2 | 1 |
| `.planning/phases/04-.../04-CONTEXT.md` | 1 | 0 |
| `.planning/phases/04-.../04-09-PLAN.md` | 1 | 0 |
| `.planning/phases/03-.../03-CONTEXT.md` | 1 | 0 |
| `.planning/phases/02-.../.continue-here.md` | 1 | 0 (file removed) |
| `CLAUDE.md` | 0 | 1 |
| **Total** | **29** | **19** |

### Four-bucket classification — every surviving hit

1. **Repaired — 9 sites, now citing CLAUDE.md by content.** 03-CONTEXT (1), 04-CONTEXT (1),
   04-09-PLAN (1), 05-CONTEXT (2), 05-05-PLAN (4). Each now reads
   `` `CLAUDE.md` § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" ``,
   adapted to local punctuation. These no longer match the scan at all, which is why the phase-document
   rows go to 0.
2. **Died with the file — 1.** `.continue-here.md:88`, which cited `HANDOFF.json`. Gone; needed no
   repair.
3. **Provenance mention, not a citation — 2.** `CLAUDE.md`'s lead-in and `.planning/STATE.md`'s
   discharge record both *name* the retired files as the origin of the migrated content. Neither
   claims content is readable there and neither carries a line number (Gate 2b proves this). Both
   were created deliberately by this lane.
4. **Deliberately retained, out of scope — 17.**
   - `.planning/lanes/LaneE.md` (14) — the lane spec; its references *are* the specification of this
     work.
   - `.planning/milestones/v1.0-MILESTONE-AUDIT.md` (3) — **out of scope per LaneE.md § 7.**

**The milestone-audit exception, stated plainly.** After this lane, the audit's `:98`, `:99` and
`:325` name two files that no longer exist. This is a **deliberate, recorded exception** to § 6's
"every surviving citation resolves to a file that exists" — not an oversight. The audit is a
historical record of what was true at audit time; discharging an item does not update it, and its
sentences remain true **as historical statements**. Gate 2 whitelists it explicitly, so the exception
is visible in the gate itself rather than hidden.

`unclassified.txt` is **empty** — no hit falls outside these four buckets.

## Gate results

| Gate | Result |
|---|---|
| T1-G1 seven load-bearing tokens present in CLAUDE.md | PASS (1/2/2/1/1/1/1) |
| T1-G2 `head -81` byte-identical | PASS |
| T1-G3 append occurred (151 > 82 lines) | PASS |
| T2-G1 per-file citation counts 1/1/1/2/4 = 9 | PASS, exact |
| T2-G2 no `continue-here.md:14` under `.planning/phases` | PASS |
| T2-G3 no `CLAUDE.md:NN` reintroduced in edited files | PASS |
| T2-G4 / T3-G6 T-5-51 command present **and executed** | PASS, exit 0 |
| T2-G5 STATE.md stale claim gone, audit sentence kept | PASS |
| T3-G1 `git ls-files` empty for both removed paths | PASS |
| T3-G2 unclassified hits | PASS (empty) |
| T3-G2b provenance mentions carry no line number | PASS |
| T3-G3 max CLAUDE.md line cited anywhere = **81** ≤ 81 | PASS |
| T3-G4 CLAUDE.md 1-81 byte-identical vs `$BASE` | PASS |
| T3-G5 `02-06-SUMMARY.md` byte-identical vs `$BASE` | PASS |
| T3-G7 suite identical both invocations | PASS (776 = 776) |
| T3-G8 working tree `7 / 248` | **literal NOT met — 7 / 249. Fully attributed below.** |

### T-5-51 specifically

The row's enforcing command is **byte-identical**; only the trailing parenthetical changed:

```
..., exit 0 (CLAUDE.md § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint"; D5-04). |
```

Both Task 2 Gate 4 and Task 3 Gate 6 `grep -q -F` for the command *and then execute it* — exit 0.
Per CLAUDE.md's own threat-model rule, the `mitigate` row still names a runnable check. None of the
three files that command guards was touched by this lane.

### Non-vacuity demonstration (README § Shared quality practices #2)

The token gate is the only thing standing between "the record moved" and "the record was softened
into uselessness", so it was driven red on purpose. A scratch copy of CLAUDE.md with
`corrupts a genuine governance record` weakened to `weakens the record somewhat` makes the identical
gate loop print `0` for that token and exit **1**. The gate discriminates; it is not decorative.

## Suite counts — measured, and the doc discrepancy flagged

| Invocation | Before | After |
|---|---|---|
| `./.venv/Scripts/python.exe -m pytest -q` | 775 passed, 1 error | **776 passed** |
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | 776 passed | **776 passed** |

**776 collected in all four runs. Delta zero.** This lane added no test and ran no product code.

The single "before" error was `FileExistsError` on `.pytest-temp` at *setup* of
`test_absent_and_unparsable_authorization_are_distinguishable` — a temp-directory collision from a
concurrent pytest run in this shared tree, not a defect. The same test passes in both after-runs.
`test_injected_fsmonitor_config_cannot_execute_a_program` did **not** skip in any of the four runs.

**The 765/767/768 discrepancy, flagged and not silently resolved.** Four numbers are in play:

- `LaneE.md` § 4 and § 6 assert **765** — two lanes stale.
- `README.md:11` records Lane A merged, raising the suite **765 → 767**.
- HEAD commit `1ccd2e70c6` records Lane B, raising it **767 → 768**.
- Measured here: **776**, of which **8** come from `tests/test_d8_closure_interpreter_binding.py`
  (confirmed by `--collect-only`), an in-flight Lane D file. 776 − 8 = **768**, reconciling exactly
  with HEAD.

So `LaneE.md`'s 765 is simply out of date. Per § 7 neither `LaneE.md` nor `README.md` was edited.
This is why the binding assertion here is **before/after identity**, never a literal count.

## Working tree — the 249 vs 248, attributed

| | Modified | Untracked |
|---|---|---|
| Documented baseline | 7 | 248 |
| Measured before (my preflight) | 7 | 250 |
| Measured after (immediately post-`f93b11cec3`) | 7 | **249** |
| Measured at close of writing (tree still moving) | **9** | 249 |

At the point my last commit landed, the modified set was **byte-identical** to my preflight (`diff`
of the two `^ M` lists is empty). The untracked delta is fully accounted for, and **none of it is
this lane's**:

- `+1` — `.planning/quick/260901-ejo-.../`, this task's own plan directory, untracked pending the
  orchestrator's final docs commit.
- `+1 → 0` — `tests/test_d8_closure_interpreter_binding.py`. Present as **untracked** at my
  preflight; by my close it had moved to **staged** (`A `) — a **concurrent Lane D agent staged it
  into this tree's shared index during my execution.** That single transition is the entire
  250 → 249 movement.

The later `7 → 9` modified movement is likewise not mine: it is
`.planning/phases/06-d8-gate-closure/06-01-PLAN.md` and `06-SECURITY.md`, the file README.md names
as the known Lane C / Lane D collision point. My eight paths show clean under
`git status --short` — every edit committed, none disturbed.

I did **not** relax the gate to make it pass, and I did not touch any of those files. Gate 8's
literal `7 / 248` is reported as **not met**, with the cause named. See the blocker below.

**My three commits swept nothing.** Verified by `git show --name-status`: commit 1 = exactly
`M CLAUDE.md`; commit 2 = exactly the 6 intended paths; commit 3 = exactly the 2 deletions. The
Lane D file appears in none of them, because it was staged only after `f93b11cec3` landed.

## Blocker for the orchestrator — concurrent lane staging into the shared index

**A second agent is staging files into this primary tree's index while another lane executes.**

This is threat T-E-08 arriving from the reverse direction. T-E-08 anticipates *me* sweeping unrelated
paths in via `git add -A`. What actually happened is that an unrelated agent put a file **into the
index I was about to commit from**. `git commit` without pathspec commits the whole index — so had
Lane D staged its file thirty seconds earlier, `f93b11cec3` would have silently carried
`tests/test_d8_closure_interpreter_binding.py` into a commit whose message says it removes two
planning artifacts.

Staging by explicit path is **not** sufficient protection against this; only committing by explicit
pathspec (`git commit -- <paths>`) or serializing lanes is. This lane escaped by timing, not by
control. Recommend the orchestrator serialize primary-tree lanes, or require pathspec-scoped commits.

**Outcome, recorded after the fact.** Lane D went on to commit `df191bf889`
(`fix(lane-d): write the interpreter-binding gate the five rows named nothing for`) directly on top
of `f93b11cec3` — cleanly, 1 file, 314 insertions. Both lanes' commits are correct. Verified after
Lane D's commit landed: my three commits are intact in history with their exact original file lists
(1 / 6 / 2 files), and all eight paths I touched report clean. **No harm occurred — but the exposure
was real, and it was mutual.** Nothing structural prevented it; only ordering did.

## Deviations from Plan

**1. [Rule 3 — blocking issue] `$BASE` is `1ccd2e70c6`, not the briefed `5ec76de811`.**
Lane B merged between the brief and this execution. All gates were run against the measured SHA. No
plan gate depends on the literal value.

**2. [Rule 1 — measurement correction] Preflight scan found 57 hits, not the plan's predicted 32.**
The plan's estimate predates this quick task's own PLAN.md, which itself contains 28 of the hits.
Excluding it gives 29 pre-existing hits, of which the 9 citation sites match the inventory exactly.

**3. [Rule 3 — reported, not self-recovered] Gate 8's literal `248` untracked is unreachable.**
Cause named and attributed above. Per the stop conditions I did not improvise a fix, did not edit
anything to make the number match, and did not declare the gate passed.

**Not deviations:** no test reads either retired file (LaneE.md § 4.3 STOP check ran clean over
`tests/` and `src/` — zero hits), so no re-plan was needed.

## What this green result does NOT prove (README § Shared quality practices #6)

This lane verified **reference integrity only**. It ran no product code, added no test, and changed
no behaviour.

- **The unchanged suite count is evidence that nothing was disturbed — not evidence that the migrated
  content is correct.** All 776 tests would pass equally well if the anti-pattern text had been
  migrated with its meaning inverted. No test reads CLAUDE.md's new section.
- **The token gate proves seven strings are present, not that the surrounding prose still carries
  their force.** A sufficiently perverse rewrite could retain every token and still mislead. The
  correctness of the migrated entry rests on the token-preservation gate **plus a human reading it**.
  That reading has not been performed, and this document does not claim it has.
- **The nine repaired citations were verified to name an existing section, and each surrounding
  sentence was read before editing to confirm the citation still supports its claim — by me, an
  agent.** That is an agent's judgement, not a ruling.
- **Gate 3's `MAX ≤ 81` covers `.planning/**/*.md` only.** A `CLAUDE.md:NN` citation in a non-`.md`
  file, or outside `.planning/`, would not be caught.
- **Nothing here re-verifies the 2026-08-28 human ruling, and nothing here could.** The ruling's
  authority rests where it always did: on the developer's two verbatim statements recorded in
  `02-06-SUMMARY.md` § Task 2 — which this lane read, did not edit, and proved byte-identical
  against `$BASE` (Gate 5).

## Self-Check

- `CLAUDE.md` — FOUND (151 lines, § Critical anti-patterns present)
- `.planning/quick/260901-ejo-.../260901-ejo-SUMMARY.md` — FOUND (this file)
- `.planning/HANDOFF.json` — CORRECTLY ABSENT (`git ls-files` empty, not on disk)
- `.planning/phases/02-.../.continue-here.md` — CORRECTLY ABSENT (`git ls-files` empty, not on disk)
- Commit `1d37a42441` — FOUND in `git log`
- Commit `de0121708a` — FOUND in `git log`
- Commit `f93b11cec3` — FOUND in `git log`

## Self-Check: PASSED
