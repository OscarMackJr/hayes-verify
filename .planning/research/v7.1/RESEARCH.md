# v7.1 triage research -- every carried item reproduced at HEAD

- **Authority.** `.planning/v7.1-MILESTONE-START-RULINGS.md` (9f10c402d5), Q7 "One triage research (Recommended)".
  Scope Q3 "All carried items (Recommended)": the 14 audit-open items are OUT. Q4 "Retire by ruling, no edits
  (Recommended)". Q6 "Every item disposed (Recommended)": each item is fixed with a named test or check, or accepted
  by a recorded developer ruling.
- **Inventory.** `.planning/milestones/v7.0-ROADMAP.md` § Known Gaps at Close (e47c138034).
- **HEAD at research.** `9f10c402d5`, branch `planning/aa4-d8-milestone`. Only reads were done: file reads, read-only
  git, the v6.7 dispatch check, helper calls by import, and one pytest node (listed in § 8). No file other than this
  one was written in the tree, and nothing was staged or committed.
- **Status words.**
  - `STILL-OPEN`: the defect reproduces at HEAD at the cited lines.
  - `MOVED`: still open, but the cited lines drifted; the HEAD lines are given.
  - `ALREADY-CLOSED`: the closing commit is cited.
- **Disposition words.** Each proposal is an agent proposal, not a ruling.
  - `FIX`: names the check that would enforce the fix.
  - `ACCEPT-BY-RULING`: needs a recorded developer ruling (Q6, and the start-rulings scope note "An agent pick may
    propose acceptance but cannot record it").
- **Size.** S is under half a day with one or two files. M is one plan with several files or a new test file. L is
  multi-plan or long-running.

---

## 1. Summary

### 1.1 Counts

The scope is 65 in-scope rows: 31 cleanup-list rows, AUD70-1..4, 8 "other audit notes", AUD67-1/3/4/5/6, 14 CR72-*,
the shard-3 reshard, META-66 and the v6.6 Nyquist item.

| Status | Count |
|---|---|
| STILL-OPEN | 52 |
| MOVED (still open, at new lines) | 12 |
| ALREADY-CLOSED | 1 (OA-SYNTH text residual) |
| **Total** | **65** |

| Proposed disposition | Count |
|---|---|
| FIX | 32 |
| ACCEPT-BY-RULING | 32 |
| none needed (closed; confirm in the disposition record) | 1 |
| **Total** | **65** |

| Group | Rows | FIX | ACCEPT | closed |
|---|---|---|---|---|
| A. v7.0 cleanup list (carried rows) | 31 | 24 | 7 | 0 |
| B. AUD70-1..4 | 4 | 0 | 4 | 0 |
| C. Other v7.0 audit notes | 8 | 2 | 5 | 1 |
| D. AUD67-1, AUD67-3..6 | 5 | 0 | 5 | 0 |
| E. CR72-CR/WR/IN | 14 | 5 | 9 | 0 |
| F. Shard-3 reshard, META-66, v6.6 Nyquist | 3 | 1 | 2 | 0 |

**Record-only debt (Q4).** The record-only rows are AUD70-1/2/4, AUD67-1/3/4/5/6, META-66 and NYQ-66, plus the
process and record notes AUD70-3, OA-I2, OA-7609, OA-78D2, OA-78D3 and OA-DEMO0-3. All of them are proposed as
ACCEPT-BY-RULING, with their measured extent in § 4.

**Out of scope, listed for completeness only** (not counted above):
- AUD67-2 is ALREADY-CLOSED (b86df7507a; reproduced in § 6).
- GI-03 is ruled GR76-03.
- GW-01 is closed (76-10, 81b9e312c5).
- GW-02 is accepted (GR76-02).
- CR77-WR-01/02/03 and VER77-W-1 are closed in 78-02 (96e20f5f7d), as an agent pick.
- The 14 audit-open items are out by Q3.

### 1.2 Source records not found

- **AUD67-5.** The 71-09 disposition script `71-09-disposition.py` is not in the tree. It lived in a past session's
  scratch (71-VERIFICATION.md:72, :103, :135, and v6.7 audit § 9 item 5 "Not re-run"), and no copy exists anywhere
  under the repository. The source record, 71-VERIFICATION.md, was found. The check itself cannot be reproduced.
- **CR72 review probes.** The probes the review ran (`probe_resume_after_close.py`, `probe_resume_foreign_record.py`,
  under a past session's scratch `...\108095367919\scratchpad\`) are not in the tree. The defects were re-established
  here by code reading only (§ 3, group E).
- Every other source record named in the brief was found.

---

## 2. Known traps that bear on the fixes (verified at HEAD)

1. **The crash matrix pins run_service module names.** `tests/test_run_service_crash_matrix.py` holds four name lists:
   `TRACKED_RUN_SERVICE_FILES`, `RUN_SERVICE_MODULE_NAMES` (:4820), `RUN_SERVICE_REACH_NAMES` (:5422) and
   `RUN_SERVICE_IMPORT_CLOSURE`. A new or renamed `src/hayes_verify/run_service_*.py` turns them red (R45-04
   precedent). No FIX proposed here adds a run_service module.
2. **Byte-pinned test files** (`tests/test_ems_v2_output_regen.py`, the 64/67/69-WOUT-EDITS tables). These 19
   candidate paths were computed by import at HEAD:
   - `docs/ems_v2/ems_v2_run_service_package_golden.json`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`;
   - `tests/test_run_service_command.py`, `tests/test_run_service_crash_matrix.py`,
     `tests/test_run_service_duplicate.py`, `tests/test_run_service_entry.py`,
     `tests/test_run_service_entry_sources.py`, `tests/test_run_service_identity.py`,
     `tests/test_run_service_ledger.py`;
   - `tests/test_run_service_replay.py`, `tests/test_run_service_resume.py`,
     `tests/test_run_service_retained_entry.py`, `tests/test_run_service_retained_gaps.py`,
     `tests/test_run_service_retained_gaps_two.py`, `tests/test_run_service_retained_recovery.py`,
     `tests/test_run_service_retained_seal.py`, `tests/test_run_service_single_use.py`,
     `tests/test_run_service_store_sealed.py`, `tests/test_run_service_terminal.py`.

   Any edit to one of these is a red unless it is admitted in a WOUT table. None of the files a FIX proposed here
   would touch is a candidate:
   - `test_run_service_store_gates.py`, `test_v67_consumption_record.py`, `test_v67_run_package.py`,
     `test_riskmvp_fetch.py` and `test_demo1a_profile_boundaries.py`;
   - the demo5 tests.

   A run-service source change that alters terminal or package bytes would still move the golden digests the regen
   test pins.
3. **`.gitignore` is a pinned population path.** `tests/test_demo1a_reconciliation.py` lists `.gitignore` (:88). Any
   edit is a red in the full suite only. Never edit it; for a local ignore use `.git/info/exclude`.
4. **The line-length regression gate.** `tests/test_lint_line_length_regression.py` pins the exact set of E501
   single-token carve-out lines. A ruff-clean, long unsplittable string literal is still a red. Run it after lint.
5. **Purity and import closure of demo5 src.** `tests/test_demo5_purity.py` checks each `demo5_*` module's own
   imports against an allowlist and pins each module's closure exactly in `CLOSURE_PINS`. Any new first-party import
   into demo5 code is a red: a fix of CR77-IN-02 that imports a labels helper into `demo5_report`, or a GI-01 fix
   that imports a run-service code module. R77-E1 (8c29b0b30b): the claim pattern is held as text and is never
   `re.compile`d in demo5 src. `re.findall` and `re.fullmatch` are already used in `demo5_labels`.
6. **Assigning a new test file to a shard.** `tests/test_suite_shard_partition.py` (the partition helper returns `[]`
   at HEAD) requires every test file in exactly one shard. SUITE-SHARD-PROCEDURE.md § "A new test file between
   measurements" says it goes to the shard with the lowest recorded seconds (shard-1, 2992.53), with a
   `tests/suite_estimates.json` entry from its own single-file run. Existing files are not re-assigned between
   measurements. D5GOV-01's verify-set clause also applies: a plan that creates a test file names
   `test_suite_shard_partition.py`, `test_run_service_pins.py`, `test_run_service_crash_matrix.py` and
   `test_demo0_component_discovery.py` (the AUD70-3 lesson).
7. **The real-render sha pin.** `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`
   re-renders the local v6.7 store (`C:/temp/v67-run/store`, present on this machine) and requires sha256
   `6f4cffb1...` and 68269 bytes. Any change to `demo5_report` / `demo5_read_model` / `demo5_labels` /
   `demo5_citations` that changes the rendered bytes of the real run turns it red. A refusal added in the read model
   or labels that the real data trips also turns it red.
   - D78-10 keeps this file out of every verify set, so a demo5 fix plan's subset will not see it. Only the Phase 79
     and end-of-milestone full suites run it.
   - A demo5 fix phase needs either a ruling to run this one file in its verify set (it reads the local store, hash
     only), or acceptance that the end suite is the first check.
8. **The DEMO-5 semantics table is ruled.** `docs/demo5/SEMANTICS_TABLE.json` was ruled at Phase 75 sitting 1
   (2e09c94b37). The read model looks up `FIELD_REASON_CODE` and `FIELD_CAUSE_CODE`, and raises `UnknownToken` on an
   unruled value. So a new run-service reason or cause code needs a ruled table row first. For example, CR72-WR-01's
   proposed `SVC_CONSUMPTION_RECORD_EXISTS` as a cause code is not in the table at HEAD; only
   `SVC_RESUME_AUTHORIZATION_REFUSED` is.
9. **Pinned certified src.** `tests/test_run_service_pins.py` byte-pins every `src/hayes_verify/{aa4_,demo1a_,demo1b_,
   demo2_,demo3_}*.py` (45 files). demo0, demo5 and run_service are outside that set.
10. **Mutation-kill pins on the demo0 walk.** `tests/test_demo0_summary_mutation_kills.py:1041-1044` names
    `walk_milestone_commits`, `_read_commit_parents`, `_is_ancestor_of` and `_run_walk_git` as mutant targets. M19
    mutants also pin the `WALK_GIT_TIMEOUT` refusal text (:1121, :1150, :1185). Any DEMO0-TIMEOUT fix rewrites
    pinned functions.
11. **CLAUDE.md is pinned.** `test_v61_closing_gate.py` / `test_v62_closing_gate.py::test_claude_md_is_unchanged_over_
    committed_trees` and `test_v67_run_package.py` (prefix and adopted-suffix pin) pin it. No v7.1 fix should touch it.
12. **The Phase 15 discovery-token collision.** A new src module that names a spec token reclassifies AUTH-04. Run
    `tests/test_demo0_*.py` (`test_demo0_component_discovery.py`) after adding src text.
13. **Untracked Wave 2D work inside `src/hayes_verify`.** Measured: `git ls-files --others --exclude-standard --
    src/hayes_verify` lists 11 paths. One is top-level (`src/hayes_verify/evaluator_registry.py`); the rest are under
    `evaluator_families/`. There are also 13 untracked `tests/*.py`. Any real-tree assertion (CR72-WR-03, CR72-IN-07)
    reads these.
14. **The frozen commit during the suite.** Per SUITE-SHARD-PROCEDURE.md, the baseline runs at a frozen commit. Some
    governance tests read `.planning/` from the working tree, so no record commits land while the Phase 79 baseline
    runs.

---

## 3. Per-item table (one row per item)

Columns:
- **Src / commit:** the source record and its commit.
- **Class:** code, test, record-only, process or environment.
- **Status:** status at HEAD.
- **HEAD evidence:** the file:line read at HEAD.
- **Disp:** the proposed disposition, with the enforcing check or the reason.
- **Size / files:** the estimate and the files a fix would touch.

### A. The v7.0 cleanup list, 31 carried rows

All rows come from `.planning/v7.0-CLEANUP-LIST.md` (8bfae9a077; rows appended at fbe91b8682 and 346cc7c725).

The list's line numbers are "at BASE bef03936ef". `src/hayes_verify/demo5_labels.py` changed after that base, at
e9e8236505 (77-03): +4 lines at :57, then more after :346. `git diff -U0 bef03936ef HEAD -- src/hayes_verify/
demo5_labels.py` shows the hunks. `demo5_read_model.py` and `docs/demo5/RESULTS.schema.json` are unchanged since
the base, so their cited lines are exact. `demo5_report.py`, `demo5_citations.py`, `scripts/demo5_real_render.py`
and `tests/test_demo5_real_render.py` are unchanged since their reviews, so the 77-REVIEW and 78-REVIEW lines are
exact at HEAD.

| id | Src / commit | Class | Status | HEAD evidence | Disp | Size / files |
|---|---|---|---|---|---|---|
| IN-01 | 76-REVIEW.md (da75b25096) | code | MOVED | `demo5_labels.py:387-419` `_retained_origins`. The index is bound only by `index["base_fixture_corpus_sha256"]` at :395. `materialised_manifest_sha256` and `retained_set_sha256` are never compared (list cites :370/:378). | FIX: compare `index["materialised_manifest_sha256"]` to `fixture_run.fixture_corpus_sha256(materialised)`, or to the manifest digest the index format names (see `run_service_retained.py:399`, :789). Named test `test_a_retained_index_for_another_materialised_manifest_is_refused` in `tests/test_demo5_labels.py`, with an in-memory disarm leg. Watch trap 7: the real run's index must pass. | S; `demo5_labels.py`, `tests/test_demo5_labels.py` |
| IN-02 | 76-REVIEW.md (da75b25096) | code | MOVED (labels part) | `demo5_read_model.py:368-373` (bare `json.loads`), :246-253 (`_require_control_result` checks only `is None`), :238-243. `demo5_labels.py:234`, :247 (`re.findall` on the label), :253 (`manifest["fixture_corpus_sha256"]` KeyError). | FIX, merged with GI-01: one coded refusal (for example `READ_RECORDS_UNREADABLE`) for parse and shape failures. Named test `test_malformed_inputs_refuse_with_a_code` (parametrised over `provenance: null`, a bad JSON byte, `control_result` `{}`/`[]`/`0`/`"x"`, `condition_codes` as a dict, a non-str label, a manifest without `fixture_corpus_sha256`) in `tests/test_demo5_read_model.py`. | M; `demo5_read_model.py`, `demo5_labels.py`, `tests/test_demo5_read_model.py`, `tests/test_demo5_labels.py` |
| IN-03 | 76-REVIEW.md (da75b25096) | code | STILL-OPEN | `demo5_read_model.py:363-364` (`table`, `schema` public keywords), :375-376. The only override user is `tests/test_demo5_read_model.py:520` (`schema=tightened`). | FIX: rename to private `_table` / `_schema`, or check that a supplied schema's `$id` equals the file's. Named test `test_the_overrides_are_private_or_checked`. Update the :520 call. | S; `demo5_read_model.py`, `tests/test_demo5_read_model.py` |
| IN-04 | 76-REVIEW.md (da75b25096) | code | STILL-OPEN | `demo5_read_model.py:414-419`: `retained_set` is read only when `terminal_state == SEALED`; it is silently ignored otherwise. | FIX: refuse a retained set for a non-SEALED run, as the fixture-only SEALED case already is (`ORIGIN_RETAINED_WITHOUT_DIGEST`). Named test `test_a_retained_set_for_a_non_sealed_run_is_refused`. | S; `demo5_read_model.py`, `tests/test_demo5_read_model.py` |
| IN-05 | 76-REVIEW.md (da75b25096) | code | MOVED | `demo5_labels.py:134` `_CONTROL_ID_PATTERN = r"EMS-CTRL-\d{3}"`; uses at :234 and :247. Reproduced by import: `placeholder_label_problems(['EMS-CTRL-030'],'EMS-CTRL-0301') == []`. | FIX, with GI-06: `r"\bEMS-CTRL-[0-9]{3}\b"`. Named test `test_a_control_id_prefix_is_not_a_match` covering `0301` and a non-ASCII digit. | S; `demo5_labels.py`, `tests/test_demo5_labels.py` |
| IN-06 | 76-REVIEW.md (da75b25096) | code | MOVED | `demo5_labels.py:256-265` `_origin_of`: fetched plus placeholder gives `mixed`; synthetic plus placeholder gives `synthetic fixture`. | ACCEPT-BY-RULING: the label words are ruled (D76-14), the review says "Leave the label words alone ... raise them with the developer", and neither shape occurs in the fixtures or in the real run (origin counts 14/2/1/4). The alternative is a refusal for those combinations, which needs a ruling first. | ruling only (FIX alternative S: `demo5_labels.py`) |
| IN-07 | 76-REVIEW.md (da75b25096) | code | STILL-OPEN (partly covered) | `RESULTS.schema.json:3` `$id` ends `READ_MODEL.schema.json`. The `run_label_unauthorized` / `run_label_authorized` defs leave `text` an unconstrained string. `outcome_display` is `["string","null"]`, not tied to `outcome`. **Already covered since 9df2e9af2d** (before the review): `tests/test_demo5_results_schema.py:460` asserts the category enum equals the table's `categories`. | FIX for `$id` (rename to `RESULTS.schema.json`). Named check: a test asserting `schema["$id"].endswith("/RESULTS.schema.json")`. ACCEPT-BY-RULING for tying text to case and outcome_display to outcome: pinning label words in the schema needs a D76-14 ruling. | S; `docs/demo5/RESULTS.schema.json`, `tests/test_demo5_results_schema.py` |
| GI-01 | 76-REVIEW-GAPS.md (3608a94590) | code | MOVED (labels part) | As IN-02. `demo5_read_model.py:246-253` returns `{}`, `[]`, `0` or `"x"` unchanged. `:278`/`:279` slice a dict. `demo5_labels.py:234`/`:247` `re.findall` on a non-str. | FIX, merged with IN-02 (same named test). | M (shared with IN-02) |
| GI-02 | 76-REVIEW-GAPS.md (3608a94590) | code | STILL-OPEN | `demo5_read_model.py:273-288` `_resolve_condition_codes`: no type check and no repeat check. `_ruled_outcomes_of(table, None)` matches R011 (:264-270). | FIX: refuse a non-str element, a pattern mismatch or a repeat before the lookups. Named test `test_a_null_or_repeated_condition_code_is_refused_before_lookup`. | S; `demo5_read_model.py`, `tests/test_demo5_read_model.py` |
| GI-04 | 76-REVIEW-GAPS.md (3608a94590) | code | STILL-OPEN | `demo5_read_model.py:256-261` (`_category_qualifier`), :277-278 (the first code is looked up against AUTHORITY_GAP/NOT_APPLICABLE rows keyed by gap reason or null). | ACCEPT-BY-RULING: no evaluator emits AUTHORITY_GAP or NOT_APPLICABLE (77-RESEARCH §1.1), and the review's fix is "record these consequences for the developer". The record should state them, so any future evaluator work must re-ask. | ruling only |
| GI-05 | 76-REVIEW-GAPS.md (3608a94590) | code | MOVED | `demo5_labels.py:330-347` `_cited_kind`: a non-fetched kind returns at :341-342 with no digest comparison. `_replaced_by_retained_set` is at :319-322. | FIX: require a non-fetched cited digest to equal the base record's digest, else `ORIGIN_RECORD_UNKNOWN` or a new code. Named test `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused`. **Must be proven against the real run** (trap 7): 14 synthetic plus 4 placeholder rows must still pass. | M; `demo5_labels.py`, `tests/test_demo5_labels.py` |
| GI-06 | 76-REVIEW-GAPS.md (3608a94590) | code | MOVED | `demo5_labels.py:134`, :243-248 `placeholders_the_label_omits`. Reproduced: `(['EMS-CTRL-030'],'EMS-CTRL-0301') -> []`. | FIX, with IN-05 (same test, both functions). | S (shared with IN-05) |
| GI-07 | 76-REVIEW-GAPS.md (3608a94590) | code + test | MOVED | (a) `tests/suite_shards.json` shard-1 `"seconds": 2992.53`, `measured: true`, with 15 files at HEAD (13 demo5 or v67 test files added since that measurement). (b) `demo5_labels.py:426-429` `ORIGIN_FIXTURE_NOT_BOUND` is shadowed by `demo5_read_model.py:213-218` / :382 (`READ_RECORDS_NOT_BOUND` first). | FIX: (a) is re-measured by the Phase 79 baseline (§ Record of SUITE-SHARD-PROCEDURE; check `ceiling_problems(manifest) == []` and shard-1 seconds taken from the measured junit). (b) is a docstring note in `build_results`; check by grep. | S; `tests/suite_shards.json` (by the procedure), `demo5_read_model.py` docstring |
| DEMO0-TIMEOUT | cleanup list; 76-03-SUMMARY.md:180-191 (e4c026f43d); STOP 3 "Commit 76-03; carry as env-bound debt (Recommended)"; D77-16 | environment / code | STILL-OPEN | `demo0_summary.py:1181` `_run_walk_git`, :1212 `_read_commit_parents`, :1234 `_is_ancestor_of`, :1252 `walk_milestone_commits` (file unchanged since f63bf1d4c4, 51-41). `tests/test_demo0_terminal_determinism.py:143`, :185; the timeout constant is 780 s (53-06, 7a5671a976). | ACCEPT-BY-RULING (proposed): environment-bound (about 8,341 git subprocesses, about 600 s per build at 76-03). The walk functions are mutation-pinned (trap 10), so a batched-walk rewrite is L and reopens the M19 mutant set. Pre-register both ids as `subprocess.TimeoutExpired`-only reds in the Phase 79 baseline. FIX alternative (L): batched `git rev-list --parents` walk. Named check: both terminal-determinism ids pass in the end suite, and `test_demo0_summary_mutation_kills.py` still kills every M19 mutant. | ruling (alt L: `demo0_summary.py`, `tests/test_demo0_summary_mutation_kills.py`) |
| CR77-WR-04 | 77-REVIEW.md (fbe91b8682) | test | STILL-OPEN | `tests/test_demo5_citations.py:54-56`: `planted = "X" + CLAIM_PATTERN_TEXT[1:]; assert planted != CLAIM_PATTERN_TEXT` is true by construction. | FIX: make the control load-bearing. Assert that the parity check (`citations.CLAIM_PATTERN_TEXT == demo0_report.CLAIM_PATTERN.pattern`) is False when `citations.CLAIM_PATTERN_TEXT` is replaced in memory by the plant (MonkeyPatch.context), and True after restore. Named leg `test_the_claim_form_parity_is_load_bearing`. | S; `tests/test_demo5_citations.py` |
| CR77-IN-01 | 77-REVIEW.md (fbe91b8682) | code (docstring) | STILL-OPEN | `demo5_report.py:34` says "the twelve names"; `len(DERIVATION_NAMES) == 14` (measured by import; :108). | FIX: say "fourteen", or drop the count. Check: grep plus a docstring assertion in `tests/test_demo5_report.py` (`"twelve" not in report.__doc__`). Does not change render bytes. | S; `demo5_report.py` |
| CR77-IN-02 | 77-REVIEW.md (fbe91b8682) | code | STILL-OPEN | `demo5_report.py:269-274` `_retained_digest_matches` vs `demo5_labels.py:319-322` `_replaced_by_retained_set`: the same `sha256(content_text.utf-8)` is written twice. | FIX: one public `labels.content_digest(record)` used by both. `demo5_report` already imports `demo5_labels`, so the closure pin should be unchanged; confirm with `tests/test_demo5_purity.py`. Named test `test_one_content_digest_formula` (identity of the function object, or an AST count of `hashlib.sha256(` in demo5 src). | S; `demo5_labels.py`, `demo5_report.py`, `tests/test_demo5_report.py` |
| CR77-IN-03 | 77-REVIEW.md (fbe91b8682) | code | STILL-OPEN | `demo5_report.py:396-398` `store()` calls `citations.resolve_store_citation`, which can raise `CitationRefused`; there is no wrap in `render_report`. The only wrap is in `run_inputs` at :570-572. | FIX: catch `CitationRefused` in `render_report` and re-raise as `ReportRefused` with a code. Named test `test_render_report_raises_only_report_refused`. | S; `demo5_report.py`, `tests/test_demo5_report.py` |
| CR77-IN-04 | 77-REVIEW.md (fbe91b8682) | code (design) | STILL-OPEN | `demo5_report.py:194-225` `_registry`, :598-611 (the checker re-derives with the same code). | ACCEPT-BY-RULING: follows from the D77-02 design. The independent check was the pre-registered figures, re-checked over the real render in 78-02 (figures check 0). | ruling only |
| CR77-IN-05 | 77-REVIEW.md (fbe91b8682) | code | STILL-OPEN | `demo5_citations.py:51-58`; `demo5_report.py:336-348` `_value_safe` refuses backtick and `**` only. | ACCEPT-BY-RULING: no requirement asks for escaping, and REPORT_VALUE_UNSAFE covers claim forging. Escaping would change rendered bytes and fail the 6f4cffb1 pin (trap 7) if any real value carries a Markdown character. | ruling only |
| CR77-IN-06 | 77-REVIEW.md (fbe91b8682) | test | STILL-OPEN | `tests/demo5_report_support.py:214` `posix root` = `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+/` needs a trailing slash. Reproduced: matches `/tmp/x`, not `/tmp`. | FIX: allow one segment, ended by a word boundary or end of text. Plant `/tmp` in `tests/test_demo5_report_hygiene.py` (`test_a_one_segment_posix_path_is_caught`). Then show the fixture renders and the real render still read 0. The detector is imported by `scripts/demo5_real_render.py`. | S; `tests/demo5_report_support.py`, `tests/test_demo5_report_hygiene.py` |
| CR77-IN-07 | 77-REVIEW.md (fbe91b8682) | code | STILL-OPEN | `demo5_report.py:620` `if name not in DERIVATION_NAMES or citation not in known` (the first clause is implied by the second). | ACCEPT-BY-RULING: redundant, no behaviour change. Removing it leaves nothing for a named test to enforce. | ruling only (FIX alt S) |
| CR78-WR-01 | 78-REVIEW.md (346cc7c725) | code (script) | STILL-OPEN | `scripts/demo5_real_render.py:393-401` (`--output-dir` is checked only for emptiness), :329-337. | FIX: refuse an output dir equal to or inside `STORE_ROOT`, `RETAINED_PARENT` or `REPO_ROOT`, using `run_service_entry.paths_overlap` or the driver's own check. Named test `test_the_output_dir_may_not_overlap_an_input_root`, in-memory, in a new file (see the note under this table). | S; `scripts/demo5_real_render.py`, new test file |
| CR78-WR-02 | 78-REVIEW.md (346cc7c725) | code (script) | STILL-OPEN | `:416-436` `deliver` writes at :416, before the after-listings (:417-418) and the exit-4 checks (:432-435). `deliver` :329-340 writes in place (not temp plus replace). | FIX: take the after-listings and compare before writing; write to a temp name, then replace. Named test `test_a_failed_input_check_leaves_no_render`. | S; `scripts/demo5_real_render.py`, new test file |
| CR78-WR-03 | 78-REVIEW.md (346cc7c725) | code (script) | STILL-OPEN | `:208-213` `_guarded` catches `(ValueError, KeyError, IndexError)` only. `:275-276` (figures) and `reverified_rows` / `build_results` are not guarded. | FIX: catch `Exception` in `_guarded`, count it as a hit, and print the class name only. Named test `test_an_unexpected_exception_is_a_hit_not_a_traceback`. | S; `scripts/demo5_real_render.py`, new test file |
| CR78-WR-04 | 78-REVIEW.md (346cc7c725) | test | STILL-OPEN | `tests/test_demo5_real_render.py` has no call of `main(`. `scripts/demo5_real_render.py:391-436` `main` reads the module constants `STORE_ROOT` and `RETAINED_PARENT` (`C:/temp/v67-run/...`). `runpy.run_path` returns a **copy** of the globals, so patching `DRIVER[...]` does not reach `main`. | FIX: give `main` injectable roots (keyword parameters defaulting to the constants), then test the exit codes 0/2/3/4/5/6 over fixture stores under `tmp_path`. Named test `test_main_exit_codes_and_fail_closed_order`. It must never read the real store; put it in a new test file outside D78-10's exclusion. | M; `scripts/demo5_real_render.py`, new test file (shard assignment, trap 6) |
| CR78-WR-05 | 78-REVIEW.md (346cc7c725) | test | STILL-OPEN | `tests/test_demo5_real_render.py:539-546`: it calls `_real_inputs()` (which builds inputs) and compares the pinned listing digests, with no render in between. | FIX: render (`_real_result()`) between a before-listing and an after-listing and assert both equal the pins. The check is the test itself, run by the full suite (this file is in shard-1, store present). | S; `tests/test_demo5_real_render.py` (store legs: suite-only, D78-10) |
| CR78-IN-01 | 78-REVIEW.md (346cc7c725) | code (script) | STILL-OPEN | `:274-276` `"figures": 0 if figures is None else ...` | FIX: report `figures` as not-run (for example `-1` or a refusal) when None, and make `main` require figures. Named test `test_absent_figures_are_not_a_clean_zero`. | S; script, new test file |
| CR78-IN-02 | 78-REVIEW.md (346cc7c725) | test | STILL-OPEN | `tests/test_demo5_real_render.py:476-497` checks that each detector is imported, not that it is called. | FIX: add an AST check that each `DETECTOR_IMPORTS` name is called in `render_checked` / `check_counts`, or a per-detector in-memory disarm leg. Named test `test_each_imported_detector_is_called`. | S; `tests/test_demo5_real_render.py` (non-store leg) |
| CR78-IN-03 | 78-REVIEW.md (346cc7c725) | code (script) | STILL-OPEN | `:358-363` `shadow_problems(module_file, ...)`: `Path(None)` raises TypeError; called at :396 with `hayes_verify.__file__`. | FIX: treat a None `__file__` as shadowed. Named test `test_a_missing_module_file_is_shadowed`. | S; script, test |
| CR78-IN-04 | 78-REVIEW.md (346cc7c725) | code (tidiness) | STILL-OPEN | `scripts/demo5_real_render.py:247` `zip(values[:], ...)`; `:204` `_hits`; `tests/test_demo5_real_render.py:599` `zip(..., strict=False)`. | ACCEPT-BY-RULING: tidiness only, no behaviour. (FIX alt S: drop the slice and alias; `strict=True` at :599 needs `len(blocks) == len(digests)`, already checked at :596.) | ruling only |

Note on the CR78 FIX rows: `tests/test_demo5_real_render.py` is excluded from verify sets by D78-10, because its store
legs read the real store. Put the new in-memory driver tests in a new file, for example
`tests/test_demo5_real_render_driver.py`. It gets a shard-1 assignment, an estimates entry and the D5GOV-01 verify-set
four (trap 6). Otherwise a ruling is needed to run the existing file with `-k` deselecting the store legs.

### B. AUD70-1..4 (v7.0 audit 724ea002f8; close rulings C5/C6/C7, 578ef2f656)

| id | Class | Status | HEAD evidence (measured) | Disp | Size |
|---|---|---|---|---|---|
| AUD70-1 (META-70) | record-only | STILL-OPEN | Of 21 v7.0 SUMMARYs (75-78), 17 have no requirements key and 4 (77-01..77-04) carry `requirements-completed: []` (with an inline comment). 0 carry a non-empty key. | ACCEPT-BY-RULING (Q4). Optional recurrence check (plan decision): a SUMMARY-frontmatter test for phases ≥ 79. | S (record) |
| AUD70-2 (Nyquist v7.0) | record-only | STILL-OPEN | 75 and 76 have no VALIDATION.md. 77 and 78 read `status: planned`, `nyquist_compliant: true`, `wave_0_complete: false`. | ACCEPT-BY-RULING (Q4) | S |
| AUD70-3 (75 verify sets) | process | STILL-OPEN (record); the invariant holds | Plans 75-01..03 name only `test_suite_shard_partition.py`. At HEAD, `partition_problems`, `manifest_shape_problems` and `ceiling_problems` all return `[]` (§ 8). | ACCEPT-BY-RULING: plans are not edited after the fact. Supporting evidence: the Phase 79 baseline runs `test_run_service_pins.py`, `test_run_service_crash_matrix.py` and `test_demo0_component_discovery.py` over the tree containing the 75 test files. | S |
| AUD70-4 (placeholder `verified:`) | record-only | STILL-OPEN | `verified:` reads 75 `2026-12-06T00:00:00Z`, 76/77/78 `2026-12-08T00:00:00Z`. The evidence commit times are 2e09c94b37 2026-12-06T23:37:41-05:00, 81b9e312c5 2026-12-08T09:44:52-05:00, a05498dffd 2026-12-08T19:15:11-05:00 and 96e20f5f7d 2026-12-08T21:31:35-05:00 (`git log -1 --format=%cI`). | ACCEPT-BY-RULING (Q4) | S |

### C. Other v7.0 audit notes (the v7.0 audit `tech_debt` list and the archive's "Other audit notes")

| id | Src / commit | Class | Status | HEAD evidence | Disp | Size |
|---|---|---|---|---|---|---|
| OA-SUITE | v7.0 audit (724ea002f8); archive "Full suite not run in v7.0" | process | STILL-OPEN | The last governed six-shard run was 72-10 (72-COMPARE.md, 7b4fc6b12a). Since then, test files from 74, 74.1 and 75-78 were added. | FIX: the Phase 79 baseline plus the end-of-milestone run (Q5). Named check: the committed node record and CLASS output of each run, with every red pre-registered or ruled. | L (about 5.5 h each, background) |
| OA-DEMO0-3 | v7.0 audit; 76-03-SUMMARY.md:178 | environment | STILL-OPEN | `test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` and `test_demo0_summary.py::test_a_stale_provenance_value_is_detected` / `::test_every_provenance_entry_resolves_to_the_emitted_value`. **All three are already ruled reds** in `.planning/v6.6-RULED-REDS.json` (182943cef5) as R66-C01..C03 (72-COMPARE.md:190-192). They read live EMS HEAD. | ACCEPT-BY-RULING: already ruled in v6.6. v7.1 confirms the ruling and pre-registers the three in the Phase 79 baseline. | S |
| OA-7609 | 76-CHECKPOINT-G03-PLACEHOLDERS.md (27101aed53) | code (ruled behaviour) | STILL-OPEN (as ruled) | `demo5_read_model.py:221-235` `_check_placeholders`: omit-only for non-SEALED runs. The FAILED fixture shows [052, 062, 075] beside a label naming 030. | ACCEPT-BY-RULING: the developer already selected "option-b (Recommended)" (verbatim in the checkpoint). Record it as disposed by that ruling. | none |
| OA-I2 | 77-VERIFICATION.md I-2 (d2ad98f00b); AP77-03 in 77-PLANNING-RULINGS.md (8c29b0b30b) | code (agent pick) | STILL-OPEN | The D77-07 sentence renders "Of 21 controls, 0 ... 0 ..." on BLOCKED/FAILED runs (N ≠ a+b+c+d). | ACCEPT-BY-RULING: AP77-03 is an agent pick, so it needs a developer ruling. Changing it changes fixture renders, not the real (SEALED) render. | S |
| OA-D7810 | 78-CONTEXT D78-10; 78-VERIFICATION Disclosure 1 (6fb5b0c225) | process | STILL-OPEN | `tests/test_demo5_real_render.py` is in shard-1 (`tests/suite_shards.json`) and in no verify set. The local store exists (`C:/temp/v67-run/store`), so its 3 store legs run in the full suite. | FIX: the Phase 79 baseline runs it. Named check: the baseline node record shows `test_the_real_render_matches_the_pinned_sha256`, `test_two_real_renders_are_byte_identical_and_every_check_is_clean` and `test_the_inputs_are_unchanged_by_the_render` PASSED, not skipped. | S (inside Phase 79) |
| OA-78D2 | 78-VERIFICATION.md Disclosure 2 (6fb5b0c225) | record-only | STILL-OPEN | The 78-03 map grep printed 3 against ≥ 4 (D5REAL-01 and SC1 share one line). | ACCEPT-BY-RULING (accepted by the verifier as an agent pick only) | S |
| OA-78D3 | 78-VERIFICATION.md Disclosure 3 | record-only | STILL-OPEN | 78-01 widened the output-line regex to allow digits. | ACCEPT-BY-RULING | S |
| OA-SYNTH | archive "synthetic-evidence disclosure"; Q7/Q11 | record-only | **ALREADY-CLOSED** (text residual) | The archive says PROJECT.md:42 and the REQUIREMENTS row still read 13. At HEAD both read 14: f925311a6a changed `.planning/PROJECT.md:42` 13 -> 14, and e904ffacef changed the REQUIREMENTS Out-of-Scope row 13 -> 14 (`git show f925311a6a -- .planning/PROJECT.md`, `git show e904ffacef`). The underlying question, why the run service bound synthetic records, stays Out of Scope (DEMO-8 readiness). | none needed; confirm in the disposition record | -- |

### D. v6.7 carries still open (v6.7 audit f21089eee2; close rulings C6/C7/C8, 55fd8d4417)

| id | Class | Status | HEAD evidence (measured) | Disp | Size |
|---|---|---|---|---|---|
| AUD67-1 (no Phase 74 seam) | record-only / process | STILL-OPEN | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` prints `PLANS 31`, `PROBLEMS 7`. There is 1 `D.union` on 73-02 (CLAUDE.md, expected by R73-P2) and 6 `D.cite` / `D.heading` on 74-01, 74-02 and 74-03. | ACCEPT-BY-RULING (Q4): v6.7 is closed, and a seam appended now would edit a cited rule file. | S |
| AUD67-3 (META-67) | record-only | STILL-OPEN | Of 31 v6.7 SUMMARYs (70-74.1), 21 have no requirements key, 2 (71-01, 74-01) carry `requirements-completed: []`, and 8 carry a non-empty key (70-01, 71-02, 71-03, 71-05, 71-06, 72-09, 72-10, 74-02). | ACCEPT-BY-RULING (Q4) | S |
| AUD67-4 (Nyquist v6.7) | record-only | STILL-OPEN | 70: draft/false/false. 71: draft/true/false. 72: draft/false/false. 73, 74 and 74.1 have no VALIDATION.md. | ACCEPT-BY-RULING (Q4) | S |
| AUD67-5 (71-09 script) | record-only | STILL-OPEN (not reproducible) | The script is absent from the tree (§ 1.2). 71-VERIFICATION.md:72/:103/:135 record `ROWS 47`, `PROBLEMS 1` (WR66-09 call-graph after 71-10). The fix itself is test-covered (`tests/test_demo1a_profile_boundaries.py`). | ACCEPT-BY-RULING (Q4) | S |
| AUD67-6 (placeholder `verified:` 74) | record-only | STILL-OPEN | `74-VERIFICATION.md` `verified: 2026-12-06T00:00:00Z`; committed at 698f3c5441 2026-12-06T19:22:23-05:00. | ACCEPT-BY-RULING (Q4) | S |

Further `T00:00:00Z` placeholders exist, observed and **not** carried items: v6.6 VERIFICATIONs 65, 65.1, 67 and 68.
v6.7 has only 74. v7.0 has all four. These could go in the same retirement record as a measured extent.

### E. CR72-* (72-REVIEW.md, 665129393b; lines at 81e7f23f34)

Context for every v6.7-specific row:
- At HEAD both the v6.7 close marker (`.planning/v6.7-MILESTONE-AUDIT.md`) and the consumption record
  (`.planning/v6.7-RISKMVP-CONSUMPTION.json`, f71011899d) exist.
- The authorization is spent and expired (CLAUDE.md v6.7 amendment).
- The one store's listing (78-RENDER-RECORD.md) holds the one consumed id and the one SEALED run.

`run_service_entry.py` and `run_service_store.py` are unchanged since 81e7f23f34, so their cited lines are exact.
`riskmvp_fetch.py` (74.1, ec6ffce867), `tests/test_v67_run_package.py` (73-01/73-02) and `tests/test_riskmvp_fetch.py`
(74.1) moved.

| id | Class | Status | HEAD evidence | Disp | Size / files |
|---|---|---|---|---|---|
| CR72-CR-01 | code | STILL-OPEN | `run_service_entry.py:1919-1935`: `_existing_run` is called first and `_v67_start_refusal` only after `found is None`. `:1695-1698`: the v6.7 record is published with no close-marker check. | ACCEPT-BY-RULING (already "Accept, carry (Recommended)", R-SR-S2, 5219f1f4b5). Moot at HEAD: the record and marker exist, and no unconsumed v6.7 run exists in the one store. Closing it needs a final v7.1 ruling. FIX alternative (M): the close-marker check at the consumption step plus `test_a_pre_close_unconsumed_v67_run_does_not_consume_after_the_close`. | ruling (alt M: `run_service_entry.py`, new test file; WOUT trap 2) |
| CR72-CR-02 | code (design) | STILL-OPEN | `run_service_entry.py:1840-1848` `_v67_start_refusal(repository_root)` uses the caller's root only. `run_service_store.py:918-937`. Contrast `riskmvp_fetch.py:154-158` (own-location root). | ACCEPT-BY-RULING (R-SR-S2). The review says this "changes the consumption design, so it needs a ruling". It is moot for a spent id. | ruling (alt M) |
| CR72-WR-01 | code | STILL-OPEN | `run_service_entry.py:1695-1698` publish; the `StoreRefusedError` envelope at :1733-1736 does not seal. The ledger-race branch at :1712-1730 does seal. | ACCEPT-BY-RULING: this path is reachable only by the v6.7 id, which is spent. A FIX would add a cause code that needs a ruled semantics-table row (trap 8). | ruling (alt M) |
| CR72-WR-02 | test | STILL-OPEN | `tests/test_v67_consumption_record.py:487-500` `test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered`. `grep -rn interrupted_consumed tests` returns nothing. | ACCEPT-BY-RULING: the one v6.7 run sealed, and the property protects only a v6.7-id run. FIX alternative (M): `test_an_interrupted_consumed_v67_run_still_seals_after_its_record` with an ordering leg. | ruling (alt M: `tests/test_v67_consumption_record.py`) |
| CR72-WR-03 | test | STILL-OPEN | `tests/test_demo1a_profile_boundaries.py:1141-1158`: the helper is called only with stubs (:1171, :1199-1200); its docstring at :1150 says "never asserted over the real worktree". **Measured by import at HEAD:** `untracked_fallback_bypasses()` returns `[]`; the untracked outside-glob population is `['evaluator_registry.py']` (Wave 2D, trap 13). | FIX: `test_no_untracked_module_bypasses_the_fallback` asserting `untracked_fallback_bypasses() == []` over the real tree (green at HEAD), with a stub disarm leg already in place. The risk is unrelated Wave 2D work turning it red; state that in the docstring, or ACCEPT if the developer prefers. | S; `tests/test_demo1a_profile_boundaries.py` (not a regen candidate) |
| CR72-WR-04 | test | STILL-OPEN | `tests/test_v67_consumption_record.py:574` `RUN_CALL_NAMES` includes `"main"`; :672-687 rule (d) matches only `REPO_ROOT`; the :813 plant `entry.main([], repository_root=x.REPO_ROOT)` cannot be a real call. | ACCEPT-BY-RULING (proposed): the record now exists and its publish is exclusive (different bytes give `STORE_RECORD_EXISTS`), so a test can no longer silently write it. FIX alternative (M): resolve root expressions and add plants for `REPOSITORY_ROOT`, inline `Path(__file__)...parents[1]` and the `main` argv form. | ruling (alt M) |
| CR72-IN-01 | code | STILL-OPEN | `run_service_entry.py:1007` `name.upper()` (full case mapping). Reproduced by import: `paths_overlap('C:/s/straße','C:/s/STRASSE/r') is True`, and the same for `ﬁle`/`FILE`. Fail-closed. | FIX: one-to-one fold (`c.upper() if len(c.upper()) == 1 else c`), add a `ß`/`SS` row expected False to the R72-07 table (`tests/test_v67_run_package.py:633-641`), and reword the docstring. Named test: that table test. | S; `run_service_entry.py`, `tests/test_v67_run_package.py` |
| CR72-IN-02 | test | STILL-OPEN | `tests/test_run_service_store_gates.py:1010-1014`: the allowlist is checked only `elif len(remove_calls) > 1`. The plant test is `tests/test_v67_consumption_record.py:202`. | FIX: check every caller name regardless of count, and add a single-stray plant. Named leg: extend `test_the_remove_temporary_allowlist_admits_only_the_two_named_callers`. | S; `tests/test_run_service_store_gates.py`, `tests/test_v67_consumption_record.py` |
| CR72-IN-03 | code | MOVED (test line) | `run_service_entry.py:2072-2073` (overlap returns `REPLAY_RECORDS_UNREADABLE`); the replay docstring at :2069-2070 already states it. The test docstring "reads nothing past the guard" is at `tests/test_v67_run_package.py:732` (was :736-737). | ACCEPT-BY-RULING: the reuse is documented in the replay docstring. A new code would touch `REPLAY_FINDING_CODES`, which is pinned by `tests/test_run_service_replay.py` (a byte-pinned regen candidate, trap 2). | ruling only |
| CR72-IN-04 | test | MOVED | `tests/test_riskmvp_fetch.py:2487-2499`: the leg disarms all of `_consumption_problem`. No marker-only leg and no dangling-link fetch case (`grep symlink` finds none). | ACCEPT-BY-RULING (proposed): the fetch is spent, and at HEAD it refuses on the marker and the record. FIX alternative (S): patch `V67_CLOSE_MARKER_PATHS` to `()` in memory and add a dangling-link case. | ruling (alt S) |
| CR72-IN-05 | code | MOVED | `riskmvp_fetch.py:158` `REPOSITORY_ROOT = Path(__file__).resolve().parents[2]` (was :154); `_consumption_problem` at :706-717 (was :699-711). There is no `.planning` directory check. | ACCEPT-BY-RULING: spent fetch, editable install only. FIX alternative (S): refuse with a distinct code when `REPOSITORY_ROOT / ".planning"` is not a directory. | ruling (alt S) |
| CR72-IN-06 | record (docs) | STILL-OPEN | `docs/v67_run_package/RUN_PACKAGE.md:55` and `WALKTHROUGH.md:35` say "before any target read". The pinned `RECORD_WRITE_STATEMENT` is in `tests/test_v67_run_package.py:1164-1167`. | ACCEPT-BY-RULING: the package documents a consumed run, and editing it changes a cited, pinned record. | ruling only |
| CR72-IN-07 | test | STILL-OPEN | `tests/test_v67_consumption_record.py:728-756` reads every rglob `tests/*.py`, 13 of which are untracked, with `read_text(encoding="utf-8")`. It passes at HEAD (§ 8). | FIX: decode inside try/except and report as rule (e), naming untracked files separately. Named leg: a non-UTF-8 plant in `tmp_path` fed to the sweep's reader in memory. | S; `tests/test_v67_consumption_record.py` |
| CR72-IN-08 | test | MOVED | `tests/test_v67_run_package.py:1041-1045` `_draft_bytes` reads `PACKAGE_DIR / name` from disk (was :979-983); `test_the_v67_request_draft_is_proven_against_head` is at :1109. | FIX: read through `packet46.blob_at(REPO_ROOT, "HEAD", ...)`, as `_v66_text` does. Named check: the two `*_proven_against_head` tests, plus a leg showing that a working-tree-only change does not pass. | S; `tests/test_v67_run_package.py` |

### F. The shard-3 reshard, META-66 and the v6.6 Nyquist item

| id | Src / commit | Class | Status | HEAD evidence | Disp | Size |
|---|---|---|---|---|---|---|
| SHARD3-RESHARD | R72-E23 "Accept run, carry reshard (Recommended)" (9600c8805a); 72-COMPARE.md:89-135 | test / environment | STILL-OPEN | `tests/suite_shards.json` shard-3 (61 files, 1667 collected) still records `seconds: 3074.73`. 72-10 measured 4242.12 s (counted) and 4379.85 s (first run), with every shard 1.2-1.8x slower. `ceiling_problems(manifest) == []` only because it reads the recorded value. | FIX: the Phase 79 baseline measures every shard. If shard-3 (or any shard) is ≥ 3600 s, apply SUITE-SHARD-PROCEDURE.md § Re-sharding rule: one automatic re-assignment, then a re-run of all six at a new frozen commit (another ~5.5 h), with `measure-record --pass-number 2`. Named check: `tests/test_suite_shard_partition.py` (`ceiling_problems`) over **measured** seconds, plus the six-measurement record tests (`tests/test_suite_shard_six_measurement.py`). If still ≥ 3600 after the re-run, the developer must decide (D40-14). | L |
| META-66 | v6.6 close C5 (9c9c4ff436); v6.6-ROADMAP.md:366 | record-only | STILL-OPEN | Of 57 v6.6 SUMMARYs (65, 65.1, 66-69), 43 have no key, 7 (67-06..67-12) carry `requirements-completed: []`, and 7 carry a non-empty key (66-03/04/05/06/08/09, 67-04). These match the archive. | ACCEPT-BY-RULING (Q4) | S |
| NYQ-66 | v6.6 close C6 (9c9c4ff436) | record-only | STILL-OPEN | 65, 68 and 69: draft/false/false. 65.1: planned/true/true. 66 and 67: planned/true/false. | ACCEPT-BY-RULING (Q4) | S |

---

## 4. Record-only retirement (Q4): the measured extent for the ruling record

One record, for example `.planning/v7.1-RECORD-DEBT-RULINGS.md`, states each item with the figures below. No
SUMMARY, VALIDATION or VERIFICATION is edited. All figures come from
`C:\Users\OMack\AppData\Local\Temp\claude\s\807186053808\scratchpad\measure_records.py`, read-only, run with
`./.venv/Scripts/python.exe -B`. The script's "nonempty" bucket miscounted `requirements-completed: []  # comment`;
the figures below were re-checked by grep.

| Item | Milestone | SUMMARYs | no requirements key | `requirements-completed: []` | non-empty key |
|---|---|---|---|---|---|
| META-66 | v6.6 (65, 65.1, 66-69) | 57 | 43 | 7 | 7 |
| META-67 (AUD67-3) | v6.7 (70-74.1) | 31 | 21 | 2 | 8 |
| META-70 (AUD70-1) | v7.0 (75-78) | 21 | 17 | 4 | 0 |

| Phase | VALIDATION.md (status / nyquist_compliant / wave_0_complete) | VERIFICATION `verified:` |
|---|---|---|
| 65 | draft / false / false | 2026-11-26T00:00:00Z (placeholder form; status gaps_found) |
| 65.1 | planned / true / true | 2026-11-27T00:00:00Z (placeholder form) |
| 66 | planned / true / false | 2026-11-29T03:45:00Z |
| 67 | planned / true / false | 2026-12-01T00:00:00Z (placeholder form) |
| 68 | draft / false / false | 2026-12-02T00:00:00Z (placeholder form) |
| 69 | draft / false / false | 2026-12-04T13:12:42Z |
| 70 | draft / false / false | 2026-12-04T18:05:00Z |
| 71 | draft / true / false | 2026-12-04T19:10:00Z |
| 72 | draft / false / false | 2026-12-06T04:18:53Z |
| 73 | **missing** | 2026-12-06T17:40:00Z |
| 74 | **missing** | 2026-12-06T00:00:00Z (AUD67-6) |
| 74.1 | **missing** | 2026-12-06T23:41:58Z |
| 75 | **missing** | 2026-12-06T00:00:00Z (AUD70-4) |
| 76 | **missing** | 2026-12-08T00:00:00Z (AUD70-4) |
| 77 | planned / true / false | 2026-12-08T00:00:00Z (AUD70-4) |
| 78 | planned / true / false | 2026-12-08T00:00:00Z (AUD70-4) |

Nyquist totals:
- **Missing VALIDATION:** 5 (73, 74, 74.1, 75, 76).
- **draft:** 6 (65, 68, 69, 70, 71, 72).
- **planned:** 5 (65.1, 66, 67, 77, 78).
- **Fully compliant by frontmatter** (status complete, true, true): 0. 65.1 reads true/true, but its status is
  `planned`.

Other record-only figures:
- **AUD67-1:** `PLANS 31`, `PROBLEMS 7` (1 expected by R73-P2, 6 unruled on 74-01..03).
- **AUD67-5:** the script is absent (not reproducible); the 71-VERIFICATION record is `PROBLEMS 1`.

Optional recurrence check (Q4 allows it; plan decision): one test over `.planning/phases/<N>-*/` for N ≥ 79 that
requires a non-empty `requirements-completed` key, a VALIDATION.md, and a `verified:` instant not of the form
`T00:00:00Z`. Do not apply it retroactively. Place it carefully: it reads `.planning/`, so it is subject to trap 14
and needs a shard assignment (trap 6).

---

## 5. Proposed phase grouping (from Phase 79)

**Phase 79: Baseline suite and shard-3 measurement (no source or test edit).**
- Run the full six-shard suite, about 5.5 h, in the background **by the orchestrator** at a frozen commit (Q5).
- Pre-register its reds:
  - the ruled R66-C01..C12 set in `.planning/v6.6-RULED-REDS.json`;
  - the two DEMO0-TIMEOUT ids, as `subprocess.TimeoutExpired` only;
  - the 72-10 CLASS findings carried forward (the three BASELINED renames at 72-COMPARE.md:168-170);
  - anything new, each as its own finding.
- Measure per-shard seconds. If any shard is ≥ 3600 s, apply § Re-sharding rule: re-assign, then re-run all six. That
  closes SHARD3-RESHARD and GI-07(a). It may double the phase's wall time; the plan should state this up front.
- This phase also discharges OA-SUITE (first half), OA-D7810 (the real-render store legs run), and the AUD70-3
  evidence.
- No commit lands during either run (trap 14).

**Phase 80: The disposition sitting (records only; a blocking developer checkpoint).**
- One record retires the Q4 record-only debt, with § 4's measured extents: META-66/67/70, NYQ-66, AUD67-4, AUD70-2,
  AUD67-6, AUD70-4, AUD67-1 and AUD67-5.
- The same sitting asks for an accept-by-ruling on each agent-proposed ACCEPT row:
  - IN-06, IN-07 (sub-points), GI-04, DEMO0-TIMEOUT;
  - CR77-IN-04, CR77-IN-05, CR77-IN-07, CR78-IN-04;
  - OA-DEMO0-3, OA-7609, OA-I2, OA-78D2, OA-78D3, AUD70-3;
  - CR72-CR-01, CR72-CR-02, CR72-WR-01, CR72-WR-02, CR72-WR-04, CR72-IN-03, CR72-IN-04, CR72-IN-05, CR72-IN-06.
- Each is asked through the orchestrator's own AskUserQuestion and never auto-approved. A partial ruling closes only
  what it names.
- A row the developer declines to accept moves to Phase 81 or 82 as a FIX.
- This can be prepared while Phase 79 runs, but is committed only after the baseline's runs end.
- It confirms OA-SYNTH as closed (f925311a6a, e904ffacef).

**Phase 81: demo5 contract hardening** (`src/hayes_verify/demo5_labels.py`, `demo5_read_model.py`, `demo5_report.py`,
`docs/demo5/RESULTS.schema.json`, and their tests).
- FIX rows: IN-01, IN-02 with GI-01, IN-03, IN-04, IN-05 with GI-06, IN-07 (`$id`), GI-02, GI-05, GI-07(b), CR77-WR-04,
  CR77-IN-01, CR77-IN-02, CR77-IN-03, CR77-IN-06.
- Each plan's verify set holds the touched demo5 tests plus `tests/test_demo5_purity.py`, the D5GOV-01 four if a test
  file is created, and `tests/test_lint_line_length_regression.py`.
- **Decide up front** how the real-render pin (trap 7) is checked: a ruling to run `tests/test_demo5_real_render.py`
  in the last plan's verify set, or rely on the Phase 83 suite. GI-05 and IN-01 are the two most likely to trip on the
  real data.

**Phase 82: Driver, run-service and governance-test hardening.**
- Files: `scripts/demo5_real_render.py`, a new `tests/test_demo5_real_render_driver.py`,
  `tests/test_demo5_real_render.py` (WR-05 and IN-02, non-store legs only), `src/hayes_verify/run_service_entry.py`
  (`:1007` only), `tests/test_v67_run_package.py`, `tests/test_run_service_store_gates.py`,
  `tests/test_v67_consumption_record.py` and `tests/test_demo1a_profile_boundaries.py`.
- FIX rows: CR78-WR-01..05, CR78-IN-01..03, CR72-WR-03, CR72-IN-01, CR72-IN-02, CR72-IN-07, CR72-IN-08.
- Plus any CR72 or DEMO0 row the developer declined to accept in Phase 80.
- Traps: the new test file's shard and estimates entry (trap 6); never touch a regen candidate (trap 2); a
  run_service_entry edit runs the crash matrix, `test_run_service_entry_gates.py`, the regen test and the closing
  packets that read `run_service_entry.py` (`tests/v6_closing_packet.py:1579`, `tests/v62_closing_packet.py:145`,
  `tests/test_run_service_applicability_pin.py:158`).

**Phase 83: End-of-milestone suite and disposition closure.**
- Run the full six-shard suite again in the background (Q5).
- Compare it with the Phase 79 baseline. No unregistered red is allowed (Q6).
- Write a disposition table that maps each of the 65 rows to its fixing commit and named test, or to its Phase 80
  ruling.
- Then close the milestone by hand, following the precedent.

If DEMO0-TIMEOUT is not accepted, it is L. Give it its own phase between 82 and 83, because it touches mutation-pinned
code (trap 10) and its proof needs the demo0 subprocess builds, about 13 min each.

---

## 6. ALREADY-CLOSED claims and how to reproduce them

1. **OA-SYNTH text residual (13 -> 14).**
   - Run `git show f925311a6a -- .planning/PROJECT.md`. The `-` line has `13 of the 21`, the `+` line has `14 of the
     21 controls (count corrected under Q11)`.
   - Run `git show e904ffacef`. It changes the REQUIREMENTS Out-of-Scope row "for 13 controls" -> "for 14 controls
     (count corrected under Q11)".
   - At HEAD, `grep -n "13 of\|14 of" .planning/PROJECT.md` shows `:42` reading 14.
2. **AUD67-2 (out of scope, confirmed).** `b86df7507a` touches `tests/suite_shards.json`
   (`git show --stat b86df7507a`). `tests/test_v67_outcome_record.py` is in shard-1's file list. By import:

   ```
   ./.venv/Scripts/python.exe -B -c "import sys,json; sys.path.insert(0,'tests'); import test_suite_shard_partition as t; from pathlib import Path; m=json.load(open('tests/suite_shards.json')); print(t.partition_problems(m, t.discover_test_files(Path('.'))), t.manifest_shape_problems(m), t.ceiling_problems(m))"
   ```

   It printed `[] [] []`.
3. **Part of IN-07 (category enum vs table), already covered.** `tests/test_demo5_results_schema.py:460`
   `assert defs["category_ref"]["properties"]["category"]["enum"] == table_categories()`. It was introduced by
   9df2e9af2d, before the 76 review (`git log -S'defs["category_ref"]["properties"]["category"]["enum"] ==
   table_categories()' -- tests/test_demo5_results_schema.py`). The rest of IN-07 stays open.

---

## 7. Uncertain points

- **CR72 v6.7 rows proposed ACCEPT.** "Moot" rests on four facts: the record and marker exist, the store holds one
  SEALED run (78-RENDER-RECORD.md listing), and the authorization expired. I did not list the store itself. The
  developer may still prefer the generic fixes (CR-01's close-marker check applies to any future authorization that
  reuses the pattern).
- **GI-05 and IN-01.** Whether the real v6.7 data passes the stricter checks was not run here. Only the real-render
  store legs can tell (trap 7).
- **CR72-WR-03.** It is green at HEAD (`[]`), but it reads Wave 2D's untracked `evaluator_registry.py`. A future
  Wave 2D edit could turn it red for reasons unrelated to v7.1.
- **Shard-3 reshard.** If the baseline measures every shard under 3600 s (the 72-10 slowdown was machine-wide, 1.2-1.8x
  on all shards), no reshard is triggered by the rule. Then the item closes on measurement alone. Whether that
  satisfies R72-E23's "carry reshard" is for the developer. If any shard is ≥ 3600 s, the rule's mandatory re-run
  doubles Phase 79.
- **OA-DEMO0-3 and DEMO0-TIMEOUT.** Their outcome in the baseline depends on the sibling EMS checkout's live HEAD and
  on machine load. The guard blocks reading EMS, so I did not check it.
- **Counting choice.** IN-07 is counted as FIX: its `$id` part is a FIX and its other sub-points are ACCEPT. If the
  developer wants them split, add one ACCEPT row.

---

## 8. Commands run (all read-only)

- File reads and `git log`, `git show --stat`, `git diff -U0`, `git ls-files --others`.
- `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` gave `PLANS 31`, `PROBLEMS 7`.
- Imports with `-B`:
  - `run_service_entry.paths_overlap` probes;
  - the `demo5_labels` prefix probes;
  - the `demo5_report.DERIVATION_NAMES` length (14);
  - the `demo5_report_support` posix-root probe;
  - `test_demo1a_profile_boundaries.untracked_fallback_bypasses()` (`[]`);
  - the `test_suite_shard_partition` helpers (`[] [] []`);
  - the `test_ems_v2_output_regen` candidate set (19 paths).
- One pytest node:
  `./.venv/Scripts/python.exe -B -m pytest -q -p tests.aa4_suite_netblock "tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record"`
  gave `1 passed in 11.82s`. A pytest process check before it read 0.
- `measure_records.py` in the scratchpad (§ 4).
