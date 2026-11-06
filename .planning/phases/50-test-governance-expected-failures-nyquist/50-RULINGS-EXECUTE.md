# Phase 50 -- developer rulings during execution

Rulings are numbered from R50-09, after the planning rulings R50-01..08 in `50-RULINGS-PLAN.md`.
Each question was asked with one `AskUserQuestion` call in the main session. No subagent sat between
any question and its answer. The option marked "(Recommended)" was the orchestrator's
recommendation, and selecting it is the developer's ruling. The standing instruction "keep going
unattended" rules nothing here.

## R50-09, header "50-01 stop"

**The stop.** The 50-01 executor finished Tasks 2 and 3. It made two commits: the check at
e38c051266, then the diagnosis, alone, at 3f3fccc7d0. It then stopped under template rule 14 at
Task 3's last acceptance check. `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and
`ls "$PH"/50-*-PLAN.md | wc -l` each printed 7 where 6 was registered.

**Orchestrator reproduction at 3f3fccc7d0.** The seven matches are `50-01-PLAN.md` through
`50-06-PLAN.md`, plus `50-RULINGS-PLAN.md`. Exactly 6 files match `^50-\d\d-PLAN\.md$`, and no
HXF fix plan exists.

**Question as asked:** Plan 50-01 stopped at its last acceptance check. T-50-06 expects `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and `ls "$PH"/50-*-PLAN.md | wc -l` to print 6; both printed 7. The seventh match is 50-RULINGS-PLAN.md, the planning-rulings record committed before the plans, which the glob also catches. Measured: exactly 6 files match ^50-\d\d-PLAN\.md$ (50-01..06), and no HXF fix plan exists. Every other 50-01 figure matched: 13 failed in 1094.13s with each cause as registered, check self-test 10/10, PROBLEMS 0, and the diagnosis committed alone at 3f3fccc7d0. How should the stop be judged?

**Options offered, in order:**

- `Glob over-match; accept (Recommended)` -- "The 7 is 6 numbered plans plus 50-RULINGS-PLAN.md, so T-50-06's intent (no fix plan before the diagnosis commit) is met. Record it as ruling R50-09 in 50-RULINGS-EXECUTE.md with the measured file list, commit the 50-01 SUMMARY, and mark 50-01 done. No file is edited. Later plans and the re-plan use the numbered pattern 50-[0-9][0-9]-PLAN.md for plan counts."
- `Hold for me` -- "50-01's two commits stay as they are, and nothing further runs until you look."

**Option selected (verbatim):** "Glob over-match; accept (Recommended)"

**Free-text notes (verbatim):** none

**Not covered by R50-09:** the timed `demo0_summary` build ran 333.37 s, against prior figures of
178.6-190.6 s and the 180 s bound. 50-PREREGISTRATION.md § A registers the seconds as a
measurement, not a prediction. The diagnosis records the figure without claiming a cause. It goes
to the developer at the 50-02 fix-or-keep checkpoint (the S13 cluster).
