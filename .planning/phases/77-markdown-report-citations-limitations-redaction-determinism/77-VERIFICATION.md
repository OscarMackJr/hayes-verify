---
phase: 77-markdown-report-citations-limitations-redaction-determinism
verified: 2026-12-08T00:00:00Z
status: passed
score: 5/5 roadmap success criteria verified (SC1-SC5); 7/7 requirement ids satisfied (D5SCH-02 Markdown clause only, its schema clause was Phase 76's)
overrides_applied: 0
regression_scope: partial (full sharded suite not run; agent pick under short route Q4, Phase 76 precedent)
---

# Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism Verification Report

**Phase Goal:** The Markdown report renders from the read model. It contains an executive summary (counts per ruled
category and per evidence origin, no percentages), one section per category, control detail with the support and
applicability dimensions, the evidence and provenance trace, and limitations. Every printed value is a citation that
re-resolves to its source.
**Verified:** 2026-12-08, at HEAD c12e98aa00 (phase commits 8bfae9a077 .. c12e98aa00, with ruling commit 8c29b0b30b).
**Status:** passed, with partial regression scope and the advisories below disclosed.
**Re-verification:** No. This is the first verification; no earlier 77-VERIFICATION.md existed.

Method. The SUMMARY files were not used as evidence. I read `src/hayes_verify/demo5_report.py`, `demo5_citations.py`,
the `demo5_labels.py` diff, `tests/demo5_report_support.py` and `tests/demo5_run_fixtures.py`. I then built every
fixture render myself into a scratch directory, with my own scripts, and probed values and plants in memory
(`probe.py`, `probe2.py`, `probe3.py`, `threats.py` under
`C:/Users/OMack/AppData/Local/Temp/claude/s/223857954312/scratchpad/77v/`). The ruled limitation sentences in my
probe were typed from 77-CONTEXT.md D77-05/06/08 and checked against 77-DISCUSSION-LOG.md rows 56, 64, 72 and 88,
not taken from the src constants. All Python ran as `./.venv/Scripts/python.exe`; the import came from this
worktree (`hayes_verify from: C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`). A python process count
of 0 was confirmed before each run.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1 / D5RPT-01: every required section is present in every fixture render. | VERIFIED | My own build of all six renders (plain, retained, retained_matching, partial, blocked, failed). In each, `# Run report`, `## Run`, `## Executive summary`, the seven category headings in `semantics.load_table()['categories']` order (unassessed, unsupported, unresolved, blocked, failed, criterion matched, no category), `## Control detail` with 21 `### Control ` headings, `## Limitations` and `### From the run record` are present and in order. Empty sections say `No controls in this category.` (plain 4, retained 3, retained_matching 3, partial 4, blocked 6, failed 6). The summary prints all 7 category counts and all 4 origin counts, zeros included. The support dimension (category, condition codes, unresolved_condition) and the applicability dimension (applicability_source, authority_gap_reason, input_problem) are printed per R77-P1. A membership probe (`probe3.py`) found every control listed under exactly the section of its cited `derive:category`, 21/21 in all six renders, 0 misplaced. Named test `test_every_fixture_render_has_every_section` exists and passes, with others below. |
| 2 | SC2 / D5TRACE-01, D5TRACE-02: the checker returns `[]`, a planted drift is caught, every cited evidence record shows id, digest, origin and source class, and the digest is re-verified when the retained set is supplied. | VERIFIED | `claim_mismatches` returned `[]` on all six renders (451 claims each for the SEALED runs, 205 blocked, 208 failed) and on the retained run rendered without its set. No digit stands outside a claim in any render. My own plants were each caught: an origin count (999), `derive:control_count` (20), an evidence `content_sha256` (zeros), a control_result outcome (`"FAIL"`), a store-byte change (terminal `reason_code`), a `..` pointer, and an unknown derivation name. Evidence rows: 24 per SEALED render, each with `evidence_record_id` and `content_sha256` (store pointers into `package.json cited_records`), `derive:record_origin/<control>/<m>` and `derive:source_class/<id>`. Re-verification states: retained 3 and partial 1 `re-verified against the retained set`; the retained run without its set shows 3 `not re-verified: retained set not supplied` and 0 re-verified. Fail-closed: I rewrote EV-0017's cited digest on EMS-CTRL-033 and recomputed `terminal.package_sha256`. `build_results` accepted it, and `render_report` refused it `REPORT_RETAINED_DIGEST_DIFFERS`. The only raiser of that code is `_reverify` (`demo5_report.py:278-305`), called before any text is built (`:378`). |
| 3 | SC3 / D5LIM-01: the limitations section always carries the four required statements. | VERIFIED | In all six renders, D77-05 (not promoted), D77-06 (keyless chain) and D77-08 (artifact presence, phrase plus reason) appear verbatim, as typed from the ruling. The D77-07 sentence matches the ruled template with N, a, b, c and d each a cited `derive:` claim. Values: plain 21/17/0/0/4, retained and retained_matching 21/14/2/1/4 (the v6.7 split), partial 21/16/0/1/4, blocked and failed 21/0/0/0/0 (AP77-03, see Info I-2). The four statements are in order, and `### From the run record` follows with the fixture statement and every `known_limitations[i]` (2 of 2) cited. |
| 4 | SC4 / D5RED-01, D5DET-01: redaction passes, a planted absolute path, store root and token shape are each caught, and two renders of the same inputs are byte-identical. | VERIFIED | `redaction_problems` was clean on all six renders against both the store root and my scratch base directory, and neither base path appears in any render in any case. Plants caught: `C:\Users\x\y`, `/home/user/x`, the store root's posix form, and a run-time-built `ghp_` + 36-char token. Token patterns are imported from `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS` and `test_aa4_suite_credential_sweep` (`demo5_report_support.py:30-31`), not retyped. Determinism: each render re-rendered byte-identical. Two independent fixture builds in separate directories gave byte-identical renders for all six. No carriage return appears. The hash-seed and counter-stand-in legs are covered by named tests that pass (below). `demo5_report` imports only `hashlib`, `json`, `collections.abc`, `typing` and the demo5 modules; there is no clock or environment read. |
| 5 | SC5 / D5SCH-02 (Markdown clause, R76-P4): no percentage next to an outcome or category word, and a planted control is caught. | VERIFIED | No `%` character appears in any render. `percent_problems` (imported from `tests/test_demo5_results_schema.py`) returned `[]` on all six. My plants `criterion matched 48%` and `PASS 50%` were each caught. No render contains "compliant". |

**Score:** 5/5 success criteria verified.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo5_citations.py` | claim form, citation grammar, closed-set store resolution | VERIFIED | 199 lines. `CLAIM_PATTERN_TEXT` held as text per R77-E1. `store_citation` admits only `SVC-[0-9a-f]{64}` and fixed file names. `resolve_store_citation` resolves only keys of the caller's map, through `_record_bytes`. Wired into demo5_report. |
| `src/hayes_verify/demo5_report.py` | `render_report`, the registry, the ruled constants, `claim_mismatches` | VERIFIED | 633 lines. Calls `read_model.build_results` (:243), `citations.resolve_store_citation` (:398, :626), `labels.cited_record_origins` (:257) and `_retained_digest_matches` (:301). |
| `src/hayes_verify/demo5_labels.py` (`cited_record_origins`) | per-record origin over the existing rule | VERIFIED | The diff is a pure refactor: `_kinds_over` and `_fixture_kinds` are extracted, `_origins_over` and `evidence_origins` keep their behaviour, and `cited_record_origins` folds the same per-entry kinds. |
| `tests/demo5_report_support.py` | six fixture renders, store map via `run_service_store` readers, `redaction_problems` | VERIFIED | `store.read_run` / `read_sealed_files` (:92-93); store map asserted equal to the in-memory map (:152). |
| `tests/test_demo5_citations.py`, `test_demo5_report.py`, `test_demo5_report_trace.py`, `test_demo5_report_hygiene.py` | named tests | VERIFIED | All 30 must-have test names exist (grep). All four files are in `tests/suite_shards.json` (lines 10, 15-17). |
| `.planning/v7.0-CLEANUP-LIST.md` | 17 carried rows (D77-15..17) | VERIFIED | 17 rows: IN-01..07, GI-01..07, GW-01, GW-02, DEMO0-TIMEOUT. The last names `demo0_summary.py:1181 _run_walk_git`. 76-REVIEW.md sha256 is `94e451160a14...` and 76-REVIEW-GAPS.md is `6325ab0a0afd...`, both byte-unchanged as required. |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| `render_report` | `demo5_read_model.build_results` | `_derivations` (:243); its refusals propagate | WIRED |
| `claim_mismatches` | `demo5_citations.resolve_store_citation` | store claims (:626); derive claims re-run `_derivations` over `run_inputs(records)` (:601) | WIRED |
| `_derivations` | `demo5_labels.cited_record_origins` | :257 | WIRED |
| `render_report` | `_retained_digest_matches` | `_reverify` at :378, before any text is built | WIRED (plant refused) |
| `resolve_store_citation` | `_record_bytes` | module-global call at :192 | WIRED |
| `demo5_report_support.redaction_problems` | `_KEY_MATERIAL_PATTERNS` | import at :30 | WIRED |
| `test_demo5_report_hygiene` | `percent_problems` | import | WIRED |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| Rendered report | rows, counts, origins | `build_results` over the run records the run service wrote and the store readers read back | Yes: the counts match measured splits (14/2/1/4 retained) | FLOWING |
| Checker | store values | the store-relative map read from the fixture store root through `run_service_store` | Yes | FLOWING |

### Behavioral Spot-Checks and Test Run

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase 77 test files | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_citations.py tests/test_demo5_report.py tests/test_demo5_report_trace.py tests/test_demo5_report_hygiene.py tests/test_demo5_labels.py tests/test_demo5_purity.py` (backgrounded; pytest's own summary read) | `103 passed in 18.84s`, exit 0 | PASS |
| Render, plant and drift probe | `probe.py` | all checks OK except two expectations of mine that were wrong (N = a+b+c+d on blocked/failed; see Info I-2) | PASS |
| Membership probe | `probe3.py` | 0 misplaced in all six | PASS |
| Threat-model rows (CLAUDE.md rule) | `threats.py`, every row of each plan's last `<threat_model>` block | 16 + 22 + 17 + 16 = 71 rows; every cited `test_*` name exists in `tests/`; no `mitigate` row lacks a named check | PASS |

### Probe Execution

Step 7c: no `scripts/*/tests/probe-*.sh` is declared or relevant to this phase. SKIPPED.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| D5RPT-01 | 77-02, 77-03 | SATISFIED | Truth 1 |
| D5TRACE-01 | 77-01, 77-02, 77-03 | SATISFIED | Truth 2 |
| D5TRACE-02 | 77-03 | SATISFIED | Truth 2 |
| D5LIM-01 | 77-02 | SATISFIED | Truth 3 |
| D5RED-01 | 77-04 | SATISFIED | Truth 4 |
| D5DET-01 | 77-04 | SATISFIED | Truth 4 |
| D5SCH-02 (Markdown clause) | 77-04 | SATISFIED | Truth 5; the schema clause was verified in Phase 76 |

REQUIREMENTS.md maps exactly these seven ids to Phase 77 (lines 163, 170-175). No orphaned id. All boxes are still
unticked; tracking is by hand, and this report does not edit REQUIREMENTS.md, ROADMAP.md or STATE.md.

### Regression Scope (partial, disclosed)

The full sharded suite (~5.5 h) was **not** run for Phase 77. This was the orchestrator's agent pick under the short
route Q4, on the Phase 76 precedent. The evidence I read from the raw outputs under
`C:/Users/OMack/AppData/Local/Temp/claude/s/223857954312/scratchpad/770{1,2,3,4}/`:
- per-plan verify sets: `866 passed in 422.30s` (77-01), `886 passed in 301.25s` (77-02), `895 passed in 311.04s`
  (77-03), `906 passed in 330.34s` (77-04), each `.exit` 0;
- demo0 after-runs: `3 failed, 1148 passed` (77-01), `3 failed, 1148 passed` (77-02), `4 failed, 1147 passed`
  (77-03). The 3 are the baseline ids; 77-03's fourth is the tolerated terminal-determinism id, by TimeoutExpired
  (D77-16);
- 77-04 changed no src file (`git diff --stat 8bfae9a077~1 HEAD -- src` shows only demo5_citations, demo5_labels and
  demo5_report, from 77-01..03).

Cross-shard effects, such as the crash-matrix name lists or whole-repo walkers, are therefore not verified by this
phase.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| phase src/tests | - | TBD / FIXME / XXX / TODO / HACK | none found | The only `PLACEHOLDER` hits are the ruled origin constant `ORIGIN_PLACEHOLDER`. |
| `src/hayes_verify/demo5_report.py` | 34 | Docstring says "the twelve names of `DERIVATION_NAMES`"; the set has 14, since 77-03 added `record_origin` and `source_class` | Info (I-1) | Stale prose only |
| `src/hayes_verify/demo5_report.py` | 587-633 | `claim_mismatches` checks only that each **claim** re-resolves. It is blind to structural text that is not a claim. In my probe (`probe2.py`), each of these returned `[]`: (A) the retained-without-set render with `not re-verified: ...` replaced by `re-verified against the retained set`; (B) a control row moved from `## Failed` to `## Criterion matched`; (C) the ruled keyless-chain sentence altered; (D) every condition-code line deleted. | Warning (advisory, W-1) | Not a goal failure. SC2 asks for the checker over claims, and a drift in a value is caught. The renderer derives placement and states from the same rows, and probe3 found placement correct in every fixture. Named renderer-side tests cover C and D (`test_the_limitations_carry_the_four_ruled_statements`, `test_the_support_and_applicability_dimensions_are_cited`). But no checker or test re-derives section membership or the re-verification state from a given text. Phase 78 checks a real render written to disk. If it relies on `claim_mismatches` alone, a post-render edit of a state or placement would pass. Suggest a cleanup-list row, or having Phase 78 also run the section, limitation and membership checks over the real text. |

### Info

- **I-1:** the stale "twelve names" docstring count (above).
- **I-2:** on BLOCKED and FAILED runs the D77-07 sentence reads "Of 21 controls, 0 ... 0 ... 0 ... and 0 are
  supplied placeholders". N therefore does not equal a+b+c+d there. This is agent pick AP77-03 (77-PLANNING-RULINGS.md):
  the ruled wording is unchanged and the zeros are accurate, because no control was evaluated, so no origin is
  assigned. It is noted because a reader may expect the four to sum to N.
- **R77-E1** (developer ruling): the claim pattern is held as text, `CLAIM_PATTERN_TEXT`, and used through
  `re.finditer`. Confirmed at `demo5_citations.py:48` and `:65`. The purity pin was not widened.

### Human Verification Required

None. Every success criterion is checkable by fixture test and code inspection, and was checked that way.

### Gaps Summary

No blocking gaps. All five roadmap success criteria hold against my own fixture renders and plants, and all seven
requirement ids are satisfied. Disclosed for the record:
- the regression scope is partial (full suite not run);
- advisory W-1: the claim checker does not cover structural text (re-verification state, section placement), which
  matters if Phase 78 relies on it alone over a written file;
- Info I-1 and I-2.

---

_Verified: 2026-12-08_
_Verifier: Claude (gsd-verifier)_
