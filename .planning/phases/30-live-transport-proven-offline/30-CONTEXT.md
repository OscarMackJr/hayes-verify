# Phase 30: Live Transport, Proven Offline - Context

**Gathered:** 2026-09-28
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 30 builds a live, read-only GitHub REST transport and proves it entirely against recorded
responses (TRANSPORT-01..07). The transport has four parts: a repository evidence provider, a
platform evidence provider, a live target resolver, and a writer that retains raw responses and
replays them. It must fit the existing fixture-provider interfaces exactly, and it records into
the Phase 29 live contracts as the developer approved them. It is **never exercised against a live
network connection in this phase**; no test opens one.

Out of scope for this phase:
- the go/no-go checkpoint and the run itself (Phase 31);
- acceptance (Phase 32);
- any per-control evidence design (Q6);
- any edit to the approved demo1b schemas or fixtures (their bytes are frozen by WR-01 at
  9674daa5e1);
- anything demo1a (DEMO-1A stays certified).

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's own selection, made through the orchestrator's
AskUserQuestion in the main session on 2026-09-28. The verbatim record is in
30-DISCUSSION-LOG.md.

### Open forks from the roadmap
- **D30-01 Client: stdlib `urllib.request`.** A single, injectable, in-process fetch function is the
  only network call site. The `-p tests.aa4_suite_netblock` socket block covers it, which is how
  TRANSPORT-07 is enforced. GET-only is enforced at that one call site (TRANSPORT-03). No `gh`
  subprocess and no new runtime dependency.
- **D30-02 Credential: a fine-grained PAT in an environment variable.** The token is scoped to
  `oscarmackjr-twg/RiskMVP` only, has a short expiry and read-only permissions. The developer sets
  it in their own shell and runs the prepared command with `!`, in line with CLAUDE.md § Scope
  amendment ("Who starts it"). The code reads it only in the run command's entry path, injects it
  into request headers, and redacts it from every exception, log line, package and evidence record
  (TRANSPORT-04). **Required permissions:** `Contents: read` and `Metadata: read`, and nothing more
  (this follows from D30-03 and D30-04). The environment variable's name is the planner's choice,
  and it must be pinned.
- **D30-03 EMS-CTRL-022 endpoint: `GET /repos/oscarmackjr-twg/RiskMVP`**, reading its
  `security_and_analysis` block. Only `Metadata: read` is needed. The block may not expose the
  vulnerability-alerts flag itself; this is disclosed, and the control may still resolve
  UNSUPPORTED.
- **D30-04 EMS-CTRL-042 endpoint: the workflow files, read through contents.** The
  `.github/workflows/*` files at the pinned SHA are fetched along the repository provider's own
  commit → tree → blob path. `Contents: read` is enough, and this matches what the existing
  workflow-regex rule actually inspects.
- **D30-05 TARGET_REF_MOVED means API SHA drift in live mode.** Live check 5 refuses when the commit
  the API returns for the pinned SHA does not carry exactly that SHA, or when a fetched tree or blob
  does not belong to that commit. It stays load-bearing, needs no extra permission, and does not
  overlap TARGET_OBJECT_MISSING: a 404 or 422 remains check 4.

### Process
- **D30-06 The SEC-23-01 tripwire is pre-registered per module.** The plan names every new
  `src/hayes_verify/demo1b_*` module up front. The same plan updates
  `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` to
  the exact new count and the exact pinned name set, the same way DI-29-01-01 pinned
  `demo1b_contracts.py`. This ruling covers exactly the modules the plan lists. Any module not
  listed still trips the tripwire, and execution stops for the developer's ruling.
- **D30-07 The network-import gate is extended to demo1b.** A new demo1b-scoped import-confinement
  check allows exactly one named demo1b module to import `urllib`/`http` (the transport's fetch
  module). Every other `src/hayes_verify/demo1b_*` module and every `tests/test_demo1b_*` file that
  imports a network-capable module goes red. It is additive; the existing aa4 gate is not touched.
- **D30-08 The phase runs unattended to close.** Research, planning, execution, review-fix,
  verification and security run without stopping. The only stops are for a developer ruling: a
  forced assertion change, an off-limits file, an unlisted module tripping SEC-23-01, or a review
  loop that keeps producing new Criticals inside earlier fixes.

### Carried forward (already ruled, not asked again)
- Q6: the live transport mirrors the fixture evidence shape at the pinned SHA; there is no
  per-control evidence design.
- Q7: a live platform provider is built.
- Q8: four safeguards: a pre-registered prediction (done, Phase 28), a network-free preflight, a
  consumption record, and live-package replay. The replay half is this phase's
  retained-response writer and replay provider. The preflight and consumption record are Phase 31
  unless the planner shows they belong here.
- Phase 28 TRANSPORT ruling: "Proceed to transport". CRITERION: "Only as a request to EMS", so no
  per-control pass criterion is declared.
- Phase 29 contracts: approved "as committed". Live records use `live_github_api:` and validate
  against `schemas/demo1b_live_assessment_package.schema.json`. The target is the demo1b live target
  contract (github.com / oscarmackjr-twg / RiskMVP @ 42aa362c76980a934fbaa470e603b48c7ef4b0b7).

### Claude's Discretion
- Module names under `src/hayes_verify/demo1b_*` (each pre-registered, per D30-06).
- The environment variable name, the fetch function's signature, and the layout of recorded
  responses under `tests/fixtures/demo1b/`.
- How rate-limit headers are classified into read errors, provided nothing is retried
  (TRANSPORT-05).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements, scope, rulings
- `.planning/REQUIREMENTS.md` § TRANSPORT-01..07; `.planning/ROADMAP.md` § Phase 30 (criteria 1-5 and
  the open-forks note).
- `CLAUDE.md` § Scope, § Scope amendment (v4.1) — "Who starts it"; § Threat models; § Environment
  invariants.
- `.planning/v4.1-MILESTONE-START-RULINGS.md` Q6-Q9.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` (TRANSPORT, CRITERION).
- `.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md` (both
  contracts approved) and `29-CONTEXT.md` (D29-01..12).

### Research
- `.planning/research/v4.1/SUMMARY.md` (client conflict ~:70-105, credential ~:76-80 and :187-191,
  Pitfall 7 ~:205-210, endpoint confidence ~:305-306); `STACK.md` (~:69-123 permissions);
  `ARCHITECTURE.md` (~:145, :171-173, :281-309); `FEATURES.md` (~:97-116).

### Seams the live providers must satisfy exactly
- `src/hayes_verify/demo1a_evidence_acquisition.py`: `TargetProvider` (~:231),
  `RepositoryEvidenceProvider` (~:246-273), `PlatformEvidenceProvider` (~:276-288),
  `FIXTURE_SOURCE_PREFIX` (~:125) and its gate (~:456).
- `src/hayes_verify/demo1a_repository_evidence_provider.py` (`RepositoryEvidenceSource` ~:150/203,
  `CAPABILITY_CONTROL_GATES` ~:253) and `demo1a_platform_evidence_provider.py`
  (`PlatformEvidenceSource` ~:141-186, the record builder ~:106-138, `CAPABILITY_CONTROL_GATES`
  ~:196). These never raise; on failure they return a `read_error`.
- `src/hayes_verify/demo1a_target_resolution.py` — checks 1-5, `TARGET_REF_MOVED` (~:107),
  `_identity_ref_still_points_at_the_contracted_sha` (~:253-264).
- `src/hayes_verify/demo1b_contracts.py` — the live contract loader and validators (Phase 29).

### Network and test harness
- `tests/aa4_suite_netblock.py` — the socket-level block; it covers in-process calls only, not
  subprocesses (~:7-11).
- `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` (~:559);
  it scans `aa4_*` only (~:524-534), which is the gap D30-07 closes.

### Pins a new demo1b module meets
- `tests/test_demo1a_profile_boundaries.py` (the SEC-23-01 outside-glob count, 36 with
  `demo1b_contracts.py`; `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` ~:517-537 if a module assigns outcomes;
  the consumer predicate sweep ~:1089-1107).
- `tests/test_demo1a_adoption_manifest.py` `ADOPTION_COLLISION_SCAN_GLOBS` (~:539-543).
- `SANCTIONED_SUBPROCESS_READERS` via `assert_reach_only_sanctioned_subprocess_readers`
  (`tests/test_demo0_summary.py` ~:54-62, :739).
- The Phase 15 discovery-token lesson: run every `tests/test_demo0_*.py` after a new module is added.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The fixture providers' never-raise `read_error` pattern and record builders. The live providers
  mirror them, differing in the `live_github_api:` source and the acquisition method.
- `demo1b_contracts` validators, for checking a live package is valid before it is written.
- The shape of the git reader's allowlist (`demo1a_git_reader`), a precedent for pinning the verb
  and path allowlist for GET-only.

### Established Patterns
- Name every new test `tests/test_demo1b_*.py` (outside T-23-52 and the demo1a globs).
- Checks fail closed from the first draft, with a RED positive control for each and independently
  re-derived sets (the Phase 28 lesson).
- Pre-register every figure. Execution stops on a mismatch rather than bending the code.

### Integration Points
- Phase 31's go/no-go and run command use this transport through the same seams the fixture
  pipeline uses. The credential environment variable is read only on that command's path.

</code_context>

<specifics>
## Specific Ideas

- Standing hazards from Phases 28 and 29 still apply:
  - `./.venv/Scripts/python.exe` only;
  - the process check is `ps -W | grep -i venv | grep -ic "pytho[n]"`, not the blind `py[t]est`
    grep;
  - background runs only through `run_in_background`, never `nohup`/`&`;
  - one test process at a time;
  - `git add --` with explicit paths only;
  - porcelain stays 265;
  - tracking is written by hand;
  - no banned git verbs.
- Recorded responses are synthetic recordings shaped like real GitHub REST responses for the ruled
  endpoints. No real response is fetched in this phase.

</specifics>

<deferred>
## Deferred Ideas

- Held from Phase 28, still undecided: the R3-WR-01 follow-on, WR-09, `ALLOWED_HAYES_ATTRIBUTES`,
  and DI-28-SUITE-01.
- The network-free preflight and consumption record (Q8) belong to Phase 31 unless planning shows
  otherwise.

</deferred>

---

*Phase: 30-live-transport-proven-offline*
*Context gathered: 2026-09-28*

## Addendum 2026-09-28 -- rulings after research

Two open questions surfaced by 30-RESEARCH.md, asked through the orchestrator's own AskUserQuestion
in the main session on 2026-09-28. The selections are verbatim.

- **D30-09 The demo1b acquisition orchestrator is built in Phase 30** ("Phase 30, 5th module
  (Recommended)"). `demo1a_evidence_acquisition.py` is pinned to `fixture:` records, so a new
  `src/hayes_verify/demo1b_evidence_acquisition.py`, pre-registered for SEC-23-01 under D30-06,
  runs the live providers through the same seams. It validates against the live package schema and
  writes the package, and it is proven end to end on recorded responses. Phase 31 then adds only
  the preflight, the consumption record, the go/no-go gate and the run command.
- **D30-10 The live resolver keeps five refusal codes, with a live substitution check** ("Live
  substitution check (Recommended)"). Live check 3 (`TARGET_REPOSITORY_SUBSTITUTED`) refuses if the
  repository `GET /repos/oscarmackjr-twg/RiskMVP` returns (its `full_name` and `id`) is not exactly
  the contracted repository, for example after a rename or transfer redirect. It needs Metadata:
  read only. This overrides 30-RESEARCH.md's four-code recommendation (its Assumption A1).

## Addendum 2026-09-28 -- ruling after planning

Asked through the orchestrator's own AskUserQuestion in the main session on 2026-09-28, after the
planner found that the live orchestrator trips SEC-23-01's routing sweep. The selection is verbatim.

- **D30-11 The live orchestrator is added to the routing exemptions, earned by a test** ("Exempt it,
  proven (Recommended)").
  - `src/hayes_verify/demo1b_evidence_acquisition.py` is added to `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`
    in `tests/test_demo1a_profile_boundaries.py`, taking the measured set from 8 to 9.
  - The exemption is earned by the named demo1b test
    `tests/test_demo1b_live_assessment_run.py::test_the_run_assigns_no_outcome_of_its_own`. It spies
    on `evaluate_every_control` and proves the outcomes pass through unchanged, the same reasoning
    that admitted `demo1a_run_entrypoint.py` in plan 26-03.
  - The alternatives offered were deriving the outcome vocabulary from the schema to avoid the
    syntactic sweep, and moving package assembly to Phase 31. Neither was selected.
