# Lane specs — v1.0 tech-debt discharge

Five independently-ownable work packages derived from `.planning/milestones/v1.0-MILESTONE-AUDIT.md`
(audit 3, status `tech_debt`) § *What Stands Between This and `complete-milestone`*.

Each lane is written to be handed to a different team without further context. Read your lane file
plus § Shared Rules below; nothing else is required.

| Lane | Subject | Audit ids | Code? | Human ruling needed? |
|---|---|---|---|---|
| ~~[A](./LaneA.md)~~ | ✅ **Done** — merged `5ec76de811`, suite 765 → 767. Closed a third finding the audit missed: a machine-dependent contract freeze pin | N1, N2, WR-02 sweep | Yes | No |
| ~~[B](./LaneB.md)~~ | ✅ **Done** — `8b4b68389d` + `ac08a87b52`, merged `5f398c8677`, suite 767 → 768. **This spec's § 2 was wrong about what needed building:** the structural import-set gate it proposed as "Option 1" already existed. What shipped is the comment correction plus the non-vacuity control the existing gate lacked | W5 | Yes | No |
| ~~[C](./LaneC.md)~~ | ✅ **Done** — `565415233d` + `e2c6d5693b`, merged `25d92e4717`, suite 776 → 778. Narrow scope taken: this phase's SUMMARY only. Landed **second** into the predicted C/D collision and resolved it keeping both lanes' rows. Phase 6 goes 1 open → **0** | T-6-84 | Yes | No |
| ~~[D](./LaneD.md)~~ | ✅ **Done** — `df191bf889` + `1659dd11f7`, suite 768 → 776. Option A: the check was written, so no ruling was needed, sought or recorded. Phase 6 goes 7 open → 1 (T-6-84, Lane C's). Also corrected T-6-52's stale status cell, a row this lane did not own | T-6-20/32/44/58/70, T-6-10 | Yes | No — Option A taken |
| ~~[E](./LaneE.md)~~ | ✅ **Done** — discharged under **Option 1** as quick task `260901-ejo`, not from this spec's own branch: `1d37a42441` + `de0121708a` + `f93b11cec3`. Suite unchanged. `LaneE.md` itself carries no completion banner — the record is `.planning/quick/260901-ejo-.../260901-ejo-SUMMARY.md`. **Two items it left open:** gate T3-G8 missed literally (7 / **249**, attributed in the summary), and a **blocker raised for the orchestrator** on concurrent lane staging into the shared index — see § Concurrency below | — | No | No |

## Concurrency and file ownership

Lanes A, B, C, E touch disjoint files and may be authored in parallel. In the primary tree **commits
serialize** — it is one working tree, and it is protected (see Shared Rules).

**To run lanes genuinely in parallel, give each one its own `git worktree`:**
[`lanecookbook.md`](./lanecookbook.md) — setup, the mandatory preflight, parallel-execution hazards,
merge order, and teardown, all Windows/PowerShell. Read § 2 and § 3 of it before creating any
worktree: a lane worktree driven by the primary tree's venv silently tests the **primary
repository**, because the editable install writes an absolute path. That was measured, not assumed.

**One known collision:** Lanes C and D both edit
`.planning/phases/06-d8-gate-closure/06-SECURITY.md`, and both touch its frontmatter
`open_threats:` list (line 20). Lane C edits the `T-6-84` row; Lane D edits the five sibling rows and
`T-6-10`. Whichever lands second re-reads the file and reapplies its own edit — do not resolve by
overwriting the other lane's row.

Lanes A and B both concern the `aa4_run_orchestration` family but touch different files
(`tests/test_aa4_run_orchestration.py` vs `src/hayes_verify/aa4_run_orchestration.py` +
`tests/test_aa4_run_orchestration_purity.py`). No conflict.

## Shared Rules — binding on every lane

These are repository invariants from `CLAUDE.md`, not lane preferences. Violating one is a defect
regardless of whether the lane's own acceptance criteria pass.

**Interpreter binding (T-1-28).** Always `./.venv/Scripts/python.exe`. Never bare `python`. A sibling
worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system
interpreter, so bare `python` silently tests the *wrong repository*. This was measured, not
hypothesised.

**Protected worktree (T-1-11).** This tree carries unrelated in-progress Wave 2D work. Never run
`git clean`, `git reset`, `git stash`, or `git checkout --`. Never run `ruff check --fix` or
repo-wide `ruff check src tests`. Lint only the files your lane edits:

```
./.venv/Scripts/python.exe -m ruff check <the files you touched>
```

**Worktree baseline.** `git status --short` opens at **7 modified tracked, 248 untracked**. At lane
close it must show exactly that plus your own intended changes. Record both counts in your summary.

**Standing scope constraint.** No live run, live evidence acquisition, result persistence, GitHub App
use against the target repository, workflow dispatch, push, merge, or binding activation is
authorized. `AA4-BLUTO-ONE-RUN-002` expired unused. Every acceptance criterion below is checkable by
fixture test, code inspection, or written record — by construction.

**Threat-register rule.** A `mitigate` row must either name the executable check that enforces it (a
test function, a schema constraint, or a runnable command) or carry `accept` as its disposition with
a rationale. A `mitigate` row with no named enforcing check must not be written. If your lane's
mitigation needs a new check, your lane creates it.

**Human checkpoints.** An agent may prepare a recommendation; it may not rule, and it may never
record a ruling that was not given. If a checkpoint has not been performed, the correct record is
that it has not been performed.

## Shared quality practices — earned in v1.0, apply to every lane

These are the retrospective's findings. They are the reason this debt exists; ignoring them
regenerates it.

1. **Observe the regression test failing before the fix.** Not "a test that would fail" — one
   demonstrated red against the pre-fix behaviour. Paste the failure output into your summary. This
   caught vacuous tests repeatedly in v1.0, including several the plans themselves specified.
2. **Ask "what mutation would make this fail?" of every control you write or touch.** If nothing
   answers, the gate is decorative. **A check that cannot fail is indistinguishable from a check that
   passes** — this is v1.0's single top lesson.
3. **A control must *call* the predicate it validates, never restate it.** "Assert the property would
   be detected" enforces nothing; "assert the detector detects it" does. Three instances shipped and
   passed review in v1.0 (T-4-45, T-6-52, CR-01's sibling).
4. **Sweep the repository for the shape of your fix, not just the file that surfaced it.** Every v1.0
   fix pass left a sibling instance untouched — that is precisely why Lane A exists.
5. **Ship the negative control in the same commit as the gate.** Where this was done, gates held.
6. **Record what your green result does *not* prove**, in the artifact itself. A future reader has
   only the document.
7. **Reconcile plan-time documents at close.** Anything written before the work is a prediction.

## Test baseline

| Command | As briefed (all five lanes) | Measured 2026-09-01, all five lanes closed |
|---|---|---|
| `./.venv/Scripts/python.exe -m pytest -q` | **765 passed**, 0 failed, 0 skipped | **778 passed**, 0 failed, 0 skipped |
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | **765 passed** — identical count (D5-10 offline equality) | **778 passed** — identical count; offline equality still holds |

Both must hold at lane close, with the count raised by exactly the tests your lane adds.

**The 765 column is the figure every lane was briefed against, and it is kept.** The delta is
accounted for lane by lane: A +2 → 767, B +1 → 768, D +8 → 776, C +2 → **778**. Each lane's own
acceptance criterion still reads `765 + (tests you added)` **as written at briefing time, and those
lines are deliberately not retro-edited** — Lane C § 9.3 and the Lane E summary each recorded that
decision explicitly, and Lane D's register applies the same treatment to audit-time prose. A spec is
the record of what was asked for; editing it after the fact to match the answer destroys that record.
Only this table, which is a live index rather than an audit-time artifact, tracks the tree.

Read `lanecookbook.md` § 1a before treating **either** column as the bar inside a lane worktree: a
lane tree collects **719**, not 765, with 4–5 pre-existing failures, because 46 of these tests read
untracked or gitignored content that exists only in the primary tree. The bar in a worktree is your
own before/after delta.

**Known flake:** `test_injected_fsmonitor_config_cannot_execute_a_program` skips
non-deterministically under load (observed once in four full-suite runs). A `0 skipped` attestation
is reproducible but not guaranteed. Do not chase it; note it if you see it.

## Commit convention

Match existing history: `fix(NN): <what changed>` for code, `docs(phase-NN): <what changed>` for
records. Stage by explicit path — never `git add -A`, which would sweep 248 unrelated untracked
paths. One atomic commit per closed finding.
