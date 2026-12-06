# Phase 74: The One Run & Records -- Developer Run, Consumption and Outcome - Context

**Gathered:** 2026-12-06
**Status:** Ready for planning

<domain>
## Phase Boundary

The developer runs the agent-prepared fetch command and then the run service, once each, with
`! <command>`, under:
- the appended v6.7 amendment (C73-APPEND 369a302be9);
- the recorded Go (RGATE-03, 8fd3c67eee);
- the read-only credential, held in the developer's own environment (RRUN-01).

The run service writes the v6.7 consumption record at its consumption point. The phase then:
1. commits that record;
2. writes an outcome record citing the sealed, unpromoted local package, its terminal state and the
   consumption record (RREC-02).

The phase ends at the outcome record. It does not:
- write the v6.7 close marker;
- close the milestone;
- push, merge, dispatch a workflow, activate a binding, promote evidence or mutate the target;
- start a second run.

</domain>

<decisions>
## Implementation Decisions

D74-01..D74-09 are the developer's selections through the orchestrator's own AskUserQuestion on
2026-12-06, in the main session, with no subagent between question and answer. Every selection was
the option marked "(Recommended)", with no free-text notes. The verbatim options are in
74-DISCUSSION-LOG.md. They decide how the phase prepares and records the run. They are not the
run: only the developer starts either command.

### Carried forward (not re-asked)
- **R-SR-S1, the short route** (`.planning/v6.7-SHORT-ROUTE-PROPOSAL.md`, 5219f1f4b5). Phase 74 gets:
  - no code review, no research and no pattern mapping;
  - the plan-checker once per plan, with a second round only on a blocker.
  - A finding that would not stop the run is carried, not fixed. v6.7 is done once the run has
    happened and its outcome is recorded.
- **The amendment** (CLAUDE.md § "v6.7 scope amendment -- one-run acceptance of RiskMVP at
  42aa362c"):
  - one run, RSA-V67-RISKMVP-42AA362C, profile 2.0.3 digest `7f1d625f...`, 21 controls;
  - read-only access, through the fetch command of `docs/v67_run_package/RUN_PACKAGE.md` only;
  - one local run store under the developer's chosen absolute store root, separate from the
    retained-set parent;
  - no agent holds the credential or starts either command.
- **The command templates and walkthrough** in `docs/v67_run_package/` (RUN_PACKAGE.md,
  WALKTHROUGH.md steps 3-10), pinned by `tests/test_v67_run_package.py`. They are used as they
  stand and are not edited.

### Run inputs and values
- **D74-01 -- The agent prepares the inputs and the developer checks them.** [Selected: "Agent
  prepares, you check (Recommended)"] The prep plan:
  - creates three empty directories **outside the repository**. Proposed paths:
    - `C:/temp/v67-run/retained-parent`
    - `C:/temp/v67-run/store`
    - `C:/temp/v67-run/inputs`
    The retained parent and the store must be separate, with neither inside the other (D70-05).
  - copies `RUN_REQUEST_DRAFT.json` to `inputs/RUN_REQUEST.json` and `RUN_AUTHORIZATION_DRAFT.json`
    to `inputs/RUN_AUTHORIZATION.json`, unchanged apart from the window fields (D74-02);
  - writes the two complete `!` lines, with every placeholder filled except the window, `--now` and
    `--hayes-commit`, which are bound at the sitting.
  - The developer reviews all of this before anything runs.
  - Not inside the repository: an in-repo directory risks the whole-repo walkers and the
    `.gitignore` population pin.
- **D74-02 -- The window, `--now` and `--hayes-commit` are bound at the sitting.** [Selected: "Bound
  at the sitting (Recommended)"]
  - Just before the fetch, the orchestrator proposes:
    - a window starting now and ending 4 hours later (`window_start_utc` / `window_end_utc` in the
      authorization copy);
    - a `--now` instant inside that window;
    - `--hayes-commit` = HEAD at that moment.
  - The developer confirms the values, and only then are they written into the copy and the run
    line.
  - Nothing is committed between the HEAD binding and the run start.

### Refusals
- **D74-03 -- A refusal before the consumption point stops the phase and goes to the developer.**
  [Selected: "Stop and ask you (Recommended)"]
  - This covers a run start refused before its consumption point, so that no
    `.planning/v6.7-RISKMVP-CONSUMPTION.json` was written. Examples: exit 35 argument refusals,
    including `SVC_STORE_RETAINED_OVERLAP`, and store or applicability refusals before the
    consumption point. The test of "before the consumption point" is whether the record exists.
  - The refusal is recorded verbatim, marked **not consumed**.
  - The agent diagnoses it and drafts a correction.
  - Any second start is a new question that the developer rules at that moment. The record states
    that the first start was refused before consumption. A ruling covers only what its question
    named.
- **D74-04 -- The fetch may repeat before the run starts. A digest mismatch is recorded, not
  retried.** [Selected: "Fetch may repeat; mismatch is recorded (Recommended)"]
  - Until the run starts, a failed fetch (network, credential or refusal) may be repeated, as
    RUN_PACKAGE.md allows (D72-03). Every attempt, with its output and exit code, goes into the
    phase record.
  - If the step-8 digest comparison differs (manifest `retained_set_sha256` against the
    fetch-printed digest), the difference is recorded in the outcome record as a finding. It never
    triggers a second run.

### Transcript and credential
- **D74-05 -- Tee to log files outside the repository.** [Selected: "Tee to files outside the repo
  (Recommended)"]
  - Each prepared `!` line tees its combined output into `C:/temp/v67-run/inputs/fetch.log` (and
    `run.log`), and reports the command's exit code on its own line.
  - The exit code is never read from the pipe.
  - The agent copies the logs into the phase record byte for byte, after the credential sweep
    (D74-06).
- **D74-06 -- A credential sweep runs before every Phase 74 commit.** [Selected: "Sweep before every
  commit (Recommended)"] Before each commit:
  - `test_no_key_material_in_repository` (`tests/test_aa4_launcher_purity.py:342`) passes;
  - a GitHub-token pattern grep (`ghp_`, `github_pat_`, `gho_`, `ghs_`, `ghu_`) over the staged
    files is empty.
  - The agent never reads, prints or echoes `HAYES_FETCH_GITHUB_TOKEN` or any other environment
    variable that might hold the credential.

### Plans and records
- **D74-07 -- Three plans.** [Selected: "Three plans (Recommended)"]
  - **74-01 prep (autonomous).** It:
    - creates the directories and the input copies (D74-01) and writes the filled lines;
    - runs a preflight that starts neither command and holds no credential;
    - commits a prep record.
  - **74-02 the sitting.** `checkpoint:human-action` and `checkpoint:human-verify`, never
    auto-approvable whatever `workflow.auto_advance` says. The orchestrator:
    - binds the D74-02 values with the developer's confirmation;
    - the developer runs `!` fetch, the agent reads `fetch.log` and the digest;
    - the developer runs `!` run, the agent reads `run.log`, the envelope and the exit code;
    - the D74-03/D74-04 branches apply here.
  - **74-03 records.** It:
    - commits the consumption record alone;
    - writes the outcome record and its test (D74-08) and the phase record with both logs;
    - ticks RRUN-01 and RREC-02 by hand;
    - closes with a verification.
- **D74-08 -- The outcome record plus one pinning test.** [Selected: "Record + one pinning test
  (Recommended)"]
  - `74-OUTCOME.md` cites:
    - the sealed local package by absolute path and sha256;
    - the terminal state and the exit code, whatever they are, including a governed stop;
    - the consumption record by path and sha256;
    - that the package is not promoted.
  - One small test checks that:
    - the cited consumption-record digest matches the committed file;
    - it is the only v6.7 consumption record;
    - the outcome record's not-promoted statement and its citations are present.
  - The package digest can be checked only where the store exists (outside the repository), so the
    test skips that leg when the store is absent and says so. The planner states which legs run in
    CI-like conditions.
  - No review rounds.
- **D74-09 -- The close marker is left to the milestone close.** [Selected: "Leave it to the
  milestone close (Recommended)"]
  - Phase 74 does not write the v6.7 close marker.
  - The milestone close, done by hand, writes it.
  - Until then, the committed consumption record already refuses any new fetch or run start
    (RREC-01).

### Claude's Discretion
- The exact log file names, the tee form for the shell that `!` runs in, and how the exit code is
  made reliable in that shell.
- The record file names in the phase directory, apart from `74-OUTCOME.md`.
- The preflight's exact check list, within the limits below.

</decisions>

<constraints>
## Hard Constraints for the Planner

- **No agent starts `hayes_verify.riskmvp_fetch` or `hayes_verify.run_service_entry` against real
  inputs.** This includes a "dry" preflight. Starting the run service could pass its input checks
  and write the consumption record. The preflight is limited to:
  - existing fixture tests (e.g. `tests/test_v67_run_package.py` and the RREC-01 refusal tests);
  - a lexical disjointness and emptiness check of the three directories in Python;
  - a JSON check that the copies equal the drafts.
- **Interpreter:** always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28).
- **Protected worktree:** no `git clean/reset/stash/checkout --`. Lint only edited files. Compare
  the full porcelain count (266 at discuss time) after every executor.
- **Hazards to check before planning the 74-03 test and commit:**
  - A test constant holding the consumption-record file name trips the consumption sweep's rule
    (a) (Phase 73). Derive the name at runtime from the existing source constant.
  - `monkeypatch` and `sys.modules` rebinding fail the consumption sweep (rule l).
  - Committing `.planning/v6.7-RISKMVP-CONSUMPTION.json` may turn red any existing test that
    asserts the record is absent at HEAD. Grep for such tests and name every expected flip as an
    outcome change, which goes to the developer per R-SR-S4.
  - Byte-pin tests (`64-WOUT-EDITS.json`) and the crash-matrix module-name lists: the new test file
    must not be a `run_service_*` module.
- **Tracking by hand:** the guard denies the gsd-sdk tracking helpers. STATE.md, ROADMAP.md and the
  REQUIREMENTS ticks are edited by hand, and raw bytes and line endings are compared afterwards.
- **Checkpoints:** each sitting question comes from the orchestrator's own AskUserQuestion. An
  agent may prepare a recommendation. It never records a ruling that was not given.

</constraints>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Authority
- `CLAUDE.md` § "v6.7 scope amendment -- one-run acceptance of RiskMVP at 42aa362c": what is
  permitted, its bounds, who starts it.
- `.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-GONOGO.md`:
  the Go (Run permitted: yes).
- `.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/73-CHECKPOINT-OWNER.md`
  and `73-CHECKPOINT-WORDING.md`: the owner approval and the adopted wording.
- `.planning/v6.7-SHORT-ROUTE-PROPOSAL.md`: R-SR-S1..S4.
- `.planning/REQUIREMENTS.md`: RRUN-01, RREC-01, RREC-02.
- `.planning/ROADMAP.md` § "Phase 74": goal and success criteria 1-4.

### Run package
- `docs/v67_run_package/RUN_PACKAGE.md`: the two command templates, the directory rules and the
  consumption-record behaviour.
- `docs/v67_run_package/WALKTHROUGH.md`: steps 3-10 (window, fetch, digest, run, exit codes,
  comparison, terminal record, commit).
- `docs/v67_run_package/RUN_REQUEST_DRAFT.json` and `RUN_AUTHORIZATION_DRAFT.json`: the drafts to
  copy.

### Code
- `src/hayes_verify/riskmvp_fetch.py`: the fetch, `V67_CLOSE_MARKER_PATHS` (:158), consumption and
  close-marker refusals (:701).
- `src/hayes_verify/run_service_entry.py`: the run service, its argument map (:939), the close-marker
  check and consumption check (:1841, :1902), exit codes 0/30-36.
- `tests/test_v67_run_package.py`: the template pins.
- `tests/test_aa4_launcher_purity.py:342`: `test_no_key_material_in_repository`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The RREC-01 refusal path is already built: the fetch exits 3 with `FETCH_CONSUMPTION_RECORD_EXISTS`,
  and the run exits 35 with `SVC_CONSUMPTION_RECORD_EXISTS`. A resume of the same run is still
  answered (R72-03).
- The gate-record pattern of `73-CHECKPOINT-*.md` (source, question verbatim, options, selection,
  answer type) is the shape for the D74-02 and D74-03 sitting questions.

### Established Patterns
- Each record is committed alone. Ticks and closing are done by hand.
- The sitting uses the orchestrator's own AskUserQuestion, with options marked "agent-prepared".

### Integration Points
- The consumption record is written by the run service into `.planning/` of this repository. Phase
  74 commits it; it is never edited.
- The sealed package lives under the developer's store root, outside the repository. The outcome
  record cites it by path and digest and does not copy it.

</code_context>

<specifics>
## Specific Ideas

- Proposed directory root: `C:/temp/v67-run/` (retained-parent, store, inputs). The developer
  checks it in 74-01.
- Window: 4 hours from the sitting. `--hayes-commit` is HEAD at the sitting.

</specifics>

<deferred>
## Deferred Ideas

- The v6.7 close marker and the milestone close by hand: after Phase 74.
- CR72-WR-01..04 and CR72-IN-01..08, CR72-CR-01/02: carried to a post-demo cleanup milestone
  (R-SR-S2/S3).

</deferred>

---

*Phase: 74-the-one-run-records-developer-run-consumption-and-outcome*
*Context gathered: 2026-12-06*
