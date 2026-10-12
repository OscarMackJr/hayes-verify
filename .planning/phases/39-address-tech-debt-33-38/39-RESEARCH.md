# Phase 39: Address Tech Debt 33-38 - Research

**Researched:** 2026-10-12
**Domain:** debt closure on an existing Python/pytest tree (fixtures only); no new technology, no web research
**Confidence:** HIGH for every measured figure (tagged MEASURED with the command); MEDIUM where a figure is INFERRED
**Tree:** HEAD `44f6e140b5`, branch `planning/aa4-d8-milestone`. Audit under census: `87b5711700`.

Provenance tags used throughout: MEASURED (a command was run in this session, shown), INFERRED (reasoned from
what was read, not run), CITED (quoted from a file at the given path:line). Nothing here is `[ASSUMED]` in the
package sense: no external package is recommended or installed.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
Copied from `39-CONTEXT.md` (condensed only where a bullet merely repeats the rationale; wording of each
decision is the CONTEXT text). **None of these is an acceptance of any debt item: acceptance is given only at the
D39-17 checkpoint.**

- **Phase boundary.** Every item in the `tech_debt` block of `.planning/v5.0-MILESTONE-AUDIT.md` (audited
  2026-10-12 at `87b5711700`) ends in exactly one of: **closed** (a named executable check, written in this
  phase or already in the tree); **ruled** (a developer ruling cited, or given at this phase's checkpoint);
  **NOT YET RULED** (stated as such, carried forward by name).
- Fixed, not re-opened: fixtures only (CLAUDE.md Scope unamended; no run prepared or started, no credential, no
  target contacted, no agent sends the W1 request). GATE-02 is not re-opened: the record at R `d667f67bda`
  (`38-CHECKPOINT-RUN-REQUEST-GATE.md`) and `docs/demo3/RUN_REQUEST_RULING_RECORD.json` are never rewritten,
  re-ruled or "re-verified"; CLAUDE.md is byte-unchanged. Rulings already given are cited, never re-asked.
  Layering is additive: certified demo1a/demo1b code, schemas and records, the approved profile, both
  pre-registrations, the three ruling records, the goldens, `.gitignore`, `pyproject.toml` and any `conftest.py`
  stay byte-unchanged; no dependency, no network-capable import, no allowlist growth.
- Some items cannot be closed on fixtures and can only be accepted: the four synthetic supplied artifacts (030,
  052, 062, 075), the unverified real reply shapes for 079 and 013, and the 11 known full-suite failures.
- Out of scope: re-sharding; fixing G2 or G7 in `src/`; editing the certified git reader; performing the Phase
  35 UAT; any live entry for the `demo3_*` layer; the v5.0 close itself.
- **D39-01** G4: a test fails when a tests-side `demo3_*` module is missing from the banned set that
  `tests/test_demo3_seam_isolation.py` enforces (`TEST_ONLY_TOPS` names five tops, none of the Phase 37/38
  modules).
- **D39-02** I4: a test validates the Phase 37 entry's acquisition output against `ACQUISITION_OUTPUT.schema.json`,
  with a negative control.
- **D39-03** CR38R3-W2: planted-history tests show each history condition of `binding_problems` (R an ancestor of
  HEAD, one parent, one changed path) can fire.
- **D39-04** CLAUDE.md citation: the request's bytes are bound by the gate record and must not change; the fix is
  a separate test that pins the cited section's digest.
- **D39-05** CR38R3-W1 is fixed in the builder: the on-disk comparison at
  `tests/demo3_run_request_ruling_builder.py:623-625` is made checkout-independent, as 27-21 did for the DEMO-0
  pins, RED-first with a planted CRLF checkout. `RUN_REQUEST_RULING_RECORD.json` must rebuild byte-identical. A
  moved byte or a forced change to an existing assertion is a developer stop.
- **D39-06** CR38-W3 becomes an allowlist: a test pins the Phase 38 builders' full import closure to an explicit
  allowlist, as `test_launcher_import_closure_is_allowlisted` does, with a planted negative control. The seven
  `38-SECURITY.md` rows closed on the denylist are corrected through superseding rows in Phase 39's own threat
  model; `38-SECURITY.md` stays byte-unchanged.
- **D39-07** G5 guarded additively: `src/hayes_verify/demo1a_git_reader.py` is not edited. A test proves every
  `demo2_*` / `demo3_*` caller of the reader either sets the no-replace environment or binds its blob digest,
  with a planted replace ref as the negative control.
- **D39-08** 37-SECURITY superseding rows, as 22-12 did: the unregistered network-loopback threat is registered
  and T-37-90 is corrected through new rows in Phase 39's threat model, each naming an existing or newly written
  test. `37-SECURITY.md` stays byte-unchanged.
- **D39-09** G2 and G7 stay under the GATE-02 ruling (CR37-W2, CR37-W3, "Let stand" at CARRIED_WARNINGS). No
  `src/` change, no parity test, goldens unchanged. The disposition record cites the ruling.
- **D39-10** CR38R3-W3 gets a written hand-off, no test change: it names the "draft authorizes nothing" test and
  what the next milestone's opening must do to it when the adopted amendment is appended.
- **D39-11** The residual is accepted itemised, not fixed: F10, F12, CR37G-W2, the CTRL-052 disagreement proven
  only by planted facts, and the carried Info findings of all six phases each appear by id in the disposition
  record with their source record, and go to the checkpoint. None is re-triaged first.
- **D39-12** `tests/suite_shards.json` recorded figures are not touched (`unsharded_collected` 4995, the three
  `collected` counts, the three `seconds`). A new committed sibling record holds today's figures, dated and bound
  to a commit.
- **D39-13** The record is written from the Phase 39 close run. It is the last thing built; the three-shard close
  run stays the orchestrator's.
- **D39-14** A new test reads the sibling record: asserts every measured shard is under 7200 s (SUITE-01's
  in-session limit) and reports, without failing, which are over 3600 s. The existing ceiling test is untouched;
  the disposition record names its limit (it judges the Phase 33 figures only).
- **D39-15** I2: a new test names the manifest files git does not track and pins them to exactly the current set,
  with a planted control. The clean-checkout failure itself is accepted. The untracked Wave 2D files are never
  committed.
- **D39-16** SUITE-03 accepted as a one-time proof: the sibling record states the unsharded baseline is a Phase
  33 snapshot and that later closes compare shard runs to the known-failure ids only. No unsharded run is made.
- Re-sharding is not done. CARRIED_RESHARD was ruled "Let stand" at GATE-02.
- **D39-17** Light blocking checkpoint: a disposition record lists every audit item with its evidence; a
  `checkpoint:human-verify gate="blocking"` task asks the developer through the orchestrator's own
  AskUserQuestion; answers are written verbatim and committed alone. No packet built by code, no JSON ruling
  record, no K/R binding test. Never auto-approved, never answered or recorded by agent text; an executor that
  reaches it halts and returns.
- **D39-18** One question per group, about six to eight, each naming every id it covers in the question text;
  options `Accept`, `Not ruling now`, and Other (pull an id out for a fix). A ruling covers only what its
  question named.
- **D39-19** Already-ruled items are cited, with a test: each row quotes the ruling's source file and commit; a
  test checks every cited commit exists and every quoted answer matches the source bytes. Not asked again:
  the five GATE-02 "Let stand" items (CARRIED_RESHARD, CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS (CR37-W1..W6,
  W8), CARRIED_REPAIR); CR37G-W1 Windows-only (`37-EXECUTION-RULINGS.md` E4); the in-memory disarm substitution
  (developer 2026-10-11, "leave it as is, keep going"); the 11 known failures ("Record and continue",
  2026-10-05); CR34-01..13 (carried by developer ruling 2026-10-05); the Phase 35 findings carried under R35-G4 /
  R35-G6.
- **D39-20** Pulled items are fixed (a gap plan before the close run); an item answered `Not ruling now` stays
  NOT YET RULED, carries forward by name, and the phase still closes (as D38-15).
- **D39-21** The seven Phase 38 orchestrator decisions are one question: a single "let stand" question quotes all
  seven from `38-VERIFICATION.md` disclosure 4, with Other to overrule any one; re-opens no gate answer.
- **D39-22** Supersede, never edit: the disposition record states the current truth for each stale statement
  (`38-VERIFICATION.md` disclosure 8, the missing fingerprint in `36-VERIFICATION.md`, the unticked latency box
  in `34-VALIDATION.md`, the inconsistent SUMMARY frontmatter keys) and names the record it supersedes. Shipped
  records of Phases 33 to 38 stay byte-unchanged, proven by a `git diff --quiet` check.
- **D39-23** `35-UAT.md` is committed unchanged as not performed; no agent marks any test passed.
- **D39-24** `.planning/v5.0-MILESTONE-AUDIT.md` is committed unchanged as Phase 39's first act; after the close
  run `/gsd-audit-milestone` is re-run to a new file that supersedes it.
- **D39-25** The bar is coverage: a named test over the disposition record proves every audit item id appears
  exactly once as closed (naming its check), ruled (citing its ruling) or NOT YET RULED. The re-audit may still
  read `tech_debt`; it may not contain an item absent from the record.
- **D39-26** Unattended to the checkpoint; stops only at the acceptance checkpoint and the D38-17 standing stops
  (a change to a bound record's bytes, a forced change to an existing assertion, an edit to a pinned or
  certified file, any Critical review finding, which is gap-closed before close).
- Orchestrator notes (not asked): D39-03 may already be closed (see Q2); the order of work is audit commit and
  `35-UAT.md` commit, fix plans, disposition record, checkpoint, any gap plan for pulled items, close run,
  measurement record and its test, re-audit; the manifest's file lists do change (each new test file is added to
  a shard's `files` list); `REQUIREMENTS.md` was edited this session so digests of Phases 33-38 may read stale
  (disclosed, not recomputed by hand; TD boxes ticked by hand with derivations before the final verifier run);
  STATE.md's stale sentences are corrected by hand in the normal tracking write; the remaining test-adequacy
  items go to the checkpoint in their groups, on-disk disarm legs stay replaced by in-memory
  `test_<rule>_is_load_bearing` tests; the checkpoint's grouping is the planner's, pinned by test; options carry
  no recommendation label; `.planning/milestone.lock`, `.planning/state.json` and `.gsd/` are not Phase 39's to
  commit.

### Claude's Discretion
File, module, record and test names; the disposition record's format (`.md` table, or JSON with a rendered view)
and where the sibling measurement record lives; the row-id scheme for audit items (Phase 14 used fixed `V1-NN`
ids); how the D39-04 section digest is taken so unrelated append-only edits to CLAUDE.md do not break it; how new
test time is placed across the three shards; whether a new `src/hayes_verify` module is needed at all (none
expected; if added it needs a SEC-23-01 pre-registration and an import-closure test).

### Deferred Ideas (OUT OF SCOPE)
Re-sharding the suite; fixing G2 and G7 in `src/`; a replace-ref guard inside the certified git reader;
performing the Phase 35 UAT; making the "draft authorizes nothing" test amendment-aware; real exemplars for the
four supplied artifacts and real reply shapes for 079 and 013; re-measuring the unsharded baseline.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| TD-01 | Disposition record lists every audit `tech_debt` item exactly once as closed / ruled / NOT YET RULED; named test proves coverage and that cited rulings match source bytes | Q1 census (43 rows, per-phase counts 6/3/6/4/10/10/4); Q10 ruling sources; coverage test design below |
| TD-02 | Fixes selected (G4, G5, I4, CR38R3-W1, CR38R3-W2, CR38-W3, CLAUDE.md citation, two 37-SECURITY rows) each closed by a named test with a negative control, no bound/pinned/certified byte moved | Q2 (D39-03), Q3 (D39-05), Q4 (D39-01/06), Q5 (D39-02), Q6 (D39-07), Q7 (D39-08), Q8 (D39-04) |
| TD-03 | Committed suite measurement record from the Phase 39 close run, bound to its commit; named test asserts each shard under the 2-hour limit and pins the manifest's untracked files | Q9, Q14 (ordering) |
| TD-04 | Blocking human checkpoint, never auto-approved, one question per group, verbatim, committed alone | Q10, Q11; Pitfall 9 |
| TD-05 | Audit file and `35-UAT.md` enter history unchanged; shipped records superseded never edited; CR38R3-W3 hand-off written; milestone audit re-run after close run | Q12; Q14 |
</phase_requirements>

## Summary

The tree matches CONTEXT's measured facts except where this report says otherwise (232 test files on disk, 232
in the manifest, 219 tracked, 13 untracked; manifest figures 4995 / 1985+1443+1567 / 2375.44+2321.62+2423.84).
The census is **43 items** in the audit's own YAML order. Every item has at least a partial home in D39-01..26
except a handful that need a checkpoint question with no numbered decision behind them (listed in Q1).

Six findings change the plan and contradict or sharpen CONTEXT:

1. **D39-03 is already closed** for the three named conditions, and a fourth limb: the history limbs are
   covered by three parametrized nodes of `test_each_history_limb_of_the_binding_check_is_load_bearing` plus
   `test_the_changed_path_comparison_is_load_bearing`. Phase 39 needs to add nothing for the three conditions
   (Q2).
2. **D39-07's "sets the no-replace environment" branch cannot be satisfied by any caller.** The certified
   reader rebuilds its child environment from an allowlist that does not contain `GIT_NO_REPLACE_OBJECTS`; a
   caller's ambient setting is dropped. Only "binds its blob digest" is achievable (Q6).
3. **D39-05 names one mechanism but the review finding behind CR38R3-W1 is another, and a builder-only fix
   cannot make the whole binding checkout-independent.** `lines 623-625` compares the working-tree checkpoint to
   the blob (a line-ending exposure). The finding's own text (CR38R2-W1 / CR38R3-W1) is about
   `record_problems` embedding the sha256 of two working-tree files in its header. Separately, two existing
   assertions in the pinned `test_demo3_run_request_ruling_record.py` also read the working-tree checkpoint.
   Changing those would be a "forced change to an existing assertion" (developer stop) (Q3).
4. **D39-19's "11 known failures, Record and continue 2026-10-05" covers only the two S13 timeouts**
   (`34-SUITE-RUN.md:42`); I found no recorded developer ruling for the nine long-known ones. The `35-GAP-RULINGS.md:87`
   "Record and continue" that `37-SECURITY.md:195` cites is R35-G5, about an unrelated disarm (Q10).
5. **Pin hazards for new test files**: a string constant containing `AUDIT.md` in a test file trips the v4.1
   consumption-record sweep (`v5.0-MILESTONE-AUDIT.md` contains it); shard 2 has only 39 test functions of
   headroom under the AST-floor check; file names must avoid the Phase 36/37/38 discovery globs (Q13).
6. **Ordering is workable** if the measurement-record test file is created in the same commit as the record,
   after the close run, and its manifest assignment is added then (Q14).

**Primary recommendation:** Plan around one disposition record keyed by fixed row ids `TD-NN-MM` (phase, ordinal)
in audit order; write the new tests as 3 to 4 new `tests/test_demo3_debt_*.py` files placed in shards 1 and 3
(never shard 2); do not edit `docs/demo3/*`, `CLAUDE.md`, the reader, any Phase 33-38 record, or any existing
assertion; treat the three items in Findings 2, 3 and 4 as planner decisions to surface, not to silently resolve.

## Architectural Responsibility Map

This is a tests/records phase; "tiers" are repository layers rather than web tiers.

| Capability | Primary layer | Secondary layer | Rationale |
|------------|--------------|-----------------|-----------|
| New enforcement tests (TD-02) | `tests/` (new `test_demo3_debt_*.py`) | tests-side helpers `tests/demo3_*.py` | No `src/` change is wanted (D39-09, Deferred); additive tests only |
| D39-05 checkout-independence | tests-side builder `tests/demo3_run_request_ruling_builder.py` | `tests/demo3_run_request_gate.py` (header sha reads) | The only code edit in the phase; neither file is a bound record |
| Disposition record + coverage test (TD-01) | `.planning/phases/39-.../` record | one test file reading it and the committed audit | Records are `.planning`; the check is a test |
| Superseding threat rows (D39-06/08) | Phase 39 PLAN `<threat_model>` | named tests in `tests/` | CLAUDE.md rule: each `mitigate` row names its enforcing check |
| Suite measurement record (TD-03) | sibling JSON next to the manifest or under `.planning/suite-runtime/` | one test reading it | The manifest's figures stay frozen (D39-12) |
| Acceptance checkpoint (TD-04) | orchestrator's own AskUserQuestion | record committed alone | CLAUDE.md § Human checkpoints |

## Standard Stack

No new dependency (locked). Everything below already exists in the tree.

| Item | Version / location | Purpose |
|------|--------------------|---------|
| pytest | 8.4.2 (from `tests/__pycache__/*pytest-8.4.2.pyc`, INFERRED) run as `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | test runner; `-p tests.aa4_suite_netblock` is the project's netblock plugin (`.planning/config.json` test_command) |
| jsonschema `Draft202012Validator` | already imported by `src/hayes_verify/demo3_fixture_run.py:27` and `tests/test_demo3_fixture_content.py:66` | D39-02 schema validation |
| `hayes_verify.demo1a_git_reader` | `src/hayes_verify/demo1a_git_reader.py` (certified) | blob/ancestry reads in tests; never edited |
| `tests/test_aa4_launcher_purity.py` `import_closure` / `assert_pure` | `:104` / `:144` | the allowlist-closure pattern for D39-06 |
| `scripts/suite_shard_tools.py` `parse_run_output` | `:121` | reads a run's final summary line, counts and seconds |

**Package Legitimacy Audit:** no external package is installed or recommended in this phase. slopcheck was not
run because there is nothing to check. Packages removed `[SLOP]`: none. Flagged `[SUS]`: none.

## Q1. Census (43 items)

MEASURED with the script below (reads the committed-bytes file as it sits untracked now; it is
`git status`-untracked until D39-24 commits it, so rerun after that commit):

```bash
./.venv/Scripts/python.exe -c "
import re
t=open('.planning/v5.0-MILESTONE-AUDIT.md','rb').read().decode('utf-8').replace('\r\n','\n')
fm=t.split('---\n')[1]; blk=fm[fm.index('tech_debt:'):]
ph=None; n={}
for l in blk.split('\n'):
    m=re.match(r'  - phase: (.+)',l)
    if m: ph=m.group(1).split('-')[0]; n[ph]=0; continue
    if re.match(r'      - \"',l): n[ph]+=1
print(n, sum(n.values()))"
```
Output (MEASURED): `{'33': 6, '34': 3, '35': 6, '36': 4, '37': 10, '38': 10, 'milestone': 4} 43`.
Counted as top-level list entries of each phase's `items:` list. **Caveat:** several entries bundle many ids
(for example `CR-33-01..06, IN-01/02`, `CR34-01..07 ... CR34-08..13`). The row set is 43 entries; if the
planner wants one row per id, expand deliberately and state it. Recommended row id: `TD{phase}-{ordinal:02d}`
(`TD33-01`..`TD38-10`, `TDMS-01`..`TDMS-04`), so a test can count 43 and assert order.

| Row | Item (short) | Disposed by | State proposed |
|-----|--------------|-------------|----------------|
| TD33-01 | G1 (worse): manifest figures stale (4995 vs 6895; 5186/4663/4711 s) | D39-12, D39-13, D39-14 | closed (sibling record + test), after close run |
| TD33-02 | G1: ceiling test checks only recorded seconds | D39-14 | closed (new test; old untouched); record names the limit |
| TD33-03 | Re-sharding decision open since Phase 34 | D39-19 (CARRIED_RESHARD "Let stand", R `d667f67bda`); Deferred | ruled |
| TD33-04 | I2: 13 untracked files assigned in manifest | D39-15 | closed in part (pin); clean-checkout failure accepted: **checkpoint question** |
| TD33-05 | SUITE-03 baseline has no executable link to 6895 | D39-16 | **checkpoint question** (accept as one-time proof) |
| TD33-06 | CR-33-01..06, IN-01/02 carried | **no numbered decision** for CR-33-01..06 (Warnings); IN-01/02 are Info so D39-11 | **checkpoint question**; source `33-REVIEW-DISPOSITION.md` ("Standing ruling 2026-09-17, extended to Phase 33 on 2026-10-04": Warnings and Info may be carried) |
| TD34-01 | 34-VALIDATION latency box unticked (about 650 s) | D39-22 | superseded by disposition statement |
| TD34-02 | G6 restated (fork vocabulary vs record) | **no numbered decision** | closed by existing tests in `tests/test_demo3_design_ruling_record.py` (`:143`, `:193`, `:260` compare to `ADMITTED_VALUES`); the evaluator side was not re-read by the audit: **checkpoint question** for that residue |
| TD34-03 | CR34-01..07 Warnings, CR34-08..13 Info | D39-19 (`34-REVIEW-DISPOSITION.md`, commit `f7ceef3b58`, "ok, carry them as debt and finish") | ruled |
| TD35-01 | 35-UAT.md untracked, 6 of 6 pending | D39-23 | closed as not performed (commit unchanged) |
| TD35-02 | CTRL-052 disagreement proven only by planted facts | D39-11 | checkpoint |
| TD35-03 | Four supplied artifacts (030, 052, 062, 075) synthetic | CONTEXT domain paragraph + Deferred only; **no numbered decision** | checkpoint (cannot be closed on fixtures) |
| TD35-04 | I4 acquisition schema not applied | D39-02 | closed |
| TD35-05 | F10 provenance fields never reach the Phase 37 document | D39-11 | checkpoint |
| TD35-06 | CR35-13..17, CR35R2-I1/I3/I4, CR35R3-I1..I5, CR35V-I1/I2 | D39-19 (R35-G4 / R35-G6) | ruled (but see Open Question 3) |
| TD36-01 | G4 TEST_ONLY_TOPS | D39-01 | closed |
| TD36-02 | Real reply shapes for 079, 013 unverified | CONTEXT domain paragraph + Deferred only; **no numbered decision** | checkpoint |
| TD36-03 | T-36-182 residual; PG-IN-01..06, PG2-IN-01..08, PG3-IN-01..03, CR36-I1..I4 | T-36-182 named only in the Orchestrator notes; Info ids D39-11 | checkpoint |
| TD36-04 | 36-VERIFICATION carries no fingerprint | D39-22 | superseded by statement |
| TD37-01 | G2 / CR37-W2 | D39-09, D39-19 (CARRIED_WARNINGS) | ruled |
| TD37-02 | G5 no replace-ref guard | D39-07 | closed by digest-binding test (see Q6 on the env branch) |
| TD37-03 | G7 / CR37-W3 | D39-09, D39-19 | ruled |
| TD37-04 | F12 unused fail code (Info) | D39-11 | checkpoint |
| TD37-05 | CR37G-W1 Windows-only | D39-19 (`37-EXECUTION-RULINGS.md` E4) | ruled |
| TD37-06 | CR37G-W2 zero-index test has no observed failing run | D39-11 | checkpoint |
| TD37-07 | CR37-W1, W4, W5, W6; CR37-I1..I10; CR37G-I1..I4 | W: D39-19 (CARRIED_WARNINGS); I: D39-11 | split: W ruled, I checkpoint |
| TD37-08 | Misnamed code OUTPUT_UNDER_PROTECTED_TREE | D39-19 (CARRIED_CODE "Let stand") | ruled |
| TD37-09 | 37-SECURITY: loopback flag; T-37-90 over-claims | D39-08 | closed (superseding rows + tests) |
| TD37-10 | Seven 37-04 refusal codes load-bearing only in memory | Orchestrator notes only | checkpoint (group with other test-adequacy items) |
| TD38-01 | CR38R3-W1 | D39-05 | closed (but see Q3) |
| TD38-02 | CR38-W3 | D39-06 | closed |
| TD38-03 | CLAUDE.md cited by name, no digest | D39-04 | closed |
| TD38-04 | CR38R3-W3 | D39-10 | closed by written hand-off (not an executable check; state it) |
| TD38-05 | CR38R3-W2 | D39-03 | closed by existing tests (Q2) |
| TD38-06 | CR38-W2, W6, W8; Info of all three reviews | W: Orchestrator notes; Info: D39-11; W8 also D39-21 item 4 | checkpoint |
| TD38-07 | On-disk disarm legs replaced in memory; CR38-W6 | D39-19 (substitution) for the substitution; CR38-W6 Orchestrator notes | split: substitution ruled, CR38-W6 checkpoint |
| TD38-08 | 38-10 step order | Orchestrator notes; partly disclosed at `38-VERIFICATION.md` disclosure 5 | checkpoint (see Open Question 4) |
| TD38-09 | RED-evidence gaps | Orchestrator notes | checkpoint |
| TD38-10 | disclosure 8 out of date | D39-22 | superseded by statement |
| TDMS-01 | Full suite: 11 known failures; not re-run since `8e4ff75af8` | D39-19 (two S13 only, see Q10); D39-13 (close run re-measures) | split; see Finding 4 |
| TDMS-02 | STATE.md stale | Orchestrator note; **already corrected** in `.planning/STATE.md:112` (MEASURED: zero hits for `secure-phase 38`, `validate-phase 38`, `38-VALIDATION` in `.planning/STATE.md`) | closed by hand tracking write |
| TDMS-03 | SUMMARY frontmatter inconsistent | D39-22 | superseded by statement (counts reproduced, Q12) |
| TDMS-04 | Orchestrator decisions in `37-EXECUTION-RULINGS.md` and `38-VERIFICATION.md` disclosure 4 remain open | 37 half: D39-19 (the four decisions are exactly CARRIED_CODE, CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR, ruled at GATE-02); 38 half: D39-21 | split |

**Items no numbered decision covers (need a checkpoint question that no decision pre-shapes):** TD33-06
(CR-33-01..06), TD34-02 (G6 residue), TD35-03, TD36-02. Items covered only by the Orchestrator notes: TD36-03
(T-36-182), TD37-10, TD38-06 (W2, W6, W8), TD38-07 (CR38-W6), TD38-08, TD38-09.

## Q2. D39-03: what the existing test shows (MEASURED)

`binding_problems` (`tests/demo3_run_request_ruling_builder.py:629`) calls `_history_problems` (`:578`), which
emits, in order: `:588` "the ruling commit is not an ancestor of HEAD"; `:592` "the ruling commit has N parents,
not exactly one"; `:601-603` "the ruling commit changed a path other than the checkpoint record"; `:605` "the
ruling commit did not change the checkpoint record". "One changed path" is therefore **two limbs**.

`test_each_history_limb_of_the_binding_check_is_load_bearing` (`tests/test_demo3_run_request_ruling_record.py:312`,
parametrized over `LIMBS` at `:291`) has 3 nodes (collected: MEASURED, `--collect-only`; ran: `3 passed, 7
deselected in 44.84s`). Each node: asserts `_messages() == []`, plants the failure in memory, asserts the named
message appears and no other limb's message does, undoes, then removes the limb from `_history_problems` source
via `exec` (`_history_without`, `:299`) and asserts the message disappears.

| Condition | Limb message | Shown to fire by |
|-----------|--------------|------------------|
| R an ancestor of HEAD | `:588` | node 1 (`_plant_not_an_ancestor` stubs `reader.is_ancestor`) |
| one parent | `:592` | node 2 (`_plant_two_parents` adds K to R's parents) |
| one changed path, part 1: checkpoint must be among the changes | `:605` | node 3 (`_plant_checkpoint_untouched` pops the path from `diff_tree_blobs`) |
| one changed path, part 2: nothing else changed | `:601-603` | **not by this test**; by `tests/test_demo3_run_request_ruling_builder.py:560 test_the_changed_path_comparison_is_load_bearing` (monkeypatches `rb._other_paths` to `[]`) and `:551 test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit` (CRITERIA/DESIGN ruling commits give "changed a path other than ...") |

**Missing for the three named conditions: nothing.** Limbs with no control anywhere (MEASURED by grep of
`tests/*.py` for the message strings): `:590` "ancestry of the ruling commit cannot be read", `:597` "the ruling
commit's changes cannot be read", `:647` "the packet commit is not the ruling commit's parent or its ancestor",
`:649` "the packet commit cannot be placed". These four are outside D39-03's three conditions; if the planner
wants a Phase 39 test, they are the candidates, each shown in memory the same way. Recommendation: the
disposition row TD38-05 reads **closed**, naming the three nodes plus `test_the_changed_path_comparison_is_load_bearing`,
and states the four residual error-path limbs plainly. Enforcing check name for the superseding statement:
`test_each_history_limb_of_the_binding_check_is_load_bearing`.

## Q3. D39-05: the on-disk comparison and how 27-21 did it

Quote (`tests/demo3_run_request_ruling_builder.py:623-625`):

```python
    on_disk = root / g.CHECKPOINT_RELATIVE_PATH
    if not on_disk.is_file() or on_disk.read_bytes() != at_ruling:
        problems.append("the checkpoint file on disk differs from the blob at the ruling commit")
```
`_digest_problems(record, ruling, root)` (`:609`) uses one `root` for both git reads and the on-disk path. The
checkpoint blob has 0 CR bytes (MEASURED: 14829 bytes, `count(b'\r') == 0`); `git config core.autocrlf` is
`false` here and `git ls-files --eol` reports `i/lf w/lf` for it, the request and the ruling record.

**27-21's technique** (`27-21-PLAN.md:16-18`, `:336-382`): no control depends on the working-tree line endings.
A helper (`_crlf_pin_control_problems`) synthesizes CRLF bytes from `git cat-file blob <commit>:<path>` (every
`b'\n'` becomes `b'\r\n'`), requires them to carry `b'\r'`, requires the correct setting to reproduce the pinned
blob digest and the wrong setting not to, and a one-byte content change to miss under both settings; a scratch
work tree outside `REPO_ROOT` proves the diff path on LF and CRLF; the real index bytes are never touched.
Recorded threat row T-27-148 names the three enforcing tests.

**Applied to D39-05 (recommendation):** split the comparison into a pure function over bytes
(`_on_disk_equals_blob(on_disk_bytes, blob_bytes)` that compares after mapping `\r\n` to `\n` in the on-disk
bytes only, valid because the blob has no CR), and test it with a planted CRLF built from the blob (never from
the working tree): CRLF-of-blob accepted; blob with one byte changed refused under both LF and CRLF; the real
file still accepted. RED-first = the new test fails against the current inline comparison. In-memory, no
on-disk disarm leg (classifier rule).

**"Rebuilds byte-identical" is checked against** the committed `docs/demo3/RUN_REQUEST_RULING_RECORD.json`
(sha256 `38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0`, MEASURED) by the existing
`test_run_request_record_binds_to_the_ruling_commit` (`:69`: `raw == checks.canonical_text(rebuilt)`), plus
`git diff --quiet <BASE> HEAD -- docs/demo3/RUN_REQUEST_RULING_RECORD.json docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json`.

**Two facts that limit D39-05 (planner decisions, developer stops if mishandled):**

1. The review finding the audit names is not the 623-625 line. CR38R2-W1 (`38-REVIEW-R2.md:63`) / CR38R3-W1
   (`38-REVIEW-R3.md:104`) say `record_problems` at `builder.py:212` embeds, via `gate._skeleton_header`
   (`tests/demo3_run_request_gate.py:978-980`), `_file_sha256(REQUEST_PATH)` and
   `_file_sha256(draft_module.DRAFT_PATH)` read from the working tree, so "a checkout whose line endings change
   their bytes" or any later edit turns the binding red. The audit's sentence names the 623-625 comparison. A fix
   at 623-625 alone leaves that header read. Both are tests-side, neither file is a bound record
   (the bound paths are `docs/demo3/*`, `src/.../demo1b_github_transport.py`, `.planning/...` records; no `tests/*.py`
   is bound, MEASURED by walking both JSON files), so fixing both is permitted.
2. Existing assertions elsewhere also read the working-tree checkpoint:
   `test_run_request_record_binds_to_the_ruling_commit` (`:91`, `digest == sha256(g.CHECKPOINT_PATH.read_bytes())`),
   `test_the_record_is_judged_against_the_checkpoint_at_head` (`:102`, `at_head == g.CHECKPOINT_PATH.read_bytes()`),
   and `b"\r" not in raw` on the record JSON (`:73`). A CRLF checkout fails these regardless of the builder.
   Making them checkout-independent changes existing assertions: **a D38-17/D39-26 developer stop.** So D39-05 as
   worded can make the *builder* checkout-independent and no more. State this in the disposition row rather than
   claim the binding is fully checkout-independent.

## Q4. D39-01 / D39-06: seam list and import closure

**Tests-side `demo3_*` modules on disk: 28** (MEASURED `ls tests/demo3_*.py | wc -l`; all tracked):
`applicability_seam, counts_builder, criteria_builder, criteria_gate, degraded_matrix, design_builder,
design_gate, design_row_specs, evaluator_output_builder, field_measurement, fixture_content,
fixture_run_comparison_builder, fixture_run_corpus, fixture_run_driver, fixture_run_hygiene,
fixture_run_schema_builder, post_criteria_builder, ruling_builder, run_request_builder, run_request_draft,
run_request_endpoints, run_request_gate, run_request_imports, run_request_packet, run_request_ruling_builder,
schema_checks, synthetic_criteria, w1_builder` (each prefixed `demo3_`).

`TEST_ONLY_TOPS` (`tests/test_demo3_seam_isolation.py:43`): `demo3_applicability_seam`, `demo3_synthetic_criteria`,
`demo3_fixture_content`, `demo3_degraded_matrix`, `tests`. So **24 of 28 are not named**. No tests-side stem
collides with a `src/hayes_verify` file name (MEASURED), and no `src` file spells any of the 28 stems (MEASURED
`grep -rlw` over `src --include=*.py`: zero). `SEAM_MODULE_NAMES = TEST_ONLY_TOPS - {tests}` (`:138`) feeds
`name_spelling_problems`, so extending the set also widens the src-wide spelling sweep; it is clean today.

Signatures and locations:
- `import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]`,
  `tests/test_aa4_launcher_purity.py:104`. **Follows only `hayes_verify.*` first-party modules** (`:130`); a
  tests-side sibling imported by bare name is added to `tops` but never entered.
- `assert_pure(source: Path, module_name: str) -> None`, `:144`; `ALLOWED_IMPORTS = {"__future__","typing"}` (`:50`);
  `FORBIDDEN_CALLS` (`:51`).
- `test_launcher_import_closure_is_allowlisted()`, `:233` = `assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")`.
- `seam_reach_problems(sources: list[tuple[Path,str]], forbidden: frozenset[str] | None = None) -> list[str]`,
  `tests/test_demo3_seam_isolation.py:67`; default reads `TEST_ONLY_TOPS` at call time.
- `tests/test_demo3_fixture_run_launcher.py:284-286` also reads `seam_isolation.TEST_ONLY_TOPS`
  (`not tops & TEST_ONLY_TOPS`): extending the set is safe only if the launcher closure reaches none of the
  new names (INFERRED from `import_closure` semantics; verify by running that file once).

**D39-01 recommendation.** Literal reading ("fails when a module is missing from the banned set that the file
enforces") means the new test asserts `{stem of tests/demo3_*.py} <= TEST_ONLY_TOPS | {"tests"}`; it is red today
(24 missing) and green only after an additive edit of that one frozenset literal. That is an edit to an existing
test file but changes no assertion. Planner decision to surface: if the edit is judged a "pinned file" edit,
the alternative is a derived set in the new file (`TEST_ONLY_TOPS | stems_from_glob`) which closes the property
(no src module reaches any tests-side demo3 module) without touching `test_demo3_seam_isolation.py`, but then
the "hand-kept list" is bypassed, not fixed. Either way: (a) derive the module list by glob at run time, assert
`len == 28` floor to refuse vacuity; (b) negative control = plant a stem in a temp `src`-like file via
`seam_reach_problems(planted, forbidden=...)` and a removed-stem variant; (c) **any new tests-side helper this
phase adds must not start with `demo3_`**, or it enlarges the set the same test enforces.

**Phase 38 builders and their closure (D39-06), MEASURED** with a both-sides AST walk (tests-side bare names
and `hayes_verify.*`; function-local imports included). The seven: `demo3_run_request_builder` (3 files),
`_draft` (4), `_endpoints` (1), `_gate` (20), `_imports` (1), `_packet` (21), `_ruling_builder` (21).
The widest closure (packet and ruling builder, 21 files) reaches `aa4_run_record_sink.py`, `demo0_*` (4 modules),
`demo1a_*` (6), `demo1b_sealed_package.py`, `demo3_design_gate.py`, `demo3_field_measurement.py`,
`demo3_support_derivation.py`, `demo3_schema_checks.py`, `demo3_run_request_*`. Non-stdlib tops reached:
`jsonschema`, `referencing`, `yaml`. Stdlib tops include **`subprocess`** (`demo0_git_reader.py`,
`demo1a_git_reader.py`), `os`, `glob`, `sys`, `argparse`, `datetime`, `fnmatch`, `dataclasses`, `itertools`.
So the honest allowlist is **not** the launcher's `{__future__, typing}`: it must name `subprocess`, `os`,
`yaml`, `jsonschema`, `referencing` and the rest per module, and (because `import_closure` does not enter
tests-side siblings) needs its own walker, in the style of `tests/demo3_run_request_imports.py:_resolve`
(`:51`). Recommended shape: allowlist = a frozenset literal of exact tops per Phase 38 module (or one for the
closure) in the new test file; a planted `import socket`, `import urllib3`, `import ctypes`,
`__import__("socket")` in a non-root sibling and a package `__init__` each must be reported (those are the five
gaps of `38-REVIEW.md:111` CR38-W3 items 1-5). Reuse `import_closure` for the `hayes_verify.*` half only.

**The seven `38-SECURITY.md` rows closed on the denylist** (`38-SECURITY.md:264-292` row notes and `:218-220`
Finding 1; MEASURED): **T-38-10, T-38-19, T-38-27, T-38-43, T-38-66, T-38-89, T-38-94.** Their tests today:
`test_demo3_run_request_endpoints.py:192`, `test_demo3_run_request.py:474`, `test_demo3_run_request_draft.py:167`,
`test_demo3_run_request_gate.py:863`, `test_demo3_run_request_ruling_builder.py:587`,
`test_demo3_run_request_hygiene.py:518` (strict or non-strict `import_problems == []` plus planted `urllib`).
Superseding rows should name the new allowlist test (and keep the old tests as depth).

## Q5. D39-02: acquisition schema and entry output

- Schema: `docs/demo3/ACQUISITION_OUTPUT.schema.json` (MEASURED `find`; not under `schemas/`). `$id`
  `https://hayes-verify.example/demo3/acquisition_output.schema.json`; required root keys `classes, mode, module,
  run, schema_version`; `additionalProperties: false`. Built by `tests/demo2_schema_builder.py:29`.
  Already validated against `fx.clean_case()` outputs by `tests/test_demo3_fixture_content.py`
  (`_schema_errors`, `:63-67`, `SCHEMA_PATH` `:29`), which uses a JSON round trip first because the acquisition
  output holds tuples. **That is Phase 36 fixture content, not the Phase 37 entry's output** (this is the I4 gap).
- Entry: `src/hayes_verify/demo3_fixture_run.py`. `_acquire(manifest, rows)` (`:385`) returns
  `acquisition.acquire_six_class_evidence(...)`; `build_document` (`:509`) calls it, then `_refuse_unless(
  OBSERVATION_BINDING_BROKEN, ...)`, collectors, evaluators; validates the final document (`:324`
  `_document_valid`, `Draft202012Validator` at `:335`) but never the acquisition output.
- Ways to capture the output in a fixture without editing `src`: spy `acquisition.acquire_six_class_evidence`
  via the `monkeypatch` fixture parameter (precedent `tests/test_demo3_fixture_run_end_to_end.py:158-170`), then
  call `entry.build_document(fixture_directory=corpus.CLEAN_DIRECTORY, applicability_records=seam_records,
  repository_root=REPO_ROOT)` (driver helpers `seam_records()` / `real_records()` at
  `tests/demo3_fixture_run_driver.py:44/49`, corpus `demo3_fixture_run_corpus`). Seam records need no `../ems`.
- Helpers in `tests/demo3_schema_checks.py` (all MEASURED by `grep ^def`): `canonical_text`, `dict_node_paths`,
  `inject_at(document, path, key, value)`, `schema_object_nodes`, `open_object_problems`,
  `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems`, `cap_problems`. For the
  negative control use `inject_at` to add an undeclared key at the root and at a class entry (schema is closed)
  and assert `iter_errors` reports it; also assert `iter_errors` on the unmodified output is empty.
- Do not use `with ... as monkeypatch:`; take `monkeypatch` as a test parameter.
- Run for both fixtures if both exist in `demo3_fixture_run_corpus` (`CLEAN_DIRECTORY`, `MISMATCH_DIRECTORY`)
  so a mismatch-shaped output is also schema-valid.

## Q6. D39-07: callers of `demo1a_git_reader.py`

**Finding 2 evidence.** `ALLOWED_GIT_ENV_NAMES` (`src/hayes_verify/demo1a_git_reader.py:109-127`) is
`PATH, PATHEXT, SYSTEMROOT, SystemRoot, WINDIR, COMSPEC, TEMP, TMP, TMPDIR, HOME, USERPROFILE, HOMEDRIVE,
HOMEPATH, APPDATA, LOCALAPPDATA, PROGRAMDATA, LANG, LC_ALL`. `_git_env()` (`:251-262`) rebuilds the child env from
exactly these plus four fixed settings. `GIT_NO_REPLACE_OBJECTS` is not there, and `GIT_CONFIG_OVERRIDES`
(`:135-143`, seven `-c` entries) has no `core.useReplaceRefs`. MEASURED: `grep -rn "NO_REPLACE|replace-objects|
noreplace|no_replace|useReplaceRefs"` over `src tests scripts` finds nothing. So no caller can set the
no-replace environment; the first branch of D39-07 is unsatisfiable. `read_blob_bytes` (`:534`) is
`git cat-file blob <id>` and git applies `refs/replace/*` by default.

**Direct importers (MEASURED, `grep -rln demo1a_git_reader`):**
- `src/hayes_verify/demo2_*` and `demo3_*`: **none** import it. The only src module in the Phase 37 path that reads
  a blob through it is `src/hayes_verify/fixture_package_launcher.py` (not `demo2_`/`demo3_`-prefixed):
  `_authority_bytes_bound` (`:94-102`) reads `BOUND_AUTHORITY_BLOB` (`26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`)
  through `resolution.reader.read_blob_bytes` and compares `_git_blob_id(data) == BOUND_AUTHORITY_BLOB`.
  That is a blob-digest binding. It reaches the reader via `demo1a_applicability_resolution` (`:74`).
- Tests-side modules (`tests/demo3_*`): `demo3_criteria_builder.py:23` (`read_blob_bytes` `:161`),
  `demo3_field_measurement.py:30` (`resolve_head_commit` `:165`, `walk_blobs` `:171`, `read_blob_bytes` `:175`),
  `demo3_ruling_builder.py:21` (`:149`), `demo3_run_request_ruling_builder.py:27` (many calls `:251`, `:581-654`).
- Tests importing it: `test_demo3_criteria_gate, _criteria_ruling_record, _design_ruling_record, _expected_counts,
  _expected_counts_post_criteria, _fixture_run_goldens, _run_request, _run_request_endpoints, _run_request_gate,
  _run_request_ruling_builder, _run_request_ruling_record, _w1_request` (12). `demo2_*` tests only mention the
  module as a forbidden-import plant (`test_demo2_layer_confinement.py:117`, `test_demo2_seam_contracts.py:45`).
- None sets a no-replace environment (cannot). Which bind a digest: the ruling/criteria/design builders read a blob
  at a **named commit** and compare `sha256` to a recorded value (`_digest_problems` `:615`), the field
  measurement is bound by the pinned EMS commit plus blob ids; `walk_blobs` at the pin gives the blob id before
  `read_blob_bytes(blob_id)`. The planner must verify per module (INFERRED here, not run) that bytes are hashed
  before use; build the test as a table `module -> binding check name`.

**Recommended test (Phase 39):** (a) a pure function `caller_binds_blob(source_text) -> bool` that
requires, per listed caller, a recognisable comparison of the read bytes to a recorded digest or blob id
(recognise `hashlib.sha256(...)` or `_git_blob_id(...)` compared to a bound name), with the caller table derived
from `grep` of `demo1a_git_reader` imports across `src/hayes_verify/demo2_*|demo3_*|fixture_package_launcher`
and `tests/demo3_*`; (b) a planted replace-ref control: in a `tmp_path` scratch repo (`git init`, two blobs, `git
replace <orig> <other>` through a local scratch-git helper in the style of `tests/test_stream_mutation_proof.py:131
_scratch_git`), show `reader.read_blob_bytes(orig)` returns the substituted bytes and that the digest-binding
comparison refuses them, and that a caller shape with no comparison is reported by (a). The scratch helper needs
`subprocess`; **the confinement test only sweeps `aa4_`-prefixed files** (Q13), but the Phase 36/38 hygiene and
`tests/test_demo2_layer_confinement.py` sweeps and the credential sweep still apply: use a name not matching any
glob and keep planted strings free of token prefixes.
Honest limit to record: the guard is on callers, the reader itself stays unguarded (Deferred).

## Q7. D39-08: loopback flag, T-37-90, and the 22-12 pattern

CITED `37-SECURITY.md:252-261` (`## Unregistered Flags`): "`threat_flag: network-loopback` (SUM-10:146-150),
tests/test_demo3_fixture_run_seal.py and tests/test_demo3_fixture_run_launcher.py. No register row covers it.
T-37-107 covers only whether the share and symlink legs are observed, not the loopback itself; T-37-102 covers
writes outside `tmp_path`, not the share transport. What bounds it: the host is a literal `localhost` or
`127.0.0.1` (S:898, S:906, S:939, S:1036; L:671) ... `tests/aa4_suite_netblock.py` and
`tests/test_aa4_suite_offline.py` bound the Python socket and import channels but cannot see an OS-level SMB
access to the loopback, so the executable bound is the literal host in those tests only. No test asserts that the
host stays loopback."
MEASURED hosts: `test_demo3_fixture_run_seal.py:898,906,919,939,1036` and `test_demo3_fixture_run_launcher.py:671`
(`host: str = "localhost"` defaults; `"127.0.0.1"` at `:939`).

T-37-90 row (`37-SECURITY.md:152`, plan row `37-09-PLAN.md:298`): `test_the_existing_layer_hygiene_module_is_untouched_by_phase_37`
(`tests/test_demo3_fixture_run_file_hygiene.py:315`) "only checks that the four existing sweep modules exist and are
not in the Phase 37 file list. It would not fail if one were edited" (`37-SECURITY.md:188-193`). The four files:
`tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_offline.py`, `tests/test_aa4_run_record_sink.py`,
`tests/test_demo3_layer_hygiene.py`; baseline `0f6c249522~1` (`0f6c249522905d32693e13e3340a49b24de2f599`).
MEASURED today: `git diff --quiet 0f6c249522~1 HEAD -- <the four>` exits 0.

**Superseding rows needing new tests (name them in the Phase 39 `<threat_model>`):**
- Loopback: new test that parses both files' `host` defaults and share-spelling call sites with `ast` and asserts
  every literal host is in `{"localhost","127.0.0.1"}`, with a planted `host="10.0.0.5"` control (in-memory source
  text). That is the missing "host stays loopback" assertion.
- T-37-90: new test comparing the git blob ids of the four files at `0f6c249522~1` to the working tree / HEAD blob
  ids (use `reader.blob_at_commit` + `read_blob_bytes` like the builders, so no `git diff` subprocess), with a
  planted one-byte change control. Resolve `0f6c249522~1` to a full sha first: **`git rev-parse` may be needed
  at planning time; a literal 40-char baseline sha is better than `~1` in a test.** Ancestry check by
  `git rev-list HEAD | grep -cx <full sha>` (the guard denies `git merge-base`); MEASURED example: `19dcf96036` full
  sha `19dcf96036dfd15471d32175230a0ed7ea57df83` count `1`.

**22-12 pattern** (`.planning/phases/22-ems-classification-applicability-resolution/22-12-PLAN.md`; the same
shape appears at `27-21-PLAN.md:565`, T-27-148): a new threat row in the new plan's register whose text says
"This row supersedes W-3 of `27-SECURITY.md` as it bears on T-27-88 and T-27-117; `27-SECURITY.md` itself is not
edited, and a later audit re-reads it", `mitigate`, with the enforcing test names (file::function) in the
Mitigation Plan cell and, for a new test, "created in Task N". Rows for D39-06 (seven T-38 ids) and D39-08
(loopback, T-37-90) follow this exactly. Parse `<threat_model>` from the **last** block of each plan and assert
the row count (memory: first-match audits read 0).

## Q8. D39-04: how the request cites CLAUDE.md, and a digest that survives appends

CITED `docs/demo3/RUN_AUTHORIZATION_REQUEST.json:575-578`:
```json
"scope_amendment": {
  "path": "CLAUDE.md",
  "section": "Scope amendment -- v4.1 DEMO-1B one-run acceptance"
}
```
plus `:557` "CLAUDE.md Section Scope governs unamended" and `:554`. **Note: the request spells the section with
ASCII `--`; the heading in CLAUDE.md is `## Scope amendment — v4.1 DEMO-1B one-run acceptance` (U+2014).** The
test must normalise (or compare after `replace("—","--")`) and must not edit the request.

MEASURED heading and span today: `CLAUDE.md:153` through EOF `:177` (25 lines); it is the **last** section. Byte
offset of the heading `7647`, section length `1830` bytes, sha256 of those bytes
`dc46a693d4548420e862b335f0b13bbaf28e2d80964a38125e7eb32e06746927`; whole file `9477` bytes, sha256
`615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`, ends with a single `\n`, no CR, LF in index
and worktree. Headings at `^## ` (MEASURED `\n## ` count 5): Threat models, Environment invariants, Scope,
Critical anti-patterns, Scope amendment. CLAUDE.md last changed at `de26f2aedd` (2026-09-27); `git diff --quiet
19dcf96036 HEAD -- CLAUDE.md` exits 0, so "unchanged since 19dcf96036" in the audit is true but understates it.

**Recommended digest that survives appended sections.** Existing precedent already in the tree:
`draft.claude_prefix_problems` (`tests/demo3_run_request_draft.py:248`) pins the first `CLAUDE_PREFIX_LENGTH =
9477` bytes (the whole file today) by sha256 and passes appended bytes; the CR38R3-W3 test relies on it. D39-04
should be the **section-scoped** form of that idea: locate the section by its heading (match the prefix
`## Scope amendment` and normalise the dash), end it at the next line starting `## ` or EOF, strip trailing
newlines, and pin `(sha256, byte length)` of that slice. Because it is bounded by the next `## ` heading, an
adopted amendment appended as a new `## ` section later leaves the pinned slice's bytes unchanged. Add three
legs: unchanged file passes; an appended `\n## Next section\n...` passes; a one-byte edit inside the section, a
removed heading, and a duplicate heading each fail. State the one case it does not cover (text appended without a
heading would extend the last section and fail: that is intended). Compute the pin from the committed blob at
`de26f2aedd` (and assert that commit is in history by `git rev-list HEAD | grep -cx`) rather than from a
literal copied by hand.

## Q9. D39-12..16: suite manifest, partition test, tools, procedure

MEASURED `tests/suite_shards.json`: keys `manifest_version`(1), `measured`(true), `unsharded_collected`(4995),
`shards`(list of 3). Shards: `shard-1` 69 files, collected 1985, seconds 2375.44; `shard-2` 86, 1443, 2321.62;
`shard-3` 77, 1567, 2423.84. Files total 232, all unique, equals the 232 `tests/test_*.py` on disk.
Audit-reported (INFERRED, collect-only not re-run: a whole-tree collect exceeds the one-minute rule):
collected today 2138 / 2214 / 2543 = 6895; Phase 38 close seconds 5186.14 / 4663.40 / 4710.80
(`38-SUITE-RUN.md:18-20`, 6880 passed + 11 failed + 1 skipped = 6892 at `5043876838`).

`tests/test_suite_shard_partition.py` (499 lines; `CEILING_SECONDS = 3600` at `:30`) asserts: manifest shape and
three shards named `shard-1..3` (`:320`); every `tests/test_*.py` file assigned to exactly one shard, each list
sorted and unique, none listed-but-absent (`partition_problems :118`, `:338`); the discovery rule matches
`pyproject` (`:368`); recorded `collected` sum equals `unsharded_collected` **and each shard's collected >= the AST
floor** (`count_problems :180`, `:392`); each recorded shard seconds in (0, 3600) (`ceiling_problems :141`, `:407`);
tool behaviours (`:419-463`); the documented shard commands use the bound interpreter and no selection flags
(`:487`).

**Hazard (MEASURED): AST-floor headroom per shard** (distinct `test_*` function names, parametrization not
counted): shard-1 recorded 1985 vs floor 1425 (headroom 560); **shard-2 1443 vs 1404 (headroom 39)**; shard-3
1567 vs 1110 (457). Phase 38 put nine files in shard 2 and consumed the headroom. **Assign all Phase 39 test
files to shard 1 or 3**; more than 39 new distinct test names in shard 2 would fail
`test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` and cannot be fixed without editing recorded
`collected` (D39-12 forbids). Keep shard lists sorted (the partition test requires it). New shard time: tests of
this phase are mostly fast (the D39-03-style git-rebuild tests take about 15 s each); shard 1 and 3 are the
shorter ones in seconds but all three exceed 3600 s, so any placement keeps them over.

`scripts/suite_shard_tools.py` can parse (MEASURED `grep ^def`): `assign` (`:82`, longest-first), `file_seconds_from_xml`
(`:94`), `parse_run_output(text)` (`:121`, needs a `short test summary info` block and a final summary line;
returns per-status id sets, `counts`, `seconds`; refuses cut-off runs), `compare(baseline_text, shard_texts,
expected_failed=KNOWN_FAILED_IDS)` (`:171`, **needs an unsharded baseline text**; D39-16 means there is none),
`collection_partition_problems` (`:221`); subcommands `assign`, `summarize --run <file>` (prints
`{"counts":..., "seconds":...}`), `compare`, `collect-check`. `KNOWN_FAILED_IDS` has **nine** ids
(`:17-56`, the long-known nine); the two S13 timeouts are not in it. So a shard-only comparison to "the
known-failure ids" must be written in the new test or record: nine from the tool plus the two named
`test_demo0_terminal_determinism.py` ids (`38-SUITE-RUN.md:55-61`). Use `summarize` per shard to build the record.

**Untracked manifest files (MEASURED, `git ls-files` against the manifest): 13**, all Wave 2D:
`tests/test_dependency_supply_chain_family.py, test_documentation_governance_family.py, test_evaluator_registry.py,
test_github_branch_policy_family.py, test_github_security_monitoring_family.py,
test_github_workflow_ci_ctrl030_ctrl039.py, test_github_workflow_ci_family.py, test_release_integrity_family.py,
test_repository_filesystem_ctrl011_ctrl017.py, test_repository_filesystem_family.py,
test_repository_filesystem_registry_promotion.py, test_test_quality_ctrl026_ctrl032_ctrl060.py,
test_test_quality_family.py`. The D39-15 test must compute the set with a read-only `git ls-files` (as
`tests/test_lint_line_length_regression.py` does: `-z`, 30 s timeout, rebuilt env, drop `GIT_*`; that file's
`_git_ls_files` is the precedent) or with the reader's tree walk, pin the exact 13, and add a planted control
(a manifest copy with a tracked file renamed, expected set changes). Failure mode: committing one of the 13
makes this test red by design; the message should say "update the pin deliberately".

**The three shard commands** (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:92-101`): print the file list
`./.venv/Scripts/python.exe -c "import json; m=json.load(open('tests/suite_shards.json')); print(' '.join(m['shards'][N]['files']))"`,
then for shard N=1,2,3 serially, in the background, 7200000 ms timeout:
`./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SP/shard-N.xml" -p tests.aa4_suite_netblock <FILES> > "$SP/shard-N.txt" 2>&1`.
Preconditions (`:24-27`): process count `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0; `git status --porcelain
| wc -l` recorded as N0; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?`;
`.pytest-temp` has no dangling link; no `--basetemp`. Collection check: `--collect-only -q` whole and per shard
then `suite_shard_tools.py collect-check` (`:78-82`). Compare (`:110`) needs a baseline: not applicable (D39-16).

## Q10. D39-19: already-ruled items, sources and verbatim text

| Item | Source file and location | Commit holding it | Verbatim answer | Notes |
|------|--------------------------|-------------------|-----------------|-------|
| CARRIED_RESHARD | `38-CHECKPOINT-RUN-REQUEST-GATE.md:101-113` | R `d667f67bda` | "Let stand" | question text `:105` |
| CARRIED_CODE | same `:115-127` | R | "Let stand" | = TD37-08 |
| CARRIED_CRLF | same `:129-141` | R | "Let stand" | 37-07 decision |
| CARRIED_WARNINGS | same `:143-155`; names CR37-W1..W6, W8 | R | "Let stand" | CR37-W7 closed by 38-01 `a20fab42f4` |
| CARRIED_REPAIR | same `:157-` | R | "Let stand" | commit `5436f413a3` |
| CR37G-W1 Windows-only | `37-EXECUTION-RULINGS.md:41-55` (E4) | find with `git log -S"carry W1 as Windows-only"` (not run) | "fix W2 now, carry W1 as Windows-only" | typed free text, not an AskUserQuestion; the file says so at `:3-6` |
| In-memory disarm substitution | the verbatim is in committed `38-VERIFICATION.md:92` (disclosure 1) and `.planning/STATE.md` (earliest commit `565dd1c750`); the session transcript is not in the tree | `0904fcc2e7` (38-VERIFICATION), `565dd1c750` (STATE.md) | "leave it as is, keep going" | `git log -S` earliest is `565dd1c750` (MEASURED); a test can match the quoted string to those bytes only |
| 11 known failures | two S13 timeouts: `34-SUITE-RUN.md:41-46` (also `34-VERIFICATION.md:67`, `34-08-SUMMARY.md:42`, `34-REVIEW-DISPOSITION.md:31`) | `f7ceef3b58` (2026-10-05) | "Record and continue (Recommended)" | **covers the two S13 only.** The nine long-known: listed in `32-VERIFICATION.md`/`32-RESEARCH.md` per `33-CONTEXT.md:119`; I found **no developer ruling quote for the nine** |
| CR34-01..13 | `34-REVIEW-DISPOSITION.md:6-10` | `f7ceef3b58` | "ok, carry them as debt and finish" | |
| Phase 35 findings | `35-GAP-RULINGS.md:51-70` (R35-G4: "Gap-close all 4 Warnings (Recommended)"), `:89-108` (R35-G6: "Gap-close W1-W3 (Recommended)") | `git log` on that file (not run) | the quoted selections | the carry of the Infos is stated in the "Scope boundary" paragraphs `:68-70`, `:106-108` |
| CR-33-01..06, IN-01/02 | `33-REVIEW-DISPOSITION.md:7-9` | `b3940170eb` (2026-10-04) | none verbatim: a standing ruling stated by the orchestrator, "extended to Phase 33 on 2026-10-04" | **see Q1 TD33-06; not in D39-19's list** |

Do **not** cite `35-GAP-RULINGS.md:87` for the known failures: that line is R35-G5 ("Record and continue
(Recommended)" about a 35-09 disarm killed by a different node, given 2026-10-06). `37-SECURITY.md:195` cites it
for the timeouts; that reads as a mis-reference (INFERRED, not a claim about the ruling itself).

**Test design (D39-19):** a table in the disposition record or a sidecar JSON of `(file, commit, quoted_text)`;
the test asserts (a) `git rev-list HEAD | grep -cx <full sha>` equivalent through the reader
(`reader.is_ancestor(commit, head)`) for each cited commit, resolving short shas to full ones from the reader, not
with `git merge-base` (denied); (b) `quoted_text in blob_bytes_at(commit, file).decode()` for each (blob at the
cited commit, not the working tree, so line endings cannot matter); (c) a planted altered quote and a planted
non-ancestor commit are each refused. Where a verbatim answer cannot be located (the nine, the in-memory
disarm original), the record must say "not found" and the row cannot be `ruled`.

## Q11. D39-21: the seven orchestrator decisions (CITED `38-VERIFICATION.md:95-102`, disclosure 4)

"Orchestrator decisions made without a developer instruction:"
1. "The 38-01 writer-halt test was corrected to plant the stop alone (d132440435)."
2. "The OWNER option description was reworded off an authorizing term (f6c99fef04)."
3. "The packet lists the carried Warnings by id only."
4. "CR38-W8 was left unfixed because a fix would force a change to an existing assertion."
5. "Free-text choices (adopt with edits, another target or SHA, overrule) were given under Other rather than as labels."
6. "List B is shown in three labelled groups as an interpretation of D38-10."
7. "The CARRIED_WARNINGS question names seven Warnings because 38-01 closes CR37-W7."

Overlaps to surface: item 7 is the framing of a question the gate already ruled ("Let stand",
`38-CHECKPOINT...:143-155`, whose text states the same fact); item 4 is also the CR38-W8 member of TD38-06; items
5 and 1 or 2 touch gate mechanics. D39-21 forbids re-opening a gate answer, so the single question must say it
asks only whether the decisions stand. The question text should be pinned by test to these seven strings (read
from the blob of `38-VERIFICATION.md` at `0904fcc2e7`).

## Q12. D39-22: the four stale statements, and the byte-unchanged check

| Stale statement | Where | Current truth to state |
|-----------------|-------|------------------------|
| `38-VERIFICATION.md` disclosure 8 | `38-VERIFICATION.md:106` "`38-VALIDATION.md` is still `status: draft` ... No `38-SECURITY.md` exists yet" | both exist: `38-SECURITY.md` (122/122 closed), `38-VALIDATION.md` validated 2026-10-12, compliant (audit table row 38) |
| missing fingerprint | `36-VERIFICATION.md:8` (`fingerprint: omitted -- ... helper unavailable`) and `:78` | state that no fingerprint exists; do not recompute by hand |
| unticked latency box | `34-VALIDATION.md:88` `- [ ] Feedback latency < 60s` (also `:27`, `:36`, `:92`, `:128`) | the eight Phase 34 files take about 650 s (audit); the box is correctly unticked |
| SUMMARY frontmatter | see below | state the facts |

SUMMARY frontmatter facts (MEASURED by script over `.planning/phases/3[3-8]-*/3?-??-SUMMARY.md`): **63** SUMMARY
files; **17** carry neither `requirements:` nor `requirements-completed:`: `33-02, 33-03, 35-11, 35-12, 36-01..36-08,
38-05..38-09`; **2** carry an empty list: `37-10, 38-10` (`requirements-completed: []`); 33 use `requirements:`,
13 use `requirements-completed:`, 31 files above are the rest. This reproduces the audit's counts exactly.
Also stale per `38-VERIFICATION.md:107` (disclosure 9: STATE/ROADMAP showed Phase 38 executing 9 of 11): the
tracking was later written (`0904fcc2e7`); STATE.md `:112` is current. Audit item TDMS-02 is therefore
already true-to-fix.

**Shipped record paths for the `git diff --quiet` check (MEASURED):** `git ls-files '.planning/phases/3[3-8]-*'`
returns **210** tracked files, all `.md` (33: 15, 34: 29, 35: 40, 36: 55, 37: 34, 38: 37), plus `35-UAT.md` untracked
(becomes tracked by D39-23, after which it must also stay unchanged). Pathspec form:
`git diff --quiet <BASE> HEAD -- ':(glob).planning/phases/33-*/**' ':(glob).planning/phases/34-*/**' ... 38-*`
with `BASE` a literal full sha: HEAD at research time is `44f6e140b5` (full sha to be taken from
`git rev-parse 44f6e140b5`; D39-24 adds the audit commit after it, which is outside these paths). Also cover:
`docs/demo3/RUN_REQUEST_RULING_RECORD.json`, `.schema.json`, `docs/demo3/RUN_AUTHORIZATION_REQUEST.json`,
`src/hayes_verify/demo1a_git_reader.py`, `CLAUDE.md`, the goldens `docs/demo3/FIXTURE_RUN_*.json`, `.gitignore`,
`pyproject.toml`. For `tests/suite_shards.json` the *recorded figures* must be unchanged while `files` lists
change, so the check cannot be a plain `git diff --quiet`: write it as a test comparing the parsed `measured`,
`unsharded_collected` and per-shard `collected`/`seconds` to the blob at `BASE`. **Note: success criterion 1
literally says `git diff --quiet` shows the manifest's recorded figures unchanged; as worded it would fail once
the new test files are added to the `files` lists (D39 Orchestrator note). Reword in the plan.**

## Q13. Pins: what a new Phase 39 test file must do

| Pin (test node) | Rule | What new files must do |
|-----------------|------|------------------------|
| Partition: `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` and `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | every `tests/test_*.py` listed once, sorted; per-shard recorded collected >= AST floor | add each new file to shard 1 or 3's sorted `files`; never shard 2 (headroom 39); do not touch figures |
| Line length: `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` (`:555`), `::test_the_irreducible_line_exemptions_are_still_load_bearing` (`:628`), `::test_the_swept_surfaces_contain_no_tab_or_wide_character` (`:953`); `pyproject.toml:30 line-length = 100`, `extend-select = ["E501"]` | tracked `src/` and `tests/` `.py`; the carve-out is a pinned set of single-token over-length lines | keep every line <= 100 columns, no tabs, no wide characters; no long unsplittable string literal (that is the memory's "ruff-clean is not the contract"); commit the file before judging GREEN (the sweep uses `git ls-files`) |
| No `with ... as monkeypatch:` (`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, `:1196`) | v4.1 consumption-record sweep over every test source | take `monkeypatch` as a function parameter only. **Also: a string constant containing `AUDIT.md` or `CONSUMPTION.json` outside the two measured homes fails rule (q) (`:891-898`, fragments `:669-670`, homes `:672-680`).** `v5.0-MILESTONE-AUDIT.md` contains `AUDIT.md`: spell it as `"MILESTONE-" + "AUDIT" + ".md"` (separate constants) or search by `"MILESTONE-AUDIT"` without `.md`; likewise do not write the run-module name `demo1b_run` |
| Network-import confinement: `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` (`:559`) | exact-dict equality over **`aa4_`/`test_aa4_` files only** (`_is_aa4_suite_member :524`) | new `test_demo3_debt_*` files are outside its surface; do not name any file `aa4_*`/`test_aa4_*`. `subprocess` in a new test is not caught by this node, but the Phase 38/37/36 sweeps and the Phase 38 file hygiene (below) still apply to their own lists |
| SEC-23-01 outside-glob tripwire: `tests/test_demo1a_profile_boundaries.py:1023-1048` (widened routing sweep over every `src/hayes_verify` module) | only `src` modules | no new `src` module is planned; if added, pre-register per CONTEXT |
| Phase 38 hygiene: `tests/test_demo3_run_request_hygiene.py::test_the_phase_38_file_list_is_complete` (`:178`) globs `docs/demo3/RUN_*`, `tests/demo3_run_request_*.py`, `tests/test_demo3_run_request_*.py`, `tests/test_demo3_live_reachable_rule.py`, `tests/test_demo3_run_request.py` (`:73-81`) and must equal the 21+3 listed files | a new file matching those globs breaks it | **never** name a new file `*run_request*` (that includes a debt test about the ruling builder) or add `docs/demo3/RUN_*` |
| Phase 37 collision: `::test_no_phase_38_file_matches_a_phase_37_discovery_glob` (`:215`) and `tests/test_demo3_fixture_run_file_hygiene.py` `DISCOVERY_PATTERNS` (`:56-63`) | globs `tests/demo3_fixture_run_*.py`, `tests/test_demo3_fixture_run_*.py`, `docs/demo3/FIXTURE_RUN_*`, `tests/demo3_run_fixtures/**/*` | avoid `fixture_run` in new names |
| Phase 35 sweep: `tests/test_demo2_layer_confinement.py:172-174` globs `src/demo2_*.py`, `tests/demo2_*.py`, `tests/test_demo2_*.py`, `tests/fixtures/demo2/**` | discovery-token and bare-word sweeps | never name a new file `demo2_*`; avoid the bare banned word and discovery tokens (see `DISCOVERY_TOKENS`, `BARE_WORD` in that file) in prose and strings |
| Phase 36 hygiene: `tests/test_demo3_layer_hygiene.py` (explicit stem lists, `:28-60`) | lists, not globs | new files are not swept; do not edit it (T-37-90) |
| Credential sweep: `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` (`:351`); `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` (`:342`) | repository-wide, tracked and untracked, including `.planning/` | no token prefixes or PEM-shaped text in tests or records; build planted tokens from fragments |
| `tests/test_aa4_run_record_sink.py` (`evidence/`), `tests/test_demo1a_reconciliation.py` (`.gitignore`) | pinned population paths | write nothing under `evidence/`; never edit `.gitignore`; use `tmp_path` outside the repo |
| Ruling-record tests, goldens, replay, `test_demo3_fixture_run_comparison.py`, `test_demo3_module_surface.py`, `test_demo3_w1_reach.py` | bytes of bound docs | no edit to `docs/demo3/*` |

Also: `pytest`'s fixed basetemp collides across sessions (memory), so only one pytest process at a time. In
`tests/` there is no `conftest.py` and no `tests/__init__.py` (CONTEXT; D5-16 forbids adding one), so import siblings
as bare module names the way the existing files do (`import demo3_schema_checks as checks`).

## Q14. Ordering: is "measurement record and its test after the close run" workable?

**Yes, with one rule.** Inventory of what could break it:

- The close run is the three-shard run over the committed tree. A test file that reads the sibling record and
  exists in that tree would **fail during the close run** (record absent). Therefore the new measurement test
  file, the record, and its manifest assignment must **not** be in the tree the close run measures. They land in
  one commit after the run. No existing pin forbids this: the partition test is satisfied by the commit that adds
  the test file and its manifest row together; the manifest's recorded figures stay untouched (D39-12); the
  shard-2 headroom is moot if the file goes to shard 1 or 3.
- Consequences to state in the record: the measured tree (`<run commit>`) differs from the final tree by the record,
  the test and a manifest `files` row. The record binds the **run commit**, and its test checks that commit is an
  ancestor of HEAD (reader `is_ancestor`; ancestry by `git rev-list HEAD | grep -cx` form), not that it equals
  HEAD. The test file must be run once on its own (short) before it is committed.
- The disposition-record test, ruling-citation test and all D39-01/02/04/06/07/08 tests do not need the run, so
  they are in the measured tree and run during it. They must therefore pass at the close-run commit, which also
  means the disposition record (incl. the checkpoint's verbatim answers) must exist before the close run. The
  order in CONTEXT already gives that.
- `35-UAT.md` and the audit are committed first; the **disposition coverage test must name the audit file by
  exact path** (assembled from fragments, Q13), not a glob: the re-audit later adds a second `*MILESTONE-AUDIT*`
  file and a glob would pick it up.
- Re-audit check (D39-25 "may not contain an item absent from the record"): a test over the re-audit file cannot
  exist before the re-audit and a test that skips when its input is absent is vacuous. Plan it as a named
  command or as a test added in the same commit as the re-audit file, after the close run. Same rule as above.
- The close run itself includes the "11 known failures": the comparison is to nine tool ids plus the two S13
  ids (Q9), and the Phase 39 tests add no expected failure. Run the three shards serially and in the
  background (7200000 ms), N0 recorded before, process count 0, `.pytest-temp` walked.
- Risk: any file edit between launch of shard 1 and the end of shard 3 invalidates the measured commit
  (38-SUITE-RUN.md states "No repository file was edited between ..."). Tracking writes (STATE/ROADMAP/
  REQUIREMENTS) are not under the sweeps listed above, but keep them for after the run.

## Architecture Patterns

### System flow (conceptual)
```
committed audit (43 items) --census--> disposition record rows TD33-01..TDMS-04
        |                                   |           |            |
   D39-19 cited rulings              closed-by-test   superseded    checkpoint questions (groups)
   (file, commit, quote)             (named node)     statements    (ids named in question text)
        |                                   |           |            |
        +---------------> coverage test: each audit id exactly once, state in {closed, ruled, NOT YET RULED}
                                            |
 fix plans (tests only + one builder edit) -+--> superseding threat rows (Phase 39 plans' <threat_model>)
                                            |
 close run (3 serial shards) --> sibling measurement record + test (after the run) --> re-audit file
```

### Recommended structure (names are discretionary; these avoid every discovery glob in Q13)
```
tests/test_demo3_debt_seam_and_schema.py     # D39-01, D39-02            -> shard 1 or 3
tests/test_demo3_debt_closure_allowlist.py   # D39-06, D39-07, D39-08    -> shard 1 or 3
tests/test_demo3_debt_records.py             # D39-04, D39-19, D39-22, D39-25, D39-15 -> shard 1 or 3
tests/test_demo3_debt_suite_measurement.py   # D39-14 (created after the close run, with the record)
.planning/phases/39-address-tech-debt-33-38/39-DISPOSITION.md  (or .json + rendered view)
.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md  (verbatim, committed alone)
.planning/phases/39-address-tech-debt-33-38/39-HANDOFF-CR38R3-W3.md
sibling measurement record: e.g. .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json (discretion)
```
Helper modules, if any, must not start with `demo3_` (Q4 caveat c) and must not start with `demo2_`/`aa4_`.

### Anti-patterns
- On-disk disarm legs (runtime classifier refuses them): use in-memory `test_<rule>_is_load_bearing`; a moved
  module or an ImportError is not a RED.
- Judging a gate from a piped pytest exit code; synthesizing TAP for the `tdd-red-evidence` gate.
- Writing a record with `heredoc`; use the Write tool. Do not run any `state.*`, `roadmap.*`, `requirements.*`,
  `phase.*` helper; edit tracking by hand and by bytes (ROADMAP CRLF, REQUIREMENTS LF).
- Parsing a plan's `<threat_model>` from the first match (memory); asserting row count is the guard.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Allowlisted import closure | a new first-party walker for the `hayes_verify` half | `import_closure` (`test_aa4_launcher_purity.py:104`) | already handles aliases, function-local, `from X import Y` submodules, fails closed on unresolvable tops |
| Tests-side sibling walk | a regex scan | the `_targets` / `_resolve` shape of `tests/demo3_run_request_imports.py:25-57` (AST, by path) | handles relative imports and `hayes_verify.X` paths |
| Reading blobs at a commit | `git show` subprocess | `reader.read_blob_bytes` + `blob_at_commit` (`tests/demo3_*_builder.py` `blob_bytes_at`) | the certified read path; no mutating verb |
| Ancestry | `git merge-base` (denied by the guard) | `reader.is_ancestor(a, b, repository_root=)` | exists, certified |
| Closed-schema negative controls | ad-hoc dict surgery | `demo3_schema_checks.inject_at`, `open_object_problems` | existing controls |
| Shard run summary | hand-reading pytest output | `suite_shard_tools.parse_run_output` / `summarize` | refuses a cut-off run |
| CRLF/LF control for D39-05 | reading the working tree | synthesize from the blob as 27-21 did | checkout-independent |

## Common Pitfalls

1. **`AUDIT.md` literal in a test file** (Q13): fails `test_no_test_writes_the_real_consumption_record` only in the
   full suite. Check with the node by itself before commit: `./.venv/Scripts/python.exe -m pytest -q -p
   tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`
   (runtime not measured here; run in the background).
2. **Shard 2 AST-floor headroom 39** (Q9).
3. **Glob collisions with Phase 36/37/38 hygiene** (Q13): `run_request`, `fixture_run`, `demo2_`, `aa4_`.
4. **The CLAUDE.md em dash vs the request's `--`** (Q8).
5. **Editing a file that is shape-checked**: `tests/demo3_run_request_*.py` are in `PHASE_38_FILES`; their LF-only,
   no-tab, <= 100 column shape (`_one_file_shape_holds`, `:133-140`) must hold after the D39-05 edit.
6. **Bound-byte stop**: after D39-05, `RUN_REQUEST_RULING_RECORD.json` sha256 must still be
   `38074b89...49bf0`; check by command before committing.
7. **Hand-kept id lists**: the coverage test must derive audit ids from the committed audit's YAML, not repeat
   them; assert the 43 count and order, and refuse a duplicate.
8. **Whole-repo walkers and leftovers**: a dangling junction in `.pytest-temp` failed six gap-matrix tests only in the
   full suite (memory). Check temp leftovers before the close run.
9. **Checkpoint integrity**: the checkpoint record is written only from the orchestrator's AskUserQuestion results;
   an executor that reaches the task stops. The group question text must name every id (test: for each group,
   the ids in the question equal the disposition rows assigned to that group). Never characterise the
   GATE-02 record as suspect, never re-rule it, never touch `02-06-SUMMARY.md § Task 2 — Checkpoint Status`.
10. **Guard hook**: bare `python`, `git checkout --`, `git merge-base`, `--basetemp`, concurrent pytest, and the
    tracking helpers are denied. Substitute `./.venv/Scripts/python.exe` for the workflow's default test command.
11. **D39-05 scope trap** (Q3): do not claim full checkout-independence.
12. **D39-07 scope trap** (Q6): do not write a test asserting a no-replace environment exists.

## Code Examples

Section-scoped digest that survives appended sections (pattern; names are placeholders):

```python
# Source: modelled on tests/demo3_run_request_draft.py:248 claude_prefix_problems
import hashlib

HEADING_PREFIX = "## Scope amendment"

def scope_amendment_slice(claude_bytes: bytes) -> bytes:
    text = claude_bytes.decode("utf-8")
    starts = [i for i in range(len(text)) if text.startswith("\n" + HEADING_PREFIX, i)]
    assert len(starts) == 1, "exactly one amendment heading"          # duplicate => refuse
    begin = starts[0] + 1
    nxt = text.find("\n## ", begin)
    end = len(text) if nxt == -1 else nxt
    return text[begin:end].rstrip("\n").encode("utf-8") + b"\n"

def section_problems(claude_bytes: bytes, expected_len: int, expected_sha: str) -> list[str]:
    body = scope_amendment_slice(claude_bytes)
    if len(body) != expected_len or hashlib.sha256(body).hexdigest() != expected_sha:
        return ["the cited Scope amendment section differs from the pinned bytes"]
    return []
```
Legs: the real file passes; `claude + b"\n## Next\nx\n"` passes; one changed byte inside, a deleted heading and a
duplicated heading fail. (Pin values come from the blob at `de26f2aedd`, not typed by hand.)

Allowlisted closure with a planted control (pattern for D39-06):

```python
# Source: shape of tests/test_aa4_launcher_purity.py:144 assert_pure; widened to name the exact tops
def closure_tops(module_path, repo_root):   # both tests-side and hayes_verify.* siblings, by file path
    ...   # AST walk like tests/demo3_run_request_imports.py:_targets/_resolve; include function-local imports

ALLOWED = {"demo3_run_request_ruling_builder": frozenset({...exact measured tops...})}
def allowlist_problems(tops, allowed): return sorted(tops - allowed)
# negative control: write tmp sibling with `import urllib3`, `__import__("socket")` (non-root), and a package
# __init__ importing `ctypes`; each must produce a problem.
```

## State of the Art

| Old approach | Current approach | Where | Impact |
|--------------|------------------|-------|--------|
| On-disk disarm, then restore | in-memory `test_<rule>_is_load_bearing` (exec of source with a limb removed, `_history_without`) | `tests/test_demo3_run_request_ruling_record.py:299` | the accepted RED technique here |
| denylist of network heads | allowlist closure (this phase) | `tests/demo3_run_request_imports.py:13` is the denylist | CR38-W3 |
| in-place edit of an earlier phase's record | superseding row / statement | 22-12, 27-21 | `38-SECURITY.md`, `37-SECURITY.md` stay byte-unchanged |

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | pytest version 8.4.2 (from cached pyc names, not `pytest --version`) | Standard Stack | trivial |
| A2 | Per-module "binds a blob digest" classification for the tests-side callers (Q6) was read from call sites, not exercised | Q6 | a caller may hash after use; the table must be verified at plan time |
| A3 | Extending `TEST_ONLY_TOPS` by the 24 names leaves `test_demo3_fixture_run_launcher.py:284-286` green | Q4 | one existing test could fail and force an assertion change (developer stop); run that file once before committing the edit |
| A4 | Whole-tree collect counts (2138/2214/2543) are the audit's, not re-measured | Q9 | stale figure in the record; the close run's collect-check supplies the real one |
| A5 | The original verbatim of "leave it as is, keep going" exists in no committed file earlier than `565dd1c750` | Q10 | a citation test would bind to a relayed copy, which the record must say |
| A6 | The Phase 35 R35-G8 / CR35R4 findings and CR35R2-I2 are carried under R35-G8/G4 though the audit item does not list them | Q1 | disposition row ids list may under-cover; see Open Question 3 |

## Open Questions (RESOLVED for planning by the orchestrator's readings, 2026-10-12; none is a developer ruling)

1. **D39-07 as worded cannot be satisfied (Finding 2).** Recommendation: plan the test around "binds its blob
   digest" and the planted replace ref only; record in the superseding statement that the no-replace branch is
   impossible without editing the certified reader (Deferred). This is the planner surfacing a contradiction
   with a locked decision's wording; it does not change the locked intent. RESOLVED: plan 39-04 tests the digest branch only and states the limit.
2. **D39-05 scope (Finding 3).** Does the developer want the header-sha working-tree read (builder `:212` path,
   `gate.py:978-980`) fixed too? It is tests-side and unbound, so it is permitted; the existing working-tree
   assertions in the pinned ruling-record test are not fixable without a developer stop. Recommendation: fix 623-625
   and `_skeleton_header` (both RED-first), disclose the remaining existing assertions in the disposition row. RESOLVED: plan 39-05 fixes both; the untouched assertions are row TD38-01b, asked at the checkpoint.
3. **Phase 35 id set.** Source rulings carry CR35R2-I1..I4, CR35R3-I1..I5, CR35R4-I1..I4 (`35-SECURITY.md:273`),
   CR35V-I1..I2 (`35-VERIFY-R4FIX.md`); the audit lists CR35R2-I1/I3/I4 (not I2) and no CR35R4. The disposition row
   should list the audit's literal ids and note the extra ids found in source. R35-G8 (`35-GAP-RULINGS.md:128`)
   should be read for the CR35R4 Info scope; not read in this session. RESOLVED: the planner read `35-GAP-RULINGS.md`; plan 39-07 splits TD35-06 and sends the ids no ruling named to the checkpoint.
4. **TD38-08 (step order)** was shown to the developer, who chose "Commit, then re-run (Recommended)"
   (`38-VERIFICATION.md:103`). That is a procedural selection, not a ruling on the defect; ask it at the checkpoint
   or cite that selection only for what it covers (ruling covers only what its question named). RESOLVED: asked at the checkpoint (plan 39-09, group G5).
5. **Checkpoint grouping (planner's).** A workable 7-group split of the checkpoint-bound rows: (1) suite figures
   and residue TD33-04/05/06; (2) TD34-01/02 and bookkeeping statements TD36-04, TD38-10, TDMS-02/03; (3) synthetic
   and unverified-shape items TD35-03, TD36-02; (4) Info residue TD35-02, TD35-05, TD36-03, TD37-04, TD37-06,
   TD37-07 (Info), TD38-06 (Info); (5) test-adequacy items TD37-10, TD38-06 (W2, W6, W8), TD38-07 (CR38-W6),
   TD38-08, TD38-09; (6) the D39-21 seven decisions; (7) the 11 known failures' nine (no ruling found). Pin by test
   that each question's id list equals its group's rows. RESOLVED: seven groups fixed in plans 39-07 and 39-09; the plans' id lists govern, not this sketch.
6. **`success criterion 1` wording** about `git diff --quiet` on `tests/suite_shards.json` figures (Q12). RESOLVED: plan 39-06 compares the parsed figures with the base blob; the ROADMAP wording is not edited and the difference is disclosed.
7. **G6 (TD34-02)** names a closing test already in the tree; the audit says the evaluator side was not re-read.
   Either read it at plan time or send the residue to the checkpoint. RESOLVED: the residue is row TD34-02b, asked at the checkpoint (group G5).

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|-------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command | yes | 3.12 (INFERRED from `cpython-312` pyc names) | none; bare `python` is denied |
| git | `ls-files`, reader reads, scratch repos | yes | not captured | none |
| jsonschema | D39-02 | yes (imported by `demo3_fixture_run.py`) | in venv | none |
| sibling `../ems` checkout | not needed (seam records are used; the real-authority regime is not re-run) | not probed | n/a | `seam_records()` |
| network | none used | n/a | n/a | n/a |

No missing dependency blocks the phase. No process-count or `.pytest-temp` probe was run beyond
`ps -W | grep -i venv | grep -ic "pytho[n]"` which printed 0 before each pytest call here.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is enabled.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (INFERRED, A1), plain functions, `monkeypatch`/`tmp_path` fixtures; no conftest, no `tests/__init__.py` |
| Config file | `pyproject.toml` (line-length 100, `extend-select = ["E501"]`, `[tool.pytest]` discovery mirrored by the partition test); `.planning/config.json` `test_command` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_debt_<file>.py` |
| Full suite command | three serial shards per `SUITE-SHARD-PROCEDURE.md` (about 4 to 5 h total, background only; never foreground) |

Measured runtimes of related checks: the three history-limb nodes `44.84 s` together; the DEMO-0 files are slow
(hundreds of seconds). Background every run expected over one minute; one pytest process at a time.

### Phase Requirements -> Test Map (proposed node names; none exists yet unless marked)
| Req | Behavior | Test type | Command | Exists? |
|-----|----------|-----------|---------|---------|
| TD-01 | audit ids == disposition rows, exactly once, in order, state in {closed, ruled, NOT YET RULED}; closed rows name an existing test node; ruled rows cite file+commit; count 43 | unit (reads committed audit and record) | `... tests/test_demo3_debt_records.py::test_every_audit_item_is_dispositioned_exactly_once` | Wave 0 |
| TD-01 | every cited ruling commit is an ancestor of HEAD and every quote is in the blob at that commit; planted altered quote and non-ancestor refused | unit | `...::test_cited_rulings_match_their_source_bytes` | Wave 0 |
| TD-01 | checkpoint question id lists equal group rows | unit | `...::test_each_checkpoint_question_names_exactly_its_groups_ids` | Wave 0 |
| TD-02 (D39-01) | every `tests/demo3_*.py` stem is in the enforced banned set; planted missing stem refused | unit | `tests/test_demo3_debt_seam_and_schema.py::test_every_tests_side_demo3_module_is_in_the_banned_set` | Wave 0 (RED first) |
| TD-02 (D39-02) | Phase 37 entry's acquisition output valid under `ACQUISITION_OUTPUT.schema.json`; injected undeclared key refused | unit | `...::test_the_entry_acquisition_output_is_valid_under_its_schema` | Wave 0 |
| TD-02 (D39-03) | history limbs fire | already exists | `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing` (3 nodes, 44.84 s) and `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` | yes |
| TD-02 (D39-04) | pinned section digest survives append; one-byte edit fails | unit | `...::test_the_cited_scope_amendment_section_is_pinned` | Wave 0 |
| TD-02 (D39-05) | on-disk comparison accepts a CRLF of the blob, refuses a one-byte change; record bytes unchanged | unit + command | `...::test_the_on_disk_checkpoint_comparison_is_checkout_independent`; `git diff --quiet <BASE> HEAD -- docs/demo3/RUN_REQUEST_RULING_RECORD.json` | Wave 0 |
| TD-02 (D39-06) | Phase 38 builders' closure tops equal the allowlist; planted `urllib3`/non-root `__import__`/package import refused | unit | `tests/test_demo3_debt_closure_allowlist.py::test_the_phase_38_builders_import_closure_is_allowlisted` | Wave 0 |
| TD-02 (D39-07) | every reader caller binds a blob digest; planted replace ref returns substituted bytes and is refused | unit (scratch git in `tmp_path`) | `...::test_every_reader_caller_binds_its_blob_digest` | Wave 0 |
| TD-02 (D39-08) | loopback host literals; four sweep files unchanged since `0f6c249522~1` | unit | `...::test_the_loopback_legs_address_only_loopback_hosts`, `...::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` | Wave 0 |
| TD-03 | each measured shard < 7200 s, reports > 3600 s without failing; manifest untracked set pinned to 13 with planted control; run commit is an ancestor | unit | `tests/test_demo3_debt_suite_measurement.py::...` | Wave 0, created after the close run (Q14) |
| TD-04 | checkpoint record has the verbatim answers or says "not performed" | unit (structure only; no agent text can satisfy it) | `...::test_the_checkpoint_record_states_its_own_status` | Wave 0 |
| TD-05 | shipped records unchanged since BASE; `35-UAT.md` unchanged; hand-off file names the test and the opening step | command + unit | `git diff --quiet <BASE> HEAD -- <the 210-file pathspec>`; `...::test_the_handoff_names_the_authorizes_nothing_test` | Wave 0 |

Every `mitigate` threat row in the Phase 39 plans must cite one of the node names above (CLAUDE.md); a row whose
test is created by the plan names the creating task.

### Sampling Rate
- **Per task commit:** the new test file for that task, quick command above (under a minute except D39-07 if it
  builds scratch repos; measure and background if over).
- **Per wave merge:** the affected existing pins one file at a time, in the background: `tests/test_suite_shard_partition.py`,
  `tests/test_demo3_seam_isolation.py`, `tests/test_demo3_run_request_ruling_record.py`,
  `tests/test_demo3_run_request_ruling_builder.py`, `tests/test_demo3_run_request_hygiene.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`.
- **Phase gate:** the three-shard close run, then the standalone `tests/test_demo0_*.py` pass if the orchestrator
  repeats Phase 38's practice (`38-SUITE-RUN.md`), judged from each run's own final summary line.

### Wave 0 Gaps
- [ ] the four new test files above and any non-`demo3_` helper they need
- [ ] the disposition record (format discretion) and its coverage test
- [ ] manifest `files` rows for each new test file (shard 1 or 3), sorted
- No framework install needed.

## Security Domain

`security_enforcement` is not set in config, so it is enabled. This phase adds no runtime code and no external
input; the relevant controls are repository-integrity ones.

### Applicable ASVS categories
| ASVS Category | Applies | Standard control |
|---------------|---------|-----------------|
| V2 Authentication | no | none, no credential used (CLAUDE.md Scope) |
| V3 Session Management | no | n/a |
| V4 Access Control | no | n/a |
| V5 Input Validation | yes (records as input to tests) | closed schema + `additionalProperties: false` for the one JSON record, if JSON is chosen |
| V6 Cryptography | partial | sha256 via `hashlib` only; never hand-roll; no key material (credential sweep) |
| V14 Config / integrity | yes | byte-unchanged pins by named test or `git diff --quiet` command |

### Known threat patterns for this phase
| Pattern | STRIDE | Standard mitigation (name the enforcer) |
|---------|--------|------------------------------------------|
| Agent-authored acceptance recorded as the developer's | Spoofing / Repudiation | blocking `checkpoint:human-verify`; `test_the_checkpoint_record_states_its_own_status`; never auto-approved |
| Shipped record edited instead of superseded | Tampering | `git diff --quiet <BASE> HEAD -- <210-file pathspec>` and a test that runs it through the reader |
| Cited ruling quote drifts from source | Tampering | `test_cited_rulings_match_their_source_bytes` with planted alteration |
| Replace ref substitutes a bound blob | Tampering | `test_every_reader_caller_binds_its_blob_digest` (planted `git replace`) |
| Network-capable import enters the Phase 38 closure | Information disclosure | `test_the_phase_38_builders_import_closure_is_allowlisted` with planted `urllib3` etc. |
| Loopback leg retargeted to a remote host | Information disclosure | `test_the_loopback_legs_address_only_loopback_hosts` |
| CLAUDE.md Scope amendment altered | Tampering | `test_the_cited_scope_amendment_section_is_pinned` |
| Hand-written threat row asserting a gate that does not exist | Repudiation | every `mitigate` row names an existing or same-plan-created test (CLAUDE.md rule); plan-checker audits all rows, not a sample |

## Sources

### Primary (HIGH): files read in this session (paths relative to repo root)
- `.planning/phases/39-address-tech-debt-33-38/39-CONTEXT.md`, `39-DISCUSSION-LOG.md`
- `.planning/v5.0-MILESTONE-AUDIT.md` (frontmatter `tech_debt`), `.planning/ROADMAP.md:1839-1859`, `.planning/REQUIREMENTS.md:110-131`
- `CLAUDE.md`; `.planning/config.json`
- `tests/demo3_run_request_ruling_builder.py`, `tests/test_demo3_run_request_ruling_record.py`, `tests/test_demo3_run_request_ruling_builder.py`, `tests/demo3_run_request_gate.py`, `tests/demo3_run_request_imports.py`, `tests/demo3_run_request_draft.py`
- `tests/test_demo3_seam_isolation.py`, `tests/test_aa4_launcher_purity.py`, `tests/test_aa4_suite_offline.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_lint_line_length_regression.py`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_run_request_hygiene.py`, `tests/test_demo3_layer_hygiene.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_fixture_content.py`
- `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo3_fixture_run.py`, `src/hayes_verify/fixture_package_launcher.py`, `scripts/suite_shard_tools.py`, `tests/suite_shards.json`
- `docs/demo3/RUN_AUTHORIZATION_REQUEST.json`, `docs/demo3/ACQUISITION_OUTPUT.schema.json`
- `.planning/phases/38-*/38-VERIFICATION.md`, `38-SECURITY.md`, `38-REVIEW.md`, `38-REVIEW-R2.md`, `38-REVIEW-R3.md`, `38-SUITE-RUN.md`, `38-CHECKPOINT-RUN-REQUEST-GATE.md` (read only)
- `.planning/phases/37-*/37-SECURITY.md`, `37-EXECUTION-RULINGS.md`; `.planning/phases/35-*/35-GAP-RULINGS.md`; `.planning/phases/34-*/34-REVIEW-DISPOSITION.md`, `34-SUITE-RUN.md`, `34-VALIDATION.md`; `.planning/phases/33-*/33-REVIEW-DISPOSITION.md`; `.planning/phases/36-*/36-VERIFICATION.md`; `.planning/phases/27-*/27-21-PLAN.md`; `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`

### Commands run (MEASURED)
Census script (Q1); `git ls-files` and `--eol` checks; `git diff --quiet 0f6c249522~1 HEAD -- <four files>` (exit 0);
`git diff --quiet 19dcf96036 HEAD -- CLAUDE.md` (exit 0); a manifest/disk/AST-floor script (Q9); a both-sides AST
import-closure script (Q4); a SUMMARY frontmatter script (Q12); byte offsets and sha256 of `CLAUDE.md` (Q8);
`pytest --collect-only -q` on one file; `pytest -k history_limb` on one file (`3 passed in 44.84s`, no other pytest
running: process count 0).

### Not done
No full-suite or whole-tree collect (the one-minute rule); no `gsd-sdk` helper; the sibling `../ems` checkout and
the package regime were not touched; the R35-G8 text, `32-VERIFICATION.md` and `22-12-PLAN.md` threat rows were
not read in full.

## Metadata

**Confidence breakdown:**
- Census and per-phase counts: HIGH (script, reproducible; 43 entries; bundled ids caveat stated)
- Q2 (D39-03), Q8, Q9, Q12: HIGH (read and run)
- Q3, Q6, Q10: MEDIUM-HIGH (the contradictions with CONTEXT are measured; the per-module digest classification and a few commit hashes are INFERRED)
- Q4 (the exact allowlist contents): MEDIUM (a both-sides AST walk by this session's script, not by the project's analyser; the planner must regenerate with the project's tooling)
- Architecture and pitfalls: HIGH for the pins named, which were each read in source

**Research date:** 2026-10-12. **Valid until:** the next commit that touches `tests/`, `CLAUDE.md`, or the audit
(figures such as shard-2 headroom, the 13 untracked files and the 28 stems drift with any such commit).
