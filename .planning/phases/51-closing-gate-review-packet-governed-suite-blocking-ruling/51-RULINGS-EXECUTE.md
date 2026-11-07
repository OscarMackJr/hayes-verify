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

## R51-07, header "Q11 slices"

**The stop.** The 51-02 executor committed Tasks 1 and 2 (2d36c0f01d, a83ffb5c62) and stopped under
template rule 14 at Task 3's first in-memory measurement. Task 3 fixes each Q11 slice of
`44-RULINGS-REVIEW.md` from its `**Question:**` line through its selection line. Measured that way,
R44-102 gives 1865-1883 and R44-104 gives 1925-1946, where 1863-1883 and 1923-1946 are registered;
R44-98 1779-1788, R44-101 1835-1846 and R44-118 2213-2216 match.

**Orchestrator reproduction at a83ffb5c62.** Lines 1863 and 1923 are the section headings
`## R44-102, header "Frame sweep"` and `## R44-104, header "QR44 Info"`, each followed by a blank
line; 1865 and 1925 are the `**Question:**` lines. `51-Q11-SWEEP-PROBE.py.txt` registers the
heading-start ranges for those two.

**Question as asked:** 51-02 stopped under rule 14 at Task 3, after committing Tasks 1-2 (2d36c0f01d, a83ffb5c62; 17 passed in the plan's verify run). The plan sets each Q11 quote slice of 44-RULINGS-REVIEW.md to run from its **Question:** line. For R44-98, R44-101 and R44-118 the registered ranges match that. For R44-102 and R44-104 they do not: the registered ranges start 2 lines earlier, at the section heading and a blank line (1863 and 1923, versus 1865 and 1925 from the Question line). I confirmed this by reading the file. The sweep results are the same either way. Which ranges stand for R44-102 and R44-104?

**Options offered, in order:**

- `Question line onward (Recommended)` -- "Use the plan's anchor rule for all five slices: R44-102 1865-1883, R44-104 1925-1946. The two registered starts are a planning inconsistency. I record this as R51-07 and resume the executor for Task 3 on these ranges."
- `Heading onward, as registered` -- "Keep 1863-1883 and 1923-1946 as registered. The anchor rule then differs by slice: the heading for these two, the Question line for the other three."
- `Hold for me` -- "Nothing more runs. Tasks 1-2 stay committed as they are."

**Option selected (verbatim):** "Question line onward (Recommended)"

**Free-text notes (verbatim):** none

## R51-08, header "51-02 devs"

Asked in the same `AskUserQuestion` call as R51-07.

**Question as asked:** 51-02 also reported deviations in its new files. (1) The suite_shards and suite_estimates rows are inserted in sorted position, not appended, because the partition test and the estimate loader reject unsorted order; 0 lines are removed. (2) Q11 COVERS entries and the quote-span helpers moved from Task 3 into Task 2, so Task 2's own coverage test passes and Task 3 changes no Task 2 assertion. (3) Extra planted checks, and the digest covers more tables. (4) Inventory readings the executor made that are not rulings: R50-18 counted as one id for its three spellings; G_P50 is R50-01..30 minus 17, 18, 25 and 27 (26 ids); R47-01/02 are not in the inventory; W1..W4 are bare ids. The gate questions list every id, so you will see each one at 51-11. How should these stand?

**Options offered, in order:**

- `Accept as built (Recommended)` -- "Keep all of them. The inventory readings stay open to correction at the 51-11 gate, where each question lists its ids. I record this as R51-08."
- `Accept 1-3, ask me on 4` -- "Keep the structural deviations. Before Task 3 I bring each inventory reading back to you as its own question."
- `Hold for me` -- "Nothing more runs until you have looked at the commits."

**Option selected (verbatim):** "Accept as built (Recommended)"

**Free-text notes (verbatim):** none
