# Phase 6 — prepared sign-off — **RECOMMENDATION ONLY**

> ## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT
>
> This is an agent-prepared recommendation, authored 2026-09-01. Per `CLAUDE.md` § Human
> checkpoints, an agent **may prepare a recommendation; it may not rule, and it may not record a
> ruling that was not given.** Nothing here ticks a box in `06-SECURITY.md`, and nothing here
> changes `status:`. Both remain exactly as the audit and the three remediations left them.
>
> The decision belongs to the plan author or the developer. If it is not made, the correct record is
> that it has not been made.

---

## 1. What is actually true today, re-measured rather than restated

Every figure below was measured in the primary tree on 2026-09-01 under
`./.venv/Scripts/python.exe`, with the interpreter binding preflighted
(`hayes_verify.__file__` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`).

| Claim | Measured |
|---|---|
| Threat register totals | **85 total = 79 closed + 6 accepted + 0 open.** `open_threats: []` |
| Suite, online | **778 passed, 0 failed, 0 skipped** |
| Suite, `-p tests.aa4_suite_netblock` | **778 passed** — identical count; D5-10 offline equality holds |
| Worktree | 7 modified tracked / 248 untracked — the protected baseline, no phase-6 residue |

`threats_open: 0` is now a **fact**, not an aspiration. The last open row, T-6-84, was closed by
Lane C at `565415233d`.

**All three post-audit closures took the route that needs no ruling — writing the check:**

- T-6-52 — `6f436695e5` (2026-08-31)
- T-6-20/32/44/58/70 — `df191bf889` (2026-09-01, Lane D)
- T-6-84 — `565415233d` (2026-09-01, Lane C)

None was closed by re-disposing the row to `accept`. `accepted_risks` gained nothing; the six
accepted risks (AR-P6-01 … AR-P6-06) are all pre-existing and were audited as factually true.

## 2. The two unticked boxes are not the same kind of thing

**Box 5 — `threats_open: 0` confirmed.** This is **mechanical and now satisfied.** Its cell still
reads "**1 open (T-6-84)**", which was true at audit and is false today. Ticking it asserts nothing
a reader cannot re-derive from the register in ten seconds.

**Box 6 — `status: verified` set in frontmatter.** This is **the ruling**, and it is the only part of
this document that needs you.

Box 1 is also stale in the same present-tense way: it reads "78 closed, 6 accepted, **1 open
today**". Today is 79 / 6 / 0.

## 3. What still is not true, and I recommend fixing before the flip

The audit's own § Corrections records three register cells that state facts that are simply not
true. I re-ran each named command today. **All three are still false:**

| Cell | The row asserts | Measured 2026-09-01 | Finding |
|---|---|---|---|
| **T-6-09** | `grep -c 'venv/Scripts/python' 06-01-PLAN.md` "counts one occurrence per automated verify" | **12** occurrences vs **3** `<verify` blocks — and the command is *positive-only*: it can never see a bare `python` beside a good one | C-1 |
| **T-6-31** | "`git status --porcelain -- src/` empty" | **not empty** — `src/hayes_verify/evaluator_families/` and `src/hayes_verify/evaluator_registry.py`, both protected by T-1-11 | C-5 |
| **T-6-65** | `grep -c 'pytest.skip'` prints **1** | **11** in each classifier file; **2** actual call sites. The row's number has never been printed by that command | C-8 |

In every case the *substantive* property holds and is separately pinned — these are **wording
defects in closed rows, not open vulnerabilities.** But they are false sentences that read exactly
like controls, in a register about to be labelled `verified`. That is the precise failure mode this
project exists to prevent, and it is the failure mode the audit's own closing paragraph names.

Two of the three findings explicitly invite the correction: C-1 says "a future rewording should
state the assertion the command can actually make"; C-8 says "the grep assertion should be restated
as a call-site count, or replaced by an AST assertion".

**There is a satisfying closing note available on C-1.** The complement scan the auditor had to run
by hand — the one that *can* see a bare `python` — now exists as a standing gate:
`tests/test_d8_closure_interpreter_binding.py`, written by Lane D. T-6-09 can cite it.

**Also worth a look, lower priority:** T-6-72's cell reads "the full suite **today** reports 764
passed". True on 2026-08-31, stale now (778). Same present-tense pattern Lane D corrected in T-6-83.

### The precedent for how to correct them

Lane D's T-6-83 correction is the shape to copy: **fix the live row cell, add a dated correction
marker, and leave the C-N finding entirely unedited.** The finding is the audit-time record of what
was authored; the row is a live claim. Correcting a record's prose does not retire the finding —
C-2 says so in as many words.

## 4. Recommendation

**Correct the three cells first, then flip. Do not flip over them, and do not hold the phase for
them.**

Concretely, in one commit:

1. Restate T-6-09's cell — cite `tests/test_d8_closure_interpreter_binding.py` as the assertion the
   original grep could not make; keep C-1 unedited.
2. Restate T-6-31's cell as "no **tracked**-path output", naming the two Wave 2D paths and
   attributing them to the T-1-11 baseline — the wording `06-03-SUMMARY.md:100` already uses
   honestly; keep C-5 unedited.
3. Restate T-6-65's cell as a **call-site** count of 2; keep C-8 unedited.
4. Refresh box 1's stale "78 closed … 1 open today" to **79 closed, 6 accepted, 0 open**.
5. Tick boxes 5 and 6, set `status: verified`, and replace the "Approval: withheld" paragraph.

**Why flip at all.** All 85 threats are dispositioned, zero open, every post-audit closure was by
enforcement rather than judgement, the six acceptances were audited as factually true, and the suite
is green at 778 on both arms. Phases 01–05 all sit at `SECURED` / `verified` / `secured` on exactly
this basis. Holding Phase 6 at `issues_found` when its blocking ground has been removed is itself a
false record — it tells a reader there is an open issue, and there is not.

**Why not flip today, unconditionally.** Three sentences in the register are false and I have
re-measured them as false. They are cheap to fix — prose only, no code, no test run — and fixing
them costs less than explaining them later.

### If you prefer to flip now and correct later

That is defensible, and it is your call. If you take it, the sign-off must **name the three cells as
known-false in the sign-off text itself**, so `verified` is not read as covering them. A `verified`
register with an undisclosed false cell is worse than an `issues_found` one with a disclosed one.

## 5. Proposed replacement text for § Sign-Off

**Adopt only if you rule. Ticking these boxes is the ruling.**

```markdown
## Sign-Off

- [x] All 85 threats have a disposition and a recorded status — **72 closed, 6 accepted, 7 open at
      audit; 79 closed, 6 accepted, 0 open as of 2026-09-01**
- [x] Accepted risks audited in § Accepted Risks Log — all six pre-existing rationales verified
      factually true; **none created by this audit, and none created by any of the three remediations**
- [x] Threat flags from every SUMMARY incorporated; `unregistered_flag` count **0**
- [x] No implementation file modified
- [x] `threats_open: 0` confirmed — **0 open.** T-6-84, the last open row, closed 2026-09-01 by
      Lane C (`565415233d`) by extending the cited gate to read the document the row is about
- [x] `status: verified` set in frontmatter

**Approval: given <DATE> by <NAME>.** All seven rows open at audit have been dispositioned since,
every one by **writing the check** rather than by re-disposing the row to `accept`: T-6-52 on
2026-08-31 (`6f436695e5`), T-6-20/32/44/58/70 on 2026-09-01 (`df191bf889`), and T-6-84 on 2026-09-01
(`565415233d`). No acceptance was created by any remediation and no ruling was recorded by any of
them. Suite at approval: **778 passed, 0 failed, 0 skipped**, identical under
`-p tests.aa4_suite_netblock`.

**What this approval does not cover, stated rather than implied:**

1. **It is not a human checkpoint ruling.** It does **not** close **D4-15** or **D5-13**, both
   re-presented separately at GATE-02 on 2026-08-31 and **both independently declined**, recorded
   terminally as `RULING NOT PERFORMED`. T-6-85 accepts that state as terminal, not pending
   (AR-P6-06).
2. **It does not close WR-04 or the prose half of WR-03** — false statements in the prose of
   *shipped governance records* (`docs/aa4-d8-corrected-readiness-declaration.md`). Their correction
   is a human's call, is outside this register, and remains **awaiting disposition**.
3. **It does not extend past this phase.** The citation gate Lane C wrote reads this phase's
   `06-07-SUMMARY.md` only; phases 01–05 summaries are read by no citation gate. The interpreter
   gate Lane D wrote reads the seven `06-*-PLAN.md` documents only — **not any command a future
   operator actually types at a shell**.
4. **Resolution is not verification.** The citation gate proves a cited test is *defined*, not that
   it asserts what the citing sentence claims — the T-4-19 distinction, and the reason Phase 4's
   "74/74 present" audit still yielded four real defects.
```

## 6. What I did not do

I did not tick a box, set `status:`, edit § Sign-Off, or modify any row cell. `06-SECURITY.md` is
byte-identical to its committed state. The three cell corrections in § 4 are **proposed, not
applied** — they are row edits in a governance register, and they should land in a commit that
carries your ruling, not ahead of it.
