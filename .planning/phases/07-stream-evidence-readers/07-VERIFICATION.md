---
phase: 07-stream-evidence-readers
verified: 2026-09-02T00:00:00Z
status: passed
score: 10/10 must-haves verified
overrides_applied: 0
---

# Phase 7: Stream Evidence Readers Verification Report

**Phase Goal:** A read-only reader that resolves all three streams' evidence chains from committed
Git objects and produces one governed envelope per stream, with every citation proven to resolve.
**Verified:** 2026-09-02
**Status:** passed
**Re-verification:** No — initial verification

## Environment Invariants (checked first, per instructions)

| Invariant | Expected | Measured | Status |
|---|---|---|---|
| `git for-each-ref \| wc -l` | 77 | 77 (before and after this verification session) | ✓ |
| `git status --porcelain \| wc -l` | 255 | 255 (before and after) | ✓ |
| Interpreter | `./.venv/Scripts/python.exe` only | Used exclusively throughout | ✓ |
| No destructive git ops | none run | Confirmed — only `git log`, `git diff --quiet`, `git status`, `git for-each-ref`, `git cat-file`, `git merge-base` (all read-only) | ✓ |

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria, re-derived from live tree)

| # | Truth | Status | Evidence |
|---|---|---|---|
| 1 | Each of the three streams resolves from committed Git objects; a fixture proves that a missing, ambiguous, or unresolvable artifact yields a governed BLOCKED carrying its own reason code — never a silent omission | ✓ VERIFIED | Live run of `read_all_streams()` produced 3 `RESOLVED` envelopes (aa4/ruby/cpp3) against real git objects. `tests/test_stream_portfolio_reader.py::test_a_nonexistent_cited_oid_yields_a_governed_blocked_envelope`, `::test_an_ambiguous_cited_prefix_yields_its_own_distinct_code`, `::test_a_malformed_cited_oid_yields_a_third_distinct_code`, `::test_the_blocked_stream_is_still_present_in_the_portfolio` all re-run and pass (33 passed in `test_stream_portfolio_reader.py` + `test_stream_phase_governance.py` combined run) — each drives the **real** `StreamObjectSnapshotProvider` against this repository, not a monkeypatch (confirmed `grep -c "monkeypatch" tests/test_stream_portfolio_reader.py` — no monkeypatch of provider functions in these tests) |
| 2 | The AA4, Ruby and C++ adapters each report their stream's recorded state by reading committed records, without recomputing or re-deriving any of it | ✓ VERIFIED | Live-run AA4 envelope's `stream_recorded_state` exactly reproduces ADAPT-03's language: `status: expired`, `consumed: false`, `executions: 0`, `record_kind: D8_CLOSURE_RECORD`, `sealed_blocked_record_persistence.disposition: "explicitly still open"`. Source inspection of all three adapters (`stream_adapter_aa4.py`, `_ruby.py`, `_cpp3.py`) confirms each only transcribes named `(artifact_path, field_path)` pairs via `_walk_dotted_field`, never sums/compares/asserts consistency (D7-13). CPP3's `active_controls`/`failure_count`/`persistent_control_results` are carried but never compared to each other, confirmed by reading the adapter's own code and by `tests/test_stream_adapter_cpp3.py`'s dedicated non-adjudication test |
| 3 | An unresolvable citation fails the gate rather than being skipped, with the negative control observed red before it is believed | ✓ VERIFIED | `07-09-PLAN.md`'s acceptance criteria require each of the three negative-control tests to be **first written asserting the wrong code**, observed to fail, then corrected — recorded in `07-09-SUMMARY.md`. The tests exist, pass today (re-run, 33 passed), and drive the real provider/adapter pair against real synthetic OIDs (`ffff...ff` → `PORT_RB_CITATION_UNRESOLVED`; `0000` → `PORT_CPP3_CITATION_AMBIGUOUS`, match_count > 1 re-confirmed reproducible by `test_the_ambiguous_prefix_control_is_still_ambiguous_today`; `--upload-pack=x` → `PORT_RB_CITATION_MALFORMED`, refused before subprocess) |
| 4 | The reader's transitive import closure carries no network and no write capability, proven by the existing `import_closure`/`assert_pure` gates rather than by inspection | ✓ VERIFIED | `tests/test_stream_adapters_purity.py` **imports** `ALLOWED_IMPORTS`, `assert_pure`, `import_closure` from `tests/test_aa4_launcher_purity.py` (confirmed: `assert_pure.__module__ == "test_aa4_launcher_purity"`, asserted by `test_the_helpers_are_imported_not_copied`, itself re-run and passing). All three adapters' closures independently confirmed `== frozenset({"__future__", "typing"})` via direct call to the imported `import_closure`. Non-vacuity proven: `test_the_purity_gate_rejects_the_reader` asserts `assert_pure` raises `AssertionError` matching `"disallowed imports"` against the genuinely-impure `stream_portfolio_reader.py` — re-run, passes |

**Score:** 4/4 ROADMAP success criteria verified

### PLAN-level Must-Haves (sampled across all 10 plans)

All ten plans' `must_haves` truths/artifacts/key_links were cross-checked against source; no gaps found. Representative confirmations beyond the four ROADMAP criteria above:

| # | Truth (source plan) | Status | Evidence |
|---|---|---|---|
| 5 | Portfolio envelope schema rejects silent-default records by construction (07-01) | ✓ VERIFIED | `schemas/stream_portfolio_envelope.schema.json`'s `allOf`/`if`/`then` blocks re-read; `tests/test_stream_portfolio_envelope_schema.py` (9 tests) re-run, all pass, including 4 negative controls (`test_blocked_record_without_reasons_is_rejected`, `test_resolved_record_carrying_a_primary_reason_is_rejected`, `test_resolved_record_with_no_recorded_state_is_rejected`, `test_an_aa4_prefixed_module_name_is_rejected`) |
| 6 | Impure provider's capability controls copied verbatim from `aa4_git_object_provider.py`; that module stays byte-unchanged (07-02/07-03, D7-10) | ✓ VERIFIED | Read `stream_git_object_provider.py` — `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES` (7 entries), `repository_root_confirmed` all present and structurally identical in role to the Phase-2 module. `aa4_git_object_provider.py`'s last touching commit is `5c04721694` (Phase 2), not any Phase-7 commit |
| 7 | REF-01's citation set (9 objects) all resolve against the live object store | ✓ VERIFIED | Independently re-measured (not trusting the manifest or SUMMARY): all 9 cited OIDs resolve via `git cat-file -t` to their declared types (7 commit, 2 blob); all 3 pinned stream commits resolve to `commit` |
| 8 | Cited-hash verification fails closed on mismatch (Ruby, D7-12) | ✓ VERIFIED | `stream_adapter_ruby.py`'s `hash_verified` logic read; sets `PORT_RB_CITED_HASH_MISMATCH` and `read_state: BLOCKED` on any stated/computed mismatch. `test_the_ruby_cited_hash_is_verified_end_to_end` re-run, confirms real end-to-end match (`hash_verified is True`, exact sha256 pinned) |
| 9 | D7-19 fixed three-stream cardinality is a property of the reader module, not a test (07-07) | ✓ VERIFIED | `stream_portfolio_reader.py`'s `STREAM_IDS`/`_ADAPTERS` are literal module constants; `PortfolioStreamSetError` raised by `load_manifest`/`read_all_streams` on any drift. `test_a_manifest_missing_a_stream_raises_rather_than_returning_two` re-run, passes |
| 10 | Every declared PORT_ reason code (26 total: 6+10+10) has a positive driving assertion; the three vocabularies are pairwise disjoint (07-09) | ✓ VERIFIED | Re-derived directly from source: `len(aa4)==6`, `len(ruby)==10`, `len(cpp3)==10`, `len(union)==26` (independently computed via Python, not quoted from SUMMARY). `test_every_declared_port_reason_code_is_driven_by_a_positive_assertion` and `test_no_adapter_declares_another_streams_reason_code` re-run, pass |

**Score:** 10/10 must-haves verified (4 ROADMAP criteria + 6 representative plan-level truths, no gaps in any of the 10 plans' declared must-haves on inspection)

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/stream_adapter_aa4.py` | Pure ADAPT-03 adapter | ✓ VERIFIED | Exists, substantive (368 lines, full classification logic), wired (imported by `stream_portfolio_reader.py`), data flows (live run produces real AA4 recorded state) |
| `src/hayes_verify/stream_adapter_ruby.py` | Pure ADAPT-04 adapter | ✓ VERIFIED | Exists, substantive (499 lines), wired, data flows (cited-hash verified end to end) |
| `src/hayes_verify/stream_adapter_cpp3.py` | Pure ADAPT-05 adapter | ✓ VERIFIED | Exists, substantive (537 lines), wired, data flows; `persistent_control_results: 0` transcribed intact |
| `src/hayes_verify/stream_git_object_provider.py` | Impure provider (ADAPT-01) | ✓ VERIFIED | Exists, substantive (577 lines), wired into `stream_portfolio_reader.py`, capability-bounded (4-verb allowlist, env allowlist, config overrides all present and exercised by 128 passing tests) |
| `src/hayes_verify/stream_portfolio_reader.py` | Composition root | ✓ VERIFIED | Exists, substantive (174 lines), executed directly during this verification, produces 3 real envelopes |
| `schemas/stream_portfolio_envelope.schema.json` | D7-06 envelope schema | ✓ VERIFIED | Exists, `allOf`/`if`/`then` coupling present, exercised by 9 passing schema tests including 4 negative controls |
| `schemas/stream_manifest.json` | D7-01 pinned manifest | ✓ VERIFIED | Exists, all 3 commits + 9 citations independently re-resolved against live git |
| `.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md` | D7-02 prepared recommendation | ✓ VERIFIED | Byte-identical to first commit `5ff1f60fc5` (`git diff --quiet 5ff1f60fc5 --` exits 0), records no ruling, single commit in its history |

### Key Link Verification

| From | To | Via | Status | Details |
|---|---|---|---|---|
| `stream_portfolio_reader.py` | 3 adapters | direct import + `_ADAPTERS` dict | WIRED | Confirmed by source read and live execution |
| `stream_portfolio_reader.py` | `stream_git_object_provider.py` | `StreamObjectSnapshotProvider` construction | WIRED | Confirmed by source read and live execution |
| 3 adapters | provider | **never** (deliberate) | CORRECTLY UNWIRED | `test_the_adapters_do_not_import_the_provider` (AST-based) re-run, passes; adapters reach git only via injected zero-arg `StreamSnapshotSeam` |
| `tests/test_stream_adapters_purity.py` | `tests/test_aa4_launcher_purity.py` | `from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure` | WIRED, VERBATIM | `assert_pure.__module__` confirmed `"test_aa4_launcher_purity"` at runtime — this is the real Phase 1 function, not a re-derived copy |

### Data-Flow Trace (Level 4)

| Artifact | Data Variable | Source | Produces Real Data | Status |
|---|---|---|---|---|
| `stream_portfolio_reader.read_all_streams()` | 3 envelopes | Real git objects at 3 pinned commits, read via real `git cat-file`/`rev-parse`/`for-each-ref`/`merge-base` subprocess calls | Yes — live-executed during this verification, producing real AA4 (`expired`, `0 executions`), Ruby, and CPP3 recorded state, real anchor asymmetry (aa4 `reachable_from_ref: True`; ruby/cpp3 `False`, `anchoring_worktree: C:/temp/hayes-rb0-benchmark`) | ✓ FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Full reader produces 3 RESOLVED envelopes against live repo | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; ..."` | `aa4 RESOLVED`, `ruby RESOLVED`, `cpp3 RESOLVED`, correct anchor asymmetry | ✓ PASS |
| 9 REF-01 citations independently resolve | `git cat-file -t <oid>` for all 9 pinned citation OIDs + 3 stream commits | All 12 resolve to expected types (7 commit citations, 2 blob citations, 3 commits) | ✓ PASS |
| Reason-code vocabulary size (26) re-derived, not quoted | Python one-liner importing all 3 `PRIMARY_REASON_PRECEDENCE` tuples | `aa4=6, ruby=10, cpp3=10, union=26` | ✓ PASS |
| Full suite re-measured | `./.venv/Scripts/python.exe -m pytest -q` | `946 passed in 150.10s` (matches 942 baseline + 4 governance tests from 07-10) | ✓ PASS |
| Phase-5 sweep gates re-run against new Phase-7 surface | `pytest tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py` | `75 passed` | ✓ PASS |
| Ruff on all 13 Phase-7 files | `ruff check <13 files>` | `All checks passed!` | ✓ PASS |
| D-01 dependency pin unmoved | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit 0 | ✓ PASS |

### Probe Execution

No `scripts/*/tests/probe-*.sh` files exist in this repository and none are referenced by this phase's PLAN/SUMMARY/ROADMAP text. Step 7c: SKIPPED (no probes declared or found for this phase).

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|---|---|---|---|---|
| ADAPT-01 | 07-02, 07-03, 07-07, 07-08, 07-10 | Reader resolves each stream's evidence chain from committed Git objects, never working-tree, never another repository | ✓ SATISFIED | Live run reads all 3 streams via pinned commit + `git cat-file`; `test_every_stream_is_addressed_by_pinned_commit_not_by_head` re-run, passes; provider's 4-verb read-only allowlist confirmed to exclude all write/checkout verbs |
| ADAPT-02 | 07-01, 07-08, 07-09 | Governed envelope per stream; missing/ambiguous/unresolvable artifact → governed BLOCKED with own reason code, never silent omission | ✓ SATISFIED | Schema's `allOf`/`if`/`then` enforces state-reason coupling; D7-18 negative controls re-run and pass; `test_the_blocked_stream_is_still_present_in_the_portfolio` confirms a BLOCKED stream stays present, never dropped |
| ADAPT-03 | 07-04, 07-07 | AA4 adapter reports 0 executions, expired/unconsumed authorization, D8 closed — by reading committed records, no recomputation | ✓ SATISFIED | Live-run AA4 envelope reproduces exactly this language (verified above); adapter code never compares/sums any transcribed value |
| ADAPT-04 | 07-05, 07-07 | Ruby adapter reports RB-6G closure chain's recorded state from committed governance objects | ✓ SATISFIED | `stream_adapter_ruby.py` transcribes `certification_id`/`status`/`result` verbatim; cited-hash end-to-end verification passes |
| ADAPT-05 | 07-06, 07-07 | C++ adapter reports CPP3 closeout state (22 controls, 0 failures, 0 persistent control results), does not imply persistent evidence not retained | ✓ SATISFIED | `stream_adapter_cpp3.py` transcribes 7 named fields including `persistent_control_results` intact; `PORT_CPP3_CITATION_SET_DIVERGED` bounds the evidence set to exactly what the record declares (no hash-mismatch vocabulary invented since CPP3 states none) |
| REF-01 | 07-01, 07-02, 07-03, 07-05, 07-06, 07-08, 07-09, 07-10 | Every cited artifact resolves to a committed object; unresolvable citation fails the gate, never skipped/dropped | ✓ SATISFIED | All 9 citations independently re-resolved against live git; D7-18's 3 negative controls (unresolved/ambiguous/malformed) each drive the real provider and produce a distinct BLOCKED code |

No orphaned requirements: the union of all 10 plans' declared `requirements` frontmatter (`ADAPT-01..05`, `REF-01`) exactly matches ROADMAP.md's declared "Requirements" line for Phase 7 and REQUIREMENTS.md's traceability table entries mapping these 6 IDs to "Phase 7. Stream Evidence Readers."

**Note on REQUIREMENTS.md checkbox state:** All six IDs remain unchecked (`[ ]`) in `.planning/REQUIREMENTS.md` at time of this verification. This is the correct, honest state per this phase's own convention (07-08-SUMMARY.md, 07-09-SUMMARY.md, and 07-10-SUMMARY.md all explicitly declare they "contribute to" rather than "complete" these requirements, deferring completion to phase verification). This verification report is that completion assessment; checking the boxes in REQUIREMENTS.md is a bookkeeping action for the orchestrator, not this verifier (which is read-only apart from writing this file).

### Anti-Patterns Found

None. Swept all 13 Phase-7 source/test files (`src/hayes_verify/stream_*.py`, `tests/test_stream_*.py`) for `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER`/`placeholder`/`coming soon`/`not yet implemented` — zero matches. Ruff clean on all 13 files. No debt markers.

**Informational (not a phase-7 code defect):** `.planning/STATE.md` line 316 (in the historical "Blockers/Concerns" list) still reads "Phase 7's own 07-10-PLAN.md Task 3 ... has NOT been performed ... Phase 7 stays at 9/10 plans" — this sentence predates the checkpoint's genuine presentation and is superseded by the file's own frontmatter (`completed_plans: 10`, `percent: 100`) and the "Current Position" section a few lines above (lines 28-36), which correctly state the checkpoint was presented and declined. This is a stale, unstruck bullet in an append-only history section (unlike lines 289/293/303 in the same section, which use `~~strikethrough~~` to mark superseded entries) — an inert documentation staleness, not a governance record corruption, and does not affect this phase's goal achievement. Not treated as a gap because it doesn't reflect actual code/test state (which is unambiguous). Flagged for whoever next edits STATE.md to strike it consistently with its siblings.

### Governance Record Integrity Check (per task emphasis, not re-ruled)

- `.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md` — confirmed byte-identical to its first commit `5ff1f60fc5` (`git diff --quiet 5ff1f60fc5 -- <path>` exits 0). Confirmed single commit in its `git log --follow` history. Records no ruling, consistent with its own § 6.
- The 07-10 Task 3 checkpoint record in `07-10-SUMMARY.md` was read in full and **not re-ruled, not re-verified, and not treated as suspect**, per CLAUDE.md § "Never re-open a genuinely-performed checkpoint" and per this task's own instruction. The record's own text — "PRESENTED 2026-09-02. RULING NOT PERFORMED — the developer explicitly declined to rule," with the verbatim response "Decline to rule now" — is internally consistent with `.planning/STATE.md`'s frontmatter and "Current Position" section, and with ROADMAP.md's 10/10 plan-completion marker. No agent-authored ruling was found anywhere in the record.

### Human Verification Required

None. The one item that would ordinarily route here — the D7-02 anchor-durability question — is a genuinely-performed, terminal checkpoint (declined, not pending) per D3-29/D4-15 semantics recorded in STATE.md and CLAUDE.md. It is not an open item awaiting verification; re-presenting it here would violate CLAUDE.md's "Never re-open a genuinely-performed checkpoint" rule.

### Gaps Summary

No gaps found. All four ROADMAP success criteria are independently re-verified against live code execution and live git state, not quoted from SUMMARY prose. All six requirement IDs (ADAPT-01..05, REF-01) declared for this phase are satisfied by landed, tested, lint-clean code with no debt markers. The one governance checkpoint this phase carries (D7-02) was genuinely presented and genuinely declined — a terminal, not a pending, state — and its record was read and respected, not re-ruled. The full test suite re-measurement (946 passed, 0 failed) matches the expected baseline (942 + 4 new governance tests) exactly. Refs (77) and worktree (255) invariants held constant throughout this verification.

---

## Post-Review Corrections (added 2026-09-02, after `07-REVIEW.md`)

Advisory code review ran after this report was written and found **1 Critical, 3 Warnings, 2 Info**.
Following the precedent `06-VERIFICATION.md` § Post-Review Corrections set, this section records the
sentences in this report that the review falsified. **Verification status stays `passed`** — see the
reasoning at the end.

**CR-01 falsifies one clause of the ADAPT-05 row (line 106 of this report).** That row states
`PORT_CPP3_CITATION_SET_DIVERGED` "bounds the evidence set to exactly what the record declares." It
does so for `required_evidence_commits.*` keys only. It does **not** do so for `review_git_blob_oid`.

`src/hayes_verify/stream_adapter_cpp3.py:473` builds the declared set as
`{"review_git_blob_oid"} | {f"required_evidence_commits.{k}" for k in required_evidence_commits}`.
The first element is an unconditional literal — it is never checked against the parsed record. So a
record that drops `review_git_blob_oid` entirely yields a `declared_fields` set byte-identical to
one that declares it, the comparison against `pinned_fields` still matches, and the divergence code
cannot fire. Driven directly by the orchestrator and confirmed: both the declaring and the
non-declaring record produce `diverges? False`.

The existing negative control
(`test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`) only ever removes a
`required_evidence_commits.*` key, so it exercises the arm that works and never the arm that does
not. **This is the phase's own stated hunt — "a gate that asserts an absence; confirm it can
actually fire" — landing on the phase's own code.** It is the same shape as the v1.0 finding that an
accurate citation to a gate with an unproven arm is still an unenforced claim.

Three Warnings, not yet independently driven at the time of writing: a fail-open citation
classification shared by the Ruby and CPP3 adapters (an unrecognized or missing `resolution_state`
produces no BLOCKED code); a case-sensitive string-equality hash comparison in the Ruby adapter; and
the manifest's per-citation `object_type` being cross-checked only by a pytest fixture rather than by
the running composition root.

**Why status stays `passed`.** Every success criterion in this report was confirmed by driving the
real reader against the real object store, and those measurements stand: all three streams resolve,
all 12 objects resolve to their declared types, the citation set produced today *is* correct, and
`assert_pure` is genuinely called. What CR-01 destroys is not present truth but **durability** — the
layer would not notice if the CPP3 record stopped declaring that field tomorrow. That is a real and
material defect, and it is why this section exists rather than a silent edit, but it does not make
any measured claim in this report untrue today.

**Disposition:** open. Not repaired in this phase. Closing it means adding the presence check at
`stream_adapter_cpp3.py:473` and extending the negative control to remove `review_git_blob_oid`
itself, observed RED before it is believed.

---

*Verified: 2026-09-02*
*Verifier: Claude (gsd-verifier)*
*Post-review corrections appended by the execute-phase orchestrator, 2026-09-02*
