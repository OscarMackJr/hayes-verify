---
phase: 11
slug: controls-that-actually-enforce
status: draft
threats_found: 73
threats_closed: 73
threats_open: 0
asvs_level: 1
created: 2026-09-09
audited: 2026-09-09
audited_by: gsd-security-auditor
---

# Phase 11 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Register source.** The 8 `<threat_model>` blocks in `11-01-PLAN.md` … `11-08-PLAN.md`.
**73 unique threat IDs — 63 `mitigate`, 10 `accept`, 0 `transfer`.**

Phase 11's IDs carry a **letter suffix** (`T-11-01-a` … `T-11-08-i`), not a terminal digit. An
extractor anchored on `T-11-\d+$` reports zero threats for this phase — a silent fail-open of
exactly the shape this phase exists to close. The regex used here was `T-11-\d+-[a-z]`, then
de-duplicated per source plan against cross-referencing mentions (a naive
`\bT-11-\d+[a-z-]*\b` sweep over-counts to 80, because plans 11-02 and 11-03 cite T-11-01-f,
T-11-05-g, T-11-06-h and T-11-03-e inside their own mitigation cells).

**Audit standard applied.** `CLAUDE.md` § *Threat models: a mitigation must name what enforces it*.
Every `mitigate` row's named check was resolved to a real symbol, a real schema/source constraint,
or a command re-executed during this audit. Every `accept` row was checked for a written rationale.
Documentation and intent were not accepted as evidence; a row whose named mechanism could not be
located is OPEN regardless of whether the invariant currently holds.

---

## Trust Boundaries

Consolidated from the eight plans' own `## Trust Boundaries` tables.

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| A `# enforced-by:` citation → the enforcement it asserts | The phase's central boundary: a citation is untrusted input until **both** resolution and reference are proven | Test-file path + test function name (public identifiers) |
| Comment prose → the control a reader believes exists | The WARNING-1 defect class; a comment edit in a live module is the highest-leverage place to reintroduce it | Governance prose above module-level constants |
| Adapter `PORT_*` constants → the reader's `_REASON_PREFIX_BY_STREAM` | A hand-typed table restating a fact living in three other modules; drift reaches production in `_verify_envelope_provenance` | Reason-code prefix literals |
| The gate's own vocabulary and discovery set → what the gate can ever detect | A narrowed vocabulary or a shrunken swept surface silently reduces the gate to a no-op | 10 regex stems; 8 module stems |
| Phase 10's test module → this gate's four imported helpers | The gate depends on functions it does not own, in a file a later phase may edit | Call-graph and citation-resolution primitives |
| `stream_identity_authority`'s `{__future__, typing}` closure | Pinned by both a subset and an exact-set check; one added import breaks two shipped tests and D11-05's rationale | Import statements |
| This phase → another phase's shipped governance records | Editing a closed phase's documents; bounded to two Phase 9 passages | Architectural prose |
| A checkpoint record → any agent | CLAUDE.md forbids both authoring a ruling not given and un-recording one that was | Human rulings |
| Executing agent → protected worktree | 7 modified / 249 untracked Wave 2D paths that no task may disturb (T-1-11) | Tracked/untracked file state |
| Repository source text → the gate's AST/regex analyser | Only this repository's own committed source reaches `ast.parse`; no external input | Python source |

---

## Threat Register

Evidence cites the file and symbol actually located. `EC` = check re-executed during this audit.
`REC` = one-shot execution-time check whose command and output are recorded in the plan SUMMARY.

### Plan 11-01 — CONTROL-01: the reason-prefix oracle (8 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-01-a | Tampering | mitigate | `tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` — AST-resolved; asserts key set `== {aa4,ruby,cpp3}` and `table_value == derived` per stream. **EC:** 38 passed | closed |
| T-11-01-b | Tampering | mitigate | `…::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code` — leg 2 asserts `mutated_prefix != reader_module._REASON_PREFIX_BY_STREAM["aa4"]`, so the equality pin itself is observed capable of failing. **EC** | closed |
| T-11-01-c | Tampering | mitigate | `…::test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream` **plus** `assert len(codes) >= 2` inside `_common_prefix_of` — both located in source. **EC** | closed |
| T-11-01-d | Repudiation | mitigate | **EC (re-run live this audit):** `ast.get_source_segment` over `test_the_reason_vocabularies_do_not_overlap_across_streams` and `_derived_reason_prefix` → `False`, `False`. Permanent form `tests/test_portfolio_enforced_claim_gate.py::test_the_reference_walk_catches_the_warning_one_historical_citation` exists (line 721) and passes | closed |
| T-11-01-e | Tampering | mitigate | **REC, with disclosed divergence** — see § *Deviations Noted* below. Commands ran; `grep -c "^ M"` printed **8, not 7**, and `git status --porcelain=v1 -- src/` printed **two `??` lines, not nothing**. Both divergences named and causally explained in `11-01-SUMMARY.md` § *Worktree Preservation* at the time | closed¹ |
| T-11-01-f | Tampering | mitigate | **EC:** `grep -nE "(^\|[^/])\bpython[ .]" 11-01-PLAN.md \| grep -v venv` → 0 lines | closed |
| T-11-01-g | Information disclosure | accept | Rationale written in the register; see Accepted Risks Log AR-01 | closed |
| T-11-01-h | Denial of service | accept | Rationale written in the register; see Accepted Risks Log AR-02 | closed |

### Plan 11-02 — CONTROL-03: the analyser and the frozen vocabulary (11 threats)

All symbols below are in `tests/test_portfolio_enforced_claim_gate.py`.

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-02-a | Tampering | mitigate | `::test_the_swept_module_surface_equals_the_declared_eight_modules` (line 143) pins glob-derived stems `==` `_SWEPT_MODULE_STEMS` (line 104) via `_discovery_drift`; `_swept_module_files` line 130 raises `"…-- vacuous derivation"` on empty. **EC:** 8 modules | closed |
| T-11-02-b | Tampering | mitigate | `::test_the_swept_module_discovery_pin_is_not_vacuous` (line 163) drives `_discovery_drift` over a narrowed **and** a widened synthetic set, asserting the exact difference each way. **EC** | closed |
| T-11-02-c | Tampering | mitigate | `::test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored` (line 401); `==` pin against a literal re-written in-test at lines 409-419; re-fires on all 4 `_HISTORICAL_CLAIM_TEXTS` (frozen string literals, lines 250-290, not re-read from the tree). **EC** | closed |
| T-11-02-d | Tampering | mitigate | Same test, lines 432-439: `_claim_phrases_in("hayes_verify") == frozenset()` and the path-containing variant `== frozenset()`. **EC** | closed |
| T-11-02-e | Tampering | mitigate | `::test_the_claim_text_extractor_reads_a_block_a_blank_line_boundary_and_an_attribute_docstring` (line 442) — synthetic source with 6-line block, blank-separated neighbour, attribute docstring, lowercase assignment, function-scoped assignment; all five outcomes asserted (lines 479-492). **EC** | closed |
| T-11-02-f | Tampering | mitigate | `_attribute_docstring_below` (line 330) folded into `ModuleConstant.claim_text` (line 211); THIRD_CONSTANT docstring leg at line 490. **EC** | closed |
| T-11-02-g | Tampering | mitigate | `::test_the_analyser_fires_on_a_synthetic_unmarked_claim` (line 495) — catches the unmarked case, then discriminates the marked variant to exactly one `MarkerCitation`. **EC** | closed |
| T-11-02-h | Denial of service | mitigate | **EC:** `grep -c "tmp_path" tests/test_portfolio_enforced_claim_gate.py` → `0` | closed |
| T-11-02-i | Tampering | mitigate | **EC:** plan-doc grep → 0 lines. Durable half `::test_this_gate_file_names_no_bare_python_invocation` (line 927) exists and passes | closed |
| T-11-02-j | Tampering | accept | Rationale written; recorded in `11-CONTROL-DECISIONS.md:231-239` **and** the gate module docstring lines 57-62. See AR-03 | closed |
| T-11-02-k | Elevation of privilege | mitigate | `::test_the_gate_file_name_clears_every_prior_phase_name_marker` (line 180); bare import `from test_aa4_suite_lint import _PRIOR_PHASE_NAME_MARKERS` (line 72) fails at collection on rename; non-empty assertion line 186. **EC** | closed |

### Plan 11-03 — CONTROL-03: the reference walk (10 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-03-a | Repudiation | mitigate | `::test_the_reference_walk_catches_the_warning_one_historical_citation` (line 721) — asserts, in one test, `_constant_is_referenced_by(...) is False` **and** `_marker_resolution_failure(...) is None` against the real historical citation. **EC** | closed |
| T-11-03-b | Tampering | mitigate | `::test_the_reference_walk_accepts_a_direct_and_an_attribute_reference` (line 767) — proves both match forms `True` against shipped code. **EC** | closed |
| T-11-03-c | Tampering | mitigate | `::test_the_reference_walk_rejects_a_name_that_appears_only_in_prose` (line 824); `_constant_is_referenced_by` matches only `ast.Name`/`ast.Attribute` (lines 714-717), never `ast.Constant`. **EC** | closed |
| T-11-03-d | Tampering | mitigate | `::test_the_reference_walk_follows_a_helper_the_test_calls` (line 794) — called variant `True`, defined-but-uncalled variant `False`. **EC** | closed |
| T-11-03-e | Elevation of privilege | mitigate | `::test_the_imported_citation_helpers_still_behave_as_this_gate_assumes` (line 576) — 4 legs incl. stem-vs-function discrimination, plus a non-empty `_test_module_stems()` guard (line 589). **EC** | closed |
| T-11-03-f | Spoofing | mitigate | `::test_a_marker_naming_a_real_test_in_the_wrong_file_is_not_resolved` (line 650) — right test / wrong file must fail, right file must pass. **EC** | closed |
| T-11-03-g | Tampering | mitigate | **EC:** `_CITATION_SOURCE_FILES` occurs on exactly one line (77) of the gate file and that line is a comment → non-comment count `0` | closed |
| T-11-03-h | Tampering | mitigate | **EC:** plan-doc grep → 0 lines; durable half line 927 | closed |
| T-11-03-i | Denial of service | mitigate | **EC:** `grep -c "tmp_path"` → `0` | closed |
| T-11-03-j | Tampering | accept | Limit written into `_constant_is_referenced_by`'s own docstring, lines 695-702, labelled `T-11-03-j, accept disposition`. See AR-04 | closed |

### Plan 11-04 — the blast-radius inventory (7 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-04-a | Repudiation | mitigate | `11-CLAIM-INVENTORY.md` § *Measurement* records a verbatim command that does `import test_portfolio_enforced_claim_gate as g` and calls `g._swept_module_files()`, `g._module_level_constants`, `g._claim_phrases_in`, `g._enforced_by_markers_in` — the shipped helpers, not a reimplementation. **EC (re-run this audit):** `modules 8`, `constants 115` — matches the record exactly | closed |
| T-11-04-b | Repudiation | mitigate | `measured_against_commit: b8018fbe54b927cb40874e54dd1bf6e15b417bdb` in the inventory frontmatter; **REC:** `git status --porcelain=v1 -- src/ tests/` showed zero `M` entries both tasks. Wave ordering (11-04 = wave 3; 11-05/06/07 = wave 4+) confirmed in ROADMAP wave assignment | closed |
| T-11-04-c | Tampering | mitigate | `11-CLAIM-INVENTORY.md` § *Deliberately Excluded Vocabulary* (line 125) enumerates the cost of excluding `pinned`/`checked` with its own re-runnable command; **REC:** `shipped 12 / widened 19 / added 7`. Further narrowing blocked by the `==` pin at gate line 409 | closed |
| T-11-04-d | Repudiation | mitigate | **EC:** all 12 rows of § *Per-Hit Disposition* carry a non-empty `Rationale` cell; every `Disposition` is one of the 4 enumerated values (`MARKER`, `REWORD`, `REWORD + MARKER`, `STRENGTHEN-THEN-MARKER`). Plans 11-05/11-06/11-07 cite row numbers in their tasks | closed |
| T-11-04-e | Tampering | mitigate | **REC:** both tasks' `git status --porcelain=v1 -- src/ tests/` — only pre-existing untracked Wave 2D paths, zero modified-tracked | closed |
| T-11-04-f | Tampering | mitigate | **EC:** `grep -nE "(^\|[^/])\bpython[ .]" 11-CLAIM-INVENTORY.md \| grep -v venv` → 0 lines | closed |
| T-11-04-g | Information disclosure | accept | Rationale written; see AR-05. Independently corroborated by this audit's credential sweep (below) | closed |

### Plan 11-05 — the reader's comment retrofit (8 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-05-a | Repudiation | mitigate | **REC:** `_marker_resolution_failure`/`_constant_is_referenced_by` probe printed `None True`. Continuous form `::test_every_claimed_module_level_constant_names_a_test_that_reads_it` (line 852). **EC (full sweep re-run this audit):** offenders `{}`; the `stream_portfolio_reader.py:134` marker resolves and genuinely references `_REASON_PREFIX_BY_STREAM` | closed |
| T-11-05-b | Tampering | mitigate | **REC:** comment-only diff filter over `HEAD~1..HEAD` printed nothing; import-line count `0` | closed |
| T-11-05-c | Tampering | mitigate | **REC:** `pytest tests/test_stream_portfolio_reader.py tests/test_portfolio_certification_gate.py tests/test_portfolio_purity.py -q` → `98 passed`; import-line diff count `0`, preserving the real-impure-module non-vacuity control | closed |
| T-11-05-d | Repudiation | mitigate | **EC:** `grep -c "test_the_reason_vocabularies_do_not_overlap_across_streams"` → `0`; `grep -c "already-proven"` → `0` | closed |
| T-11-05-e | Tampering | mitigate | **EC:** analyser probe over the eight swept modules → unmarked-claim list `[]`; no spurious new unmarked claim in this file | closed |
| T-11-05-f | Tampering | mitigate | **EC:** `grep -nE "\.py:[0-9]+" src/hayes_verify/stream_portfolio_reader.py` → empty | closed |
| T-11-05-g | Tampering | mitigate | **EC:** plan-doc grep → 0 lines | closed |
| T-11-05-h | Elevation of privilege | mitigate | **REC:** import-line diff count `0`; the module's import block is byte-identical, so no live comprehension over adapters was introduced | closed |

### Plan 11-06 — CONTROL-02: the documented absence (10 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-06-a | Repudiation | mitigate | `tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority` — located; asserts `len(discovered) > 1` before asserting the absence, and its failure message directs the author to update the docstring in the same change. **EC:** passes; live re-check found no production import | closed |
| T-11-06-b | Tampering | mitigate | `…::test_the_identity_authority_import_sweep_fires_on_a_synthetic_importer` — drives `_import_targets` over an importing and a non-importing in-test source. **EC** | closed |
| T-11-06-c | Tampering | mitigate | **REC:** `git diff -U0 … \| grep -cE "^[+-][[:space:]]*(import\|from) "` → `0`. Durable pins located: `tests/test_stream_adapters_purity.py::test_stream_identity_authority_import_closure_is_allowlisted` (line 99) and `::test_stream_identity_authority_closure_is_exactly_the_two_allowed_modules` (line 123) | closed |
| T-11-06-d | Repudiation | mitigate | **REC:** probe printed `None True`. **EC:** live full sweep confirms the `stream_identity_authority.py:83` marker resolves and references `MODULE_NAME_BY_STREAM` | closed |
| T-11-06-e | Tampering | mitigate | **EC (re-run live this audit):** `ast.get_source_segment` over `test_the_stream_tables_match_the_adapters` → added equality form `REASON_PREFIX_BY_STREAM == {` present **and** the cross-stream non-membership `code.startswith(other_prefix)` loop retained | closed |
| T-11-06-f | Tampering | mitigate | **EC:** `grep -c "def _derived_reason_prefix" tests/test_stream_identity_authority.py` → `0`; `grep -c "from test_stream_portfolio_reader import"` → `1` | closed |
| T-11-06-g | Spoofing | mitigate | **EC:** `grep -c "assert_pure\|import_closure" tests/test_stream_identity_authority.py` → `0`; the sweep uses `_import_targets` | closed |
| T-11-06-h | Tampering | mitigate | **EC:** plan-doc grep → 0 lines | closed |
| T-11-06-i | Elevation of privilege | mitigate | Enforcing form is T-11-06-a's test, which turns red on the first production importer. **REC:** import-diff `0`; `tests/test_portfolio_certification_gate.py` in the plan verification. **EC:** no production module imports the authority today | closed |
| T-11-06-j | Information disclosure | accept | Rationale written; see AR-06. Corroborated by the credential sweep | closed |

### Plan 11-07 — the nine-hit retrofit and the real-surface sweep (10 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-07-a | Repudiation | mitigate | `11-07-SUMMARY.md` § *Task 1: The Red Observation* records the inverted-exit-code command, **exit code 1**, the verbatim 9-offender `AssertionError`, and a row-by-row match table to `11-CLAIM-INVENTORY.md` rows 1-9 with "No divergence" stated. This is a genuine observed-to-fail record, not an assertion | closed |
| T-11-07-b | Tampering | mitigate | `::test_every_claimed_module_level_constant_names_a_test_that_reads_it` asserts `len(files) == 8` (line 903) and `len(all_constants) >= _MINIMUM_SWEPT_CONSTANTS` (line 908, floor `100` at line 849) **before** asserting `offenders == {}` (line 914). **EC:** 8 modules, 115 constants, offenders `{}` | closed |
| T-11-07-c | Tampering | mitigate | `_CLAIM_PHRASE_STEMS` still the frozen ten, `==`-pinned at gate line 409 and re-fired on 4 frozen historical texts. **EC:** live sweep is green with the vocabulary unmodified — the offender list reached `[]` through markers/rewordings, not loosening | closed |
| T-11-07-d | Repudiation | mitigate | **EC:** `grep -c "CITED_FIELD_PATHS" tests/test_stream_adapter_ruby.py` → `8` (≥ 1). Inventory row 8's disposition is STRENGTHEN-THEN-MARKER; the claim was made enforced, not retracted | closed |
| T-11-07-e | Tampering | mitigate | **REC:** five per-file comment-only diff filters all printed nothing; `git diff -U0 -- src/ \| grep -cE "^[+-][[:space:]]*(import\|from) "` → `0` | closed |
| T-11-07-f | Repudiation | mitigate | **EC:** `grep -rc "Task 2's own fixture suite" src/hayes_verify/` → `0` for every file in the directory | closed |
| T-11-07-g | Tampering | mitigate | `::test_this_gate_file_names_no_bare_python_invocation` (line 927), scoped to `(Path(__file__).resolve(),)` (line 946), with the non-vacuity leg asserting at least one **bound** invocation (lines 955-961). **EC:** passes | closed |
| T-11-07-h | Tampering | accept | Disposition written into the gate file's own docstring (lines 57-62) and into `11-CONTROL-DECISIONS.md:231-239`. See AR-07 | closed |
| T-11-07-i | Elevation of privilege | mitigate | **EC:** `grep -c "def _bare_python_invocations" tests/test_portfolio_enforced_claim_gate.py` → `0`; the helper is imported at line 73 from `test_d8_closure_interpreter_binding`, proving copy/re-root did not occur | closed |
| T-11-07-j | Information disclosure | accept | Rationale written; bounded by the per-file comment-only diffs. See AR-08. Corroborated by the credential sweep | closed |

### Plan 11-08 — the Phase 9 reconciliation and the validation contract (9 threats)

| Threat ID | Category | Disposition | Evidence found | Status |
|-----------|----------|-------------|----------------|--------|
| T-11-08-a | Tampering | mitigate | **REC:** `git diff --stat -- .planning/phases/09-…/` → exactly 2 files (`09-02-PLAN.md`, `09-CONTEXT.md`), 16 insertions / 4 deletions, confirmed twice; `git status --porcelain=v1 -- <dir> \| wc -l` → `2` | closed |
| T-11-08-b | Repudiation | mitigate | **REC:** `git diff -- .planning/phases/09-…/ \| grep -ci "checkpoint\|approved\|ruling"` → `0` | closed |
| T-11-08-c | Spoofing | mitigate | No task in plan 11-08 creates a checkpoint (verified against the plan's `<tasks>` block). **EC:** all occurrences of `approved`/`ruling` in `11-CONTROL-DECISIONS.md` are at lines 99 (the grep command itself), 110 and 112 — both prose occurrences sit inside the sentence "**No ruling was authored…**" | closed |
| T-11-08-d | Repudiation | mitigate | **EC (re-run live this audit):** resolution sweep using `_collected_test_function_names` imported from `tests/test_portfolio_envelope_boundary_agreement.py` over every `tests/<file>.py::<test_name>` citation — `11-CONTROL-DECISIONS.md` 10 citations, `11-VALIDATION.md` 11, `11-CLAIM-INVENTORY.md` 11; **unresolved `[]` in all three** | closed |
| **T-11-08-e** | **Repudiation** | **mitigate** | **RESOLVED 2026-09-09 by reverting the flag.** The row's named check was never wrong; `nyquist_compliant: true` was set at `11-VALIDATION.md:5` without its third named command (`pytest -q` reporting 0 failed) ever being run — and that figure was never observed anywhere in Phase 11, both recorded runs being `1 failed, 1281 passed`. On the developer's instruction of 2026-09-09 the flag was reverted to `false` under `11-VALIDATION.md`'s own revert clause, which names the orchestrator as the agent to make it. The contract now records the criterion as unevidenced, which is true, rather than asserting a compliance the measurements never showed. See § *Register Corrections*. | **closed (flag reverted)** |
| T-11-08-f | Tampering | mitigate | **EC:** `grep -cF "\| TBD \|" 11-VALIDATION.md` → `0`; the Task 3 `<verify>` command at `11-08-PLAN.md:281` exits 1 on any surviving `\| TBD \|` and on an unset nyquist flag | closed |
| T-11-08-g | Tampering | mitigate | **EC:** `grep -nE "(^\|[^/])\bpython[ .]" 11-VALIDATION.md \| grep -v venv` → 0 lines. The same check over `11-CLAIM-INVENTORY.md` and `11-CONTROL-DECISIONS.md` also → 0 | closed |
| T-11-08-h | Elevation of privilege | accept | Rationale written, and it explicitly invokes this repository's own rule ("no executable check can settle whether reworded prose changed a decision's meaning… this repository's rule is that a `mitigate` row must name a runnable check or say `accept`") while naming the blast-radius bounds that *are* enforced. See AR-09 | closed |
| T-11-08-i | Information disclosure | accept | Rationale written; see AR-10. Corroborated by the credential sweep | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open Threats

## Register Corrections — 2026-09-09

`T-11-08-e` is closed by **reverting the flag it guarded**, not by rewriting the row.

That distinction was the point of the note below, which was written when the row was still open and
is retained unedited beneath this section. Twelve sibling rows across Phases 10, 12 and 14 were
closed by correcting register text, because each named a mechanism that did not enforce what it
claimed. This row named its check correctly. The defect was that the flag was set without running
it, so no wording could have closed it honestly — only changing the fact could.

**Resolution.** On 2026-09-09 the developer instructed the revert, and
`11-VALIDATION.md`'s own sign-off item had already written the clause for precisely this case:
*"this flag and this sign-off item must be reverted to `false` before the phase is considered
closed; that correction is the orchestrator's to make, since it is the agent performing that run."*
The flag now reads `false`, the sign-off item is unticked with the original text retained and the
full reasoning recorded in place, and the Approval paragraph names the exception.

**Two triggers, the second more serious than the first.** The phase-close full-suite run was never
performed at all — so the condition was never evaluated, rather than evaluated and passed. And the
substitute evidence does not establish the substituted-for claim: both recorded runs were
`1 failed, 1281 passed`, so the required *"0 failed"* was never observed in Phase 11, while the
disclosure cited those runs as though they were green.

**Why re-running was not the remedy.** The stated bar is "0 failed", and two tests are permanently
red under D2's accepted residual. A fresh run returns `2 failed` while the repository sits in exactly
the state the developer approved — the condition became unmeetable as written the moment D2 landed.
Re-earning the flag needs an amended condition excepting D2's two named residuals plus a fresh
full-suite budget; neither is claimed here, and **D2 is not re-opened.**

**Scope of what the revert asserts.** It says this frontmatter flag is unevidenced. It does not say
Phase 11's coverage is inadequate — this audit resolved 62 of 63 `mitigate` rows to real symbols by
AST parse, the 63rd being a deliberate absence a threat requires to be absent. The phase named
"Controls That Actually Enforce" shipped no phantom gate.

---

### T-11-08-e — `nyquist_compliant: true` set with 2 of 3 named commands executed


> **Register review 2026-09-09 — this row is deliberately left OPEN, and no register-text fix can
> honestly close it.**
>
> The other twelve rows the six-phase audit opened were closed by correcting register text: each
> named a mechanism that did not enforce what it claimed, and each had a real enforcing check that
> could be named instead. **This row is different in kind.** Its named check is not wrong — three
> commands, correctly stated, and the third genuinely establishes the property. What went wrong is
> that `nyquist_compliant: true` was set at `11-VALIDATION.md:5` without the third command being
> run. Rewriting the cell would not change that; it would only make the register agree with an
> unmet condition, which is the substitution this repository's rules exist to prevent.
>
> **A complication that post-dates the audit and narrows the options.** The obvious remedy — run the
> suite — cannot work. `11-VALIDATION.md:42` states the condition as *"1263 + N passed, **0
> failed**"*, and two tests are permanently red under D2's accepted residual (developer ruling,
> 2026-09-09). A fresh full-suite run today yields `2 failed`, so it fails the literal condition
> while the phase is in exactly the state the developer approved. The condition as written became
> unmeetable the moment D2 was accepted, and nothing in Phase 11 caused that.
>
> **This is therefore a developer decision, not an audit finding to close.** Three coherent routes,
> stated without a recommendation being made on the developer's behalf:
>
> 1. **Revert the flag** to `nyquist_compliant: false`, which is `11-VALIDATION.md`'s own stated
>    revert condition and needs no new authority.
> 2. **Amend the condition** to account for D2 — e.g. "0 failed other than D2's two named accepted
>    residuals" — and then run the suite against the amended bar. This requires a fresh full-suite
>    budget; the current one is spent.
> 3. **Accept in writing**, recording that the flag rests on two of three commands plus the
>    substitute evidence, with the gap disclosed.
>
> What must not happen is the flag staying `true` with the gap undisclosed, which is the present
> state. Note the substitute evidence does not establish the substituted-for claim: `11-07-SUMMARY.md`
> records both full-suite runs as `1 failed, 1281 passed`, so *"0 failed"* was never observed
> anywhere in Phase 11, and the disclosure cites those runs as though they were green.
>
> **D2 is not re-opened, re-ruled, or treated as suspect by any of the above.**

**Severity: BLOCKER by classification rule; disclosure-quality gap in substance.**

The mitigation cell reads: *"Task 3's acceptance criteria require three named commands to be run and
their outputs recorded **before the flag may be set**: `./.venv/Scripts/python.exe -m pytest -q`
reporting 0 failed, `git status --porcelain=v1 | grep -c "^ M"` printing 7, and
`git status --porcelain=v1 | grep -c "^??"` printing 249; Task 3's verify command additionally fails
while any `| TBD |` row remains."*

`nyquist_compliant: true` **is** set in `11-VALIDATION.md`'s frontmatter. Verified this audit:

- `| TBD |` count → `0` ✅ (and the verify command that enforces it exists)
- worktree `7` / `249` → recorded in `11-08-SUMMARY.md` § *Worktree Invariant* ✅
- **`pytest -q` reporting 0 failed → not run** ❌

`11-08-SUMMARY.md` § *Deviations from Plan* and `11-VALIDATION.md` itself both disclose this. The
executor was given an explicit, more specific session instruction not to run the full suite (the
orchestrator was to run it as the phase-close gate, and concurrent runs in this tree delete each
other's pinned `--basetemp`). The flag was set on a stated three-point evidentiary basis with a
written revert condition.

**Why this is nevertheless recorded OPEN, not closed:**

1. The mitigation's own wording is a precondition ("before the flag may be set"), and the
   precondition was not met. Recording it closed would make this audit assert an execution that did
   not occur — the T-1-07 shape in miniature.
2. The substitute evidence does not actually establish the named assertion. `11-07-SUMMARY.md`
   § *Full-Suite Runs* records **two** runs, each `1281 passed` **plus one failure**
   (environmentally explained, in files this phase never touched). **"0 failed" was never literally
   observed anywhere in Phase 11.** The disclosure is honest; the substituted evidence is weaker
   than the substituted-for assertion, and that gap is not itself disclosed.

**Why this is materially unlike the Phase 1 defect this rule exists to catch:** the named control
exists, is runnable today, and was consciously not run under a superseding instruction — with the
non-run written into the very artifact whose flag depends on it. This is not a phantom gate.

**Remedy (orchestrator-side; no code change):** run the phase-close full suite and record its
result against `11-VALIDATION.md`'s sign-off item, **or** revert `nyquist_compliant` to `false` per
that document's own stated revert condition. Either action closes T-11-08-e. Note that two tests are
red at HEAD (`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`,
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module`) under Phase 14's genuine
developer ruling of 2026-09-09 (`deferred-items.md` D2) — an accepted residual outside Phase 11's
surface, and not on its own a trigger of the revert condition, which is scoped to non-environmental
failures.

**This audit did not run the full suite** (budget exhausted per the audit brief) and therefore could
not close this row by executing the missing command itself.

---

## Deviations Noted

Recorded for completeness. Neither is a phantom control; both are named checks that ran and whose
divergent output was disclosed at the time.

**¹ T-11-01-e — named assertion values not met, divergence explained.**
The mitigation names two post-commit assertions: `grep -c "^ M"` prints 7, `grep -c "^??"` prints
249, plus Task 2's `git status --porcelain=v1 -- src/` printing nothing. `11-01-SUMMARY.md`
§ *Worktree Preservation* records that the first printed **8** — the seven Wave 2D paths plus
`.planning/STATE.md`, already modified by the phase's own context-gathering session — and that
Task 2's `src/` check printed **two `??` lines** (`src/hayes_verify/evaluator_families/`,
`src/hayes_verify/evaluator_registry.py`), both pre-existing untracked Wave 2D paths already inside
the unchanged 249 baseline. The mitigation's protective *intent* (no Wave 2D tracked path
disturbed) was verified and additionally corroborated by
`git diff --diff-filter=D --name-only HEAD~3 HEAD` returning empty. Later plans in the phase
(11-04, 11-05, 11-06, 11-08) all recorded the literal `7` / `249`.

**² No `## Threat Flags` section exists in any of the eight SUMMARY files.**
See § *Unregistered Flags*.

---

## Unregistered Flags

**None declared — because the channel was never used.** A repository-wide grep for `Threat Flags`
across `.planning/phases/11-controls-that-actually-enforce/` returns nothing; not one of the eight
`*-SUMMARY.md` files emitted the section. New attack surface arising during implementation would
therefore not have been captured by that channel.

**WARNING (non-blocking):** absence of the section is not evidence of absence of new surface. This
audit compensated by sweeping the phase's own implemented surface directly rather than relying on
the executor's self-report:

| Compensating sweep | Result |
|---|---|
| Credential/key-material patterns (private keys, `ghp_` tokens, `api_key=`, `secret=`, `password=`) across the 3 test files, the 7 edited `src/` modules, and all 11 phase documents | no matches |
| Every `# enforced-by:` marker in `src/hayes_verify/` resolved and reference-walked live | 11 markers, 0 offenders |
| Every `tests/*.py::test_*` citation in the 3 phase documents resolved against collected test names | 32 citations, 0 unresolved |
| Bare-`python` (T-1-28) grep across all 8 plans + 3 phase documents | 0 lines |
| `tmp_path` usage in the two files this phase created/extended for the gate | 0 |

New attack surface introduced by this phase: one new test module
(`tests/test_portfolio_enforced_claim_gate.py`) that reads repository source and calls `ast.parse`
on it. Its input boundary is declared in plan 11-02's trust-boundary table ("only this repository's
own committed source is parsed; no external or untrusted input reaches `ast.parse` here"), and it is
mapped to threats T-11-02-a through T-11-02-k, T-11-03-a through T-11-03-j, and T-11-07-g/h/i. No
unmapped surface found.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-01 | T-11-01-g | Plan 11-01 adds only static string manipulation over `PORT_*` reason-code identifiers already public in the tree; no credential, no path outside the repository, no network call. Corroborated by this audit's credential sweep (no matches). | Plan 11-01 `<threat_model>` | 2026-09-04 |
| AR-02 | T-11-01-h | No task in plan 11-01 uses `tmp_path`; every synthetic input is an in-test tuple built in the test body per D11-13, so the concurrent-`--basetemp` hazard has no surface. Verified: none of the three added functions references `tmp_path` (the file's 16 other occurrences are pre-existing and outside this plan's tasks). | Plan 11-01 `<threat_model>` | 2026-09-04 |
| AR-03 | T-11-02-j | D9-05's verdict-token ban exists so the portfolio's *production artifacts and schemas* never emit a portfolio verdict. A test file emits no artifact and reaches no reader of a verdict; extending the ban to `tests/` would widen a closed prior phase's rationale rather than copy-and-scope it. Recorded in `11-CONTROL-DECISIONS.md:231-239` and gate docstring lines 57-62. | Plan 11-02 `<threat_model>`; decision record | 2026-09-04 |
| AR-04 | T-11-03-j | `_called_names_within` follows only bare-`ast.Name` calls in the module's top-level def table — not `self.helper()`, not class-scoped methods — so a constant reachable only that way is reported unreferenced. The walk **fails closed** in this direction: it refuses a marker rather than accepting an unenforced claim. No test file across the eight swept modules uses either form. Limit written into `_constant_is_referenced_by`'s own docstring, lines 695-702. | Plan 11-03 `<threat_model>`; gate docstring | 2026-09-04 |
| AR-05 | T-11-04-g | The eight swept modules carry no credential; their comments are governance prose and constant citations already public in the tree, and the milestone's scope constraint forbids the live evidence acquisition that could introduce one. Corroborated by this audit's credential sweep. | Plan 11-04 `<threat_model>` | 2026-09-05 |
| AR-06 | T-11-06-j | The new docstring paragraph names only module, function and test identifiers already public in the tree; the file's own docstring already states the no-field-values convention (D-20), and no task reads any envelope payload. | Plan 11-06 `<threat_model>` | 2026-09-04 |
| AR-07 | T-11-07-h | Same substance as AR-03, applied to the gate file's own source: Phase 9's two verdict-token sweeps are rooted at `src/` and `schemas/` and do not reach `tests/`. Disposition written into the gate file's own docstring and plan 11-08's decision record. | Plan 11-07 `<threat_model>`; decision record | 2026-09-04 |
| AR-08 | T-11-07-j | Every edit in 11-07 Task 2 is confined to a comment block above a constant and adds only test identifiers already public in the tree; the milestone scope constraint forbids the live evidence acquisition that could introduce a new value, and the per-file comment-only diff check bounds what could have moved (all five printed nothing). | Plan 11-07 `<threat_model>` | 2026-09-04 |
| AR-09 | T-11-08-h | No executable check can settle whether reworded prose changed a decision's meaning — that is a reading, and this repository's rule is that a `mitigate` row must name a runnable check or say `accept`. What is enforced bounds the *blast radius* rather than the meaning: `git diff --stat` over the Phase 9 directory lists exactly 2 files, and 11-08 § Section 2 quotes both passages before and after at a stable path. The residual meaning-level risk is taken deliberately. | Plan 11-08 `<threat_model>` | 2026-09-04 |
| AR-10 | T-11-08-i | The two quoted Phase 9 passages are architectural prose about module imports and a predicate's consumption tier; neither contains a field value from any stream's record, and D7-11's transcription rules bound what Phase 9 documents may have carried in the first place. | Plan 11-08 `<threat_model>` | 2026-09-04 |

*Accepted risks do not resurface in future audit runs.*

**Cross-phase note, recorded but not re-opened.** Nine of this phase's eleven `# enforced-by:`
CONTROL-03 marker lines exceed 100 characters (measured this audit: 103, 104, 104, 104, 112, 112,
126, 132, 141; the remaining two are 97). These were ruled irreducible under developer decision
**Q12-A** on 2026-09-05, option `accept-nine`, recorded in
`.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` § Q12-A. **That is a genuine
developer ruling in another phase's register.** Per `CLAUDE.md` § *Never re-open a
genuinely-performed checkpoint*, this audit did not re-rule it, did not treat it as suspect, and
does not carry it as a Phase 11 threat row. It is noted here only so a reader of this document is
not surprised by the line lengths.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-09 | 73 | 72 | 1 | gsd-security-auditor |

### Method

Verification was static-first, per the audit brief's exhausted full-suite budget.

**Register extraction.** `./.venv/Scripts/python.exe` over the 8 `<threat_model>` blocks; ID regex
handled the letter-suffixed form. Per-plan counts: 11-01 → 8, 11-02 → 11, 11-03 → 10, 11-04 → 7,
11-05 → 8, 11-06 → 10, 11-07 → 10, 11-08 → 9. Total **73** (63 mitigate / 10 accept / 0 transfer).

**Symbol resolution.** Every named test function and helper was resolved by `ast.parse` against the
file the mitigation cites — not by grep, so a name occurring only in a docstring or a comment could
not be mistaken for a definition. 44/44 named symbols resolved. The one deliberate non-resolution,
`_bare_python_invocations`, is *required* to be absent as a `def` by T-11-07-i and is present as an
import at gate line 73.

**Commands re-executed during this audit** (all `./.venv/Scripts/python.exe`, never bare `python`):

- Interpreter-binding grep across all 8 plans + 3 phase documents → 0 lines each
- `ast.get_source_segment` historical-fixture probes (T-11-01-d) → `False`, `False`
- `ast.get_source_segment` strengthening probe (T-11-06-e) → equality form present, non-membership loop retained
- Full CONTROL-03 sweep driven through the shipped gate helpers → 8 modules, 115 constants, 0 unmarked claims, 0 offenders, 11 markers
- Test-citation resolution sweep via `_collected_test_function_names` over 3 documents → 32 citations, 0 unresolved
- All grep-form mitigations (T-11-02-h, T-11-03-g/i, T-11-05-d/f, T-11-06-f/g, T-11-07-d/f/i, T-11-08-f/g) → all matched their declared values
- Credential/key-material sweep across the phase surface → no matches

**Targeted pytest runs** (isolated `--basetemp` outside the repository, per the concurrent-auditor
constraint; the repo-pinned `.pytest-temp` was never used):

- `tests/test_portfolio_enforced_claim_gate.py` + `tests/test_stream_identity_authority.py` → **38 passed in 8.33s**
- `tests/test_stream_portfolio_reader.py` → **38 passed in 28.75s**

The full suite was **not** run (budget exhausted). The two tests red at HEAD are Phase 14's accepted
residual under a genuine developer ruling of 2026-09-09 and are not this phase's surface.

**Actions deliberately not taken.** No ROADMAP or REQUIREMENTS checkbox was ticked. `.planning/STATE.md`
was not read, written, or touched by any `gsd-sdk query state.*` verb — its `progress:` block is a
disclosed defect under T-14-74 that must stay byte-exact. No implementation file was modified. No
`git clean`, `reset`, `stash`, `checkout --`, `ruff --fix`, or repo-wide lint was run.

---

## Sign-Off

- [x] All 73 threats have a disposition (63 mitigate / 10 accept / 0 transfer)
- [x] Every `mitigate` row's named check resolved to a real symbol, constraint, or executed command
- [x] Accepted risks documented in Accepted Risks Log (AR-01 … AR-10, one per `accept` row)
- [x] `threats_open: 0` confirmed — T-11-08-e closed 2026-09-09 by reverting the flag; see § Register Corrections
- [ ] `status: verified` set in frontmatter

**Approval:** T-11-08-e resolved 2026-09-09 (flag reverted). Remedy was orchestrator-side and required no code
change: either run the phase-close full suite and record its result against `11-VALIDATION.md`'s
sign-off item, or revert `nyquist_compliant` to `false` per that document's own stated condition.
