# Phase 84: Records, Recurrence Check & Disposition Sitting - Research

**Researched:** 2026-12-12
**Domain:** repository governance: a pytest recurrence check over committed planning records (HEAD blobs and git
history), two read-only `.py.txt` record checks, and a blocking developer sitting
**Confidence:** HIGH (every figure below was measured in this session at HEAD `668539db5c`; nothing comes from
training data except where tagged `[ASSUMED]`)

**HEAD at research:** `668539db5c090e71dc75b6f65a75d940fad48336`, branch `planning/aa4-d8-milestone`. Porcelain 266
before and after. Read-only: file reads, read-only git, two scratch probe scripts in the session scratchpad
(`measure84.py`, `inst84.py`, outside the tree), and the read-only `--check-record` / `--check` modes of CHECK79,
CHECK83, ENDCHK and DEBTCHECK. No pytest was run. This file is the only file written in the tree. Not committed.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

The orchestrator asked every answer below through its own `AskUserQuestion` in the main session on 2026-12-12.
Every answer was the Recommended option. These decisions shape the check, the records and the sitting. They rule on
**no item**: the 15 items and the extra ask are ruled only at the sitting.

#### Recurrence rules (CDREC-01)
- **D84-01. R-SUM uses two keys.** `requirements-completed: [...]` lists only the requirements a plan finished. An
  optional `requirements-contributed: [...]` lists the ones it only contributed to. Both are flow lists, with no free
  text and no inline `#` comment. Every id must exist in `.planning/REQUIREMENTS.md` at that commit and appear in the
  plan's own `requirements:` list. The free-text "contributes; not complete" form is not allowed from phase 84 on.
- **D84-02. R-VAL covers every passed phase, with no exemption by kind.** Every phase N >= 84 whose committed
  VERIFICATION is `status: passed` must have `<N>-VALIDATION.md` with `status` other than `draft`,
  `nyquist_compliant: true` and `wave_0_complete: true`. This includes record-only phases such as 84. Their
  validation map names the `.py.txt` checks and the recurrence test. There is no "not applicable" marker.
- **D84-03. R-INST clause (c) checks every cited sha.** A `verified:`/`reviewed:` instant must not be earlier than the
  committer time of **every** 10-40-hex sha that the file's body cites and that resolves. This is not limited to the
  newest cited sha.
- **D84-04. R-INST clause (b) is bounded by the commit that last set the line.** The upper bound is the committer
  time of the latest commit that changed that `verified:`/`reviewed:` line (for example via `git log -L` or a
  pickaxe on the line), not of the commit that added the file. A re-verification that rewrites VERIFICATION.md is
  then judged correctly. Clause (a) is unchanged: the instant is a full ISO-8601 instant and does not end in
  `T00:00:00Z`.
- **D84-05. The test reads HEAD blobs.** It follows the `tests/test_demo3_debt_records.py:1143-1180` pattern.
  Uncommitted in-flight files are not judged, and the end suite reads its frozen commit.

#### Sitting shape (CDDISP-01/02)
- **D84-06. D80-01..03 carry over unchanged.**
  - There is one question per item, with up to 4 per `AskUserQuestion` call.
  - Each item offers "Accept", or "Decline", whose option text states the follow-up: the phase (85 or 86, under
    CDDISP-02) and the research's named test or plant.
  - The research's proposal is marked "(Recommended)" with a one-line reason. It is recorded as the agent's
    recommendation and never as a ruling.
  - A partial ruling closes only what it names.
- **D84-07. AUD71-7a..g are seven separate questions.** Same-cause pairs (7b/7c, 7f/7g) are not grouped.
- **D84-08. A declined AUD71-7b..e names its fix location in the option text.**
  - **7d and 7e** go to Phase 86: the missing plant goes into the v7.2 successor checker that inherits that leg. The
    v7.1 file stays byte-identical.
  - **7b and 7c** go to Phase 85: the scratch script is committed as `.py.txt` with its sha256 and a disclosure that
    its bytes are unproven.
  - The planner names the exact successor and plant in each option.
- **D84-09. CHECK83-PIN gets its own question as an extra ask.** CHECK83's stale `.planning/REQUIREMENTS.md` source
  pin (`--check-record` prints `PROBLEMS 1` at HEAD, research § 2 trap 6) is asked as a 16th question, not inside
  V79-W1. It is an **extra ask**, outside the 32 in-scope items:
  - the 15-item count of CDDISP-01 stands;
  - the sitting check counts it separately (Phase 80 pattern: rows plus extra asks);
  - Phase 86's disposition table carries it as an extra row, so `ROWS 32` is unchanged.

#### Records and checks (CDREC-02, CDDISP-01)
- **D84-10. Two records, two checks** (D80-07/08 pattern).
  - **The debt record,** `.planning/v7.2-RECORD-DEBT-RULINGS.md`, states the re-measured extents of AUD71-1..4. It
    cites the sitting's rulings by id and does not copy their text.
  - **The debt check,** `.planning/v7.2-RECORD-DEBT-CHECK.py.txt`, re-measures at HEAD and prints figures equal to the
    record's and `PROBLEMS 0`.
  - **The sitting record,** `84-SITTING-RULINGS.md`, holds for every question:
    - the question as asked;
    - the options in order;
    - the selection, verbatim;
    - the relay path.
  - **The sitting check,** `84-SITTING-CHECK.py.txt`, prints `UNRULED 0` and `PROBLEMS 0`. It fails on:
    - an agent-authored selection;
    - an unequal SECTIONS / SELECTIONS / RELAY count;
    - a declined item with no named phase (the routing leg, CDDISP-02).
  - Each check is run as `./.venv/Scripts/python.exe -B`. Each has a `--self-test` with in-memory negative controls
    and an answered-form rehearsal.
- **D84-11. Location.** The two v7.2 records and the debt check sit at the `.planning/` root (the requirements'
  proposed names). `84-SITTING-PACKET.md`, `84-SITTING-RULINGS.md` and `84-SITTING-CHECK.py.txt` sit in the phase
  directory.
- **D84-12. AUD71-1 states two counts, each with its rule.** The exact text `contributes; not complete` gives 6. The
  count that also includes the 83-06/83-07 `requirements_note` forms gives 8. The record discloses that the archive's
  7 matches neither. The debt check reproduces both counts, and the AUD71-1 question shows all three numbers.

#### Plan shape and verification
- **D84-13. Four plans.**
  - **84-01 (executor):** the recurrence test file alone. It includes:
    - an estimates entry from the file's single-file run, assigned to the lowest shard (shard-1, 545.67 s), by
      SUITE-SHARD-PROCEDURE.md § "A new test file between measurements";
    - the D5GOV-01 verify-set four.

    Its test commit comes before `84-01-SUMMARY.md`, and that SUMMARY is the first file the test judges.
  - **84-02 (executor):** the re-measure pass at HEAD, the packet, the debt-record draft, and both `.py.txt` checks
    with self-test and rehearsal.
  - **84-03 (the orchestrator only, never an executor):** the blocking sitting. Rulings stay in scratch until the last
    answer, then the record is committed alone and checked with `cmp`.
  - **84-04:** both records are finalised and both checks run. Declined items are routed into ROADMAP.md and
    REQUIREMENTS.md by hand.
- **D84-14. The recurrence test is in every verify set that commits a record.** Every v7.2 plan that writes a
  SUMMARY, VALIDATION, VERIFICATION or REVIEW names `tests/test_planning_record_frontmatter.py` in its verify set. It
  runs after that commit, because the test reads HEAD.
- **D84-15. The sitting follows 84-02 directly.** Under Q8 the run continues unattended up to the gate. There is no
  separate packet-review stop. Each question cites its packet row and gives one line of evidence (D80-11).

### Claude's Discretion
- The exact test-function names. The research's names are a starting point: `test_new_summaries_carry_a_requirements_completed_list`,
  `test_closed_new_phases_have_a_compliant_validation`, `test_new_verified_and_reviewed_instants_are_real`,
  `test_the_recurrence_floor_is_pinned`, and `test_<rule>_is_load_bearing` per rule. Any rename is recorded
  (REQUIREMENTS § Enforcement).
- The order of the sitting. A suggestion: AUD71-1..4, then AUD71-7a..g, then V79-W1, V79-W2 and CHECK83-PIN, then
  CR83-IN-03 and CR83G-IN-02.
- The one-line reason given for each "(Recommended)" mark.
- How clause (b) finds the commit that last set the line, provided it reads committed history only.

### Deferred Ideas (OUT OF SCOPE)
None. The discussion stayed within the phase scope.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CDREC-01 | Forward recurrence check `tests/test_planning_record_frontmatter.py` (R-SUM, R-VAL, R-INST, literal floor 84, vacuity and in-memory load-bearing legs), committed before the first `84-*-SUMMARY.md`, assigned to a shard | § Pattern 1 (rule algorithms, history pass, setter search), § Pattern 2 (real-value fixtures pinned at `7a31b0fd21`), § Shard assignment (exact edit, every pin test), § Pitfalls 1-9 |
| CDREC-02 | `.planning/v7.2-RECORD-DEBT-RULINGS.md` + `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` re-measuring AUD71-1..4 at HEAD; no cited file edited | § Pre-registered figures (every FIGURE value measured), § Pattern 3, § v7.1-frozen diff command (38 files, exit 0) |
| CDDISP-01 | Blocking sitting on the 15 items + CHECK83-PIN extra ask, orchestrator `AskUserQuestion`, record committed alone, sitting check `UNRULED 0` / `PROBLEMS 0` with self-test + answered-form rehearsal | § Sitting rows (16 rows with evidence, proposal, Decline route), § Pattern 4 (sitting check sub-ids, forms, truth table) |
| CDDISP-02 | A declined item becomes a FIX routed to Phase 85 (code/tests) or Phase 86 (checker); routing recorded; enforced by the routing leg | § Sitting rows ROUTE column, § Pattern 4 `S.route` and `--routes` |
</phase_requirements>

## Summary

Phase 84 is record work plus one new test file. Three things matter for planning.

**1. The recurrence test can be built on committed history with three git calls, and every rule has real measured
violations to prove it is load-bearing.** HEAD blobs come from the four-verb reader (`resolve_head_commit`,
`walk_blobs`, `read_blob_bytes`), as D84-05 requires. Clause (b) of R-INST needs history, which the reader cannot give
(it has `cat-file`, `rev-parse`, `for-each-ref` and `merge-base` only, pinned `==` by D20-14/D20-17). So one
`git log --format=... --name-only -- .planning/phases` pass (1.7 s measured) plus one `git cat-file --batch` read are
used. The setter search is: walk the path's commits newest first and take the first commit whose value of the line
differs from the next-older version. Measured over v7.1 history, this setter search reproduces every AUD71-3 finding:
- clause (a) fires on 83-VERIFICATION;
- clause (b) fires on 79-VERIFICATION and 80-VERIFICATION;
- clause (c) fires on 81-VERIFICATION through cited `22f7c56b04` at 2026-12-10T01:54:34Z;
- 82-VERIFICATION and 82-REVIEW are clean on all three clauses.

These are the in-memory load-bearing fixtures, read at the pinned commit `7a31b0fd21`. They are real values, not
shaped ones. When the test is committed, no `84-*-SUMMARY.md` exists. It then passes vacuously but not silently: it
asserts that the phase-84 directory is enumerated at HEAD, and that each rule's judged count equals an independent
coarse count of its candidate files.

**2. Shard assignment is mechanical.** Follow the 82-01 precedent, commit `7a62d306bf`:
- The test-file commit comes first. `test_the_manifest_untracked_files_are_pinned` reads the working manifest against
  the HEAD tracked set, so listing an untracked file breaks it.
- Then insert the file, sorted, into shard-1's `files`.
- Bump shard-1 `collected` (311) and `unsharded_collected` (10005) by the file's collected count. `seconds` stays
  545.67.
- Add a sorted estimates entry between `tests/test_demo5_semantics_table.py` and
  `tests/test_run_service_applicability_pin.py`, with no ` (h:mm:ss)` suffix.

Several whole-tree sweeps constrain the new file's contents:
- the consumption-record sweep (`monkeypatch` only as a parameter, no record or marker name fragments);
- the v6.7 sweep (no `run`/`main` call with `repository_root=REPO_ROOT`, no v6.7 record names);
- the lint and wide-character gates (100 columns, ASCII only).

**3. One figure in CONTEXT is stale.** D84-09 says CHECK83 `--check-record` prints `PROBLEMS 1` at HEAD. At HEAD
`668539db5c` it prints **`PROBLEMS 5`, EXIT 1**:
- the REQUIREMENTS.md pin;
- `expected_pass: re-derived 20, expected 56` and `record differs`;
- `param ids: record 0 vs predictions 9`;
- `REQ_NAMES 0 or FIXITEM 10 differ (34, 10)`.

The cause is commit `1d0fa4a0d6`, which replaced REQUIREMENTS.md with the v7.2 file. The research's `PROBLEMS 1` was
measured before that. It will become 6 once 84-01 changes `tests/suite_shards.json`, a second pinned source. However,
`--check-record ... --at aa49d2aa72` (FROZEN1) prints **`PROBLEMS 0`, EXIT 0**, so CHECK83 *can* reproduce its
result of record at its frozen commit. That is the strongest evidence for the CHECK83-PIN acceptance, and the packet
must state 5 (or the figure measured at packet time) with both commands, not 1. CHECK79 has no `--at` mode; at HEAD it
prints `PROBLEMS 1` (the `tests/suite_shards.json` pin), which confirms V79-W1.

**Primary recommendation:** build `tests/test_planning_record_frontmatter.py` with:
- the rules as pure functions over `(commit, floor, rules)`;
- the HEAD judgement at floor 84;
- load-bearing legs that run the same functions at the pinned commit `7a31b0fd21` with a lowered floor and with one
  rule or clause dropped from the `rules` tuple passed in (the v6.7-sweep pattern, where nothing is patched).

Then build both `.py.txt` checks against the pre-registered figures below. The packet's CHECK83-PIN row states the
measured `PROBLEMS 5`/6 and the `--at aa49d2aa72` `PROBLEMS 0`.

## Project Constraints (from CLAUDE.md)

- **Threat models.** Every `mitigate` row names an executable enforcing check: a test function, a schema constraint,
  or a command with its assertion. Otherwise the row is `accept` with a rationale. A gate the plan describes must be
  created by a task in that same plan.
- **Human checkpoints.** They are never satisfied by agent-authored text and never auto-approvable, whatever
  `workflow.auto_advance` says. A partial ruling closes only its part. An unperformed checkpoint is recorded as not
  performed.
- **Interpreter binding (T-1-28).** Use `./.venv/Scripts/python.exe` only, never bare `python`. Run every `.py.txt`
  check as `./.venv/Scripts/python.exe -B`.
- **Protected worktree (T-1-11).**
  - Never run `git clean`, `reset`, `stash`, `checkout --` or `restore`.
  - Never run `ruff check --fix` or repo-wide `ruff check src tests`. Lint only the edited files.
  - Porcelain is 266 and must stay 266 apart from this phase's intended files.
- **Scope.** No run, fetch, network, push, merge, dispatch, activation or promotion. The v4.1 and v6.7 amendments are
  spent. Every success criterion must be checkable by fixture test, code inspection or written record.
- **Anti-patterns.** Substitute the venv path for any workflow-supplied bare `python`. Scope code review explicitly
  with `--files`. Use absolute paths in verification commands, because cwd persists across calls.
- **Guard hook (memory).** It denies:
  - bare python;
  - banned git verbs (including any text matching `merge\b`, so `merge-base` too);
  - `--basetemp`;
  - concurrent pytest;
  - `gsd-sdk`/`gsd-tools` tracking verbs.

  Tracking files (ROADMAP CRLF, REQUIREMENTS/STATE LF) are edited by hand, byte-safely.
- **No `.py` under `.planning/`.** It fails `tests/test_lint_line_length_regression.py:744`. Checks are `.py.txt`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Recurrence rules R-SUM/R-VAL/R-INST | Test suite (`tests/`, pytest) | git object store (read-only) | Must run in every verify set and the end suite; a test file needs no src module, purity pin or discovery token (research § 7) |
| HEAD blob reads | `hayes_verify.demo1a_git_reader` (four verbs) | — | D84-05 pattern; reader verbs are pinned `==` (D20-14/D20-17) |
| History reads (setter commit, cited-sha times, REQUIREMENTS at add commit) | `subprocess` git inside the test file | — | The reader cannot walk history; `git log`/`cat-file --batch` via subprocess is established in tests (`tests/test_demo5_disclosure_record.py:89`, `tests/test_v67_consumption_record.py:743`) |
| Debt extents AUD71-1..4 | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` | git | Record check, not suite; `.py.txt` per lint trap 9 |
| Sitting shape / rulings / routing | `84-SITTING-CHECK.py.txt` | — | Pure text check, standard library only |
| Rulings | Developer via orchestrator `AskUserQuestion` | — | CLAUDE.md § Human checkpoints; never an executor |
| Routing of declines | ROADMAP.md / REQUIREMENTS.md hand edits (84-04) | sitting check `--routes` | D84-13 |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (venv) | 3.12.10 `[VERIFIED: ./.venv/Scripts/python.exe --version]` | test and checks | the only bound interpreter (T-1-28) |
| pytest | 8.4.2 `[VERIFIED: -m pytest --version]` | the recurrence test | repo suite; run with `-p tests.aa4_suite_netblock` |
| git | 2.56.1.windows.2 `[VERIFIED]` | history reads | `git log`, `git cat-file --batch`, `--batch-check` |
| `hayes_verify.demo1a_git_reader` | in-tree | HEAD tree and blob reads | D84-05; `resolve_head_commit` (:626), `walk_blobs` (:421), `read_blob_bytes` (:534), `read_commit` (:347, gives `committer_epoch`) `[VERIFIED: codebase]` |
| ruff | 0.16.3 `[VERIFIED]` | lint of edited files only | then `tests/test_lint_line_length_regression.py` |

### Supporting
| Library | Purpose | When to Use |
|---------|---------|-------------|
| `datetime.fromisoformat` (3.12 accepts `Z`) | parse `verified:`/`reviewed:` | clause (a) and the comparisons |
| `scripts/suite_shard_tools.py` `load_estimates` | estimates validation | only through `tests/test_suite_shard_six_tools.py` |

**Installation:** none. No external package is added.

## Package Legitimacy Audit

No external package is installed by this phase. Standard library, pytest (already installed) and in-tree modules only.
slopcheck not run: there is nothing to check.

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
                  committed history (git object store, read-only)
                     |                         |
     reader.resolve_head_commit/walk_blobs     git log --name-only -- .planning/phases  (1 call, ~1.7 s)
     reader.read_blob_bytes                    git cat-file --batch  (blob text at <commit>:<path>)
                     |                         git cat-file --batch-check (cited hex -> commit?)
                     v                         git log --no-walk (cited commit -> %ct)
   +-----------------------------------+             |
   | enumerate .planning/phases/<N>-*  |<------------+
   | N parsed numerically, N >= floor  |
   +-----------------------------------+
        |               |                 |
        v               v                 v
     R-SUM            R-VAL             R-INST (a) instant form
   (SUMMARY fm,     (VERIFICATION      (b) <= setter commit %ct
    PLAN fm and      passed ->          (c) >= every cited commit %ct
    REQUIREMENTS     VALIDATION fm)
    at add commit)
        |               |                 |
        +-------+-------+-----------------+
                v
     problems list + judged counts  --> HEAD tests at floor 84 (must be [])
                                    --> vacuity: judged == coarse count, 84 dir present
                                    --> load-bearing legs at pinned 7a31b0fd21, floor lowered,
                                        one rule/clause dropped from the rules tuple
```

### Recommended file layout
```
tests/test_planning_record_frontmatter.py        # 84-01: the whole recurrence check (helpers in-file)
tests/suite_shards.json                          # 84-01: shard-1 += file (sorted); collected bumps
tests/suite_estimates.json                       # 84-01: one sorted entry
.planning/v7.2-RECORD-DEBT-CHECK.py.txt          # 84-02
.planning/v7.2-RECORD-DEBT-RULINGS.md            # 84-02 draft, 84-04 final
.planning/phases/84-.../84-SITTING-PACKET.md     # 84-02
.planning/phases/84-.../84-SITTING-CHECK.py.txt  # 84-02
.planning/phases/84-.../84-SITTING-RULINGS.md    # 84-03 (orchestrator, committed alone)
.planning/phases/84-.../84-VALIDATION.md         # plan-phase draft; finalised before 84-VERIFICATION
```

### Pattern 1: The recurrence rules over committed history

**Enumeration (HEAD blobs).** Take `head = reader.resolve_head_commit(repository_root=REPO_ROOT)` and
`blobs = reader.walk_blobs(head, ...)` once, wrapped in `functools.cache`. `walk_blobs` over the whole tree takes
about 3.5 s, measured. Keep the paths matching `^\.planning/phases/([0-9]+(?:\.[0-9]+)?)-[^/]+/([^/]+)$`, and
compare the phase number numerically: `Decimal(group(1)) >= FIRST_CHECKED_PHASE`. String comparison breaks at
phase 100 and at decimal phases such as 85.1.

**One history pass.** Run `git log --format=%x00%H %ct --name-only --no-renames <commit> -- .planning/phases`. It
gives, newest first, each commit's hash, its committer epoch and the paths it touched. Build `path -> [(sha, ct), ...]`.
It took 1.66 s over all phases, measured. Pass the judged commit explicitly, so the legs can judge `7a31b0fd21` with
the same code.

**Blob text at a commit.** Feed `git cat-file --batch` with `<sha>:<path>` lines on stdin, one call for all lookups.
The other route, `git show <sha>:<path>`, costs about 30-60 ms per call on Windows.

**R-SUM** (`test_new_summaries_carry_a_requirements_completed_list`). For each `<N>-<MM>-SUMMARY.md` with N >= floor:
- The frontmatter is the lines between a first line `---` and the next `---`. Missing frontmatter is a problem.
- There is exactly one line matching `^requirements-completed: \[(.*)\]$`, a flow list that may be empty, with no `#`
  on the line. A block form (value empty, then `  - X` lines) is a problem, because D84-01 says flow lists only.
- There is at most one `^requirements-contributed: \[(.*)\]$` line, under the same form rule.
- Each id matches `^[A-Z][A-Z0-9]+-[0-9]{2}$`. Completed and contributed ids are disjoint.
- No other frontmatter line matches `(?i)contribut`, and no `requirements_note`, `requirements_completed` or
  `status: contributes` form appears. These are the exact AUD71-1 shapes measured below.
- **"At that commit"** means the SUMMARY's add commit, the oldest entry in its history list. Take
  `.planning/REQUIREMENTS.md` at that commit and require `^- \[[ x]\] \*\*<ID>\*\*` for each id. Do **not** read
  REQUIREMENTS.md at HEAD: the milestone close replaces that file (Pitfall 1).
- The plan is `<N>-<MM>-PLAN.md` at the same commit. Its `requirements:` line may carry an inline `#` comment (83-06
  does, measured), so strip the comment before parsing the flow list. Every completed and contributed id must be in
  that list. A missing plan is a problem.
- A SUMMARY name in a dir >= 84 that does not match `^<N>-\d{2}-SUMMARY\.md$` is a problem. This fails closed.

**R-VAL** (`test_closed_new_phases_have_a_compliant_validation`). For each phase dir N >= floor whose
`<N>-VERIFICATION.md` frontmatter has `status: passed`:
- `<N>-VALIDATION.md` must exist;
- its `status` is present and is not `draft`;
- `nyquist_compliant: true` and `wave_0_complete: true` appear exactly.

**R-INST** (`test_new_verified_and_reviewed_instants_are_real`). For each `<N>-VERIFICATION*.md` and `<N>-REVIEW*.md`
with N >= floor:
- `<N>-VERIFICATION.md` must carry exactly one `verified:` line and `<N>-REVIEW.md` exactly one `reviewed:` line.
  Other files in these families are judged on every `verified:`/`reviewed:` frontmatter line they carry. A file with
  no such line, such as `83-REVIEW-RULINGS.md` (measured: no key), is counted as `unjudged` and reported in the
  vacuity leg's message.
- **(a)** The value matches `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$` and does not end in
  `T00:00:00Z`. Also refuse `T00:00:00+00:00`, the same placeholder.
- **(b)** Find the setter: in the path's history list (newest first), the first commit `c_i` whose line value differs
  from the value at `c_{i+1}`, where a missing file or key counts as `None`. Require `instant <= ct(setter)`. This
  matches D84-04 with no `git log -L` needed: one `cat-file --batch` over the path's versions answers it.
- **(c)** Take the body, which is everything after the frontmatter. Find the tokens
  `(?<![0-9A-Za-z])[0-9a-f]{10,40}(?![0-9A-Za-z])`. The lookarounds stop a 64-hex sha256 from yielding tokens. Resolve
  the tokens in one `git cat-file --batch-check=%(objectname) %(objecttype)` call and keep `commit` only, which
  excludes `missing` and `ambiguous` results. Get each commit's `%ct` with one
  `git log --no-walk=unsorted --format=%H %ct <full...>` call. Require `instant >= ct` for **every** resolved commit
  (D84-03).

**Measured cost** of the probe over 11 v7.1 files was 8.4 s with one `git log` per path. With the single history pass
and batched `cat-file` it should fall to about 2 s plus `walk_blobs` at 3.5 s `[ASSUMED: extrapolated, not measured
as a whole]`. Use the single-file run's measurement for the estimates entry.

### Pattern 2: Load-bearing legs in memory, over real measured values (pinned commit)

The rules take a `rules` parameter: a tuple of `(rule_id, function)`, with R-INST split into the clauses
`inst_a`, `inst_b` and `inst_c`. This is the pattern of `tests/test_v67_consumption_record.py:703-731`. Each leg
judges the **pinned commit** `7a31b0fd21c2117638ed39afb231d356e4d1bc46` (the v7.1 close) with `floor=79`. It then
asserts the problem fires, and that it disappears when only that rule is dropped from the tuple. Nothing is patched on
disk, and no `monkeypatch` is needed. The pinned commit keeps the legs valid after a later milestone moves or archives
phase dirs. The real values below were measured this session:

| Leg | Real input at 7a31b0fd21 | Must fire | Clean control (same rules) |
|---|---|---|---|
| `test_r_sum_is_load_bearing` | `83-01-SUMMARY.md` `requirements: [CLEND-02]  # contributes; not complete ...`; `81-01-SUMMARY.md` (no requirements key) | no `requirements-completed` line; free-text contributes | synthetic SUMMARY text `requirements-completed: [CLEND-01]` judged with real `83-06-PLAN.md` (`requirements: [CLEND-01]  # contributes ...`) and real REQUIREMENTS.md at 7a31b0fd21 (`- [x] **CLEND-01**` at :272) gives no problem. Negative plants: `[CLEND-09]` gives not-in-REQUIREMENTS; `[CLRS-01]` (defined at :242, not in 83-06's plan) gives not-in-plan |
| `test_r_val_is_load_bearing` | phase 83: VERIFICATION `status: passed`, VALIDATION `draft`/`false`/`false`; phase 79: passed, no VALIDATION | both fire | phase 81: `approved`/`true`/`true` gives clean |
| `test_r_inst_is_load_bearing` (parametrised a/b/c) | (a) `83-VERIFICATION.md` `2026-12-11T00:00:00Z`; (b) `79-VERIFICATION.md` `2026-12-09T21:10:00Z` vs setter `7802c71546` ct 1796848370 = 2026-12-09T20:32:50Z, and `80-VERIFICATION.md` `23:30:00Z` vs `7e14005019` 22:58:48Z; (c) `81-VERIFICATION.md` `2026-12-09T23:00:00Z` cites `22f7c56b04` = 2026-12-10T01:54:34Z | each clause fires on its file; dropping that clause alone clears it | `82-VERIFICATION.md` (`23:50:00Z`, setter `9aecb4430a` 23:51:03Z, 12 cited commits all earlier) and `82-REVIEW.md` (`20:02:02Z`, setter `e943400566` 20:04:11Z, 1 cited) give clean on a, b and c |
| `test_the_floor_is_load_bearing` | the whole tree at 7a31b0fd21 | floor 79 gives non-empty problems | floor 84 gives zero judged and zero problems |

**Vacuity (`test_the_recurrence_floor_is_pinned`).**
- `assert FIRST_CHECKED_PHASE == 84`, written as a literal.
- At HEAD, at least one phase dir with N == 84 is enumerated. At the 84-01 test commit the dir holds the CONTEXT,
  RESEARCH and PLAN files, so this passes, and it goes red loudly if phase dirs are later archived away.
- For each rule, the judged count equals an independent coarse count:
  - SUMMARY: the names ending `-SUMMARY.md` under dirs whose `split("-")[0]` float is >= 84;
  - R-VAL: the `-VERIFICATION.md` files carrying `status: passed` by substring;
  - R-INST: the `-VERIFICATION`/`-REVIEW` names minus those reported `unjudged`.

  A broken strict regex then cannot read as a pass.
- Do **not** assert "each rule judged >= 1 once a SUMMARY exists". R-VAL and R-INST judge nothing until 84's
  VERIFICATION or REVIEW is committed, so that rule would turn red between the 84-01-SUMMARY commit and the
  verification commit (Pitfall 3).

**Disarm proof (executor acceptance; memory "Executors substitute ImportError for RED").** The RED evidence for each
rule is that its load-bearing leg, run with the rule present, sees the problem. With the rule dropped *in memory*, it
does not. Each leg asserts both. An `ImportError` or collection error is not RED. No on-disk disarm: the classifier
denies those (memory "Classifier denies on-disk disarm legs").

### Pattern 3: The v7.2 debt check (`.planning/v7.2-RECORD-DEBT-CHECK.py.txt`)

Model it on DEBTCHECK (`.planning/v7.1-RECORD-DEBT-CHECK.py.txt`, read and not edited):
- `interpreter_refusal`, `ROOT = Path(__file__).resolve().parents[1]`, `FIGURE` lines, `compare()` with sub-ids,
  `control_record`/`control_sitting` and `self_test` firing every SUBID;
- the modes `--measure`, `--check-record <record> --sitting <sitting>` and `--self-test`.

Differences:
- **Read HEAD blobs** (`git show HEAD:<path>`), not the working tree as DEBTCHECK did (:126, :152). The protected
  worktree can differ from HEAD.
- Items `AUD71-1..4`, ruling ids `R84-01..R84-04`. State `RETIRED`, or `OPEN -- FIX in Phase 85 (CDDISP-02)` on a
  Decline.
- `D.v71_diff`: `git diff --quiet 7a31b0fd21 HEAD -- <pathspec>`, with the pathspec below, must exit 0. The
  non-vacuity figure is `git ls-files -- <pathspec> | wc -l` = **38**, measured.
- `D.frozen`: the same diff over the five frozen checkers must exit 0 (measured 0).
- `D.archive`: the AUD71-1 record body must state all three numbers, 6, 8 and 7, each with its rule (D84-12).

Pathspec, measured to match 38 tracked files with exit 0 at HEAD:
```
for d in 79 80 81 82 83; do for k in SUMMARY VALIDATION VERIFICATION REVIEW; do
  P="$P :(glob).planning/phases/$d-*/*$k*.md"; done; done
git diff --quiet 7a31b0fd21 HEAD -- $P; echo EXIT=$?        # EXIT=0
git ls-files -- $P | wc -l                                   # 38 (24 SUMMARY, 3 VALIDATION, 5 VERIFICATION, 6 REVIEW*)
git diff --quiet 7a31b0fd21 HEAD -- .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt \
  .planning/v7.1-END-DISPOSITION-CHECK.py.txt .planning/v7.1-DISPOSITION-CHECK.py.txt \
  .planning/v7.1-RECORD-DEBT-CHECK.py.txt .planning/phases/83-end-suite-disposition-closure/83-SITTING-CHECK.py.txt
                                                             # EXIT=0
```
Note: `git ls-tree` refuses `:(glob)` magic, measured. Use `git ls-files` or `git diff`.

### Pattern 4: The sitting check (`84-SITTING-CHECK.py.txt`)

Copy `83-SITTING-CHECK.py.txt` (structure at :30-528) and add the **routing leg** from SITCHECK
(`.planning/v7.1-DISPOSITION-CHECK.py.txt` `spec()` :73-82, `- ROUTE n: <phase> || \`name\`` parse :112-115,
`S.route` :299-303, `routes_of` :313-330).

**Packet entry format** (80/83 form):
```
### P84-NN -- <ITEM-ID>
- HEADER: <=12 chars
- GROUP: CDREC | AUD71-7 | REVIEW | EXTRA
- EVIDENCE: <one line, measured>
- QUESTION: Phase 84 sitting, P84-NN <ITEM-ID>: <evidence>. Accept the proposed disposition, or decline with its follow-on?
- OPTION 1: Accept (Recommended) || <disposed-by-ruling text>
- OPTION 2: Decline -> Phase 85 || Phase 85 FIX: <what>, enforced by `<name>` (proposed) in `<file>`.
- ROUTE 2: 85 || `<name>`
- RECOMMENDED: 1 -- <one-line reason>
```

**Sub-ids:** `S.packet_ids`, `S.packet_shape`, `S.packet_marker`, `S.unruled`, `S.section_id`,
`S.selection_count`, `S.not_offered`, `S.agent_marker`, `S.relay`, `S.counts`, `S.options_drift`, `S.route`,
`S.extra`, `S.bytes`. `S.extra` covers the extra ask:
- it must be exactly the one `CHECK83-PIN` entry, GROUP `EXTRA`;
- `--check-record` prints `ROWS 15`, `ASKS 1` and, last, `PROBLEMS n`, with `UNRULED n` lines for any missing entry.

`--routes` prints `ROUTE P84-NN <id> PHASE 8x CHECK <name> RULING R84-NN` for each Decline and refuses on a record
that is not clean.

**How an agent-authored selection is detected.** All three conditions are checked:
- The selection is a quoted string equal to one offered label, `S.not_offered`.
- It carries none of the banned substrings `agent`, `inferred`, `assumed`, `presumed`, `unruled`, `auto-approv` or
  `on behalf`, `S.agent_marker`.
- Each section has exactly the line `**Relay path:** orchestrator AskUserQuestion, main session, no subagent`,
  `S.relay`.

Also, SECTIONS == SELECTIONS == RELAY (`S.counts`), and the preamble holds no selection or relay line.

**Banned words also apply to labels and descriptions** (`83-SITTING-CHECK.py.txt:147-149`). No option text may
contain "agent". Write "dispatch prompt" and "executor", never "agent".

**Answered-form rehearsal** (`build_form`, with FORMS and a pre-registered FORM_TRUTH). Built in memory from the
committed packet. The truth table below assumes the recommended order in § Sitting rows (P84-16 = CHECK83-PIN), with
11 routes to Phase 85 and 5 to Phase 86:

| Form | Choice | ITEMS | ROWS | ASKS | ACCEPT | DECLINE | ROUTES 85/86 | SECTIONS | UNRULED | PROBLEMS |
|---|---|---|---|---|---|---|---|---|---|---|
| A | all option 1 | 16 | 15 | 1 | 16 | 0 | 0/0 | 16 | 0 | 0 |
| B | all option 2 | 16 | 15 | 1 | 0 | 16 | 11/5 | 16 | 0 | 0 |
| C | odd n 1, even n 2 | 16 | 15 | 1 | 8 | 8 | 5/3 | 16 | 0 | 0 |
| D | A + a follow-up section on P84-12 | 16 | 15 | 1 | 16 | 0 | 0/0 | 17 | 0 | 0 |
| P | only P84-01..04 answered | 4 | 4 | 0 | 4 | 0 | 0/0 | 4 | 12 | 12 |

Form C's even rows are P84-02, 04, 06, 08, 10, 12, 14 and 16. Their routes are 85, 85, 85, 86, 85, 85, 86 and 86.
If the planner changes an order or a route, the truth table must be recomputed by hand **before** the check's code is
written (memory: pre-register ground truth). Rehearse every form, not only the unruled packet (memory: rehearse over a
ruled record).

### Anti-Patterns to Avoid
- **Reading REQUIREMENTS.md at HEAD in R-SUM.** It goes red at the v7.2 close, when the file is replaced.
- **A whole-file `git log -- <path>` per judged file.** It costs about 0.65 s each, measured. Use the one-pass log.
- **Judging the working tree.** D84-05 forbids it, and the end suite must read its frozen commit.
- **`with pytest.MonkeyPatch.context() as monkeypatch:`.** It is a red in
  `tests/test_demo1b_consumption_record.py:1197` (rule u, `_REBIND_BANNED_EXCEPT_AS_PARAMETER` :925).
- **Grouping 7b/7c or 7f/7g** (D84-07).
- **Putting the CHECK83-PIN figure `PROBLEMS 1` in the packet.** It is stale (see Summary point 3).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| HEAD tree and blob reads | a new git wrapper | `demo1a_git_reader` (`resolve_head_commit`, `walk_blobs`, `read_blob_bytes`) | D84-05; hardened env and allowlist |
| Commit history per path | a parent walk with `read_commit` | one `git log --name-only -- .planning/phases` | a parent walk from HEAD grows with every later commit (5318 commits at HEAD) |
| Abbreviated sha resolution | regex + `rev-parse` per token | `git cat-file --batch-check` (one call; reports `ambiguous` and `missing`) | handles ambiguity and non-commit objects |
| Sitting-record parsing | a new parser | copy `83-SITTING-CHECK.py.txt` `parse_packet`/`parse_sitting`/`build_form` + SITCHECK `routes_of` | proven over 3 sittings |
| Estimates validation | a custom check | `tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` | sorted, LF and summary-line rules already enforced |

## Shard assignment (measured; 84-01 Task 2)

Precedent: `7a62d306bf` (82-01 Task 2).

1. Commit the test file **first**, alone. `tests/test_demo3_debt_suite_measurement.py:424`
   `test_the_manifest_untracked_files_are_pinned` reads the *working* manifest against the HEAD tracked set, so a
   manifest listing a not-yet-committed file fails it.
2. Single-file run, in the background, with the process check first:
   `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py`.
   Record `N passed in Xs` exactly.
3. `tests/suite_shards.json`. Shard-1 is the lowest shard (545.67 s; others 1037.48, 3584.91, 1472.22, 923.44,
   2663.63, measured). Then:
   - insert `"tests/test_planning_record_frontmatter.py"` into shard-1's `files` **after**
     `"tests/test_demo5_semantics_table.py"` and **before** `"tests/test_v67_outcome_record.py"` (sorted;
     `partition_problems` refuses unsorted, `tests/test_suite_shard_partition.py:364`);
   - shard-1 `collected` 311 -> 311 + N, and `unsharded_collected` 10005 -> 10005 + N, where N is the collected count
     of the file, including parametrised legs (`count_problems` :180 needs the sum to be equal and >= the AST floor);
   - `seconds` stays 545.67.
4. `tests/suite_estimates.json`. Insert `{"path": "tests/test_planning_record_frontmatter.py", "seconds": X,
   "summary_line": "N passed in Xs"}` between the `tests/test_demo5_semantics_table.py` and
   `tests/test_run_service_applicability_pin.py` entries. Entries are sorted by path; this was measured sorted at HEAD.
   - The file must stay LF-only with a trailing LF.
   - The summary line must have no ` (h:mm:ss)` suffix
     (`tests/test_suite_shard_six_tools.py:355`).
   - `seconds` must equal the summary line's figure (:314).
   - A line with warnings, such as `"N passed, 2 warnings in Xs"`, is accepted (:340).
5. Commit both JSON files together by explicit path.

**Verify-set gates for 84-01** (D5GOV-01, `.planning/milestones/v7.0-REQUIREMENTS.md:189-192`, plus the sweeps a new
test file trips):

| Gate | Why it applies |
|---|---|
| `tests/test_suite_shard_partition.py` | partition, sorted order, sum and AST floor (red between the test commit and the manifest commit; green after) |
| `tests/test_run_service_pins.py` | D5GOV-01 four (pins src prefixes; a test file cannot trip it, but it is in the set) |
| `tests/test_run_service_crash_matrix.py` | D5GOV-01 four (about 696 nodes, 82-01-PLAN.md:135) |
| `tests/test_demo0_component_discovery.py` | D5GOV-01 four |
| `tests/test_suite_shard_six_tools.py` | estimates file rules |
| `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` | manifest vs tracked set (T-82-12 precedent) |
| `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | sweeps every `tests/**/*.py` (rules a-x) |
| `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` | sweeps every tracked test (rules a-e; `SWEEP_HOME` excludes only itself) |
| `tests/test_lint_line_length_regression.py` | 100-column and tab/wide-character gates over tracked `.py` (run after the commit; the surface is tracked files) |
| `tests/test_planning_record_frontmatter.py` | itself (D84-14) |

**Contents the sweeps forbid in the new file** (measured from the sweep sources):
- `monkeypatch` bound by anything but a parameter;
- the string fragments `DEMO1B-CONSUMPTION`, `v4.1-MILESTONE-AUDIT`, `hayes_verify.demo1b_run`, `CONSUMPTION.json`
  and `AUDIT.md` (so never write a `...-MILESTONE-AUDIT.md` path literal);
- `v6.7-RISKMVP-CONSUMPTION` and `v6.7-MILESTONE-AUDIT`;
- any call named `run`/`main`/`replay` with the keyword `repository_root=REPO_ROOT` (v6.7 rule d). The keyword
  `cwd=REPO_ROOT` on `subprocess.run` is allowed;
- the name `inspect` rebound;
- non-ASCII characters (lint wide-character gate);
- lines over 100 columns.

`subprocess` is allowed here. The AA4 import-confinement gate only covers `aa4_`/`test_aa4_` names
(`tests/test_aa4_suite_offline.py:524-535`). Demo1b rule (l) bites only in a source that knows the run module.

## Runtime State Inventory

Not a rename or refactor phase. Omitted.

## Pre-registered figures (measured at HEAD 668539db5c; the 84-02 check must reproduce these)

### AUD71-1 (META-71), the 24 SUMMARYs of 79-83 (HEAD blobs)
- `SUMMARIES 24`, `NOKEY 7` (81-01, 81-02, 81-03, 82-01, 82-02, 82-03, 82-04), with `requirements:` **17**, with
  `requirements-completed` **0**.
- **Rule E (exact)**, a frontmatter line containing the literal `contributes; not complete`: **6**. They are 83-01,
  83-02 and 83-03 (inline `#` on the `requirements:` line), 83-05 (`status: contributes; not complete`), and 83-08 and
  83-09 (`requirements_note:`).
- **Rule N (with notes)**, a frontmatter line matching `contributes.*not complete`: **8**. Rule E's six plus 83-06
  `requirements_note: contributes (pre-registration and the frozen commit); not complete` and 83-07
  `requirements_note: contributes (the end-suite run half); not complete`.
- **Archive**: `.planning/milestones/v7.1-ROADMAP.md:305-306` "7 of them mark the ids 'contributes; not complete'".
  It matches neither rule (D84-12).

### AUD71-2 (Nyquist)
`79 missing`, `80 missing`, `81 approved/true/true`, `82 approved/true/true`, `83 draft/false/false`.

### AUD71-3 (instants; setter by the Pattern 1 algorithm; cited-commit check by the clause-(c) regex)

| File | Instant | (a) | Setter (UTC) | (b) | Cited tokens / resolved commits / later than instant |
|---|---|---|---|---|---|
| 79-VERIFICATION | 2026-12-09T21:10:00Z | set | 7802c71546 2026-12-09T20:32:50Z | **LATE** | 10 / 4 / 0 |
| 80-VERIFICATION | 2026-12-09T23:30:00Z | set | 7e14005019 2026-12-09T22:58:48Z | **LATE** | 10 / 9 / 0 |
| 81-REVIEW | 2026-12-09T00:00:00Z | **ZERO** | 46e480d53e 2026-12-10T03:14:23Z | ok | 1 / 1 / **1** (22f7c56b04) |
| 81-VERIFICATION | 2026-12-09T23:00:00Z | set | bdfd297845 2026-12-10T03:20:02Z | ok | 1 / 1 / **1** (22f7c56b04 = 2026-12-10T01:54:34Z) |
| 82-REVIEW-GAPS | 2026-12-10T00:00:00Z | **ZERO** | c756ac77df | ok | 2 / 1 / **1** (3585aa8a6e) |
| 82-REVIEW | 2026-12-10T20:02:02Z | set | e943400566 2026-12-10T20:04:11Z | ok | 1 / 1 / 0 |
| 82-VERIFICATION | 2026-12-10T23:50:00Z | set | 9aecb4430a 2026-12-10T23:51:03Z | ok | 12 / 12 / 0 |
| 83-REVIEW-2 | 2026-12-11T00:00:00Z | **ZERO** | 633f2e3ca7 | ok | 2 / 2 / **2** (04ae4eb032, 7257e33bc0) |
| 83-REVIEW | 2026-12-11T00:00:00Z | **ZERO** | 7fa55d3f29 | ok | 1 / 1 / **1** (3764639e2f) |
| 83-VERIFICATION | 2026-12-11T00:00:00Z | **ZERO** | 4b6203e35f | ok | 7 / 7 / **6** |
| 83-REVIEW-RULINGS | (no `reviewed:` key) | — | — | — | not judged |

Every file's setter equals its add commit: no v7.1 VERIFICATION or REVIEW was rewritten. Disclosure for the record:
the archive (`v7.1-ROADMAP.md:313`) says 81-VERIFICATION is "before the 81-REVIEW commit it cites (46e480d53e)". The
file does not cite `46e480d53e` by hash; it names `81-REVIEW.md`. Clause (c) catches it through the cited
`22f7c56b04` instead.

### AUD71-4 (errata; files byte-identical)
1. `c63cfc99df` appears in exactly 1 file of the 83 dir (`83-VERIFICATION.md`, :16). It is
   `2026-12-06T17:28:43-05:00 docs(74-02): sitting records ...`.
2. `83-CLASS-END.txt` has 11 `CLASS83 PRE ` lines, tagged R66-C01..06 and R66-C09..12 (10) plus **R71-E1** (1),
   against `83-VERIFICATION.md:15`.
3. The last `<threat_model>` blocks: 79-01 has 11 rows (10 mitigate), 79-02 has 16 (16) and 79-03 has 12 (12), a total
   of **39 rows, 38 mitigate**, against `79-VERIFICATION.md:95` "38 rows ... 37".

### Frozen-checker state at HEAD (for V79-W1, CHECK83-PIN and CR83G-IN-02 evidence)

| Command | Output | Exit |
|---|---|---|
| CHECK79 `--check-record .planning/phases/79-.../79-PREREG.json` | `PROBLEM sources: tests/suite_shards.json sha256 2cf1402e... != 724a88ce...`, `PROBLEMS 1` | 1 |
| CHECK83 `--check-record .planning/phases/83-.../83-PREREG.json` | 5 problems: `expected_pass: re-derived 20, expected 56`; `expected_pass: record differs from the re-derivation`; `param ids: record 0 vs predictions 9`; `REQ_NAMES 0 or FIXITEM 10 differ (34, 10)`; `sources: .planning/REQUIREMENTS.md sha256 000fb576... != 676dc5bb...`; then `PROBLEMS 5` | 1 |
| CHECK83 `--check-record ... --at aa49d2aa72` | `PROBLEMS 0` | 0 |
| ENDCHK `--check .planning/v7.1-DISPOSITION.md` | `ROWS 65`, `EXTRA 37`, `PROBLEMS 0` | 0 |
| DEBTCHECK `--check-record .planning/v7.1-RECORD-DEBT-RULINGS.md --sitting .../80-SITTING-RULINGS.md` | `ITEMS 10`, `PROBLEMS 0` | 0 |
| `grep -c R79-03 .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json` | `0` | — |

After 84-01 commits `tests/suite_shards.json`, CHECK83 at HEAD is expected to add a sixth problem, the
`tests/suite_shards.json` pin. `--at aa49d2aa72` should stay 0 `[ASSUMED: --at reads sources at the commit, inferred
from the 0 result; re-measure at packet time]`. **The packet must quote the figure measured at its own commit.**

## Sitting rows (16 = 15 items + 1 extra ask; proposed order and routes)

The order is an agent pick, and the CONTEXT allows reordering. The last `AskUserQuestion` call holds the four
"frozen-checker pin" rows (CR83G-IN-02, V79-W1, V79-W2, CHECK83-PIN), so related rows are ruled together, and
CHECK83-PIN is P84-16. Calls: 01-04 | 05-08 | 09-12 | 13-16.

**Shared Phase 85 vehicle for record-only declines.** Q4 and REQUIREMENTS § Out of Scope forbid backfilling any <= 83
file, so a declined record item becomes an entry in a new correction record. The record is
`.planning/v7.2-RECORD-DEBT-CORRECTIONS.json` (proposed), enforced by
`test_the_record_debt_corrections_cover_every_declined_item` (proposed) in `tests/test_v72_record_debt_corrections.py`
(proposed). This is the v7.1 P80 Decline form, which was never exercised: neither file exists at HEAD, measured. A new
test file in Phase 85 again needs the shard procedure.

| # | Item | Header | One-line evidence (measured) | Proposal + reason | Decline route (phase; named test or plant) |
|---|---|---|---|---|---|
| P84-01 | AUD71-1 | AUD71-1 | 24 SUMMARYs of 79-83: 7 no key, 17 `requirements:`, 0 `requirements-completed`; "contributes; not complete" 6 (exact text), 8 (with 83-06/83-07 notes); archive says 7 | Accept: Q4 retires record-only debt by ruling; R-SUM prevents recurrence from 84 | **85**: corrections record entry; `test_the_record_debt_corrections_cover_every_declined_item` |
| P84-02 | AUD71-2 | AUD71-2 | VALIDATION: 79, 80 missing; 81, 82 approved/true/true; 83 draft/false/false | Accept: Q4; R-VAL prevents recurrence | **85**: same test |
| P84-03 | AUD71-3 | AUD71-3 | 5 of 10 judged instants are T00:00:00Z placeholders (81-REVIEW, 82-REVIEW-GAPS, 83-REVIEW, 83-REVIEW-2, 83-VERIFICATION); 79 and 80 post-date their setter commits; 81-VERIFICATION predates cited 22f7c56b04 | Accept: Q4; R-INST (a)(b)(c) prevents recurrence | **85**: same test |
| P84-04 | AUD71-4 | AUD71-4 | three errata: c63cfc99df wrongly listed (83-VER:16); 11 PRE = 10 R66-C* + R71-E1 (83-VER:15); 39 rows / 38 mitigate, not 38/37 (79-VER:95) | Accept: already "Disclose as errata" (C8); the debt record restates them | **85**: same test (three corrections as entries) |
| P84-05 | AUD71-7a | AUD71-7a | 80-02 verify `grep -c '^UNRULED '` cannot match SITCHECK's `PROBLEM S.unruled UNRULED P80-NN` (80-VER:97-99); the figure 36 was confirmed by another grep | Accept: the check was right; plans are not edited after the fact | **85**: corrections record entry with the working command; same test |
| P84-06 | AUD71-7b | AUD71-7b | T-80-04 enforced by `C:/temp/v71-p80/80-01-rehearse.py`, untracked, sha256 `3e5f738f4284e3800a69b84e9a1d52728bbeff6903dcab07d8164b852a94daf3`; reads a scratch draft | Accept: a rehearsal of a pre-sitting draft; SITCHECK and DEBTCHECK check the committed records | **85**: commit it as `.planning/v7.2-SCRATCH-80-01-rehearse.py.txt` with that sha256 and an "unproven bytes" disclosure; `test_the_committed_scratch_copies_match_their_recorded_sha256` (proposed) in `tests/test_v72_record_debt_corrections.py` |
| P84-07 | AUD71-7c | AUD71-7c | T-80-34..36 enforced by `C:/temp/v71-p80/80-03-routecheck.py`, untracked, sha256 `7c2d01f11d2a72054cde8c1cd5fbcb301f09d14f5b7fa908bb2681ca84495c65`; it reads `git diff -U0 HEAD`, so it is vacuous after the commit | Accept: same reason; it cannot be made durable after the fact | **85**: `.planning/v7.2-SCRATCH-80-03-routecheck.py.txt` + sha256 + disclosure; same scratch-copy test |
| P84-08 | AUD71-7d | AUD71-7d | DEBTCHECK `dispatch_figure` refusal for output lacking `PLANS`/`PROBLEMS` (:104-106) has no plant; only the sha plant (:367-369) fires `D.dispatch` | Accept: the sub-id fires via the sha leg; the v7.1 record is closed | **86**: plant `tally: output lacking its TALLY line` in `86-PREREG-CHECK.py.txt` (CDEND-01). It inherits CHECK83's sub-check read `fix_items` (CHECK83 :341-358: pinned sub-check sha, then the last output line must be the TALLY line), the same leg class as DEBTCHECK's dispatch read |
| P84-09 | AUD71-7e | AUD71-7e | SITCHECK `S.oasynth` `resolve` clause (:232-235; `git cat-file -e` :64; `resolve=` injectable :218) has no plant; the plants at :469-474 cover only "line missing" and "a section names it" | Accept: same reason | **86**: plant `closed evidence commit does not resolve` (an injected resolve returns False, expecting `END.commit_unresolved` alone) in `v7.2-END-DISPOSITION-CHECK.py.txt` (CDEND-03). It inherits ENDCHK's `git cat-file -e <sha>^{commit}` (:85) and the OA-SYNTH `closed_evidence` commits (:56, :359-364) |
| P84-10 | AUD71-7f | AUD71-7f | 81-02 Task 1 test block appended by quoted heredoc (81-VER:178-180); the result was checked LF-only, 28 collected, ruff and line-length pass | Accept: past, and the result was checked; the forward mitigation is the dispatch prompt | **85**: `test_new_plans_name_the_write_tool_rule` (proposed) in `tests/test_v72_record_debt_corrections.py`, a floor-85 sweep of committed `<N>-*-PLAN.md` for the literal rule line (the pinned `EXECUTOR-DISPATCH-TEMPLATE.md` is read by 3 tests and should not be edited) |
| P84-11 | AUD71-7g | AUD71-7g | 83-03 Task 2 test block appended by shell append (83-03-SUMMARY:44-45); no denial | Accept: same as 7f | **85**: same test as 7f |
| P84-12 | CR83-IN-03 | CR83-IN-03 | `scripts/demo5_real_render.py:286-287` nested `_limitation_hits`, :301 `_guarded`; `tests/test_demo5_real_render_driver.py:635` pins `"error _limitation_hits: PlantedError"` in the test at :622, which is named once in `.planning/v7.1-DISPOSITION.md` | Accept: cosmetic operator text; a fix changes a pinned assertion of a v7.1-named test | **85**: pass the step name `limitations`; change only the :635 expectation to `error limitations: PlantedError`, keeping the test name (ENDCHK `END.test_missing`, trap 8); `test_a_claim_values_failure_is_a_hit_not_a_traceback` |
| P84-13 | CR83G-IN-02 | CR83G-IN-02 | ENDCHK :58 `SITCHECK_SHA256` repeats CHECK83 `SIT_C`; the self-test reads it by regex at :651-654 and reports `none` on a format change | Accept: CHECK83 is byte-frozen, so the regex target cannot change | **86**: plant `pin regex without a match is a problem` in `v7.2-END-DISPOSITION-CHECK.py.txt` (no `none` fallback; a missing match is a self-test FAIL) |
| P84-14 | V79-W1 | V79-W1 | CHECK79 `--check-record` at HEAD: `tests/suite_shards.json` pin 724a88ce vs 2cf1402e, `PROBLEMS 1`; CHECK79 has no `--at` mode | Accept: a frozen checker's pin of a file the procedure re-measures; disclosed under D80-05, and Q6 needs a disposition | **86**: plant `source pins are judged at the frozen commit` in `86-PREREG-CHECK.py.txt` (`--check-record --at <frozen>` clean while HEAD differs) |
| P84-15 | V79-W2 | V79-W2 | `grep -c R79-03 .planning/suite-runtime/SUITE-MEASURE-PHASE-79.json` = 0; R79-03 is recorded in 79-RULINGS.md and the archive | Accept: a committed measurement record is not edited | **85**: corrections record entry naming R79-03 next to the measurement record; `test_the_record_debt_corrections_cover_every_declined_item` |
| P84-16 | CHECK83-PIN (EXTRA) | CHECK83-PIN | CHECK83 `--check-record` at HEAD: `PROBLEMS 5` (REQUIREMENTS.md rewritten at 1d0fa4a0d6; expected 6 after the 84-01 manifest commit); with `--at aa49d2aa72`: `PROBLEMS 0` | Accept: the result of record reproduces at FROZEN1 with `--at`; the HEAD failure is moved sources, not a defect | **86**: same plant as V79-W1, `source pins are judged at the frozen commit` in `86-PREREG-CHECK.py.txt` |

**Route totals:** Phase 85 has 11 (P84-01..07, 10, 11, 12, 15). Phase 86 has 5 (P84-08, 09, 13, 14, 16). The
planner may change the names, but each Decline option must carry its phase and one backticked name, and the ROUTE
line must match (`S.route`).

## Common Pitfalls

### Pitfall 1: R-SUM reads REQUIREMENTS.md at HEAD
**What goes wrong:** at the v7.2 close REQUIREMENTS.md is replaced, `CDREC-01` disappears, and every 84-86 SUMMARY goes
red in v7.3.
**How to avoid:** read REQUIREMENTS.md and the PLAN at the SUMMARY's add commit (oldest history entry).
**Warning sign:** a leg that passes only because HEAD happens to hold the v7.2 file.

### Pitfall 2: CHECK83-PIN figure taken from CONTEXT
**What goes wrong:** the packet says `PROBLEMS 1`; HEAD prints 5, and 6 after 84-01.
**How to avoid:** the 84-02 re-measure pass runs both CHECK83 commands, at HEAD and with `--at aa49d2aa72`, and quotes
the measured figures.

### Pitfall 3: A vacuity rule that turns red mid-phase
**What goes wrong:** "each rule judged >= 1 once a SUMMARY exists" fails after 84-01-SUMMARY, because R-VAL and R-INST
have nothing to judge until VERIFICATION or REVIEW exist.
**How to avoid:** use the judged == coarse-count cross-check per rule, plus the 84-dir presence anchor.

### Pitfall 4: 84-VERIFICATION committed `passed` while 84-VALIDATION is still the plan-phase draft
**What goes wrong:** R-VAL goes red at the verification commit. The plan-phase step writes VALIDATION.md as `draft` /
`false` / `false`.
**How to avoid:** 84-04, or the orchestrator before the verifier commit, sets `84-VALIDATION.md` to a non-draft status
(for example `approved`, the 81/82 form) with `nyquist_compliant: true` and `wave_0_complete: true`, commits it, and
runs the recurrence test. Only then is VERIFICATION committed, and the test runs again after it.

### Pitfall 5: Placeholder or rounded instants from the verifier or code reviewer
**What goes wrong:** gsd agents write `T00:00:00Z` (the AUD71-3 class), or an instant before the last commit they cite
(clause c).
**How to avoid:** the dispatch tells the verifier and reviewer to write the current UTC instant
(`date -u +%Y-%m-%dT%H:%M:%SZ`) *after* every commit they cite exists. The orchestrator checks the line before
committing and runs the recurrence test after. If REVIEW gets an appended section citing a newer commit, the
`reviewed:` line must be re-set in the same commit; (b) then judges the new setter.

### Pitfall 6: Estimates/manifest order and form
**What goes wrong:** unsorted entries, a ` (0:01:12)` suffix, collected not bumped, or the manifest committed before
the test file. Each one is red.
**How to avoid:** follow § Shard assignment exactly. Expect `test_every_test_file_is_assigned_to_exactly_one_shard` to
be red between the two commits and green after.

### Pitfall 7: Sweep tripwires inside the new test
**What goes wrong:** a string literal naming a milestone audit file (`...AUDIT.md`), `monkeypatch` rebinding,
`run(..., repository_root=REPO_ROOT)`, an em dash, or a 101-column line.
**How to avoid:** run the two sweep nodes and the lint gate in 84-01's verify set (§ Shard assignment table).

### Pitfall 8: Banned words in packet options
**What goes wrong:** an option description containing "agent" (for example "dispatch prompt to the agent") fires
`S.packet_shape`.
**How to avoid:** the packet check runs in 84-02 before the sitting, and the self-test includes that plant.

### Pitfall 9: Executors and forbidden git undo / scratch escape
**What goes wrong:** an executor runs `git checkout --` to revert (memory, 19-10), or leaves scratch files in the
tree.
**How to avoid:** name the hand-revert path (Edit/Write back from `git show HEAD:<path>` bytes) in every dispatch, and
compare the full porcelain count (266 + intended) after every executor.

### Pitfall 10: Piped exit codes
**What goes wrong:** `cmd | tail -1` reports tail's exit status, which hid `PROBLEMS 5` as EXIT 0 in this session's
first probe.
**How to avoid:** redirect to a file, `echo EXIT=$?`, then read the file.

### Pitfall 11: History simplification at merges
**What goes wrong:** a path-limited `git log` skips some merge-side commits. HEAD history holds 6 merges, all older
than v7.2. A future merge carrying a VERIFICATION edit could hide the setter.
**How to avoid:** accepted risk on a linear branch `[ASSUMED]`. If it ever matters, add `--full-history`.

## Code Examples

The history pass and setter search. These are pure helpers in the test file, using only the standard library and the
four-verb reader.

```python
# Source: this research's probe (scratch inst84.py), restructured; reader API at
# src/hayes_verify/demo1a_git_reader.py:421/534/626
def _git(*args: str, stdin: bytes | None = None) -> bytes:
    done = subprocess.run(["git", *args], cwd=REPO_ROOT, input=stdin,
                          capture_output=True, check=True)
    return done.stdout

def history(commit: str) -> dict[str, list[tuple[str, int]]]:
    """path -> [(sha, committer epoch), ...] newest first, for every phase file."""
    out = _git("log", "--no-renames", "--format=%x00%H %ct", "--name-only",
               commit, "--", ".planning/phases").decode("utf-8")
    paths: dict[str, list[tuple[str, int]]] = {}
    for chunk in out.split("\x00")[1:]:
        head, *names = chunk.strip("\n").split("\n")
        sha, ct = head.split(" ")
        for name in filter(None, names):
            paths.setdefault(name, []).append((sha, int(ct)))
    return paths

def setter(versions: list[tuple[str, int, str | None]]) -> tuple[str, int] | None:
    """versions: newest first, (sha, ct, line value or None). The latest commit that changed it."""
    for i, (sha, ct, value) in enumerate(versions):
        older = versions[i + 1][2] if i + 1 < len(versions) else None
        if value != older:
            return sha, ct
    return None

RULES = (("sum", rule_sum), ("val", rule_val), ("inst_a", rule_inst_a),
         ("inst_b", rule_inst_b), ("inst_c", rule_inst_c))

def judge(commit: str, floor, rules=RULES) -> tuple[list[str], dict[str, int]]:
    ...  # enumerate >= floor at `commit`, apply each rule; return problems and judged counts

def test_r_inst_is_load_bearing() -> None:
    problems, _ = judge(PINNED, floor=79)
    assert any("81-VERIFICATION.md" in p and "(c)" in p for p in problems)
    dropped = tuple(r for r in RULES if r[0] != "inst_c")
    problems, _ = judge(PINNED, floor=79, rules=dropped)
    assert not any("81-VERIFICATION.md" in p and "(c)" in p for p in problems)
```

The CHECK83 commands for the packet (redirect, never pipe):
```
./.venv/Scripts/python.exe -B .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt --check-record .planning/phases/83-end-suite-disposition-closure/83-PREREG.json > "$SP/c83-head.txt" 2>&1; echo EXIT=$?
./.venv/Scripts/python.exe -B .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt --check-record .planning/phases/83-end-suite-disposition-closure/83-PREREG.json --at aa49d2aa72 > "$SP/c83-at.txt" 2>&1; echo EXIT=$?
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| D80-09: recurrence check deferred | Q4: forward check from phase 84 | v7.2 start rulings (26bbc23764) | the new test file |
| `requirements:` + free-text "contributes" | `requirements-completed` / `requirements-contributed` flow lists | D84-01 | v7.2 dispatches must name both keys; the gsd template already asks for `requirements-completed` (`~/.claude/get-shit-done/templates/summary.md:41`) |
| R-INST (b) bound = add commit (REQUIREMENTS CDREC-01 text) | bound = commit that last set the line | D84-04 | record as a refinement under REQUIREMENTS § Enforcement; equal to the add commit for every v7.1 file (measured) |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The whole recurrence file runs in about 6 s (walk_blobs 3.5 s + about 2 s of history) | Pattern 1 | Only the estimates figure; it is measured by the single-file run anyway |
| A2 | CHECK83 `--at aa49d2aa72` stays `PROBLEMS 0` after 84-01 changes `tests/suite_shards.json` | Pre-registered figures | The CHECK83-PIN evidence line; re-measure at packet time |
| A3 | Path-limited `git log` without `--full-history` finds every setter on this linear branch | Pitfall 11 | A missed setter after a future merge; low |
| A4 | The Decline routes, test names and plant names in § Sitting rows (all "(proposed)") | Sitting rows | The planner may rename; renames recorded under REQUIREMENTS § Enforcement |
| A5 | Each plan in Phase 84 (including orchestrator-only 84-03) writes a SUMMARY | Pattern 1 / Pitfall 3 | If 84-03 writes none, R-SUM judges three files; no failure |

## Open Questions (RESOLVED)

1. **Does 84-03 (orchestrator-only) write `84-03-SUMMARY.md`?**
   - The precedents 80-03 and 83-09 did. If it does, its frontmatter needs `requirements-completed` and/or
     `requirements-contributed`, with ids drawn from 84-03-PLAN's `requirements:` list.
   - Recommendation: yes, `requirements-completed: []` and `requirements-contributed: [CDDISP-01, CDDISP-02]`. 84-04
     completes CDDISP-01/02 and CDREC-02 once both checks print `PROBLEMS 0`.
   - RESOLVED: 84-03 writes `84-03-SUMMARY.md` with `requirements-completed: []` and
     `requirements-contributed: [CDDISP-01, CDDISP-02]` (adopted in 84-03).
2. **The R-VAL "not draft" status word.**
   - 81/82 use `approved`. DEBTCHECK v7.1 counted only `complete` as compliant.
   - Recommendation: R-VAL refuses `draft` and a missing status only, as D84-02 says, and the 84-VALIDATION uses
     `approved`.
   - RESOLVED: the status word is `approved`; R-VAL refuses `draft` or a missing status (adopted in 84-04 Task 3
     and in the 84-01 `val` rule).
3. **The CHECK83-PIN wording in REQUIREMENTS/ROADMAP.**
   - D84-09 cites `PROBLEMS 1`. The record should disclose the measured 5 (or 6) with its cause, as an errata note.
     Locked decisions are not edited.
   - RESOLVED: the CHECK83-PIN errata, with the figure measured at the packet's own commit, goes in the 84-02
     packet's `## Errata` section; 84-CONTEXT.md is not edited (adopted in 84-02).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | everything | yes | 3.12.10 | none (T-1-28) |
| pytest | 84-01 | yes | 8.4.2 | — |
| git | history reads, checks | yes | 2.56.1.windows.2 | — |
| ruff | lint of edited files | yes | 0.16.3 | — |
| `C:/temp/v71-p80/80-01-rehearse.py`, `80-03-routecheck.py` | P84-06/07 evidence (sha256) | yes (outside repo) | sha256 above | evidence only |
| `.pytest-temp` dangling links | pytest runs | 0 found | — | do not delete during a gate |

No missing dependency blocks execution.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (venv) + standard-library `.py.txt` checks |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (testpaths `["tests"]`, `addopts = "--basetemp=.pytest-temp"`, never overridden) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` |
| Full suite command | not run in Phase 84 (Q5: one end suite, Phase 86) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CDREC-01 | R-SUM / R-VAL / R-INST at HEAD, floor literal 84, vacuity cross-count, load-bearing legs at the pinned commit | unit (git-reading) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` | no (Wave 0, 84-01) |
| CDREC-01 | file assigned to shard-1; estimates entry valid | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py` | yes |
| CDREC-01 | test commit precedes the first `84-*-SUMMARY.md` commit | record | `git log --diff-filter=A --format=%H -- tests/test_planning_record_frontmatter.py` is an ancestor (`git rev-list` order) of `git log --diff-filter=A --format=%H -- .planning/phases/84-*/84-01-SUMMARY.md` | n/a |
| CDREC-02 | debt figures = record; v7.1 files unchanged | record check | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --check-record .planning/v7.2-RECORD-DEBT-RULINGS.md --sitting .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md` gives `PROBLEMS 0`; `--self-test` gives `SELF-TEST n/n` | no (84-02) |
| CDREC-02 | no cited file edited | command | the § Pattern 3 `git diff --quiet 7a31b0fd21 HEAD -- $P` gives `EXIT=0` over 38 files | n/a |
| CDDISP-01 | every row ruled, verbatim, relay, counts | record check | `./.venv/Scripts/python.exe -B .planning/phases/84-.../84-SITTING-CHECK.py.txt --check-record <sitting> --packet <packet>` gives `ROWS 15`, `ASKS 1`, `PROBLEMS 0`, no `UNRULED`; `--self-test` covers forms A/B/C/D/P | no (84-02) |
| CDDISP-01 | the human ruling itself | manual-only | `checkpoint:human-verify` (84-03), orchestrator `AskUserQuestion`; no test can settle a ruling | n/a |
| CDDISP-02 | each Decline names phase 85/86 + name | record check | the same check's `S.route` leg; `--routes` lists each route | no (84-02) |

### Sampling Rate
- **After every commit that adds or changes a SUMMARY, VALIDATION, VERIFICATION or REVIEW** (D84-14): run the quick
  command, after the commit.
- **Per plan:** the plan's verify set (84-01: the § Shard assignment table).
- **Phase gate:** the recurrence test, both `.py.txt` checks (`--self-test` and `--check-record`), the v7.1 diff
  command and the sitting record `cmp`, all green before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_planning_record_frontmatter.py` covers CDREC-01 (84-01)
- [ ] `tests/suite_shards.json` / `tests/suite_estimates.json` entries (84-01)
- [ ] `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` covers CDREC-02 (84-02)
- [ ] `84-SITTING-CHECK.py.txt` covers CDDISP-01/02 (84-02)
- [ ] `84-VALIDATION.md` set non-draft, `nyquist_compliant: true`, `wave_0_complete: true` before 84-VERIFICATION
  (D84-02)

## Security Domain

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | — |
| V3 Session Management | no | — |
| V4 Access Control | yes (who may rule) | developer-only rulings via orchestrator `AskUserQuestion`; sitting check `S.relay`/`S.agent_marker` |
| V5 Input Validation | yes | strict frontmatter regexes; fail-closed parsing in the test and checks |
| V6 Cryptography | no (sha256 used as an integrity pin only) | `hashlib.sha256` |

### Threat rows the plans should carry (each with its named check, per CLAUDE.md)

| Threat | STRIDE | Disposition | Named enforcing check |
|---|---|---|---|
| An agent-authored or relayed selection recorded as a ruling | Spoofing/Repudiation | mitigate | `84-SITTING-CHECK.py.txt --check-record` (`S.agent_marker`, `S.not_offered`, `S.relay`, `S.counts`) and the 84-03 `checkpoint:human-verify` (never auto-approved) |
| The sitting record differs from what was asked | Tampering | mitigate | `S.options_drift` against the committed packet, plus `cmp <scratch> <committed>` exit 0 in 84-03 |
| A Decline with no route | Repudiation | mitigate | `S.route` and `--routes` |
| A frozen v7.1 record edited | Tampering | mitigate | the § Pattern 3 `git diff --quiet 7a31b0fd21 HEAD -- $P` exit 0 (38 files) and the frozen-checker diff exit 0, both inside `v7.2-RECORD-DEBT-CHECK.py.txt` (`D.v71_diff`, `D.frozen`) |
| The recurrence floor quietly raised, or a vacuous glob | Tampering | mitigate | `test_the_recurrence_floor_is_pinned` (literal 84, 84-dir anchor, judged == coarse count) and `test_the_floor_is_load_bearing` |
| A rule silently disarmed | Tampering | mitigate | `test_r_sum_is_load_bearing`, `test_r_val_is_load_bearing`, `test_r_inst_is_load_bearing[a/b/c]` |
| The new test escapes a shard (coverage loss in the end suite) | DoS | mitigate | `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py`, `test_the_manifest_untracked_files_are_pinned` |
| The new test reaches the real consumption record or v6.7 record | Tampering | mitigate | `test_no_test_writes_the_real_consumption_record`, `test_no_test_writes_the_real_v67_record` in the 84-01 verify set |
| The wrong interpreter analyses a sibling worktree (T-1-28) | Spoofing | mitigate | each `.py.txt` `interpreter_refusal` with its self-test leg "interpreter guard, all modes" |
| A protected-worktree mutation (T-1-11) | Tampering | mitigate | porcelain count check `git status --porcelain \| wc -l` = 266 + intended files, after every task |
| The recurrence test runs `git` subprocesses (local read-only verbs only) | Elevation | accept | read-only `log`/`cat-file` on the local object store; no network (netblock), no write verb; the same class as `tests/test_demo5_disclosure_record.py:89` |

## Sources

### Primary (HIGH confidence; codebase and git, this session)
- `.planning/phases/84-.../84-CONTEXT.md`, `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md:3842-3867`,
  `.planning/v7.2-MILESTONE-START-RULINGS.md`, `.planning/research/v7.2/RESEARCH.md`, `CLAUDE.md`
- `tests/test_demo3_debt_records.py:1143-1180`; `src/hayes_verify/demo1a_git_reader.py:100-104, 347-396, 421, 534, 626`
- `tests/suite_shards.json`, `tests/suite_estimates.json`, commit `7a62d306bf`,
  `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:98-109`
- `tests/test_suite_shard_partition.py:156-196, 338-416`;
  `tests/test_suite_shard_six_tools.py:263-370`; `tests/test_demo3_debt_suite_measurement.py:424-433`
- `tests/test_demo1b_consumption_record.py:400-421, 476-491, 652-723, 904-1208`;
  `tests/test_v67_consumption_record.py:560-759`; `tests/test_aa4_suite_offline.py:311-565`;
  `tests/test_lint_line_length_regression.py:555-1050`
- `.planning/v7.1-RECORD-DEBT-CHECK.py.txt` (full), `83-SITTING-CHECK.py.txt` (full),
  `.planning/v7.1-DISPOSITION-CHECK.py.txt:66-115, 216-345, 469-474`,
  `.planning/v7.1-END-DISPOSITION-CHECK.py.txt:1-66, 85, 341, 359-364, 649-654`,
  `83-PREREG-CHECK.py.txt:13, 341-358, 1105-1150`
- 80-SITTING-PACKET.md / 80-SITTING-RULINGS.md (formats), 82-01-PLAN.md:296-335, 547
- Probe runs: `measure84.py`, `inst84.py` (scratchpad), CHECK79/CHECK83/ENDCHK/DEBTCHECK read-only modes

### Secondary / Tertiary
- None. No web source was needed.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH. Everything is in-tree and the versions were measured.
- Architecture: HIGH. The algorithm reproduced every v7.1 finding against real history.
- Pitfalls: HIGH. Each was measured or comes from a precedent commit or test source.
- Sitting routes and names: MEDIUM. They are proposals the planner names (D84-08).

**Research date:** 2026-12-12
**Valid until:** the next commit that touches REQUIREMENTS.md, `tests/suite_shards.json`, or any frozen checker.
Re-measure the CHECK83 figures at packet time in any case.
