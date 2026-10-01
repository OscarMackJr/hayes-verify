**Prepared by an agent. It rules on nothing.** This is Phase 31's packet for its blocking go/no-go gate (ONERUN-02, ROADMAP Phase 31 Success Criterion 2): three independent items, so that each can be ruled on from the committed code, tests, prediction and ledger rather than from an agent's summary of them. Every figure below comes from those committed files; `tests/test_demo1b_go_no_go_gate_record.py` fails if a question, label, description or required statement here is dropped or altered. Nothing here is a ruling, a preference or a default.

**How to read it.** § Questions as they will be asked holds each item exactly as the orchestrator will ask it, header, question and option labels included. The sections before it hold what the GO_NO_GO question names: § Prediction, § Preflight, § Command, § Token and § Conclusions. The sections after it hold the material each item names. The two slots in § Preflight marked for the orchestrator are filled by the orchestrator itself, from its own runs, before this gate is asked; they are not filled by the agent that prepared this packet.

**The item list, in the order asked:** GO_NO_GO, STARTED, ID_LOOKUP.

**No option label carries a recommendation.** Every option is yours to choose; none is preferred, suggested or defaulted.

**Independence.** GO_NO_GO, STARTED and ID_LOOKUP are asked and recorded separately, each in its own `AskUserQuestion` call. A partial ruling closes only its own item. STARTED is asked and recorded whatever you rule on GO_NO_GO, and ID_LOOKUP whatever you rule on the other two. No item's answer changes how another is asked or recorded.

**The gate is reached, not performed, until you rule.** This checkpoint carries `gate="blocking"` and is never auto-approved: not by `workflow.auto_advance`, not by `workflow._auto_chain_active`, not by `workflow.human_verify_mode`, and not by D31-06 or the standing unattended ruling of 2026-09-17 (run continuously, stop only at blocking gates), all of which stop at this gate. Recording a ruling starts nothing. No agent starts the run or holds the token.

**Where the ruling is recorded:** `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CHECKPOINT-GO-NO-GO-GATE.md`, which today records all three items as NOT YET ASKED and NOT YET RULED. Only the orchestrator writes it, verbatim, and commits it alone.

## Already ruled, not asked again

These are your own earlier rulings, and earlier decisions this phase inherits. This gate does not re-open any of them.

- **The Scope amendment** (CLAUDE.md § Scope amendment -- v4.1 DEMO-1B one-run acceptance), adopted at Phase 27's closing review gate, `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, ruling commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c` (AUTHZ and SCOPE, "Adopt as drafted"). It permits exactly one DEMO-1B run:
  - target `https://github.com/oscarmackjr-twg/RiskMVP` at commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`;
  - owner approval "Developer is the sole owner and committer; approval is this ruling. Dated.";
  - profile "Full profile: 21 controls" and evidence classes "All six classes";
  - read-only GitHub API access to that repository only, and one local, non-promoted assessment package under `evidence/demo1a_runs/`;
  - no push, merge, workflow dispatch, binding activation, evidence promotion or target mutation, and no second run;
  - consumed by the first run started under it, whatever its outcome.
- **Start ruling Q3** (`.planning/v4.1-MILESTONE-START-RULINGS.md`): the authorization expires at the close of milestone v4.1, used or not.
- **Start ruling Q4**: you start the run yourself, by running the agent-prepared command with `!` and supplying the read-only credential in your own environment. No agent holds the credential or starts the run.
- **Start ruling Q6**: "Live mirror of fixture shape". The live acquisition reads the demo1a fixture repository's four evidence paths at the pinned commit, and nothing per control.
- **Start ruling Q8**: all four safeguards are requirements -- pre-registered prediction, network-free preflight, consumption record, live-package replay.
- **Phase 29 contract gate**: the live target contract and the live assessment-package schema were ruled "Approve" at ruling commit `9674daa5e1`. WR-01 freezes those bytes; the run refuses any other contract bytes before anything is consumed.
- **Phase 31 decisions D31-01..D31-06** (31-CONTEXT.md): D31-01 the consumption record is a committed `.planning` file; D31-02 "v4.1 closed" is a pinned marker file; D31-03 one new entry module, no arguments; D31-04 the real repository id is a pinned constant with a test; D31-05 the preflight is a named test the orchestrator runs; D31-06 unattended to this gate, which stops.
- **The repository id** `1147623580`, which you supplied, recorded verbatim in `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`. Whether your lookup of it was within the Scope amendment is not ruled; it is item ID_LOOKUP below.

What is left open by all of these, and asked here: whether the run goes ahead (GO_NO_GO); what counts as "started" (STARTED, the roadmap's own open fork, D31-01 "Not decided here"); and the ID_LOOKUP question.

## Prediction

The pre-registered prediction is `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, sha256 `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704`, committed in Phase 28 (28-02) before any transport code existed. Its human-readable companion is `docs/demo1b/DEMO_1B_W1_PREDICTION.md`.

- **Every one of the 21 controls: UNSUPPORTED**, refusal code `EMS_NOT_APPLICABLE_RULE_ABSENT`, at position 4 of the applicability checks, with condition codes `APPLICABILITY_UNRESOLVED`, `EMS_NOT_APPLICABLE_RULE_ABSENT`, `EVALUATOR_NOT_INVOKED`.
- **Run level:** `per_state_counts` UNSUPPORTED 21 and every other state 0; `run_status` NO_CONTROL_RESOLVED; exit code 0.
- **Why (audit W1):** EMS pins `not_applicable_rule` to null for these controls, and Hayes may not set an EMS value, so applicability cannot resolve for any control, whatever the repository contains. Exit 0 with a sealed package and NO_CONTROL_RESOLVED occur together. Neither is evidence that any control resolved, and a green pipeline is not acceptance.
- **What would falsify it** is listed in the prediction document's own § What would falsify it, including any acquisition read error producing a governed stop instead of a sealed package. A mismatch is reported at Phase 32 as a divergence, never explained away.

## Preflight

The preflight is the named test `tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization` (D31-05), with eleven companion tests selected by `-k preflight`. It drives `demo1b_run.build_run_inputs` and then `demo1b_run.assess`, the same route the command takes. The netblock is on, the credential variable is deleted, and the consumption record and close marker are redirected under pytest's `tmp_path`. It asserts exit 0, a valid written package, 21 UNSUPPORTED, NO_CONTROL_RESOLVED, a control-by-control match with the prediction, and that no consumption record is written.

**The corpus is synthetic.** It is made of recorded responses rebuilt in memory around repository id 1147623580, with all four ruled paths present; it is never a live response. The preflight proves that the pipeline composes over the ruled target tuple. It does not predict what the live API will return (T-31-27, accepted).

The command:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v
```

### Executor's run (31-03)

Run by the 31-03 executor at commit `faaa5ca633` (the commit that added these tests), quoted verbatim from `31-RED-OBSERVATIONS.md` § 31-03 Task 1. The exact command's output (`-q` and `-v` cancel, so it prints no PASSED lines):

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 43 items / 31 deselected / 12 selected

tests\test_demo1b_run.py ............                                    [100%]

===================== 12 passed, 31 deselected in 36.51s ======================
```

The same command without `-q`, which prints every PASSED line:

```
tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization PASSED [  8%]
tests/test_demo1b_run.py::test_the_preflight_matches_the_pre_registered_prediction PASSED [ 16%]
tests/test_demo1b_run.py::test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths PASSED [ 25%]
tests/test_demo1b_run.py::test_the_preflight_refuses_a_substituted_repository_id PASSED [ 33%]
tests/test_demo1b_run.py::test_the_preflight_is_unconditional PASSED     [ 41%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[readme] PASSED [ 50%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[security] PASSED [ 58%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[codeowners] PASSED [ 66%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[ci-workflow] PASSED [ 75%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[none-of-four] PASSED [ 83%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[before-any-request] PASSED [ 91%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[at-first-request] PASSED [100%]

===================== 12 passed, 31 deselected in 36.46s ======================
```

### Orchestrator's own run

Run by the orchestrator at commit `2dd38c6edde1ae9535913b45e190d4c9b7a7f112` on 2026-10-01, after the full suite below. The exact command `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v`, exit 0, final line verbatim:

```
================ 12 passed, 120 deselected in 75.09s (0:01:15) ================
```

A supplementary run of the same selection without `-q` (`./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v`), at the same commit, exit 0, to show the PASSED lines:

```
tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization PASSED [  8%]
tests/test_demo1b_run.py::test_the_preflight_matches_the_pre_registered_prediction PASSED [ 16%]
tests/test_demo1b_run.py::test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths PASSED [ 25%]
tests/test_demo1b_run.py::test_the_preflight_refuses_a_substituted_repository_id PASSED [ 33%]
tests/test_demo1b_run.py::test_the_preflight_is_unconditional PASSED     [ 41%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[readme] PASSED [ 50%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[security] PASSED [ 58%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[codeowners] PASSED [ 66%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[ci-workflow] PASSED [ 75%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[none-of-four] PASSED [ 83%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[before-any-request] PASSED [ 91%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[at-first-request] PASSED [100%]
================ 12 passed, 120 deselected in 60.11s (0:01:00) ================
```

### Orchestrator's full-suite run

Run by the orchestrator at commit `2dd38c6edde1ae9535913b45e190d4c9b7a7f112`, 2026-10-01T14:14:05Z to 15:48:09Z, one background process: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, exit 1. Final line verbatim:

```
6 failed, 4865 passed, 1 skipped in 5643.35s (1:34:03)
```

The six failures are exactly DI-26-01, DI-26-02 and DI-28-SUITE-01's four:

```
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

An earlier full-suite run, at `0eaa3d950a`, gave `7 failed, 4864 passed, 1 skipped in 5554.15s (1:32:34)`. The seventh failure, `tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit` on `.gitignore`, came from round-1 fix P31-IN-02 (`3440472770`). Under D31-06 the orchestrator stopped. The developer ruled to revert the two added lines; the verbatim ruling is in `31-REVIEW-FIX.md` § Post-script (`2dd38c6edd`), and the revert is `37ff956ca3`. This run is the rerun after that revert.

## Command

You run exactly this line, yourself, after a go (start ruling Q4):

```
! ./.venv/Scripts/python.exe -m hayes_verify.demo1b_run
```

It takes no argument and has no dry-run or preflight mode (D31-03, D31-05): the only thing it ever does is the real run. Everything it uses is pinned in `src/hayes_verify/demo1b_run.py`:

- **Target:** repository `https://github.com/oscarmackjr-twg/RiskMVP`, commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, repository id `1147623580` (from `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`, pinned by a test). If the API reports any other id, the run refuses with `TARGET_REPOSITORY_SUBSTITUTED` (exit 6).
- **Target contract:** the frozen file `tests/fixtures/demo1b/contracts/live_target_contract.valid.json`, sha256 `5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2`, approved at the Phase 29 contract gate (`9674daa5e1`). The command loads this file; any other bytes are refused before anything is consumed (exit 25). It lives under `tests/` on purpose: the gate-approved contract and the test fixture are the same document.
- **Profile:** reached only through the Phase 23 profile approval gate at this repository's HEAD; the module reads no profile file itself.
- **Acquisition paths** (start ruling Q6, "Live mirror of fixture shape": the demo1a fixture repository's `evidence_paths`, in order): `README.md`, `SECURITY.md`, `CODEOWNERS`, `.github/workflows/ci.yml`.
- **Run directory:** `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` (gitignored; the one local, non-promoted package).
- **Consumption record:** `.planning/v4.1-DEMO1B-CONSUMPTION.json` (D31-01). It is published exclusively and never overwritten; any start is refused while it exists, committed or not.
- **Close marker:** `.planning/v4.1-MILESTONE-AUDIT.md` (D31-02), or the same file archived at `.planning/milestones/v4.1-MILESTONE-AUDIT.md`, where `milestone.complete` moves a milestone audit (P31-WR-03). Once the v4.1 close writes either, every start is refused.

**`main`'s refusal order.** Every entry check (steps 1 to 6 below) comes before any record or request. The run's own pre-request checks (the list in step 7) run a different number of times at the two started points. At "At first request" they run once, inside the run, before its record. At "Before any request" they run twice: once at step 7, before the record, and once more inside the run (step 8), after the record. If one of them passes at step 7 and then refuses in the second execution, because something changed between the two (for example HEAD moving so that the profile's ruling commit is no longer reachable from it, or `../ems` changing) or because of a transient git or filesystem failure, the run stops after the record with no request made, and the authorization is consumed (P31R2-CR-01; `tests/test_demo1b_run.py::test_a_check_failing_only_in_the_run_consumes_with_no_request` reproduces it). A change to the profile file is not such a cause: the profile is loaded once, at step 6, and both executions use that loaded copy (P31R3-IN-02). The step 7 execution, which separates the two, takes a few seconds, and the time varies. Measured so far: 3.8 s and 5.1 s by the round-2 review, before step 7 used a scratch run root (`31-REVIEW-2.md`, probe P1); 4.29 s and 6.01 s by the round-3 review at `eae3acb0f9`, after that change (`31-REVIEW-3.md`, probe Q6); and 3.26 s and 3.44 s when the round-3 fix re-ran the same probe at `b769940fbf`. At "At first request" there is no second execution, so this case does not arise there.

1. The authorization is neither expired (either close-marker path present, checked first) nor already consumed (record present).
2. A started point has been set (the one pinned line; today it is `None`, so the command refuses here).
3. The run directory does not exist yet.
4. The credential variable is present and non-empty (read once, never printed, logged or written), and well-formed by the transport's own rule: printable ASCII with no whitespace, so no trailing space, tab, CR, LF or non-ASCII character (P31-CR-01).
5. The transport is built; at the "At first request" point it is wrapped so the record is written immediately before request 1. If that record is refused (it already exists, v4.1 has closed, or the write fails), the run stops before request 1 and exits with the refusal's own code, 20, 21 or 26 (P31-WR-01). Any other exception raised while that record is being written (one that is not a consumption refusal) is not stopped this way: it reaches the run's own handler, which reports exit 14 and writes a governed package into the run directory, so every later start is refused. If the exception came after the record write, the record exists, and a later start is refused at step 1 with exit 21 (`CONSUMPTION_RECORD_ALREADY_EXISTS`); otherwise it is refused at step 3 with exit 24 while the run directory exists (P31R3-IN-03). The round-2 review found this unreachable with the pinned production paths (P31R2-IN-04, disclosed, not changed).
6. The pinned inputs load: the frozen contract bytes, this repository's HEAD and the gated profile. If any of them is refused or unreadable, or any other exception is raised while they load (for example a git read timing out, or a defect in the profile gate such as an `AssertionError` or a `TypeError`), step 6 refuses with exit 25 (`RUN_INPUT_REFUSED`), its `detail:` naming the exception's type, before any record or request. So `detail: TypeError` can mean a defect in the gate's code, not a bad input (P31R4-IN-04).
7. At the "Before any request" point, the run's own pre-request checks run first, by the run's own code stopped at its first fetch: the start clock, the contract's validity, the run root, the HEAD read, the profile gate, the acquisition paths and the EMS applicability resolution (P31-CR-02). The record is written now, only once they pass. A refusal there exits with the run's own code (6, 7, 8, 10, 12 or 14) and consumes nothing; 6 comes only from the live target resolver's own checks that run before its first request, which the round-2 review found unreachable with the hash-pinned contract and the constant registry (P31R2-IN-03). Step 7 runs these checks against a scratch run root, never against the run directory. The scratch run root is a fresh directory that Python's `tempfile` makes in the directory it resolves: TMPDIR, TEMP or TMP, then the platform defaults, and the current directory as a last resort. So it is under the system temporary directory only in a normal environment. Its removal afterwards is best effort: if it cannot be removed (for example because a file in it is held open), the result stands and the directory is left behind. If it cannot be made, step 7 refuses with exit 25 (`RUN_INPUT_REFUSED`, with the exception's type name as its `detail:`), before any record or request (P31R3-IN-01). A step 7 refusal that the run reports with a package leaves that package only in the scratch root; the report prints `package: none`, the run directory stays absent, and a later start is not refused with exit 24 (P31R2-WR-01). If the run directory has appeared since step 3, step 7 refuses with exit 8 (`RUN_ROOT_NOT_EMPTY`) and writes nothing into it. It does this by writing a marker file into the scratch run root; if that write fails, the command stops with a traceback and no exit code line, also before any record or request. At the "At first request" point the same checks already come before the record. At the "Before any request" point the run then runs the same checks again, after the record (see the paragraph above this list). At the "At first request" point there is no step 7: a pre-request refusal that the run reports with a package (exit 6, 7 or 14) writes `package.json` into the run directory, with no record written. The authorization is then not consumed, and every later start is refused with exit 24 while that directory exists. No record says whether deleting that directory and starting again is permitted.
8. The run.
9. The report, four printed lines.

**Every exit code.**

| Exit | Where | Meaning |
|---|---|---|
| 20 | entry | `AUTHORIZATION_EXPIRED`: a v4.1 close marker exists (either path) |
| 21 | entry | `CONSUMPTION_RECORD_ALREADY_EXISTS`: the authorization is already consumed |
| 22 | entry | `STARTED_POINT_NOT_RULED`: no started point is set |
| 23 | entry | `CREDENTIAL_ABSENT`: the token variable is missing or empty |
| 24 | entry | `RUN_DIRECTORY_PRESENT`: the run directory already exists (including after an "At first request" pre-request refusal that wrote a package and no record; see § Command step 7) |
| 25 | entry | `RUN_INPUT_REFUSED`: the contract bytes, the HEAD read or the gated profile were refused or unreadable, or any other exception was raised while they loaded (for example a git read timing out, or a defect in the profile gate; `detail:` names its type), or (at "Before any request") step 7's scratch run root could not be made |
| 26 | entry | the consumption record could not be written (any other consumption refusal) |
| 27 | entry | `CREDENTIAL_MALFORMED`: the token variable is present but not printable ASCII without whitespace (for example a trailing space, or a CR from a CRLF file) |
| 0 | run | the run completed and the package is written (predicted, with NO_CONTROL_RESOLVED) |
| 6 | run | target refused (for example `TARGET_REPOSITORY_SUBSTITUTED`, or the API's commit is not the pinned one) |
| 7 | run | profile refused |
| 8 | run | seal refused |
| 9 | run | evaluation incomplete |
| 10 | run | run clock refused |
| 11 | run | target unavailable |
| 12 | run | contract invalid |
| 13 | run | acquisition refused: a provider read failed after the target resolved (401/403/404/422/429, rate limit, truncated tree, malformed body, a blob that does not hash to its sha, a retention failure) |
| 14 | run | run failed: an exception no named handler classifies; still a governed stop, with the package written when it can be |

Exits 6, 7, 8, 10, 12 and 14 can also come from the run's own pre-request checks. At "At first request" those come before any record or request. At "Before any request" they come before any record or request when the check refuses at step 7; when a check passes at step 7 and refuses only in the run's second execution, the exit comes after the record, with no request made, and the authorization is consumed (P31R2-CR-01).

Once the record is written it stays, whatever exit code the run then returns (ONERUN-03).

**The four printed lines** after a run: `exit_code: <n>`, `package: <path or none>`, `package_sha256: <sha256 or none>`, and `consumption_record: .planning/v4.1-DEMO1B-CONSUMPTION.json (written)` when this run wrote the record, `(present, not written by this run)` when a record exists that this run did not write, or `(not written)` (P31-IN-03). A refusal prints `refusal: <code>`, `exit_code: <n>` and the same `consumption_record:` line. An exit 25 refusal also prints `detail: <detail>` after its `refusal:` line: a fixed sentence, an exception type name, or the profile gate's exception type name and refusal code, never an exception message, and it is left out if it contains the token (P31R2-IN-01).

### If RiskMVP lacks any of the four files

No agent has looked at RiskMVP, so which of the four files exist at the pinned commit is unknown.

If RiskMVP lacks any of the four files at the pinned commit, the run does not stop: the missing file is skipped, no evidence record is made for it, and the run still writes its package. The authorization is consumed all the same, and there is no second run to fetch a file later. The package does not list the missing files by name; the retained tree listing under the run directory shows which were absent. Put precisely: the retained tree listing shows only the files that were present, and nothing in the package or the run directory names an absent file, so which of the four were absent can be worked out only by comparing that listing with the four paths above (30-VERIFICATION.md IN-05, an open Info finding; T-31-60, accepted).

A missing file is never an acquisition refusal. Exit 13 comes only from a failed read, such as a truncated tree or a blob that does not hash to its sha; a file the tree does not list is never requested. The outcome is 21 UNSUPPORTED either way (W1).

Measured by 31-03 on the synthetic corpus, and asserted by `tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes` (one case per row) and `tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference` (the record's bytes are the same as a four-path run's, at either started point):

| Case | exit | package written | GET count | evidence records | counts / status |
|---|---|---|---|---|---|
| all four present | 0 | yes | 13 | EV-0001..EV-0004, EV-1001, EV-1002 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| README.md absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| SECURITY.md absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| CODEOWNERS absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| .github/workflows/ci.yml absent | 0 | yes | 11 | EV-0001..EV-0003, EV-1001 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| none of the four | 0 | yes | 8 | EV-1001 | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |

For the CODEOWNERS case, 31-03 also measured that the written `package.json` contains no `CODEOWNERS` string, and that no retained file contains it: each retained tree-listing response lists exactly `.github`, `.github/workflows`, `.github/workflows/ci.yml`, `README.md`, `SECURITY.md`.

## Token

- **Variable:** `HAYES_DEMO1B_GITHUB_TOKEN`. It is the only credential the command reads, and it is read only in the command's entry path.
- **Kind:** a fine-grained personal access token. Resource owner `oscarmackjr-twg`. Repository access: only `oscarmackjr-twg/RiskMVP`.
- **Repository permissions:** `Contents: read` and `Metadata: read`, and nothing else. `Metadata: read` covers the repository read (EMS-CTRL-022, D30-03); `Contents: read` covers the commit, tree and blob reads, including the workflow file (EMS-CTRL-042, D30-04). Every request is a GET; redirects are never followed.
- **Expiry:** the shortest you accept.
- **Shape:** the variable must hold the token alone: printable ASCII, no whitespace. A trailing space, a tab, a CR or LF (for example from reading a file saved with CRLF line endings) or a non-ASCII character is refused with `CREDENTIAL_MALFORMED` (exit 27) before any record or request, so it does not use up the authorization (P31-CR-01). The refusal never prints the value.
- **Never type the token into the ! line**, because that line is recorded in the conversation. The variable must be present in the environment the `!` command runs in; how you supply it is yours (start ruling Q4).
- **Plain disclosure:** any process running as you can read an environment variable, including an agent's tool call. No test can prevent that (T-31-28, accepted in 31-05). The code never prints, logs or writes the token, and redacts it from every exception, log line, package and evidence record (TRANSPORT-04).
- No agent starts the run or holds the token.
- Revoke the token after the run.

## Conclusions

**What the run can establish:**

- whether the pinned pipeline runs end to end against the live GitHub API at the pinned commit;
- the retained live responses, under the run directory;
- the actual per-control outcomes, set against the pre-registered prediction;
- one local, gitignored, unpromoted package.

**What it cannot establish:**

- It is not a compliance conclusion about the target.
- No per-control pass criterion exists (W1), so no control is predicted to resolve.
- Acceptance is your ruling at Phase 32, not an outcome of the run.
- The four classes without an acquisition seam (service, organizational, application, EMS) are not acquired; they resolve UNSUPPORTED, disclosed (start ruling Q2).
- The preflight's synthetic responses do not predict the live ones.
- No second run exists: whatever this run returns is the one result.

## Questions as they will be asked

### GO_NO_GO

**Header:** Go/no-go

**Question:** Do you give a go for the one authorized DEMO-1B run, which you start yourself with the exact command in § Command? § Prediction, § Preflight, § Token and § Conclusions present the pre-registered prediction, the preflight result, every token permission and what the run can and cannot conclude. No option carries a preference. To attach a condition, choose Other and type it; it is recorded verbatim, and nothing runs until it is resolved. (31-GO-NO-GO-PACKET.md § GO_NO_GO)

- Go -- Recorded as a go. If STARTED selects one of the two pre-built points, that one pinned line in src/hayes_verify/demo1b_run.py is set, and the command is then presented for you to run with !. No agent starts the run or holds the token.
- No-go -- Recorded as a no-go. No started point is set, so the command refuses before any record or request; nothing runs, and the authorization stays unconsumed until v4.1 closes.

### STARTED

**Header:** Started

**Question:** What counts as "started": the instant the one-run authorization is consumed and the dated consumption record is written? Both options are already built and tested in src/hayes_verify/demo1b_run.py; your answer selects one by setting one pinned line after this gate. No option carries a preference. To name another point, choose Other and type it; no code exists for it, so the run does not proceed until that point is planned and gated. This item is asked and recorded whatever you ruled on GO_NO_GO. (31-GO-NO-GO-PACKET.md § STARTED)

- Before any request -- The record is written once every local check has passed and immediately before the run begins, before any GitHub request. A run that stops after that point, even before its first request, has consumed the authorization.
- At first request -- The record is written immediately before the first GitHub request, the authenticated metadata read of the repository, so that call counts as started. A run that stops before any request has not consumed the authorization.

### ID_LOOKUP

**Header:** Id lookup

**Question:** Before this phase you ran gh api repos/oscarmackjr-twg/RiskMVP --jq .id yourself, in your own environment, and supplied the repository id 1147623580 (.planning/v4.1-RISKMVP-REPOSITORY-ID.md). That lookup is recorded as not ruled against CLAUDE.md § Scope amendment. Was it within the Scope amendment? No option carries a preference. Your answer does not change how GO_NO_GO or STARTED is asked or recorded. (31-GO-NO-GO-PACKET.md § ID_LOOKUP)

- Within amendment -- The lookup is recorded as within CLAUDE.md § Scope amendment. The record states only that; nothing else follows from it automatically.
- Outside amendment -- The lookup is recorded as outside CLAUDE.md § Scope amendment. The record states only that; anything that follows is a separate question asked later, outside this record.
- Not ruling now -- The lookup stays recorded as not ruled. Nothing else changes.

## GO_NO_GO

The GO_NO_GO question names § Prediction, § Preflight, § Command, § Token and § Conclusions above; everything it asks you to weigh is there. In short: the command is the one line in § Command; the token is the one variable in § Token with the two read permissions; the prediction is 21 UNSUPPORTED with NO_CONTROL_RESOLVED and exit 0; the preflight's results are in § Preflight, including the orchestrator's own runs once filled in; and the run's limits are in § Conclusions.

A go does not by itself make the command runnable. The command refuses with `STARTED_POINT_NOT_RULED` (exit 22) until one pinned line is set, and that line is set only after a go together with a STARTED answer naming one of the two pre-built points (§ After the ruling). A condition typed through Other is recorded verbatim; nothing runs until it is resolved.

## STARTED

"Started" is the instant the one-run authorization is consumed: the dated consumption record `.planning/v4.1-DEMO1B-CONSUMPTION.json` is written, and from then on every further start is refused. The roadmap left this open (D31-01, "Not decided here"). Both answers are already built, as separate functions in `src/hayes_verify/demo1b_run.py`, so your answer selects one without new code after this gate:

- **Before any request** is `consume_before_any_request`. The record is written after every local check has passed (both close-marker paths, the started point, the run directory, the credential's presence and shape, the contract bytes, the HEAD read, the profile, and the run's own pre-request checks) and before the first GitHub request. Tests: `tests/test_demo1b_consumption_record.py::test_consume_before_any_request_writes_the_record_at_its_point` and `tests/test_demo1b_run.py::test_main_consumes_before_any_request_at_the_entry_point`. For a run that stops early: any stop after the record is written, including a network failure on the very first request, has consumed the authorization. At this point the run's own pre-request checks run twice, once before the record and once more inside the run after it; a check that passes the first time and refuses the second time (a change, or a transient git or filesystem failure, in between) stops the run after the record with no request made, and the authorization is consumed (P31R2-CR-01, § Command).
- **At first request** is `consuming_fetch`, which wraps the transport. The record is written on the first call only, immediately before the first GitHub request (the authenticated metadata read of the repository), and if the record cannot be written no request is made. Tests: `tests/test_demo1b_consumption_record.py::test_consuming_fetch_writes_the_record_immediately_before_the_first_request`, `::test_consuming_fetch_never_requests_when_the_record_cannot_be_written`, `::test_consuming_fetch_writes_nothing_when_no_request_is_made`, and `tests/test_demo1b_run.py::test_main_consumes_at_the_first_request` and `::test_a_first_request_start_is_not_consumed_by_a_pre_request_refusal`. For a run that stops early: a stop before any request has not consumed the authorization; once the first request is attempted, it has. At this point the run's own pre-request checks run once, before the record. A pre-request refusal that the run reports with a package (exit 6, 7 or 14) writes that package into the run directory with no record written; the authorization is not consumed, and every later start is refused with exit 24 while that directory exists (P31R2-WR-01, § Command step 7; `tests/test_demo1b_run.py::test_at_first_request_a_packaged_pre_request_refusal_leaves_its_package_and_no_record`).

At the first-request point, a record written before a run refused after its first request stays, unchanged (`tests/test_demo1b_run.py::test_the_record_survives_a_run_refused_after_its_first_request`, a 404 on the metadata read); at that point a run-clock refusal (exit 10) before any request writes no record (`::test_a_first_request_start_is_not_consumed_by_a_pre_request_refusal`). At either point, an absent evidence file makes no difference to the record (`tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference`). `tests/test_demo1b_consumption_record.py::test_the_started_points_are_exactly_the_two_pre_built_points` pins that there are exactly these two. An Other answer names a point no code exists for; the run does not proceed until that point is planned and gated.

## ID_LOOKUP

On 2026-09-29 you ran `gh api repos/oscarmackjr-twg/RiskMVP --jq .id` yourself, in your own environment, and supplied the id `1147623580`; it is recorded verbatim in `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`. That record's § What this record does not decide reads, verbatim:

> - It does not rule whether the developer's lookup falls within the CLAUDE.md § Scope amendment ("Read-only GitHub
>   API access to that repository only", within the one authorized run). The lookup was the developer's own act,
>   in the developer's own environment. Before this, the orchestrator had said the question was the developer's to
>   decide, and no ruling on it was asked or given.
> - It does not start or consume the one-run authorization. No DEMO-1B run has started, and no package exists under
>   `evidence/demo1a_runs/`.
> - It is not a go/no-go ruling. Phase 31's blocking checkpoint is still unperformed.

This packet adds nothing to that question. The three options record your answer and nothing else, and your answer does not change how GO_NO_GO or STARTED is asked or recorded.

## After the ruling

- **After Go, with STARTED naming one of the two pre-built points:** plan 31-06 Task 1 makes one one-line change in `src/hayes_verify/demo1b_run.py`. Before: `STARTED_POINT: Final[str | None] = None`. After: `STARTED_POINT: Final[str | None] = STARTED_BEFORE_ANY_REQUEST` or `STARTED_POINT: Final[str | None] = STARTED_AT_FIRST_REQUEST`, whichever you selected. `tests/test_demo1b_go_no_go_gate_record.py::test_the_started_point_is_the_ruled_value` pins that line to the recorded ruling: it fails if the line is set without a recorded go, to a point you did not select, or left unset after a go that selected one. The command is then presented for you to run with `!`. After the run, the consumption record and the one package are inspected, and the record is committed alone.
- **After No-go:** nothing changes. The line stays `None`, the command refuses before any record or request, and the authorization stays unconsumed until v4.1 closes.
- **After Other on any item:** the orchestrator comes back to you. Nothing is set and nothing runs on an Other answer.
