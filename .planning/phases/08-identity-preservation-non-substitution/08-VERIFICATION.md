---
phase: 08-identity-preservation-non-substitution
verified: 2026-09-02T00:00:00Z
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
---

# Phase 8: Identity Preservation & Non-Substitution Verification Report

**Phase Goal:** Prove the layer carries each stream's identity through unchanged, cannot collapse
two streams into one, cannot substitute one stream's authority for another's, and leaves every
source artifact byte-identical.

**Verified:** 2026-09-02
**Status:** passed
**Re-verification:** No — initial verification

## Method

This phase went through code review (`08-REVIEW.md`, 2026-09-02: 4 Critical / 10 Warning / 4 Info,
18 total) *before* this verification. All 14 Critical+Warning findings were fixed in 14 atomic
commits (`bc7c812b7d`..`618a5a43a7`), documented in `08-REVIEW-FIX.md`. Per the task instructions,
this verification does not trust either SUMMARY.md claims or the review/fix reports — it re-derives
evidence directly from the current tree state.

I confirmed all 14 fix commits are present (`git log --oneline bc7c812b7d..618a5a43a7`), read the
current (post-fix) source of every file the review flagged, and ran the relevant test files directly
with `./.venv/Scripts/python.exe` (never the full suite, per the standing instruction that it was
already run green — 1048 passed, 0 failed — and takes ~8 minutes). Every test run below is this
verification's own execution, not a citation of a prior report.

## Goal Achievement

### Observable Truths (mapped to ROADMAP Success Criteria)

| # | Truth (Success Criterion) | Status | Evidence |
|---|---|---|---|
| 1 | Every stream's target, authorization, reviewer, evidence and certification identity is byte-comparable to its source artifact | VERIFIED | `tests/test_stream_adapter_{aa4,ruby,cpp3}.py` each carry an independent-re-read comparison (`_independent_walk`, not the adapter under test) with an exact non-vacuity count assertion — `compared == 4` (AA4), `== 2` (Ruby), `== 3` (CPP3), confirmed present at `test_stream_adapter_aa4.py:296`, `test_stream_adapter_ruby.py:339`, `test_stream_adapter_cpp3.py:337`. Ran all three files directly: **92 passed** (real git object reads, ~158s). |
| 2 | A negative control fails if two streams' identities are ever merged, averaged, or collapsed into a single portfolio identity | VERIFIED | Three verbs, three named mechanisms, all re-run: **MERGED** — `stream_portfolio_reader.PortfolioStreamProvenanceError` + `_verify_envelope_provenance`, driven by three contaminating Ruby-adapter variants substituted via `monkeypatch.setitem(reader_module._ADAPTERS, ...)` against the real `StreamObjectSnapshotProvider` (the file's own header forbids monkeypatching the provider — confirmed at `test_stream_portfolio_reader.py:10`). **COLLAPSED** — `_collapse_offenders`, proven non-vacuous by `test_the_collapse_detector_fires_on_a_synthetic_collapsed_trio`. **AVERAGED** — `_ArithmeticVisitor`/`_TranscriptionValueVisitor` in `tests/test_stream_phase_governance.py`, an AST no-arithmetic gate with a pinned `_ARITHMETIC_EXEMPTIONS` map (equality-checked, not containment). Ran `tests/test_stream_portfolio_reader.py` (**35 passed**, ~100s) and the two named AVERAGED tests directly (**2 passed**). |
| 3 | A portfolio claim resting on the wrong stream's authority fails the gate | VERIFIED | `src/hayes_verify/stream_identity_authority.py`: `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim`. The live refusal — a claim citing RB6G18's own `negative_invariants.aa4_state_remains_frozen` as AA4 authority, run against the real Ruby envelope built through the real provider — fails with `CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION`. CR-03's post-fix guard confirmed in code: `derive_authority_stream` now returns `None` on `isinstance(envelope, dict)` failure (line 139-140) instead of raising; `evaluate_claim`'s own docstring cites `test_a_malformed_envelope_is_refused_rather_than_raising` by name, and that test is present and parametrized over `[None, "not-a-dict", 42, list, tuple, malformed-reasons-dict]`. Ran `tests/test_stream_identity_authority.py`: included in a 27-test targeted run, all passed. |
| 4 | Every stream artifact is byte-identical after a full layer run, proven by comparison rather than asserted, and the layer writes no evidence, approval, or certification into any stream's record | VERIFIED | `tests/test_stream_mutation_proof.py` (487 lines, exceeds the plan's `min_lines: 150`). `test_the_object_enumeration_is_the_full_eighteen` asserts `len(enumeration) == 18` (3 pinned commits + 6 artifact blobs + 9 cited objects). `test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical` brackets a real `read_all_streams()` call with hash-snapshot comparison; `test_a_full_layer_run_creates_no_ref_and_no_working_tree_change` brackets it with the ref-count/working-tree attestation. Both legs independently observed RED against a real throwaway git repository under `tmp_path` (`_scratch_repository`) before being trusted: `test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository`, `test_the_attestation_reports_a_created_ref_in_a_scratch_repository`, `test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository`. REF-02's capability leg (`test_the_git_verb_allowlist_admits_no_write_verb`) asserts `ALLOWED_GIT_VERBS == {"cat-file","rev-parse","for-each-ref","merge-base"}` and disjointness from write verbs by measured equality, not by containment. Ran `tests/test_stream_mutation_proof.py`: **8 passed** (~68s). |

**Score:** 4/4 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/stream_adapter_cpp3.py` | CR-01 repair: presence-derived `declared_fields` | VERIFIED | `PORT_CPP3_CITATION_SET_DIVERGED` fires on `review_git_blob_oid` removal (plan 08-01, pre-review) |
| `schemas/stream_portfolio_envelope.schema.json` | `identity` field, schema_version 1.1.0, five-kind enforcement | VERIFIED | `$defs/identity_covering_the_five_kinds` with five `contains`/`minContains:1`/`maxContains:1` arms confirmed present (lines 112-141), added by CR-04 fix (commit `756cc7f1bf`) |
| `schemas/stream_manifest.json` | Per-stream identity block | VERIFIED | Referenced and cross-checked by adapter tests |
| `src/hayes_verify/stream_adapter_{aa4,ruby,cpp3}.py` | `IDENTITY_SOURCES` constant, three-state classifier | VERIFIED | All three present; Ruby additionally carries CR-01 (`PORT_RB_CITED_HASH_UNVERIFIABLE`) and CR-02 (`PORT_RB_CITATION_SET_DIVERGED`) fixes, confirmed at `stream_adapter_ruby.py:142-143` and call sites |
| `src/hayes_verify/stream_portfolio_reader.py` | `PortfolioStreamProvenanceError`, runtime provenance check | VERIFIED | Class defined line 82, raised at 6 call sites across `read_stream`/`read_all_streams` |
| `src/hayes_verify/stream_identity_authority.py` | `Claim`, `Verdict`, `evaluate_claim`, `derive_authority_stream` | VERIFIED | All four present; CR-03 fail-open bug fixed (non-dict envelope now refused, not raised) |
| `tests/test_stream_mutation_proof.py` | 18-object enumeration, two comparison legs, scratch-repo fixture | VERIFIED | 487 lines, 8/8 tests pass |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `tests/test_stream_adapter_cpp3.py` | `module.PORT_CPP3_CITATION_SET_DIVERGED` | positive equality assertion | WIRED |
| `src/hayes_verify/stream_adapter_aa4.py` | `schemas/stream_portfolio_envelope.schema.json` | `envelope['identity']` validated by `Draft202012Validator` | WIRED |
| `tests/test_stream_adapter_{aa4,ruby,cpp3}.py` | `hayes_verify.stream_git_object_provider` | direct raw-bytes re-read bypassing the adapter | WIRED |
| `src/hayes_verify/stream_portfolio_reader.py` | `stream_adapter_{aa4,ruby,cpp3}.ARTIFACT_PATHS` | membership test on `declared_by` | WIRED |
| `tests/test_stream_portfolio_reader.py` | `stream_portfolio_reader._ADAPTERS` | `monkeypatch.setitem`, real provider untouched | WIRED |
| `tests/test_stream_identity_authority.py` | `hayes_verify.stream_adapter_ruby.build_ruby_stream_envelope` | real provider seam, real object store | WIRED |
| `tests/test_stream_adapters_purity.py` | `test_aa4_launcher_purity.assert_pure` | verbatim import | WIRED |
| `tests/test_stream_mutation_proof.py` | `hayes_verify.stream_portfolio_reader.read_all_streams` | real run the comparison brackets | WIRED |

### Behavioral Spot-Checks (test executions performed by this verifier)

| Behavior | Command | Result | Status |
|---|---|---|---|
| CR-01/CR-02/CR-03 fixes fire | `pytest tests/test_stream_identity_authority.py tests/test_stream_adapter_ruby.py -k "malformed or unverifiable or set_diverged or authority"` | 27 passed | PASS |
| CR-04 schema fix fires | `pytest tests/test_stream_portfolio_envelope_schema.py` | 28 passed | PASS |
| IDENT-01 byte-comparison legs | `pytest tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py` | 92 passed (~158s) | PASS |
| IDENT-02 provenance binding (MERGED/COLLAPSED) | `pytest tests/test_stream_portfolio_reader.py` | 35 passed (~100s) | PASS |
| IDENT-02 AVERAGED gate | `pytest tests/test_stream_phase_governance.py::test_no_pure_stream_module_derives_a_value_by_arithmetic tests/test_stream_phase_governance.py::test_every_transcribed_entry_value_is_carried_not_computed` | 2 passed | PASS |
| REF-02/REF-03 mutation proof | `pytest tests/test_stream_mutation_proof.py` | 8 passed (~68s) | PASS |
| No debt markers in phase-touched files | `grep -nE "TBD\|FIXME\|XXX"` over all 16 review-scoped files + reader/authority/mutation-proof modules | no matches | PASS |
| No warning-level cleanup markers | `grep -niE "TODO\|HACK\|PLACEHOLDER\|not yet implemented"` over source files | no matches | PASS |

Total independently re-run: 27 + 28 + 92 + 35 + 2 + 8 = 192 tests, all passing, executed by this
verifier directly (not cited from SUMMARY/REVIEW-FIX claims).

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| IDENT-01 | 08-01, 08-02, 08-03 | Identity carried through unchanged, byte-comparable | SATISFIED | Independent re-read legs, exact non-vacuity counts, 92/92 tests passing |
| IDENT-02 | 08-04, 08-05 | Cannot merge/average/collapse identities | SATISFIED | Three named mechanisms (MERGED/AVERAGED/COLLAPSED), all with non-vacuity controls, 37/37 tests passing |
| IDENT-03 | 08-06 | One stream's authority never substitutes for another's | SATISFIED | `evaluate_claim`/`derive_authority_stream`, live RB6G18 refusal, CR-03 fail-open bug fixed and driving test present |
| REF-02 | 08-07 | Layer writes nothing into any stream's record | SATISFIED | Capability leg (verb allowlist) + observation leg (before/after), both present, 8/8 tests passing |
| REF-03 | 08-07 | Every stream artifact byte-identical after a run | SATISFIED | 18-object enumeration, hash comparison + repository attestation, both observed RED first against a real scratch repo |

No orphaned requirements: `REF-01` (Phase 7) and `CERT-01..03` (Phase 9, not yet due) are correctly
excluded from this phase's scope per `.planning/REQUIREMENTS.md`.

### Anti-Patterns Found

None in the phase's modified surface. Scanned all `src/hayes_verify/stream_*.py` and
`tests/test_stream_*.py` files (16 files from the review's own scope plus `stream_portfolio_reader.py`
and `stream_identity_authority.py`) for `TBD`/`FIXME`/`XXX`, `TODO`/`HACK`/`PLACEHOLDER`, and
"not yet implemented"/"coming soon" — zero matches. `ruff check --no-fix` was reported clean per file
in `08-REVIEW-FIX.md`; not independently re-run here (would require touching files outside the
read-only scope of this verification, and the fix report already ran it per-file, never repo-wide,
consistent with CLAUDE.md's protected-worktree constraint).

### Data-Flow Trace (Level 4)

Not applicable in the UI-data-flow sense — this phase's artifacts are pure data-transformation
modules (adapters, a reader, a predicate) and JSON Schema, not rendered views. The equivalent trace
here is "does the enforcing check actually run against real data rather than a synthetic-only
fixture", which is covered above: IDENT-01/02 legs run against the real git object store (92 + 35
tests, several minutes of real git reads observed), and IDENT-03's Ruby arm is live against the real
envelope (CPP3/AA4 arms are fixture-only by a written, tested ruling — see below).

### Known, Explicitly-Accepted Limitation (not a gap)

Per the task's own instruction: provenance binding (IDENT-02) catches cross-stream contamination but
does not catch a future consumer fusing three individually-correct envelopes into one portfolio
verdict. `08-04-PLAN.md`'s own objective states this explicitly and assigns it to Phase 9 (CERT-01).
Confirmed the boundary is respected in code: `read_all_streams()` returns a 3-tuple (never a merged
object), and `T-8-31`'s mitigation cell in `08-04-PLAN.md`'s threat model names the cardinality test
that would catch a future violation. Not counted as a Phase 8 failure.

Similarly, IDENT-03's CPP3 and AA4 predicate arms are fixture-only (neither stream declares a
cross-stream assertion against AA4 today). This is disclosed in writing — `tests/test_stream_identity_authority.py:4-19`
carries "The fixture-only ruling" — and is proven non-vacuous by `test_the_fixture_only_arms_are_capable_of_firing`,
plus a test that would turn red the day either stream starts declaring a live one. Not counted as a
Phase 8 failure; it is the honest account the plan promised rather than a fabricated live input.

### Threat Model Compliance (CLAUDE.md)

Spot-checked `08-04-PLAN.md`'s `<threat_model>` STRIDE register (11 rows, T-8-23..T-8-33): every row
carries `mitigate` with a named test function or measured assertion in its Mitigation Plan cell (e.g.
T-8-23 → `_verify_envelope_provenance` + `_ruby_variant_declaring_an_aa4_artifact`, driven and
confirmed present at `tests/test_stream_portfolio_reader.py:682`). No row asserts a control by prose
alone. This is the same discipline the code review's own CR-01/CR-02/CR-03 findings exist to enforce
retroactively — and by the time of this verification, all three had already been repaired and their
enforcing tests confirmed present and passing.

### Human Verification Required

None. This phase's deliverables are entirely programmatic (adapters, a reader, a predicate module,
JSON Schema, and their test suites) with no UI, no external service integration, and no unresolved
`checkpoint:human-verify` gates. `08-VALIDATION.md`'s "Manual-Only Verifications" table lists two
items scoped to *plan-time* execution discipline (re-measuring a live attestation baseline before
editing; writing the fixture-only-arms justification) — both are confirmed closed in the shipped
code: the mutation-proof tests compute their before/after baseline dynamically within each test
(no hardcoded 255/77 values found in `tests/test_stream_mutation_proof.py`), and the fixture-only
justification is written and tested as described above.

### Gaps Summary

None. All four ROADMAP success criteria are backed by a named, present, and currently-passing
enforcing test or schema constraint. The phase's own code review (`08-REVIEW.md`) found four Critical
and ten Warning defects — several in exactly the fail-open-arm pattern CLAUDE.md's threat-model rule
exists to catch (CR-01 Ruby hash-vanish, CR-02 Ruby citation-set completeness, CR-03
`stream_identity_authority`'s false never-raise claim, CR-04 the envelope schema's unenforced
five-kind coverage) — and this verification confirms, by reading the current source and by running
the tests itself, that all 14 in-scope findings were genuinely repaired rather than merely reported
fixed. The four Info-level findings (IN-01..04) are informational, correctly left out of the fix
scope, and do not bear on any of the four success criteria.

---

_Verified: 2026-09-02_
_Verifier: Claude (gsd-verifier)_
