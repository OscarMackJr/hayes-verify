# Phase 86: End Suite & Disposition Closure - Research (ROUND 1 ONLY)

**Researched:** 2026-12-13
**Domain:** governance checkers (`.py.txt`, stdlib only), a blocking developer sitting, and a record table; no product code
**Confidence:** HIGH on measured facts (every number below was produced by a read-only command in this session); MEDIUM on design recommendations (they are agent proposals, not rulings)
**HEAD at research:** `53fbd8bfabd687f2ee9a5bd1a61097b7601f8211`, porcelain 266 before and after, `ps -W | grep -i venv | grep -ic "pytho[n]"` = 0. No pytest was run. Only this file was written inside the tree.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Every answer below is the developer's selection. The orchestrator asked each question through its own
`AskUserQuestion` in the main session on 2026-12-13, and every pick was the Recommended option. These decisions settle
the process only. None of them disposes of any item. The 12 R85-C1 items are disposed at the D86-01 sitting.

- **D86-01: a blocking packet sitting, before the freeze (the D83-01 pattern).** The 12 items are CR85-IN-03..08
  (85-REVIEW.md) and CR85G-IN-01..06 (85-REVIEW-GAPS.md).
  - The first plan measures each item at HEAD into a sitting packet.
  - It writes a read-only sitting check, with a self-test and a rehearsal over an answered form.
  - It commits the packet and the check alone, before any question is asked.
  - The orchestrator then asks one question per item, with the options Accept and Fix in Phase 86. The sitting is
    never auto-approved and never answered by agent-authored text. The agent may recommend; it may not rule.
  - The record is committed alone.
- **D86-02: declined items are fixed in a fix plan, before the freeze (the D83-03 pattern).** Each fix has a named test
  that is RED first, by AssertionError. Fixes are additive, and an assertion removal or merge is a STOP. The CLGOV-01
  and D5GOV-01 governance sets go in the verify set of any plan that adds a module or a test file. If nothing is
  declined, there is no fix plan.
- **D86-03: the two verifier open items are notes, not rows. ROWS stays 62.**
  - The CR84G2-WR-03 row cites its committed plant (85-08 RED f4e1b050c0, fix d07c465c69) and discloses that the
    mutant-kill evidence is the scratch `C:/temp/v72-p85/85-08-mutant.py` only.
  - The `tests/suite_estimates.json` precheck row still reads 26 passed; the file now holds 36. If pass 2's re-shard
    runs, the procedure's estimates cut removes every timed file's entry, this one included. If no re-shard runs, the
    stale row is disclosed in the run record. Either way, the end suite does not depend on it.
- **D86-04: carry D83-04.** An unregistered red is any red outside the pre-registration that is not a D79-02 stall.
  Each one is a STOP. The orchestrator holds one blocking Accept / Fix question per red, never auto-approved.
  - A Fix lands with a RED-first test, after the run and before the table.
  - An Accept is recorded as an accepted-by-ruling note in the run record. It is not a new table row unless the
    developer rules so.
- **D86-05: one pass 2 serves both purposes.** When pass 1 puts a shard at 3600 s or more:
  1. rule the pass-1 reds first, and land any fixes;
  2. then commit the pass-2 freeze: the re-shard manifest, the weights record, the cut estimates file, and the pass-2
     pre-registration in the successor's pass-2 form;
  3. pass 2 runs all six shards once.

  A shard still at 3600 s or more after pass 2 is a STOP (D40-14).
- **D86-06: with no pass 2, only the touched shards re-run.** If no shard reaches 3600 s but a red needed a fix, only
  the shards holding the touched files re-run, at a new frozen commit, recorded with `--pass-number 2` next to pass 1.
  The whole suite is not re-run.
- **D86-07: the latest pass per node decides PASSED (D83-08).** For each FIXED row's named test, the latest pass that
  ran the node decides. If pass 2 re-ran all six shards, pass 2 alone decides. The successor checker reads both records
  and states which pass it used for each node.
- **D86-08: one file, sections by origin.** `.planning/v7.2-DISPOSITION.md` has:
  - § A: the 32 start items (RESEARCH § 3-5; Q3). The 15 accepted among them cite R84-01..15 of the Phase 84 sitting
    record. Its 16th Accept, R84-16 CHECK83-PIN, was an extra ask (D84-09) and is not one of the 32.
  - § B: the 18 CDFIX-04 findings (D85-03), each FIXED with its 85-0N plant and fixing commit;
  - § C: the 12 R85-C1 items, each FIXED or ACCEPTED per the D86-01 sitting;
  - § D, counted as EXTRA, not ROWS: see D86-10.

  The check prints `ROWS 62`, `EXTRA 6` and `PROBLEMS 0`, and checks each section's id set separately.
- **D86-09: the expected ids are frozen in the ENDCHK successor.** The 62 ids, and the 6 EXTRA ids, are written
  literally into the successor checker with their sources cited, when it is built RED first. It does not read
  REQUIREMENTS.md at check time (trap 6, CHECK83's stale pin). Its self-test plants a missing, an extra and a
  duplicate id, alongside the CR83-IN-04, CR83G-WR-01..03 and CR83G-IN-01 plants CDEND-03 names.
- **D86-10: § D EXTRA lists the six R85-E3 fixes.** CR85-WR-01..04 and CR85-IN-01/02 are FIXED, each with its fixing
  commit (28dfcb427b, d5b0f19ab4, b6746c6115) and named test. Each named test must be PASSED in the end suite (D86-07).
  - **Not ruled:** where R84-16 CHECK83-PIN (accepted, outside the 32) appears in the table. It could be listed in
    § D, which would make the line `EXTRA 7`, or it could be left out. The developer's EXTRA selection named only the
    six R85-E3 findings. Put the question to the developer as an extra ask at the D86-01 sitting, before the ENDCHK
    successor freezes its id set.
- **D86-11: two planning rounds, checkers first.**
  - Round 1 plans four things, none of which depends on the rulings: the sitting packet and check; the
    orchestrator-only sitting; the CHECK83 successor (RED first, with the pass-2 form); and the ENDCHK successor (RED
    first, with the frozen 62 + 6 ids).
  - Round 2 is planned after the sitting record is committed. It covers the fix plan (only if anything is declined),
    the pre-registration and freeze, the orchestrator's background run, and the classify-and-table plan.
  - Fix tasks are written against real rulings, never in advance.
- **D86-12: unattended from the freeze to the gates (Q8).** The run starts at the freeze commit once
  `scripts/suite_precheck.py <frozen sha> <N0>` prints `PRECHECK_OK`. There is no extra go/no-go checkpoint. It stops
  only at blocking gates: the D86-01 sitting; an unregistered red (D86-04); a stall (D79-02); a store-leg skip or fail
  (D79-03); a shard still at 3600 s or more after pass 2 (D40-14).
- **D86-13: the milestone closes after Phase 86 is verified, in D83-09's order.** 1. `/gsd-audit-milestone`; 2. close
  rulings, asked of the developer; 3. close by hand: archive, MILESTONES entry, local tag `v7.2`, with no push. No SDK
  `phase.complete` or milestone verbs.
- **Carried, not re-asked:** Q5 (one governed suite, at the end only; the v7.1 end suite aa49d2aa72 with 11
  pre-registered reds is the baseline; no pre-emptive re-shard, research trap 5); D79-01 (keep-awake loop,
  process-scoped, disclosed); D79-02 (Kernel-Power 506/507 read first on any shard at 3600 s or more or any timeout
  red; a stall is a STOP); D79-03 (confirm `C:/temp/v67-run/store` and `C:/temp/v70-render/` exist before the freeze;
  a skip or fail on any store leg of `tests/test_demo5_real_render.py` is a STOP); D79-04 (the pre-registration record
  is committed alone and that commit is the frozen commit; the orchestrator runs the shards in the background, one at a
  time; no executor runs them; no commit lands while a shard runs); D83-05 (per-shard seconds recorded;
  `tests/suite_shards.json` written only by the Re-sharding rule; `measure-record --pass-number 2 --prior-record ...`
  writes the manifest as measured from pass 2, nothing reverted); D83-08 (a FIXED row needs a PASSED test in the end
  suite, so the table is written after the suite); R85-C1 (ROWS 62).

### Claude's Discretion

- File names under `.planning/phases/86-end-suite-disposition-closure/`. The research proposes
  `86-PREREG-CHECK.py.txt` and `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (the `.py.txt` lint-gate rule, trap 9).
- The form of the packet, the pre-registration and the run record. Each must be machine-checkable.
- The agent's recommendation on each sitting question. It is a recommendation only.
- Whether the 79/83 classifier logic is reused in the CHECK83 successor or rewritten there.
- The expected-PASS list in the pre-registration. It is extracted mechanically: every FIXED row's named test, plus
  the three real-render store legs.

### Deferred Ideas (OUT OF SCOPE)

None. The discussion stayed within the phase scope.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CDEND-01 | A v7.2 pre-registration checker succeeds CHECK83; built RED first before the freeze; fixes CR83-CR-03/04, WR-01/03/04, IN-05; adds the pass-2 registration form; one named self-test plant per finding; CHECK83 byte-identical | § "CHECK83 successor spec" (finding catalogue with grep-able anchors, measured traps, pass-2 form, self-test must not read an on-disk record) |
| CDEND-02 | Governed six-shard suite at a frozen commit, in the background, with the 11 reds pre-registered with reasons; Re-sharding rule with `measure-record` and a pass 2; successor prints `FINDINGS 0` | ROUND 2. Round 1 supplies only the interfaces: pass-2 registration form, node-record parse with `# run: pass-K shard-N`, latest-pass-per-node rule, E-line reasons (measured stable) |
| CDEND-03 | `.planning/v7.2-DISPOSITION.md` with 62 rows; ENDCHK successor fixes CR83-IN-04, CR83G-WR-01..03, CR83G-IN-01; `--check` prints `ROWS 62`, `PROBLEMS 0`; ENDCHK byte-identical | § "ENDCHK successor spec" (frozen 62 + 6 ids listed literally, the R84-16 sequencing recommendation, the CHECK-evidence gap) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Interpreter binding (T-1-28).** Python is always `./.venv/Scripts/python.exe`, never bare `python`. When a workflow step hands you `python -m ...`, substitute. [CITED: CLAUDE.md § Environment invariants]
- **Protected worktree (T-1-11).** Never `git clean`, `git reset`, `git stash`, `git checkout --`. Never `ruff check --fix` or repo-wide `ruff check src tests`. Lint only the files a task edits. [CITED: CLAUDE.md]
- **Threat-model rule.** Every `mitigate` row names the executable check that enforces it (a test function, a schema constraint, a command with its assertion), or is `accept` with a rationale. A gate the plan describes but does not create must be created by a task in that same plan. [CITED: CLAUDE.md § Threat models]
- **Human checkpoints.** A `checkpoint:human-verify` is never satisfied by agent-authored text, never auto-approvable regardless of `workflow.auto_advance`; a partial ruling closes only the part ruled on. [CITED: CLAUDE.md § Human checkpoints]
- **Scope.** No live run, fetch, push, merge, dispatch, activation or promotion. The v4.1 and v6.7 amendments are spent. Phase 86's only "run" is the local test suite (round 2). [CITED: CLAUDE.md § Scope; REQUIREMENTS.md Out of Scope]
- **Anti-patterns.** Bare `python`; trusting the code-review git-diff fallback (pass `--files` explicitly); bash cwd persistence (use absolute paths). [CITED: CLAUDE.md § Critical anti-patterns]
- **Hook behaviour (from the task brief, not re-verified here).** A guard hook denies bare python, `gsd-sdk` state/roadmap/requirements/phase verbs, `--basetemp`, and `git merge-base` (its `merge\b` ban also matches it; check ancestry with `git rev-list HEAD | grep -cx <sha>`). [CITED: memory guard-denies-git-merge-base, guard-hook-enforces-claude-md-rules]

## Summary

Round 1 builds four things that do not depend on any ruling: a sitting packet plus a read-only sitting check (SIT86), the blocking sitting itself, the CHECK83 successor and the ENDCHK successor. All four are `.py.txt` files and markdown records. No file under `src/`, `tests/` or `scripts/` is touched in round 1, so no shard count, estimates entry or governance verify set (CLGOV-01, D5GOV-01) is involved. That is a deliberate scope property to keep: adding a pytest wrapper around either checker would add nodes and change `tests/suite_shards.json` counts (`unsharded_collected` 10072; shard-1 377), which round 2's `--collect-only` check judges.

Measured baseline at HEAD: CHECK83 and ENDCHK are byte-identical to their 7a31b0fd21 blobs (sha256 `298380e2...` and `a2c78e20...`). CHECK83 `--self-test` prints `SELF-TEST 46/46`; ENDCHK `--self-test` prints `SELF-TEST 36/36` and `--check .planning/v7.1-DISPOSITION.md` prints `ROWS 65`, `EXTRA 37`, `PROBLEMS 0`. CHECK83 `--check-record` over `83-PREREG.json` at HEAD prints `PROBLEMS 7` (exit 1), but `PROBLEMS 0` with `--at aa49d2aa72`. That is trap 6 measured again: the pins and the re-derivation read the moving working tree. The successor's pins must be judged at the frozen commit's blobs.

The single most important design consequence: CHECK83's `--self-test` loads the on-disk `83-PREREG.json` as its fixture, and ENDCHK's `--self-test` loads the committed 83 sitting records, packet and node record. In round 1 neither the v7.2 pre-registration, the v7.2 sitting record nor the v7.2 node record exists. Both successors' self-tests must therefore build their clean control from an in-memory synthetic record and injected seams, not from disk. Otherwise "built RED first, before the freeze" cannot be demonstrated.

**Primary recommendation:** four plans in this order: 86-01 packet + SIT86 (commit alone), 86-02 blocking sitting (orchestrator, record committed alone), 86-03 CHECK83 successor (independent of the sitting; may share a wave with 86-01), 86-04 ENDCHK successor, placed after 86-02 so the one R84-16 id-set decision lands as a literal during RED-first construction and never needs a rewrite. Derive SIT86 from SIT84 (the hardened sitting check), take `--tally` from SIT83, and run a code review plus a confirmation review of both successors before round 2's freeze.

## Architectural Responsibility Map

This phase is governance tooling, not a multi-tier product. The tiers below are the ones that matter for planning.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Measuring the 12 items at HEAD | Read-only agent measurement (packet) | Developer sitting | Agent measures and recommends; only the developer rules (CLAUDE.md human-checkpoint rule) |
| Recording a ruling | Orchestrator's own `AskUserQuestion` (main session) | SIT86 `--check-record` | The record is the developer's verbatim selection plus the relay line; the checker only judges the form |
| Pre-registration judgement (classify, freeze, rerun, effective, pass-2) | `.py.txt` checker (CHECK83 successor) | Git blobs at the frozen commit | Judged against committed bytes, never the moving working tree (trap 6) |
| Disposition table judgement | `.py.txt` checker (ENDCHK successor) | Node record (PASSED), ruling records | A FIXED row needs a PASSED test in the end suite (D83-08, D86-07); an ACCEPTED row needs a verbatim developer selection |
| Running the end suite | Orchestrator, background (round 2) | `scripts/suite_precheck.py` as the launch gate | No executor runs shards (D79-04) |
| Product behaviour changes | Out of round 1 | Round 2 fix plan, only if the sitting declines an item | D86-11: fix tasks are written against real rulings |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (venv) | 3.12.10 | Run every checker as `./.venv/Scripts/python.exe -B <file>` | [VERIFIED: `./.venv/Scripts/python.exe -B -c "import sys"` printed 3.12.10] |
| Python stdlib only | n/a | `re`, `json`, `hashlib`, `subprocess`, `pathlib`, `copy`, `io`, `contextlib`, `runpy` | Every predecessor checker states "Standard library only" [CITED: CHECK83, ENDCHK, SIT83, SIT84 headers] |
| `72-WREG-CLASSIFY.py.txt` (CLASS72) | sha256 `834ba514...ac24` | `parse_output`, `norm`, `node_of`, `counts_agree`, `OUTCOMES`, `STRENGTH` | Both CHECK83 and ENDCHK load it by sha-pinned bytes; reuse it, do not copy it [CITED: CHECK83 `load72`, ENDCHK `load_class72`] |
| git (read-only) | installed | `git show <rev>:<path>`, `git log --diff-filter=A`, `git rev-list`, `git cat-file blob`, `git diff --quiet` | The pinning and freeze mechanism |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| ruff | 0.16.3 [VERIFIED: `./.venv/Scripts/python.exe -m ruff --version`] | Lint only the files a task edits; `ruff format --check` is read-only | Never repo-wide, never `--fix`; `.py.txt` files are not ruff targets |
| pytest | pinned by the repo | Only for `tests/test_planning_record_frontmatter.py` (floor 84), run as a single file | Round 1 plans write SUMMARY files that this test judges at HEAD |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Copy CHECK83/ENDCHK bytes then edit (successor) | Edit CHECK83/ENDCHK in place | Forbidden: REQUIREMENTS Out of Scope, byte-identical to 7a31b0fd21 is a success criterion |
| Derive SIT86 from SIT84 | Derive from SIT83 | SIT84 carries the CR84 hardening (per-section relay, follow-up order, Question-as-asked vs packet, header drift, `--rev` committed blobs); SIT83 has `--tally` which round 2 needs. Take SIT84 as the base and add `--tally` |
| A `tests/` pytest wrapper for the checkers | `.py.txt` with `--self-test` | A wrapper changes collected counts and the manifest. No test under `tests/` runs ENDCHK or CHECK83 today [CITED: RESEARCH v7.2 trap 8] |

**Installation:** none. No external package is installed or recommended in round 1.
**Version verification:** stdlib only; the Python and ruff versions above were read from the venv.

## Package Legitimacy Audit

No external packages are recommended or installed by round 1 (stdlib only, Python 3.12.10). slopcheck, `npm view` and `pip index` were not applicable and were not run.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| none | n/a | n/a | n/a | n/a | n/a | n/a |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Measured Baseline (everything run in this session, read-only)

| Command | Result |
|---------|--------|
| `git rev-parse HEAD` | `53fbd8bfabd687f2ee9a5bd1a61097b7601f8211` [VERIFIED] |
| `sha256sum` CHECK83 working tree vs `git show 7a31b0fd21:<path>` | both `298380e2b5cce72616b08e5aed208ad0e7e069f6a37ebfb63ba515ccbf78fa59` [VERIFIED] |
| `sha256sum` ENDCHK working tree vs `git show 7a31b0fd21:<path>` | both `a2c78e208c20a96eb21256ac96ba3f35cf0e79efcd9c7f23c0b7d9b2abd450f2` [VERIFIED] |
| `git diff --quiet 7a31b0fd21 HEAD -- <CHECK83> <ENDCHK>` | exit 0 (FROZEN_DIFF=0) [VERIFIED] |
| CHECK83 `--self-test` | `SELF-TEST 46/46` [VERIFIED] |
| CHECK83 `--check-record .../83-PREREG.json` (working tree) | EXIT=1, `PROBLEMS 7`: expected_pass re-derived 20 vs expected 56; `param ids: record 0 vs predictions 9`; `REQ_NAMES 0 or FIXITEM 10 differ (34, 10)`; REQUIREMENTS.md sha256 `ac151eb7...` != pin `676dc5bb...`; `tests/suite_shards.json` sha256 `6ade4e78...` != pin `2cf1402e...`; `manifest_at_freeze differs from the manifest` [VERIFIED] |
| CHECK83 `--check-record ... --at aa49d2aa72` | EXIT=0, `PROBLEMS 0` [VERIFIED] |
| ENDCHK `--self-test` | `SELF-TEST 36/36` [VERIFIED] |
| ENDCHK `--check .planning/v7.1-DISPOSITION.md` | `ROWS 65`, `EXTRA 37`, `PROBLEMS 0` [VERIFIED] |
| SIT83 `--self-test` / SIT84 `--self-test` / DEBT72 `--self-test` | `SELF-TEST 25/25` / `46/46` / `30/30` [VERIFIED] |
| `scripts/suite_dangling_walk.py` | `DANGLING 0` [VERIFIED] |
| `C:/temp/v67-run/store`, `C:/temp/v70-render/` | both exist (D79-03 precondition would hold today) [VERIFIED by `ls`] |
| `C:/temp/v71-p83/pass-1/shard-1..6.txt` and `pass-2/` | still on disk (scratch, uncommitted) [VERIFIED] |

Interpretation of `PROBLEMS 7` (differs from the earlier figures `PROBLEMS 1` at research time and `PROBLEMS 7` in the 84 packet): the 84 packet recorded 7 and this session reproduces 7. Five of the seven are re-derivation failures that appear because the working-tree sources moved after FROZEN1 (the `expected_pass` count, param ids and the REQ_NAMES derive from REQUIREMENTS.md sections and test files as they are now). This is not a defect to fix in CHECK83; it is the reason the successor must judge everything at a named commit.

## Round 1 Plan Decomposition (recommended)

| Plan | Wave | Autonomous | Delivers | Depends on |
|------|------|-----------|----------|-----------|
| 86-01 | 1 | yes | Re-measure the 12 items and write `86-SITTING-PACKET.md` (13 entries); write SIT86 with `--self-test` and rehearsal over answered forms; commit the packet and SIT86 alone (C86-K) | none |
| 86-02 | 2 | no: `checkpoint:human-verify gate="blocking"` | Pre-sitting checks, 13 questions in 4 `AskUserQuestion` calls (4+4+4+1), record committed alone, `--check-record` and `--tally` over the committed copy | 86-01 committed |
| 86-03 | 1 or 3 | yes | CHECK83 successor `86-PREREG-CHECK.py.txt`: RED harness first, then fixes, plants, pass-2 form | none (independent of rulings) |
| 86-04 | 3 or 4 | yes | ENDCHK successor `.planning/v7.2-END-DISPOSITION-CHECK.py.txt`: RED harness first, frozen ids | 86-02 (R84-16 placement) |

86-03 has no dependency on the sitting and could share wave 1 with 86-01 if parallel execution is enabled (explicit-path commits only; the worktree is shared and protected). Whether to run parallel is the planner's call. 86-04 must follow 86-02 (reason in § "The R84-16 id-set decision").

After 86-04 and before round 2's freeze, plan a code review of the two successors and SIT86 with `--files` listed explicitly (CLAUDE.md anti-pattern: the code-review Tier-3 git-diff fallback returns a vast, wrong file list). Phase 83 shipped four Critical fail-opens in exactly these two checkers that only a post-hoc review found (83-REVIEW.md CR83-CR-01..04), and governance checkers have needed 2 to 4 review rounds before they failed closed [CITED: memory governance-test-hardening-needs-review-rounds]. Budget for a gap plan.

## The 12 R85-C1 Items Measured at HEAD

R85-C1 ruled ROWS 62 by the selection "Carry all, ROWS 62 (Recommended)" [CITED: 85-EXECUTION-RULINGS.md § R85-C1]. All 12 reproduce at HEAD; none was touched after its review. Last-touch commits: `scripts/suite_precheck.py` 28dfcb427b, `scripts/suite_dangling_walk.py` a7b5348c3c, `tests/test_suite_precheck_scripts.py` 79a66ed0fa, `tests/test_planning_record_frontmatter.py` d07c465c69, `tests/test_demo5_read_model.py` b6746c6115, `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` 76a3b480e0; `git log 6fa6906005..HEAD -- scripts tests` printed nothing [VERIFIED].

Every recommendation below is an **agent recommendation, not a ruling**. A Fix means: a named RED-first test (AssertionError, never ImportError), additive only, plus the cost items in "What a Fix costs".

| Id | State at HEAD (file:evidence) | Class | Recommend | Reason |
|----|-------------------------------|-------|-----------|--------|
| CR85-IN-03 | `tests/test_suite_precheck_scripts.py:311` `def _main_always_ok`; `:316-328` `LOAD_BEARING_CASES` rows head, venv-foreign, ps-missing, porcelain, diff, conftest, dangling all use `_main_always_ok`; only `:322` `venv-own` uses `_main_without_own_pids` | test quality (name overstates) | Accept | Behaviour legs are sound; 85-09 added single-input disarms for five gap rows. Fix is a rename or new variants in a shard-1 file |
| CR85-IN-04 | `scripts/suite_dangling_walk.py:32` `for directory, dir_names, file_names in os.walk(top):` default `onerror=None`; `_is_dangling` at `:23-24` | precheck fail-open (unreproduced) | Accept | An unlistable directory would hide a dangling link, but the suite's own whole-repo walkers then go red and that red is an unregistered red = STOP (D86-04). `DANGLING 0` today |
| CR85-IN-05 | `scripts/suite_precheck.py:99` `pids = {os.getpid(), os.getppid()} if own_pids is None else set(own_pids)` | precheck assumption (unreproduced) | Accept | Documented bash-only invocation (module docstring :23-25); wrapper case does not exist in this phase |
| CR85-IN-06 | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt:452` `for path in (record, sitting):` (sitting may be None), no `startswith("-")` guard (SIT84 has one at its `:401`) | checker latent bug | Accept | `main` cannot reach it today; git rejects option-shaped args, so it fails closed |
| CR85-IN-07 | `tests/test_planning_record_frontmatter.py:82` `CITED_TOKEN` `[0-9a-fA-F]{7,40}` matches decimal and 7-letter hex words | test over-match (fails closed) | Accept | A false hit needs the token to uniquely prefix a real commit; fails closed. A fix edits a regex in a floor-84 judge that judges Phase 86's own records |
| CR85-IN-08 | `tests/test_suite_precheck_scripts.py:123` `pytest.skip(reason)` in `_dangling_link` (`:115-127`) | silent skip | Accept | CHECK83's classifier already turns any SKIPPED outside `known_skips` into a FINDING (`P83.skip_unknown`, self-test case `skip_unknown` [VERIFIED in CHECK83 self-test output]); the successor keeps it. The verifier run executed these with 0 skipped [CITED: 85-VERIFICATION.md] |
| CR85G-IN-01 | `scripts/suite_precheck.py:54-57` `subprocess.run(list(argv), cwd=REPO_ROOT, capture_output=True, text=True, check=False)`; no `encoding`, cp1252 on this host [CITED: 85-REVIEW-GAPS r1.txt] | precheck crash without a `PRECHECK_FAIL` line (reproduced by the reviewer) | Fix | It is the CDEND-02 launch gate. Still fails closed (non-zero), but it breaks the contract the docstring :20-21 states. Two-line fix |
| CR85G-IN-02 | `scripts/suite_precheck.py:51` `ASCII_DIGITS = re.compile(r"[0-9]+")` unbounded; `int()` refuses more than 4300 digits on 3.12 | precheck crash (reproduced) | Fix | One-token fix `{1,9}`; same file, same bundle |
| CR85G-IN-03 | `scripts/suite_precheck.py:128` reads `porcelain =len([line for line in ...` [VERIFIED]; `ruff format --check --diff` prints exactly that hunk and `1 file would be reformatted` [VERIFIED read-only] | formatting byte on a line the fix did not need to touch | Fix | Restoring one space; pairs with IN-01/02/06 in one commit. RED-first needs a test that fails on the missing space (for example the same read-only `ruff format --check` on that one file; `tests/test_aa4_suite_lint.py` and `tests/test_d8_closure_interpreter_binding.py` already invoke ruff, so the pattern exists) |
| CR85G-IN-04 | `tests/test_suite_precheck_scripts.py:459` row `("git-missing", _check_git_missing, PRECHECK["main"], _main_always_ok)`; `:402` `traced = "Traceback" in "\n".join(lines) + err` (cannot fire: `_guarded` swallows the exception) | test quality | Accept | Same class as CR85-IN-03; the behaviour leg is sound (an escaped `OSError` arrives as `code != 1`) |
| CR85G-IN-05 | `tests/test_demo5_read_model.py:1613` `control_raised = True`, `:1621` `= False`, `:1623` `assert not control_raised, control_plant`, `:1624` `assert survived == [control_plant]` | misnamed variable | Accept | Logic is correct. A rename changes an existing assertion line; D86-02 makes any assertion removal or merge a STOP, so avoid it |
| CR85G-IN-06 | `scripts/suite_precheck.py:49` `USAGE = "usage: suite_precheck.py <frozen sha> <N0>"`; the 40-hex rule is only in the docstring | operator message | Fix | The operator who runs the precheck at the Phase 86 launch gets a bare usage line for an abbreviated sha. The pinned `PRECHECK["USAGE"]` comparisons (`tests/test_suite_precheck_scripts.py:382,392`) read the constant, so no test text changes |

Recommendation summary: Accept 8, Fix 4 (CR85G-IN-01, -02, -03, -06), all four in `scripts/suite_precheck.py` as one bundle. The minimum-change alternative is Accept 12; the packet should show both so the developer sees the cost difference. The Phase 85 history is the counter-argument for fixing more: fixing the precheck's four warnings produced six new Info items. Say so in the packet.

### What a Fix costs (put this in the packet, per entry)

- **Shard counts.** Any added test node in a shard-1 file changes the recorded collected count (`tests/suite_shards.json` shard-1 `377`, `unsharded_collected` `10072`). Plan 85-10 had to bump 365 to 377 by hand [CITED: 85-REVIEW-GAPS.md Manifest paragraph]. A fix plan must do the same arithmetic and re-run the partition test. [VERIFIED: manifest values read from `tests/suite_shards.json`]
- **Governance sets.** CLGOV-01 and D5GOV-01 verify sets apply only to a plan that adds a module or a test file (D86-02).
- **Byte-pin regen.** `tests/test_ems_v2_output_regen.py` pins some `tests/test_run_service_*.py` files to exact bytes [CITED: memory byte-pin-tests-catch-ruled-test-edits]. None of the 12 items touches those files; state that in the packet.
- **A Fix names an existing assertion edit as a STOP.** CR85G-IN-05 is the only item whose natural fix is an assertion edit.

### The 13th entry: R84-16 placement (extra ask)

Question to put to the developer: where, if anywhere, R84-16 CHECK83-PIN appears in the v7.2 table. R84-16 was already ruled "Accept (Recommended)" [VERIFIED: 84-SITTING-RULINGS.md `## R84-16 -- CHECK83-PIN`, selection line 258]; the new question must not reopen it and must quote it, so the record does not extend a ruling beyond its question (CLAUDE.md partial-ruling rule; memory ruling-covers-only-what-its-question-named). Offer exactly two options: list it in § D (EXTRA becomes 7) or leave it out (EXTRA stays 6). This is an additive entry, not one of the 12, and not one of the 62.

Note the R84-16 Decline option named a plant `source pins are judged at the frozen commit` in `86-PREREG-CHECK.py.txt` [CITED: 84-SITTING-RULINGS.md R84-16 options]. R84-16 was Accepted, so that plant is not owed. It is still the correct design for the successor (pins judged at the frozen commit's blobs), and it costs nothing; include it, and do not describe it as fixing R84-16.

### Sitting packet and SIT86 specification

- **Base:** copy `84-SITTING-CHECK.py.txt` (modes `--check-packet`, `--questions`, `--check-record [--rev <commit>]`, `--routes`, `--self-test`) and add SIT83's `--tally` (prints `FIXITEM P86-NN <id> RULING R86-NN TEST <file>::<name>` lines, `ACCEPTITEM ...`, and a last line `TALLY FIX <f> ACCEPT <a>`). Round 2 consumes `--tally` the way CHECK83's `fix_items` consumed SIT83's [CITED: CHECK83 `fix_items`].
- **Ids:** P86-01..13 = CR85-IN-03..08, CR85G-IN-01..06, then the R84-16 placement entry (group EXTRA). SIT84's `EXTRA_ID`/`S.extra` rule is the model for the 13th entry.
- **Options per item:** option 1 `Accept`, option 2 `Fix in Phase 86`, with a backticked proposed test name and the RED-first statement on the Fix option (D83-03 pattern). Mark the recommended label `(Recommended)` on exactly one option per entry.
- **Proposed Fix test names must be collision-checked** with `git grep -c "def <name>(" -- tests` before they are written into the packet, as 83-01 Task 1 did (`NAME <name> HITS <n>`, expect 0).
- **Banned words.** The recorded ruling scan refuses `agent`, `inferred`, `assumed`, `presumed`, `unruled`, `auto-approv`, `on behalf` (SIT83/SIT84 `BANNED`; ENDCHK `banned_in` scans selections and, for T sections, the question and option lines). Option and question text that will be copied into the record must not contain them. Run every pinned question, label and description through that list before the commit (memory gate-plan-traps-seen-in-phase-38, trap 1).
- **Rehearsal over answered forms (D86-01, memory rehearse-gate-tests-over-a-ruled-record).** SIT86's `--self-test` builds, in memory from the packet text, an unruled form, an all-Accept form, an all-Fix form, a mixed form, a partial form, and a free-text-plus-follow-up form (SIT84's `build_form`/`form_text`/`form_figures` are the pattern) and asserts the check's figures on each. Every planted case starts from an in-memory unruled form, never from the on-disk record. The record file does not exist at commit time.
- **Commit alone.** C86-K contains exactly the packet and SIT86 (`git show --name-status --format= <C86-K>` lists two lines). Record the sha in the scratch start file.
- **Questions:** `--questions` renders 4 `CALL` payloads (4+4+4+1), each question copied unchanged by the orchestrator.

## CHECK83 Successor Specification (CDEND-01)

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt` (proposed; `ROOT = Path(__file__).resolve().parents[3]` is correct at this depth). **Start from the bytes of** `git show 7a31b0fd21:.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt`, never edit CHECK83.

### Finding catalogue with grep-able anchors (no line numbers: the file is long and cited positionally by nothing)

| Finding | Anchor in CHECK83 (grep this) | Defect, measured by reading | Fix and the named plant |
|---------|------------------------------|-----------------------------|--------------------------|
| CR83-CR-03 | `def run_classify(`; `actual = {s["path"]: sha_file(s["path"]) for s in rec["sources"]}`; `ruled = {r["node"]: r for r in rulings if r.get("node")}`; `parse_run_rulings(Path(run_rulings).read_text` | `--prereg` and `--run-rulings` accept any path; pins come from the record itself; last ruling wins; rulings need only a quoted selection and the relay line | `--classify` exits 2 unless the prereg path equals the committed record and its bytes equal `git show HEAD:<record>`, and the rulings path equals `rec["run_rulings_path"]` with no uncommitted diff; a node named by two rulings is `P83.ruling_malformed`. Plants: `classify: rulings from an unpinned path`, `classify: uncommitted rulings`, `classify: node ruled twice` |
| CR83-CR-04 | `def rerun_problems(`; `for rid in reg.get("ruling_ids", [])`; `fk, f1 = adds[0], reg["frozen1"]`; `need = {"pass", "frozen1", "fix_commits"` | empty `ruling_ids` and `fix_commits` pass; `frozen1` is self-declared | require both non-empty; require `frozen1` equal the `--diff-filter=A` commit of the record; require each Fix ruling's node inside a touched file or re-run shard. Plants: `rerun: empty ruling_ids`, `rerun: empty fix_commits`, `rerun: self-declared frozen1` |
| CR83-WR-01 | `HEAD_ANY_RE = re.compile(r"^_+ .+ _+$")`; `def section_of(` | the regex matches pytest's in-traceback separator `_ _ _ _ ...` so a section ends early | **Do not use the review's own suggested regex `^_{3,} \S.* _{3,}$`.** Measured on the six v7.1 pass-1 outputs: 83 lines match `HEAD_ANY_RE`; the review's regex matches only 71, missing 12 headers that pytest prints with two underscores (`__ test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible __`, `shard-6.txt:156`). Use `^_+ (?=.*[^_ ]).* _+$` (a header has a non-underscore, non-space character), which matched all 83 and excludes `(_ )+_?`. Match on the file-qualified or `Class.test` name where printed, not the bare function name. Plants: `section: chained TimeoutExpired then AssertionError is not PRE_TIMEOUT`, `section: two-underscore header is found`, `section: same function name in two files` |
| CR83-WR-03 | `if base79 is not None:` (in `classify83`); `pairs(argv[1:], {"--prereg", "--pass-dir", "--compare79", "--run-rulings"}, {"--prereg", "--pass-dir"})` | the baseline is optional, so three checks silently vanish | make the baseline required (the v7.2 baseline is the v7.1 end-suite node record, Q5). Plant: `classify: no baseline is a usage error` |
| CR83-WR-04 | `def check_effective(`; `k > top[shard][0]`; `r"^COUNTED pass-(\d+) (shard-\d) (\S+)$"`; `83-RERUN-PASS{k}.json` | uncommitted registration accepted; first of two duplicate `COUNTED` lines wins; `name` may contain `..` | report a duplicate `(k, shard)`; refuse `/`, `\`, `..` in `name`; require the registration committed and `--check-rerun` clean for `k >= 2`. Plants: `effective: duplicate COUNTED`, `effective: path in name`, `effective: uncommitted registration` |
| CR83-IN-05 | `line("PRE", n, o, e["id"])` | any FAILED/ERROR on an expected red counts as PRE whatever its text | each `expected_red` entry carries a registered reason; compare it with the first `E` line of its section (needs the WR-01 fix). Plant: `classify: registered red failing for a new reason`. See "E-line reasons" below |
| Pass-2 form | (absent from CHECK83; R83-E04's reason) | CHECK83 had no registration for a Part R pass; `--check-effective` then printed `PROBLEMS 6` | see "Pass-2 (Part R) form" |
| (not owed) pins at the frozen commit | `actual = {s["path"]: sha_file(...)}` reads the working tree | stale pins on REQUIREMENTS.md and `tests/suite_shards.json` (measured above) | judge pins against `git show <frozen>:<path>` blobs; plant `source pins are judged at the frozen commit` |

### Self-test architecture (the decisive design point)

CHECK83's `self_test()` starts with `rec = json.loads((ROOT / RECORD_FILES[0]).read_text(...))` [VERIFIED by reading `def self_test`]. The successor's record does not exist until round 2. Therefore:

1. Build a synthetic in-memory prereg (`synthetic_rec()`) with a couple of reds, a timeout-only node, a few expected-pass nodes (one parametrised), one absent, one watch and one known skip, using the same key set as the real record. Round 2's real record is validated by `--check-record --at <frozen>`, not by the self-test.
2. Inject seams for every git fact (`show`, `diff_quiet`, `log_adds`, `rev_list`, `blob_sha`) so CR-03/CR-04/WR-04 plants run in memory without touching the repository. ENDCHK's `env["resolves"]`, `env["touches"]`, `env["gov"]` are the precedent. Do not make plants read the working tree: the protected worktree has about 266 foreign paths.
3. Per-sub-id coverage: CHECK83 fails the self-test if any `SUBIDS` entry is not fired by some case (`FAIL no case fires <id>`); keep that rule and add the new sub-ids.
4. Interpreter guard in every mode (CHECK83 has `interpreter guard, all six modes`); keep.

### RED-first evidence (hard acceptance condition)

Executors substitute an ImportError for RED when module and tests are written together [CITED: memory executors-substitute-import-error-for-red]. Require, per finding, a harness (scratch, outside the repo, for example `C:/temp/v72-p86/`) that loads the **old** bytes (`git show 7a31b0fd21:<path>`) and the **new** file and prints one line per plant, `PLANT <name> OLD <sub-ids or -> NEW <sub-ids> WANT <sub-id>`, ending `RED-SIDE <a>/<n>`. This is the 83-11 pattern [CITED: 83-11-PLAN.md Task 1]. A plant is RED when OLD prints no finding (fail-open) and NEW prints the wanted sub-id. An `ERROR` or `ImportError` line does not count. Any on-disk disarm-and-restore leg is likely to be denied by the auto-mode classifier; use in-memory `test_<rule>_is_load_bearing` style legs [CITED: memory classifier-denies-on-disk-disarm-legs].

### E-line reasons (CR83-IN-05), measured

Expected reds are the 11: R66-C01..06, R66-C09..12 (10 REBASELINED/FAILED rows of `.planning/v6.6-RULED-REDS.json`) plus R71-E1 [VERIFIED by the probe `eline_probe.py`: 11 nodes]. I located each red's first `E ` line in the committed-nowhere scratch outputs `C:/temp/v71-p83/pass-1/shard-N.txt` and `pass-2/shard-N.txt` and hashed it:

- All 11 sections were found; **pass 1 and pass 2 give identical first-E-line sha256 prefixes for every node** (stable across two runs) [VERIFIED].
- Several reds share a line: R66-C02 and C03 (`AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []`), R66-C05 and C06 (`AssertionError: assert True is False`). A reason check on the first `E` line therefore cannot tell C02 from C03; it detects a *changed* reason, which is what CR83-IN-05 asks.
- The Phase 66 `base65_eline_sha256_prefix` field in the ruled-reds file equals the v7.1 line for only 2 of the 10 rows (C10 `assert False is True`, C11 `assert None is not None`); the other 8 differ. **Do not use `base65_eline_sha256_prefix` as the registered reason.** Measure the reasons from the v7.1 pass-1 outputs and record them in the v7.2 prereg (and say they were measured there, since those outputs are uncommitted scratch).
- Some first E lines carry environment text (for example `AssertionError: registry/real_repository_onboardin...`). A full-line sha256 is stable on this host between two runs, but it is an exact-text comparison; the registered reason should also carry the exception class so a prefix comparison is possible. Decide the comparison strictness in the plan and plant both a changed class and a changed message.

### Pass-2 (Part R) form: what it must check

D86-05 order: rule pass-1 reds and land fixes first; then one commit holding the re-shard manifest, the weights record, the cut estimates file and the pass-2 pre-registration; then pass 2 runs all six shards. Facts the form must encode, with sources:

- **Allowed paths of the pass-2 freeze commit (FROZEN_R):** `tests/suite_shards.json`, `tests/suite_estimates.json`, the weights record, the pass-2 prereg; `git diff --quiet <last fix or FROZEN1> FROZEN_R -- src scripts` exit 0; porcelain N0 [CITED: 83-07-PLAN.md Part R; SUITE-SHARD-PROCEDURE.md § Assignment and § Re-sharding rule].
- **The re-assignment leaves `measured: false` and an estimates file cut down by code to files with no testcase in the junit** [CITED: SUITE-SHARD-PROCEDURE.md § Assignment]. At HEAD `tests/suite_estimates.json` holds **70 entries and all 70 paths are files of the current manifest** [VERIFIED by script]. After a full six-shard measurement every file is timed, so the cut empties the file.
- **A consequence round 2 must plan for, and the form must be able to register:** `tests/test_suite_shard_six_tools.py::test_no_estimate_summary_line_carries_a_clock_suffix` begins `assert entries, "vacuous: the estimates file has no entries"` [VERIFIED by reading], so an empty estimates file at FROZEN_R makes it red. That test and `tests/test_suite_shard_six_measurement.py::test_the_record_names_the_measured_commits_and_is_absent_from_them` were exactly the two unregistered reds (`P83.red_unregistered`) in v7.1 pass 2 at 7268bfbe23, alongside a `P83.pin` finding on `tests/suite_shards.json` [CITED: 83-RUN-RECORD.md Pass 2 classification]. I did not establish why the second one is red (it asserts `manifest_at(commit)["measured"] is False` over `RUN_COMMITS` and a record binding). Treat that as a round-2 research item. The pass-2 form therefore needs pass-2-specific `expected_red` entries, each with a reason, in addition to the surviving pass-1 reds.
- **Pins at FROZEN_R:** `tests/suite_shards.json` and `tests/suite_estimates.json` are judged against FROZEN_R blobs (the v7.1 `P83.pin` finding came from judging the re-shard manifest against the FROZEN1 pin).
- **Node-to-shard map for pass 2** is re-derived from the FROZEN_R manifest; node outcomes are classified regardless of shard; a node in two shards in one pass is `P83.duplicate`.
- **Ceiling:** every pass-2 shard under 3600 s, else a STOP (D40-14). The check records the figure; it does not rule.
- **`--check-effective`:** with pass 2 re-running all six shards, pass 2 alone is effective. With D86-06 (touched shards only), the highest pass per shard is effective and each re-run shard must appear in its committed, `--check-rerun`-clean registration (CR83-WR-04 fix).
- **Registration of the pass-2 prereg must itself be committed alone** (D79-04); the successor's `--freeze` generalises to `--freeze <FROZEN> --pass 2`.

### Interfaces round 2 needs from round 1

- **Node-record form.** `# run: pass-K shard-N` comment lines precede each shard's `OUTCOME node` lines (the 83 record has them: line 3 `# run: pass-1 shard-1` and so on [VERIFIED]); an `uncounted` marker makes `final79` skip a run. The successor defines the v7.2 form, with all passes counted and the latest pass per node winning (D86-07).
- **ENDCHK's `parse_nodes` ignores `#` lines and keeps the last duplicate silently** (`out[rest.strip()] = word`) [VERIFIED by reading]. The ENDCHK successor must read the pass headers, keep `(pass, outcome)` per node, and print which pass decided each FIXED row's node.
- **A committed machine-readable FIXED-evidence ledger** (id to evidence) is the only way to derive the expected-pass list mechanically before the run, because the table is written after the suite (D83-08). Round 1's `--check-record` should accept a ledger path and plant a missing and an extra entry. Building the ledger is round 2.

## ENDCHK Successor Specification (CDEND-03)

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (proposed; `ROOT = Path(__file__).resolve().parents[1]` as in ENDCHK). Start from the bytes of `git show 7a31b0fd21:.planning/v7.1-END-DISPOSITION-CHECK.py.txt`. ENDCHK already contains the 83-11 hardening of CR83-CR-01, CR-02, WR-02 and WR-05 [CITED: ENDCHK header lines 7-8], so those are not owed.

| Finding | Anchor in ENDCHK (grep this) | Fix and named plant |
|---------|-----------------------------|---------------------|
| CR83-IN-04 | `out[sid] = {"sel": sel, "relays": relays` in `def parse_rulings(`; `env["rul"].update(parse_rulings(read_text(rel), kind))` | report a ruling id seen twice in a file, or in two files, as `END.duplicate`. The cross-section half does not reproduce as `END.duplicate` (it is caught as `END.b_ids`) [CITED: RESEARCH v7.2 § 4.2]; the v7.2 id sets are disjoint, so record that and plant only the in-file and cross-file duplicates. Plant: `duplicate ruling heading` |
| CR83G-WR-01 | `if tsec and tsec["sel"]:` in `row_problems` | a T-type row whose ruling section lacks exactly one selection line, or whose `want_type` is None, is `END.accept_no_ruling`; also a selection containing both `FIXED` and `ACCEPTED`. Plant: `T selection emptied with ruling cell '-'`. v7.2 has no row-type (T) rulings unless the sitting creates some; keep the code path and plant it anyway (the requirement names it) |
| CR83G-WR-02 | `def load_class72(` and `runpy.run_path(str(ROOT / CLASS72)` | one `_load_pinned(path, pin, name, raw=None)` that runs `exec(compile(raw, ...))` on the hashed bytes, used for every pinned loader |
| CR83G-WR-03 | self-test cases `sitcheck pin refuses planted bytes` and `sitcheck pin runs real bytes` | make the pin injectable; feed a snippet whose sha256 is the injected pin while the on-disk file differs; assert the snippet's marker global is present in the returned dict. Plant: `pinned loader executes the hashed bytes` |
| CR83G-IN-01 | `closed_evidence` block in `row_problems` (`ev = sorted(r["commits"]) == ... and not r["tests"] and r["ruling"] == "-"`) | two isolated plants (CLOSED with a test cell; CLOSED with a ruling cell) each expecting `END.closed_evidence` alone, plus the existing commit-set and touches plants |

### Frozen id sets (D86-09), with sources, for the literal constants

Counts re-derived this session from the cited sources. Write these as literal tuples with a source comment per group.

- **§ A, 32 ids** [CITED: RESEARCH v7.2 § 3-5; REQUIREMENTS "Item coverage (32)"]: `AUD71-1`, `AUD71-2`, `AUD71-3`, `AUD71-4`, `AUD71-5`, `AUD71-6`; `AUD71-7a`..`AUD71-7g` (7); `D80-09`; `V79-W1`, `V79-W2`; `CR83-CR-03`, `CR83-CR-04`, `CR83-WR-01`, `CR83-WR-03`, `CR83-WR-04`, `CR83-IN-01`, `CR83-IN-02`, `CR83-IN-03`, `CR83-IN-04`, `CR83-IN-05` (10); `CR83G-WR-01`, `CR83G-WR-02`, `CR83G-WR-03`, `CR83G-IN-01`, `CR83G-IN-02` (5); `SHARD3-CEILING`. 6+7+1+2+10+5+1 = 32. Of these, 15 are ACCEPTED by R84-01..15 (the ruling headings' subjects equal the item ids: AUD71-1..4, AUD71-7a..g, CR83-IN-03, CR83G-IN-02, V79-W1, V79-W2 [VERIFIED: `grep -n "^## R84"` over 84-SITTING-RULINGS.md]) and 17 are FIXED (D80-09; AUD71-5, AUD71-6, CR83-IN-01, CR83-IN-02; CR83-CR-03, CR-04, WR-01, WR-03, WR-04, IN-04, IN-05; CR83G-WR-01..03, CR83G-IN-01; SHARD3-CEILING).
- **§ B, 18 ids** [CITED: REQUIREMENTS CDFIX-04; 85-VERIFICATION.md § The 18 CDFIX-04 findings]: the review ids are bare (`WR-01`..), which collide with other phases. **Decision for the planner:** use a phase prefix, recommended `CR84-WR-01`..`CR84-WR-07`, `CR84-IN-01`..`CR84-IN-05`, `CR84G-IN-01`, `CR84G2-WR-01`..`CR84G2-WR-03`, `CR84G2-IN-01`, `CR84G2-IN-02` (7+5+1+3+2 = 18). It matches the 83/85 naming (`CR83-IN-04`, `CR85-IN-03`) and the review files' own `CR84G-`/`CR84G2-` ids.
- **§ C, 12 ids** [CITED: 85-EXECUTION-RULINGS.md R85-C1]: `CR85-IN-03`..`CR85-IN-08` (6), `CR85G-IN-01`..`CR85G-IN-06` (6).
- **EXTRA, 6 ids** [CITED: D86-10; 85-VERIFICATION.md § R85-E3 gap closure]: `CR85-WR-01`, `CR85-WR-02`, `CR85-WR-03`, `CR85-WR-04`, `CR85-IN-01`, `CR85-IN-02`. Candidate 7th: `CHECK83-PIN`.
- **ROWS** = 32 + 18 + 12 = 62; the check prints `ROWS 62`, `EXTRA 6` (or 7), `PROBLEMS 0`, and judges each section's set separately with its own sub-id. Plants: a missing id, an extra id and a duplicate id per section.

### The R84-16 id-set decision (research question answered)

How to make one id-set decision land after the sitting without rewriting the rest:

1. **Recommended: sequence it.** Order 86-04 after 86-02. Its first task reads the committed sitting record's placement selection and writes `EXTRA_IDS` as a literal 6- or 7-tuple. The decision lands once, during RED-first construction, so no later rewrite exists. Add a self-test case `EXTRA_IDS agree with the committed sitting record`, which parses the committed 86 sitting record's placement section (via the same ruling parser the checker already has) and compares. That case is the named enforcing check for the decision (the CLAUDE.md threat-model rule).
2. **Fallback if 86-04 must run before the sitting:** freeze both tuples literally, `EXTRA_BASE` (6) and `EXTRA_IF_LISTED = EXTRA_BASE + ("CHECK83-PIN",)`, and choose between them at `--check` time from the committed placement ruling; if the ruling is absent, print `PROBLEM END.extra_unruled` and exit non-zero. Self-test clean controls for both outcomes. The cost is that the id set is then read from a ruling at check time (a mild departure from "frozen literal"); it still never reads REQUIREMENTS.md.
3. Either way: if § D lists CHECK83-PIN it is an `ACCEPTED` row citing `R84-16` (the heading subject `CHECK83-PIN` binds), not the placement ruling. The placement ruling only authorises inclusion.

### FIXED evidence the v7.1 grammar cannot express (open design point)

ENDCHK `row_problems` requires every FIXED row to name a pytest test with exactly one `def` at HEAD and a PASSED node (`END.test_missing`, `END.test_not_passed`). Seven of the 18 § B findings (WR-03..WR-07, IN-03, IN-05 as DEBT72/SIT84 plants) and the 11 § A findings fixed by the successors are enforced by `--self-test` plants inside `.py.txt` checkers, which no pytest node runs [VERIFIED: 85-VERIFICATION.md lists plants like "SIT84 `WR-03 question rewritten`", "DEBT72 `WR-05 unquoted label`"; no test under `tests/` runs a `.py.txt` checker]. CDEND-03 says "FIXED with its test or check", so the successor must accept a CHECK form. Recommended grammar: the Test(s) cell holds `CHECK <repo path>::<plant label>`; the checker (a) refuses unless the cited file's sha256 at the cited commit matches the blob at HEAD, (b) runs `<file> --self-test` read-only through the venv interpreter and requires an `ok <plant label>` line and a final `SELF-TEST n/n` with no `FAIL`, (c) treats a missing or duplicate label as `END.test_missing`. The ENDCHK successor citing its own plants runs itself as a subprocess. Add plants for each failure of (a) to (c). If the planner prefers not to add a form, those 18 rows could not be FIXED and CDEND-03 as worded could not be met; flag this in the plan rather than silently narrowing the requirement.

## Architecture Patterns

### System Architecture (round 1 data flow)

```
HEAD measurements (read-only commands, file:line)
        |
        v
86-01: packet (13 entries) + SIT86 (--check-packet/--questions/--check-record/--tally/--self-test)
        |  commit C86-K alone
        v
86-02: orchestrator AskUserQuestion x4 calls (4,4,4,1)  --->  scratch record (Write tool, PREFIX log)
        |  [developer's verbatim selections; BLOCKING; never auto-approved]
        |  SIT86 --check-record, copy by Write tool, cmp, commit alone, --check-record --rev, --tally
        v
 sitting record committed ----+---------------------------+
        |                     |                           |
        v                     v                           v
 R84-16 placement ---> 86-04 ENDCHK successor    86-03 CHECK83 successor (independent)
 (EXTRA 6 or 7)        RED harness vs OLD bytes   RED harness vs OLD bytes
                       frozen 62 + EXTRA ids      plants per finding + pass-2 form
        |                     |                           |
        +---------------------+---------------------------+
                              v
        code review + confirmation review of both successors and SIT86 (explicit --files)
                              v
                     ROUND 2 (out of scope here): fix plan, ledger, prereg, freeze, run, table
```

### Recommended file layout
```
.planning/phases/86-end-suite-disposition-closure/
  86-SITTING-PACKET.md          # 86-01 (agent-written; marker line first)
  86-SITTING-CHECK.py.txt       # 86-01 (SIT86)
  86-SITTING-RULINGS.md         # 86-02 (the developer's verbatim selections)
  86-PREREG-CHECK.py.txt        # 86-03 (CHECK83 successor)
.planning/v7.2-END-DISPOSITION-CHECK.py.txt   # 86-04 (ENDCHK successor)
C:/temp/v72-p86/                # scratch: harnesses, call payloads, prefix log (never in the tree)
```

### Pattern 1: derive by byte copy, then prove the original is untouched
Copy the predecessor's blob, rename, edit; after every commit run `git diff --quiet 7a31b0fd21 HEAD -- <CHECK83> <ENDCHK>` (exit 0) and compare sha256 to the two values above.

### Pattern 2: in-memory clean control plus one plant per sub-id
A `build_clean()` that constructs the full valid input in memory (ENDCHK) and a `plant(name, sub, mutation)` helper that must produce exactly `[sub]`; a final loop that fails if any sub-id is never fired.

### Pattern 3: the sitting record as an append-only scratch file with a prefix log
Before each write copy the file, record length and sha256; after the write verify the first L bytes still hash to the old value (`PREFIX <k> <L> OK|MISMATCH`). Free-text ("Other") answers are recorded verbatim as the section's selection, followed by a follow-up section; a note mentioning another item rules nothing about it [CITED: 83-02-PLAN.md Task 2].

### Anti-Patterns to Avoid
- **Self-test reading an on-disk record that does not exist yet.** Use a synthetic in-memory record.
- **Pins on files that legitimately change** (REQUIREMENTS.md, `tests/suite_shards.json`, estimates). Pin immutable sources; judge the rest at a commit.
- **An id set read from REQUIREMENTS.md or RESEARCH.md at check time** (D86-09; ENDCHK's `research_ids` and packet `BID` reads are the pattern to drop).
- **Accepting the reviews' suggested regex without measuring it** (the WR-01 case above).
- **Recording an agent recommendation as a selection, or a note as a ruling on another item.**
- **Asserting a mitigation without the named check** (CLAUDE.md threat-model rule; Phase 1's three missing gates).
- **`git show` through `text=True`** (decodes cp1252 on this host): read blobs as bytes and decode UTF-8 explicitly [CITED: memory git-show-text-true-decodes-cp1252; CHECK83 `gout` already does this].

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Pytest output parsing (`parse_output`, `norm`, `node_of`, `counts_agree`) | a new parser | CLASS72 loaded by sha-pinned bytes | Both predecessors reuse it; 83-REVIEW found no defect in it |
| Sitting packet/record grammar and answered-form rehearsal | a new grammar | SIT84's `parse_packet`, `parse_sitting`, `build_form`, `form_text` (SIT84 46/46) | It already carries the CR84 hardening |
| Table parsing/rendering | a new renderer | ENDCHK's `cells_of`, `parse_table`, `render` | Escaped pipes and 6-cell rows are handled and self-tested |
| Re-sharding and measurement | hand-edited manifest | `scripts/suite_shard_tools.py assign`, then `measure-record --pass-number 2 --prior-record` | `tests/suite_shards.json` is written only by the Re-sharding rule (D83-05) |
| Launch gate | a new precheck | `scripts/suite_precheck.py <frozen sha> <N0>` | Committed in 85-01, hardened in 85-09 |
| Ancestry | `git merge-base` | `git rev-list HEAD | grep -cx <sha>` | The guard hook denies `merge-base` |

**Key insight:** every defect these two checkers had was a fail-open on an input the author assumed was honest (a path, a count in a record, a heading). Reuse the proven parsers and spend the effort on binding each input to committed bytes.

## Common Pitfalls

### Pitfall 1: the self-test depends on the record the phase has not yet written
**What goes wrong:** the successor's `--self-test` reads `86-PREREG.json` or the v7.2 sitting record, which do not exist in round 1; the "RED first" demonstration collapses to ImportError or FileNotFound.
**How to avoid:** synthetic in-memory fixtures and injected seams (above). **Warning sign:** any `ROOT / ...` read of a v7.2 record inside `self_test()`.

### Pitfall 2: a suggested fix copied from a review without measuring it
**What goes wrong:** the CR83-WR-01 regex would miss 12 of 83 real headers. **How to avoid:** every regex goes through a probe over the six committed-scratch shard outputs before it enters the checker. [VERIFIED: probe in this session]

### Pitfall 3: shared E lines make a "reason" less specific than it looks
R66-C02 and C03 share a first E line, as do C05 and C06. **How to avoid:** state in the plan that the check detects a changed reason, not a swapped one, and plant both.

### Pitfall 4: pass-2-only reds
At FROZEN_R the cut estimates file is empty and `measured` is false; v7.1 pass 2 produced two unregistered reds from it (above). **How to avoid:** the pass-2 form registers pass-2-specific expected reds with reasons, or round 2 resolves the cause before the freeze. Round 1 only guarantees the form can carry them.

### Pitfall 5: a ruling extended past its question
The placement question for R84-16 must quote R84-16's recorded Accept and say it is not reopened. A note on one item is never filed under another [CITED: memory ruling-covers-only-what-its-question-named].

### Pitfall 6: banned words and pinned text in the packet
Option and question text is copied into the record and scanned. Run it through the banned-word list and the project's authorising-term sweeps before the commit [CITED: memory gate-plan-traps-seen-in-phase-38].

### Pitfall 7: phase close activates the record rules
Closing Phase 86 makes `tests/test_planning_record_frontmatter.py` judge 86-VALIDATION (a `draft` fails) and the verifier's `verified:` instant (it must not be later than its commit). Make VALIDATION compliant before the close, and check `verified:` against `git log -1 --format=%cI` after committing [CITED: memory phase-close-activates-validation-and-instant-rules]. For round 1's SUMMARYs: use `requirements-completed` / `requirements-contributed`; no frontmatter line may contain `partial` or `not complete` (R85-E1); each id must appear in the plan's own `requirements:` list [CITED: RESEARCH v7.2 § 7; 85-EXECUTION-RULINGS.md R85-E1]. Suggested: 86-03 `requirements-completed: [CDEND-01]`; 86-01, 86-02 and 86-04 `requirements-contributed: [CDEND-03]` (or `[CDEND-01]` for none); CDEND-02 is contributed by nothing in round 1.

### Pitfall 8: GSD helpers that rewrite tracked state
Do not use `gsd-sdk` state/roadmap/requirements/phase verbs (the guard denies them, and they are unreliable here [CITED: memory phase-complete-does-not-update-roadmap, requirements-mark-complete-checks-box-too-early]). Tick REQUIREMENTS by hand at the end. The context-monitor hook can rewrite `STATE.md`; confirm `git diff --quiet -- .planning/STATE.md` before each commit and restore HEAD's bytes by a venv one-liner, never a git undo verb.

### Pitfall 9: executors reaching for forbidden git undo
Name the hand-revert path in each dispatch (restore bytes from `git show HEAD:<path>` through a venv script) [CITED: memory executors-reach-for-forbidden-git-undo].

## Code Examples

### Load a pinned file and execute exactly the hashed bytes
```python
# Source: ENDCHK load_sitcheck (7a31b0fd21), the pattern CR83G-WR-02 asks to apply to every loader
def _load_pinned(path: str, pin: str, name: str, raw: bytes | None = None) -> dict:
    if raw is None:
        raw = (ROOT / path).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != pin:
        raise SystemExit("REFUSED " + name + " sha256 " + sha)
    g = {"__name__": name, "__file__": str(ROOT / path)}
    exec(compile(raw, str(ROOT / path), "exec"), g)
    return g
```

### Judge a source pin at the frozen commit, as bytes
```python
# Source: CHECK83 gout/Src.raw pattern (git show <rev>:<path>, bytes, no text=True)
def blob(rev: str, rel: str) -> bytes:
    p = subprocess.run(["git", "show", f"{rev}:{rel}"], cwd=ROOT, capture_output=True, check=False)
    if p.returncode != 0:
        raise SystemExit(f"REFUSED cannot read {rel} at {rev}")
    return p.stdout
```

### A section header regex that excludes in-traceback separators
```python
# Measured over the six v7.1 pass-1 outputs: 83 of 83 headers match; the review's {3,} form matches 71.
HEADER_RE = re.compile(r"^_+ (?=.*[^_ ]).* _+$")
```

## State of the Art

| Old approach | Current approach | Changed | Impact |
|--------------|------------------|---------|--------|
| ENDCHK reads `RESEARCH.md` ids and the 83 packet BIDs at check time | ids frozen as literals in the checker | D86-09 | no trap-6 staleness |
| CHECK83 source pins read from the working tree | pins judged at a named commit's blobs | this phase | `--check-record` reproduces after later commits |
| `load_class72` hashes then re-reads | hash and execute the same bytes | ENDCHK 83-11 for SITCHECK only | the CR83G-WR-02 half-fix is completed |

**Deprecated/outdated:** CHECK83's `--compare79` optional baseline; CHECK83's rulings-from-any-path; v7.1's `RERUN` form that cannot register a Part R pass.

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted per the template, with one note: the run-time state that matters for round 2 (not round 1) is `C:/temp/v67-run/store`, `C:/temp/v70-render/` (both present), the uncommitted scratch outputs `C:/temp/v71-p83/` (needed to measure the 11 E-line reasons; copy their first-E-line figures into a committed record before any cleanup), and `.pytest-temp` (DANGLING 0 now; `tests/test_v67_consumption_record.py` was fixed by 85-01/AUD71-5).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Recommending Fix for CR85G-IN-01/02/03/06 and Accept for the other eight is the better balance | The 12 items | Pure recommendation; the developer rules. If the developer prefers Accept-all there is no fix plan (D86-02) |
| A2 | Sequencing 86-04 after 86-02 is acceptable (vs. the brief's four-things-in-one-round) | R84-16 id-set decision | If the orchestrator runs all plans before the sitting, use the fallback (two literal tuples, ruling-driven) |
| A3 | A `CHECK <path>::<plant>` evidence grammar satisfies CDEND-03's "FIXED with its test or check" | ENDCHK spec | If the developer wants only pytest nodes as FIXED evidence, 18 rows cannot be FIXED; needs a ruling |
| A4 | The 18 § B ids take the `CR84-` prefix | Frozen id sets | Naming only; any unique prefix works if used consistently in the packet, checker and table |
| A5 | The `test_the_record_names_the_measured_commits_and_is_absent_from_them` red at FROZEN_R has a cause independent of the empty estimates file | Pass-2 form | Round 2 must establish the cause before it freezes the pass-2 prereg |
| A6 | Pass-1 and pass-2 first-E-line stability seen on two v7.1 runs will hold on the v7.2 run | E-line reasons | A reason that differs on the v7.2 run is an unregistered red (STOP), which is the intended behaviour |

## Open Questions

1. **FIXED evidence for checker-plant rows** (see ENDCHK spec). Recommendation: the `CHECK` grammar with a read-only `--self-test` re-run. Needs the planner's confirmation, and the developer's if narrowed.
2. **R84-16 placement** is the developer's call at the sitting. Recommendation: 86-04 after 86-02.
3. **Pass-2-only reds at FROZEN_R** (empty estimates; `measured: false`). What we know: v7.1 pass 2 produced two. What's unclear: the second red's cause. Recommendation: round 2 research before the freeze; round 1's form carries per-pass expected reds.
4. **Where the 18 § B and 12 § C ids' fixing commits and named tests are read from at ENDCHK `--check` time.** The table (round 2) carries them per row; the checker verifies commits resolve, tests have one def at HEAD and PASS in the node record, or CHECK evidence re-runs. It does not need a second source.
5. **E-line comparison strictness** (exception class only vs full-line sha). Recommendation: register both; fail on a class change, warn nothing on prefix-equal text.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | every checker | yes | 3.12.10 | none (never bare `python`) |
| git | pinning, freeze, ancestry | yes | not recorded | none |
| ruff | read-only format check of edited files | yes | 0.16.3 | skip lint of `.py.txt` (not a ruff target) |
| `C:/temp/v67-run/store`, `C:/temp/v70-render/` | round 2 store legs (D79-03) | yes | n/a | none: absence is a STOP |
| `C:/temp/v71-p83/pass-1`, `pass-2` outputs | measuring the 11 reasons | yes (uncommitted scratch) | n/a | re-derive from the v7.2 pass-1 run (then they are not pre-registered) |
| Context7 / external docs | not needed | n/a | n/a | n/a |

**Missing dependencies with no fallback:** none for round 1.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is included.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | none for round 1 deliverables: each checker's own `--self-test`; pytest only for `tests/test_planning_record_frontmatter.py` |
| Config file | `pyproject.toml` (owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -B <checker> --self-test` |
| Full suite command | none in round 1 (Q5: the one governed suite is round 2) |

### Phase Requirements to Test Map
| Req ID | Behavior | Test Type | Automated Command | Exists? |
|--------|----------|-----------|-------------------|---------|
| CDEND-03 (sitting, D86-01) | packet well-formed, 13 entries, banned words clean | checker | `./.venv/Scripts/python.exe -B .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt --check-packet .planning/phases/86-end-suite-disposition-closure/86-SITTING-PACKET.md` ends `PROBLEMS 0` | Wave 0 (86-01) |
| (same) | 4 call payloads | checker | `... --questions <packet>` ends `QUESTIONS 13`, 4 `CALL` lines | Wave 0 |
| (same) | rehearsal over answered forms | checker | `... --self-test` ends `SELF-TEST n/n` with named cases: unruled, all-Accept, all-Fix, mixed, partial, free-text+follow-up | Wave 0 |
| (same) | packet and check committed alone before any question | git | `git show --name-status --format= <C86-K>` prints exactly 2 lines | 86-01 |
| (same) | sitting record well-formed over the committed bytes | checker | `... --check-record <record> --packet <packet> --rev <commit>` ends `PROBLEMS 0`; `--tally` ends `TALLY FIX f ACCEPT a`, f+a=12 | 86-02 |
| (same) | sections, selections, relay lines equal | shell | `grep -c '^## R86-'`, `grep -c '^\*\*Selection (verbatim):\*\* "'`, `grep -cx '\*\*Relay path:\*\* ...'` equal and >= 13 | 86-02 |
| (same) | every answer was the developer's | human | blocking `checkpoint:human-verify`; no machine check can prove it | n/a: human |
| CDEND-01 | CHECK83 byte-identical | git/sha | `git diff --quiet 7a31b0fd21 HEAD -- .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt; echo $?` prints 0; sha256 `298380e2...78ab59` | exists |
| CDEND-01 | one plant per CR83 finding plus pass-2 form | checker | `./.venv/Scripts/python.exe -B .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt --self-test` ends `SELF-TEST n/n`; plants named in the catalogue above | Wave 0 (86-03) |
| CDEND-01 | RED before the fix | scratch harness | `... C:/temp/v72-p86/86-03-red.py` prints `PLANT <name> OLD - NEW <sub> WANT <sub>` per plant and `RED-SIDE n/n` (OLD = bytes of `git show 7a31b0fd21:...`; no `ERROR`/ImportError line) | Wave 0 |
| CDEND-01 | pins judged at the frozen commit | checker | self-test plant `source pins are judged at the frozen commit` | Wave 0 |
| CDEND-03 | ENDCHK byte-identical | git/sha | `git diff --quiet 7a31b0fd21 HEAD -- .planning/v7.1-END-DISPOSITION-CHECK.py.txt; echo $?` prints 0; sha256 `a2c78e20...450f2` | exists |
| CDEND-03 | the five findings plus missing/extra/duplicate id | checker | `./.venv/Scripts/python.exe -B .planning/v7.2-END-DISPOSITION-CHECK.py.txt --self-test` ends `SELF-TEST n/n` | Wave 0 (86-04) |
| CDEND-03 | frozen id sets have the stated sizes | checker | a `--print-ids` mode (or a self-test case) printing `A 32 B 18 C 12 EXTRA 6|7`; plus a scratch cross-check script re-deriving the lists from RESEARCH v7.2 § 3-5, REQUIREMENTS CDFIX-04 and R85-C1 and comparing (the checker itself never reads them) | Wave 0 |
| CDEND-03 | `EXTRA_IDS` agree with the committed placement ruling | checker | self-test case `EXTRA_IDS agree with the committed sitting record` | Wave 0 |
| CDEND-03 | latest pass per node | checker | self-test plants: PASSED in pass 1 and FAILED in pass 2 is not passed; FAILED then PASSED is passed; SKIPPED in pass 2 is not passed; output states the pass used | Wave 0 |
| all | summaries judged at HEAD | pytest | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` (about 12.5 s [CITED: 85-VALIDATION.md]); run it after the phase-86 SUMMARY commits | exists |

### Sampling Rate
- **Per task commit:** the touched checker's `--self-test`; the two `git diff --quiet 7a31b0fd21 HEAD` commands; `git status --porcelain | wc -l` equals 266 (N0).
- **Per wave merge:** all of the above plus `tests/test_planning_record_frontmatter.py`.
- **Phase gate (round 1):** each checker `--self-test` full; both byte-identity commands exit 0; SIT86 over the committed record `PROBLEMS 0`.

### Wave 0 Gaps
- [ ] `86-SITTING-CHECK.py.txt` and `86-SITTING-PACKET.md` (86-01)
- [ ] `86-PREREG-CHECK.py.txt` and the scratch RED harness (86-03)
- [ ] `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` and its scratch RED harness (86-04)
- Framework install: none.

## Security Domain

`security_enforcement` is absent from `.planning/config.json`, so this section is included. The phase has no network, credential or product surface; the relevant category is integrity of governance records.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | n/a |
| V3 Session Management | no | n/a |
| V4 Access Control | partly (who may rule) | only the developer's `AskUserQuestion` selection records a ruling; SIT86 `--check-record` judges the form (selection verbatim, relay line, offered label) |
| V5 Input Validation | yes | every path, id and heading read by a checker is bound to committed bytes or a frozen literal; plants prove each refusal |
| V6 Cryptography | yes (integrity only) | sha256 pins of executed code (`_load_pinned`), no hand-rolled primitive; `hashlib` |
| V10 Malicious Code | yes | `exec` only of bytes whose sha256 equals a pin (CLASS72, any sitting-check loader) |

### Known Threat Patterns

| Pattern | STRIDE | Standard Mitigation (named enforcing check) |
|---------|--------|---------------------------------------------|
| Agent-authored ruling admitted as a developer ruling | Spoofing/Tampering | CHECK83 successor plants `classify: rulings from an unpinned path`, `classify: uncommitted rulings`; ENDCHK successor binds ruling heading subject to the row id (existing `END.ruling_subject`); the sitting itself is a blocking human checkpoint |
| Ruling extended past its question | Tampering | SIT86 `S.question` (Question-as-asked equals the packet) and one-selection-per-section rules; packet states R84-16 is not reopened |
| Executed code differs from hashed code (TOCTOU) | Tampering | ENDCHK-successor self-test `pinned loader executes the hashed bytes` |
| Self-declared baseline commit or empty fix list hides earlier edits | Tampering | CHECK83-successor plants `rerun: self-declared frozen1`, `rerun: empty fix_commits` |
| Path traversal in a counted-output name | Tampering | CHECK83-successor plant `effective: path in name` |
| Stale pin read as a pass | Repudiation | plant `source pins are judged at the frozen commit` |
| Wrong interpreter shadows `hayes_verify` (T-1-28) | Tampering | every checker's `interpreter guard` self-test case (CHECK83 has `interpreter guard, all six modes`); keep in each new mode |
| Disturbing the protected worktree (T-1-11) | Tampering | `git status --porcelain | wc -l` equals 266 after every task; no git undo verbs |

Credential sweep: the repository's sweep tests refuse credential-shaped text in committed files; keep the packet and records free of tokens, and never use a non-ignored `--basetemp` [CITED: memory in-repo-basetemp-trips-credential-sweep].

## Sources

### Primary (HIGH confidence): read or run in this session
- `.planning/phases/86-end-suite-disposition-closure/86-CONTEXT.md`; `.planning/REQUIREMENTS.md` (CDEND-01..03, Done rule, Out of Scope, Traceability); `.planning/ROADMAP.md` § Phase 86; `CLAUDE.md`
- `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt` (CHECK83; read lines 1-1156 in parts, ran `--self-test`, `--check-record`, `--check-record --at aa49d2aa72`)
- `.planning/v7.1-END-DISPOSITION-CHECK.py.txt` (ENDCHK; read 1-560, ran `--self-test`, `--check`)
- `83-REVIEW.md`, `83-REVIEW-2.md` (the CR83 and CR83G finding text), `83-RUN-RECORD.md`, `83-02-PLAN.md`, `83-07-PLAN.md` Task 3, plan titles of 83-01..83-11, `83-SITTING-PACKET.md` (head), `83-SITTING-CHECK.py.txt` (head, defs)
- `84-SITTING-CHECK.py.txt` (head, defs, `--self-test`), `84-SITTING-PACKET.md`, `84-SITTING-RULINGS.md` (R84-01..16)
- `85-REVIEW.md`, `85-REVIEW-GAPS.md`, `85-VERIFICATION.md`, `85-EXECUTION-RULINGS.md` (R85-E1..E3, R85-C1), `85-VALIDATION.md` (head), `85-0[1-9]-SUMMARY.md` and `85-10-SUMMARY.md` (frontmatter lines)
- `.planning/research/v7.2/RESEARCH.md` in full (§ 2 traps, § 3-5, § 4.1, § 7, § 8)
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (§ Assignment, § Re-sharding rule, § Stated limits)
- `scripts/suite_precheck.py`, `scripts/suite_dangling_walk.py`, `tests/suite_shards.json`, `tests/suite_estimates.json` (70 entries), `tests/test_suite_shard_six_tools.py`, `tests/test_suite_shard_six_measurement.py`, `.planning/v6.6-RULED-REDS.json`
- `C:/temp/v71-p83/pass-1` and `pass-2` shard outputs (scratch) via the `eline_probe.py` and header-regex probes in the session scratchpad
- Memory notes listed in the brief (read: rehearse-gate-tests-over-a-ruled-record, classifier-denies-on-disk-disarm-legs, gate-plan-traps-seen-in-phase-38, planning-py-file-breaks-lint-gate, git-show-text-true-decodes-cp1252, byte-pin-tests-catch-ruled-test-edits, executors-substitute-import-error-for-red, plan-tasks-hardcode-research-line-numbers, governance-test-hardening-needs-review-rounds, phase-close-activates-validation-and-instant-rules, relayed-checkpoint-rulings-trip-poisoning-flag, ruling-covers-only-what-its-question-named)

### Secondary (MEDIUM confidence)
- The agent recommendations (Accept/Fix per item, plan order, CHECK grammar). They rest on the measurements above but are proposals.

### Tertiary (LOW confidence)
- None. No web search or external documentation was used; the domain is repository-internal.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, stdlib and the existing checkers, versions read from the venv.
- Architecture: MEDIUM-HIGH, the pattern is established in Phases 83 and 84; the pass-2 form and the CHECK evidence grammar are new designs.
- Pitfalls: HIGH, each is either measured here or cited from a committed record or memory note.

**Research date:** 2026-12-13
**Valid until:** HEAD moves. The measured figures (porcelain 266, blob hashes, `PROBLEMS 7`) are tied to `53fbd8bfab`; re-run the baseline commands in the plan's first task.
