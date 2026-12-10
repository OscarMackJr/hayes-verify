---
phase: 81-demo5-contract-hardening
plan: 03
subsystem: demo5-report
tags: [demo5, report, citations, schema, CLD5-03, CLD5-04, CLGOV-01, D81-03, D81-06, D81-08, R80-40, R81-P1, R81-P3]
requires: [81-02]
provides:
  - "render_report raises only ReportRefused for a citation refusal (CR77-IN-03, D81-03)"
  - "one content digest formula via labels.content_digest (CR77-IN-02, D81-08)"
  - "RESULTS.schema.json $id names its file (IN-07, R81-P1)"
  - "load-bearing claim-form parity predicate (CR77-WR-04)"
  - "one-segment posix-root redaction pattern (CR77-IN-06)"
affects: []
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_report.py
    - tests/test_demo5_report.py
    - docs/demo5/RESULTS.schema.json
    - tests/test_demo5_results_schema.py
    - tests/test_demo5_citations.py
    - tests/demo5_report_support.py
    - tests/test_demo5_report_hygiene.py
decisions:
  - "Agent pick (not a ruling): CR77-IN-03 as a thin public render_report wrapping a private _render_report; fixed detail 'a citation was refused'"
  - "Agent pick (not a ruling): test_one_content_digest_formula uses an AST count plus function identity"
  - "Agent pick (not a ruling): posix-root pattern (?<![\\w#:/.~-])/[A-Za-z0-9._~-]+(?:/|\\b|$)"
  - "Agent pick (not a ruling): CR77-WR-04 additive; test_the_claim_form_is_demo0_reports byte-unchanged"
metrics:
  completed: 2026-12-09
  tasks: 3
  files: 7
---

# Phase 81 Plan 03: Report, schema and citations (CLD5-03) Summary

`render_report` now raises only `ReportRefused` for a citation refusal. It re-raises the `CitationRefused`'s own code
with the fixed detail `a citation was refused`. The report's retained re-verification uses `labels.content_digest`, so
demo5 src holds exactly one content digest formula, and `import hashlib` is gone from the report. The docstring no
longer counts the derivation names. The schema `$id` names `RESULTS.schema.json`, and the discovery-substring check is
now case-sensitive under R81-P1. Claim-form parity is a named predicate with an in-memory leg. The redaction detector
catches a one-segment POSIX path.

The phase's last verify set is green:
- demo5 set: `185 passed`;
- pin plus the three R81-P3 nodes: `4 passed`, no skip. The pin `6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16` / 68269 bytes holds;
- CLGOV-01 gates: `786 passed`, 0 failed.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | 0705200624 | fix(81-03): report docstring count, one content digest, CitationRefused re-raised as ReportRefused (CR77-IN-01, IN-02, IN-03; D81-03, D81-08) |
| 2 | aff6bb6292 | fix(81-03): $id names RESULTS.schema.json (R81-P1); load-bearing claim-form parity; one-segment posix path (IN-07, CR77-WR-04, CR77-IN-06) |
| 3 | (this commit) | docs(81-03): summary |

Before any edit, the plan sha256 `039901ad2e369ed8b5e3cf5bed1e08c8da1ecf897ee2c2a04420c9505ba41771` was verified.
BASE was `5b5ee32ef7a881133511c0eb0d90d5b8725fef4c` and PHASE_BASE was `22f7c56b04dc0ddc0cd3de172a254014834f8cfd`.

## Rulings applied (verbatim)

- **D81-03:** CR77-IN-03 works like this. `render_report` catches `CitationRefused` and re-raises `ReportRefused`,
  which carries the `CitationRefused`'s own `.code`. The detail never holds a path or a value, which is the existing
  `ReportRefused` contract. No new code is added.
- **D81-06:** The pin test is `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`. It
  runs: in the last plan's verify set, as R80-40 ruled; once more, at the end of the labels plan (81-02), as an early
  probe, so that a GI-05/IN-01 trip surfaces in the plan that caused it. The probe adds to R80-40 and does not change
  it. It is the D78-10 exclusion that is overridden, and only for that one test in those two places.
- **D81-08:** (excerpt) 81-03: report, schema and citations (CLD5-03). IN-07 `$id`; CR77-WR-04; CR77-IN-01;
  CR77-IN-02: `demo5_report` switches to `labels.content_digest`, and `test_one_content_digest_formula` is added here;
  CR77-IN-03; CR77-IN-06; the pin test runs in this plan's final verify set.
- **D81-09:** Every plan's verify set includes: `tests/test_demo5_purity.py`, with `CLOSURE_PINS` unchanged;
  `tests/test_lint_line_length_regression.py` (CLD5-04). The CLGOV-01 gates go in the verify set of every plan that
  adds a module or a test file. Under D81-10 no plan adds either. Each plan's threat model must still name these gates
  as the CLGOV-01 enforcement: `test_run_service_pins.py`, `test_run_service_crash_matrix.py`,
  `test_ems_v2_output_regen.py`, `test_demo0_component_discovery.py`, `test_suite_shard_partition.py`.
- **R80-40:** Selection "Phase 81 last verify (Recommended)", offered as "Run tests/test_demo5_real_render.py in Phase
  81's last verify set, overriding D78-10 for that file."
- **R81-P1:** Selection "Rename; drop .lower() (Recommended)". Effect: 81-03 renames `$id` and edits the assertion at
  :387-388 to a case-sensitive check that matches discovery. This is one forced assertion edit, and this ruling covers
  it.
- **R81-P3:** Selection "Add 3 nodes to 81-03 last set (Recommended)". Effect: 81-03's final verify set runs the pin
  plus the nodes at :529, :251 and :440. The :529 node reads the real store, read-only. No pin run is added after 81-01.

D81-04 was checked and not tripped. The only non-test caller, `scripts/demo5_real_render.py` `_REFUSALS`, already lists
both `ReportRefused` and `CitationRefused` and reports only `.code`. A `CITATION_*` code on a `ReportRefused` is
therefore unambiguous to it.

## Agent picks (not rulings)

- **CR77-IN-03 form:** agent pick (not a ruling).
  - The body is renamed to the private `_render_report` with the same keyword-only signature. Its only change is a
    one-line docstring; the body was not re-indented.
  - The public `render_report` calls it with every argument by keyword. It catches only `citations.CitationRefused`
    and raises `ReportRefused(exc.code, "a citation was refused") from exc`.
- **`test_one_content_digest_formula` form:** agent pick (not a ruling). It uses an AST count of
  `hashlib.sha256(...)` calls over `content_text` across `src/hayes_verify/demo5_*.py`, plus the identity
  `report.labels.content_digest is labels.content_digest`.
- **CR77-IN-06 pattern:** agent pick (not a ruling). The pattern is `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+(?:/|\b|$)`, and
  the name stays "posix root".
- **CR77-WR-04 form:** agent pick (not a ruling). It is additive: a module-level `_claim_form_parity()` and a new test.
  `test_the_claim_form_is_demo0_reports` is byte-unchanged, and only the module docstring bullet was reworded.
- **CLGOV-01 gates run although no file is added:** agent pick (not a ruling), as the plan states.
- **`NUMBER_WORDS` built from an explicit tuple with `# fmt: skip`:** agent pick (not a ruling). It replaces a
  `str.split()` form that ruff SIM905 flagged.

## Pre-registered vs observed

| Figure | Pre-registered | Observed |
|---|---|---|
| Collected at BASE | report 18, schema 10, citations 28, hygiene 11, trace 7, labels 30, read model 51, purity 14, line-length 8 | identical (`177 tests collected`) |
| Collected after Task 1 | report 21 | 21 |
| Collected after Task 2 | schema 11, citations 29, hygiene 12 | 11, 29, 12 |
| Task 1 verify | `36 passed` | `36 passed in 20.85s`, exit 0 |
| Task 2 verify | `111 passed` | `111 passed in 32.16s`, exit 0 |
| Set 1 (demo5) | `185 passed` | `185 passed in 153.65s (0:02:33)`, exit 0 |
| Set 2 (pin + R81-P3) | `4 passed`; 6f4cffb1..., 68269 B | `4 passed in 7.37s`, exit 0, no skip; all four nodes PASSED (`-rA`) |
| Set 3 (CLGOV-01) | exit 0, 0 failed | `786 passed in 622.66s (0:10:22)`, exit 0, 0 FAILED lines |
| `hashlib` uses in demo5_report.py at BASE | one | one (`_retained_digest_matches`) |
| `len(report.DERIVATION_NAMES)` | 14 | 14 |
| Candidate pattern over 78-RENDER-RECORD.md | 0, old and new | 0, old and new |
| Pattern probes | 5 caught, 6 clean | 5 caught, 6 clean |
| Closures | unchanged | closure one-liner `[]` |
| Porcelain | 266 | 266 after each commit |

## RED evidence and legs

- **Task 1 RED** (`3 failed, 18 passed`), all real assertion failures:
  - `test_the_report_docstring_does_not_miscount_derivations`: `AssertionError: assert ['miscount 12... word twelve'] == []`;
  - `test_one_content_digest_formula`: `assert 2 == 1` (the labels formula plus the report's);
  - `test_render_report_raises_only_report_refused`: `assert <class '...CitationRefused'> is <class '...ReportRefused'>`.
- **Task 1 legs:**
  - The planted docstring "the twelve names of `DERIVATION_NAMES`" gives 2 problems for count 14, and the `fourteen`
    form gives `[]`.
  - A planted second formula makes the count `2`.
  - Disarm: with the in-memory raiser on `citations.resolve_store_citation`, `report._render_report` raises
    `CitationRefused` and only the public wrapper translates it. After `monkeypatch.undo()` the render equals the
    fixture text.
  - Contrast: a one-character change to the terminal `manifest_sha256` still raises `ReadModelRefused`.
- **Task 2 RED** (`2 failed, 50 passed`):
  - `test_the_results_schema_id_names_its_file`: `assert ['the schema id does not name its file'] == []`;
  - `test_a_one_segment_posix_path_is_caught`: `AssertionError: (' /tmp', [])`.
- **Parity leg (CR77-WR-04):** the test passes at once by design. `_claim_form_parity()` is True, then False inside
  `pytest.MonkeyPatch.context() as mp` with the `X` plant, then True after.
- **Posix leg:** with `support.ABSOLUTE_PATH_PATTERNS` set in memory to the BASE two-segment pattern, the `" /tmp"`
  plant has no posix-root problem. After `monkeypatch.undo()` it has one again. All 7 fixture renders read `[]`.

## Governance

- `GOV_DIFF=0` over CLAUDE.md, .gitignore, pyproject.toml, tests/suite_shards.json and tests/suite_estimates.json.
- `git diff --name-status BASE HEAD -- src tests docs scripts` lists 7 `M` rows, which are the plan's files less this
  SUMMARY.
- `git diff --name-status PHASE_BASE HEAD -- src tests docs scripts` lists exactly the eleven expected `M` rows and no
  `A` row (D81-10).
- `tests/test_demo5_real_render.py`, its pins and the Phase 78 render record are unchanged.
- No import was added to demo5 src; the only import change is `-import hashlib`. No `re.compile` was added (all five
  demo5 modules: 0).
- Ruff on the edited Python files: `All checks passed!`.
- Task 2's removed-line audit shows only three lines: the `.lower()` line, the old citations docstring line and the old
  posix-root pattern line. The rebinding grep printed `0`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched. No tracking helper was called and no requirement was ticked.

## Deviations from Plan

**1. [Rule 1 - own-change lint] The first Task 1 verify run failed the line-length gate (`1 failed, 35 passed`)**
- **Cause:** my edited D77-03 docstring sentence ran to 113 characters, and ruff also flagged SIM905 on the new
  `NUMBER_WORDS` split.
- **Fix:** I reflowed the paragraph and replaced the split with an explicit tuple, both before the commit.
- **Result:** the re-run gave `36 passed`. Nothing was committed in between.

No other deviations. All source and test text was written with the Edit/Write tools, and no heredoc was used.

## Known Stubs

None.

## Self-Check: PASSED

- The commits 0705200624 and aff6bb6292 are on HEAD's history.
- The seven modified files are as listed. All three set outputs are in the scratch directory as
  `81-03-set{1,2,3}.txt`/`.exit`.
