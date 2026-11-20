# Phase 58: Re-verification of Phases 52, 53 & 55 to -R2 Files - Research

**Researched:** 2026-11-19
**Domain:** records-only re-verification (goal-backward -R2 files), committed record checks, one background pytest re-run
**Confidence:** HIGH (every figure below was measured in this session from git and the committed check scripts; no pytest was run)
**Measured at:** HEAD `0437c43bb9f4d1ad87d49327326c44691a34f005` (the Phase 58 context commit); porcelain count 268; `git diff | sha256sum` = `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`; venv-python process count 0 before and after the probes.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

(Copied verbatim from `58-CONTEXT.md` `<decisions>`; the item fork was ruled at the milestone start, Q9.)

The item fork was ruled at the milestone start (Q9 "Re-verify to new files (Recommended)",
`.planning/v6.3-MILESTONE-START-RULINGS.md`). Under Q7 this discussion asked only the two sub-forks the orchestrator
found. They were asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-19, in one call,
and the selections are recorded verbatim in `58-DISCUSSION-LOG.md`.

**The 52 item-2 re-run and the dirty worktree**
- **D58-01:** "Run as-is, disclose (Recommended)".
  - As Phase 57-03: the two test files run at HEAD in the current tree. The run is in the background and unpiped,
    with `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock`, never a basetemp option, and never
    two pytest processes at once.
  - The `git diff --name-only` list and the sha256 of `git diff` at run time are recorded with the result. The 52 -R2
    file states plainly that the result may depend on the developer's uncommitted bytes: `CLAUDE.md` and
    `tests/demo3_run_request_draft.py`, which `test_v61_closing_packet.py` names.
  - A failure is reported to the developer as a finding, never repaired and never re-run silently.
  - Nothing is stashed, reset, checked out or staged from the developer's changes.

**-R2 status**
- **D58-02:** "passed, rulings cited (Recommended)".
  - An -R2 reads `status: passed` only when every original human item is closed by a named, committed developer ruling
    (quoted with its commit) or by a measured green re-run.
  - Any item without one keeps the file `human_needed`. Any other red check makes it a finding for the developer.
  - The agent rules on nothing; it only cites. A ruling covers only what its question named. Check each human item
    against the ruling's verbatim question before citing it.

**Already ruled, carried here (not re-asked)**
- Q6 "Records-only v6.3 (Recommended)". Each plan has a `## Permitted paths (v6.3 dispatch rule)` section citing
  `.planning/v6.3-DISPATCH-RULE.md`, which `56-DISPATCH-CHECK.py.txt` D4 checks. It reads every `5[6-8]-*` PLAN.
- Q7 "Item forks now, sub-forks later (Recommended)".
- Q9 "Re-verify to new files (Recommended)". The re-verification runs last, after C5 (Phase 56) and C8 (Phase 57).
- Q12: v6.3 records live outside `phases/52-*`..`55-*`.
- The Phase 57 rulings stand and are cited, not re-asked:
  - the residual checkpoint, 16 of 16 "Accept as ruled residual" (`57-CHECKPOINT-NYQ.md`, 8bcdc1a6bc);
  - R57E-01 and R57E-02.
- The SC3 gate of Phase 57 is `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed`, because the default mode exits 0
  on a NOT PERFORMED record. Any Phase 58 citation of that checkpoint uses the flag.

### Claude's Discretion
- File names and layout. For example: `58-52-VERIFICATION-R2.md`, `58-53-VERIFICATION-R2.md` and
  `58-55-VERIFICATION-R2.md`, a run transcript for the 52 item-2 re-run, and a committed check over the three -R2 files
  (the originals unchanged, the named commits, the ruled-red citations).
- Who writes the -R2 files. For example, one read-only gsd-verifier per phase, committed by the orchestrator. The
  orchestrator then diff-checks that no disclosure of the original was dropped.
- The plan split.

### Deferred Ideas (OUT OF SCOPE)
- The EMS 2.0.3 re-pin (`1544dc19ba235d732c832d1651895550ed5a265d`; the demo1a/1b packets and
  `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` still pin `62a8955`). It is outside v6.3 and needs the
  developer's three verify steps and a scoping ruling.

(Phase boundary, also from CONTEXT: no edit under `src/`, `schemas/`, `tests/`, `scripts/`, `pyproject.toml`, `.gitignore`, `CLAUDE.md`; no edit under `.planning/phases/52-*`..`55-*` or to Phase 57's records; no governed suite, run or gate packet.)
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LVER-01 | Phases 52, 53, 55 re-verified to new -R2 files outside `phases/52-*`..`55-*`; originals byte-unchanged; 52 item 2 settled by re-running the two v6.1 test files at HEAD; each already-ruled HEAD-red check named with its ruling [Q9, Q12] | Sections 1-8 below: item inventory (5 items), ruling map, disclosure token sets, measured HEAD-red table, last-commit definition, re-run spec, plan split, check design |
</phase_requirements>

## Summary

Phase 58 is a records-only phase with exactly one executable step: the background re-run of the two v6.1 closing test files (52 item 2). Everything else is three goal-backward -R2 Markdown files, one committed record check over them, and a phase-end gate. The originals carry **5 human items in total (52: 2, 53: 2, 55: 1)**. Four of the five have a committed developer ruling whose question names the item. The fifth (52 item 2) has no ruling and is closed only by the measured re-run (D58-02, "or by a measured green re-run"). No item is left without a settling route, so all three -R2 files can read `status: passed` provided the re-run is green and no other red check appears. I found no check red at HEAD other than the three ruled ones, with one documentation exception (section 3.1): `57-NYQUIST-CHECK.py.txt` prints `PROBLEMS 1` when given the short base sha shown in 57-VALIDATION.md and 57-VERIFICATION.md, and `PROBLEMS 0` with the full sha. That is a finding for the developer, not a check regression.

Two wording nuances are real and must be stated plainly in the -R2 files rather than papered over (sections 1.2 and 1.4): (a) the W52_01 gate question says "one problem" while HEAD now prints two (the second, the ROADMAP line count, appeared as later phases added lines; R52-03's "judged at 8eddc654d6" and the v6.3 Q9 question text "52-RECORDS 2 by R52-03" are the only developer-side coverage of it); (b) `55-POSTREC-RULING.md` records the coverage ruling's question as the orchestrator's paraphrase, not as verbatim question text. A third finding bears on D58-01: the two v6.1 test files import `v6_closing_gate` which imports `demo3_run_request_gate` which imports `demo3_run_request_draft`, so the dirty `tests/demo3_run_request_draft.py` IS on the import path of the re-run (section 5).

**Primary recommendation:** six plans in four waves: (1) a committed `58-R2-CHECK.py.txt` with mutation-proven legs, (2) the orchestrator's 52 item-2 re-run and transcript, (3) three -R2 files, one plan each, written from read-only verifier output by the orchestrator after a disclosure-token diff, (4) a phase-end gate; every plan carries `## Permitted paths (v6.3 dispatch rule)`.

## Project Constraints (from CLAUDE.md)

- Threat model rule: every `mitigate` row names the executable check (test function, schema constraint, or a command with its assertion) that exists or is created in a task of the same plan; otherwise disposition `accept` with rationale. A human checkpoint is valid but never agent-satisfiable, never auto-approvable, and a partial ruling closes only what it names.
- Interpreter: only `./.venv/Scripts/python.exe` (T-1-28; bare `python` is denied by the guard hook).
- Protected worktree (T-1-11): never `git clean`, `reset`, `stash`, `checkout --`; no repo-wide ruff, no `ruff --fix`. Lint only edited files (this phase edits none that ruff sees: checks are `.py.txt`).
- Scope: no live run, evidence acquisition, persistence, push, merge, dispatch. The DEMO-1B amendment is v4.1 only and exhausted. Every criterion must be checkable by fixture test, inspection or written record.
- Guard facts from memory that bite here: the guard denies the literal basetemp option anywhere in command text (grep with `--base[t]emp`), `git merge-base` (ancestry: `git rev-list HEAD | grep -cx <40-hex>`), concurrent pytest, and tracking helpers (tracking is written by hand).
- v6.3 rule: `.planning/v6.3-DISPATCH-RULE.md` (exactly one `## Permitted paths (v6.3 dispatch rule)` heading; four `- <dir>/: none` lines; one `- .planning/ (only these): ` line of backticked paths equal to the plan's `files_modified`; the stop sentence).

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| -R2 goal-backward files | `.planning/phases/58-*` records | read-only gsd-verifier text, written by the orchestrator | Q12: records live outside 52-55; verifiers return text, orchestrator commits |
| Ruling citation proof | committed check `58-R2-CHECK.py.txt` over `git show <commit>:<path>` bytes | orchestrator's disclosure diff | A ruling is checked against its verbatim question by code, not by a verifier (verifier probes values, not missing fields) |
| 52 item-2 evidence | orchestrator main session, one background pytest | transcript file in phase dir | Only run in the phase; long (3-9 min) so background and unpiped |
| Originals unchanged / no code | `git diff --quiet d37e54d481 HEAD -- ...` | check legs R1, R8 | SC1 and SC4 are pure git assertions |

## Standard Stack

No package is installed and none is recommended. Everything is stdlib Python run as `./.venv/Scripts/python.exe -B <file>.py.txt`, plus git and the existing venv pytest for the single re-run.

### Core
| Tool | Version | Purpose | Why Standard |
|------|---------|---------|--------------|
| `./.venv/Scripts/python.exe` | 3.12 (venv) | runs committed `.py.txt` checks and the one pytest | CLAUDE.md T-1-28 |
| pytest + `-p tests.aa4_suite_netblock` | repo pin (`.planning/config.json` test_command) | the 52 item-2 re-run | D58-01 verbatim command |
| committed `*.py.txt` record checks | n/a | enforcement for threat rows | the Phase 52-57 convention (self-test mutants, `PROBLEMS n` last line) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| committed check over the -R2 files | verifier prose only | prose is exactly the "assertion with no gate" CLAUDE.md forbids |
| a new test under `tests/` | none | forbidden by Q6 (records only) |

**Package Legitimacy Audit:** none. No external package is installed or recommended; slopcheck not applicable. **Packages removed / flagged:** none.

## Architecture Patterns

### Data flow

```
 originals 52/53/55-VERIFICATION.md (byte-pinned at d37e54d481)
        |  parse human items (frontmatter list + "Human Verification Required" body)
        v
 ruling files (55-CHECKPOINT-CLOSING-GATE.md @1ec1ad6674, 53-EMS-RECORD.md, 55-POSTREC-RULING.md,
               v6.2-CLOSE-RULINGS.md C4/C7, v6.3 start rulings Q9) --git show <commit>:<path>--> byte-exact quotes
        |
 orchestrator, main session ---- one background pytest (79 nodes) ----> 58-52-ITEM2-RUN.txt (6 header lines + PASSED lines + "# final:")
        |
 3 read-only gsd-verifiers (goal-backward from ROADMAP SCs at the named commits) --text--> orchestrator
        |  disclosure-token diff vs `git show HEAD:<original>`; ruling-quote check
        v
 58-52/53/55-VERIFICATION-R2.md  --> 58-R2-CHECK.py.txt (strict) --> phase-end gate --> hand tracking
```

### Recommended file layout (all under `.planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/`)
```
58-R2-CHECK.py.txt                 committed check, --self-test mutants, --pending-ok mode
58-52-ITEM2-RUN.txt                transcript of the two-file re-run
58-52-VERIFICATION-R2.md  58-53-VERIFICATION-R2.md  58-55-VERIFICATION-R2.md
58-0N-PLAN.md / 58-0N-SUMMARY.md   6 plans
58-VALIDATION.md  58-VERIFICATION.md
```
Naming matches CONTEXT's discretion examples. Do not name them `5?-VERIFICATION.md` inside `52-*`..`55-*` dirs (Q12).

### -R2 file skeleton (what the planner tells each verifier to produce)
Frontmatter: `phase`, `verified`, `head_at_verification`, `re_verification: true`, `previous_verification` (path + original sha256 from the table in 2.1), `status`, `score`, `p56_last_commit`, `p57_last_commit` (40-hex), `human_items_closed:` (not `human_verification:`, so tooling that reads that key as "pending" is not misled when status is `passed`). Body: observable truths re-derived from the phase's own ROADMAP success criteria (goal-backward, fresh evidence at the named commit), a "Human items of the original" table (one row per item: original text quoted, ruling file:line, commit, verbatim question, verbatim selection, the question-names-it note), a "Ruled HEAD-red checks" table (command, measured last line, ruling), a "Disclosures carried from the original" section, a "What Phases 56 and 57 changed for this phase" section, and findings for the developer (own heading, ruled by nobody).

### Anti-patterns
- A verifier rewriting disclosures in its own words (drops them). Carry each original disclosure id/hash verbatim.
- A verifier citing a ruling from memory. The quote must be a byte substring of `git show <commit>:<path>` (check leg R4).
- Pinning HEAD-relative figures (the 52 line count `2746` grows with every ROADMAP edit). Pin the `PROBLEMS n` count and the ruling id only.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Counting human items | an ad-hoc grep per phase | the one parser in section 1.1, inside `58-R2-CHECK.py.txt` | gives a pre-registered 2/2/1 that a mutant can break |
| Ruling verification | prose "the developer ruled X" | substring check against `git show <commit>:<path>` | the question-names-it test is mechanical |
| Disclosure preservation | reviewer eyeballing | token-count diff (2.3) as a check leg | memory: "Re-verification drops prior disclosures" |
| pytest exit code | `| tail`, `$?` of a pipe | background command writing `$?` of the unpiped pytest to a file | memory: piped exit code is tail's |
| Tracking | gsd-sdk tracking helpers | hand edit (raw-byte Python for ROADMAP, which is CRLF with 2 bare CRs) | memory: helpers corrupt line endings and derive false progress |

## 1. Human-item inventory (pre-registered from the bytes)

### 1.1 How it was parsed (and the pre-registered count)
`./.venv/Scripts/python.exe -I` over the raw bytes of each original (UTF-8, no CR in any of the three): count of lines matching `^  - test:` inside the YAML frontmatter (the part between the first two `---`), and, after `## Human Verification Required` up to the next `\n## `, count of `^### \d+\.` (52, 55) or `^\d+\. \*\*` (53, which uses a numbered list). Result:

| Original | bytes | sha256 (first 16) | frontmatter items | body items | Distinct items |
|----------|-------|-------------------|-------------------|------------|----------------|
| `52-VERIFICATION.md` | 15966 | 6c86461e3f5e64a0 | 2 | 2 | **2** |
| `53-VERIFICATION.md` | 18116 | f0fa14f4766c8234 | 2 | 2 | **2** |
| `55-VERIFICATION.md` | 16834 | ad7704a54289deb7 | 1 | 1 | **1** |

Frontmatter and body agree item for item (same subjects). Total **5**. Last commits of the originals: 52 `c624aff23a`, 53 `46bb864bd0`, 55 `4abea0e122`. `git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md` exits **0** now; `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits **0** now (committed trees only; the dirty worktree is invisible to it).

### 1.2 Item-to-ruling map
All rulings below were asked through the orchestrator's own `AskUserQuestion` in the main session (each file states this in a provenance line). The Item column uses the original's numbering.

| # | Original human item | Settling ruling | Verbatim question (key part) | Verbatim selection | Where / commit | Names the item? |
|---|---|---|---|---|---|---|
| 52-1 | W52-01: how is the HEAD-red 52-RECORDS-CHECK read | gate item **W52_01** (and pick **R52_03**) | W52_01: "W52-01: the Phase 52 records check reports one problem at HEAD, in its whole-file ROADMAP leg. Ids: W52-01. ... Which outcome is recorded for exactly these ids? An answer covers only the ids this question names." R52_03: "Planning pick R52-03: W52-01 judged at commit 8eddc654d6, with nothing changed. Id: R52-03. ... Is this pick ratified or reopened?" | W52_01 `"Accept the outcome as recorded"`; R52_03 `"Ratify"` | `55-CHECKPOINT-CLOSING-GATE.md:81-95` and `:97-111`, committed alone at `1ec1ad6674`; the packet section quotes the item verbatim (`55-REVIEW-PACKET.md:448-457`, quote W52_01-Q1 is 52-VERIFICATION.md line 149) | YES. Both ids are the item's id; item-1 text is quoted in the packet. **Nuance (N1):** the question says "one problem"; HEAD prints 2 (see 1.4) |
| 52-2 | re-run `test_v61_closing_packet.py` + `test_v61_closing_gate.py` at HEAD | **none**. Q9's and v6.2 C7's question texts both say it was never ruled | C7 (`v6.2-CLOSE-RULINGS.md:136-151`, `d1d56936fe`) selected "Close, carry it" (carry, not settle); Q9 selected "Re-verify to new files (Recommended)" whose option text says "with 52's item-2 tests actually re-run" | n/a | closed only by the measured re-run in this phase (D58-02) | n/a. Depends on the run result |
| 53-1 | SC4 EMS records unequal (Record 1 vs 2) | (a) "Disclose and continue" and (b) gate item **EMS53** | (a) "Phase 53 EMS records differ. Record 1 ... c04763d9... Record 2 ... 7ffec8e1... The commit line differs ... How should 53-EMS-RECORD.md treat this?" (b) "The Phase 53 EMS records 1, 2 and 3 differ in their commit line; the three rulings recorded on them. Ids: EMS53-RECORDS ..." | (a) `"Disclose and continue"` (b) `"Accept the outcome as recorded"` | (a) `53-EMS-RECORD.md:59-73`, `37d86385cf` (b) `55-CHECKPOINT-CLOSING-GATE.md:225-239`, `1ec1ad6674`; packet quotes item 1 and 2 verbatim as EMS53-Q2 (`53-VERIFICATION.md` line 117) | YES for both; (b) is the gate question the original's own text says to carry to ("Carry to the Phase 55 gate") |
| 53-2 | shard-3 run 3 not bracketed by an EMS record | (a) "Take Record 3 now (Recommended)", (b) "Disclose, close Phase 53", (c) gate item **EMS53** | (b) "EMS Record 3 (just now): 6f4ba80a... Record 2 (just before shard-3 runs 2 and 3): 7ffec8e1... The commit line differs ... Records can't show whether it moved during run 3 (20:34-21:07) or after. How should Phase 53 treat this?" | (a) `"Take Record 3 now (Recommended)"` (b) `"Disclose, close Phase 53"` (c) `"Accept the outcome as recorded"` | (a) `53-EMS-RECORD.md:75-91`, `1291dac3fd` (b) `:118-130`, `230762169d`, Record 3 itself `f7c4656bfb` (c) as above | YES: (b)'s question names run 3 directly. NB the original text ("no EMS record brackets run 3") is superseded by Record 3, but the original must stay and be disclosed as superseded |
| 55-1 | post-REC failure disclosed "at the gate" and the direct repair `7475a20f81` with no gap PLAN | "Covered; close Phase 55" (and the earlier "Disclose, repair after gate (Recommended)") | `55-POSTREC-RULING.md:48-58`: asked "after 55-VERIFICATION.md (4abea0e122) reported human_needed on this item ... the failure was told to the developer before gate call 1 but was not one of the 40 gate items and is not in the packet, and that the repair 7475a20f81 was committed directly with no gap PLAN file". Options: `Covered; close Phase 55` / `Write the gap plan record` / `Not covered; hold` | `Covered; close Phase 55` -- "Record that the earlier selection covers both the pre-gate disclosure and the direct repair commit, then close Phase 55 with the HEAD chain problem disclosed." | `55-POSTREC-RULING.md:48-58`, `054ed51448` (earlier ruling `:27-37`, `37e67f7b5f`) | YES by the file's own description and the selection text. **Nuance (N2):** the question is recorded as a description ("The question stated that ..."), not as verbatim question text; the options and selection are verbatim |

Cross-check: the v6.2 audit (`v6.2-MILESTONE-AUDIT.md:152-166`) reaches the same map independently. It is an agent document ("rules on nothing"); the rulings above were re-read from their committed files, not taken from it.

### 1.3 Items no ruling clearly settles
- **None lacks a route.** 52-2 has no ruling by design and is closed by the measured re-run; if that run is red or inconclusive, 52 stays `human_needed` and it is a developer finding (D58-01, D58-02).
- Two items are settled with nuances the -R2 text must state, not hide: **N1** (52-1: "one problem" vs 2 at HEAD) and **N2** (55-1: paraphrased question). The orchestrator may reasonably put N1 and N2 to the developer if it wants them closed beyond doubt; I have not ruled that either is insufficient. Both are covered by developer-visible text elsewhere (N1: the v6.3 Q9 question text names "52-RECORDS 2 by R52-03" and Q9 was answered; N2: the selection text itself names both the disclosure and the direct repair).

### 1.4 N1 detail
At the W52_01 question 52-RECORDS-CHECK printed `PROBLEMS 1` (K4 whole-file bytes). Now it prints `PROBLEMS 2`: the added one is `K4: ROADMAP line count 2746 at HEAD, 2596 at base` (the count grows with every ROADMAP edit: 2621 at the v6.2 audit, 2736 at Phase 56, 2746 now). R52-03's basis is that the check is "judged at 8eddc654d6". The v6.2 audit line 162 says "This audit reads that as covering the check's HEAD output, and it rules on nothing". Do not pin `2746` anywhere.

## 2. Disclosure inventory

### 2.1 What must survive into each -R2
The -R2 keeps every disclosure and carried item of its original (the orchestrator diffs against `git show HEAD:<original>`; the original's blob does not change in this phase).

**52 (`## Disclosures (carried, not gaps)` plus table notes):** R52-01 (agent pick; mapping readings: no Phase 49 id to 49-06, HTST-02 to 50-15, HTST-04 to 51-01, HSEAL-01/07 to 48-03, HSEAL-03 to 48-04); R52-02 (13 drifted citations, `DRIFT 13`, none edited); V50R3-01 (`50-SC5-RECONFIRM-CHECK.py.txt` PROBLEMS 321 at HEAD, carried by D52-03); the dispatch rule's "agent reading" section; the uncommitted `CLAUDE.md` working-tree note ("Working tree, not Phase 52"); W52-01 (REQUIREMENTS.md:100 "PROBLEMS 0, SELF-TEST 4/4" true only at `aa945a34b4`); the not-reproduced test claim (79 passed, "4 foreign Python processes"); the KREC-01 closed-by-record note (Q23).

**53 (`### Disclosures checked` plus anti-patterns):** three shard-3 runs and their two rulings (`1281e57c58`, `154bbb3fb7`), run 1's 30 s standby, run 2 invalidated; hand-completed hash `4c88c05d41`; swapped #10/#11 labels `0db7ee4b37`; the 53-XF-RECORD correction sentence; the evidence limits (#2, #3, #7, #12, #13, #8/#9 not re-run in governed shards); R53-01 NOT WIRED RULED (hazard sites); R53-03 widening (SC3: two comment lines, not one); SC4 equality not met ("Disclose and continue"); run 3 unbracketed; the timeout headroom (780 vs 560.42 s); cosmetic duplicate comment header; `53-VALIDATION.md` `status: draft` (still draft at HEAD, measured: `nyquist_compliant: true`, `wave_0_complete: false`); manifest shard-3 `collected` 1151 vs run 3's 1192 (HEAD manifest still reads 1151; `unsharded_collected` 7227 vs 8989 in Phase 55's measure record: a measured fact for the -R2 to state, not a red check, rules on nothing); `DRIFT 134`.

**55 (the 13 numbered `### Disclosures` and the commit-chain table):** shard-6 4121.48 s over the 3600 ceiling; shard-3 3487.39 s; EMS records differ (b8a5a9a5 to 4782e4ad, branch and 143 count equal); one skip in shard-6; `measured_on` 2026-11-18 vs run end 2026-11-19; the post-REC failure at `:1352`, the ruling, the repair `7475a20f81` and the permanent `PROBLEMS 1` of the gate check at HEAD; Git Bash start-up crash (`add_item`); 55-02 ITEM_TITLES; 55-03 `apply_answers` rehearsal flag; 55-04 stray `sed`; 55-06 verify-line defect; WR2-3 D55-07 miscount; SC1 wording (two comment lines 690 and 725, R53-03/R55-04). Inherent-limit note (the gate predicate cannot prove the AskUserQuestion happened) and "I did not re-run the six-shard suite".

### 2.2 What Phases 56 and 57 add for each -R2 (must be addressed, not just kept)
- **52 -R2:** W52-01/R52-03 (HEAD now `PROBLEMS 2`, N1); LREC-01's two corrected ROADMAP lines (`:302` "Q1-Q23", `:2476` "8 plans / 8 waves", commit `61132a540a`, raw-byte, line-neutral; 52-RECORDS-CHECK printed `PROBLEMS 2` before and after, `56-RECORD.md:57-79`); Phase 57's 52 N/A record (`57-PHASE52-NA-RECORD.md`, `57-NA-CHECK.py.txt --end HEAD` PROBLEMS 0). The Phase 48 plans line is still `ROADMAP.md:2191` (`L48 2191` printed).
- **53 -R2:** 53-XF HEAD-red (C4); Phase 57 mapped 53's VALIDATION rows and ruled **7** residuals (53:48, 50, 51, 52, 54, 55, 80) "Accept as ruled residual" in `57-CHECKPOINT-NYQ.md` (`8bcdc1a6bc`); Phase 57 edited no VALIDATION file, so `53-VALIDATION.md` still reads `status: draft`.
- **55 -R2:** the 56-02 SUMMARYs for 55-07/08/09 (LMETA-01, `b949c42de4`: requirements-completed `[]`, `[KGATE-02]`, `[KGATE-03, KROUTE-01]`); the post-REC repair `7475a20f81` to `tests/test_v62_closing_packet.py`; **9** residuals (55:66, 67, 68, 69, 70, 72, 93, 94, 95) ruled at `8bcdc1a6bc` (7 + 9 = 16 of 16, `--require-performed` gate: RULED 16 CARRIED 0 NOT_RULED 0 TYPED 0).

### 2.3 Proposed keyword / heading set for the orchestrator's diff
Rule: for each token, count in the -R2 must be >= 1; print every token whose -R2 count is below the original's count for the orchestrator to read (a rewrite may legitimately merge two mentions, so equality is not required but a drop to 0 is a stop). Counts are measured on the originals (`git show HEAD:<path>` = working bytes):

- **52:** `human_needed`(2) `W52-01`(10) `R52-01`(2) `R52-02`(1) `V50R3-01`(3) `8eddc654d6`(4) `aa945a34b4`(6) `3138046c41`(5) `DRIFT 13`(3) `agent pick`(3) `Agent reading`(1) `not reproduced`(2) `UNCERTAIN`(1) `foreign`(2) `Working tree, not Phase 52`(1) `uncommitted`(1) `PROBLEMS 321`(1) `T-52-05`(1) `KREC-01`(4) `Q23`(4) `79 passed`(2) `418bf1eaee`(7) `D52-03`(4)
- **53:** `Disclose and continue`(10) `R53-03`(6) `R53-01`(2) `R53-08`(3) `NOT WIRED`(1) `c04763d97e`(3) `7ffec8e19e`(3) `4c88c05d41`(1) `0db7ee4b37`(1) `37d86385cf`(2) `154bbb3fb7`(1) `1281e57c58`(1) `DRIFT 134`(1) `1151`(1) `1192`(1) `780`(4) `560.42`(1) `unbracketed`(2) `numbering-error`(1) `standby`(2) `go   no helper`(2) `Evidence limits`(1) `not re-run`(1) `D53-06`(2) `Tests only first`(2) `cosmetic`(1) `draft`(2)
- **55:** `7475a20f81`(7) `PROBLEMS 1`(2) `4121.48`(2) `3487.39`(1) `b8a5a9a5`(2) `4782e4ad`(2) `1 skipped`(1) `measured_on`(1) `add_item`(1) `ITEM_TITLES`(1) `rehearsal flag`(1) `WR2-3`(1) `R55-04`(2) `R55-07`(1) `D55-07`(1) `1352`(2) `Disclose, repair after gate`(3) `gap plan`(5) `1ec1ad6674`(3) `37e67f7b5f`(4) `658444f155`(1) `Inherent limit`(1) `I did not re-run`(1)
- **Headings to keep as sections** (counts of `^#{2,3} ` lines are 13/13/13): `Disclosures` (52: `## Disclosures (carried, not gaps)`; 53: `### Disclosures checked ...`; 55: `### Disclosures (carried, each already recorded ...)`), `Human Verification Required`, `Gaps Summary`, 55's `Commit chain`, `Gate-record audit`, `Post-REC repair audit`.

The check leg R5 should embed these lists and read the original from `git show d37e54d481:<path>` so the baseline cannot drift.

## 3. HEAD-red checks, measured now (no pytest)

All run from the repository root with `./.venv/Scripts/python.exe -B`, at HEAD `0437c43bb9`:

| Check (exact command) | Exit | Last line | Ruling that settles it | Matches expectation |
|---|---|---|---|---|
| `.../52-records-.../52-RECORDS-CHECK.py.txt --base 3c698a02d19c17778fa5a493c7e0d95c22a69932` (the `--base` is required; without it prints usage) | 1 | `PROBLEMS 2` (lines: `L48 2191`; `PROBLEM K4: ROADMAP line count 2746 at HEAD, 2596 at base`; `PROBLEM K4: ROADMAP.md bytes at HEAD differ from base`) | R52-03 `Ratify` (`1ec1ad6674`) + W52_01 `Accept the outcome as recorded`; v6.3 Q9 question text names "52-RECORDS 2 by R52-03" | yes (N1 applies) |
| `.../53-code-debt-.../53-XF-CHECK.py.txt --base 0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd --end HEAD` (`--base` and `--end` required; `--self-test` alone prints usage, exit 2) | 1 | `PROBLEMS 7` (1 scope extra of 7 paths, 1 changed `tests/suite_shards.json`, 1 tests added/removed differ, 4 hazard sites `:597 :702 :787 :896`) | **C4** "Judged at its phase end" (`v6.2-CLOSE-RULINGS.md:87-102`, `d1d56936fe`): recorded as judged at `91a02ba001` (PROBLEMS 0 there, reproduced now: `--end 91a02ba001`) | yes; the C4 question names exactly scope, suite_shards.json, test counts and four hazard-site lines |
| `.../55-closing-gate-.../55-GATE-CHECK.py.txt` (default `--end HEAD`) | 1 | `PROBLEMS 1`: `PROBLEM 7475a20f81: touches ['tests/test_v62_closing_packet.py'] after R`; `STATE PERFORMED CLOSED 80 OPEN_AFTER_RULING 0` | `Covered; close Phase 55` (`054ed51448`) "with the HEAD chain problem disclosed"; also `Disclose, repair after gate (Recommended)` (`37e67f7b5f`) | yes |

Judged-green companions (same session): `55-GATE-CHECK.py.txt --end 1ec1ad6674` STATE PERFORMED, CLOSED 80, PROBLEMS 0 (re-run now); `53-XF-CHECK.py.txt ... --end 91a02ba001` see the table end; `52-METADATA-CHECK.py.txt --base 3c698a02d1...` PROBLEMS 0; `52-R3-CHECK.py.txt` PROBLEMS 0; `55-EMS-CHECK.py.txt` PROBLEMS 0; `56-DISCLOSURE-CHECK.py.txt` PROBLEMS 0; `56-DISPATCH-CHECK.py.txt` PROBLEMS 0 (reads every `5[6-8]-*` PLAN; it will start reading Phase 58 plans the moment they exist); `57-NA-CHECK.py.txt --end HEAD` PROBLEMS 0. The slower ones are in section 3.1.

**Other red checks found:** none beyond the three ruled ones except the documentation-form red (short sha) in 3.1. Any line that is not green is a developer finding, not ruled by an agent.

### 3.1 Slow-check results
All run at HEAD `0437c43bb9` with `./.venv/Scripts/python.exe -B` (no pytest):

| Command | Exit | Last line |
|---|---|---|
| `57-NYQUIST-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD` (about 4-6 min; **use the full base sha**) | 0 | `ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16`, `PROBLEMS 0` |
| the same with the short base `--base d37e54d481` (the form printed in `57-VALIDATION.md:50` and `57-VERIFICATION.md:15`) | 1 | `PROBLEM M2 the map at <end> differs from render_map(base, EV)`, `PROBLEMS 1` (same result at HEAD, `7a02d909e9`, `ca315619ea`, `8a4444da39`) |
| `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d481 --end HEAD` | 0 | `RULED 16 CARRIED 0 NOT_RULED 0 TYPED 0`, `STATUS PERFORMED`, `PROBLEMS 0` |
| `53-XF-CHECK.py.txt --base 0b2b9d63... --end 91a02ba001` | 0 | `PROBLEMS 0` |
| `55-GATE-CHECK.py.txt --end 1ec1ad6674` | 0 | `STATE PERFORMED`, `CLOSED 80`, `OPEN_AFTER_RULING 0`, `PROBLEMS 0` |
| `56-ROADMAP-LINES.py.txt --check` | 0 | `EDIT 61132a540ac61074d47cbf0d05c6d13621fa90e8`, `PROBLEMS 0` |

**Unexpected red (a documentation defect, not a code or record defect): `57-NYQUIST-CHECK` run with the SHORT base prints `PROBLEMS 1` (M2).** I localised it in memory (`runpy` plus a unified diff of the committed map against `render_map`): the only difference is line 3 of the map, which embeds the base exactly as it was typed (the full 40-hex), so the short form renders a different string. It is the same class as LREC-02 (short vs full sha). The commands as printed in `57-VALIDATION.md` and `57-VERIFICATION.md` therefore do not reproduce as written; the full-sha command is green. Consequence for Phase 58: every command in every plan, SUMMARY, check and -R2 file uses the full 40-hex base `d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae` for 57-NYQUIST-CHECK (the other 56 and 57 checks tolerate the short form). This is reported as a finding for the developer; I did not rule on it and no Phase 57 record is edited (CONTEXT: not in this phase).

## 4. "The last Phase 56 and Phase 57 commits" (SC1)

Proposed definition: for phase N in {56, 57}, `PN_LAST = git log -1 --format=%H -- .planning/phases/<N>-*` (the last commit touching that phase's directory), written in each -R2 as the **full 40-hex** with its subject, and required to (i) resolve (`git cat-file -t` = commit), (ii) be an ancestor of HEAD (`git rev-list HEAD | grep -cx <hash>` prints 1; never `merge-base`), (iii) equal `git log -1 --format=%H <end> -- <phase dir>` where `<end>` is the check's `--end` (phase 58's own commits touch neither directory, so this holds at phase end; a later edit to either directory turns it red, which is the point).

Measured now:
- **Phase 56:** `bc6046c19550108de2b09e039019331df801c314` (`docs(56): phase verification -- passed 24/24 ...`, 2026-11-19).
- **Phase 57:** `ca315619eacea844b4b3872d049faa45268465f9` (`docs(57): 57-VALIDATION.md validated ... LNYQ-01 ticked by hand`). The later `7a02d909e906ec92f2333bd26d738a04d3a06ffa` ("Phase 57 complete -- ROADMAP and STATE tracking") touches only ROADMAP.md and STATE.md, so it is not the last commit of the directory. Name it in the -R2 as the tracking commit, in addition (not instead).
- Content commits outside the Phase 56 directory that the -R2 files should also cite where relevant: `b949c42de4` (55-07/08/09 SUMMARYs, 55 -R2), `61132a540a` (ROADMAP :302/:2476, 52 -R2), `399c2fe93a` (LREC-02), `8bcdc1a6bc` (57 residual checkpoint, 53 and 55 -R2), `040a136beb` (57 map).
The two figures are measured at HEAD `0437c43bb9`; the plan must re-measure them and put the numbers in the verifier prompts as pre-registered values (a verifier-derived hash would be circular).

## 5. 52 item-2 re-run

**Command (D58-01, verbatim; one background Bash call, unpiped):**
`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py > "$SCRATCH/58-52-out.txt" 2>&1; echo "PYTEST_EXIT=$?" > "$SCRATCH/58-52-exit.txt"` (both in the same background command so `$?` is pytest's own). Before launch `ps -W | grep -i venv | grep -ic "pytho[n]"` must print 0 (pattern verified: prints 0 now). Never the basetemp option. ROADMAP SC2's command has no `-q -rA -p tests.aa4_suite_netblock`; the D58-01 form is the ruled one and the -R2 states the difference (same two files, same selection, plus the netblock plugin and `-rA`).

**Pre-registered expectation (before dispatch):** 79 nodes (`tests/test_v61_closing_packet.py` 41 `def test_`, `tests/test_v61_closing_gate.py` 38, no parametrization seen; 52-02 SUMMARY measured `79 passed in 250.60s` before and `79 passed in 253.15s` after the back-fill), pytest's last line `79 passed in <s>`, exit 0. Any other figure is recorded as measured and reported as a finding. Other measured points: `53-04-SUMMARY` `49 passed in 495.88s` (a different selection), `53-VERIFICATION` `49 passed in 274.75s`, `55-VERIFICATION` 126 passed (these two files plus the v62 pair) in 384 s.

**Runtime estimate:** about 4 minutes for the 79 nodes (250.6 s and 253.15 s at 52-02; 57-RESEARCH estimate 15.89 s + 166.9 s = about 183 s; one 495.88 s outlier at 53-04). Plan for 3 to 9 minutes, allow up to about 15; run in the background (a foreground run silent for 600 s is killed by the executor watchdog; run it in the main session, not an executor). After the run read Kernel-Power 506/507 over the window (PowerShell `Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'; Id=506,507; StartTime=<start>}`), and record the result as read.

**Transcript format (`58-52-ITEM2-RUN.txt`, LF, UTF-8, written by code, no CR byte).** Reuse the 57-03 five-line header exactly, add one line:
```
# command: ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_v61_closing_packet.py tests/test_v61_closing_gate.py
# run_commit: <40-hex HEAD at launch>
# date: 2026-11-19
# worktree_diff_names: 9 CLAUDE.md examples/pilot_request.json generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json generated/wave2d/evaluator-expansion/priority2_remaining_summary.json scripts/Build-Wave2DPriority2RemainingBacklog.ps1 scripts/Protect-HayesVerifyDefaultBranch.ps1 scripts/build_priority2_remaining_backlog.py tests/demo3_run_request_draft.py
# worktree_diff_sha256: d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62
# pytest_exit: <integer read from the exit file>
PASSED tests/...::...        (one per node from -rA)
# final: <pytest's own last non-empty line>
```
The worktree values shown are the ones measured now (identical to the 57-03 header: 9 paths, same sha). They must be re-measured at launch and again after the run; if either changes, stop and report (as 57-03). The `# pytest_exit:` line is new relative to 57-03 (whose exit code lived only in the SUMMARY); it is placed before the PASSED lines so the final line stays `# final:`. Header lines 1-5 are the 57 format so the 57 transcript rules can be reused.

**Static reading of the dirty paths (no pytest):**
- `CLAUDE.md`: the v6.1 tests read it only as committed blobs (`blob_at(..., "CLAUDE.md")`, `opening_claude_text()` at `g.OPENING_COMMIT`; `test_v61_closing_gate.py:814` comment "No test here reads the working-tree CLAUDE.md"; `:855` runs `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`). The working-tree swap should not reach these two files directly. `v61_closing_packet.py:1531` renders prose that says the working-tree change is not committed.
- `tests/demo3_run_request_draft.py`: named in `test_v61_closing_packet.py:736` as a disclosure token inside the rendered packet text (a string, not a read), and in `v61_closing_packet.py:1532`. **But it is also imported transitively:** both test files import `v6_closing_gate` (via `v61_closing_*`), `v6_closing_gate.py:26` imports `demo3_run_request_gate`, and `demo3_run_request_gate.py:28` does `import demo3_run_request_draft as draft_module`. So the dirty working bytes of that module are executed at import. Whether any assertion depends on them is not known statically. The -R2 states this plainly; it is the D58-01 disclosure, not a reason to stop.
- A failure is a finding for the developer; nothing is stashed, reset, checked out, staged or re-run silently.

## 6. Recommended plan split (every plan: `## Permitted paths (v6.3 dispatch rule)` with the four `none` lines and a `.planning/ (only these):` line equal to `files_modified`; the dispatch prompt cites `.planning/v6.3-DISPATCH-RULE.md`, carries the list verbatim and names the hand-revert path; tracking written by hand)

| Plan | Wave | autonomous | Content | Files created |
|---|---|---|---|---|
| 58-01 | 1 | true (executor ok; no pytest) | write `58-R2-CHECK.py.txt` with legs R1-R8 (section 8) and `--self-test` mutants; modes `--pending-ok` (before the -R2 files exist) and strict; commit alone | `58-R2-CHECK.py.txt`, `58-01-SUMMARY.md` |
| 58-02 | 2 | **false** (orchestrator, main session, background pytest) | pre-register (count 79, header values), process check, launch the item-2 run, Kernel-Power read, write `58-52-ITEM2-RUN.txt` by code, commit EV alone; a red result stops and reports | `58-52-ITEM2-RUN.txt`, `58-02-SUMMARY.md` |
| 58-03 | 3 | **false** | 52 -R2: one read-only gsd-verifier (no pytest, prompt carries pre-registered figures, the item-ruling map, the token list); orchestrator writes the file, runs the token diff and the check in `--pending-ok`, commits | `58-52-VERIFICATION-R2.md`, SUMMARY |
| 58-04 | 3 | **false** | 53 -R2, same procedure | `58-53-VERIFICATION-R2.md`, SUMMARY |
| 58-05 | 3 | **false** | 55 -R2, same procedure | `58-55-VERIFICATION-R2.md`, SUMMARY |
| 58-06 | 4 | **false** | phase-end gate: strict `58-R2-CHECK`, `56-DISPATCH-CHECK` (PLANS count includes the new six), `57-CHECKPOINT-NYQ-CHECK --require-performed --base d37e54d481 --end HEAD` (PROBLEMS 0), SC1 and SC4 diffs, porcelain count equal to N0 (268), by-hand tracking evidence | SUMMARY |

Wave 3 plans touch distinct files and can be committed one at a time; they must not run two verifiers' pytest (none run pytest at all). If the check or a token diff fails, a gap plan 58-07 (never an in-place rewrite of an existing committed record). Hazards from memory to put in the dispatch prompts: executors reach for `git checkout --` (name the hand-revert path); executor scratch files escape a tracked-only baseline (compare the full porcelain count after every executor); `gsd-sdk commit` with empty `--files` stages all of `.planning/` (always pass explicit paths, audit `git show --name-status`); Edit normalizes LF lines in the mixed-ending ROADMAP (the phase's ROADMAP/REQUIREMENTS tracking at the end is a raw-byte Python edit by the orchestrator; tick LVER-01 by hand with its derivation before the final verifier run; `Plans: TBD` must be read back after any annotate call); `phase.complete` is unreliable (check both ROADMAP and STATE); the code-review git-diff fallback returns a vendored-history mess (scope with `--files`); write scripts with the Write tool, not heredocs; the verifier must not settle refusal-path questions.

## 7. Common Pitfalls

1. **A drop of disclosures in a rewrite** (memory: re-verification drops prior disclosures). Prevention: token leg R5; the orchestrator prints below-original counts before committing.
2. **Citing a ruling for more than its question named.** Prevention: leg R4 pins a name-token per item inside the cited question (e.g. W52_01's question contains `W52-01`; EMS53's contains `EMS records 1, 2 and 3`; the run-3 question contains `run 3`; the POSTREC question record contains `7475a20f81`).
3. **Pinning a growing figure.** The 52 line count (2746) changes with every ROADMAP edit, including Phase 58's own tracking. Pin `PROBLEMS 2`, not the text.
4. **Judging the run from a pipe or while another pytest runs.** Use the exit file; process count 0 first.
5. **Modern Standby** stalling a long run (Phase 51 lost about 8,400 s; Phase 57 saw one 506 inside a run that still passed). Read Kernel-Power 506/507 and disclose; do not attribute results to it.
6. **The plan text embedding `<threat_model>` literally in a verify one-liner** (memory: parse threat_model from the last block; first-match audits print "rows 0"). Assert the row count in the audit.
7. **Plan verify commands naming the basetemp option or bare `python`** are denied by the guard. Grep with `--base[t]emp`.
8. **A `status: passed` -R2 with a stale `human_verification:` frontmatter key.** Use `human_items_closed:`.
9. **Dirty worktree changing between launch and finish.** Compare names and sha at both ends; stop if different.
10. **Phase 57 residual rows** are ruled, not closed by a test: the 53 and 55 -R2 files cite `8bcdc1a6bc` and the `--require-performed` result, never "verified green".

## Code Examples

Ancestry and last-commit measurement (no merge-base):
```bash
cd /c/temp/standars/hayes-verify
git log -1 --format=%H -- .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha
git rev-list HEAD | grep -cx bc6046c19550108de2b09e039019331df801c314     # prints 1
git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md; echo $?   # 0
git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md; echo $?             # 0
```
Human-item parser (what leg R0/R4 embeds):
```python
fm = text.split("---")[1]; n_fm = len(re.findall(r"^  - test:", fm, re.M))
body = text.split("## Human Verification Required")[1].split("\n## ")[0]
n_body = len(re.findall(r"^### \d+\.", body, re.M)) or len(re.findall(r"^\d+\. \*\*", body, re.M))
assert (n_fm, n_body) == (2, 2)   # 52; (2, 2) for 53; (1, 1) for 55
```

## State of the Art

| Old approach | Current approach | When | Impact |
|---|---|---|---|
| edit `human_needed` VERIFICATION in place | new `-R2` file, original byte-pinned (v6.1 WR5 precedent, Q9) | v6.1 / v6.3 start | the v6.2 packet quotes slices of the originals at line numbers (`52-VERIFICATION.md` line 149, `53-VERIFICATION.md` line 117), so editing would break quotes |
| default-mode checkpoint gate | `--require-performed` | R57E-01 | default exits 0 on NOT PERFORMED |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The 79-node count equals 41 + 38 `def test_` with no parametrization (matches 52-02's `79 passed`, but no pytest was run here to confirm collection) | 5 | The pre-registered figure would be wrong; the run records it as measured, so the effect is only a false "unexpected" flag |
| A2 | The short-sha M2 red of `57-NYQUIST-CHECK` is the only cause of its red (shown by the in-memory diff of line 3; the full-sha run is green) | 3.1 | a second hidden cause would surface as a red full-sha run, which was not seen |
| A3 | N1 and N2 are adequately covered by the developer-visible text cited; the developer may disagree | 1.3 | an -R2 `passed` claim the developer would not stand behind; mitigated by stating the nuances in each -R2 |
| A4 | A 4-wave, 6-plan split is acceptable (CONTEXT leaves it to discretion) | 6 | planner may merge 58-03..05 |

## Open Questions

1. **Does the developer want N1 and N2 put to them once more** before the -R2 files read `passed`? What is known: both have developer-visible coverage (section 1.3); unclear: whether it meets "a ruling covers only what its question named" strictly. Recommendation: state both in the -R2 files; keep `passed` per D58-02 (the item-ruling pairs do name the items); the orchestrator may choose to ask.
2. **The dirty `tests/demo3_run_request_draft.py` is imported at runtime by the re-run** (section 5). Recommendation: disclose as D58-01 says; if the run is red, the first thing for the developer to see is the import chain.
3. **53 manifest figures** (`tests/suite_shards.json` shard-3 `collected` 1151; `unsharded_collected` 7227 vs 8989 measured in Phase 55) are stale relative to the measured runs. Outside Phase 58 (no code edit allowed). Recommendation: state as measured in the 53 -R2 under findings, rule nothing.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | checks, pytest | yes | 3.12 | none needed |
| git | all legs | yes | n/a | none |
| pytest + `tests.aa4_suite_netblock` plugin | 52 item-2 re-run | yes (used by 57-03) | repo venv | none (a failure is a finding) |
| PowerShell `Get-WinEvent` | Kernel-Power read | yes (used in 57-03) | n/a | disclose "not read" |
| Free venv-python slot | one pytest at a time | process count 0 now | n/a | wait |

No missing dependency. No external package.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | none new (Q6). Committed record check `58-R2-CHECK.py.txt` (stdlib, `--self-test` mutants), plus the existing Phase 56/57 checks, plus the single D58-01 pytest run (evidence, not a new test) |
| Config file | none (`.planning/config.json` test_command is the pytest form used in 5.) |
| Quick run command | `./.venv/Scripts/python.exe -B .planning/phases/58-re-verification-of-phases-52-53-55-to-r2-files/58-R2-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD --pending-ok` |
| Full suite command | strict `58-R2-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD`; `56-DISPATCH-CHECK.py.txt`; `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD`; `57-NA-CHECK.py.txt --end HEAD`; optionally `57-NYQUIST-CHECK.py.txt` with the FULL base (4-6 min) (the whole-suite governed run is excluded by Q2/Q4) |

### Phase Requirements -> Test Map
| Req / SC | Behavior | Test Type | Automated Command | File Exists? |
|----------|----------|-----------|-------------------|-------------|
| LVER-01 SC1 | three -R2 files exist in the phase dir, goal-backward sections present, each names `bc6046c195...` and `ca315619ea...` in full, originals unchanged | record check + git | `58-R2-CHECK.py.txt` legs R1, R2; `git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md` exits 0 | Wave 0 (58-01) |
| LVER-01 SC2 | transcript at a named HEAD: 5-line header + `# pytest_exit: 0` + 79 `PASSED` + `# final: 79 passed in ...` (or the measured failure recorded as a finding) | record check | leg R7 | Wave 0 (58-01) + 58-02 |
| LVER-01 SC3 | each of the three HEAD-red checks named with its ruling; any other red check absent or listed as a finding | record check (runs the three scripts via subprocess, compares `PROBLEMS n`) | leg R3 | Wave 0 |
| LVER-01 SC4 | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits 0 | git | leg R8 and the gate plan | git |
| D58-02 | `status: passed` only if every human item row cites a ruling (quote is a byte substring of `git show <commit>:<path>`) or the measured run | record check | legs R4, R6 | Wave 0 |
| Disclosures | token counts >= 1, below-original counts printed | record check | leg R5 | Wave 0 |
| Dispatch | every Phase 58 PLAN carries the permitted-paths section | record check | `56-DISPATCH-CHECK.py.txt` -> `PROBLEMS 0` | exists |

### Sampling Rate
- Per task commit: the quick command (`--pending-ok`) and `56-DISPATCH-CHECK.py.txt`.
- Per wave merge: both, plus porcelain count equal to 268 (`git status --porcelain | wc -l`).
- Phase gate: strict check, SC1/SC4 diffs, the 57 SC3 gate with `--require-performed`.

### Wave 0 Gaps
- [ ] `58-R2-CHECK.py.txt` with legs R1-R8 and a self-test that has a negative control per leg (section 8).
- [ ] `58-VALIDATION.md` (from this section) at the validate step.

Pre-register before the first -R2 is written: item counts 2/2/1; collected 79; the three `PROBLEMS` counts 2/7/1; the two last-commit hashes; the 16 = 7 + 9 residuals; header worktree values (9 paths, sha `d84eeab9...`); porcelain 268. The plan states them before dispatch so verifier output is compared against figures it did not derive.

## Security Domain

`security_enforcement` is not set in `.planning/config.json` (absent = enabled). This phase has no network, credential, auth or data-handling surface; the applicable controls are about record integrity and repository safety.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2/V3/V4 Auth, session, access | no | none (no service, no credential; CLAUDE.md Scope forbids live access) |
| V5 Input validation | yes (records parsed by check) | strict parse of the three originals and the ruling files; a failing assertion per malformed record |
| V6 Cryptography | no hand-rolled | `hashlib.sha256` only for the worktree digest; sha256 of `git diff` as measured |

### Threat-model guidance for the plans (each `mitigate` row names an executable check that exists or is created in the same plan; every row is a failing assertion)
Put these in every plan's `<threat_model>` and, for each, name the check leg AND the self-test mutant that makes it fail. A plan's verify must assert the row count of the **last** `<threat_model>` block (do not embed the tag literally in a verify one-liner).

| Threat | STRIDE | Disposition | Enforcing check (failing assertion) | Created by |
|--------|--------|-------------|-------------------------------------|-----------|
| An original VERIFICATION file edited | Tampering | mitigate | `git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md` must exit 0; `58-R2-CHECK` leg R1 prints `PROBLEM R1` when it exits 1; self-test mutant m1 flips one byte of an original blob | 58-01 (leg + mutant), run in every later plan |
| A ruling cited that does not exist or was altered | Spoofing / Repudiation | mitigate | leg R4: each quoted question/selection is a byte substring of `git show <commit>:<path>`; mutant m2 edits one character of a quote; mutant m3 swaps in an unrelated ruling (name-token missing) | 58-01 |
| A ruling extended past what its question named | Repudiation | mitigate | leg R4 name-token per item (section 7 pitfall 2); mutant m3 | 58-01 |
| An agent-authored "ruling" or checkpoint approval | Spoofing | mitigate | leg R6: a `status: passed` -R2 may cite only ruling sources from the pinned list (files whose provenance line says "Asked by the orchestrator's own AskUserQuestion"); mutant m4 adds a row citing a verifier-written file. No new checkpoint is created in this phase; any unsettled item makes the file `human_needed` and a finding | 58-01 |
| Disclosure dropped in a rewrite | Repudiation | mitigate | leg R5: every section-2.3 token present in the -R2; mutant m5 deletes one token | 58-01 |
| Run on the wrong repository or with a basetemp option | Tampering | mitigate | leg R7: header `# command:` starts with `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock ` and contains no `--base[t]emp`; mutant m6 uses bare `python` | 58-01 (leg), 58-02 (run) |
| False green: exit code from a pipe, a stalled or concurrent run | Repudiation | mitigate | leg R7: `# pytest_exit:` equals 0 AND `# final:` matches `^79 passed in` AND zero FAILED/ERROR lines; mutant m7 sets exit 0 with a `1 failed` final line; plan 58-02 verify prints the process count 0 before launch | 58-01 / 58-02 |
| Dirty worktree changes the result unnoticed | Information disclosure / Tampering | mitigate | leg R7 requires header lines 4-5 and the -R2 52 text token `uncommitted bytes`; 58-02 verify compares names and sha before and after (`WT_NAMES_SAME=0`, `WT_SHA_SAME=0`); mutant m8 drops header line 5 | 58-01 / 58-02 |
| Code or protected-file change creeps in | Tampering | mitigate | leg R8 and the gate: `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits 0; `56-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; mutant m9 injects a `tests/` path into a plan's `.planning/` line | 58-01 / 58-06 |
| Git undo verb destroys the developer's uncommitted bytes (T-1-11) | Tampering | mitigate | after each plan `git status --porcelain | wc -l` equals 268 and `git diff | sha256sum` equals `d84eeab9...`; the guard hook denies the verbs (existing control) | 58-06 verify; per-plan verify |
| Ruled-red citation drifts from the measured output | Repudiation | mitigate | leg R3 re-runs the three scripts with the section-3 arguments and asserts last lines `PROBLEMS 2`, `PROBLEMS 7`, `PROBLEMS 1`, and that each -R2 names R52-03 / C4 / the post-REC ruling next to its figure; mutant m10 changes a cited figure | 58-01 |
| A verifier "passes" a refusal-path question it only value-probed | Repudiation | accept | Rationale: nothing in this phase has a refusal path; the verifiers only restate values the committed check recomputes; the orchestrator, not a verifier, settles each cited ruling by leg R4 | n/a |

## Sources

### Primary (HIGH confidence): all repository files read and commands run in this session
- `58-CONTEXT.md`, `.planning/REQUIREMENTS.md` (LVER-01), `.planning/ROADMAP.md` Phase 58 section (read by content), `.planning/v6.3-MILESTONE-START-RULINGS.md` (Q9, Q10, Q11, Q12), `.planning/v6.3-DISPATCH-RULE.md`, `.planning/v6.2-CLOSE-RULINGS.md` (C4, C7), `.planning/v6.2-MILESTONE-AUDIT.md`, `CLAUDE.md`
- The three originals; `55-CHECKPOINT-CLOSING-GATE.md`, `55-REVIEW-PACKET.md`, `55-POSTREC-RULING.md`, `53-EMS-RECORD.md`
- Phase 56 `56-RECORD.md`, `56-VERIFICATION.md`; Phase 57 `57-03-SUMMARY.md`, `57-RUN-*.txt` headers, `57-RECORD-RUNS.txt`, `57-CHECKPOINT-NYQ.md`, `57-NYQUIST-MAP.md`, `57-VALIDATION.md`, `57-VERIFICATION.md`, `57-PHASE52-NA-RECORD.md`
- the committed checks run now (section 3); static reads of `tests/test_v61_closing_packet.py`, `tests/test_v61_closing_gate.py`, `tests/v61_closing_packet.py`, `tests/v61_closing_gate.py`, `tests/v6_closing_gate.py`, `tests/demo3_run_request_gate.py`
- scratch outputs under `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/research58/`

### Secondary / Tertiary
None. No web or Context7 source was needed (no library API involved).

## Metadata

**Confidence breakdown:**
- Human-item inventory and ruling map: HIGH (counts from bytes, rulings re-read from committed files)
- HEAD-red figures: HIGH (measured now); 3.1 items per their own results
- Re-run expectation (79, 4 minutes): MEDIUM (derived from earlier measurements and def counts; not collected)
- Plan split: MEDIUM (discretionary)

**Research date:** 2026-11-19
**Valid until:** the next commit that touches `.planning/ROADMAP.md`, either Phase 56/57 directory, or a Phase 52/53/55 original (HEAD-relative figures: re-measure at plan time).
