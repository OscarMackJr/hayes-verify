# Phase 19 -- Developer rulings at the DEMO-0 review gate (2026-09-15)

## What this record is

On 2026-09-15 the orchestrator presented the DEMO-0 reconciliation review packet (agenda from
`generated/demo/demo_0_summary.json#/next_gate_record`, plus the Phase 19 close findings) and asked
the developer four questions. This file records the developer's answers verbatim.

**Relay path.** The developer answered the orchestrating session's own `AskUserQuestion` tool
directly. No subagent sat between the question and the answer.

**Form.** Four labelled option selections, not typed free-text prose. The option marked
"(Recommended)" in each question was the orchestrator's own recommendation, presented as such in
the packet ("Agent-prepared; every recommendation is labelled as mine; none is a ruling"). A
selection of that option is the developer's ruling, not the agent's.

**What this record does not contain.** No outcome of `HUMAN_DEMO_0_RECONCILIATION_REVIEW`. The
developer deferred that review; it remains reached and not performed, and
`generated/demo/demo_0_summary.json#/next_gate_record/gate_state` stays `REACHED_NOT_PERFORMED`.

State when asked: Phase 19 executed 9 of 9; `19-VERIFICATION.md` gaps_found 3 of 5 (62afe41bf5);
`19-SECURITY.md` blocked, threats_open 2 (484958f825); STATE recorded at e2e74f6e0f.

---

## Question 1 -- the DEMO-0 review gate

Header "DEMO-0 gate":

> HUMAN_DEMO_0_RECONCILIATION_REVIEW: what is your ruling on the DEMO-0 reconciliation as recorded
> (BLOCKED on LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED, 0 demo-eligible controls)?

Offered options, in order:
1. `Defer until gaps close (Recommended)` -- Agent recommendation: don't rule yet. Close CR-01/CR-02, settle TEST-03, re-verify, then review a record whose fail-closed guarantee holds. The gate stays reached, not performed.
2. `Accept the BLOCKED record now` -- Accept the reconciliation as an honest current-capability record today. Gaps get tracked separately. Nothing beyond DEMO-0 becomes authorized (spec §18).
3. `Not accepted` -- Record the reconciliation as not accepted, with your reasons under Other or in notes.

Selected, verbatim: **`Defer until gaps close (Recommended)`**

## Question 2 -- CR-01 and CR-02 (T-19-35, T-19-38, T-19-39)

Header "CR-01/CR-02":

> The two blocking security threats (T-19-38, T-19-39 = CR-02) and CR-01 (T-19-35): how should they
> be resolved?

Offered options, in order:
1. `Authorize gap-closure fix (Recommended)` -- Agent recommendation: a gap-closure plan fixes CR-02 (None is treated as empty; files must be a list) and CR-01 (reject backslashes; confine the resolved path), each with a RED-first test. Then the DEMO-0 gate is re-run.
2. `Accept the risks as-is` -- A developer-authored accept, with your rationale under Other or in notes. It closes the security block without code changes.
3. `Leave blocked for now` -- No fix and no acceptance yet; Phase 19 stays security-blocked.

Selected, verbatim: **`Authorize gap-closure fix (Recommended)`**

## Question 3 -- TEST-03 and the full-suite run (D19-38)

Header "TEST-03 run":

> TEST-03 / SC5: D19-38 allowed one full-suite run, and it went red because its own mandated
> --basetemp (.pytest-temp-19-full) is not gitignored. How should TEST-03 be handled?

Offered options, in order:
1. `One new governed run (Recommended)` -- Agent recommendation: amend D19-38 to allow one more qualifying run, inside the gap closure, using pyproject's gitignored default basetemp, with the same pre-registration and D19-36 reconciliation.
2. `Carry TEST-03 as unmet debt` -- Keep the recorded UNMET verdict and take no new run. Phase 19 can't pass SC5 until this is revisited.
3. `Widen the sweep allowlist` -- Add the basetemp paths to _PINNED_UNREADABLE_PATHS so the existing kind of run passes. Governance-visible, and it changes a security test's scope.

Selected, verbatim: **`One new governed run (Recommended)`**

## Question 4 -- adequacy of the v2.1 node-ID survival result

Header "Node-ID diff":

> Adequacy: the v2.1 node-ID survival check found 1 raw difference,
> tests/test_aa4_evidence_contract.py:551, whose parameter ID embeds its own on-disk path. The
> function and all three cases survive. Does that satisfy "an empty result"?

Offered options, in order:
1. `Pass: it survives (Recommended)` -- Agent recommendation: the difference is a path artifact, not a lost test. The WINDOWS.md entry is waived with this ruling as its reason.
2. `Fail: fix the test ID` -- Treat it as unmet. The gap closure gives that parametrize case a path-independent ID and re-runs the survival check.
3. `Defer` -- No adequacy ruling yet; WINDOWS.md entry 1 stays open.

Selected, verbatim: **`Pass: it survives (Recommended)`**

---

## What the selections say, and nothing more

- `HUMAN_DEMO_0_RECONCILIATION_REVIEW` is deferred until the gaps close. It is not performed, and no
  outcome of it is recorded anywhere.
- A gap-closure plan is authorized to fix CR-02 and CR-01, each with a RED-first test, followed by a
  re-run of the DEMO-0 gate.
- D19-38 is amended by the developer to allow one more qualifying full-suite run, inside the gap
  closure, using the gitignored default basetemp, with the same pre-registration and D19-36
  reconciliation. The original run's `D19_36_VERDICT: UNMET` stays on the record.
- The raw node-ID difference of 1 is ruled adequate ("it survives"); `.planning/WINDOWS.md` entry 1
  is waived with this ruling as its reason.

The gap-closure plan's own threat model and checkpoints remain subject to CLAUDE.md. These
selections authorize its scope; they approve no plan that does not yet exist.
