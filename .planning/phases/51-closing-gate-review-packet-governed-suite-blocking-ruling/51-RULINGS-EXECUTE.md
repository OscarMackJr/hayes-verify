# Phase 51 -- developer rulings during execution

Rulings are numbered from R51-06, after the planning rulings R51-01..05 in `51-RULINGS-PLAN.md`.
Each question was asked with one `AskUserQuestion` call in the main session. No subagent sat between
any question and its answer. The option marked "(Recommended)" was the orchestrator's
recommendation, and selecting it is the developer's ruling.

## R51-06, header "51-01 leg"

**The deviation.** The 51-01 executor finished both tasks in one commit, 3e187430b5. It reported one
departure from the plan, in a new test only. The plan's key-pin leg says that widening
`STORE_LITERAL_KEYS` by `"os"` makes `selfkey_in_binder_os_key` give `[]`. Measured in memory, it
does not: that plant's `namespace["os"]` is not called, so rule R3 refuses it whatever the key set
holds (research 1.6). The executor added one constant, `NAMESPACE_KEY_PIN_PLANT`, the called form
`namespace["os"]()` inside `_first_refusal`, and ran the leg on it.

**Orchestrator reproduction at 3e187430b5.** `git show --name-status --format= HEAD` lists the
ledger (A) and `tests/test_run_service_store_gates.py` (M) only; the diff from 2fba8776f0 has 0
removed lines; porcelain 269 (N0 268 plus the uncommitted SUMMARY); `CLAUDE.md` sha256 `0555b210...`.
The diff shows the leg asserting the plant non-empty when armed and `[]` with
`STORE_LITERAL_KEYS | {"os"}`.

**Question as asked:** 51-01 is committed at 3e187430b5. All tests pass (113 in the file), the allowlist refuses all 33 family plants, and the store matches its ten-row pin. One leg of a new test departs from the plan. The plan says that widening STORE_LITERAL_KEYS by "os" makes the self-key plant `selfkey_in_binder_os_key` give []. Measured, it does not: that plant's `namespace["os"]` is never called, so rule R3 refuses it whatever the key set is (research 1.6 noted this). The executor added one new constant, NAMESPACE_KEY_PIN_PLANT (`return namespace["os"]()` inside `_first_refusal`). The leg now runs on it: 1 problem when armed, [] with the wider key set. No existing assertion, constant or test name changed, and family 6 is byte-identical. Under start ruling Q8, a change beyond the plan is your call. How should it stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep NAMESPACE_KEY_PIN_PLANT as committed. I record the ruling as R51-06 in 51-RULINGS-EXECUTE.md, commit the SUMMARY, track 51-01 by hand, and dispatch 51-02."
- `Accept, recheck at review` -- "Keep it for now and continue to 51-02, but name it as a carried item for the Phase 51 code review and the gate packet."
- `Reject, rework the leg` -- "Stop before 51-02. I prepare an additive fix for your review (for example, dropping the key-pin leg or re-specifying it), and nothing more is dispatched until you rule."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none
