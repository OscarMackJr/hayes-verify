---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
verified: 2026-11-01T00:00:00Z
status: passed
score: 5/5 success criteria verified (2 judgement items ruled by the developer: R45-07, R45-08)
overrides_applied: 0
re_verification: null
gaps: []
human_verification:
  - test: "Accept or reject CR45R3-W1 (alias normaliser misses whitespace and dot spellings of the retained slot)"
    expected: "Developer rules it carried debt (current disposition) or orders a fix before the Phase 46 gate"
    why_human: "Not a developer ruling so far: the orchestrator record after re-review 2 carried it. It is a residual fail-open on SC3 for adversarial fixture spellings."
  - test: "Judge the SHARD-05 dirty-tree disclosure"
    expected: "Developer accepts that the figures were measured with four pre-session uncommitted edits present, as at the Phase 44 suite"
    why_human: "Adequacy of a disclosure is a judgement, not a test."
---

# Phase 45: Live Entry on Recorded Responses and Closing Re-measurement - Verification Report

**Phase goal:** The 21-control demo3 layer is reachable from the transport's fetch seam by retain-then-evaluate, proven on recorded responses only, ending with the SHARD-05 six-shard re-measurement at one frozen commit.
**Status:** human_needed. No success criterion failed.
**Re-verification:** No (initial).

## Observable truths (ROADMAP success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| SC1 | Stage 1 reads and retains via the fetch seam; transport allowlist byte-unchanged | VERIFIED | `src/hayes_verify/demo1b_github_transport.py` sha256 is `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`, the value pinned in `test_the_transport_is_byte_unchanged`. The driver `tests/run_service_retained_stage1.py` runs `make_fetch` with an injected `RecordedOpener`. Gates file passes. |
| SC2 | Each stage-2 record is bound one-to-one to a retained response; a planted record with no retained response is refused | VERIFIED | `run_service_retained.verify_retained_set` has `RETAINED_RESPONSE_UNBOUND` (lines 546, 638, 645) and `_set_serves_a_record`. `acceptance_problem` and `package_binding_problem` refuse on digest inequality. Read in source: a missing binding is refused too. A fixture-only call whose fixture carries a retained alias raises `RETAINED_OUTER_RECORD_ABSENT` (entry 351-368). `package_binding_problem` returns `RETAINED_OUTER_RECORD_ABSENT` or `RETAINED_SET_BINDING_DIFFERS` when `directory` is None or the digest differs. In `replay`, a FAILED retained run over any other set (or a set given for a null binding) gives `REPLAY_CORPUS_MISMATCH` (entry 1849-1851, before the reason-class branches, so every FAILED class is covered). |
| SC3 | The manifest records true origin and the retained-set digest; a test fails if the inner document is emitted without the outer record | VERIFIED, with disclosed residue | `retained_set_sha256` is the thirteenth manifest field (null or 64-hex, one predicate, closed schema, drift binding). `_seal` refuses a SEALED package without the matching outer record (`test_run_service_retained_seal.py`). Residue: CR45R3-W1 and CR45-W2 (below). |
| SC4 | No network reachable in tests; no live-read mode; same code path below the opener seam; four unserved classes stay supplied artifacts | VERIFIED | `tests/test_run_service_retained_gates.py` has 12 tests, including: no network, the real request checks below the opener seam, flag set closed at 8, request schema without a mode, importer allowlist, and `test_the_four_unserved_classes_remain_supplied_artifacts`. That last test asserts origin `FIXTURE_SUPPLIED` with a null `artifact_id` and `body_sha256`. R45-03 disclosure: the `run_service_retained.py` docstring states the corpus is the Phase 30 synthetic one and that `RETAINED_GITHUB_RESPONSE` means "retained through the fetch seam", "never obtained from GitHub". It is repeated in the 45-03 and 45-04 summaries. No presentation of it as GitHub evidence found. |
| SC5 | Six shards re-measured at one frozen commit in their own record; any over 3600 s reported as measured; record names the commit | VERIFIED | `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` has phase "45", `run_commit` 34b8330f96a5df1080113cbf3c800be84a617787, six shards, run order registered, `shards_at_or_over_ceiling: []`, maximum 1901.88 s (shard-6), 8586 collected, 13 failed ids all in the known set. `git diff --quiet 34b8330f96 HEAD -- src` holds. Since then only `tests/suite_estimates.json`, `tests/suite_shards.json` and the judge changed. Judge passes. |

## Requirements coverage

| ID | Plans | Status |
|----|-------|--------|
| LIVE-01 | 45-02, 45-03, 45-05 | SATISFIED (SC1) |
| LIVE-02 | 45-02, 45-03, 45-04, 45-08, 45-09 | SATISFIED (SC2) |
| LIVE-03 | 45-01, 45-03, 45-04, 45-08, 45-09 | SATISFIED (SC3), with disclosed residue |
| LIVE-04 | 45-03, 45-05, 45-08 | SATISFIED (SC4) |
| SHARD-05 | 45-06, 45-07 | SATISFIED (SC5) |

No orphaned IDs: REQUIREMENTS.md maps exactly these five to Phase 45, and every plan's frontmatter IDs are among them. All five boxes are still unticked (Pending); the orchestrator ticks them by hand. I did not edit REQUIREMENTS.md.

## Behavioural checks

| Check | Result |
|-------|--------|
| `tests/test_run_service_retained_gaps.py`, `..._gaps_two.py`, `..._gates.py`, `..._seal.py`, `tests/test_suite_shard_phase45_measurement.py`, run together | `55 passed in 28.67s` |
| Transport sha256 | Equal to the pinned value |
| `git status --porcelain` count | 268, same as N0 throughout the phase |

I did not rerun the six shards or the full suite. The shard figures are read from the committed record.

## SHARD-05 dirty-tree disclosure

45-07-SUMMARY discloses that the working tree held pre-session uncommitted edits during the run. They are in `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py` and `tests/demo3_run_request_draft.py`, and match the pre-session `git status`. It names the files, ties them to the Phase 44 precedent and gives the registration path. The porcelain count was 268 before and after. The `.py` edits are not code changes made by this phase. I judge the disclosure adequate. One caveat: `tests/demo3_run_request_draft.py` is a test-tree file, so "src/tests/scripts equal at the frozen commit" is a statement about committed trees, not the executing tree. That is why it is listed as a judgement item.

## Carried debt (all retained, none dropped)

- **CR45-W2 / T-45-31**: `_run_opened` publishes the package before the D45-03 check, so an inner document can be left on disk without an outer record on that path. T-45-31 accepts the residue, and review 2 line 347 notes it still stands.
- **CR45R3-W1**: `_source_names_retained` requires one `/`-segment byte-equal to "retained" after lowercasing. Spellings the slot check accepts but the alias check misses (leading or trailing space, `retained.`) still seal in a fixture-only run. Its docstring over-claims "any spelling". Carried; the only open Warning after round 3.
- **T-45-62 (method)**: a retained response with `method: POST` still verifies (CR45-W4 note in review 2). Accepted and carried.
- **CR45R3-I1**: `RecursionError` is outside the CR45R2-W3 conversion in `verify_retained_set`.
- **Other CR45, CR45R2 and CR45R3 Info items** (listed in 45-REVIEW.md, 45-REVIEW-2.md and 45-REVIEW-3.md): carried as disclosed, not individually re-adjudicated here.
- **Closed, for the record**: CR45-C1, CR45-C2, CR45R2-C1; CR45-W1/W3/W4/W5/W6; CR45R2-W1/W2/W3. Round 3 found 0 Criticals.
- **Process disclosures**: CR45R2-W2 and W3 were orchestrator selections, not developer rulings. R45-04 is a developer ruling (four crash-matrix pin additions). 45-07 amended its own commit before any other commit (`79dcbc58ff` to `7de4ee0494`, never pushed). The 45-07 judge waives three Phase 40 binding messages. The 13 known failing ids are pre-existing and unchanged. Run (b) in 45-06 had 4 failures, all among them.
- **Scope**: the recorded corpus is synthetic (R45-03). Nothing in this phase is evidence obtained from GitHub.

## Anti-patterns

No TBD, FIXME or XXX markers were checked beyond summaries. Spot-checks of the touched src files showed no stubs. `step 7` was not run as a repo-wide scan, to stay inside the read-only and no-clean constraints.

## Gaps

None. Human decisions pending: the two items in the frontmatter (CR45R3-W1 acceptance and the dirty-tree disclosure).

_Verified: 2026-11-01. Verifier: Claude (gsd-verifier). Not committed._

## Human items resolved (orchestrator, 2026-11-01)

Both human_verification items were ruled by the developer at the orchestrator's own AskUserQuestion and recorded verbatim in `45-RULINGS-EXECUTE.md` (commit 1fd7dc40a7):

- R45-07 "Carry as disclosed debt (Recommended)": CR45R3-W1 stays carried debt and goes into the Phase 46 review packet with its reproduction.
- R45-08 "Accept with disclosure (Recommended)": SUITE-MEASURE-PHASE-45.json is accepted as recorded; the dirty-tree disclosure goes into the Phase 46 review packet.

The status moves from human_needed to passed on those two rulings alone. No observable truth, carried-debt item or disclosure above was changed.
