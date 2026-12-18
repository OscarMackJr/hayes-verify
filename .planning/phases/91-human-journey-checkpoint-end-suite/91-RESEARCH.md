# Phase 91: Human Journey Checkpoint & End Suite - Research

**Researched:** 2026-12-18
**Domain:** closing a stdlib HTTP review console: an additive Info-fix plan, a socketless journey rehearsal, a
verbatim human checkpoint, and a governed six-shard end suite against the v7.2 baseline
**Confidence:** HIGH for the code facts (every location below was read at HEAD `df0652b4f3`). MEDIUM for the
end-suite tooling plan, because the classifier must be derived from CHECK86, and that derivation is real work.

## Summary

Phase 91 has four bodies of work: the D91-11 fix plan (7 Info items); the packet and rehearsal (D91-02/05); the
human sitting (D91-07..10); and the end suite (D91-12..16). Six of the seven Info items have small additive fixes
inside the three files the context names (`demo6_console_server.py`, `demo6_console_views.py`,
`demo6_console_pages.py`), plus `demo6_console_records.py` for CR90-IN-05. None needs a new src module. None adds a
top to any closure: `demo6_console_records` is already in the views closure pin
(`tests/test_demo6_console_boundary.py:244`), so a direct `records` import in views changes no pin.

**One item cannot be fixed additively. CR90G-IN-01 hits a D91-11 STOP.** The self-link it complains about is pinned by
an existing assertion. `tests/test_demo6_console_inspection.py:1040` calls `_coded(body, CONSOLE_RUN_NOT_FIXTURE,
run_id)`, and `_coded` (`:238-239`) asserts `'href="/runs/' + run_id + '"' in body`. The reviewer's broader fix
(`run_id=None` on every Run Status refusal) would also break `:523` for the `COPIED_RUN_ID` / `STORE_LOG_NOT_INTACT`
case. Any fix therefore removes or inverts an existing assertion, which D91-11 makes a STOP. The planner must put a
blocking question to the developer before that task runs. The options are: allow the assertion at `:1040` to be
replaced by its negation; or carry CR90G-IN-01 to the v8.0 close, disclosed.

The end suite repeats the Phase 86 mechanics. The classifier (CHECK86, `86-PREREG-CHECK.py.txt`, 127 KB) is
hard-wired to Phase 86 paths, its record kind and the v7.1 baseline. A Phase 91 run needs a successor, CHECK91,
created from CHECK86's bytes (as CHECK86 was created from CHECK83). It is re-pointed at the v7.2 node record
`86-WREG-END.txt`, the FROZEN_R pins and a `V80_P91_PREREGISTRATION` record kind. Hardening CHECK86 cost Phase 86
seven review rounds. The planner should keep CHECK91's diff from CHECK86 to constants plus the minimum logic change,
and apply the R90-C4 stopping rule to its review.

**Primary recommendation:** plan five units in D91-14 order:
1. the fix plan, with CR90G-IN-01 gated by a blocking question;
2. one review round;
3. the packet plus a `.py.txt` rehearsal/record checker, committed alone;
4. the orchestrator-only sitting;
5. the freeze, pre-registration and suite run, with a CHECK91 built RED-first before the freeze.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Approval Cc/Cf re-check (CR90-IN-05) | Core records (`demo6_console_records.approval_problem`) | Core (`demo6_console._start_checked`, `read_review`) | R90-P1 put the Cc/Cf check in the core; `approval_problem` is the one stored-approval validator, and both readers call it |
| Run-line explanation (CR90-IN-06) | Adapter (`demo6_console_server._run_line`) | Pages (`render_authorize`/`render_result`, new keyword) | `pages` cannot import `views` (views imports pages, so it would be a cycle); the server already imports both |
| Back-link to the held start result (CR90-IN-09) | Adapter (`state.results`, launch memory) | Views (`render_run_status` / `render_coded_refusal`, new keyword) | The start result is held only in launch memory (agent pick, Phase 89); a reverse ledger read would be a new store reach, which R90-P2 does not allow |
| Self-link on the non-fixture refusal (CR90G-IN-01) | Adapter (`_get_run_status`) | Views | STOP: an existing assertion pins the link |
| Approval-exists links (CR90G-IN-02/03) | Adapter (`_post_approve`) | — | Pure adapter routing; `handler._refuse(..., links=...)` already exists |
| Export OK sentinel (CR90G2-IN-01) | Views (`render_export`) | — | View-only sentinel bug |
| Journey rehearsal | Test harness (in-process handler) | — | Socketless, because the netblock blocks `bind` (D91-05) |
| Human walk and ruling | Developer (browser) | Orchestrator (`AskUserQuestion` relay) | D89-09, D91-07; no agent rules |
| End suite | Orchestrator (background Bash) | `scripts/suite_*`, CHECK91 | D40-16: never an executor subagent |

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Every decision below is a developer selection from this discussion (2026-12-18). Every one was the Recommended
option, apart from the launch follow-up (D91-06): it was asked because the first "Ctrl+C" answer conflicted with the
Phase 74 `!` timeout finding, and the developer then picked its Recommended option.

These binding rulings are not restated as new decisions:
- Q5: fixture-only.
- Q7: one governed suite at the end, with the v7.2 end suite as baseline.
- Q8: unattended, stop at gates.
- OQ-1, OQ-4 and OQ-9.
- D89-09: real-browser use, keyboard flow and contrast are judged only by the developer here.
- CLAUDE.md § Scope.

#### Journey packet & launch
- **D91-01: Fresh workspace outside the repository.** For example `C:/temp/v80-p91/workspace`, created fresh for
  the walk.
  - `open_workspace` refuses overlap with the repository, so the workspace must sit outside it.
  - No in-repo leftovers may trip the credential sweep or the whole-repo walkers.
  - The packet names the exact absolute path.
- **D91-02: A numbered journey script with expected results.** One numbered step per action across all eight
  screens: New Review → Target/Classification → Review Plan → Authorization (approve) → Start → Run Status →
  Results → Control Detail → Export (both downloads).
  - Each step says what the developer should see.
  - Each step has a keyboard-only note (Tab order, focus, Enter or Space activation).
  - Each step has a contrast prompt.
- **D91-03: A short refusal set in the walk.** The developer triggers 3-5 cases by hand. Each must show the
  coded-refusal page, never a traceback. Candidates for the planner to pick from (it names the final set):
  - a bad target shape;
  - Start without an approval;
  - an approver containing a control character;
  - a malformed run id or control id in the URL;
  - a foreign Host header.

  Cases a browser cannot easily send (for example a foreign Host) may be swapped for a URL-reachable case.
- **D91-04: The developer's usual browser.** One browser. The ruling records its name and version.
- **D91-05: A socketless rehearsal of the script.** A packet-check script drives every scripted step, the refusal
  cases included, through the handler in process (no socket, because the netblock blocks `bind`). It asserts each
  step's expected status and heading or landmark text.
  - It is committed with the packet, before the walk, so the packet cannot describe pages that do not exist.
  - It follows the "rehearse gate tests over a ruled record" lesson from Ph 39.
  - It runs with `./.venv/Scripts/python.exe`.
- **D91-06: The developer launches the console in their own PowerShell window, not through `!`.**
  - A foreground `!` command times out in this session (Phase 74 finding) and would kill the console mid-walk.
  - The packet gives the command to paste:
    `.venv\Scripts\python.exe -m hayes_verify.demo6_console_server --workspace <absolute path>`, with `--port`
    optional.
  - The developer stops it with Ctrl+C (the "console stopped" path).
  - No agent starts, holds or stops the console process.

#### Checkpoint shape (RCEND-01)
- **D91-07: Three questions.** The orchestrator asks three questions, each through its own `AskUserQuestion`:
  - **Journey:** all eight screens work end to end, and the refusal set shows coded pages;
  - **Accessibility:** keyboard flow, focus visibility and contrast;
  - **Usability.**

  The checkpoint is never auto-approved and never answered by agent-authored text. The agent may recommend; it may
  not rule. A partial ruling closes only what it names.
- **D91-08: Each question offers Pass, Fail-fix and Accept-with-note.**
  - Pass closes that question.
  - Fail-fix opens a gap plan; the failed question is re-asked after the fix.
  - Accept-with-note records a known issue as disclosed debt, in the developer's own words.
- **D91-09: Re-walk only the failed part.** After a Fail-fix gap plan, only the failed question(s) are re-walked and
  re-asked. Earlier Passes stand.
- **D91-10: The record is verbatim.** The checkpoint record holds:
  - the developer's selected option and any free text, verbatim;
  - the browser name and version;
  - the commit sha walked.

  The agent writes no ruling field. It is committed alone.

#### Carried Info items
- **D91-11: Fix the walk-visible and behaviour items before the packet.** One fix plan, with a RED-first test for
  each item (RED by `AssertionError`, not `ImportError`). The plan covers:
  - walk-visible:
    - CR90-IN-06: the ledger run line shows a bare code with no explanation;
    - CR90-IN-09: after a Start redirect, nothing links back to the held start result;
    - CR90G-IN-01: the Run Status refusal of a non-fixture run links to itself;
    - CR90G-IN-02: the 409 page for a refused approver on an approved review has no way back;
  - behaviour:
    - CR90-IN-05: a planted approval with Cc/Cf characters is still accepted by the start;
    - CR90G2-IN-01: `render_export` treats a `CONSOLE_OK` `report_code` as a refusal;
    - CR90G-IN-03: the 422 path discards a just-read approval.

  Rules for the fix plan:
  - Fixes are additive. Removing or merging an assertion is a STOP.
  - A new top in the adapter's closure is a STOP (R89-P1).
  - A new src module bumps the module-count pin (OQ-9).
  - A new test file goes in `tests/suite_shards.json`.

  The following are carried to the v8.0 close and disclosed in the phase record, not fixed: CR90-IN-01, IN-02,
  IN-03, IN-04 and IN-07, and CR90G2-IN-02.
- **D91-12: The end suite is the shard-6 re-measure** (CR89-IN-13 / CR90-IN-08). Pass 1 records shard 6's real
  seconds, which closes the item. If any shard reaches 3600 s or more, D86-05's pass-2 re-shard applies. There is no
  separate pre-freeze measure.
- **D91-13: The fix plan gets one code-review round.** gsd-code-review covers the fix plan's files.
  - A Critical gap-closes automatically, under the standing rule.
  - Warnings and Info carry to the close, disclosed.
  - At most one re-review (the R90-C4 stopping rule).
- **Not touched:** CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04. They stay for the v8.0 milestone-close rulings, as
  already ruled.

#### Order & suite gating (RCEND-02)
- **D91-14: Order.**
  1. Fix plan (D91-11) and review (D91-13).
  2. Packet and rehearsal (D91-02/05), committed alone.
  3. The developer's walk and the three-question sitting (D91-07).
  4. Any Fail-fix gap plans, then a re-walk of the failed part.
  5. Freeze and pre-registration, committed alone, before the suite (roadmap SC 2).
  6. The suite, run in the background by the orchestrator once `scripts/suite_precheck.py <frozen sha> <N0>` prints
     `PRECHECK_OK`.
  7. Classification.
  8. gsd-verifier, then the by-hand Phase 91 close.

  **Stop** before `/gsd-audit-milestone` and the v8.0 close rulings. Ask before closing the milestone (D86-13 and
  v6.7 precedent).
- **D91-15: A late fix uses D86-06.** If a code fix lands after the freeze (for example a red found during the
  suite), only the shards that hold touched files re-run. They run at a new frozen commit, recorded with
  `--pass-number 2` beside pass 1. The latest pass per node decides PASSED (D86-07). The whole suite is not re-run.
  The D86 mechanics carry over unchanged:
  - D86-04: each unregistered red is a STOP with a blocking Accept or Fix question;
  - D86-05: a pass 2 when a shard reaches 3600 s or more;
  - D86-12: the run starts on `PRECHECK_OK`, with no extra go/no-go;
  - D79-02: a stall is a STOP;
  - D79-03: a store-leg skip or fail is a STOP;
  - D40-14: a shard still at 3600 s or more after pass 2 is a STOP.
- **D91-16: "Same code" is an empty console src diff.** The run record cites the walked sha and the frozen sha, and
  `git diff --quiet <walked>..<frozen> -- src/hayes_verify/demo6_console*.py` must exit 0. Records and tests may
  differ between the two commits.
  - If a post-walk fix changes a console src file, the changed part must be re-walked (D91-09) before the freeze.
  - This test was worded with the `demo6_console*.py` glob as ruled. Widening it to all of `src/` is not ruled. If
    the planner thinks it is needed, it asks.

### Claude's Discretion
- The workspace path within `C:/temp/`, and the final refusal set within D91-03's candidates.
- The rehearsal script's name and location. It must be committed, and under `scripts/` or as a `.py.txt` record,
  never a `.planning/*.py` file (lint-gate lesson).
- The pre-registration and classification record names, following the Phase 86 forms (`91-PREREG.json`,
  `91-RUN-RECORD.md` and so on).

### Deferred Ideas (OUT OF SCOPE)
None. The discussion stayed within the phase scope. The carried items are routed as follows:
- to the v8.0 close: CR90-IN-01..04 and CR90-IN-07, CR90G2-IN-02, CR89-IN-05/06/11 and CR89G-IN-04;
- accepted under R90-C3: CR90G-WR-02.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RCEND-01 | A `checkpoint:human-verify` for the full browser journey, accessibility and basic usability, performed by the developer. Never auto-approved; an agent may prepare the packet but may not rule. | § Journey route map, § Refusal set, § Rehearsal design, § Checkpoint record form. Enforced by the packet/record checker's `--check-record` and `--self-test` (rehearsed over answered forms), plus the `checkpoint:human-verify gate="blocking"` task |
| RCEND-02 | One governed six-shard suite at a frozen commit, against the v7.2 end-suite baseline (`FINDINGS 0`, FROZEN_R 3186ef00ca), with no unregistered red. Enforced by the pre-registration and classification records the plan names. | § End-suite mechanics (PREREG/CHECK91/RUN-RECORD/CLASS forms, PRECHECK and N0, pass 2, D91-16 diff) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule:** every `mitigate` row names an executable check (a test name, a schema constraint or a
  command with its assertion), or a task in the same plan that creates it. Otherwise the row is `accept` with a
  rationale. Checkpoints are never satisfied by agent text, are never auto-approvable, and a partial ruling closes only
  what it names.
- **Interpreter binding (T-1-28):** always `./.venv/Scripts/python.exe`. Packet launch text for the developer's
  PowerShell is `.venv\Scripts\python.exe` (D91-06).
- **Protected worktree (T-1-11):** never `git clean/reset/stash/checkout --/restore --`. Never `ruff check --fix` or
  repo-wide ruff; lint only edited files. N0 today = **266** porcelain lines (measured at `df0652b4f3`, the same as
  Phase 86's N0).
- **Scope:** no live run, fetch, push, merge, dispatch, activation or promotion. The v4.1 and v6.7 amendments are
  spent. The console is fixture-only (Q5).
- **Advisories:** use absolute paths in verify commands; scope code review with explicit `--files` (the Tier-3
  fallback over-collects); never bare `python`.

## Standard Stack

No external package is installed in this phase. Everything is the standard library plus pytest and jsonschema, which
are already in `.venv` (Python 3.12.10, verified). **Package Legitimacy Audit: not applicable. No package is
installed, removed or upgraded.**

| Tool | Version / location | Purpose |
|------|--------------------|---------|
| `.venv` Python | 3.12.10 [VERIFIED: `--version`] | Every command |
| pytest + `-p tests.aa4_suite_netblock` | repo venv | Targeted tests, the shards |
| `scripts/suite_precheck.py` | in tree | `usage: suite_precheck.py <frozen sha> <N0>`; six checks (head, venv, porcelain, diff, conftest, dangling), then `PRECHECK_OK` |
| `scripts/suite_shard_tools.py` | in tree | `collect-check`, `union-check`, `assign`, `measure-record` (SUITE-SHARD-PROCEDURE.md) |
| `scripts/suite_dangling_walk.py` | in tree | Used by the precheck |
| CHECK86 `86-PREREG-CHECK.py.txt` | in tree, read only | Source bytes for CHECK91 |
| CLASS72 `72-WREG-CLASSIFY.py.txt` | sha256 pinned in CHECK86 `:162` | `parse_output`, loaded by runpy |
| SIT86 `86-SITTING-CHECK.py.txt` | in tree, read only | Form precedent for the sitting record checker |

## Carried Info items: exact locations and minimal additive fixes (research target 1)

Line numbers are at HEAD `df0652b4f3`. The review files cite older line numbers; use these instead.

### CR90-IN-05: a planted Cc/Cf approval is accepted by the start
- **Location:** `src/hayes_verify/demo6_console_records.py:276-294` (`approval_problem`). The helper
  `_has_control_or_format` is at `:253-255`. Callers: `demo6_console.py:593` (approve_review, after
  `approver_problem`), `:652` (`_start_checked`) and `:787` (`read_review`).
- **Now:** `approval_problem` checks only blank or non-str (`:285-286`). A stored approver `"Ada\u200bLovelace"`
  passes, and `build_authorization` takes it.
- **Fix:** after the blank check, add `if _has_control_or_format(approver): return "the approver holds a control or
  format character"`. Append one sentence to the docstring saying the hand check is stricter than the schema here.
- **Pitfall: do NOT add a Cc/Cf row to `AGREEMENT_CASES`.** `test_the_approval_schema_and_hand_check_agree`
  (`tests/test_demo6_console_records.py:147-158`) asserts that the schema and the hand check agree. The schema's
  approver pattern is `\S` (`schemas/console_approval.schema.json`), and Python `re` / jsonschema cannot express
  `\p{Cc}`. A Cc row would turn that test red, and changing the schema is out of scope. Put the new tests beside it,
  not in it.
- **Side effect (intended):** `read_review` also uses `approval_problem`. A planted Cc approval therefore makes GET
  Authorization answer 409 `CONSOLE_APPROVAL_INVALID`; it is never rendered. No existing test plants a Cc approval:
  grep finds Cc/Cf literals only in approver-typing tests.
- **RED tests (AssertionError):**
  - `tests/test_demo6_console_records.py`: `records.approval_problem({**VALID_APPROVAL, "approver": a}) is not None`
    for `"Ada\u200bLovelace"`, `"\u202eA"` and `"Ada\x01"`. `VALID_APPROVAL` is at `:52`.
  - `tests/test_demo6_console_core.py`: plant `approval.json` via `records.record_bytes(records.build_approval(...))`
    on a review from `_workspace`/`create_review`. Stub `entry.main` with the file's `_StubMain` (`:95`).
    `console.start_run` must answer `CONSOLE_APPROVAL_INVALID` with `stub.calls == []`.
  - A load-bearing leg (the pattern of `:918-939`): disarm `records._has_control_or_format` in memory with
    `monkeypatch.setattr`, then run the armed assertion under `pytest.raises(AssertionError)`. The existing
    `test_the_approver_character_check_is_load_bearing` stays valid, because both checks share the helper.

### CR90-IN-06: the ledger run line shows a bare code
- **Location:** `src/hayes_verify/demo6_console_server.py:749-761` (`_run_line`, which returns `{"run_note": code}`
  on a refusal at `:756` and `:761`). Rendered by `demo6_console_pages.py:459-466` (`_run_line` writes `<dt>Run</dt>
  <dd>CODE</dd>`) and called from `render_authorize` (`:410-456`) and `render_result` (`:475-514`).
- **Constraint:** pages cannot import views (views imports pages, which would be an import cycle). The explanation
  table for the store codes is `views.STORE_EXPLANATIONS` (`:143-154`), and `views.explanation` covers every table.
- **Fix:** in the server's `_run_line`, return `run_explanation=views.explanation(code)` only on the two code paths
  (`:756`, `:761`). Add a keyword `run_explanation: str | None = None` to `render_authorize` and `render_result`. In
  `pages._run_line`, render it with `_sentence` after the `Run` definition.
- **Pitfall:** `run_note` is also `RUN_NOT_STARTED_TEXT` (`:758`), which is not a code. `views.explanation` would
  return the fallback "The console refused this request." for it. Do not explain the not-started text.
- **RED test:** in `tests/test_demo6_console_inspection.py`, beside the ledger tests at `:747`. Monkeypatch
  `store.read_consumption` (looked up as a module attribute at call time, `demo6_console.py:1095`) to raise
  `store.StoreRefusedError(store.STORE_LEDGER_NOT_INTACT)`. GET `/reviews/<id>/authorize` and `/result`; assert
  `pages.escape(views.STORE_EXPLANATIONS[store.STORE_LEDGER_NOT_INTACT]) in body`. Also assert that the explanation
  is absent from the not-started page.

### CR90-IN-09: no link back to the held start result after the Start redirect
- **Location:** `_post_start` `demo6_console_server.py:764-784`, which holds `(code, exit_code, run_id)` in
  `state.results[review_id]` (`:773-778`) and redirects to `/runs/<run_id>` (`:780-783`); `_get_run_status`
  `:820-831`; `views.render_run_status` `:274-303`; `views.render_coded_refusal` `:232-242`.
- **Constraint:** the review→run direction reads the ledger (D90-06). A run→review ledger lookup would be a new store
  reach beyond the one exempt `read_consumption` call (R90-P2; `test_the_only_consumption_reach_is_the_read_only_ledger_call`,
  boundary `:1059`). Do not add one.
- **Fix (recommended):** add a server helper that finds, under `state.results_lock`, the review whose held outcome's
  run id equals the subject, and builds `route_path("result", review_id)`. Pass the path through two new keywords
  with default `None` or `()`:
  - `render_run_status(status, *, result_path=None)`, which appends `_link(result_path, "Start result")`;
  - `render_coded_refusal(code, run_id, *, count=None, links=())`, which renders the extra links before "Runs".

  `_refuse_view` gains the pass-through for the Run Status route. With the defaults the bytes do not change, so
  `test_the_coded_refusal_view_shows_code_explanation_and_links_only` (views `:356-380`, an exact `hrefs` list) stays
  green.
- **Note:** the 303 body option the reviewer named is invisible in a browser, because the browser auto-follows the
  303. After a restart nothing is held, which matches the "no start result is held in this launch" page.
- **RED test:** in `tests/test_demo6_console_inspection.py`, beside `test_a_start_with_a_run_id_redirects_to_run_status`
  (`:781`). POST start with `post(...)`, GET `location(headers)`, and assert `'href="/reviews/' + review_id +
  '/result"' in body`. For the refusal case, plant a store refusal on that run, for example by monkeypatching
  `store.read_run` to raise `StoreRefusedError(STORE_LOG_NOT_INTACT)`, and assert the same link on the 409 page.

### CR90G-IN-01: the non-fixture Run Status refusal links to itself. STOP: not additively fixable
- **Location:** `demo6_console_server.py:826-828` (`_refuse_view(handler, CONSOLE_RUN_NOT_FIXTURE, subject)`) and
  `views.render_coded_refusal` `:238-240`, which always adds `/runs/<id>` for a well-formed id.
- **The conflict:** `tests/test_demo6_console_inspection.py:1040` runs `_coded(body, records.CONSOLE_RUN_NOT_FIXTURE,
  run_id)`, and `_coded` (`:233-240`) asserts `'href="/runs/' + run_id + '"' in body`. That is exactly the
  self-link. The reviewer's first option, `run_id=None` in both `_get_run_status` branches, also breaks `:523` for
  `(STORE_LOG_NOT_INTACT, COPIED_RUN_ID)` from `_planted_answers` `:316-319`. Every fix removes or inverts a live
  assertion, and D91-11 makes that a STOP.
- **Recommendation:** the fix plan carries one blocking `checkpoint:decision` before the CR90G-IN-01 task, asked by
  the orchestrator. It is never an executor pick. Options:
  - (a) "Fix, replacing the :1040 self-link assertion with its negation". The narrow fix covers the
    `CONSOLE_RUN_NOT_FIXTURE` branch only. The new keyword (for example `self_link=False`) keeps the
    `render_coded_refusal` defaults, so the views test stays byte-stable. A new assertion checks the "Runs" link and
    the absence of `href="/runs/<id>"`.
  - (b) "Carry to the v8.0 close, disclosed".

  Put the question at the plan's start, so the other six items are not held up. If (b) is chosen, the walk will show
  the self-link. The packet should then say so, so that the Journey question is not answered on a surprise.

### CR90G-IN-02: the 409 page for a refused approver on an approved review has no way back
- **Location:** `demo6_console_server.py:718-720`. Any code other than `APPROVER_MISSING`/`APPROVER_INVALID`
  reaches `handler._refuse(approved.code)` with no links. The core answers `CONSOLE_APPROVAL_EXISTS` before it checks
  the approver (`demo6_console.py:580-583`).
- **Fix:** `if approved.code == records.CONSOLE_APPROVAL_EXISTS: handler._refuse(approved.code,
  links=((route_path("authorize", review_id), "Authorization"),)); return`. `route_path` re-validates the review id.
- **RED test:** a new test in `tests/test_demo6_console_server.py`, beside
  `test_a_refused_approver_on_an_approved_review_answers_approval_exists` (`:1499-1524`). Its assertions are unaffected:
  none of them checks links. The new test asserts `'href="' + _review_path(review_id, "authorize") + '"' in text` for
  the three bodies sent there (`b"approver="`, `%01`, `%E2%80%8B`), and for a second valid approve.

### CR90G-IN-03: the 422 path discards a just-read approval
- **Location:** `demo6_console_server.py:721-732`. After `read_review`, `review, _approval = read.value` (`:725`),
  and then `render_authorize(review, None, ...)` (`:731`) renders an empty form even when an approval is now stored.
- **Fix:** after `:725`, `if _approval is not None:` refuse with `CONSOLE_APPROVAL_EXISTS` and the same Authorization
  link as CR90G-IN-02. Share one helper.
- **RED test:** in `tests/test_demo6_console_server.py`, after `_core_approved(ws)`, monkeypatch
  `console.approve_review` with a stand-in returning
  `records.ConsoleResult(records.CONSOLE_APPROVER_INVALID, "", None)`. The server calls it as a module attribute
  (`:712`). POST approve and assert `status == 409` and `'name="approver"' not in text`. Today the answer is 422 with
  the form, so the test is RED by AssertionError.

### CR90G2-IN-01: `render_export` treats `CONSOLE_OK` as a refusal
- **Location:** `demo6_console_views.py:384-412`; the sentinel is `if report_code is None` (`:391`).
- **Fix:** `if report_code is None or report_code == records.CONSOLE_OK:`. Add `from hayes_verify import
  demo6_console_records as records` to views. This adds **no** closure change: `hayes_verify.demo6_console_records` is
  already in `CLOSURE_PINS["demo6_console_views"]["first_party"]` (boundary `:244`), and its tops are a subset of the
  views tops. `test_the_views_module_has_one_escaping_home_and_no_outcome_literal` (views test `:480`) bans only
  `html` imports, `open`/`print` calls and outcome literals.
- **RED test:** in `tests/test_demo6_console_views.py`, `assert views.render_export(RUN_ID,
  report_code=records.CONSOLE_OK) == views.render_export(RUN_ID)`. The test file already imports `records` (`:40`).

### Summary of pins the fix plan touches
- **Module-count pin** (`tests/test_demo1a_profile_boundaries.py:1605`, `== 72`): unchanged, because no new module.
- **Closure pins / `ADAPTER_EXTRA_TOPS`:** unchanged, because no new top
  (`test_console_adapter_closure_is_confined`, `test_console_core_closure_matches_its_pin`).
- **`tests/suite_shards.json`:** every new test node in an existing shard-6 file bumps shard-6 `collected` and
  `unsharded_collected` by the node count. Precedent: `830df3f31a`, "shard-6 collected 1972 -> 1974, unsharded 10376
  -> 10378"; `seconds` is untouched. Now: shard-6 1974, unsharded 10378. `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`
  enforces it. No new test file is needed: all seven items fit existing files.
- **Every-route security-header test** (`test_every_route_response_carries_the_security_headers`, server `:1169`):
  no route is added, so it stays green.

## Journey route map, headings and refusal set (research target 2)

### Reusable socketless helpers (import, never copy)
`tests/test_demo6_console_server.py` documents (`:16-17`) that these are public for reuse:
- `FakeRequest` `:74`, `StubServer` `:88` (port 8080);
- `drive_logged` `:96` (asserts stdout empty), `drive` `:108`;
- `parse_response` `:112`, `header_values` `:127`;
- `request_bytes` `:131`. It sends a default `Origin: http://<host>` on POST, and `token=None` drops the cookie.
- `bound(base)` `:167`, which runs `open_workspace(base/"ws")`, `ConsoleState(ws, TOKEN)`, `port=PORT` and
  `make_handler`;
- `TOKEN` (`"T"*43`), `HOST` and `PORT`;
- `form` `:639`, `post` `:643`, `get` `:653`, `location` `:657`, `_core_review` `:672`, `_core_approved` `:680`,
  `REVIEW_FORM` `:609`, `APPROVER` `:614`.

The inspection tests already import `bound`, `drive`, `post`, `location`, `_core_approved` and `TOKEN` from it
(`tests/test_demo6_console_inspection.py:70-82`). `test_demo6_console_boundary.py:759-797` is the existing full
handler journey with a real, un-stubbed fixture start, and is the closest model.

How the pieces work:
- `make_handler(state)` (`:924`) subclasses `ConsoleHandler` with `console_state = state`.
- `ConsoleState(workspace, token)` (`:117`) holds `port` (None until bound), `results` and `results_lock`.
- `launch_line(port, token)` (`:326`) gives `http://127.0.0.1:<port>/?token=<token>`.
- `main` (`:933`): `parse_arguments`; `open_workspace` (refusal: "console refused: CODE detail", exit 2); then
  `ThreadingHTTPServer` (OSError gives `CONSOLE_BIND_FAILED`); prints the launch line once; `serve_forever`; Ctrl+C
  prints `console stopped`.
- Default `--port` is 0, so the OS picks the port and the launch line shows it. `--port 80` is refused.
- Access log: one `console <status>` line per request on stderr.

### The journey (every step rehearsable through the handler)

| # | Action (browser) | Request | Expected status | Heading / landmark (h1 = `pages._heading`) |
|---|---|---|---|---|
| 0 | Open the printed launch URL | `GET /?token=<t>` (no cookie) | 303, `Location: /`, `Set-Cookie: hv_console_token_<port>=…; HttpOnly; SameSite=Strict; Path=/` | Browser lands on step 1 |
| 1 | New Review | `GET /` | 200 | h1 "New review"; the notice `FIXTURE_CORPUS_NOTICE`; labels "Target repository", "Commit", "Corpus" (select: clean, mismatch); button "Create review"; the fixture label paragraph first |
| 2 | Create | `POST /reviews` with three fields | 303 to `/reviews/<REVIEW-…>` | — |
| 3 | Target and classification | `GET /reviews/<id>` | 200 | h1 "Target and classification"; the shape sentence; the package-kind `<code>`; link "Review plan" |
| 4 | Review plan | `GET /reviews/<id>/plan` | 200 | h1 "Review plan"; 21 control ids; "Profile digest", "EMS commit"; link "Authorization"; no form |
| 5 | Authorization | `GET /reviews/<id>/authorize` | 200 | h1 "Authorization"; "Review id", "Authorization id"; the approve form (label "Approver", button "Approve"); button "Start fixture run"; run line "Not started: …" |
| 6 | Approve | `POST /reviews/<id>/approve` | 303 to `/reviews/<id>/authorize`, which then shows "Approver" / "Approved at" and no approve form | — |
| 7 | Start | `POST /reviews/<id>/start` (empty body) | 303 to `/runs/<SVC-…>` (D90-07) | — |
| 8 | Run status | `GET /runs/<run>` | 200 | h1 "Run status"; "Run id"; manifest rows (Target repository, Commit, Controls 21); "Recorded events" list; "Run label"; links "Results", "Export", "Runs" (plus "Start result" after the CR90-IN-09 fix) |
| 9 | Results | `GET /runs/<run>/results` | 200 | h1 "Results"; 21 control links; "Run status", "Export", "Runs" |
| 10 | Control detail | `GET /runs/<run>/controls/<EMS-CTRL-nnn>` | 200 | h1 "Control detail"; "Mismatch detail", "Cited records" |
| 11 | Export | `GET /runs/<run>/export` | 200 | h1 "Export"; links "Report (report.md)" and "Results (results.json)" |
| 12 | Download report | `GET /runs/<run>/export/report.md` | 200, `text/markdown; charset=utf-8`, `Content-Disposition: attachment; filename="report.md"` | — |
| 13 | Download results | `GET /runs/<run>/export/results.json` | 200, `application/json`, `attachment; filename="results.json"` | — |
| opt | Runs index / Start result | `GET /runs`, `GET /reviews/<id>/result` | 200 | h1 "Runs" / "Start result" |

Every page carries the security headers once and the `FIXTURE_LABEL` paragraph. The 303 body is h1 "Continue".

### Refusal set (D91-03): recommended final set
All of these are reachable by URL or click in a browser, and all render the coded-refusal page: h1 "Refused", the
`<code>`, and the fixed explanation.

| # | Browser action | Status | Code | Page |
|---|---|---|---|---|
| R1 | Second review, Authorization, click "Start fixture run" without approving | 409 | `CONSOLE_APPROVAL_MISSING` | `pages.render_refusal`, no links |
| R2 | After step 7, go back to Authorization and click Start again | 409 | `CONSOLE_AUTHORIZATION_SPENT` | `pages.render_refusal` |
| R3 | Type `/runs/SVC-xyz` (malformed run id) | 404 | `CONSOLE_ROUTE_UNKNOWN` | `pages.render_refusal`; nothing echoed |
| R4 | Type `/runs/<run>/controls/EMS-CTRL-999` (well-formed, not in the manifest) | 404 | `CONSOLE_CONTROL_UNKNOWN` | `views.render_coded_refusal` with "Run status" and "Runs" links |
| R5 | Open `http://127.0.0.1:<port>/` in a private window (no cookie). This replaces "foreign Host": the server binds only 127.0.0.1, and `localhost:<port>` is an *allowed* Host | 403 | `CONSOLE_TOKEN_REFUSED` | `pages.render_refusal` |

Candidates **not** recommended as "coded page" cases, because they do not render the coded-refusal page:
- **Bad target shape** gives a **422 New Review with a field error beside the field** (`test_a_bad_target_or_commit_shows_a_field_error_beside_the_field`).
- **Approver with a control character on an unapproved review** gives a **422 Authorization page with
  `APPROVER_CHARACTER_ERROR`**. On an *approved* review it gives 409 `CONSOLE_APPROVAL_EXISTS`, a coded page, which
  after CR90G-IN-02 links to Authorization; that is a usable alternative to R2. Typing a zero-width character
  requires pasting U+200B.

If the planner keeps either of them, the packet must state the real expectation.

### Walk pitfalls the packet must state
- **Authorization window.** Start within **one hour** of Approve (D88-11, `APPROVAL_WINDOW_SECONDS = 3600`). A late
  Start answers `CONSOLE_RUN_ANSWERED` with reason `SVC_AUTHORIZATION_EXPIRED`
  (`test_a_late_start_is_refused_by_the_service_window`), not a sealed run.
- **Workspace.** The parent `C:/temp/v80-p91/` must exist (otherwise `CONSOLE_WORKSPACE_PARENT_MISSING`). The
  workspace folder itself must be absent or empty. `C:/temp/v80-p91` does not exist today [VERIFIED: `ls`].
- **Fixture notice.** State the D89-10 notice up front: the fixture corpus is evaluated whatever target is typed.
  Suggest a well-formed placeholder target and a 40-hex lowercase commit. Avoid any `RSA-` literal in packet example
  values (the RSA sweep reads `src/docs/schemas/scripts` only, but keep the packet clean).
- **favicon.** The browser's `/favicon.ico` request logs `console 404` on stderr. This is expected and not a refusal
  the developer triggered.
- **Stop the console (Ctrl+C) before the freeze.** A running console is a venv python process, and
  `suite_precheck.py`'s `CHECK venv` would print `PRECHECK_FAIL venv`.
- **Corpus.** Walk with `clean`. `mismatch` exercises the report-mismatch path, but that is outside the eight-screen
  happy path.

## Rehearsal and record checker: location and pinned populations (research target 3)

**Recommendation: one committed `.py.txt` in the phase directory**, for example
`.planning/phases/91-…/91-JOURNEY-CHECK.py.txt`, run as `./.venv/Scripts/python.exe -B <file> <mode>`. It follows
the Phase 86 checkers (`86-SITTING-CHECK.py.txt`, `86-PREREG-CHECK.py.txt`; `ROOT = Path(__file__).resolve().parents[3]`).

Why not `scripts/`:
- `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` pins the
  `scripts/` E501 debt exactly (`_PINNED_UNGATED_E501_LINE_COUNT = 345`, `_FILE_COUNT = 94`, `:244-245`). Any line
  over 100 characters in a new `scripts/*.py` turns it red, and it would go red only in the full suite.
  `test_the_swept_surfaces_contain_no_tab_or_wide_character` also sweeps `scripts/`.
- `tests/test_demo6_console_boundary.py` `SCANNED_DIRECTORIES = ("src", "docs", "schemas", "scripts")` (`:358`)
  feeds `test_every_repository_authorization_id_is_refused_by_the_console`.
- A `.py.txt` is outside every one of those surfaces. A tracked `.py` under `.planning/` is forbidden (lint gate,
  memory `planning-py-file-breaks-lint-gate`).

Modes (planner names them):
1. `--rehearse <packet.md>`. Inserts `REPO/tests` at the front of `sys.path`, then imports
   `test_demo6_console_server`. That pulls in `pytest` and `test_run_service_authorization`; both resolve under
   `.venv` once `tests/` is on the path, because pytest's rootdir insertion is all the tests rely on (there is no
   conftest).
   - Opens a `tempfile.TemporaryDirectory()` workspace (never the walk workspace) via `bound(base)`.
   - Drives every numbered packet step and every refusal case.
   - Asserts the status and the h1/landmark text that the packet states.
   - Prints one `STEP <n> OK` line per step and a final `REHEARSAL_OK`.
   - Parse the expectations from a machine-readable table in the committed packet, so the packet and the rehearsal
     cannot drift (the SIT86 `--check-packet` idea).
   - Never calls `main`, and never binds or connects.
2. `--check-record <record.md> --packet <packet.md> [--rev <commit>]`. Verifies the sitting record:
   - three sections (Journey, Accessibility, Usability);
   - each with "Question as asked", "Options offered, in order" (Pass, Fail-fix, Accept-with-note), "Selection
     (verbatim)", "Free-text notes (verbatim)" and the exact relay line;
   - the browser name and version;
   - the walked sha (40 lowercase hex), and that it is an ancestor of HEAD;
   - that the record was added by a commit touching only that file (committed alone).
3. `--self-test`. Runs the record checks over in-memory answered forms, never the on-disk file: all Pass; one
   Fail-fix; Accept-with-note with free text; an "Other" free-text answer; a missing relay line; a missing browser; a
   short sha.

   Memory `rehearse-gate-tests-over-a-ruled-record`: Phase 39's record tests passed unruled, and 19 of 40 failed once
   answered.

If the planner prefers a pytest file instead, it must:
- go in `tests/suite_shards.json`, on the lowest-seconds shard with room. Shard-6 is lowest at 1747.43 s;
- bump `collected`/`unsharded_collected`;
- keep the consumption-record sweep green (`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`):
  no rebinding of `monkeypatch`/`inspect`, and no `sys.modules`/`importlib`/`exec` in a file that names `demo1b_run`.

The `.py.txt` route avoids all three.

**Other pinned populations checked; none is tripped by a `.py.txt` or by the fix plan:**
- `tests/test_ems_v2_output_regen.py` byte pins: no `demo6` path among the candidates [VERIFIED: grep].
- `tests/test_run_service_crash_matrix.py` name lists: only `run_service_*` modules are listed.
- The module-count pin: src only.
- The credential sweep: keep long random-looking strings out of committed files. Use the test `TOKEN`, never a
  printed real token.

## End-suite mechanics (research target 4)

### Baseline
- `86-RUN-RECORD.md`: FROZEN1 `732965c3af…`, FROZEN_R `3186ef00ca5850b5860209b93cc062669b599447` (pass 2, all six
  shards, the effective pass).
- `86-CLASS-END.txt` ends `COUNTS PRE 11 PRE_TIMEOUT 0 PASS_OK 40 ABSENT_OK 3 KNOWN_SKIP 1 WATCH_OK 1 RULED 2 nodes
  10117` and `FINDINGS 0`.
- The node record is `86-WREG-END.txt` (2.4 MB, written at `2d751be9e0`).
- The 11 PRE reds: R66-C01..C06, R66-C09..C12 and R71-E1. Each carries a reason (`exc_class`, `eline_sha256`) in
  `86-PREREG.json.expected_red`.
- The 2 RULED reds (R86-E02/E03) were pass-2 artefacts (estimates cut, `measured: false`). They pass at C86-M and
  must **not** be pre-registered as expected reds for Phase 91. They are expected to pass now, because
  `tests/suite_shards.json` reads `measured: true`.
- Timeout-only: `DEMO0-TIMEOUT` ×2 (R80-13). Known skip: `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`.
  Watch: `test_ems_v2_pin_copy…`. Expected-absent: 3 renamed nodes.

### Change since baseline
- `git diff 3186ef00ca HEAD -- src scripts schemas`: 6 demo6 files and `demo5_read_model.py` (+22), plus
  `schemas/console_approval.schema.json`. `scripts/` is unchanged.
- New test files since FROZEN_R: all eight `tests/test_demo6_console_*.py`, all already in shard-6 [VERIFIED:
  manifest]. Modified: `test_demo1a_profile_boundaries.py` (module pin 67→72) and `test_demo5_read_model.py` (Ph 87).
- Collected: 10117 at baseline; 10378 recorded now (+261, all shard-6).
- `tests/suite_estimates.json` has 70 entries and **none** for the demo6 files. That is harmless for pass 1, because
  the assignment is not recomputed. A pass 2 re-assigns from the six pass-1 junit files, so every file is timed.

### Shard-6 prediction (D91-12)
Recorded 1747.43 s (pass 2 of Ph 86) plus the demo6 files. The Phase 90 verify set (every demo6 test file plus about
eight governance nodes, 364 tests) ran in **111 s** (`90-VERIFICATION.md:66`). Expect shard-6 at about 1850-1950 s,
far under 3600 [ASSUMED: additive timing; machine load varies, and Phase 86 shard-3 went from 3584 to 3686 s between
measures].

### Mechanics (carry from 86-18/86-19 unchanged)
1. **Freeze = the pre-registration commit (D79-04).** `91-PREREG.json` and the classifier are committed alone. That
   commit is FROZEN1. Before it: STATE.md committed and clean (the precheck diff pathspec includes
   `.planning/STATE.md`; the context-monitor hook rewrites it, so restore it), and the console stopped.
2. **N0** = `git status --porcelain | wc -l` at the freeze. It is the count the precheck asserts before every launch.
   Today it is 266. Commits of tracked files do not change it; any new untracked file (a scratch file in the repo, a
   `.pytest-temp-*` directory) does.
3. **Store legs (D79-03).** `C:/temp/v67-run/store`, `C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c` and
   `C:/temp/v70-render` all exist [VERIFIED: `ls`]. The `tests/test_demo5_real_render.py` store legs must PASS; a skip
   or a fail is a STOP.
4. **Keep-awake (D79-01).** A byte copy of `86-keepawake.ps1` (sha256 `7428e356…`), run as its own background task
   and disclosed in the run record. Modern Standby stalls the suite (memory).
5. **Per pass:**
   - `mkdir -p "$P"`;
   - the precheck: `./.venv/Scripts/python.exe -B scripts/suite_precheck.py <FROZEN> <N0>` must print `PRECHECK_OK`;
   - the collection check: collect-only whole plus six shards, then `suite_shard_tools.py collect-check`, which must
     print `PROBLEMS 0`;
   - then one shard at a time, each in background Bash with a 7200000 ms timeout:
     `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$P/shard-<n>.xml" -p
     tests.aa4_suite_netblock <FILES> > "$P/shard-<n>.txt" 2>&1`;
   - the precheck again before every launch;
   - no commit between the first launch and the end of shard 6;
   - read the summary line from the file, never from the exit code (the cut-off rule);
   - read Kernel-Power 506/507 for each window (D79-02).
6. **Union check:** `suite_shard_tools.py union-check --whole … --run ×6`. It prints `PROBLEMS 1` by design, because
   its V61/V62 expected lists differ from the end suite's reds. Phase 86 recorded this verbatim and did not treat it
   as a finding.
7. **Classification:** CHECK91 `--classify --prereg 91-PREREG.json --pass-dir <dir> --baseline
   .planning/phases/86-…/86-WREG-END.txt --run-rulings 91-RUN-RULINGS.md` must end `FINDINGS 0`.
   - Every `FINDING … [P91.red_unregistered]` is a D86-04 STOP: one blocking Accept / Fix question per red, recorded
     in `91-RUN-RULINGS.md` (relay line, verbatim selection) and committed alone.
   - Classify again after the rulings commit.
8. **Pass 2 (D86-05).** Only if a pass-1 shard reaches 3600 s or more. Rule the pass-1 reds first. Then commit alone:
   the `assign` re-manifest, the weights record, the estimates cut and `91-PREREG-PASS2.json` (the `allowed_paths`
   form of 86). That commit is FROZEN_R. All six shards run. A shard still at 3600 s or more is a STOP (D40-14).
9. **D86-06 late fix.** Only the touched shards re-run, at a new frozen commit, `--pass-number 2`; the latest pass per
   node decides.
10. **Record.**
    - `measure-record` runs only after the last pass. Its union check refuses on the failed set; 86 applied the A1
      measured-manifest route under ruling R86-P2-Q2A, and Phase 91 may need the same ask.
    - `91-RUN-RECORD.md` is written by code from the scratch files: windows table, summary lines, seconds,
      `EFFECTIVE_OK`, the verbatim classification tail, store legs, KP reads and keep-awake.
    - **D91-16:** cite the walked sha and FROZEN, and record
      `git diff --quiet <walked>..<frozen> -- 'src/hayes_verify/demo6_console*.py'; echo $?` giving `0`. Quote the
      glob so that git matches it as a pathspec, which also catches deletions.
    - The shard-6 pass-1 seconds close CR89-IN-13/CR90-IN-08.

### CHECK91: derived from CHECK86
CHECK86's constants that must change:
- `PH86`, `RECORD_KIND = "V72_P86_PREREGISTRATION"`, `RUN_RULINGS`, `RECORD_FILES`, `P2_REL`, `PASS2_ALLOWED`;
- `BASELINE_REL = PH83 + "/83-WREG-END.txt"` and `BASELINE_SHA256` (`:211-212`). These become `86-WREG-END.txt` and
  its blob sha256;
- `REF79_SECONDS`, the `SOURCE_PINS` table (`:170-205`) and `DERIVE_SOURCES`;
- the `P86.*` sub-ids;
- the run-ruling heading regex, which accepts `R8[36]-E` today (`:335-355`) and must accept `R91-E`.

The "new since baseline" arithmetic (`NEW79`/`new_not_passed`) must be re-based on the v7.2 node record. The +261
demo6 nodes must all PASS.

Precedent says create it from the bytes and never edit CHECK86 (CHECK86 header line 3). Build it RED-first, with a
self-test that makes no git call. **Budget review rounds:** CHECK86 took 86-08 through 86-17. Apply R90-C4 (one
re-review at most) unless a Critical recurs.

**Lower-cost alternative (planner may ask, do not assume):** classify by running CHECK86 itself with a seam that
rebinds its path constants. The tool is not built for this; it is an ask, not a pick.

## Checkpoint sitting record precedent (research target 5)

- **Packet:** `86-SITTING-PACKET.md` carries the marker line `**Agent-written. Recommendations only; this packet rules
  on nothing.**` (SIT86 `MARKER`). The packet and its check are committed alone, before any question.
- **Record:** `86-SITTING-RULINGS.md`. A preamble states the relay (orchestrator `AskUserQuestion`, main session,
  `multiSelect` false, no delegated helper) and that "(Recommended)" is never a ruling. Per question:
  - `## R86-NN -- <item> (header "…")`;
  - `**Packet row:**`;
  - `**Question as asked:**`;
  - `**Options offered, in order:**` (backticked label, then the description);
  - `**Selection (verbatim):** "…"`;
  - `**Free-text notes (verbatim):** none`;
  - `**Relay path:** orchestrator AskUserQuestion, main session, no subagent` (exact string, CHECK86 `RELAY` `:233`).
- **The Phase 90 close form:** `90-CHECKPOINT-CLOSE-RULINGS.md` is prose-structured, with "Question asked", "Options
  offered", "Ruling" and "Scope".
- **For RCEND-01, use the 86 form.** The relay and verbatim lines are machine-checkable. Add `**Browser (verbatim):**`
  and `**Walked commit:** <40-hex>`.
  - D91-07 asks each question through its own `AskUserQuestion`, so a record section maps to one call.
  - Browser name and version: ask for them as the free text of the Journey question, or as a fourth question. The
    agent must not fill them in.
- **Governance tests that parse records:** no test globs `*CHECKPOINT*` or sitting records generically [VERIFIED:
  grep]. `tests/test_planning_record_frontmatter.py` (`FIRST_CHECKED_PHASE = 84`) judges every Phase 91 record:
  - **R-SUM:** each SUMMARY carries exactly one `requirements-completed: [...]`, with ids from the plan's
    `requirements:`.
  - **R-VAL:** a passed VERIFICATION needs VALIDATION non-draft, `nyquist_compliant: true` and
    `wave_0_complete: true`.
  - **R-INST:** `verified:`/`reviewed:` are real, non-midnight instants, no later than their commit and no earlier
    than any commit they cite.

  Memories `review-md-midnight-reviewed-placeholder` and `phase-close-activates-validation-and-instant-rules` apply.
  `requirements.mark-complete` ticks too early, so tick RCEND-01/02 by hand.

## Architecture Patterns

### System Architecture Diagram

```
 fix plan (7 items, RED-first) --> review (1 round) --> packet + 91-JOURNEY-CHECK.py.txt (commit alone)
                                                              |
                                                              v
                     --rehearse: tempfile ws -> bound() -> drive(FakeRequest) x steps -> STEP n OK -> REHEARSAL_OK
                                                              |
 developer PowerShell: .venv\Scripts\python.exe -m hayes_verify.demo6_console_server --workspace C:/temp/v80-p91/workspace
        | launch line (port, token) -> browser walk (14 steps + R1..R5) -> Ctrl+C "console stopped"
        v
 orchestrator AskUserQuestion x3 (Journey / Accessibility / Usability) -> 91-CHECKPOINT-RULINGS.md (verbatim, alone)
        |  Fail-fix? -> gap plan -> re-walk the failed part only -> re-ask
        v
 freeze: 91-PREREG.json + CHECK91 committed alone (= FROZEN1); D91-16 diff exit 0
        v
 precheck PRECHECK_OK -> collect-check -> shard-1..6 (background, one at a time) -> union-check -> effective
        v
 CHECK91 --classify vs 86-WREG-END.txt -> FINDINGS 0 ?  -- no --> one Accept/Fix STOP per red -> 91-RUN-RULINGS.md
        v                                              -- shard >= 3600 s --> pass 2 (D86-05)
 91-RUN-RECORD.md + 91-CLASS-END.txt -> gsd-verifier -> close by hand -> STOP before /gsd-audit-milestone
```

### Recommended file set (phase directory)
```
91-0N-PLAN.md / SUMMARY.md     # fix, review-gap (if any), packet, sitting, freeze, run, classify
91-REVIEW.md                   # fix-plan review (one round, R90-C4)
91-JOURNEY-PACKET.md           # numbered steps + machine-readable expectations + refusal set
91-JOURNEY-CHECK.py.txt        # --rehearse / --check-record / --self-test
91-CHECKPOINT-RULINGS.md       # verbatim three-question record, committed alone
91-PREREG.json                 # V80_P91 pre-registration (= FROZEN1 commit, alone)
91-PREREG-CHECK.py.txt         # CHECK91, created from 86-PREREG-CHECK.py.txt bytes
91-RUN-RULINGS.md              # only if a D86-04/D79/D40 STOP fires
91-RUN-RECORD.md, 91-WREG-END.txt, 91-CLASS-END.txt
```

### Anti-Patterns to Avoid
- **An executor running shards:** D40-16 says the orchestrator runs them, in session, one at a time.
- **A `!` launch of the console, or any agent holding or stopping it** (D91-06).
- **Folding the browser and version into agent text:** they must be the developer's words.
- **Editing CHECK86, SIT86 or any 86 record:** read them, never edit them.
- **Widening D91-16 to `src/` without asking.**

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| HTTP driving without sockets | A new request harness | `test_demo6_console_server` `drive`/`request_bytes`/`parse_response`/`bound` | Already proven against the handler; D91-05 asks for reuse |
| Shard runs, collection, union | Ad-hoc pytest loops | `scripts/suite_shard_tools.py`, `scripts/suite_precheck.py` | Pinned procedure, tested |
| End-suite classification | A fresh classifier | CHECK91 created from CHECK86's bytes, plus CLASS72 `parse_output` by runpy | Seven review rounds of hardening already in CHECK86 |
| Sitting record checks | Free-form prose | The SIT86 form (relay line, verbatim selection) | Machine-checkable; the T-1-07 lesson |
| Explanations of codes | New text | `views.explanation`, `pages.EXPLANATIONS` | One fixed sentence per code (D89-08, D90-10) |

## Runtime State Inventory

Not a rename or refactor phase, so this section is omitted except for one runtime-state note. The walk creates
`C:/temp/v80-p91/workspace`, which holds the store, the sandbox and the reviews, outside the repository. It is never
read by the suite. Leave it after the phase; do not delete it as an agent.

## Common Pitfalls

1. **The CR90G-IN-01 assertion conflict.** Covered above. Plan the blocking question first.
2. **The Cc/Cf schema agreement test.** Adding a Cc row to `AGREEMENT_CASES` turns it red. Add separate tests
   instead.
3. **The run-note explanation on the not-started text.** It would show the fallback "refused" sentence. Explain codes
   only.
4. **Shard counts.** Each new node needs a bump of shard-6 `collected` and `unsharded_collected` in the same commit.
   `test_suite_shard_partition.py` is in the verify set.
5. **The E501 pin on scripts/.** Avoid `scripts/` for the rehearsal, or keep every line at 100 characters or fewer
   with no tabs.
6. **Console left running at the freeze** gives `PRECHECK_FAIL venv`. It is also why the walk must finish, Ctrl+C
   included, before step 5 of D91-14.
7. **Porcelain drift.** Any in-repo scratch file or `.pytest-temp-*` directory changes N0. Use the scratchpad or
   `C:/temp/v80-p91/run` for every run file. Never pass `--basetemp`.
8. **Piped exit codes.** `| tail` hides pytest's verdict. Read the summary line, and join gate and commit with `&&`.
9. **Verifier and review records.** `reviewed:`/`verified:` midnight placeholders turn R-INST red. Set real instants.
10. **ROADMAP line endings.** Edit by byte-level script (mixed CRLF/LF). Never use `roadmap.*` SDK verbs (the hook
    denies them anyway).
11. **A late console src fix after the walk** violates D91-16 unless the changed part is re-walked first (D91-09).
12. **Executor context.** Executors start near 65% context; set the stop threshold at 85% (memory).

## Code Examples

```python
# Rehearsal core (pattern from tests/test_demo6_console_boundary.py:759-797); in a .py.txt checker
import sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests"))
from test_demo6_console_server import bound, drive, parse_response, request_bytes, TOKEN  # noqa: E402

with tempfile.TemporaryDirectory() as base:
    handler, ws, state = bound(base)
    status, headers, body = parse_response(drive(handler, request_bytes("GET", "/?token=" + TOKEN, token=None)))
    assert status == 303
    status, _h, body = parse_response(drive(handler, request_bytes("GET", "/")))
    assert status == 200 and "<h1>New review</h1>" in body.decode("utf-8")
```

```python
# CR90G2-IN-01 RED test (tests/test_demo6_console_views.py)
def test_the_export_view_offers_the_report_for_an_ok_report_code() -> None:
    assert views.render_export(RUN_ID, report_code=records.CONSOLE_OK) == views.render_export(RUN_ID)
```

## Threat-model suggestions (research target 6)

Every `mitigate` row below names an executable check. Rows marked (new) are created by a task in the same plan.

| Threat | STRIDE | Disposition | Named enforcing check |
|---|---|---|---|
| The agent records a ruling the developer did not give (T-1-07 pattern) | Repudiation | mitigate | `checkpoint:human-verify gate="blocking"`, asked by the orchestrator's `AskUserQuestion`; `91-JOURNEY-CHECK.py.txt --check-record` (new) refuses a section without the exact relay line, a verbatim selection or the browser line; `--self-test` (new) shows each refusal |
| Partial ruling read as whole | Elevation | mitigate | `--check-record` (new) requires exactly three sections, each with its own selection; a Fail-fix question is re-asked and recorded as a new section (asserted by a `--self-test` case) |
| Packet describes pages that do not exist | Tampering | mitigate | `91-JOURNEY-CHECK.py.txt --rehearse <packet>` (new) prints `REHEARSAL_OK`; run before the packet commit |
| The walked code differs from the frozen code | Tampering | mitigate | `git diff --quiet <walked>..<frozen> -- 'src/hayes_verify/demo6_console*.py'` exits 0, recorded in 91-RUN-RECORD.md |
| A fix widens the adapter's reach (a new top or module) | Elevation | mitigate | `tests/test_demo6_console_boundary.py::test_console_adapter_closure_is_confined`, `::test_console_core_closure_matches_its_pin`; `tests/test_demo1a_profile_boundaries.py` (the `== 72` pin) |
| A fix adds a store reach (CR90-IN-09 temptation) | Information disclosure | mitigate | `tests/test_demo6_console_boundary.py::test_the_only_consumption_reach_is_the_read_only_ledger_call` |
| A planted Cc/Cf approval reaches the authorization | Spoofing | mitigate | The new records and core tests from the fix plan, plus the load-bearing disarm leg |
| A refusal page leaks input or a traceback | Information disclosure | mitigate | `tests/test_demo6_console_inspection.py::test_the_coded_view_echoes_nothing_from_the_store`; `tests/test_demo6_console_server.py::test_the_refusal_page_echoes_no_input` |
| A response without security headers | Tampering | mitigate | `tests/test_demo6_console_server.py::test_every_route_response_carries_the_security_headers` |
| An unregistered red waved through | Repudiation | mitigate | CHECK91 `--classify` prints `FINDING … red_unregistered` and exits 1; the D86-04 blocking question per red; `--self-test` (new) |
| Pre-registration tuned after seeing results | Tampering | mitigate | CHECK91 `--check-record` judges the record's bytes at its add commit (the 86-04 form), and `--freeze` prints `FREEZE_OK`; the commit is alone (`git show --name-status <FROZEN1>` lists only the record files) |
| A suite run against a dirty or moved tree | Tampering | mitigate | `scripts/suite_precheck.py <FROZEN> <N0>` prints `PRECHECK_OK` before every launch |
| The console run by an agent (Scope, D91-06) | Elevation | accept | Rationale: no agent tool call can be gated by a test; the plan forbids it and the developer runs the console in their own window. The record states who launched it |
| A live network reach during the walk | Information disclosure | mitigate | `tests/test_demo6_console_boundary.py::test_console_journey_through_the_handler_opens_no_connection_and_starts_no_process` (the same code path, under recorders) |
| Mismatch between the walked browser and the record | Repudiation | mitigate | `--check-record` requires `**Browser (verbatim):**` text taken from the developer's answer |

## Validation Architecture (research target 7)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (repo `.venv`, Python 3.12.10) with `-p tests.aa4_suite_netblock` |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_views.py tests/test_demo6_console_records.py` |
| Fix-plan verify set (the Phase 90 rv-set, about 111 s) | every `tests/test_demo6_console_*.py`, plus `tests/test_demo1a_profile_boundaries.py`, `tests/test_lint_line_length_regression.py`, `tests/test_demo0_component_discovery.py`, `tests/test_demo0_execution_path_reconciliation.py`, `tests/test_run_service_crash_matrix.py::test_no_other_src_module_has_unlisted_dynamic_name_access`, `tests/test_run_service_crash_matrix.py::test_no_tracked_src_module_has_unlisted_dynamic_name_access`, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_completeness.py`, `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` |
| Full suite command | Only the governed six-shard run of D91-14 step 6 (about 5.5 h); never ad hoc |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| RCEND-01 (prep) | The packet describes real pages | rehearsal | `./.venv/Scripts/python.exe -B .planning/phases/91-human-journey-checkpoint-end-suite/91-JOURNEY-CHECK.py.txt --rehearse <packet>` gives `REHEARSAL_OK` | ❌ Wave 0 |
| RCEND-01 (record) | Verbatim, relay-checked, three sections, browser, walked sha, committed alone | record check | `… 91-JOURNEY-CHECK.py.txt --check-record 91-CHECKPOINT-RULINGS.md --packet <packet>` gives `PROBLEMS 0`; `--self-test` passes | ❌ Wave 0 |
| RCEND-01 (judgement) | Real-browser journey, keyboard flow, contrast, usability | manual-only | `checkpoint:human-verify` (D89-09: only the developer judges) | n/a |
| RCEND-02 | No unregistered red against FROZEN_R 3186ef00ca | classification | CHECK91 `--classify …` gives `FINDINGS 0`; `--check-record 91-PREREG.json` gives `PROBLEMS 0`; `--self-test` | ❌ Wave 0 |
| RCEND-02 (same code) | Walked equals frozen console src | command | `git diff --quiet <walked>..<frozen> -- 'src/hayes_verify/demo6_console*.py'` exits 0 | n/a |
| D91-11 items | 7 fixes, RED by AssertionError | unit/handler | The named tests in § Carried Info items, in their existing files | ❌ (added by the fix plan) |

### Sampling Rate
- **Per task commit:** the touched test file(s) plus `tests/test_suite_shard_partition.py` and
  `tests/test_lint_line_length_regression.py`.
- **Per wave merge:** the fix-plan verify set above.
- **Phase gate:** the governed suite, `FINDINGS 0` (or every red ruled), before gsd-verifier.

### Wave 0 Gaps
- [ ] `91-JOURNEY-CHECK.py.txt` (`--rehearse`, `--check-record`, `--self-test`), covering RCEND-01.
- [ ] `91-PREREG-CHECK.py.txt` (CHECK91, created from CHECK86 bytes, RED-first `--self-test`), covering RCEND-02.
- [ ] The fix-plan RED tests in their existing test files, with shard-6 count bumps.

## Security Domain

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | yes (launch token) | Unchanged: `secrets.token_urlsafe(32)`, constant-time compare (R89-P2), strict cookie |
| V3 Session Management | yes | Unchanged: `HttpOnly; SameSite=Strict; Path=/`, port-scoped cookie name |
| V4 Access Control | yes | Unchanged: exact Host check, same-origin POST rule (D90-01) |
| V5 Input Validation | yes | Route full-match patterns; whitelisted forms; Cc/Cf approver (core), extended to the stored approval by CR90-IN-05 |
| V6 Cryptography | no new | — |
| V7 Errors/Logging | yes | Coded refusals with fixed explanations; the status-only access log |

Known threat patterns for this stack (stdlib `http.server` on loopback): Host-header rebinding (exact Host match);
CSRF (Origin / Sec-Fetch-Site); reflected input (`pages.escape`, no echo); header omission (the `end_headers` choke
point). The fix plan touches none of these controls.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `.venv` Python | everything | ✓ | 3.12.10 | — |
| git | precheck, D91-16, records | ✓ | — | — |
| `C:/temp/v67-run/store`, `…/retained-parent/retained-riskmvp-42aa362c`, `C:/temp/v70-render` | D79-03 store legs | ✓ | — | none (a skip is a STOP) |
| `C:/temp/v80-p91/` | walk workspace parent | ✗ (absent) | — | create the empty folder before the walk (an agent may create the empty parent; only the developer launches) |
| Developer's browser | RCEND-01 | developer-side | recorded at the sitting | — |
| `ps -W` (Git Bash) | precheck venv check | ✓ (precheck ran in Ph 86) | — | fails closed |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Shard-6 lands at about 1850-1950 s (1747 plus about 111 s of demo6) | End-suite | If it reaches 3600 s or more, pass 2 runs (already handled by D86-05) |
| A2 | Importing `test_demo6_console_server` from a `.py.txt` with `tests/` on `sys.path` works outside pytest | Rehearsal | The rehearsal script's import fails; fallback: copy nothing, and run the rehearsal as a pytest node in a new test file (then the shard rules apply) |
| A3 | Major browsers send `Origin` (or `Sec-Fetch-Site: same-origin`) on same-origin form POSTs, so steps 2/6/7 pass the D90-01 rule | Journey | A browser without either header gets 403 `CONSOLE_ORIGIN_REFUSED`; the walk would expose it as a Fail-fix |
| A4 | A CHECK91 derived from CHECK86 needs only constants plus the baseline re-basing | End-suite | More logic change means more review rounds |

## Open Questions (RESOLVED)

1. **CR90G-IN-01 disposition.** RESOLVED: routed to the 91-01 Task 1 developer ruling R91-F01. It cannot be fixed without changing `inspection.py:1040`. Ask (Fix by replacing the
   assertion, or carry) before the fix plan's CR90G-IN-01 task.
2. **The `measure-record` route after the last pass.** RESOLVED: routed to the 91-05 Task 1 developer ruling R91-P01. Phase 86 needed ruling R86-P2-Q2A (A1 measured manifest)
   because `measure-record`'s union check refuses on reds. Expect the same for Phase 91. Pre-ask it at the freeze, or
   cite R86-P2-Q2A as precedent only if the developer agrees that it carries.
3. **Browser identity capture.** RESOLVED: agent pick in 91-02 (separate Browser fact prompt). Use the Journey question's free text or a separate fourth question. The planner
   picks; either way, the words must be the developer's.

## Sources

### Primary (HIGH confidence; read in this session)
- `src/hayes_verify/demo6_console_server.py` (all 964 lines), `demo6_console_views.py`, `demo6_console_pages.py`,
  `demo6_console_records.py:230-300`, `demo6_console.py:580-600,640-670,770-800,1079-1110`.
- `tests/test_demo6_console_server.py`, `test_demo6_console_inspection.py`, `test_demo6_console_views.py`,
  `test_demo6_console_records.py`, `test_demo6_console_core.py`, `test_demo6_console_boundary.py` (the cited ranges).
- `tests/test_lint_line_length_regression.py:243-245,744-835,953-1000`, `tests/test_suite_shard_partition.py:392-416`,
  `tests/test_planning_record_frontmatter.py:1-61`.
- `.planning/phases/86-*/86-PREREG.json`, `86-PREREG-PASS2.json`, `86-RUN-RECORD.md`, `86-CLASS-END.txt`,
  `86-PREREG-CHECK.py.txt:1-292`, `86-SITTING-RULINGS.md`, `86-SITTING-CHECK.py.txt` (header), `86-CONTEXT.md`.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `scripts/suite_precheck.py`.
- `.planning/phases/90-*/90-REVIEW.md`, `90-REVIEW-GAPS.md`, `90-REVIEW-GAPS2.md`,
  `90-CHECKPOINT-CLOSE-RULINGS.md`, `90-VERIFICATION.md:66`.
- `tests/suite_shards.json`, `tests/suite_estimates.json`, `schemas/console_approval.schema.json` (measured).

### Secondary
- Project memories: lint gate, E501 pin, rehearse gate tests, consumption sweep, crash matrix, byte pins and basetemp.

## Metadata

**Confidence breakdown:**
- Fix locations and fixes: HIGH. Each one was read at HEAD, and its conflicting assertion was found.
- Journey/refusal map: HIGH. It was derived from the route code and existing passing tests.
- End-suite mechanics: HIGH for the procedure; MEDIUM for the CHECK91 effort.
- Pitfalls: HIGH. Each is grounded in a test line or a memory with a commit.

**Research date:** 2026-12-18
**Valid until:** the next console src commit (the line numbers move) or 2027-01-17
