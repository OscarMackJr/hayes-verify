# Lane E — Two superseded planning artifacts still tracked

**Audit id:** the "two stale planning artifacts" tech-debt item
**Source:** `.planning/milestones/v1.0-MILESTONE-AUDIT.md:98-99` and `:325`
**Owns:** `.planning/HANDOFF.json`,
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md`, and any citation of
either that this lane must repair
**Must not touch:** anything owned by Lanes A–D
**Prerequisite:** read `.planning/lanes/README.md` § Shared Rules first.

---

## 1. Spec

Two artifacts from 2026-08-28, both belonging to Phase 2, both superseded by the completed
milestone, are still git-tracked:

| Path | Confirmed tracked | Superseded by |
|---|---|---|
| `.planning/HANDOFF.json` | yes (`git ls-files`) | `.planning/STATE.md`, `.planning/ROADMAP.md`, the v1.0 milestone archive |
| `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md` | yes (`git ls-files`) | phase 02's completed SUMMARYs and the milestone audit |

The audit calls removing them "a one-line commit". **It is not, and a team that treats it as one will
break six shipped documents.** See § 2 before deleting anything.

## 2. The blocker the audit did not surface

`.continue-here.md` is cited **by line number** — specifically `.continue-here.md:14` — in at least
six committed planning documents, including a **threat register row**:

| Citing document | Line |
|---|---|
| `.planning/phases/05-fixture-test-suite-static-verification/05-05-PLAN.md` | `:154`, `:204`, `:229`, **`:419` (threat row `T-5-51`)** |
| `.planning/phases/05-fixture-test-suite-static-verification/05-CONTEXT.md` | `:428`, `:475` |
| `.planning/phases/04-run-orchestration/04-CONTEXT.md` | `:389` |
| `.planning/phases/04-run-orchestration/04-09-PLAN.md` | `:479` |
| `.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` | `:512` |
| `.planning/phases/02-.../.continue-here.md` | `:88` — points at `HANDOFF.json` |

Line 14 is not incidental content. It is a **blocking anti-pattern entry** recording that Plan 02-06
Task 2's `checkpoint:human-verify` gate *was* genuinely ruled by the developer on 2026-08-28
(verbatim `approved`, plus `I read them end to end`), that a subagent security monitor flagged it as
fabricated, and that **the warning was a false positive**. Its stated prevention mechanism is that a
resuming agent must neither re-rule the checkpoint nor discard the recorded ruling.

Deleting the file deletes the only record that inoculates a future agent against corrupting a
genuine governance record — and leaves `T-5-51` citing a file that does not exist.

**Re-run the reference scan before acting.** The list above was taken at HEAD `68c9feb5f7`; Lanes A–D
may add citations.

## 3. Two admissible outcomes

**Option 1 (recommended) — preserve the content, remove the stale carriers.**

1. Lift the § Critical Anti-Patterns table from `.continue-here.md` into a durable, non-phase-scoped
   home. `CLAUDE.md` is the natural one for the bare-`python` and human-checkpoint entries, both of
   which it already covers in substance; a `docs/` note is the alternative.
2. Repair all citations to point at the new location — **by content, not by line number**. Line-number
   citations into a living document are what created this blocker; do not recreate it.
3. Then remove both files.

**Option 2 — leave `.continue-here.md`, remove only `HANDOFF.json`.**

`.planning/HANDOFF.json` is cited only by `.continue-here.md:88` and by the audit's own tech-debt
note. If Option 1's content migration is out of budget, removing `HANDOFF.json` alone is safe, small,
and complete on its own terms — provided `.continue-here.md:88`'s reference is updated in the same
commit. Record explicitly that the second artifact was deliberately left, and why.

**Not admissible:** deleting `.continue-here.md` and leaving six documents citing a missing file, or
"fixing" the citations by deleting the sentences that carry them. `T-5-51` is a live register row;
its enforcing check must still be nameable after this lane.

## 4. Testing

This lane adds no product code, so its verification is a reference audit, not a unit test.

1. **Before:** grep the whole repository for `HANDOFF.json` and `continue-here` and record every hit.
2. **After:** re-run the identical grep. Every remaining hit must resolve to a file that exists, at
   content that still says what the citing sentence claims. A hit that resolves to a *line number* in
   a file you moved content into is a failure of this lane, not a success.
3. **Suite:** confirm the full run is unchanged at **765 passed**. If any test reads either file, this
   lane's scope was larger than the audit believed — stop and re-plan rather than editing the test to
   match.
4. **Register integrity:** confirm `T-5-51` in `05-05-PLAN.md:419` still names an enforcing check that
   a reader can run, and that its `git diff --quiet -- …` command is unaffected.

**Regression commands:**

```
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
git ls-files .planning/HANDOFF.json .planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md
```

The last command must return **nothing** for each path you removed.

## 5. Design practices

- **Look at what you are deleting before you delete it.** The audit's "one-line commit" framing was
  wrong because nobody opened line 14.
- **Cite by content, never by line number,** in any document that outlives the file it cites.
- **Removing a record is not the same as superseding it.** If content is load-bearing — and a
  blocking anti-pattern that prevents corrupting a human ruling is load-bearing — it moves; it does
  not vanish.
- **Never re-rule or discard a recorded human checkpoint.** That is the very content this lane is
  handling. Read `02-06-SUMMARY.md`'s Task 2 section in full before touching anything near it, and do
  not rewrite, re-rule, or "re-verify" it.
- **Stage by explicit path.** `git add -A` here would sweep 248 unrelated untracked Wave 2D paths.
- **Use `git rm` for tracked deletions.** Never `git clean`, `git reset`, `git stash`, or
  `git checkout --` (T-1-11).

## 6. Acceptance criteria

- [ ] A before/after reference scan for both filenames is recorded in the lane summary.
- [ ] Every surviving citation resolves to a file that exists and to content that still supports the
      citing sentence.
- [ ] No citation depends on a line number in a document whose content this lane moved.
- [ ] The § Critical Anti-Patterns content — in particular the human-checkpoint entry at line 14 — is
      either preserved in a durable location (Option 1) or deliberately retained in place with the
      decision recorded (Option 2).
- [ ] `T-5-51` still names a runnable enforcing check.
- [ ] `git ls-files` returns nothing for each removed path.
- [ ] Suite unchanged at **765 passed**, 0 failed; offline run gives the identical count.
- [ ] Chosen option and its rationale are in the commit message.
- [ ] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

## 7. Out of scope

Any other `.planning/` archival or cleanup. `02-06-SUMMARY.md` itself — read it, do not edit it. The
milestone audit's own tech-debt list (it is a historical record of what was true at audit time; it is
not updated by discharging an item). Any code change.
