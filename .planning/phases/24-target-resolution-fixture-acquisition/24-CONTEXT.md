# Phase 24: Target Resolution & Fixture Acquisition - Context

**Gathered:** 2026-09-20
**Status:** Ready for planning

<domain>
## Phase Boundary

A read-only resolver verifies a fixture repository's declared identity against the contracted SHA at
read time, and repository and platform evidence for exactly the approved profile's evidence-source
classes is acquired read-only, with provenance recomputed rather than trusted and no network call
possible.

Requirements: TARGET-01, TARGET-02, ACQUIRE-01, ACQUIRE-02, ACQUIRE-03, ACQUIRE-04.

**Fixtures only.** CLAUDE.md § Scope: no live run, live evidence acquisition, result persistence,
GitHub App use against the target repository, workflow dispatch, push, merge or binding activation is
authorized in any phase of this milestone. Every success criterion must be checkable by fixture test,
code inspection, or written record. Platform evidence comes only from authored, recorded fixture
responses.

</domain>

<decisions>
## Implementation Decisions

All five decisions below were ruled by the developer on 2026-09-20 through the orchestrator's own
AskUserQuestion in the main session, never relayed through a subagent. Verbatim selections are
quoted. They are locked: downstream agents implement them and do not re-ask them.

### Acquisition entry-point naming

- **D24-01:** The repository-evidence acquisition entry point is **`acquire_repository_evidence`**,
  in module **`demo1a_evidence_acquisition.py`**. Developer's verbatim selection:
  *"acquire_repository_evidence (Recommended)"*.

  **Why this was a decision at all.** `collect_repository_evidence` is the natural name for this
  phase's central function and is a **banned discovery token**. It is banned because
  `src/hayes_verify/demo0_component_discovery.py` classifies components on exactly these tokens, so a
  new module carrying one silently reclassifies an AUTH-04 component. Measured at discussion time:
  the token already appears in `src/hayes_verify/collectors.py`,
  `demo0_execution_path_reconciliation.py`, `orchestration.py`, `pilots/orchestration.py`,
  `evaluator_registry.py` and `demo0_component_discovery.py` — 11 occurrences across 6 files. Plan
  23-03 pinned a banned token and the DEMO-0 regression caught it only at execution; this phase
  settles it before a plan pins it.

  **Binding on every plan in this phase:** the full banned set is `applicability_state`,
  `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`. No new
  Phase 24 module, function, constant or test name may introduce any of them. After adding any new
  `src/hayes_verify` module, run **all** `tests/test_demo0_*.py`, not just this phase's own files —
  the Phase 15 discovery-token collision is the precedent.

### Platform-evidence provider seam

- **D24-02:** Build a **new `demo1a_`-namespace provider seam**, rather than reusing
  `aa4_fixture_evidence_provider.py` or adapting it. Developer's verbatim selection:
  *"New demo1a seam (Recommended)"*.

  **Rationale as put to the developer:** every Phase 23 sweep and the Phase 24-27 ancestry predicate
  already recognise `demo1a_` paths, so a demo1a seam inherits those guards for free and does not
  widen SEC-23-01's exposure. Reusing the aa4-named module would place this phase's transport surface
  outside every demo1a sweep's glob — the SEC-23-01 blind spot — and would require the sweeps widened
  first. The cost accepted is re-implementation rather than reuse of 307 proven lines.

- **D24-03:** The seam is **transport-agnostic** and platform evidence comes **only** from authored,
  recorded fixture responses. An import-closure check and the network block must prove no network
  call is possible (ROADMAP criterion 3).

### Target-identity failure taxonomy

- **D24-04:** **One named refusal code per failure mode** — a moved ref, a short SHA, a substituted
  repository and a missing object each get their own code. Developer's verbatim selection:
  *"One code per failure mode (Recommended)"*.

  **Shape to follow:** Phase 23's approval chain, which ended with 11 distinct codes walked
  first-match-wins from a single ordered tuple, with the declared tuple derived from the enforced
  order so the two cannot drift (IN-01). Each code gets its own named test and a load-bearing
  negative control that fires when the control is removed. Per-code reachability must be provable:
  Phase 23's SEC-23-02 and SEC-23-03 showed the value of being able to probe each code individually,
  which a shared code carrying a detail field cannot support.

### Guard-work sequencing

- **D24-05:** A **dedicated guard plan, first** — wave 1 closes all three inherited guard items
  before any other Phase 24 module exists. Developer's verbatim selection:
  *"Dedicated guard plan, first (Recommended)"*.

  **Why first:** the guards then cover every path this phase creates from its first commit, and
  T-23-105's requirement to populate the declared set *in the same phase* is satisfied structurally
  rather than by remembering. The rejected alternative — folding each guard into the plan that
  creates the paths it covers — risks a window in which a module exists and its guard does not, which
  is precisely how WR-04 arose in Phase 23.

  **The three inherited items, all carried from the Phase 23 close:**

  1. **T-23-105 / AR-4 — widen the composed ancestry walk, and populate the declared set.**
     `pre_profile_ruling_phase_artifact_commits` does not walk history; it calls the Phase 21 walker
     and filters that walker's output, and a downstream filter can only narrow. Measured: all six
     escaping shapes (`src/hayes_verify/aa4_result_sink.py`,
     `schemas/aa4_assessment_run.schema.json`, `tests/fixtures/aa4/...`, `registry/...`, a new
     evaluator family, `collectors/repository.py`) are dropped upstream before the Phase 23 predicate
     is reached, while a Phase 24 planning path and a new `demo1a_` path are kept end to end.
     T-23-105 is dispositioned `accept` for exactly this reason: declaring a path is **necessary and
     not sufficient** until the walk is widened.

     **Recorded remedy:** a supplementary first-parent walk inside `demo1a_profile_ancestry` over the
     declared set, using `read_commit`, `diff_tree_blobs` and `is_ancestor` — all already inside
     `demo1a_git_reader.ALLOWED_GIT_VERBS` — unioned with the composed findings, leaving
     `src/hayes_verify/demo1a_checkpoint_ancestry.py` **untouched** under override 28.

     **Phase 24 must widen the walk AND populate the declared set in the same phase**, or the set is
     still inert at the moment it first matters — this phase is the first to create paths of the
     escaping shapes.

  2. **VER-23-01 — widen `_consumes_a_profile`.** Developer's verbatim ruling, 2026-09-20:
     *"Widen the sweep (Recommended)"*. A module of any name that reads
     `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` and takes an **unruled** rule's controls (R3's 66,
     say) as its scope is invisible to the consumer sweep, because `_consumes_a_profile` matches only
     the approved-profile path token or the profile schema name — never the candidate path.
     Reproduced by the orchestrator. Exposure at the Phase 23 close was zero: the only `src/`
     reference to that path is the ancestry module's pinned-path string. The only thing standing
     against it today is the candidate's own `not_a_profile` prose — the prose-reading-as-a-control
     shape CLAUDE.md exists to catch.

     **Ruled remedy:** widen `_consumes_a_profile` to treat the candidate path, **or an unruled rule
     id**, as consumption, with a named test and a planted leg proving it fires.

  3. **SEC-23-01 — widen or declare the boundary sweeps' module scope.** T-23-43 and T-23-50 say
     "a later module" / "a Phase 24+ module", but both sweeps iterate
     `_all_module_names()` = `directory.glob("demo1a_*.py")`
     (`tests/test_demo1a_profile_boundaries.py`), so a later-phase module named without the prefix is
     invisible to both. Measured independently by the orchestrator and the verifier: **46 modules
     excluding `__init__.py`, 11 swept, 35 outside**, 8 outside-glob modules assigning an outcome
     without routing through the fallback, and **0 outside-glob profile consumers**. (The security
     audit's 47/11/36 counts `__init__.py` — same module set, different denominator; this is recorded
     so nobody chases a phantom one-module drift.)

     Note this interacts directly with D24-02: choosing a `demo1a_` seam keeps this phase's own
     modules inside the existing glob, so the remedy here is about later-phase and non-`demo1a_`
     modules, not about Phase 24's own surface.

### Acquisition scope across the profile's evidence-source classes

- **D24-06:** The four approved controls whose evidence-source class is neither
  `EMS_REPOSITORY_EVIDENCE` nor `EMS_PLATFORM_EVIDENCE` are **structurally out of Phase 24's
  acquisition scope**. Developer's verbatim selection: *"Out of scope — record as your ruling"*.
  Ruled 2026-09-20 through the orchestrator's own AskUserQuestion in the main session, after the
  Phase 24 research run surfaced the gap. Never relayed through a subagent.

  **What was ruled.** `acquire_repository_evidence` acquires evidence for exactly
  `EMS_REPOSITORY_EVIDENCE` (15 controls) and `EMS_PLATFORM_EVIDENCE` (2 controls). The remaining
  four — **EMS-CTRL-030** (`EMS_SERVICE_EVIDENCE`), **EMS-CTRL-052**
  (`EMS_ORGANIZATIONAL_EVIDENCE`), **EMS-CTRL-062** (`EMS_APPLICATION_EVIDENCE`) and
  **EMS-CTRL-075** (`EMS_EMS_EVIDENCE`) — resolve `UNSUPPORTED` through the existing
  authority-absent fallback, with **no acquisition attempted and no new refusal code**. Phase 24
  builds two acquisition paths, not six.

  **The gap this closes.** The approved profile declares six `evidence_source_classes` at the
  profile level and its 21 controls span all six, while ACQUIRE-01 and ACQUIRE-02 name only
  repository and platform evidence. ROADMAP criterion 3 previously read "for exactly the
  evidence-source classes the approved profile names" — six — against a requirement pair covering
  two. Criterion 3 is reworded in the same commit as this ruling to name the two classes
  explicitly, so the criterion and the requirements agree.

  **Measured at ruling time** (`./.venv/Scripts/python.exe` against
  `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`): 21 controls — 15
  `EMS_REPOSITORY_EVIDENCE`, 2 `EMS_PLATFORM_EVIDENCE`, and 1 each of `EMS_SERVICE_EVIDENCE`,
  `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_APPLICATION_EVIDENCE`, `EMS_EMS_EVIDENCE`.

  **Do not cite `when_authority_absent` as evidence for this ruling.** The research run offered
  all four controls carrying `when_authority_absent: "UNSUPPORTED"` as support for "intentionally
  unacquired". The orchestrator checked and it does not discriminate: both **in-scope** platform
  controls (EMS-CTRL-022, EMS-CTRL-042) carry `UNSUPPORTED` too. The marker is silent on scope.
  What the ruling rests on is the developer's decision, informed by the research finding that the
  two-class wording traces to `DEMO_1A_PROFILE_CANDIDATE.json:1314` — the text of the **rejected**
  R2 rule, not the ruled R1.

  **Binding on every plan in this phase.** No plan may widen acquisition to a third class, and no
  plan may treat the four out-of-scope controls as a refusal path. A later phase that needs them
  must obtain a fresh developer ruling — this one closes only what it names.

### TARGET-02's "own verb allowlist" — the reuse reading

**D24-07. Developer-ruled 2026-09-20**, during `/gsd-plan-phase 24` plan verification, in answer to
an orchestrator question. Selection verbatim: **"Confirm the reuse reading"**.

TARGET-02's literal text reads "The resolver uses its own verb allowlist." That sentence is
**satisfied by reuse, not by a new declaration**. The target resolver declares no
`ALLOWED_GIT_VERBS` of its own and reaches `subprocess` only through
`demo1a_git_reader`'s existing four-verb allowlist.

This closes **Assumption A1** of `24-RESEARCH.md`, which flagged the ambiguity and correctly
declined to settle it — the alternative reading (a genuinely new, separate allowlist module) is
now ruled out. Plans 24-01, 24-03 and 24-05 already implement this reading and need no change; they
test it in both directions (no `ALLOWED_GIT_VERBS` declared in the resolver; subprocess reached
only through the sanctioned reader; exactly the claimed verb subset reached).

**Binding on every plan in this phase.** No plan may introduce a fifth git-verb allowlist. Note
that `REQUIREMENTS.md`'s TARGET-02 wording still reads as though a new allowlist were required —
see D24-08; the ruling above governs, not the unamended text.

### REQUIREMENTS.md wording drift is accepted, not repaired

**D24-08. Developer-ruled 2026-09-20**, same exchange. Selection verbatim:
**"Leave it, record the drift"**.

`REQUIREMENTS.md`'s ACQUIRE-01 bullet still carries its pre-D24-06 wording ("for exactly the
evidence-source classes the approved profile names"), reading as though all six of the approved
profile's evidence classes were in scope. `ROADMAP.md`'s Phase 24 criterion 3 was updated when
D24-06 was ruled; the `REQUIREMENTS.md` bullet was not.

**Disposition: accept the drift; do not edit `REQUIREMENTS.md` in this phase.** That file is in
every verification report's covered-file set, and editing it has previously staled two prior
phases' verification digests simultaneously. The cost of the repair exceeds the cost of the drift,
because no plan depends on the stale wording: every Phase 24 plan implements D24-06's two-class
scope, proven in both directions by 24-07 Task 2.

The same applies to TARGET-02's wording under D24-07.

**For whoever runs the next milestone-level documentation pass:** ACQUIRE-01 should be reworded to
match ROADMAP criterion 3, and TARGET-02 to match D24-07. Both are deferred, not forgotten.

### Claude's Discretion

Module decomposition beyond the two names fixed in D24-01, the internal shape of the provider seam,
the concrete refusal-code spellings, wave count and plan boundaries beyond "guards first", and the
fixture repository layout — all left to research and planning, subject to the decisions above.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing rules
- `CLAUDE.md` — § Threat models (every `mitigate` row names an executable check, or carries `accept`
  with a rationale), § Environment invariants (interpreter binding T-1-28; protected worktree
  T-1-11), § Scope (no live run authorized in any phase of this milestone), § Critical anti-patterns.
- `.planning/STATE.md` frontmatter `stopped_at` — the Phase 23 close record, the developer's rulings,
  and the standing operational rules.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-01-PLAN.md` § Repository
  overrides — overrides 1-40 bind every Phase 23 plan and are the precedent shape for this phase;
  override 27 (`../ems` by digest), 28 (frozen C2 files), 31 (bytes), 33 (interpreter sweep),
  39 (ruled artifacts frozen), 40 (out-of-scope findings).

### The approved profile this phase consumes
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` — 21 controls under rule R1, controls
  digest `sha256:fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff`, EMS pin
  `62a8955dc28d9458cd1167fad314926e057c31fc`. **Reach it only through the Phase 23 gate.**
- `src/hayes_verify/demo1a_profile_approval_gate.py` — `load_approved_profile`,
  `approved_profile_refusal`, `PROFILE_RULING_RECORD_COMMIT`, the 11-code chain and
  `_APPROVAL_CHECKS`. Note its stated limit: `load_approved_profile` reads the working tree while
  every other Phase 23 read is commit-bound, bounded field-by-field by the identity, date, digest,
  version and class checks (20 mutations tested, all 20 refuse).
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` —
  the developer's seven verbatim selections, committed alone at `3c8e899f0c`. **Read-only. Never
  re-ask, re-rule, re-interpret or treat as suspect.**

### The Phase 23 close, which defines this phase's inherited work
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-VERIFICATION.md` — GOAL
  ACHIEVED, 4/4 criteria, and VER-23-01 in full.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-SECURITY.md` — 99/99 threats
  closed, and SEC-23-01/02/03.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW.md` — the code review
  whose CR-01/CR-02 and WR-01..WR-05 shaped the hardened gate this phase consumes.
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-13-SUMMARY.md` — the declared
  path set, its stated fourth limit, and the recorded ROADMAP criterion-2 rewording (including the
  clause that a declared path counts only once the composed walk is widened to surface one).

### Pinned allowlists this phase must prove byte-unchanged (ROADMAP criterion 2)
- `src/hayes_verify/aa4_git_object_provider.py`
- `src/hayes_verify/stream_git_object_provider.py`
- `src/hayes_verify/demo0_git_reader.py`

Pin the check to a revision (`git diff --quiet <rev> -- <paths>`), not a bare `git diff` — a bare
diff passes vacuously on a committed edit. This is override 28's shape.

### Roadmap and requirements
- `.planning/ROADMAP.md` § Phase 24 — goal, five success criteria, dependencies.
- `.planning/REQUIREMENTS.md` — TARGET-01, TARGET-02, ACQUIRE-01..04.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo1a_git_reader.py` (565 lines): `read_commit`, `read_tree`, `read_blob_bytes`,
  `diff_tree_blobs`, `is_ancestor`, `resolve_head_commit`. Its `ALLOWED_GIT_VERBS` is exactly
  `cat-file`, `rev-parse`, `for-each-ref`, `merge-base` — **no history-listing verb**. This is the
  read-only boundary every Phase 23 module reaches subprocess through, and the four verbs already
  cover the supplementary ancestry walk D24-05 item 1 requires.
- `src/hayes_verify/aa4_fixture_evidence_provider.py` (307 lines) and `aa4_evidence_contract.py`
  (141 lines): proven fixture-provider transport logic. **Not being reused** per D24-02 — recorded
  here as the reference implementation to read, not to import.
- `tests/fixtures/aa4_evidence/`, `tests/fixtures/aa4_runs/`, `tests/fixtures/demo1a/`: existing
  fixture layouts to follow.

### Established Patterns
- **Refusal chains:** one ordered tuple of (code, predicate) pairs, walked first-match-wins, with the
  declared code tuple derived from that same tuple so order cannot drift. Every code gets a named
  test plus a load-bearing leg that rebinds through module globals at call time.
- **Negative controls:** a control is proven by a test that fires when the control is removed. Name
  them `..._is_load_bearing` or `..._fires_on_a_planted_...`. A declared constant with no leg that
  fires it is forbidden.
- **Never a default argument for a value a test must rebind.** A default binds at `def` time; resolve
  from the module global at call time when the argument is `None`. Phase 23's W2 caught exactly this.
- **Append-only RED ledger:** `{phase}-RED-OBSERVATIONS.md`, numstat deleted-lines column must read 0.
- **Records regenerate:** any committed `docs/demo1a/` record must equal its regeneration under a
  named test.

### Integration Points
- The approved profile's `evidence_source_classes` (six classes at R1) determine exactly what is
  acquired — ACQUIRE-02. Reach the profile only through the Phase 23 gate.
- `src/hayes_verify/demo1a_profile_ancestry.py` — the supplementary walk and
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` (ships empty; this phase populates it).
- `tests/test_demo1a_profile_boundaries.py` — `_consumes_a_profile`, `_all_module_names`, the
  write-and-spawn sweep, the routing sweep. Three of this phase's guard items live here.

</code_context>

<specifics>
## Specific Ideas

- The credential sweep (ROADMAP criterion 5) must cover every new fixture directory, and recorded
  fixtures must contain no credential or token material. **Check `.gitignore` before any governed
  full-suite run:** a non-ignored in-repo `--basetemp` makes the sweep fail on the run's own temp
  directory, which took 19-09 to UNMET, and removing strays afterwards cannot fix it. Never pass
  `--basetemp`.
- If this phase needs an untracked-but-not-ignored fixture path, it must not live under `generated/`:
  `ignored` outranks `not tracked`, so every `generated/` path classifies UNRESOLVED.

</specifics>

<deferred>
## Deferred Ideas

- **IN-02, IN-03, IN-05, IN-07** from `23-REVIEW.md` remain open as information under Phase 23's
  override 40 (an orchestrator decision, not a developer ruling). Not Phase 24 work unless a Phase 24
  change touches the same code.
- **The Phase 23 governance sweep's declared sets are stale** — it declares 8 plans and 14 records
  while 34 documents are globbed (12 undeclared, including `23-08-SUMMARY.md`, 23-09..23-13 and their
  SUMMARYs, `23-REVIEW.md`, `23-SECURITY.md`, `23-VALIDATION.md`, `23-VERIFICATION.md`). Both real
  gates run over the live glob, so all are swept; only the reach checks are stale. Belongs to a
  Phase 23 housekeeping pass or the milestone close, not to Phase 24.
- **The ROADMAP criterion-2 rewording** recorded in `23-13-SUMMARY.md` is an orchestrator edit to
  `.planning/ROADMAP.md`, not a Phase 24 plan task.

</deferred>

## Rulings given at the Phase 24 close, 2026-09-21

Both taken through the orchestrator's own AskUserQuestion call in the main session, never relayed
through a subagent, and recorded verbatim. Both were put to the developer as the two items blocking
`24-VERIFICATION.md` from reading `passed` rather than `human_needed`.

### D24-09. A partial acquisition gap stays a disclosure

**Developer-ruled 2026-09-21.** Selection verbatim: **"Keep as disclosure (Recommended)"**.

The question put: should a PARTIAL acquisition gap -- some declared paths absent at the contracted
commit, but at least one record acquired -- be a governed stop rather than the disclosure it is
today?

**What this settles.** Current behaviour is correct and stands: a partial gap resolves `ACQUIRED`
with `missing_paths` surfaced on every path, refused or acquired. The WHOLE-gap case continues to
stop under `EVIDENCE_NOTHING_ACQUIRED`, which plan 24-07's gap closure added. No new chain position
is written for the partial case.

This closes the item `24-REVIEW.md` recorded as "A ruling NOT given" beside CR-01. That section's
statement that the ruling had not been given was accurate when written; it is now given, and is
recorded here rather than by editing that section's history.

### D24-10. The contracted-SHA binding becomes a governed stop

**Developer-ruled 2026-09-21.** Selection verbatim: **"Governed stop (Recommended)"**.

The question put: deferred item 9 -- "at the contracted SHA" is proven at the seam and carried
nowhere past the composition boundary. What is its disposition: governed stop, disclosure (carrying
the commit in the result and in `evidence_record`), or accepted caller obligation?

**What this settles.** A refusal code is added to `demo1a_evidence_acquisition`'s chain, firing when
the repository seam's commit does not equal the contract's `commit_sha`, with a driver and a firing
leg in the shapes `_ACQUISITION_CODE_DRIVERS` and `_assert_check_is_load_bearing` already establish.
The declared code tuple stays derived from the enforced order by comprehension (IN-01).

**What this ruling does NOT authorize.** The disclosure option was explicitly not selected, so
`$defs.evidence_record` and the rest of the FROZEN Phase 21 package schema are NOT amended. Any
later plan wanting to carry the commit in the record needs its own developer ruling, because that is
a contract change. The accepted-caller-obligation option was likewise not selected: the obligation is
enforced by a check, not by a docstring.

**Why it was put to the developer rather than decided.** Three dispositions were live, one of them
touching a frozen contract; `CLAUDE.md` section Human checkpoints reserves that choice to the
developer, and an agent may not rule it.

---

*Phase: 24-Target Resolution & Fixture Acquisition*
*Context gathered: 2026-09-20*
