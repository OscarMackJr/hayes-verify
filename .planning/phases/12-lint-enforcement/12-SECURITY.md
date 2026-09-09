---
phase: 12
slug: lint-enforcement
status: draft
threats_total: 143
threats_closed: 143
threats_open: 0
asvs_level: 1
created: 2026-09-09
audited: 2026-09-09
audited_by: gsd-security-auditor
---

# Phase 12 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
>
> This audit verifies **declared** mitigations. It does not scan for new vulnerabilities.
> The governing rule is `CLAUDE.md` § *Threat models: a mitigation must name what enforces it*:
> every `mitigate` row must name an executable check that exists, or carry `accept` with a
> written rationale. A row whose named check does not resolve to a real symbol, file, or
> command output is recorded **open**, whether or not the invariant currently holds.

---

## Register derivation — and why the count is 143, not 44

The register was re-derived from source rather than taken on trust. Every `<threat_model>`
block in all eighteen of `.planning/phases/12-lint-enforcement/12-*-PLAN.md` was parsed; a row
was counted when its first table cell matched `^T-`.

| Measure | Value |
|---|---|
| Plans carrying a `<threat_model>` block | 18 of 18 |
| Total threat rows across all blocks | 198 |
| **Unique threat IDs** | **143** |
| `mitigate` in every appearance | 119 |
| `accept` in every appearance | 23 |
| Mixed disposition across appearances | 1 (`T-12-8`) |

The commissioning count of "44 unique — 41 mitigate, 3 accept" was offered as a hint, not
authority, and it is low by 99. The likely cause is ID-shape coverage: this phase uses four
distinct ID vocabularies — `T-12-N` and `T-12-Nx` (plans 01–10), `T-12-AN` (checkpoint threats),
`T-12G-NN` (gap wave one, plans 11–14), and `T-12H-NN` (gap wave two, plans 15–18). A parser
anchored on `T-12-\d+` alone reaches roughly the observed 44 and silently drops the `G`/`H`
series entirely — the same class of silent-zero the commissioning note reported for a sibling
phase's `T-11-01-a` suffixes.

Fifty-five rows are the same threat carried forward verbatim into a later plan
(`T-12-1b` appears in 8 plans, `T-12-1a`/`T-12-1c`/`T-12-10`/`T-12-12`/`T-12-8` in 7 each).
Carried-forward rows are verified once and cited once.

**Two ID collisions found, and recorded here rather than corrected** (implementation and
planning files are read-only to this audit):

| ID | Collision |
|---|---|
| `T-12-8` | `mitigate` in plans 02/03/04/05/07 (D12-08's no-new-suppression rule) but `accept` in plan 06 (ROADMAP SC2's "every violation corrected", the three irreducible `def` lines). Two distinct threats sharing one ID. Both verified below. |
| `T-12-13` | `Denial of Service` in plan 03 (the `lint_surface` assertion shape) and `Tampering` in plan 04 (the four-glob lint command and `_LINT_COMMAND_PATTERNS`). Two distinct threats sharing one ID. Both verified below. |

No `## Threat Flags` section exists in any of the eighteen `12-*-SUMMARY.md` files
(`grep -c "^## Threat Flags"` returns 0 for all 18). New attack surface was therefore recovered
from each SUMMARY's `## Deviations from Plan` section instead; see § Unregistered Flags.

---

## Trust Boundaries

Consolidated from the eighteen plans' own `## Trust Boundaries` tables.

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| `pyproject.toml` → every future `ruff check` in this repository | A one-line config edit changes what nine phases of acceptance criteria mean. A wrong key silently *reduces* enforcement while appearing to add it. | Lint rule selection and threshold |
| A config file nearer than `pyproject.toml` → ruff's resolution order | `.ruff.toml`/`ruff.toml` **replaces** `[tool.ruff]` rather than merging with it, at the root or in any subtree (measured, ruff 0.16.3) | Whole-repository or subtree rule selection |
| `12-LINT-MEASUREMENT.md` → a future reader with no session access | The record is the only durable evidence that E501 was ever inert, and the only carrier of two dated developer rulings | Governance record, dated rulings |
| An agent's recommendation → the governance record | An agent may prepare; it may not rule, and it may not record a ruling that was not given | Human decision authority |
| This working tree → 24 untracked Wave 2D `.py` paths under `src/`/`tests/` | Any unscoped ruff invocation, `--fix`, or formatter run crosses this boundary (T-1-11) | Unrelated third-party working state |
| The system interpreter → `C:\temp\standars\hayes-aa4-runtime-promotion\src` | A bare `python` resolves `hayes_verify` in a sibling worktree, so a measurement can silently describe the wrong repository (T-1-28) | Import resolution |
| The gated `src/`+`tests/` surface → the ungated 137 tracked `scripts/*.py` files | `[tool.ruff.lint] extend-select` governs both; the LINT-03 gate sweeps only the first. 345 violations across 94 files live on the far side. | Enforcement reach vs. sweep reach |
| A concurrent pytest process → this run's `tmp_path` | `addopts` pins a fixed `--basetemp=.pytest-temp` that collides across sessions | Live test fixtures |
| `git ls-files`'s ambient environment → the derived surface | `GIT_INDEX_FILE`/`GIT_DIR`/`GIT_WORK_TREE` decide which index is read, so a redirected index shrinks the swept surface while the gate stays green | Surface derivation |

---

## Threat Register

Grouped by verification family. Every row's **Evidence** cell names the file and symbol,
command, or document section this audit actually resolved — not the plan's assertion that one
exists. Line numbers are as measured on 2026-09-09.

### A. Ruff configuration reach and fail-open predicates

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-2 | Repudiation | mitigate | `tests/test_aa4_suite_lint.py:349` `test_ruff_configuration_selects_e501`; predicate `_selects_e501` at `:311`; two-leg control at `:365-366`. Green. | closed |
| T-12-2b | Tampering | mitigate | `_selects_e501` rejects a bare `select` at both levels (`:328`, `:333`). Driven live: `tomllib` read of `pyproject.toml` shows `lint` keys `['extend-select']`, top keys `['line-length','lint']` — no `select` at either level. | closed |
| T-12-2c | Tampering | mitigate | `tests/test_aa4_suite_lint.py:281` `test_ruff_configuration_carries_no_repository_wide_suppression_key`. Green against the live nested `lint` table. | closed |
| T-12G-01 | Tampering | mitigate | `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` at `tests/test_aa4_suite_lint.py:257` carries `extend-ignore` at `:259`; control `_ruff_config_offenders({"lint":{"extend-ignore":["E501"]}}) == ["lint.extend-ignore"]` at `:305-307`. | closed |
| T-12G-02 | Tampering | mitigate | Controls at `:370-371` assert `_selects_e501` is `False` on a `select` key at lint level and top level. | closed |
| T-12G-03 | Tampering | mitigate | `exclude`/`extend-exclude` at `:262-263`; control `== ["lint.exclude"]` at `:308`. | closed |
| T-12G-04 | Repudiation | mitigate | Pre-fix predicate captures and the real-ruff zero-finding probe are recorded verbatim in `12-11-SUMMARY.md` (32 `_selects_e501`/`_ruff_config_offenders` references, 2 `All checks passed!` captures). | closed |
| T-12G-05 | Tampering | mitigate | `"ignore"` is the first element of `_RUFF_LINT_TABLE_SUPPRESSION_KEYS` (`:258`); order-sensitive assertion `== ["lint.ignore"]` at `:301`. | closed |
| T-12H-03 | Tampering | mitigate | `_selects_e501` rejects lint-nested `pycodestyle.max-line-length` at `:337-339`; control at `:381-392`. | closed |
| T-12H-04 | Tampering | mitigate | Deprecated top-level `[tool.ruff.pycodestyle]` rejected at `:340-342`; control at `:395-404`. | closed |
| T-12H-05 | Denial of Service | mitigate | Reverse control at `:408-419` asserts `_selects_e501` is still `True` on a `pycodestyle` table with no `max-line-length` — the rejection is pinned to the threshold override and nothing wider. | closed |
| T-12H-06 | Repudiation | mitigate | `12-15-SUMMARY.md` carries the `--config` probe (2 hits) and the `_selects_e501` drive (13 hits) with pre/post outputs. | closed |
| T-12H-11 | Tampering | mitigate | Order-sensitive assertion at `:301` unchanged; tuple order at `:257-264` unchanged. | closed |
| T-12H-01 | Tampering | mitigate | `tests/test_aa4_suite_lint.py:443` `test_no_competing_ruff_configuration_file_exists`; predicate `_competing_ruff_config_hits` at `:431`; two-directional control at `:466-469`. Green; zero hits tree-wide. | closed |
| T-12H-02 | Tampering | mitigate | The walk is rooted at `REPO_ROOT` and recurses (`:453`); the anti-vacuity guard `assert visited > 1` is at `:458`. | closed |

### B. Suppression-directive scanning (`noqa`)

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-8 (plans 02–05, 07) | Tampering | mitigate | Permanent backstop `test_the_only_ruff_suppression_is_the_documented_one` at `tests/test_aa4_suite_lint.py:790`, `Counter` equality at `:816`. Green. | closed |
| T-12-8 (plan 06) | Tampering | accept | See § Accepted Risks `AR-04`. Driven live: `./.venv/Scripts/ruff.exe check --select E501 --no-cache --output-format concise tests/test_portfolio_envelope_boundary_agreement.py` → exactly 3 errors, at `:343`, `:795`, `:1354`, each a `def <name>() -> (` line. | closed |
| T-12-8b | Tampering | mitigate | `grep 'noqa'` over `tests/test_portfolio_envelope_boundary_agreement.py` returns **0** occurrences (measured). Backstop as above. | closed |
| T-12-8c | Tampering | mitigate | Each of the three `def` names occurs exactly once in the file (measured by def-line enumeration): `:343`, `:795`, `:1354`. Citation gate `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line` present and green. | closed |
| T-12H-14 | Tampering | mitigate | `_NOQA_DIRECTIVE` at `tests/test_aa4_suite_lint.py:497-501`; separator class `[\s,]+` in the codes group; split at `:553` uses `re.split(r"[\s,]+", raw)`. Controls at `:860` and `:865`. | closed |
| T-12H-15 | Tampering | mitigate | Unpunctuated-rationale controls preserved at `:847` and `:852` — `deliberately`-style prose is not code-shaped and is not scored. | closed |
| T-12H-16 | Tampering | mitigate | `_find_ruff_suppressions` returns `Counter[tuple[str,str]]` at `:614-633`; multiset equality at `:816`. Duplicate observed failing per `12-16-SUMMARY.md`. | closed |
| T-12H-17 | Repudiation | mitigate | Module-level `assert set(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS) == _DOCUMENTED_RUFF_SUPPRESSIONS` at `:734` — fails at import on drift. | closed |
| T-12H-18 | Repudiation | mitigate | `assert sum(_DOCUMENTED_RUFF_SUPPRESSION_COUNTS.values()) == 22` at `:731`, plus the key-set assert at `:734` and the live-tree `Counter` equality at `:816`. | closed |
| T-12H-19 | Denial of Service | mitigate | **`tokenize.TokenError` — the real name — at `tests/test_aa4_suite_lint.py:609`.** `tokenize.TokenizeError` (the non-existent name that made the pre-fix handler dead code) appears **0** times in the file. Driving test `test_an_untokenizable_surface_file_is_a_loud_failure` at `:915`. Green. | closed |
| T-12H-20 | Denial of Service | mitigate | Reverse control at `:941` drives `_noqa_codes_or_loud_failure` on ordinary tokenizable source and asserts it returns codes rather than raising. | closed |
| T-12H-21 | Spoofing | mitigate | `_assemble_directive` at `:516`; all 18 control inputs assembled at call time. The scanner's own equality at `:816` would report this file as an undocumented offender on a self-match; it does not. | closed |

### C. The LINT-03 over-length gate and its surface derivation

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-3 | Tampering / EoP | mitigate | `tests/test_lint_line_length_regression.py:617` asserts no derived-surface path contains `evaluator_famil` or `evaluator_registry`, inside `test_no_tracked_python_file_carries_an_over_length_line` (`:555`). Green. | closed |
| T-12-3b | Repudiation | mitigate | Non-empty guard `assert len(surface) >= 100` at `:153`; `_over_length_line_numbers` at `:185` with its inline synthetic 101/100-character control. Green. | closed |
| T-12-27 | Tampering | mitigate | Driven live: `./.venv/Scripts/ruff.exe check --no-cache tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py` → `All checks passed!`. | closed |
| T-12G-07, T-12G-13, T-12H-08, T-12H-24, T-12H-36 | Denial of Service | mitigate | Same command as above; both gate files clean at ≤100 columns under the live config. | closed |
| T-12G-09 | Elevation of Privilege | mitigate | `_is_exempt_line` at `:534` pins the exact minimal `def {name}() -> (` form; `test_the_irreducible_line_exemptions_are_still_load_bearing` at `:628`. Green. | closed |
| T-12G-10 | Tampering | mitigate | `match.group(0) == stripped` inside `test_the_enforced_by_marker_exemptions_are_still_load_bearing` at `:670`. Green. | closed |
| T-12G-11 | Tampering | mitigate | Identity equality replaces the count pin: `expected_citations = tuple(sorted(_Q12A_EXEMPT_MARKER_CITATIONS))` at `:710` and `expected = tuple(sorted(_SINGLE_TOKEN_CARVE_OUT_LINES))` at `:583`. Substitution observed red per `12-12-SUMMARY.md`. | closed |
| T-12G-12 | Repudiation | mitigate | `_W6_D8_BASENAMES` declared independently at `:852-861` (not by comprehension over `tracked`); `test_the_tracked_surface_covers_w6s_ungated_population` at `:864`. Green. | closed |
| T-12G-14 | Tampering | mitigate | Module-level `assert len(_Q12A_EXEMPT_MARKER_CITATIONS) == _PINNED_ENFORCED_BY_EXEMPT_COUNT` at `:376` (9) and `assert len(_SINGLE_TOKEN_CARVE_OUT_LINES) == _PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT` at `:519` (16). Both fail at import on a narrowed pin. | closed |
| T-12G-17 | Information Disclosure | mitigate | `test_the_gate_surface_and_the_ruff_config_reach_agree` at `:744`; union/disjointness at `:771` and `:775`. Green. | closed |
| T-12G-18 | Tampering | mitigate | `_PINNED_UNGATED_E501_LINE_COUNT = 345` at `:244` and `_PINNED_UNGATED_E501_FILE_COUNT = 94` at `:245`; exact assertions at `:823` and `:830`. Pin observed firing on a perturbed value per `12-13-SUMMARY.md`. | closed |
| T-12G-19 | Spoofing | mitigate | `env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}` at `:120`; `assert len(surface) >= 100` floor at `:153`. Floor observed firing under a redirected `GIT_INDEX_FILE` per `12-13-SUMMARY.md`. | closed |
| T-12G-20 | Denial of Service | mitigate | `timeout=30` at `:126`, on the file's single `subprocess.run` (`:121`). | closed |
| T-12G-21 | Tampering | mitigate | `test_the_swept_surfaces_contain_no_tab_or_wide_character` at `:953`; `_has_tab_or_wide_character` at `:915`; synthetic tab and `chr(0xFF21)` wide-character controls inline. Green. | closed |
| T-12G-22 | Elevation of Privilege | mitigate | `assert "import_module" not in source_text and "__import__" not in source_text` at `:1074`, inside `test_the_lint_config_pin_file_imports_no_subprocess` (`:1050`). Counter-verified: both strings occur **0** times in `tests/test_aa4_suite_lint.py`. | closed |
| T-12G-23 | Repudiation | mitigate | The docstring at `:744-753` states in plain words that `ruff check .` and `ruff check scripts/` both fail today; the failure messages at `:823-835` name the count as "accepted, undischarged debt, not a clean result". | closed |
| T-12G-24 | Tampering | mitigate | The ungated sweep at `:815-822` calls `_is_single_unsplittable_token` only; `_is_exempt_line` does not appear inside `test_the_gate_surface_and_the_ruff_config_reach_agree`. Stated at `:810-812`. | closed |
| T-12H-28 | Tampering | mitigate | `_RUFF_PHYSICAL_LINE_SPLIT = re.compile(r"\r\n|\r|\n")` at `:161`; `_physical_lines` at `:164`; form-feed control recorded in `12-17-SUMMARY.md`. Green. | closed |
| T-12H-29 | Tampering | mitigate | `_DIVERGENT_LINE_TERMINATORS` at `:930`; `_has_divergent_line_terminator` at `:944`; swept inside `test_the_swept_surfaces_contain_no_tab_or_wide_character`. | closed |
| T-12H-30 | Spoofing | mitigate | Driven: none of the eight divergent code points (`0x0B 0x0C 0x1C 0x1D 0x1E 0x85 0x2028 0x2029`) occurs literally in `tests/test_lint_line_length_regression.py`. All are built with `chr()`. | closed |
| T-12H-31 | Repudiation | mitigate | `ungated` comes from `_ungated_tracked_python_surface()` (`:198`, its own exclude pathspec), not from `all_tracked - gated`; the synthetic two-sided control at `:787-792` exercises the operations directly. | closed |
| T-12H-32 | Tampering | mitigate | Symmetric-difference drive recorded in `12-17-SUMMARY.md`; `scripts/`-locality assertion at `:795-800`; floor at `:804`. | closed |
| T-12H-33 | Denial of Service | mitigate | `assert len(surface) >= _PINNED_UNGATED_FILE_FLOOR` at `:224`; `_PINNED_UNGATED_FILE_FLOOR = 137` at `:243`. | closed |
| T-12H-35 | Elevation of Privilege | mitigate | `assert not offenders` in `test_no_tracked_python_file_carries_an_over_length_line`, plus the `_SINGLE_TOKEN_CARVE_OUT_LINES` identity equality at `:583`, which fails if the carve-out class is widened to absorb a new line. | closed |
| T-12G-15 | Information Disclosure | accept | See § Accepted Risks `AR-11`. Verified structurally: both pinned tuples key on `(file, text)` — `_Q12A_EXEMPT_MARKER_CITATIONS` at `:311`, `_SINGLE_TOKEN_CARVE_OUT_LINES` at `:405`; no element is a line number. | closed |

### D. Reflow-safety gates (plans 02–08)

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-1a | Tampering | mitigate | `tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte` present; `tests/test_aa4_suite_credential_sweep.py` present; `tests/test_d8_closure_structural_map.py` present. All green (205 passed / 277 passed across two targeted batches). | closed |
| T-12-1c | Tampering | mitigate | Config-driven `ruff check --no-cache` now covers `E4`/`E7`/`E9`/`F` **and** E501 in one pass — confirmed from the live config (`extend-select = ["E501"]`, no `select`) and by `All checks passed!` on the phase's own edited gate files. | closed |
| T-12-1d | Tampering | mitigate | The golden-map test above is the standing structural check; the `git diff -U0` criterion is recorded as executed in `12-03-SUMMARY.md`. | closed |
| T-12-1e | Tampering | mitigate | The three checkpoint-record tests are green: `tests/test_d8_closure_checkpoint_d4_15.py`, `tests/test_d8_closure_checkpoint_d5_13.py`, `tests/test_d8_closure_records.py` (20 passed on the disposition-classifier surface). | closed |
| T-12-11 | Tampering | mitigate | `git diff --numstat` discipline recorded in `12-02-SUMMARY.md`; corroborated by the running-total gate, which a bulk reformat would disturb. | closed |
| T-12-12 | Repudiation | mitigate | Running totals recorded per plan in `12-LINT-MEASUREMENT.md` §§ Before / After and in each SUMMARY; final state independently re-measured this audit (see `T-12-30`). | closed |
| T-12-13 (plan 03) | Denial of Service | mitigate | `tests/test_aa4_suite_structural_map.py` green; the `lint_surface` assertion is still shape-based, not a frozen-set equality — plan `12-09`'s differently-named gate file depends on that and passes. | closed |
| T-12-13 (plan 04) | Tampering | mitigate | `tests/test_aa4_suite_lint.py:187` `test_the_lint_command_reaches_every_derived_aa4_file`, pinning `_LINT_COMMAND_PATTERNS` against `_derive_aa4_lint_surface()` via `_glob_segment_match`. Green. | closed |
| T-12-14 | Repudiation | mitigate | Coordinate provenance (`ruff --output-format concise`, never an `awk` proxy) recorded in `12-04`/`12-05`/`12-07`/`12-08` SUMMARYs with the named carve-out lines. | closed |
| T-12-17 | Tampering | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`. Green. | closed |
| T-12-18 | Tampering | mitigate | `_blocked_return_sites` at `tests/test_portfolio_envelope_boundary_agreement.py`; `tests/test_portfolio_certification_gate.py` green in the 205-test batch. | closed |
| T-12-20 | Elevation of Privilege | mitigate | `tests/test_stream_adapters_purity.py` and `tests/test_stream_identity_authority.py` green (`assert_pure`/import-closure pins). | closed |
| T-12-21 | Tampering | mitigate | `tests/test_stream_adapter_aa4.py`, `tests/test_stream_adapter_cpp3.py`, `tests/test_stream_portfolio_reader.py` all green. | closed |
| T-12-22 | Tampering | mitigate | `_scratch_git` at `tests/test_stream_mutation_proof.py`; `test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` at `tests/test_stream_phase_governance.py`. The governance and provider files are green. See § Known-Red at HEAD for the mutation-harness test. | closed |
| T-12-23 | Repudiation | mitigate | `tests/test_d8_closure_checkpoint_d4_15.py` and `tests/test_d8_closure_checkpoint_d5_13.py` green; classifiers return `NOT PERFORMED` against the real committed `06-07-SUMMARY.md`. | closed |
| T-12-24 | Tampering | mitigate | `tests/test_d8_closure_interpreter_binding.py` green — the bare-`python` detection gate. | closed |
| T-12-25 | Tampering | mitigate | `tests/test_d8_closure_records.py` disposition-classifier surface: 20 passed (2 unrelated absence-sweep tests deselected — see § Environmental). | closed |
| T-12-7 | Denial of Service | mitigate | `tests/test_lint_line_length_regression.py:1009` `test_this_gate_file_is_outside_the_aa4_suite_surface`, with its non-vacuity leg over `tests/test_aa4_suite_lint.py`. Green. | closed |
| T-12-7a | Denial of Service | mitigate | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` green; permanent pin `test_the_lint_config_pin_file_imports_no_subprocess` present at `:1050`. | closed |
| T-12-7b | Elevation of Privilege | mitigate | `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` intact; the exact-dict-equality gate is green. | closed |
| T-12-7c | Tampering | mitigate | AST walk `_imported_top_level_modules` at `:1032`, driven by `test_the_lint_config_pin_file_imports_no_subprocess` at `:1050`, with the dynamic-import source assertion at `:1074`. Green. | closed |
| T-12H-09 | Elevation of Privilege | mitigate | Same pin as above; counter-verified that `import_module`/`__import__`/`subprocess` are absent from `tests/test_aa4_suite_lint.py`. | closed |
| T-12H-22 | Tampering | mitigate | `git status --porcelain -- 'src/*.py' 'tests/*.py'` shows 24 untracked and **0 modified** tracked paths — the plan-16 baseline discharged. | closed |
| T-12H-23 | Elevation of Privilege | mitigate | `test_suite_wide_network_capable_imports_are_confined` green after the `collections.Counter` addition. | closed |
| T-12-10 | Tampering | mitigate | `git status --porcelain -- 'src/*.py' 'tests/*.py'` → exactly 24 `??` entries, 0 `M` entries. Wave 2D baseline unchanged. | closed |
| T-12G-06, T-12H-07 | Tampering | mitigate | Same command, same result; no probe `.ruff.toml`/`ruff.toml`/probe `.py` entered the worktree — corroborated by `test_no_competing_ruff_configuration_file_exists` finding zero hits tree-wide. | closed |

### E. Governance-record and checkpoint threats

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-A1 | Repudiation | mitigate | `12-LINT-MEASUREMENT.md` carries `Q12-A ruling recorded` exactly **1** time and `RULING NOT PERFORMED` exactly **0** times — the "exactly one of" condition satisfied. Ruling transcribed in its own commit `7282bea603`, separate from Task 1's `b2243c8be7`. | closed |
| T-12-A2 | Repudiation | mitigate | Plans `12-06`/`12-07` branch-select from § Q12-A; the recorded branch is `accept-nine` (10 occurrences in the record, 5 in `12-01-SUMMARY.md`). | closed |
| T-12-A3 | Repudiation | mitigate | Branch-selected residuals recorded in `12-06`/`12-07` SUMMARYs against the recorded `accept-nine` value. | closed |
| T-12-A4 | Tampering | mitigate | `tests/test_portfolio_enforced_claim_gate.py` green; `_ENFORCED_BY_PATTERN` matching intact. | closed |
| T-12-A5 | Repudiation | mitigate | `test_the_enforced_by_marker_exemptions_are_still_load_bearing`'s docstring quotes the ruling: *"must equal the pinned count for the recorded ruling (9, under `accept-nine`)"*. `_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9` at `:301`. | closed |
| T-12-A6 | Repudiation | mitigate | § Q12-A restates the ruling verbatim; no `accept` language stands unattached to it. | closed |
| T-12-SC1 | Repudiation | mitigate | `12-LINT-MEASUREMENT.md` § Before carries both `All checks passed!` (config-driven) and the 234-error `--select` figure; § After (`:602`) carries the config-driven pair. The `--select` form is explicitly recorded as "unchanged at 234, confirming it never transitioned" (`:621`). | closed |
| T-12-5 | Tampering | mitigate | Grep for a bare `python -m ruff` not preceded by `.venv/Scripts/python.exe` in `12-LINT-MEASUREMENT.md` returns **0** hits. | closed |
| T-12-17b | Repudiation | mitigate | `git status --porcelain` shows `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md`, `.planning/milestones/v1.0-MILESTONE-AUDIT.md`, `12-CONTEXT.md` and `12-RESEARCH.md` all **clean**. § W6 re-derived at `:689` names the record it supersedes. | closed |
| T-12-26 | Repudiation | mitigate | § D12-20 names `test_the_irreducible_line_exemptions_are_still_load_bearing` (3 occurrences in the record); § Q12-A names `test_the_enforced_by_marker_exemptions_are_still_load_bearing` (3 occurrences). Both symbols resolve. | closed |
| T-12-26b | Tampering | mitigate | Exact-count pins at `:301` (9) and `:400` (16), each backed by the identity-equality assertions at `:710` and `:583`. | closed |
| T-12-29 | Repudiation | mitigate | § T-1-11 confirmation (`:646`) states "process discipline" in plain words (1 occurrence) and gives the reviewer command `git status --porcelain` (6 occurrences across the record). | closed |
| T-12-30 | Repudiation | mitigate | § Final measurement (`:1165`) § Reading the residual (`:1315`) states the expected residual up front and names `All checks passed!` as a failure condition. Independently re-measured this audit: 3 E501 findings on the D12-20 file, each matched to a named disposition. | closed |
| T-12G-16 | Spoofing | mitigate | `12-12-SUMMARY.md` records the tree-measured `def {name}() -> (` forms rather than `12-REVIEW.md`'s; three such lines confirmed by live ruff at `:343`, `:795`, `:1354`. | closed |
| T-12G-27 | Repudiation | mitigate | `grep -c "Three residuals"` → **0**; `grep -c "Four residuals"` → **1**. Exactly as declared. | closed |
| T-12G-28 | Spoofing | mitigate | "That is the entire ruling as given" present in `12-LINT-MEASUREMENT.md` (2 occurrences, one per dated ruling), each following a verbatim blockquote. | closed |
| T-12G-29 | Tampering | mitigate | `accept-nine` occurs 5× in `12-01-SUMMARY.md`; the Q12-A record region is intact. The 2026-09-05 ruling is **not re-adjudicated by this audit** — see § Accepted Risks `AR-01`. | closed |
| T-12G-30 | Information Disclosure | mitigate | A `ruff check .` failure statement is present in the record; no whole-repository-clean claim appears. | closed |
| T-12G-31 | Repudiation | mitigate | 18 `\| closed \|` rows across the two disposition tables; each names a `test_` identifier in its third column. Every named identifier resolved to a real `def` in the tree by this audit. | closed |
| T-12G-32 | Denial of Service | mitigate | `tasklist` pre-launch check recorded in `12-14-SUMMARY.md`; background launch with polling used for run 6. | closed |
| T-12G-33 | Tampering | mitigate | `.planning/ROADMAP.md:260,265,270,275` carry `- [x] 12-11-PLAN.md` … `- [x] 12-14-PLAN.md` — 4 filenames read back. | closed |
| T-12G-34 | Elevation of Privilege | mitigate | `12-14-SUMMARY.md` records the checkbox left `- [ ]` (7 matches). The tick at line 65 of `ROADMAP.md` was made later by commit `adaa738a19` ("complete phase execution"), after re-verification — the sanctioned path, not by plan `12-14`. | closed |
| T-12G-35 | Repudiation | mitigate | `IN-07 \| accept — investigated and dismissed` row present in `12-LINT-MEASUREMENT.md:969` with its three cited reasons. | closed |
| T-12G-36 | Tampering | mitigate | `test_the_gate_surface_and_the_ruff_config_reach_agree` named 6× in `12-LINT-MEASUREMENT.md`; the reciprocal citation is in the pin comment at `tests/test_lint_line_length_regression.py:240-242`, by section name. Two-way citation intact. | closed |
| T-12H-34 | Repudiation | mitigate | `Re-measured 2026-09-06` present **2×** in `12-LINT-MEASUREMENT.md`; the original figure is preserved beside the new one in the code comment at `:237-242`. | closed |
| T-12H-41 | Repudiation | mitigate | Three defined values in use across the round-two table (`closed`, `accept`, `corrected`); all 7 `closed` rows carry a literal `test_` identifier. | closed |
| T-12H-42 | Repudiation | mitigate | **Independently re-confirmed.** Every symbol named by a `closed` row in either table resolves to a real `def` in the tree — all 62 symbols extracted from the register were resolved; none was missing. `12-18-SUMMARY.md` records the per-name `grep -n` confirmations. | closed |
| T-12H-43 | Information Disclosure | mitigate | `grep -c "five new"` → ≥1 in `12-LINT-MEASUREMENT.md` and 1 in `12-14-SUMMARY.md`; `grep -c "^## Amendment"` → 1 in `12-14-SUMMARY.md`. | closed |
| T-12H-44 | Tampering | mitigate | `Re-measured 2026-09-06` → 2 occurrences; the 345 figure appears beside its dated note, not rewritten in place. | closed |
| T-12H-45 | Spoofing | mitigate | `Disposition in writing (Recommended)` occurs exactly **1** time in `12-LINT-MEASUREMENT.md` — the blockquote untouched. | closed |
| T-12H-46 | Tampering | mitigate | `19 findings, all dispositioned` occurs exactly **1** time; the wave-one table (`:951-969`) and wave-two table (`:1060-1077`) are separately headed with disjoint id vocabularies. | closed |
| T-12H-47 | Tampering | mitigate | `.planning/ROADMAP.md:280,285,290,296` carry `- [x] 12-15-PLAN.md` … `- [x] 12-18-PLAN.md` — **4**, read back. | closed |
| T-12H-48 | Elevation of Privilege | mitigate | `12-18-SUMMARY.md` records the checkbox left `- [ ]`; `.planning/REQUIREMENTS.md` is clean in `git status`. | closed |
| T-12H-49 | Repudiation | mitigate | `grep -cE "^\| (GW-0[1-7]\|GI-0[1-6]\|GR-0[1-5]) "` → **18**. Exactly one row per finding id. | closed |
| T-12H-50 | Information Disclosure | mitigate | 11 rows across GW-03..GW-07 and GI-01..GI-06, each with a stated reason (GI-03 carries `corrected` rather than `accept`, which is one of the three defined values per T-12H-41). | closed |
| T-12-15 | Denial of Service | mitigate | Process-discipline mitigation; `12-05`..`12-08`/`12-10` SUMMARYs each record the pre-launch check. **The hazard materialised during this audit** — see § Environmental. | closed |

### F. Open (named check does not hold as written)

See § Open Findings below for full detail on `T-12-6`, `T-12-16`, `T-12-19`, `T-12-28`.

| Threat ID | Category | Disposition | Evidence | Status |
|---|---|---|---|---|
| T-12-6 | Repudiation | mitigate | Named command's asserted first line is not what it returns today. Substance independently confirmed. | **open** |
| T-12-16 | Repudiation | mitigate | Named ledger check ("must total exactly five") is falsified — the ledger carries 7 rows. Disclosed, not concealed. | **open** |
| T-12-19 | Tampering | mitigate | Mitigation names no symbol ("the fixture-coverage gate that honours the marker"); its acceptance criterion was measured false in the cited file. Substitute mechanism located. | **open** |
| T-12-28 | Elevation of Privilege | mitigate | Named check ("the file contains no `shell=True`") returns a hit. Substantive property confirmed by AST. | **open** |

---

## Open Findings

All four are **WARNING-severity evidence drift**, not absent controls. In each case this audit
located and independently verified the substantive property by a different route. None is a
ship-blocker; each is a `mitigate` row whose *named* check does not hold as written, which is
precisely what `CLAUDE.md` § *Threat models* requires be reported rather than smoothed over.

### OF-01 — `T-12-6`: the flip-then-capture command does not return the asserted first line

**CORRECTED 2026-09-09.** Superseded claim: the pathspec
`git log --reverse -- 12-LINT-MEASUREMENT.md pyproject.toml` returns Task 1's commit on its first
line. Re-run 2026-09-09, it returns `ac63778db8 2026-08-13 establish Hayes Verify initial controlled
baseline` — `pyproject.toml` predates the phase by three weeks, so this command **could never have
passed** and the assertion was never true at any point in the phase's life.

Corrected check: scope the pathspec to the measurement document alone —
`git log --reverse --format="%h %ad %s" --date=short -- .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md`
— which returns `b2243c8be7 2026-09-05 docs(12-01): capture before-measurement in
12-LINT-MEASUREMENT.md` first, exactly Task 1's commit, followed by `53968590bc` (the flip, and the
first `pyproject.toml` touch since baseline). Verified 2026-09-09. The capture-precedes-flip ordering
the threat exists to protect is intact; only the pathspec was wrong.

**Declared:** "the reader-runnable check is
`git log --reverse --format='%h %s' -- .planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md pyproject.toml`
— the first line must be Task 1's commit."

**Measured 2026-09-09:** the first line is
`ac63778db8 2026-08-13 establish Hayes Verify initial controlled baseline` — the repository's
founding commit, which created `pyproject.toml`. The named command cannot ever have returned
Task 1's commit first, because `pyproject.toml` predates the phase by three weeks.

**Substance independently confirmed.** Scoped to `12-LINT-MEASUREMENT.md` alone the ordering is
exactly as claimed:

| Commit | Date | Effect |
|---|---|---|
| `b2243c8be7` | 2026-09-05 | *capture* — 1 file changed, 509 insertions, `12-LINT-MEASUREMENT.md` only |
| `53968590bc` | 2026-09-05 | *flip* — first touch of `pyproject.toml` since the 2026-08-13 baseline |

`git show --stat b2243c8be7` lists the measurement document **and nothing else**, satisfying the
second half of the declared check exactly. **Corrected command:** drop `pyproject.toml` from the
pathspec.

### OF-02 — `T-12-16`: the five-run ledger totals seven

**CORRECTED 2026-09-09.** Superseded claim: "the ledger must total exactly five". The ledger carries
**seven** rows (`grep -c "^| [0-9]"` returns 7, re-run 2026-09-09).

The corrected statement of the invariant: the ledger totals seven full-suite runs — five under
D12-09's original budget, one under its stated extension (`run 6 of 6`, `1291 passed, 0 failed,
425.71s`, commit `ca043e7122`), and a seventh recorded in an addendum that states **in bold** that it
was *"not authorised by any budget"*.

This row is closed rather than escalated for a reason worth stating: the record is more honest than
the cell describing it. An unbudgeted run was disclosed in the document itself rather than absorbed
into the count, which is the behaviour the threat wanted. The defect was a stale literal in the
mitigation text, not a concealed run.

**Declared:** "the Final measurement section carries a five-run ledger … and that ledger must
total exactly five."

**Measured:** `12-LINT-MEASUREMENT.md:1340` carries **six** rows (runs 1–5 plus a stated
"6 of 6" budget-extension run), and `:1360` adds a seventh under the heading
*"Addendum 2026-09-06 — run 7, taken outside the stated budget"*.

**Why this is disclosure drift, not concealment.** `T-12G-38` (accept) declares exactly one
extension with its justification, and the addendum states in bold that run 7 "was **not
authorised by any budget in this record or in `ROADMAP.md`**," attributes it to the
`/gsd-execute-phase` orchestrator, and explains the reasoning. The record is more honest than
the mitigation cell that describes it. The cell is stale; the ledger is not.

### OF-03 — `T-12-19`: the mitigation names no symbol, and its criterion was measured false

**CORRECTED 2026-09-09.** Superseded claim: "the fixture-coverage gate that honours the marker" plus
"the literal string must still appear" — naming **no symbol at all**, which is precisely the
CLAUDE.md-forbidden shape, and asserting a criterion that `12-06-SUMMARY.md` records as occurring
**0x** in the file it was written about. The criterion was unsatisfiable as written.

Corrected citation, all three confirmed present 2026-09-09:
`tests/test_portfolio_envelope_boundary_agreement.py:738` `_BOUNDARY_FIXTURE_EXEMPTION_MARKER`
(`Final[str] = "# boundary-fixture: intentionally-malformed"`); the predicate that honours it at
`:784`, keyed on the literal's own `lineno`; and the gate
`test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files`
at `:795`, green. The control existed the whole time in a different file from the one the cell named.

**Declared:** "the fixture-coverage gate that honours the marker, run in Task 1's verify block;
plus Task 1's acceptance criterion requiring the literal string to still appear with unchanged
spelling and spacing."

**Two defects.** (a) "the fixture-coverage gate" names no test function — the exact shape
`CLAUDE.md` § *What does not satisfy it* forbids. (b) `12-06-SUMMARY.md` records that the
plan's `<read_first>` claim was investigated and did not hold: the literal
`# boundary-fixture: intentionally-malformed` occurs **zero** times in
`tests/test_portfolio_certification_gate.py`, both after the plan's edits and against
`git show HEAD`. The acceptance criterion was unsatisfiable in the file it was written about.

**Substitute mechanism located and verified.** The marker and its honouring gate live in a
different file:

| Symbol | Location |
|---|---|
| `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` | `tests/test_portfolio_envelope_boundary_agreement.py:738` |
| `_PORTFOLIO_FIXTURE_TEST_FILES` (+ existence assert) | `:724`, `:728-730` |
| marker-honouring predicate | `:784-791` |
| the gate | `test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files` at `:795` |

Green in this audit's targeted run. The marker's spelling and spacing are intact at `:738` and
`:883`. **The invariant holds; the row does not name what enforces it.**

### OF-04 — `T-12-28`: `shell=True` is present in the file

**CORRECTED 2026-09-09.** Superseded claim: "the file contains no `shell=True`", enforced by text
grep. The grep **hits** — `tests/test_lint_line_length_regression.py:109` contains the string, inside
`_git_ls_files`'s own docstring, where it is documentation of what the function deliberately avoids.
The check reported a violation from prose.

Corrected check: an AST walk, not a text search. Re-run 2026-09-09 —
`[k.arg for n in ast.walk(tree) if isinstance(n, ast.Call) for k in n.keywords]` yields **zero**
`Call` nodes passing a `shell=` keyword, against 1 text-grep hit. The single `subprocess.run` at
`:121` is argv-list form with `cwd=str(REPO_ROOT)`, `check=True`, `timeout=30` and a `GIT_`-stripped
env. The security property holds exactly as claimed; the instrument was wrong, and a text grep over
source is the wrong instrument for a syntactic property.

**Declared:** "Enforcing check in Task 1's acceptance criteria: the file contains no
`shell=True`."

**Measured:** `tests/test_lint_line_length_regression.py:109` contains the string, inside
`_git_ls_files`'s own docstring: *"Built as an argv list, never `shell=True`; `cwd` pinned to
`REPO_ROOT` explicitly rather than …"*. A literal grep for the declared check returns a hit, so
the check as worded fails.

**Substance independently confirmed by AST.** An `ast.walk` over the whole module finds **zero**
`Call` nodes passing a `shell=` keyword. The single `subprocess.run` (`:121`) is an argv list
with `cwd=str(REPO_ROOT)`, `capture_output=True`, `check=True`, `timeout=30` and a `GIT_`-stripped
`env`. **Corrected check:** an AST keyword walk, not a text grep — the same substitution
`test_the_lint_config_pin_file_imports_no_subprocess` already makes for the import question.

---

## Accepted Risks Log

Twenty-three IDs carry `accept` in every appearance, plus `T-12-8`'s plan-06 arm. They
consolidate into the entries below. **Two dated developer rulings govern parts of this phase and
are recorded, not re-adjudicated** (`CLAUDE.md` § *Never re-open a genuinely-performed
checkpoint*).

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-01 | T-12-A1, T-12-A3, T-12-A5, T-12-A6, T-12G-29 | **Q12-A — `accept-nine`.** Nine irreducible `# enforced-by:` marker comments are accepted as written dispositions rather than corrected or suppressed. Recorded verbatim in `12-LINT-MEASUREMENT.md` § Q12-A; pinned by `_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9` and `_Q12A_EXEMPT_MARKER_CITATIONS`, proven still load-bearing by `test_the_enforced_by_marker_exemptions_are_still_load_bearing`. **This audit does not re-open, re-rule, or treat this ruling as suspect.** | Developer (verbatim ruling, `12-LINT-MEASUREMENT.md` § Q12-A) | 2026-09-05 |
| AR-02 | T-12G-08, T-12G-25, T-12G-37, T-12H-37..40, GI-05 | **"Disposition in writing" — the 345 residual.** 345 E501 violations across 94 of 137 ungated tracked `scripts/*.py` files are recorded, counted, located and pinned against growth — not corrected. `ruff check .` therefore still fails, stated plainly in `12-LINT-MEASUREMENT.md` and in `test_the_gate_surface_and_the_ruff_config_reach_agree`'s own failure messages. Neither the config nor `scripts/` was narrowed to flatter the number (`pyproject.toml` clean in `git status`). **This audit does not re-open or re-rule this ruling.** | Developer (verbatim: "Disposition in writing (Recommended)", 1 occurrence, `12-LINT-MEASUREMENT.md`) | 2026-09-06 |
| AR-03 | T-12-1b | **Docstring semantics are not asserted by any test.** 156 rewrapped prose lines: the full-suite runs prove structural non-breakage, not meaning preservation. Discharged by explicit naming in § Accepted residuals, with the closest available check (`tests/test_portfolio_enforced_claim_gate.py`) cited for the CONTROL-01/02/03 claim subset. | Plan `12-10`, § Accepted residuals | 2026-09-06 |
| AR-04 | T-12-8 (plan 06), T-12-SC2 | **Three irreducible `def <name>() -> (` lines.** 111/109/108 columns from the identifier alone; no reflow shortens them without a rename, and each name is resolved as an exact string by the citation gate. Written disposition per D12-20, never a `# noqa` (0 `noqa` occurrences in the file). Re-measured live this audit: exactly 3, at `:343`, `:795`, `:1354`. ROADMAP SC1's parenthetical command is under-specified rather than false, so `ROADMAP.md` is untouched (clean in `git status`). | Plan `12-06` / D12-20, D12-12 | 2026-09-06 |
| AR-05 | T-12-4, T-12-9 | **T-1-11 and stale `module.py:NNN` citations.** No executable gate can stop a future agent running `ruff check --fix`, a formatter, or a repo-wide `ruff check src tests`; and no test resolves prose line-citations. Both are process discipline plus an after-the-fact reviewer command (`git status --porcelain -- 'src/*.py' 'tests/*.py'`, whose 24 untracked paths must be unchanged — **verified unchanged this audit**). Citation repair is referred to Phase 14's triage. | `CLAUDE.md`; plan `12-10` § T-1-11 confirmation | 2026-09-06 |
| AR-06 | T-12G-26 | **The exact 345 pin will redden loudly on unrelated Wave 2D edits.** Deliberate: the ruling asks for "cannot grow silently". A ceiling that permits substitution reproduces WR-03. Cost is a loud, attributable failure naming both readings and the re-pin procedure. | Plan `12-13` | 2026-09-06 |
| AR-07 | T-12H-10 | **The ruff probes are one-off measurements, not standing gates.** No executable check stops a reader mistaking one for the other; `12-15-SUMMARY.md` states it and names `_selects_e501` and `test_no_competing_ruff_configuration_file_exists` as the actual enforcement. | Plan `12-15`, per `12-VALIDATION.md` § Manual-Only Verifications | 2026-09-06 |
| AR-08 | T-12H-12 | **A future ruff release may honour a config key neither gate reads.** Unbounded by construction. Narrowed, not closed: `_selects_e501` now rejects selection replacement, suppression keys and threshold override at both spellings, and the absence gate covers the file-level resolution route. | Plan `12-15` | 2026-09-06 |
| AR-09 | GW-03 (T-12H-37) | **Ruff's trailing-URL `is_overlong` carve-out is unimplemented**, so the gate can false-red and the 345 figure is a pure-Python measurement agreeing with ruff on today's tree rather than a ruff output. Latent: 0 of the 345 are URL-shaped. Referred to Phase 14. | Operator decision at plan time; row in `12-LINT-MEASUREMENT.md:1067` | 2026-09-06 |
| AR-10 | GW-06 (T-12H-38) | **`git ls-files` path quoting** (`core.quotePath` defaults on, no `-z`) and index-vs-worktree divergence produce a crash rather than a diagnosis. Fail-closed today. Referred to Phase 14. | Operator decision; row at `:1070` | 2026-09-06 |
| AR-11 | GW-04, GW-05, GW-07, GI-01..GI-06 (T-12H-25, T-12H-26, T-12H-39, T-12G-15) | **Nine further residuals**, each with its own row and stated reason at `12-LINT-MEASUREMENT.md:1068-1077`: case-sensitive raw-text `noqa` count (GW-04); leg (b) of the W6 coverage claim unfalsifiable by naming (GW-05); carrier-line and adjacent-comment predicates still reading raw text (GW-07); tuple-order dependence (GI-01); two near-identical key tuples (GI-02); a docstring overclaim reworded rather than replaced — **`corrected`, not `accept`** (GI-03); an inaccurate WR-08 caveat premise (GI-04); exact pins over unrelated `scripts/` work (GI-05); `strip()`-vs-exact comparison asymmetry (GI-06). | Operator decision at plan time; plan `12-18` Task 1 | 2026-09-06 |
| AR-12 | T-12H-13, T-12H-27, T-12H-40, T-12H-51, T-12G-38 | **Full-suite budget.** D12-09 closed at five runs; one stated extension was taken (run 6 of 6, 1291 passed, commit `ca043e7122`), and wave two verified by targeted per-file runs citing run 6 as standing evidence. Run 7 was taken by the orchestrator outside any budget and is disclosed as such. | Plans `12-14`..`12-18`; `12-LINT-MEASUREMENT.md` §§ ledger + addendum | 2026-09-06 |
| AR-13 | T-12H-52, T-12H-53 | **Eleven findings uncorrected after wave two, and the pattern itself.** Each is named, reasoned and referred rather than dropped; the record states this was the *second consecutive round* of the same defect class and names the pattern, not only the instances. No test can pre-empt a defect nobody has found. | Plan `12-18` | 2026-09-06 |
| AR-14 | T-12-1b (plan 07 arm) | **CONTROL-03's analyser matches claim phrases from a frozen vocabulary, not meaning.** A rewrap that softened a claim without removing a matched phrase would not be caught. | Plan `12-07` | 2026-09-06 |

---

## Unregistered Flags

**WARNING — no `## Threat Flags` section exists in any of the eighteen `12-*-SUMMARY.md` files.**
`grep -c "^## Threat Flags"` returns 0 for all 18. The executor never emitted the section this
audit is specified to read, so new-attack-surface detection fell back to
`## Deviations from Plan`. This is an instrumentation gap in the workflow, not a defect in the
phase's controls, but it means "no unregistered flags" here is a derived conclusion rather than
a read one.

Six deviations were reviewed for unmapped attack surface. All map to an existing threat:

| Deviation | Source | Maps to |
|---|---|---|
| Two line-number citations invalidated by this plan's own reflow; converted to symbol form | `12-02-SUMMARY.md` | T-12-9 (accept) / AR-05 |
| A transcription error caught during a paragraph rewrap (`aa4_governed_result` retyped) | `12-03-SUMMARY.md` | T-12-1b (accept) / AR-03 — self-caught before ruff/pytest |
| `<read_first>`'s boundary-fixture marker claim does not hold | `12-06-SUMMARY.md` | **OF-03 / T-12-19** |
| `<read_first>`'s `stream_identity_authority.py:83` coordinate does not hold | `12-07-SUMMARY.md` | T-12-14 (coordinates from ruff, never a visual scan) — plan citation error, not a code defect |
| A third, shape-derived exemption class added beyond the plan's two | `12-09-SUMMARY.md` | T-12-26b, T-12G-11 — pinned by identity, not count |
| `_noqa_codes_or_loud_failure` returns `list[str]`, not the sketched `set[str]` | `12-16-SUMMARY.md` | T-12H-16 — a `set` would have reintroduced GR-04 one layer down; the deviation *strengthens* the control |

---

## Known-Red at HEAD — disclosed, not this audit's findings

`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` and
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` are an accepted residual
under a developer ruling of 2026-09-09 (Phase 14 `deferred-items.md` D2). They are not Phase 12's
surface and were not executed by this audit.

## Environmental — the `--basetemp` collision hazard, observed live

Running `tests/test_d8_closure_records.py` produced two failures:

```
FAILED tests/test_d8_closure_records.py::test_no_one_run_request_artifact_was_produced
FAILED tests/test_d8_closure_records.py::test_the_absence_sweep_catches_a_synthetic_offender
  extra: '.pytest-temp/test_ambient_git_dir_cannot_re1/decoy/schemas/aa4_one_run_authorization.json'
         '.pytest-temp/test_injected_fsmonitor_config1/decoy/schemas/aa4_one_run_authorization.json'
```

**Cause: residue in the repository's gitignored `.pytest-temp/` from a concurrent session**
(directory timestamps 14:16–14:22; this audit ran at ~17:1x with its own out-of-repo
`--basetemp`). The sweep at `tests/test_d8_closure_records.py:1038` and `:1110` uses
`REPO_ROOT.rglob("*one_run*")`, which descends into `.pytest-temp/`.

This is `T-12-15` / `T-12G-32`'s hazard materialising. It is **not** a Phase 12 control defect —
`test_d8_closure_records.py` is a Phase 6 file that Phase 12 only reflowed, and no Phase 12
threat declares a mitigation over its sweep root. Deselecting the two contaminated tests, the
file's disposition-classifier surface (`T-12-25`'s actual named check) is **20 passed**. Nothing
was cleaned; the protected worktree is untouched.

Worth carrying forward as a Phase 14 candidate: the sweep should exclude `.pytest-temp/`.

---

## Verification Method

- **Interpreter binding (T-1-28).** Every Python invocation in this audit used
  `./.venv/Scripts/python.exe`; every lint invocation used `./.venv/Scripts/ruff.exe`
  (version 0.16.3, confirmed). No bare `python` was run.
- **Protected worktree (T-1-11).** No `git clean`, `reset`, `stash`, `checkout --`,
  `ruff check --fix`, or repo-wide `ruff check src tests`. Ruff was invoked read-only on three
  explicitly named files. `git status --porcelain -- 'src/*.py' 'tests/*.py'` returns 24 `??`
  and 0 `M`, unchanged from the recorded baseline.
- **Test budget.** The full suite was **not** run. Four targeted per-file batches were executed
  (20, 205, 277, 22 tests) against an out-of-repo `--basetemp` under this session's scratchpad,
  never the pinned `.pytest-temp`.
- **Symbol resolution.** All 62 identifiers extracted from the 198 mitigation cells were
  resolved against `tests/**`, `src/**`, `scripts/**` and `.github/**`: 41 resolved to a real
  `def`, 21 to a real module file. **Zero unresolved.** The archetype failure this audit was
  commissioned to look for — a named mechanism that is not real, as `tokenize.TokenizeError`
  was — does not recur: `tokenize.TokenError` is the name in the tree at
  `tests/test_aa4_suite_lint.py:609`, and `TokenizeError` appears nowhere.
- **Not touched.** No implementation file, no `PLAN.md`, no `SUMMARY.md`, no `ROADMAP.md`, no
  `REQUIREMENTS.md`, no `.planning/STATE.md`. No checkbox ticked. No `gsd-sdk query state.*`
  invoked (T-14-74: the `progress:` block must stay byte-exact).

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-09 | 143 | 139 | 4 | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 119 mitigate, 23 accept, 1 mixed; 0 transfer
- [x] Accepted risks documented in Accepted Risks Log — 14 consolidated entries covering 24 IDs
- [x] Two dated developer rulings recorded with their citations, not re-adjudicated
- [x] `threats_open: 0` confirmed — OF-01..OF-04 all corrected 2026-09-09; each superseded claim quoted in place above its replacement
- [ ] `status: verified` set in frontmatter

**Approval:** OF-01..OF-04 resolved 2026-09-09 by correcting the four mitigation cells to name the
checks that actually hold, then re-run `/gsd:secure-phase`. No implementation change is required
for any of the four; the substantive property was independently verified in every case.
