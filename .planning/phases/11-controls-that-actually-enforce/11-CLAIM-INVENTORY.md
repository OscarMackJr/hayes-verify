---
phase: 11
slug: controls-that-actually-enforce
measured: 2026-09-05
measured_against_commit: b8018fbe54b927cb40874e54dd1bf6e15b417bdb
analyser: tests/test_portfolio_enforced_claim_gate.py
---

# Phase 11 Plan 04: CONTROL-03 Retrofit Blast Radius — Claim Inventory

**Status:** Closed measurement record. Every number below was produced by importing and calling
`tests/test_portfolio_enforced_claim_gate.py`'s own shipped helpers (`_swept_module_files`,
`_module_level_constants`, `_claim_phrases_in`, `_enforced_by_markers_in`) against the real,
still-uncleaned tree at the commit named above — never an ad-hoc reimplementation, per T-11-04-a.
No file under `src/` was touched to produce it; the measurement runs before plans 11-05, 11-06 and
11-07 edit any of the eight swept modules' comments (this plan is wave 3; those are wave 4 or
later), so this is the phase's "observed to fire on the real tree" evidence (T-11-04-b).

---

## Measurement

**Command** (verbatim, re-runnable, single line, `./.venv/Scripts/python.exe` throughout per
T-1-28):

```
./.venv/Scripts/python.exe -c "import sys,pathlib; sys.path.insert(0,'tests'); import test_portfolio_enforced_claim_gate as g; files=g._swept_module_files(); cs=[c for f in files for c in g._module_level_constants(f.read_text(encoding='utf-8'), f.stem)]; hits=[c for c in cs if g._claim_phrases_in(c.claim_text)]; marked=[c for c in hits if g._enforced_by_markers_in(c.claim_text)]; print('modules', len(files)); print('constants', len(cs)); print('hits', len(hits)); print('already_marked', len(marked)); [print(c.module_stem+'.py:'+str(c.lineno), c.name, sorted(g._claim_phrases_in(c.claim_text))) for c in sorted(hits, key=lambda c:(c.module_stem,c.lineno))]"
```

**Verbatim output:**

```
modules 8
constants 115
hits 12
already_marked 0
portfolio_certification_gate.py:82 ENVELOPE_SCHEMA_VERSION ['cross-check', 'cross-checked', 'duplicate', 'duplicated']
portfolio_certification_gate.py:108 READ_STATES ['cross-checked', 'duplicated']
portfolio_coverage_matrix.py:76 ENVELOPE_SCHEMA_VERSION ['cross-check', 'cross-checked', 'duplicate', 'duplicated']
portfolio_coverage_matrix.py:110 RECORDED_STATUS_FIELD_PATH ['cross-checked', 'duplicated']
stream_adapter_aa4.py:56 PINNED_COMMIT ['cross-checks', 'duplicating']
stream_adapter_cpp3.py:80 PINNED_COMMIT ['cross-checks', 'duplicating']
stream_adapter_ruby.py:83 PINNED_COMMIT ['cross-checks', 'duplicating']
stream_adapter_ruby.py:114 CITED_FIELD_PATHS ['asserted', 'cross-checked']
stream_adapter_ruby.py:164 PRIMARY_REASON_PRECEDENCE ['verification']
stream_identity_authority.py:54 MODULE_NAME_BY_STREAM ['cross-check', 'cross-checks', 'duplicate', 'duplicated']
stream_portfolio_reader.py:128 _REASON_PREFIX_BY_STREAM ['asserted', 'proven']
stream_portfolio_reader.py:137 _ARTIFACT_PATHS_BY_STREAM ['duplicated']
```

**Recorded numbers:** 8 swept modules, **115** module-level constants, **12** unmarked claim-phrase
hits, **0** hits already carrying an `# enforced-by:` marker (expected — no retrofit has run yet).

**Divergence check against the planning reference numbers** (11-04-PLAN.md `<context>`: "115
module-level constants across the eight modules; 12 unmarked claim-phrase hits"; 11-02-SUMMARY.md:
"115 12", reproduced "on its first run with no vocabulary tuning"; 11-RESEARCH.md § *Retrofit Blast
Radius (Part C)*: "Total hits: 12"). **No divergence.** This is the third independent measurement
to reach 115/12 — planning research, plan 11-02's own execution, and this plan's own re-run —
each using the identical shipped vocabulary and extractor, at three different points in the tree's
history (research measured against the pre-11-01 tree; 11-02 measured immediately after building
the analyser; this measurement runs against the tree as left by 11-03, one wave later). The
constant-by-constant identity also matches exactly: all twelve `file:line`/constant-name pairs in
this run are the same twelve rows 11-RESEARCH.md's Part C table lists, in the same files, at the
same line numbers. Nothing here was tuned to reach 12; the number is unchanged from a shipped,
frozen, `==`-pinned vocabulary (`tests/test_portfolio_enforced_claim_gate.py::
test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored`) run twice, a wave apart, over a
tree that has not touched any of the eight swept modules in between.

---

## Not Measured

This inventory counts only the eight `portfolio_*.py` / `stream_*.py` modules D11-11 named as
CONTROL-03's swept surface (`_SWEPT_MODULE_STEMS`, pinned by
`tests/test_portfolio_enforced_claim_gate.py::
test_the_swept_module_surface_equals_the_declared_eight_modules`). Two adjacent surfaces are
deliberately **not** part of this count, and a reader should not mistake either absence for an
omission:

- **The eight `aa4_*` modules** carry the identical claim-phrase defect class — v1.0's audit found
  `aa4_run_orchestration.py:318` asserting an invariant its own line 38 broke, closed by Lane B — but
  they are out of CONTROL-03's text (11-CONTEXT.md § *Phase Boundary*, "Not in this phase") and are
  explicitly deferred to Phase 14's debt triage (11-CONTEXT.md § *Deferred Ideas*, "Extend the
  CONTROL-03 sweep to the eight `aa4_*` modules"). Sweeping them here would silently widen this
  plan's own scope ceiling.
- **Test files** are outside D11-11's swept surface by design — the surface is `portfolio_*.py` /
  `stream_*.py` under `src/hayes_verify/`, never `tests/`. 11-CONTEXT.md's D11-11 rejected sweeping
  test files explicitly ("test docstrings carry far more prose, so the ban would produce many more
  hits to triage").

This inventory's 12-hit, 115-constant count is therefore a **statement about the eight named
production modules only**, not a repository-wide figure. A reader looking for the `aa4_*` family's
own blast radius will not find it here; it does not yet exist, by deliberate scope choice.

---

## Per-Hit Disposition

Each row is one of the twelve hits measured above, in `file:line` order. `Disposition` is one of
`MARKER`, `REWORD`, `REWORD + MARKER`, `STRENGTHEN-THEN-MARKER` — decided per hit, per 11-CONTEXT.md
§ *Claude's Discretion* ("Whether the phrase ban's hits are resolved by adding a marker or by
rewording the comment — decide per hit; both are legitimate outcomes and the record should say
which was chosen and why"). No row here contradicts this plan's own measurement above; every
`file:line`/constant pair matches a row this run actually produced.

| # | File:Line | Constant | Matched phrases | Claim is | Disposition | Enforcing test | Rationale | Applied by plan |
|---|---|---|---|---|---|---|---|---|
| 1 | `portfolio_certification_gate.py:82` | `ENVELOPE_SCHEMA_VERSION` | cross-check, cross-checked, duplicate, duplicated | True, correct | **MARKER** | `tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters` | Verified: the named test asserts `adapter.SCHEMA_VERSION == ENVELOPE_SCHEMA_VERSION` per stream. The claim is true and the citation resolves against a real test that genuinely performs the check — nothing to reword, only a marker to add. | 11-07 |
| 2 | `portfolio_certification_gate.py:108` | `READ_STATES` | cross-checked, duplicated | True, correct | **MARKER** | `tests/test_portfolio_certification_gate.py::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema` | Verified: asserts equality against the schema enum and the matrix's own copy. Same shape as row 1. | 11-07 |
| 3 | `portfolio_coverage_matrix.py:76` | `ENVELOPE_SCHEMA_VERSION` | cross-check, cross-checked, duplicate, duplicated | True, correct | **MARKER** | `tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters` | Verified at `test_portfolio_coverage_matrix.py:147-153`. Same shape as row 1. | 11-07 |
| 4 | `portfolio_coverage_matrix.py:110` | `RECORDED_STATUS_FIELD_PATH` | cross-checked, duplicated | True, correct | **MARKER** | `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_duplicated_constants_match_across_both_modules` | Verified: `assert matrix.RECORDED_STATUS_FIELD_PATH == gate.RECORDED_STATUS_FIELD_PATH` at that test's own line 666. Same shape as row 1. | 11-07 |
| 5 | `stream_adapter_aa4.py:56` | `PINNED_COMMIT` | cross-checks, duplicating | True, but cited to a *task* ("Task 2's own fixture suite"), not to a named check — independently a CLAUDE.md § *Threat models* violation regardless of D11-09 | **REWORD + MARKER** | `tests/test_stream_adapter_aa4.py::test_module_constants_match_the_manifest_pinned_values` | The test genuinely does the work the comment claims, so the claim is substantively true; but "Task 2's own fixture suite" names no executable check a reader can run, which fails CLAUDE.md's rule on its own terms independent of the claim-phrase ban. Reword to name the test, then mark it. | 11-07 |
| 6 | `stream_adapter_ruby.py:83` | `PINNED_COMMIT` | cross-checks, duplicating | Same shape as row 5 | **REWORD + MARKER** | `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values` | Same reasoning as row 5. | 11-07 |
| 7 | `stream_adapter_cpp3.py:80` | `PINNED_COMMIT` | cross-checks, duplicating | Same shape as row 5 | **REWORD + MARKER** | `tests/test_stream_adapter_cpp3.py::test_module_constants_match_the_manifest_pinned_values` | Same reasoning as row 5. | 11-07 |
| 8 | `stream_adapter_ruby.py:114` | `CITED_FIELD_PATHS` | asserted, cross-checked | True, but only *transitively*: the named test compares `CITATIONS`'s fields against the manifest and never names `CITED_FIELD_PATHS` directly, so a direct reference-walk probe against this citation reports **NO-REFERENCE** (verified during planning; re-confirmed as a design fact, not re-executed as a live gate in this plan, since 11-04 measures unmarked claims and does not yet run the reference walk against real markers — that is 11-07's enforcing sweep) | **STRENGTHEN-THEN-MARKER** | `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values` (after 11-07 adds a direct assertion on `CITED_FIELD_PATHS` to it) | `CITED_FIELD_PATHS` is a pure derivation from `CITATIONS`, which the named test does verify directly; but the constant itself is one hop removed from any direct assertion. Retreating from a claim that is actually true (rewording it away) is a scope reduction and strictly weaker than making the claim directly enforced. The constant is a pure derivation, so pinning it costs one assertion — cheap enough to prefer strengthening over retreat. | 11-07 |
| 9 | `stream_adapter_ruby.py:164` | `PRIMARY_REASON_PRECEDENCE` | verification | Matched on "verification" used as hash-integrity domain vocabulary describing what the reason codes *mean*, not an enforcement assertion about the *ordering* being checked | **MARKER** | `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams` | The constant genuinely *is* asserted — disjointness/`startswith` over `PRIMARY_REASON_PRECEDENCE` is exactly what that test checks — so a marker is cheaper and more honest than mutilating domain prose to dodge the detector, even though the original comment's *intent* was descriptive rather than a claim-phrase. Only ruby's constant carries this hit; aa4's and cpp3's `PRIMARY_REASON_PRECEDENCE` produce no hit under the shipped vocabulary and are deliberately left untouched rather than marked for symmetry, keeping the edited surface minimal. | 11-07 |
| 10 | `stream_identity_authority.py:54` | `MODULE_NAME_BY_STREAM` | cross-check, cross-checks, duplicate, duplicated | True, correct | **MARKER** | `tests/test_stream_identity_authority.py::test_the_stream_tables_match_the_adapters` | Verified: asserts `MODULE_NAME_BY_STREAM == {...adapter.MODULE_NAME...}`. Same shape as row 1. | **11-06** |
| 11 | `stream_portfolio_reader.py:128` | `_REASON_PREFIX_BY_STREAM` | asserted, proven | **The WARNING-1 defect itself.** The cited test (`test_the_reason_vocabularies_do_not_overlap_across_streams`) resolves — it is real and collected — and passes, but never reads this table at all; it hardcodes three prefix literals and checks the adapters' own codes against those literals. A resolution-only gate would certify this satisfied, exactly as it did the first time (`tests/test_portfolio_enforced_claim_gate.py::test_the_reference_walk_catches_the_warning_one_historical_citation` proves the reference walk, not resolution alone, is what catches it). | **REWORD + MARKER** | `tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` (created by plan 11-01) | The comment's *fact claim* is corrected by CONTROL-01 itself (plans 11-01 through 11-04's own D11-01..D11-04), which builds a genuine two-derivation cross-check and points the reworded comment at the new, real enforcing test. This is not a hit this plan dispositions as a bare marker-add — the underlying defect is fixed at its source. | **11-05** |
| 12 | `stream_portfolio_reader.py:137` | `_ARTIFACT_PATHS_BY_STREAM` | duplicated | **False positive.** "Duplicated" appears in a **negated** clause — "read directly from each pure adapter module rather than duplicated as a fourth literal copy here" — and the constant is a live dict comprehension over each adapter's own `ARTIFACT_PATHS` (`stream_portfolio_reader.py:137-141`), genuinely not a duplicate. | **REWORD**, no marker | *(none — the claim is false and the comment is corrected to stop asserting it, not enforced)* | A negation-aware exemption would be new detection logic needing its own non-vacuity control, and would become the gate's next soft spot (D11-09 rejected exactly this: "no exemption logic... either would be new logic needing its own non-vacuity control"). A one-word reword preserving the sentence's meaning is strictly cheaper and adds no failure mode. This is 11-RESEARCH.md § *Open Questions* 1's own recommendation, taken as stated. | **11-05** |

Row count: **12**, equal to the `hits` count recorded in `## Measurement` above.

---

## Deliberately Excluded Vocabulary

The shipped ten-stem vocabulary (`_CLAIM_PHRASE_STEMS`,
`tests/test_portfolio_enforced_claim_gate.py`) does not carry the stems `pinned` or `checked`.
Re-running the identical sweep with `_CLAIM_PHRASE_STEMS + ("pinned", "checked")` and diffing
against the shipped 12-hit result measures the cost of that exclusion directly:

**Command** (verbatim, re-runnable, single line):

```
./.venv/Scripts/python.exe -c "import sys,re,pathlib; sys.path.insert(0,'tests'); import test_portfolio_enforced_claim_gate as g; files=g._swept_module_files(); cs=[c for f in files for c in g._module_level_constants(f.read_text(encoding='utf-8'), f.stem)]; widened=re.compile(r'\b(?:'+'|'.join(g._CLAIM_PHRASE_STEMS+(r'pinned', r'checked'))+r')\b', re.IGNORECASE); shipped={(c.module_stem,c.lineno,c.name) for c in cs if g._claim_phrases_in(c.claim_text)}; wide={(c.module_stem,c.lineno,c.name) for c in cs if widened.findall(c.claim_text)}; print('shipped', len(shipped)); print('widened', len(wide)); added=wide-shipped; print('added', len(added)); [print(c.module_stem+'.py:'+str(c.lineno), c.name) for c in sorted(cs, key=lambda c:(c.module_stem,c.lineno)) if (c.module_stem,c.lineno,c.name) in added]"
```

**Verbatim output:**

```
shipped 12
widened 19
added 7
portfolio_certification_gate.py:139 BLOCKING_RECORDED_STATUS
portfolio_certification_gate.py:176 _REQUIRED_ENVELOPE_KEYS
stream_adapter_aa4.py:68 _JSON_ARTIFACT_PATHS
stream_adapter_aa4.py:94 PRIMARY_REASON_PRECEDENCE
stream_adapter_cpp3.py:274 _CITATION_CODE_BY_RESOLUTION_STATE
stream_adapter_ruby.py:265 CROSS_STREAM_ASSERTION_SOURCES
stream_adapter_ruby.py:285 _CITATION_CODE_BY_RESOLUTION_STATE
```

**Measured additional hits, by `file:line` and constant name:**

| # | File:Line | Constant | New stem matched |
|---|---|---|---|
| 1 | `portfolio_certification_gate.py:139` | `BLOCKING_RECORDED_STATUS` | pinned |
| 2 | `portfolio_certification_gate.py:176` | `_REQUIRED_ENVELOPE_KEYS` | checked |
| 3 | `stream_adapter_aa4.py:68` | `_JSON_ARTIFACT_PATHS` | checked |
| 4 | `stream_adapter_aa4.py:94` | `PRIMARY_REASON_PRECEDENCE` | pinned |
| 5 | `stream_adapter_cpp3.py:274` | `_CITATION_CODE_BY_RESOLUTION_STATE` | checked |
| 6 | `stream_adapter_ruby.py:265` | `CROSS_STREAM_ASSERTION_SOURCES` | pinned |
| 7 | `stream_adapter_ruby.py:285` | `_CITATION_CODE_BY_RESOLUTION_STATE` | checked |

Widening the vocabulary by these two stems raises the count from **12** to **19** — an increase of
**7**, matching `19 - 12 = 7` exactly.

**Rationale for the exclusion.** Both `pinned` and `checked` describe a value's *provenance*
("pinned to the manifest", "read states checked against the schema") rather than assert that an
enforcing *check exists* — their signal-to-noise is materially worse than the shipped ten stems,
which each name an action a test performs (`cross-check`, `duplicate`, `enforce`, `prove`, `verify`,
`guarantee`, `assert`, `consume`). Widening the vocabulary later to include them is a **deliberate,
disclosed decision**, made visible here rather than an oversight discovered by a future reader
diffing the tree. Narrowing the vocabulary in the *other* direction — dropping any of the shipped
ten stems to make the gate more tractable — is separately blocked by
`tests/test_portfolio_enforced_claim_gate.py::
test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored`, which pins `_CLAIM_PHRASE_STEMS`
`==` to a literal tuple written out again inside the test itself.

---

## Historical Regression Cases

Both of `11-VALIDATION.md`'s two historical regression questions, answered in writing, each citing
the test that settles it.

**(1) Would the gate have caught WARNING-1?**

**Yes**, and only because of the reference walk — cite
`tests/test_portfolio_enforced_claim_gate.py::
test_the_reference_walk_catches_the_warning_one_historical_citation`. That test drives
`_constant_is_referenced_by` against the real, historical citation
(`test_the_reason_vocabularies_do_not_overlap_across_streams` / `_REASON_PREFIX_BY_STREAM`) and
observes it return `False` — the cited test never reads the table — while
`_marker_resolution_failure` on the same citation independently returns `None`, i.e. the citation
genuinely *resolves* (the file and the test both exist and are collected). **Resolution alone would
have certified it satisfied**, exactly as it was certified the first time; only the reference walk,
built by plan 11-03 on top of 10-06's call-graph closure, catches the defect. This is the phase's
central piece of evidence and the organising design constraint 11-CONTEXT.md's D11-10 names
explicitly.

**(2) Would it have caught the `MODULE_NAME_BY_STREAM` read-by-no-code-path shape?**

**No.** A constant that makes no claim and is simply never read is invisible to claim-scoped
detection — D11-09's design triggers only on constants whose attached prose matches the claim-phrase
vocabulary or carries an `# enforced-by:` marker; a constant with neither is outside its view
entirely, regardless of whether it is genuinely read anywhere. This is recorded here as a
**known, accepted limit** of D11-09, not a gap discovered late: 11-CONTEXT.md § *Deferred Ideas* names it
explicitly ("The read-by-no-code-path class... D11-09's claim-scoped detection does not see a
constant that makes no claim and is simply never read"), and 11-RESEARCH.md § *Retrofit Blast
Radius (Part C)* records the specific historical instance as already closed rather than live: the
read exists today at `portfolio_certification_gate.py:251`
(`if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):`), added by
`09-REVIEW.md`'s CR-03 fix. Closing the *class* — not merely this one instance — means requiring
every module-level constant across the eight swept modules to be read or asserted somewhere,
behind a deliberate-exception allowlist for the constants that are genuinely fine to leave unread.
That is a strictly larger phase than CONTROL-03's claim-phrase-triggered design and is **deferred,
not silently absorbed, and not silently widened into** — the natural home, per 11-CONTEXT.md, is
Phase 14's debt triage.

---

*Phase: 11-controls-that-actually-enforce*
*Written: 2026-09-05, as part of plan 11-04*
