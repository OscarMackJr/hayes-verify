# Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run - Context

**Gathered:** 2026-09-30
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 31 prepares, gates and records the ONE authorized DEMO-1B run (ONERUN-01..04). It has four parts:

- a network-free preflight that runs the full pipeline over recorded responses for the ruled target
  tuple without consuming the authorization;
- a dated consumption record written the instant live acquisition starts, with refusals of a second start
  and of any start after v4.1 closes;
- a no-argument run entry module that the developer starts with `!`;
- a blocking go/no-go packet and checkpoint that only the developer rules.

After a "go", the developer runs the prepared command. The phase then verifies that the consumption record
and exactly one sealed package exist under `evidence/demo1a_runs/`, gitignored, never committed and never
promoted.

Out of scope for this phase:
- DEMO-1 acceptance and live-package replay certification (Phase 32);
- any per-control evidence design (Q6);
- any acquisition for the four seamless classes (Q2);
- any edit to the approved demo1b schemas or contract fixtures (frozen at 9674daa5e1);
- anything demo1a (DEMO-1A stays certified);
- a second run, and any push, merge, dispatch, promotion, binding activation or target mutation
  (CLAUDE.md § Scope amendment).

**No agent performs any live network action, holds the credential, or starts the run, at any time.**

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's own selection, made through the orchestrator's own
AskUserQuestion in the main session on 2026-09-30. The verbatim record is in 31-DISCUSSION-LOG.md.

### Consumption record (ONERUN-03)
- **D31-01 The consumption record is a committed .planning file** ("Committed .planning file
  (Recommended)"). For example `.planning/v4.1-DEMO1B-CONSUMPTION.json`, written by the run the instant live
  acquisition starts. It is durable and auditable once committed. A second start is refused because the
  file exists, whether or not it has been committed yet. The run writes it; the orchestrator commits it
  afterwards, by hand. It records at least: the authorization identity (the Scope amendment and the 27 gate
  record), the ruled target tuple, the UTC start instant, and the command's run directory. The refusal of a
  second start is proven by a named test (Success Criterion 3).
- **D31-02 "v4.1 closed" is a pinned expiry marker** ("Pinned expiry marker (Recommended)"). The code refuses
  a start when a committed closed-milestone marker exists (for example the v4.1 milestone-audit file, or a
  closing record the v4.1 close writes). The research names the exact path; the planner pins it. A named test
  plants the marker and asserts the refusal. No clock and no network are involved.
- **Not decided here, by the roadmap's own open fork:** what counts as "started" for consumption (e.g. whether
  an authenticated, metadata-only call counts). It is put to the developer at the go/no-go checkpoint, never
  inferred. The code must be able to write the record at whichever point is ruled, or the plan must present
  the choice so that the ruling selects among already-built points without a new code change after the gate.
  The researcher and planner decide how.

### Run command and outputs (ONERUN-04)
- **D31-03 A new demo1b entry module with no arguments** ("New demo1b entry module (Recommended)").
  `./.venv/Scripts/python.exe -m hayes_verify.demo1b_run` (the planner may finalise the name).
  - **Pinned in code:** the target, SHA, repository id, profile and run directory.
  - **Credential:** read only here, from the one env var the transport names
    (`demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME`, D30-02).
  - **Output:** it prints the exit code, the package path and sha256, and the consumption record path.
  - **Governance:** the new module is pre-registered for SEC-23-01 under the D30-06 pattern (an exact count
    and pinned name set in `tests/test_demo1a_profile_boundaries.py`), plus any routing exemption or import
    row it needs, each earned by a test (the D30-11 pattern). It is the one place `os.environ` may be read for
    the token; the transport and orchestrator stay environment-free (P30-H13).
  - **No flags:** no dry-run or preflight mode (D31-05).
- **D31-04 The real repository id is a pinned constant with a test** ("Pinned constant + test
  (Recommended)"). `1147623580` is a module constant in the run entry module. A test pins it to the value
  recorded verbatim in `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`. The preflight builds its
  `LiveTargetRegistration` from that constant, and its recorded responses are rebuilt around `1147623580`, so
  the preflight checks exactly what the live run checks. Phase 30's tests and fixtures keep `999999999`.

### Preflight (ONERUN-01)
- **D31-05 The preflight is a named test, run by the orchestrator** ("Named test, run by me (Recommended)").
  A pytest test drives the real entry path over the recorded responses (rebuilt around 1147623580) with
  `-p tests.aa4_suite_netblock` on. It asserts that no consumption record is written, and that the result is
  exit 0 with 21 UNSUPPORTED, matching the Phase 28 pre-registered prediction. The orchestrator runs it and
  quotes the output in the go/no-go packet. The run command has no dry-run flag, so the only thing it ever
  does is the real run.

### How far unattended
- **D31-06 Unattended to the gate** ("Unattended to the gate (Recommended)"). As D30-08, these run without
  stopping: research, planning, execution, review/fix rounds, the preflight, and writing the go/no-go packet.
  - **Stops:** the blocking go/no-go checkpoint (ONERUN-02), plus any developer-ruling trigger: a forced
    assertion change, an off-limits file, an unlisted SEC-23-01 trip, a review loop that keeps producing new
    Criticals inside earlier fixes, or an open threat row the orchestrator cannot close.
  - **After a "go":** the developer runs the command. The consumption record and the package are then
    verified, and the phase closes.

### The go/no-go packet (ONERUN-02; roadmap SC2)
Fixed by requirement, not discussed. The packet presents:
- the pre-registered prediction (28-02, sha256 33228caa...);
- the preflight result (D31-05);
- the exact `!` command (D31-03);
- every token permission (D30-02: a fine-grained PAT scoped to oscarmackjr-twg/RiskMVP only, read-only
  Contents and Metadata, short expiry);
- what the run can and cannot conclude.

It ends at a `checkpoint:human-verify gate="blocking"`, which is never auto-approved and never answered by
agent-authored text. The developer's ruling is recorded verbatim, including what counts as "started".

The packet also names, without ruling on it, that the developer's own `gh api` lookup of the repository id
(.planning/v4.1-RISKMVP-REPOSITORY-ID.md) was recorded as not ruled against the Scope amendment. The developer
may rule on it there.

### Claude's Discretion
- Exact module, constant and file names; the run-directory naming scheme under `evidence/demo1a_runs/`; the
  consumption record's JSON shape beyond D31-01's minimum; which file serves as the v4.1 close marker
  (D31-02).
- How the "started" options are pre-built, so that the ruling needs no post-gate code change.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Authority and scope
- `CLAUDE.md` § Scope, § Scope amendment — v4.1 DEMO-1B one-run acceptance (the single run, its bounds and
  who starts it), § Threat models, § Human checkpoints, § Environment invariants.
- `.planning/v4.1-MILESTONE-START-RULINGS.md`: Q1-Q11 (Q3 expiry = close of v4.1; Q4 the developer starts
  it; Q8 safeguards).
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` and
  `27-REVIEW-PACKET.md` § SCOPE, § AUTHZ: the ruled target tuple and authorization.
- `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`: the developer-supplied repository id 1147623580, verbatim.

### Requirements and roadmap
- `.planning/REQUIREMENTS.md` ONERUN-01..04.
- `.planning/ROADMAP.md` § Phase 31: goal, 4 success criteria, and the "started" open fork.

### Prior phases
- `.planning/phases/28-*/28-02-*`: the pre-registered prediction (sha256 33228caa...; 21 UNSUPPORTED,
  NO_CONTROL_RESOLVED).
- `.planning/phases/30-live-transport-proven-offline/30-CONTEXT.md`: D30-01..11 (client, credential env
  var, endpoints, SEC-23-01 pre-registration, the network-import gate, routing exemptions).
- `.planning/phases/30-live-transport-proven-offline/deferred-items.md`: every Phase 30 developer ruling
  (the finish-clock precedence, the package records both codes, DI-30-SEC-01/02).
- `.planning/phases/30-live-transport-proven-offline/30-SECURITY.md`: 80 threat rows and T-30-03's accepted
  limits.
- `.planning/phases/30-live-transport-proven-offline/30-VERIFICATION.md`: the carried disclosures,
  including the unruled exit-10 malformed-finish-instant exception.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo1b_evidence_acquisition.py::run_live_assessment`: the end-to-end run. It takes an
  injected fetch, clock, registry, profile, target contract, run root and EMS root, and accepts no token or
  environment argument.
- `src/hayes_verify/demo1b_github_transport.py`: `github_get`, `CREDENTIAL_ENV_VAR_NAME`, GET-only admission
  (`_require_admitted`), the no-redirect/no-proxy opener.
- `src/hayes_verify/demo1b_live_target_resolution.py::LiveTargetRegistration`: `repository_id` is the
  check-3 fingerprint.
- `src/hayes_verify/demo1b_retained_response_writer.py`, `demo1b_replay_provider.py`: retention and replay.
- `tests/demo1b_recorded_github.py`, `tests/fixtures/demo1b/transport/recorded_responses.json`: the recorded
  corpus (id 999999999). A preflight corpus around 1147623580 is new.
- `tests/aa4_suite_netblock.py`: the socket block that every preflight run uses.

### Established Patterns
- **SEC-23-01 pre-registration per new module** (D30-06), routing exemptions earned by a test (D30-11), and
  the demo1b network-import gate (D30-07).
- **Developer rulings** are recorded verbatim and committed alone. Tracking is written by hand; the guard
  hook denies the state./roadmap./requirements. helpers.
- **Blocking gates** use the Phase 21/27/29 pattern: an unruled record, a packet, the orchestrator's own
  AskUserQuestion, and a ruling commit made alone.

### Integration Points
- The new entry module wires the real `github_get`, the credential env read, the real clock, the pinned
  registry/profile/target contract, and the consumption record into `run_live_assessment`.
- `evidence/` is gitignored (`.gitignore:12`).

</code_context>

<specifics>
## Specific Ideas

- The preflight must check exactly what the live run checks, including the real repository id (D31-04).
- The run command must have one behaviour only: the real run (D31-03, D31-05).

</specifics>

<deferred>
## Deferred Ideas

None -- discussion stayed within phase scope.

</deferred>

---

*Phase: 31-one-run-go-no-go-checkpoint-the-authorized-run*
*Context gathered: 2026-09-30*
