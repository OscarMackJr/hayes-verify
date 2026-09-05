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
