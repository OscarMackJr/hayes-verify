---
phase: 81-demo5-contract-hardening
verified: 2026-12-09T23:00:00Z
status: passed
score: 18/18 must-haves verified (4/4 roadmap SCs, 14/14 FIX rows)
overrides_applied: 0
warnings_carried:
  - "CR81-WR-03 / GI-02: the committed load-bearing leg covers only the repeat branch and does not show the before-lookup order; the named test does discriminate every branch and the order (verifier in-memory probe). Requirement met; leg narrower than its purpose."
  - "CR81-WR-04 / CR77-WR-04: the leg binds a test-local predicate copy, not test_the_claim_form_is_demo0_reports; the vacuous plant at test_demo5_citations.py:55-57 remains. Requirement met at its letter."
  - "CR81-WR-01: json RecursionError (deep nesting) is still an uncoded parse failure; not one of the nine ruled plants."
  - "CR81-WR-02: a corrupt packaged schema is reported READ_RECORDS_UNREADABLE (misattributed)."
  - "CR81-WR-05 / CR81-IN-04: posix-root pattern false negatives and false positives; real and fixture renders clean today."
  - "W2 GI-01 scope disclosure (81-01): full shape coverage not claimed; CR81-IN-02 adds the retained pair to that residue."
---

# Phase 81: demo5 Contract Hardening Verification Report

**Phase Goal:** The demo5 read model, labels, report, results schema and citations refuse malformed or unbound input
with a code. Each FIX row (IN-01, IN-02/GI-01, IN-03, IN-04; IN-05/GI-06; IN-07 `$id`, GI-02, GI-05, GI-07(b);
CR77-WR-04, CR77-IN-01/02/03/06) is closed with its named test. The real render's pinned bytes stay unchanged.
**Verified:** 2026-12-09
**Status:** passed (with carried warnings, none a BLOCKER)
**Re-verification:** No, initial verification

## Orchestrator facts, checked

| Fact | Checked by | Result |
|---|---|---|
| PHASE_BASE 22f7c56b04; 12 phase commits | `git log --oneline 22f7c56b04..HEAD`; each hash found in `git rev-list HEAD` | Confirmed, all 12 present, in the stated order |
| `git diff --name-status 22f7c56b04 HEAD`: A rows only for planning files, 11 M rows | Run by the verifier | Confirmed: 5 A rows (3 SUMMARYs, EXECUTION-RULINGS, REVIEW), 11 M rows (3 src, 7 tests, `docs/demo5/RESULTS.schema.json`). No A row under src or tests |
| Porcelain 266 | `git status --porcelain \| wc -l` before and after the verifier's own run | 266 both times |
| 81-03 set1 `185 passed`, set2 `4 passed`, set3 `786 passed`, each exit 0 | Read `C:/temp/v71-p81/81-03-set{1,2,3}.txt` and `.exit` | Confirmed. set2 lists the pin plus the three R81-P3 nodes as PASSED. set3 prints two `RED row_binding/chain_shape AssertionError` lines from mutant legs, but its summary is `786 passed`, exit 0. The set output does not echo its command line; the set3 file list is taken from 81-03-PLAN.md:338 |
| 81-02 pin probe `1 passed` | `C:/temp/v71-p81/81-02-probe.txt`, `.exit` | `1 passed in 1.29s`, exit 0 |
| R81-E1, R81-E2 recorded verbatim | 81-EXECUTION-RULINGS.md | Present, with question, options, selection and effect |

## Goal Achievement

### Roadmap Success Criteria

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| SC1 | Each named test in CLD5-01..03 exists and passes, each has a load-bearing leg, and in-memory tests have in-memory disarm legs (CLD5-01..03) | VERIFIED (2 warnings) | All 14 named tests exist (table below). The verifier ran the demo5 files as one process: `183 passed in 27.77s`, exit 0 (= set1's 185 less the two consumption-sweep nodes). Every disarm leg uses the `monkeypatch` def parameter or `pytest.MonkeyPatch.context()`; nothing is disarmed on disk. Warnings: GI-02 leg (CR81-WR-03) and CR77-WR-04 leg (CR81-WR-04), judged below |
| SC2 | `tests/test_demo5_purity.py` (CLOSURE_PINS unchanged) and `tests/test_lint_line_length_regression.py` pass in every plan's verify set (CLD5-04) | VERIFIED | Both files are in the 81-01 (81-01-PLAN.md:311), 81-02 (:274) and 81-03 set1 commands; outputs `75 passed`, `112 passed`, `185 passed`, all exit 0. `git diff 22f7c56b04 HEAD -- tests/test_demo5_purity.py tests/test_lint_line_length_regression.py` is empty. Verifier re-run: green. Only import added to demo5 src is stdlib `import re`; `demo5_report` dropped `import hashlib`. `re.compile` count in `src/hayes_verify/demo5_*.py`: 0 in all five |
| SC3 | `test_the_real_render_matches_the_pinned_sha256` passes in Phase 81's last verify set (R80-40) | VERIFIED | 81-03 set2: PASSED, with the three R81-P3 nodes, exit 0, no skip. Early probe after 81-02 also `1 passed`. `tests/test_demo5_real_render.py` unchanged over the phase. Not re-run by the verifier, as instructed |
| SC4 | The five CLGOV-01 gates pass in every plan that adds a module or test file; CLAUDE.md and `.gitignore` unchanged (CLGOV-01) | VERIFIED | No plan adds a module or test file (no A row under src/tests). The gates plus `test_claude_md_is_unchanged_over_committed_trees` ran anyway in 81-03 set3: `786 passed`, exit 0. `git diff --quiet 22f7c56b04 HEAD -- CLAUDE.md .gitignore` exit 0; working tree vs HEAD also quiet. pyproject.toml and both shard files also unchanged. No `run_service_*` file touched |

### FIX rows: named test, assertion and leg

| Row | Named test | What it asserts (read in code) | Load-bearing leg | Status |
|---|---|---|---|---|
| IN-02 / GI-01 | `test_demo5_read_model.py::test_malformed_inputs_refuse_with_a_code` (:1482) | Parametrised over all nine ruled plants: `provenance_null`, `bad_json_byte`, `control_result` `{}`/`[]`/`0`/`"x"`, `condition_codes_dict`, `label_not_str`, `manifest_without_fixture_digest` (the missing-field case). Asserts `type is ReadModelRefused`, code `READ_RECORDS_UNREADABLE`, and the detail is a string constant of the module source | `test_the_unreadable_rules_are_load_bearing` (:1494): three in-memory disarms (`_loads`, `_records_shape_problem`, `_package_outcome`), each shown to give an uncoded ValueError/AttributeError/KeyError, then refused again after `undo()` | VERIFIED |
| GI-02 | `::test_a_null_or_repeated_condition_code_is_refused_before_lookup` (:1523) | Five plants (`[.., None]`, `[None]`, `[.., 7]`, lowercase, repeat) refused UNREADABLE, and recorders on `_category_qualifier` and `_resolve_condition_codes` never receive the planted list. Positive control proves the recorders are wired. Pattern pinned equal to `run_service_terminal.CONDITION_CODE_PATTERN` | `::test_the_condition_code_shape_rule_is_load_bearing` (:1557): repeat only. See the CR81-WR-03 judgement below | VERIFIED (warning) |
| IN-03 | `::test_the_overrides_are_private_or_checked` (:1600) | No public `table`/`schema`; `_table`/`_schema` keyword-only, default None; predicate plant. The `:520` call is now `_schema=tightened` (test file :523) | Predicate plant `[*names, "table"]` gives one problem | VERIFIED |
| IN-04 | `::test_a_retained_set_for_a_non_sealed_run_is_refused` (:1612) | `failed` and `blocked` runs with the retained set are refused `READ_RECORDS_NOT_BOUND`; message has no `\` and no `:/` | `::test_the_non_sealed_retained_set_rule_is_load_bearing`: disarmed `_retained_set_bound`, the FAILED run builds; restored, refused | VERIFIED |
| GI-07(b) | `::test_build_results_documents_the_shadowed_not_bound_code` (:1641) | Docstring names both codes and "shadow" (present in src) | BASE docstring plant gives three problems | VERIFIED |
| IN-01 | `test_demo5_labels.py::test_a_retained_index_for_another_materialised_manifest_is_refused` (:1278) | Over the retained and partial runs: a one-character-changed and a **missing** `materialised_manifest_sha256` are refused `ORIGIN_RETAINED_NOT_BOUND`; no digest in the message | `::test_the_materialised_manifest_binding_is_load_bearing` (:1300): in-memory stand-in for `_index_names_the_materialised_manifest`; plant then returns the unplanted origins; restored, refused | VERIFIED |
| IN-05 / GI-06 | `::test_a_control_id_prefix_is_not_a_match` (:1321) | `EMS-CTRL-0301` and `EMS-CTRL-030` + U+0663 in **both** `placeholder_label_problems` and `placeholders_the_label_omits`; a positive control; an all-non-ASCII-digit id names nothing | In-memory: `_CONTROL_ID_PATTERN` set to BASE `EMS-CTRL-\d{3}` makes the 0301 plant read clean; restored, the omission returns | VERIFIED |
| GI-05 | `::test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused` (:1375) | Plain (null `retained_set_sha256`) and retained runs: a changed non-fetched cited digest is refused `ORIGIN_RECORD_UNKNOWN`; record id in message, no digest; `content_digest` formula pinned | `::test_the_non_fetched_digest_rule_is_load_bearing`: `_non_fetched_digest_differs` stand-in returns False, EMS-CTRL-033 reads synthetic fixture; restored, refused | VERIFIED |
| IN-07 `$id` | `test_demo5_results_schema.py::test_the_results_schema_id_names_its_file` (:578) | `$id` last segment equals `RESULTS.schema.json`; the schema file now has `.../demo5/RESULTS.schema.json` | BASE id plant gives one problem. No other tree reference to `READ_MODEL.schema` except that plant | VERIFIED |
| CR77-WR-04 | `test_demo5_citations.py::test_the_claim_form_parity_is_load_bearing` (:200) | `_claim_form_parity()` True, False inside `pytest.MonkeyPatch.context()` with the `X` plant, True after. Never on disk | The test is its own leg. See CR81-WR-04 below | VERIFIED (warning) |
| CR77-IN-01 | `test_demo5_report.py::test_the_report_docstring_does_not_miscount_derivations` (:687) | No number on a `DERIVATION_NAMES` line differs from `len(DERIVATION_NAMES)`; no "twelve" | Planted "twelve" line gives 2 problems; "fourteen" gives none | VERIFIED |
| CR77-IN-02 | `::test_one_content_digest_formula` (:721) | AST count of `hashlib.sha256(..content_text..)` over `src/hayes_verify/demo5_*.py` is 1; `report.labels.content_digest is labels.content_digest`; report has no `hashlib` | Planted second formula counts 2 | VERIFIED |
| CR77-IN-03 | `::test_render_report_raises_only_report_refused` (:739) | In-memory raiser on `citations.resolve_store_citation`: `type is ReportRefused`, own code, exact fixed detail, `__cause__` is CitationRefused; contrast: ReadModelRefused still propagates as itself | `_render_report` still raises CitationRefused under the same raiser; after `undo()` the render equals the fixture text | VERIFIED |
| CR77-IN-06 | `test_demo5_report_hygiene.py::test_a_one_segment_posix_path_is_caught` (:156) | `" /tmp"`, `"\n/tmp"`, `" (/srv)"` flagged; URL, store citation, `derive:` and three limit lines clean; all 7 fixture renders read `[]` | In-memory: BASE two-segment pattern misses `" /tmp"`; restored, caught | VERIFIED |

**Score:** 18/18 (4 SCs + 14 FIX rows).

### Judgement on CR81-WR-03 (GI-02 leg), stated plainly

**CR81-WR-03 does not leave CLD5-01's GI-02 requirement or SC1 unmet. It is a WARNING, not a BLOCKER.**

- The requirement names `test_a_null_or_repeated_condition_code_is_refused_before_lookup`. That test covers all five
  branches (null, non-str, pattern mismatch, repeat, null-only list). It asserts the refusal code and, through
  recorders, that no lookup received the planted list. Its positive control shows the recorders fire on real codes.
- The verifier checked whether that test discriminates, with an in-memory probe (scratch script, no repository file
  touched). `_condition_code_problem` was disarmed through `pytest.MonkeyPatch` over the five plants. Result:
  - with the rule armed, all five plants are refused `READ_RECORDS_UNREADABLE` and `lookup_reached=False`;
  - with the rule disarmed, four plants raise `UnknownToken: SEMANTICS_UNKNOWN_TOKEN`, the repeat plant gives
    `READ_OUTPUT_INVALID`, and **all five give `lookup_reached=True`**.

  So both assertions of the named test (the type and code, and that no lookup saw the list) would turn red for
  every branch. Deleting a branch would fail them, and so would moving the check after the lookup. The rule,
  including its before-lookup order, is guarded by an executable check.
- SC1 asks that each named test "has a load-bearing leg", in memory. `test_the_condition_code_shape_rule_is_load_bearing`
  is in memory, disarms the whole rule, and flips the outcome from UNREADABLE to READ_OUTPUT_INVALID and back. It is
  load-bearing at the level of the rule.
- What it does **not** do, as CR81-WR-03 says, is show the order property or the four branches that have no
  downstream net. That evidence now comes from this verifier's scratch probe, not from a committed leg. A mutant that
  keeps only the repeat branch passes the leg but fails the named test. The suite catches it; the leg alone does
  not. The fix CR81-WR-03 proposes (a leg over `[.., 7]` and a lowercase code with a recorder assertion) would put
  that evidence in the tree. It needs a disposition: fix in a later phase, or accept.

### Ruled test edits stay inside their rulings

Taken from `git diff -U0 22f7c56b04 HEAD` removed lines in every modified test file:

| Ruling | Removed lines observed | Within stated effect? |
|---|---|---|
| R81-E1 (lowercase trailing-code leg only) | `test_demo5_read_model.py` :555 `pytest.raises(semantics.UnknownToken)` and :557-559 (type, code, `.key` asserts); replaced by `ReadModelRefused` / `READ_RECORDS_UNREADABLE`. The first (NOT_A_RULED_CODE) leg is unchanged | Yes. The `.key` assert is dropped because ReadModelRefused has no key; disclosed in 81-01 Deviation 1 |
| D81-07 (planned, not a STOP) | :520 `schema=tightened` changed to `_schema=tightened` | Yes |
| R81-E2 (Plant 1 inputs only) | `test_demo5_labels.py` :677 only; a deep-copied index is rebound to `fixture_corpus_sha256(planted)`; asserted code stays `ORIGIN_RETAINED_DISAGREES`; Plant 2 untouched | Yes |
| R81-P2 (`nulled` leg, its comment, labels docstring) | :820 comment line, :836 `nulled = ...`, :838-839 loop; now `ORIGIN_RECORD_UNKNOWN`. `digest_only` and `flipped` legs untouched. `demo5_labels.py` docstring :41-48 updated, citing R81-P2 | Yes |
| R81-P1 (one assertion edit) | `test_demo5_results_schema.py` :387 `.lower()` dropped | Yes |
| (no ruling needed) | `test_demo5_citations.py` docstring line 6 reworded (CR77-WR-04 said it overstated); `demo5_report_support.py` posix-root pattern (the CR77-IN-06 fix itself) | Not an assertion edit. Listed in 81-03's removed-line audit |

No other removed line exists in any test file.

### Requirements Coverage

| Requirement | Source plan | Status | Evidence |
|---|---|---|---|
| CLD5-01 | 81-01 | SATISFIED | IN-02/GI-01, GI-02, IN-03, IN-04, GI-07(b) rows above |
| CLD5-02 | 81-02 | SATISFIED | IN-01, IN-05/GI-06, GI-05 rows above; R81-E2/R81-P2 edits in scope |
| CLD5-03 | 81-03 | SATISFIED | IN-07, CR77-WR-04, CR77-IN-01/02/03/06 rows above |
| CLD5-04 | 81-01, 81-02, 81-03 | SATISFIED | SC2, SC3; pin 6f4cffb1.../68269 B held in the probe and set2 |
| CLGOV-01 | 81-01, 81-02, 81-03 | SATISFIED | SC4; no A row; CLAUDE.md, .gitignore, pyproject, shard files unchanged; set3 green |

REQUIREMENTS.md:316-320 maps exactly these five IDs to Phase 81, and every plan's `requirements:` field accounts for
them. No orphaned ID. Nothing was ticked by the verifier.

### Threat-model audit (CLAUDE.md rule)

The verifier parsed the last `<threat_model>` block of each plan and read every row (T-81-01..12, -20..30, -40..51).
Every `mitigate` row names a test node, a command with its assertion, or the D81-05 human gate. T-81-12 is `accept`
with a rationale (R81-P3). The verifier's fast run and the 81-03 sets cover each named test node.

### Anti-Patterns

| File | Pattern | Severity | Note |
|---|---|---|---|
| Added lines across src/tests/docs | TBD/FIXME/XXX/TODO/HACK/placeholder | none found | Debt-marker gate clean |
| `src/hayes_verify/demo5_read_model.py:39` | Stale docstring: R043 "still refuses a code its pattern rejects" | Info (CR81-IN-03) | Contradicts the R81-E1 consequence stated at :80-86 |

### Behavioural spot-checks

| Behaviour | Command | Result | Status |
|---|---|---|---|
| demo5 fast files plus purity and line-length | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over read_model, labels, report, report_trace, citations, results_schema, report_hygiene, purity, line-length (one background process, process check 0 before) | `183 passed in 27.77s`, exit 0 (read from file, not piped) | PASS |
| GI-02 disarm discriminates every branch and the order | Scratch in-memory probe `gi02_probe.py` (venv python, `pytest.MonkeyPatch`, fixture run under the scratchpad) | Disarmed: 5/5 plants reach a lookup; armed: 0/5 | PASS |
| Real render pin | not re-run (instructed); 81-03 set2 cited | `4 passed` | PASS (cited) |
| CLGOV-01 slow gates | not re-run (instructed); 81-03 set3 cited | `786 passed` | PASS (cited) |

Probe execution: no `scripts/*/tests/probe-*.sh` is declared by the phase. Step 7c does not apply.

## Disclosures carried forward from the SUMMARYs (none dropped)

**81-01**
- **W2 GI-01 scope disclosure (plan-checker W2):** the shape check is the minimal set the nine plants and existing
  uses need. Other malformed shapes may still raise uncoded errors, for example:
  - event keys other than `entered_state`/`run_id`;
  - package-control keys;
  - terminal keys other than the two named (`terminal_state` is read unchecked at the IN-04 check);
  - accounting-row keys.

  Full shape coverage is not claimed. CR81-IN-02 adds that the retained pair's shapes are not checked either.
- Agent picks (not rulings):
  - explicit module-global check helpers, no blanket catch;
  - the pattern held as a text constant with `re.fullmatch`;
  - fixed refusal details;
  - the minimal shape set;
  - the GI-02 leg expecting `READ_OUTPUT_INVALID`.
- Deviation 1: R81-E1 leg amended, so `removed=4`/`5` instead of 0/1. Through the read model, R043's own pattern
  refusal is no longer reachable (accepted by R81-E1).
- Deviation 2: the GI-02 disarmed repeat gives `READ_OUTPUT_INVALID`, not a build (the schema's `uniqueItems`). This
  is the root of CR81-WR-03.
- Deviation 3: the GI-02 positive control uses the unplanted run.
- D81-05 is not observable in 81-01 (R81-P3); the 81-02 probe covered it.

**81-02**
- Agent picks (not rulings):
  - IN-01 binds by `fixture_run.fixture_corpus_sha256(materialised)`, with the key read by `.get`. CR81-IN-01 notes
    that this is a canonical-form digest, not the run service's byte digest;
  - GI-05 compares only entries with a base record; supplied entries (EV-0016/21/22/23) and the retained-set
    derivation are not compared;
  - details name the record id only;
  - `\b` with `[0-9]`.
- Deviation 1: R81-E2 Plant 1 edit, `removed=1`.
- **Deviation 2, process breach:** the Task 1 test block was appended with a quoted bash heredoc, against the
  dispatch rule "write source with the Write/Edit tools, never with a heredoc". The executor checked the result:
  LF-only, 28 collected, ruff and line-length pass. Task 2 used Edit.
- D81-06 probe `1 passed`, pin unmoved.

**81-03**
- Agent picks (not rulings):
  - the thin public wrapper around a private `_render_report`, with the fixed detail "a citation was refused";
  - an AST count plus function identity for the one-formula test;
  - the posix-root pattern `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+(?:/|\b|$)`;
  - CR77-WR-04 done additively, with `test_the_claim_form_is_demo0_reports` byte-unchanged;
  - the CLGOV-01 gates run although no file was added;
  - `NUMBER_WORDS` built from an explicit tuple with `# fmt: skip`.
- Deviation 1: the first Task 1 verify failed line-length (`1 failed, 35 passed`, a 113-character line and SIM905).
  It was fixed before the commit, and the re-run gave `36 passed`.
- D81-04 checked, not tripped: `scripts/demo5_real_render.py` `_REFUSALS` lists both classes and prints `.code`
  only.

## Review warnings carried (81-REVIEW.md, 0 critical / 5 warning / 7 info)

None makes a must-have FAILED. All need a disposition: fix in a later phase, or accept by developer ruling.

- **CR81-WR-01:** `_loads` catches only ValueError. `json.loads(b"[" * 200000)` raises RecursionError, so deeply
  nested JSON is still an uncoded parse failure. IN-02's nine ruled plants are all refused; this input is outside
  them. The broad reading of the goal ("refuse malformed input with a code") is therefore not met in full. It is
  disclosed here, not hidden.
- **CR81-WR-02:** a corrupt packaged schema goes through `_loads` and is reported as an unreadable run record.
- **CR81-WR-03:** the GI-02 leg, judged above.
- **CR81-WR-04:** the CR77-WR-04 leg is on a test-local copy, `_claim_form_parity`. The original gate at
  `test_demo5_citations.py:50` does not call it, the vacuous plant at :55-57 remains, and `render_claim` parity has
  no leg. Parity is still enforced: the new test's first assertion is `_claim_form_parity() is True` on the real
  module.
- **CR81-WR-05:** posix-root false negatives (`/données`, `host:/srv`, `PATH=..:/home`, `~root/`). This is not a
  regression.
- **Info CR81-IN-01..07:**
  - IN-01: canonical vs byte digest;
  - IN-02: retained-pair shapes;
  - IN-03: stale R043 docstring line;
  - IN-04: posix false positives;
  - IN-05: fragile oracles in the two new report tests;
  - IN-06: the whole-id pattern gives up flagging malformed id tokens;
  - IN-07: the GI-05 detail interpolates the record id.

## Human Verification Required

None. Every criterion is checkable by fixture test, code inspection or written record (CLAUDE.md § Scope). The
review warnings above are disposition items for the developer, not verification items.

## Gaps Summary

No gap blocks the phase goal as the roadmap contracts it: each FIX row is closed with its named test, every named
test exists and passes, the ruled test edits stay inside their rulings, the pin holds, and CLGOV-01 holds. Two legs
are narrower than their stated purpose (CR81-WR-03, CR81-WR-04). Two residual uncoded or misattributed paths
(CR81-WR-01, CR81-WR-02) and the disclosed GI-01 scope keep the goal's headline sentence from holding for every
conceivable malformed input. All are carried as warnings for disposition.

---

_Verified: 2026-12-09_
_Verifier: Claude (gsd-verifier)_
