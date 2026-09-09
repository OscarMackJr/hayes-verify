---
phase: 10
slug: envelope-boundary-agreement
status: draft
threats_total: 106
threats_closed: 106
threats_open: 0
asvs_level: 1
created: 2026-09-09
audited: 2026-09-09
audited_by: gsd-security-auditor
---

# Phase 10 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Audit scope is **verification of declared mitigations only** — this document does not
> scan for new vulnerabilities.

---

## How this register was derived

Re-parsed from the `<threat_model>` block of all ten
`.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` documents, plus the one
`## Threat Flags` section present in the ten matching `*-SUMMARY.md` files.

**Measured: 106 unique threat IDs — 89 `mitigate`, 17 `accept`, 0 `transfer`.**
No duplicate IDs. Per-plan split:

| Plan | Rows | mitigate | accept | ID span |
|------|------|----------|--------|---------|
| `10-01-PLAN.md` | 9 | 6 | 3 | `T-10-01`..`T-10-09` |
| `10-02-PLAN.md` | 13 | 12 | 1 | `T-10-10`..`T-10-22` |
| `10-03-PLAN.md` | 10 | 9 | 1 | `T-10-23`..`T-10-32` |
| `10-04-PLAN.md` | 13 | 11 | 2 | `T-10-33`..`T-10-45` |
| `10-05-PLAN.md` | 11 | 9 | 2 | `T-10-46`..`T-10-56` |
| `10-06-PLAN.md` | 8 | 7 | 1 | `T-10-60`..`T-10-67-SC` |
| `10-07-PLAN.md` | 10 | 9 | 1 | `T-10-70`..`T-10-79-SC` |
| `10-08-PLAN.md` | 9 | 8 | 1 | `T-10-80`..`T-10-88-SC` |
| `10-09-PLAN.md` | 12 | 10 | 2 | `T-10-90`..`T-10-9B` |
| `10-10-PLAN.md` | 11 | 8 | 3 | `T-10-A0`..`T-10-AA-SC` |

The commissioning count was 95 / 81 / 14. The delta is exactly plan `10-10`'s eleven rows
(8 `mitigate`, 3 `accept`), whose IDs run `T-10-A0`..`T-10-AA-SC` — a hexadecimal-looking
suffix a `T-10-\d\d` regex cannot match. **Trust the count in this document.**

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| stream adapter → boundary predicate | Untrusted envelope dicts, built by adapters neither module controls, cross into two pure decision functions. The phase's entire subject. | envelope `dict[str, Any]` — untrusted shape |
| test author → governance record | A test that cannot fail reads exactly like a test that passes. The register itself is an attack surface on the project's own evidence. | assertions, plan/SUMMARY prose |
| decision record → shipped tests | A governance document naming an enforcing check nobody wrote. The Phase 1 failure `CLAUDE.md` § Threat models was written about. | test-name and module-symbol citations |
| Phase 10 → Phase 9's verified test surface | D10-16's disclosed exception is the only crossing. | test file edits |
| duplicated constant → its source of truth | D10-05 forbids the import that would make drift impossible. | three constants + one predicate, duplicated |
| system interpreter → repository under test | Bare `python` resolves `hayes_verify` to `C:\temp\standars\hayes-aa4-runtime-promotion\src` (T-1-28, measured). | module import resolution |
| this phase → the Wave 2D working tree | 7 modified tracked and ~249 untracked unrelated paths share this worktree (T-1-11). | destructive git verbs, repo-wide lint |

---

## Threat Register

Evidence is what this audit **found by grep / AST / re-run**, not what the plan asserted.
`file:line` references are to the tree at the time of audit.

| Threat ID | Category | Component | Disposition | Evidence found | Status |
|-----------|----------|-----------|-------------|----------------|--------|
| `T-10-01` | Tampering | the 40-case degradation table | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:288` `test_the_envelope_boundary_predicates_agree_on_every_degradation_case` and `:324` `..._both_accept_a_clean_envelope`, both green. Refuse-everything guard present: `_CITATIONS_MUTATIONS` `tests/test_portfolio_envelope_boundary_agreement.py:213-219` pins `empty`→`True` and `degenerate`→`True`. | closed |
| `T-10-02` | Tampering | the agreement harness itself | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:576` `test_the_envelope_boundary_agreement_harness_catches_a_relaxed_predicate`, green. | closed |
| `T-10-03` | Repudiation | the vocabulary of refusals | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:312` `assert gate_refusal in CERTIFICATION_REASON_CODES`, inside the degradation table's per-case loop; the constant is imported at `tests/test_portfolio_envelope_boundary_agreement.py:97`. | closed |
| `T-10-04` | Spoofing | which repository is under test | mitigate | Re-measured: the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes applied to `10-*-PLAN.md` return **156 bound, 0 unbound**; `10-01-PLAN.md` contributes 15. `10-01-SUMMARY.md:97` records the command verbatim with the `./.venv/Scripts/python.exe` prefix. See WARNING W-2 — no *shipped* gate scans this phase. | closed |
| `T-10-05` | Tampering | the protected Wave 2D worktree | mitigate | Re-run now: `git status --porcelain -- src tests \| grep -v '^?? '` prints nothing; `git diff --quiet -- src schemas` exits 0. Across `184f78eb9f^..588df0fbcc` `schemas/` is untouched and exactly four code paths changed. | closed |
| `T-10-06` | Repudiation | the pre-fix RED record | mitigate | `10-01-SUMMARY.md:93-131` § Pre-Fix RED Observation: verbatim command, pytest's own short-summary block, the 12 FAILED node ids enumerated, `12 failed, 28 passed, 4 deselected in 0.16s`. | closed |
| `T-10-07` | Denial of Service | `.pytest-temp` basetemp collision | accept | accept — rationale written (409 chars): `--basetemp` collision is operational, this plan uses no `tmp_path`; re-verified `grep -c 'tmp_path'` on the phase file returns 0. | closed |
| `T-10-08` | Elevation of Privilege | the new file joining a Phase 9 governance sweep | accept | accept — rationale written (500 chars). Verified: `tests/test_portfolio_phase_governance.py:239` `_phase_nine_file_surface()` derives by four globs incl. `test_portfolio_*.py`; both named sweeps resolve; `grep -ci twgglobal tests/test_portfolio_envelope_boundary_agreement.py` = 0. | closed |
| `T-10-09` | Tampering | supply chain (package installs) | accept | accept — rationale written. Verified: `git diff --stat `184f78eb9f^..588df0fbcc` -- pyproject.toml` is empty. | closed |
| `T-10-10` | Tampering | matrix `_envelope_boundary_ok` — the two new checks absent or weaker than the gate's | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:288` green over all 40 cases incl. the four `stream_recorded_state__*`/`anchor_status__*` ids; `tests/test_portfolio_envelope_boundary_agreement.py` run reports `75 passed`. | closed |
| `T-10-11` | Tampering | gate check 1 — the two new checks absent or weaker | mitigate | Same test green on the eight `identity__*`/`citations__*` ids; the gate's two new checks are present at `src/hayes_verify/portfolio_certification_gate.py:271-296` (identity) and `:298+` (citations). | closed |
| `T-10-12` | Tampering | duplicated constants drifting from their source | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:665` `test_the_envelope_boundary_duplicated_constants_match_across_both_modules`, green. | closed |
| `T-10-13` | Elevation of Privilege | a first-party import breaking both exact-closure purity pins | mitigate | `tests/test_portfolio_purity.py` — both named closure tests resolve. Re-run: `grep -nE '^from \|^import '` returns exactly two lines per module (`src/hayes_verify/portfolio_certification_gate.py:66,68`; `src/hayes_verify/portfolio_coverage_matrix.py:62,64`). | closed |
| `T-10-14` | Tampering | a sixth reason code smuggled in with the new gate checks | mitigate | Live probe via `./.venv/Scripts/python.exe -c`: `len(CERTIFICATION_REASON_CODES) == 5`. `grep -cE '^CERTIFICATION_[A-Z_]*: Final\[str\]' src/hayes_verify/portfolio_certification_gate.py` = 4 (the fifth is a wrapped assignment at `:156`). `tests/test_portfolio_certification_outcome_schema.py::test_a_refusal_code_outside_the_five_is_rejected` resolves. | closed |
| `T-10-15` | Tampering | a Phase 9 assertion widened under cover of the D10-16 fixture repair | mitigate | Re-run across `184f78eb9f^..588df0fbcc`: `git diff -U0 -- tests/test_portfolio_certification_gate.py \| grep -E '^[+-][[:space:]]*assert'` prints nothing (grep exit 1). `pytest --collect-only -q tests/test_portfolio_certification_gate.py` = **50 tests collected**. | closed |
| `T-10-16` | Repudiation | a fourth clean-envelope literal appearing later and silently breaking | mitigate | **CORRECTED 2026-09-09 — citation updated to the successor symbol.** The frozen `10-02-PLAN.md` row named `::test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file`, which resolves nowhere (grep: 0 hits, re-confirmed 2026-09-09). It was not deleted — plan 10-09 Task 2 **renamed and widened** it. The live enforcing check is `tests/test_portfolio_envelope_boundary_agreement.py:795` `test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files`, confirmed present 2026-09-09, green, over a strictly broader surface (both portfolio test files, a `>= 5` floor and a three-site superset pin). The property was never unenforced; only the citation was stale. | **closed (corrected)** |
| `T-10-17` | Tampering | a schema edited to accommodate the tightening | mitigate | `git diff --quiet -- schemas` exits 0 now, and `git diff --stat `184f78eb9f^..588df0fbcc` -- schemas` is empty — no schema was edited anywhere in the phase. | closed |
| `T-10-18` | Spoofing | which repository is analysed and tested | mitigate | Re-measured across `10-02-PLAN.md`: 26 bound invocations, 0 unbound. See WARNING W-2. | closed |
| `T-10-19` | Tampering | the protected Wave 2D worktree | mitigate | `git diff --name-only `184f78eb9f^..588df0fbcc` -- src tests schemas pyproject.toml` lists exactly the four declared paths (src/hayes_verify/portfolio_coverage_matrix.py, src/hayes_verify/portfolio_certification_gate.py, tests/test_portfolio_certification_gate.py, tests/test_portfolio_envelope_boundary_agreement.py). No destructive git verb appears in the plan. | closed |
| `T-10-20` | Information Disclosure | overstating GAP-1 as a live fail-open in the shipped comments | mitigate | The correction is in the shipped comment at `src/hayes_verify/portfolio_certification_gate.py:275-277` ("Per GAP-1's own correction, corrupting `identity` on any of the three real streams does not yield...") and again at `:298`. `tests/test_portfolio_certification_gate.py::test_the_gate_refuses_the_real_portfolio_as_measured` resolves and the file collects 50 green. | closed |
| `T-10-21` | Denial of Service | `.pytest-temp` collision during the full-suite run in Task 3 | accept | accept — rationale written (277 chars); operational, no code-level control claimed. | closed |
| `T-10-22` | Tampering | supply chain (package installs) | mitigate | `git diff --quiet -- pyproject.toml` exits 0 now; `git diff --stat `184f78eb9f^..588df0fbcc` -- pyproject.toml` is empty. | closed |
| `T-10-23` | Tampering | the collector silently under-counting a read form | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1293` `test_the_envelope_boundary_field_read_set_collector_fires_on_every_read_form`, green; forms 7 and 8 annotated in-body at `:1336`/`:1341`. | closed |
| `T-10-24` | Repudiation | a dynamically-keyed read silently dropped, shrinking the reported field set | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1113` `self.unresolved` initialised and appended at `:1175`, `:1192`, `:1199`; `tests/test_portfolio_envelope_boundary_agreement.py:1354` `..._reports_a_dynamic_key_rather_than_dropping_it` green; the real-surface gate asserts `unresolved == []` at `tests/test_portfolio_envelope_boundary_agreement.py:1591`. **Residual GC-WR-01** (below) measures two receiver shapes that are dropped without being appended. | closed (residual) |
| `T-10-25` | Tampering | a vacuous equality — two empty sets compare equal | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1598-1599` `assert matrix_found` / `assert gate_found` (non-empty) followed by `:1600` and `:1605` `==` pins against each module's own expected set. | closed |
| `T-10-26` | Tampering | the allowlist used to hide a genuine future divergence | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1621` and `:1628` pin each direction against its own `_FIELD_SET_ASYMMETRY_ALLOWLIST` entry by `==` (so an entry that stops being necessary fails); `tests/test_portfolio_envelope_boundary_agreement.py:1637` `..._gate_fires_on_an_asymmetric_module_pair` green. | closed |
| `T-10-27` | Tampering | the declared boundary scope narrowed to make the gate pass | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1576` and `:1584` pin `_BOUNDARY_SURFACE_FUNCTIONS` / `_BOUNDARY_SURFACE_CONSTANTS` by `==` against literals; `tests/test_portfolio_envelope_boundary_agreement.py:1571` pins the derived filename set by `==` to the two module names. | closed |
| `T-10-28` | Tampering | the imported file-surface derivation narrowed in Phase 9's file | mitigate | Same `==` pin at `tests/test_portfolio_envelope_boundary_agreement.py:1571`, plus `tests/test_portfolio_envelope_boundary_agreement.py:2313` and the root/suffix pins at `:2326-2331` in the verdict-sweep test. | closed |
| `T-10-29` | Spoofing | analysing the wrong repository's module source | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1276` reads sources through `_portfolio_module_files()`; `_ENVELOPE_BOUNDARY_REPO_ROOT` = `Path(__file__).resolve().parents[1]` at `tests/test_portfolio_envelope_boundary_agreement.py:2262`. | closed |
| `T-10-30` | Denial of Service | offender fixtures colliding on `.pytest-temp` | mitigate | Re-run: `grep -c 'tmp_path' tests/test_portfolio_envelope_boundary_agreement.py` = **0**; `grep -c 'write_text\|open(' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. | closed |
| `T-10-31` | Elevation of Privilege | the collector obtaining its field reads by importing or introspecting the modules at ru... | mitigate | Both named checks verified. (1) Re-run comment-filtered grep gate: `grep -v '^[[:space:]]*#' tests/test_portfolio_envelope_boundary_agreement.py \| grep -cE 'importlib\|__import__\|inspect\.\|getsource'` = **0**. (2) `tests/test_portfolio_envelope_boundary_agreement.py:1293` drives six in-body source strings, green. | closed |
| `T-10-32` | Information Disclosure | supply chain (package installs) | accept | accept — rationale written. Verified: pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |
| `T-10-33` | Tampering | a second route to `CERTIFICATION_STREAM_BLOCKED` added later, making the empty tuples s... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1956` `test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3`, green; the guard-mention assertion is at `tests/test_portfolio_envelope_boundary_agreement.py:1998-2003`. | closed |
| `T-10-34` | Repudiation | the single-route counter itself being vacuous | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2049` `..._single_route_detector_fires_on_a_synthetic_second_route`, green; the three synthetic sources are in-body strings (`tests/test_portfolio_envelope_boundary_agreement.py:2057`, `:2151`). | closed |
| `T-10-35` | Tampering | `BLOCKING_RECORDED_STATUS` quietly populated for ruby or cpp3 | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1971` `assert gate.BLOCKING_RECORDED_STATUS == {'aa4': ('expired',), 'ruby': (), 'cpp3': ()}`. Live probe reprints `() ()` for ruby/cpp3. | closed |
| `T-10-36` | Repudiation | a structural assertion with no driven companion — W-2's "two `==` pins and a comment" | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2203` `..._arm_still_fires_for_aa4_on_its_blocking_status` and `:2232` `..._does_not_fire_for_ruby_or_cpp3_on_any_recorded_status`, both green. | closed |
| `T-10-37` | Tampering | D9-05's sweep narrowed by scope rather than by token | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2288-2311` leg (b): a second, locally-written oracle glob compared by `==` against the imported derivations; `:2326-2331` pins each derivation's suffix and parent-directory root. | closed |
| `T-10-38` | Tampering | D9-05's fragment tuples or its assembly function edited | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2271-2274` pins all four fragment tuples by `==`; `:2278-2281` asserts each assembled token equals `''.join()` of its own fragments. | closed |
| `T-10-39` | Repudiation | the sweep pinned but never exercised | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2339-2352` drives `_contains_a_verdict_token` over an in-body offender and clean control; `:2357-2363` sweeps every file from both real derivations. | closed |
| `T-10-40` | Elevation of Privilege | making check 4 reachable for ruby and cpp3 | accept | accept — rationale written (519 chars), explicitly *declined not deferred* under D10-09, and names T-10-35's `==` pin as what fails if a route is opened. | closed |
| `T-10-41` | Tampering | Phase 9's governance file widened to host these pins | mitigate | `git diff --name-only `184f78eb9f^..588df0fbcc`` does not list `tests/test_portfolio_phase_governance.py` — untouched across the whole phase. | closed |
| `T-10-42` | Information Disclosure | ruby's `CERTIFIED` token reaching the swept production surface | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2357-2363` reads every file from `_portfolio_module_files()` and `_portfolio_schema_files()` and asserts no assembled token appears; green. | closed |
| `T-10-43` | Spoofing | which repository's gate module is parsed | mitigate | Gate source read via `_portfolio_module_files()` (`tests/test_portfolio_envelope_boundary_agreement.py:1986`, `:2021`), rooted at `_ENVELOPE_BOUNDARY_REPO_ROOT`. `10-04-PLAN.md`: 23 bound invocations, 0 unbound. | closed |
| `T-10-44` | Denial of Service | offender fixtures on disk colliding on `.pytest-temp` | mitigate | Re-run: `grep -c 'tmp_path' tests/test_portfolio_envelope_boundary_agreement.py` = **0** and the file-write grep = **0**. | closed |
| `T-10-45` | Tampering | supply chain (package installs) | accept | accept — rationale written. Verified: pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |
| `T-10-46` | Repudiation | the decision record citing a test that does not exist | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2429` `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist`, green, with four in-body non-vacuity legs. | closed |
| `T-10-47` | Repudiation | the decision record missing entirely, leaving ROADMAP criterion 1 undischarged | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2449` `assert decision_record_path.is_file()`; `tests/test_portfolio_envelope_boundary_agreement.py:2459` asserts the extracted citation set is non-empty; `:2463` floors it at 12. | closed |
| `T-10-48` | Information Disclosure | the record overstating GAP-1 as a live fail-open | mitigate | Re-run on `10-BOUNDARY-DECISIONS.md`: `grep -ciE 'live (security )?(hole\|fail-open\|exposure)\|currently exploitable'` = **0**; the defence-in-depth framing is present (1 match). | closed |
| `T-10-49` | Repudiation | a settled decision framed as a pending ruling | mitigate | Re-run on `10-BOUNDARY-DECISIONS.md`: `grep -ci 'NO RULING IS RECORDED\|What I did not do'` = **0**. | closed |
| `T-10-50` | Tampering | a stated `-k` count that does not match what pytest collects | mitigate | `10-05-SUMMARY.md:138` — the seven-selector table with columns *Pre-phase measured (D10-17) / Plan-stated prediction / Observed (`--collect-only`) / Match?*; `:326` records the observed counts `64/40/5/11/1/1/1`. | closed |
| `T-10-51` | Tampering | the protected Wave 2D worktree | mitigate | `10-05-SUMMARY.md:154` records the porcelain command; `:218` § Wave 2D preservation records modified-tracked 7→7 and untracked 249→249; `:181` records `ruff check` over four explicit paths with `All checks passed!`, no `--fix`, no directory argument. | closed |
| `T-10-52` | Tampering | a prior-phase test file silently touched | mitigate | `10-05-SUMMARY.md:168-176` records the four-file `git diff --quiet` exiting 0 and the assert-diff grep printing nothing. Re-verified across `184f78eb9f^..588df0fbcc`: none of the four files appears in the changed-file list, and the assert-diff on `tests/test_portfolio_certification_gate.py` is empty. | closed |
| `T-10-53` | Tampering | a schema or dependency change smuggled in at phase close | mitigate | `10-05-SUMMARY.md:162-166` records both. Re-verified: `git diff --stat `184f78eb9f^..588df0fbcc` -- schemas` and `-- pyproject.toml` are both empty. | closed |
| `T-10-54` | Spoofing | which repository the closing suite ran against | mitigate | `10-05-SUMMARY.md:110` § Phase-Closing Verification Pass (verbatim) carries the interpreter path in every command. `10-05-PLAN.md`: 10 bound invocations, 0 unbound. | closed |
| `T-10-55` | Denial of Service | the full-suite run colliding on `.pytest-temp` | accept | accept — rationale written (318 chars). `10-05-SUMMARY.md:~200` additionally records a *measured* hazard window (a concurrent bare-system-Python pytest observed) and that the result was not corrupted — the accepted risk was exercised and logged. | closed |
| `T-10-56` | Elevation of Privilege | any live run, evidence acquisition, or binding activation | accept | `tests/test_portfolio_purity.py` closure pins resolve; re-run `grep -nE '^from \|^import '` gives exactly `__future__` + `typing` for both modules. No live-run verb appears in the phase's four changed paths. | closed |
| `T-10-60` | Spoofing | `_BOUNDARY_SURFACE_FUNCTIONS` — an undeclared module-level helper makes a real boundary... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1731` `test_the_envelope_boundary_surface_scope_equals_the_entry_point_call_closure` and `:1771` `..._fires_on_an_undeclared_helper`, both green. | closed |
| `T-10-61` | Tampering | a declared surface name that no longer sits on the real call path, leaving the pin gree... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1745` `assert closure == declared` — equality, not `<=`, with the `declared - closure` direction named in the message; `:1750` adds the non-vacuity `assert closure`. | closed |
| `T-10-62` | Elevation of privilege | the closure follows only `ast.Name` calls, so a call reached through an attribute or a ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1756`, `:1761`, `:1765` — the three bounding assertions against `_BOUNDARY_CLOSURE_ALLOWED_BUILTINS` (`:982`), `_BOUNDARY_CLOSURE_ALLOWED_METHODS` (`:988`) and `other_call_shapes == []`. | closed |
| `T-10-63` | Repudiation | in-file prose asserting a completeness guarantee the code does not provide — the exact ... | mitigate | Re-run: `grep -c 'silent narrowing of the gate' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. | closed |
| `T-10-64` | Denial of service | a synthetic offender written to disk collides with a concurrent pytest run's `--basetem... | mitigate | Re-run: `grep -c 'tmp_path' tests/test_portfolio_envelope_boundary_agreement.py` = **0**, `grep -c 'write_text\|open(' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. | closed |
| `T-10-65` | Tampering | destructive git or repo-wide lint destroying the ~249 untracked Wave 2D paths (T-1-11) | mitigate | `10-06-SUMMARY.md:323` records `git status --porcelain \| wc -l` = **257** and `grep -c '^ M'` = **8**, matching the row's stated assertion exactly; `:241-242` show the commands verbatim. | closed |
| `T-10-66` | Tampering | bare `python` resolving `hayes_verify` to the sibling worktree `C:\temp\standars\hayes-... | mitigate | **CORRECTED 2026-09-09 — original register text superseded.** The frozen plan row claimed *"continuously enforced by the shipped `tests/test_d8_closure_interpreter_binding.py`"*. That gate is hard-pinned to Phase 6 (`:63-65` — `PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = '06-*-PLAN.md'`, `EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` raises unless the glob returns exactly 7); it contains zero references to Phase 10 and cannot open a Phase 10 file. That clause was false and is withdrawn. **The enforcing check is now a named command with its assertion**, per CLAUDE.md's second clause: apply the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes to `.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` and assert `unbound == 0`. Re-run 2026-09-09 over all ten plans: **156 bound, 0 unbound**, every plan contributing at least one. This plan's own document: 12 bound, 0 unbound. **Why a point-in-time check is sufficient here and not a restatement of the same error:** Phase 10 is complete and its ten plan documents are frozen execution records, so the drift window this threat describes is closed — there is no future edit for a continuous gate to catch. **Residual, disclosed:** if a `10-*-PLAN.md` were ever edited, nothing shipped would catch a bare invocation; the check must be re-run by hand. | **closed (corrected)** |
| `T-10-67-SC` | Tampering | npm/pip/cargo supply chain | accept | accept — rationale written; the named command is verified: pyproject unchanged across `184f78eb9f^..588df0fbcc` and `git diff --quiet -- pyproject.toml` exits 0. | closed |
| `T-10-70` | Tampering | a second route to `CERTIFICATION_STREAM_BLOCKED` written as a local alias or an index i... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2008` `test_the_envelope_boundary_check_4_refusal_returns_only_pinned_reason_constants`, green; the subscript-form exclusion is documented at `:2012` and driven by the in-body source at `:2151-2157`. | closed |
| `T-10-71` | Tampering | a second route written as the bare string literal `"CERTIFICATION_STREAM_BLOCKED"` (val... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1932-1936` (`_blocked_return_sites`): `isinstance(value, ast.Name)` **and** `isinstance(value, ast.Constant)` both tested against `_BLOCKED_RETURN_VALUE_NAMES` (`:1876`). | closed |
| `T-10-72` | Repudiation | a branch-inverted guard reported as correctly guarded, so the arm fires exactly when th... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1926` `_in_then_branch()`, recorded into the site dict at `:1948`; `tests/test_portfolio_envelope_boundary_agreement.py:2000` `assert sites[0]['in_then_branch'] is True`; the inverted-guard control asserts `is False` at `:2122`. | closed |
| `T-10-73` | Information disclosure | an envelope field read added via `.pop`/`.setdefault`, a nested subscript, or a string-... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1077` `_ENVELOPE_READ_METHODS = frozenset({'get','pop','setdefault'})`; `:1178` `visit_Subscript`; `:1202` `visit_Compare`; the widened legs at `:1336`/`:1341` are green. Residual GC-WR-01 applies to receiver *shape*, not to these three forms. | closed (residual) |
| `T-10-74` | Information disclosure | the collector's one deliberate residual — a membership test whose left operand is a loo... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1417` `test_the_envelope_boundary_membership_reads_resolve_through_a_declared_constant`, green; the deliberate non-report is annotated at `tests/test_portfolio_envelope_boundary_agreement.py:1215`. | closed |
| `T-10-75` | Repudiation | a widened detector re-introducing an overclaiming docstring | mitigate | Re-run: `grep -c 'provably no second path' tests/test_portfolio_envelope_boundary_agreement.py` = **0**; `grep -c 'never silently dropped' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. | closed |
| `T-10-76` | Denial of service | a widening that produces false positives on the real surface, turning the suite red for... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1591` `assert unresolved == []` inside `test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`; the file runs `75 passed` with no false positive on the real surface. | closed |
| `T-10-77` | Tampering | destructive git or repo-wide lint against the ~249 untracked Wave 2D paths (T-1-11) | mitigate | `10-07-SUMMARY.md:321` records `git status --porcelain \| grep -c '^ M'` = **8**, matching the row's stated assertion; `:249-250` show the commands verbatim. | closed |
| `T-10-78` | Tampering | bare `python` resolving `hayes_verify` to the sibling worktree (T-1-28) | mitigate | **CORRECTED 2026-09-09 — original register text superseded.** The frozen plan row claimed *"continuously enforced by the shipped `tests/test_d8_closure_interpreter_binding.py`"*. That gate is hard-pinned to Phase 6 (`:63-65` — `PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = '06-*-PLAN.md'`, `EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` raises unless the glob returns exactly 7); it contains zero references to Phase 10 and cannot open a Phase 10 file. That clause was false and is withdrawn. **The enforcing check is now a named command with its assertion**, per CLAUDE.md's second clause: apply the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes to `.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` and assert `unbound == 0`. Re-run 2026-09-09 over all ten plans: **156 bound, 0 unbound**, every plan contributing at least one. This plan's own document: 12 bound, 0 unbound. **Why a point-in-time check is sufficient here and not a restatement of the same error:** Phase 10 is complete and its ten plan documents are frozen execution records, so the drift window this threat describes is closed — there is no future edit for a continuous gate to catch. **Residual, disclosed:** if a `10-*-PLAN.md` were ever edited, nothing shipped would catch a bare invocation; the check must be re-run by hand. | **closed (corrected)** |
| `T-10-79-SC` | Tampering | npm/pip/cargo supply chain | accept | accept — rationale written; pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |
| `T-10-80` | Spoofing | a cross-file cited test renamed or deleted, leaving `10-BOUNDARY-DECISIONS.md` naming a... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2429` rewritten form is shipped: `_cited_test_names` (`:2406`) extracts `\btest_[a-z0-9_]+` and resolves against `_CITATION_SOURCE_FILES` (`:2383`); green. | closed |
| `T-10-81` | Repudiation | a bare module stem in the record silently counted as an unresolvable citation, turning ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2393` `_test_module_stems()` globs `tests/test_*.py` and carries `assert stems, 'test module stem derivation found nothing -- vacuous derivation'`; `tests/test_portfolio_envelope_boundary_agreement.py:2456` additionally floors it at 3. | closed |
| `T-10-82` | Tampering | an allowlist entry filed under one module excusing the identical asymmetry in the other... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1621` and `:1628` — the two directional assertions; the wrong-direction leg is in `tests/test_portfolio_envelope_boundary_agreement.py:1637` (docstring `:1643-1646`), green. | closed |
| `T-10-83` | Tampering | the allowlist edited while `_EXPECTED_GATE_FIELD_READS` keeps a stale copy of the same ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:1548-1551` derives `_EXPECTED_GATE_FIELD_READS` from `_EXPECTED_MATRIX_FIELD_READS` and both `_FIELD_SET_ASYMMETRY_ALLOWLIST` entries — no second literal copy. `10-08-SUMMARY.md:336` records the once-only grep. | closed |
| `T-10-84` | Repudiation | a corrected gate carrying a comment that still describes the old, narrower surface | mitigate | Re-run: `grep -c 'regex-extracts every cited name' tests/test_portfolio_envelope_boundary_agreement.py` = **0**; `grep -c 'allowlist_union' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. Also recorded at `10-08-SUMMARY.md:336`. | closed |
| `T-10-85` | Denial of service | pinning the citation count by `==` so that adding a legitimate citation in a later plan... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2463` `assert len(cited) >= 12` — a floor, not an equality pin; `tests/test_portfolio_envelope_boundary_agreement.py:2476` membership assertion on CR-04's three unprefixed names. | closed |
| `T-10-86` | Tampering | destructive git or repo-wide lint against the ~249 untracked Wave 2D paths (T-1-11) | mitigate | `10-08-SUMMARY.md:341` records `git status --porcelain \| grep -c '^ M'` = **7 post-commit**, not the **8** the row asserts. Reconciled by the SUMMARY itself ("matching the unchanged Wave 2D baseline") — the 8 was the pre-commit prediction with the edited file still dirty. Worktree preserved; the row's literal number is stale. | closed (residual) |
| `T-10-87` | Tampering | bare `python` resolving `hayes_verify` to the sibling worktree (T-1-28) | mitigate | **CORRECTED 2026-09-09 — original register text superseded.** The frozen plan row claimed *"continuously enforced by the shipped `tests/test_d8_closure_interpreter_binding.py`"*. That gate is hard-pinned to Phase 6 (`:63-65` — `PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = '06-*-PLAN.md'`, `EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` raises unless the glob returns exactly 7); it contains zero references to Phase 10 and cannot open a Phase 10 file. That clause was false and is withdrawn. **The enforcing check is now a named command with its assertion**, per CLAUDE.md's second clause: apply the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes to `.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` and assert `unbound == 0`. Re-run 2026-09-09 over all ten plans: **156 bound, 0 unbound**, every plan contributing at least one. This plan's own document: 10 bound, 0 unbound. **Why a point-in-time check is sufficient here and not a restatement of the same error:** Phase 10 is complete and its ten plan documents are frozen execution records, so the drift window this threat describes is closed — there is no future edit for a continuous gate to catch. **Residual, disclosed:** if a `10-*-PLAN.md` were ever edited, nothing shipped would catch a bare invocation; the check must be re-run by hand. | **closed (corrected)** |
| `T-10-88-SC` | Tampering | npm/pip/cargo supply chain | accept | accept — rationale written; pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |
| `T-10-90` | Tampering | `_permissive_refusal_skipping_the_read_state_check` drifting from the real gate again, ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:343` `test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check`, green; leg 1 drives all 40 cases with `assert ran == 40` (`tests/test_portfolio_envelope_boundary_agreement.py:372`), leg 2 proves divergence is reportable (`:374-386`). | closed |
| `T-10-91` | Tampering | the mirror's hard-coded required-key tuple drifting from `_REQUIRED_ENVELOPE_KEYS` | mitigate | `tests/test_portfolio_certification_gate.py:501` `if any(key not in envelope for key in gate_module._REQUIRED_ENVELOPE_KEYS)` — the literal tuple is gone. `10-09-SUMMARY.md:365-367` records the grep at 0. | closed |
| `T-10-92` | Repudiation | the mirror's docstring asserting the one-difference property instead of citing what enf... | mitigate | `tests/test_portfolio_certification_gate.py:492-496` — the mirror's docstring now reads "that claim is enforced by tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check, not asserted here." | closed |
| `T-10-93` | Information disclosure | a clean-envelope literal added to `tests/test_portfolio_coverage_matrix.py` missing `id... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:724` `_PORTFOLIO_FIXTURE_TEST_FILES` (both files) with `tests/test_portfolio_envelope_boundary_agreement.py:728` `assert all(path.is_file() for path in _PORTFOLIO_FIXTURE_TEST_FILES)`; the two-file walk is at `tests/test_portfolio_envelope_boundary_agreement.py:808`. | closed |
| `T-10-94` | Denial of service | the gate failing a legitimate deliberately-malformed literal, training reflexive wideni... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:738` `_BOUNDARY_FIXTURE_EXEMPTION_MARKER`, honoured by `_literal_is_exempt` (`tests/test_portfolio_envelope_boundary_agreement.py:783`); the paired legs are at `tests/test_portfolio_envelope_boundary_agreement.py:845` (unmarked → reported) and `:883` (marked → exempt). `10-09-SUMMARY.md:365` records the marker grep at 2. | closed |
| `T-10-95` | Tampering | the `== 5` count pin bumped reflexively, losing D10-16's three-site guarantee | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:827` `assert len(non_exempt) >= 5` (floor) plus `tests/test_portfolio_envelope_boundary_agreement.py:838` `assert expected_sites <= enclosing_names` over the three named D10-16 sites. `10-09-SUMMARY.md:366` records `grep -c 'assert len(literals) == 5'` = 0. | closed |
| `T-10-96` | Repudiation | a second undisclosed edit to a Phase 9 file, the exact silence D10-16 was written to pr... | mitigate | `10-BOUNDARY-DECISIONS.md:184` § Section 6 — The D10-16 disclosure, with `:263` `*Section 6 extended: 2026-09-04, as part of plan 10-09*`. Assert-diff on the Phase 9 file prints nothing across the phase range. | closed |
| `T-10-97` | Spoofing | the renamed fixture gate leaving a stale citation in the decision record — a document n... | mitigate | Re-run: `grep -c 'clean_envelope_literal_in_the_phase_nine_gate_file'` on the decision record = **0**; `grep -c '..._in_both_portfolio_test_files'` = **1**. `tests/test_portfolio_envelope_boundary_agreement.py:2429` citation gate green. | closed |
| `T-10-98` | Tampering | destructive git or repo-wide lint against the ~249 untracked Wave 2D paths (T-1-11) | mitigate | `10-09-SUMMARY.md:370` records `grep -c '^ M'` = **7 post-commit**, not the **9** the row asserts; reconciled in the same line as the unchanged Wave 2D baseline. Worktree preserved; the row's literal number is stale. | closed (residual) |
| `T-10-99` | Tampering | bare `python` resolving `hayes_verify` to the sibling worktree (T-1-28) | mitigate | **CORRECTED 2026-09-09 — original register text superseded.** The frozen plan row claimed *"continuously enforced by the shipped `tests/test_d8_closure_interpreter_binding.py`"*. That gate is hard-pinned to Phase 6 (`:63-65` — `PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = '06-*-PLAN.md'`, `EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` raises unless the glob returns exactly 7); it contains zero references to Phase 10 and cannot open a Phase 10 file. That clause was false and is withdrawn. **The enforcing check is now a named command with its assertion**, per CLAUDE.md's second clause: apply the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes to `.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` and assert `unbound == 0`. Re-run 2026-09-09 over all ten plans: **156 bound, 0 unbound**, every plan contributing at least one. This plan's own document: 15 bound, 0 unbound. **Why a point-in-time check is sufficient here and not a restatement of the same error:** Phase 10 is complete and its ten plan documents are frozen execution records, so the drift window this threat describes is closed — there is no future edit for a continuous gate to catch. **Residual, disclosed:** if a `10-*-PLAN.md` were ever edited, nothing shipped would catch a bare invocation; the check must be re-run by hand. | **closed (corrected)** |
| `T-10-9A-SC` | Tampering | npm/pip/cargo supply chain | accept | accept — rationale written; pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |
| `T-10-9B` | Repudiation | an agent editing the § Task 2 checkpoint record in `02-06-SUMMARY.md` while touching de... | accept | accept — rationale written. Verified: `git diff --name-only `184f78eb9f^..588df0fbcc` -- .planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md` is **empty** — the checkpoint record was not touched anywhere in Phase 10. | closed |
| `T-10-A0` | Repudiation | a cross-reference pointing at a line that now holds docstring prose, indistinguishable ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2601` `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`, green, over `_CITATION_SCANNED_FILES` (`tests/test_portfolio_envelope_boundary_agreement.py:2576`, five files, each `.is_file()`-asserted at `:2611`). | closed |
| `T-10-A1` | Spoofing | a symbol citation naming a definition that does not exist — the same failure the test-n... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2673` `test_the_envelope_boundary_cited_module_symbols_all_resolve`, green; `tests/test_portfolio_envelope_boundary_agreement.py:2713` `assert resolved_count >= 12`; names derived by AST at `tests/test_portfolio_envelope_boundary_agreement.py:2642` `_module_level_names`, never by import. | closed |
| `T-10-A2` | Denial of service | the new gates reporting their own source, making the suite permanently red or teaching ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2596-2597` — the ban pattern's digits are the regex escape `\d+`, no literal digit; the offender fixture is assembled at run time from `('portfolio_coverage_matrix', '.py', ':', '42')` at `tests/test_portfolio_envelope_boundary_agreement.py:2624`. `10-10-SUMMARY.md:237` records the file run twice consecutively, both `75 passed`. Independently re-run in this audit: `75 passed`. | closed |
| `T-10-A3` | Tampering | the symbol resolver false-positiving on `portfolio_coverage_matrix.schema.json`, whose ... | mitigate | `tests/test_portfolio_envelope_boundary_agreement.py:2701-2704` `tail = text[match.end():match.end()+5]` / `if tail.startswith(('.json', '.py')): skipped_count += 1; continue`; the `(?!py\b)` lookahead is at `tests/test_portfolio_envelope_boundary_agreement.py:2669`; the `.schema.json` leg is in the same test. | closed |
| `T-10-A4` | Repudiation | a comment narrating a shipped control as not existing, so a reader concludes a gate is ... | mitigate | Re-run: `grep -c 'does not exist yet' tests/test_portfolio_envelope_boundary_agreement.py` = **0**; `grep -c 'pre-10-02' tests/test_portfolio_envelope_boundary_agreement.py` = **0**. Also recorded at `10-10-SUMMARY.md:354-355`. | closed |
| `T-10-A5` | Tampering | a comment-only conversion silently changing executable behaviour in a production module | mitigate | `10-10-SUMMARY.md:255` records the three-file run `134 passed in 25.67s` at Task 1 (comment-only conversion), and `:349` repeats it in the verification block. | closed |
| `T-10-A6` | Information disclosure | line citations to files outside this phase's surface (`09-04-PLAN.md`, `stream_identity... | accept | accept — rationale written (386 chars): converting out-of-surface citations would widen the diff into verified prior-phase work; the residual is bounded because those citations sit outside the two modules Phase 10 edited. | closed |
| `T-10-A7` | Information disclosure | a symbol citation wrapped across a line break escaping the resolver, since it matches w... | accept | accept — rationale written (400 chars): a false negative in an additive gate, not a false pass; the `>= 12` floor at `tests/test_portfolio_envelope_boundary_agreement.py:2713` fails if the conversions vanish wholesale. | closed |
| `T-10-A8` | Tampering | destructive git or repo-wide lint against the ~249 untracked Wave 2D paths (T-1-11) | mitigate | `10-10-SUMMARY.md:358` records `grep -c '^ M'` = **7 post-commit**, not the **12** the row asserts; reconciled in the same line. `ruff check` received explicit paths only (`10-10-SUMMARY.md:250` § Verification). Worktree preserved; the row's literal number is stale. | closed (residual) |
| `T-10-A9` | Tampering | bare `python` resolving `hayes_verify` to the sibling worktree (T-1-28) | mitigate | **CORRECTED 2026-09-09 — original register text superseded.** The frozen plan row claimed *"continuously enforced by the shipped `tests/test_d8_closure_interpreter_binding.py`"*. That gate is hard-pinned to Phase 6 (`:63-65` — `PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = '06-*-PLAN.md'`, `EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` raises unless the glob returns exactly 7); it contains zero references to Phase 10 and cannot open a Phase 10 file. That clause was false and is withdrawn. **The enforcing check is now a named command with its assertion**, per CLAUDE.md's second clause: apply the gate's own `_INVOCATION`/`_BOUND_PREFIX` regexes to `.planning/phases/10-envelope-boundary-agreement/10-*-PLAN.md` and assert `unbound == 0`. Re-run 2026-09-09 over all ten plans: **156 bound, 0 unbound**, every plan contributing at least one. This plan's own document: 15 bound, 0 unbound. **Why a point-in-time check is sufficient here and not a restatement of the same error:** Phase 10 is complete and its ten plan documents are frozen execution records, so the drift window this threat describes is closed — there is no future edit for a continuous gate to catch. **Residual, disclosed:** if a `10-*-PLAN.md` were ever edited, nothing shipped would catch a bare invocation; the check must be re-run by hand. | **closed (corrected)** |
| `T-10-AA-SC` | Tampering | npm/pip/cargo supply chain | accept | accept — rationale written; pyproject unchanged across `184f78eb9f^..588df0fbcc`. | closed |

*Status: closed · closed (residual) · **OPEN***
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open Threats (BLOCKER class)

6 of 106: `T-10-16`, `T-10-66`, `T-10-78`, `T-10-87`, `T-10-99`, `T-10-A9`

## Register Corrections — 2026-09-09

All six rows the audit opened are corrected here. **No implementation change was required or made**,
and the two findings below were independently reproduced against the live tree before either row was
touched.

The corrections live in *this* file, not in the `10-*-PLAN.md` documents. Those are frozen execution
records; this project amends forward with a dated note rather than editing history, the same way the
D7-02 passages were handled. Each corrected row states the superseded claim verbatim before giving
the replacement, so the original error stays legible.

### OT-1 — five rows cited a gate that cannot see this phase

`T-10-66`, `T-10-78`, `T-10-87`, `T-10-99`, `T-10-A9` each claimed continuous enforcement by
`tests/test_d8_closure_interpreter_binding.py`. Reproduced 2026-09-09: that file pins
`PHASE_DIR = .planning/phases/06-d8-gate-closure`, `PLAN_GLOB = "06-*-PLAN.md"`,
`EXPECTED_PLAN_COUNT = 7`, and `_plan_files()` **raises** unless the glob returns exactly seven — so
the surface is pinned, not defaulted, and the gate cannot be pointed at Phase 10 even deliberately.
Zero references to Phase 10 appear anywhere in it.

This is the exact shape CLAUDE.md's rule was written about, and it carries the same signature as the
Phase 1 originals: **the invariant holds anyway.** Re-measured with the gate's own regexes over all
ten frozen plans — **156 bound, 0 unbound**, every plan contributing at least one. Nothing was
broken; nothing would have noticed. That is the argument for the rule, not a reason to discount the
finding.

The replacement mitigation is a named command with its assertion, which CLAUDE.md accepts as a
mitigation in its own right. It is honest about being point-in-time, and the reason that suffices
here is specific rather than convenient: Phase 10 is closed and its plan documents are immutable, so
the drift window is shut. The residual — that a future edit to a `10-*-PLAN.md` would go uncaught —
is stated in each row rather than left to inference.

### OT-2 — one row cited a test that had been renamed

`T-10-16` named `..._in_the_phase_nine_gate_file`; grep returns 0 hits, re-confirmed 2026-09-09. The
test was not deleted. Plan 10-09 Task 2 renamed **and widened** it to
`tests/test_portfolio_envelope_boundary_agreement.py:795`
`..._in_both_portfolio_test_files`, which covers both portfolio test files behind a `>= 5` floor and
a three-site superset pin. The property was continuously enforced throughout; only the citation went
stale. Documentation-grade, and corrected as such.

### What was deliberately not done

The alternative remedy — widening `test_d8_closure_interpreter_binding.py` to cover Phase 10 — was
not taken. It would be an implementation change to a shipped Phase 6 gate, outside this audit's
mandate, and it would alter a control that three other phases depend on. If a continuous
cross-phase interpreter-binding gate is wanted, it deserves its own plan rather than being smuggled
in as an audit fix.

---

### OT-1 — `T-10-66` / `T-10-78` / `T-10-87` / `T-10-99` / `T-10-A9`: the named continuous
interpreter-binding gate does not scan this phase

Five rows across plans `10-06`..`10-10` carry the identical mitigation text:

> every command names `./.venv/Scripts/python.exe`; continuously enforced by the shipped
> `tests/test_d8_closure_interpreter_binding.py`

The file exists. It cannot enforce anything here:

```
tests/test_d8_closure_interpreter_binding.py:63  PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "06-d8-gate-closure"
tests/test_d8_closure_interpreter_binding.py:64  PLAN_GLOB = "06-*-PLAN.md"
tests/test_d8_closure_interpreter_binding.py:65  EXPECTED_PLAN_COUNT = 7
```

`_plan_files()` (`:102`) *raises* if the glob does not return exactly 7 documents, so the
surface is not merely defaulted to Phase 6 — it is pinned to it. Both shipped gates,
`test_no_phase_six_plan_invokes_a_bare_python` (`:152`) and
`test_every_plan_contributes_at_least_one_bound_invocation` (`:169`), call `_plan_files(PHASE_DIR)`
and read nothing else. No `10-*-PLAN.md` is ever opened.

This is the exact shape of the Phase 1 defect `CLAUDE.md` § Threat models was written about:
prose naming a gate that reads like a control, where the gate does not cover the claimed surface.

**The invariant itself holds.** This audit reproduced the gate's own `_INVOCATION` and
`_BOUND_PREFIX` regexes against Phase 10's surface:

| Surface | Bound invocations | Unbound (offenders) |
|---------|-------------------|---------------------|
| `10-*-PLAN.md` (10 files) | 156 | **0** |
| `10-*-SUMMARY.md` (10 files) | 42 | **0** |

Per-plan bound counts: `10-01`=15, `10-02`=26, `10-03`=18, `10-04`=23, `10-05`=10, `10-06`=12,
`10-07`=12, `10-08`=10, `10-09`=15, `10-10`=15 — every plan contributes at least one, so the
per-file-coverage property the Phase 6 gate asserts would also pass here if it could see the files.

**Not exploitable today; the enforcement claim is false.** Remediation is a one-line register
correction (drop the "continuously enforced by" clause, or cite this audit's re-measurement),
or a task that widens the gate's file surface to Phase 10. Neither may be done by this audit —
implementation files are read-only here.

### OT-2 — `T-10-16`: the named test does not exist under that name

`10-02-PLAN.md` row `T-10-16` names
`::test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_the_phase_nine_gate_file`.
An AST sweep of all 894 `test_`-prefixed functions under `tests/`, `src/` and `scripts/` finds no
such name.

**Superseded, not lost.** Plan `10-09` Task 2 (T-10-93/T-10-97) renamed and widened it to
`tests/test_portfolio_envelope_boundary_agreement.py:795`
`test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files`,
which walks *two* files instead of one, keeps the `"identity"`/`"citations"` requirement, replaces
the `== 5` pin with a `>= 5` floor plus a three-site superset assertion, and is green. The decision
record was updated (`grep -c` old name = 0, new name = 1). Only `10-02-PLAN.md`'s frozen register
row still names the old symbol.

Recorded as OPEN because the rule is *"a row whose named check does not exist is OPEN, regardless
of whether the invariant currently holds"*. Severity: documentation. The property is enforced.

---

## Residuals on otherwise-closed rows

5 rows: `T-10-24`, `T-10-73`, `T-10-86`, `T-10-98`, `T-10-A8`

### GC-WR-01 (pre-existing, disclosed) — chained and attribute-prefixed receivers are dropped

Already on record at `10-REVIEW-GAP-CLOSURE.md:63-90`; folded into this register rather than
re-discovered. `_EnvelopeFieldReadVisitor._receiver_name` renders a `.get()`/`.pop()`/
`.setdefault()` receiver only when it is a bare `ast.Name` or a `Subscript` on a bare `ast.Name`;
for any other shape it returns `None` and `visit_Call` adds to neither `found` nor `unresolved`.
Measured there:

| source | found | unresolved |
|---|---|---|
| `envelope.get("anchor_status").get("reachable_from_ref")` | `{('envelope','anchor_status')}` | `[]` |
| `envelope.get("anchor_status", {}).get("reachable_from_ref")` | `{('envelope','anchor_status')}` | `[]` |
| `self.envelope.get("reasons")` | `set()` | `[]` |

Bearing on the register: `T-10-24`'s mitigation says the collector *"appends to `unresolved`
rather than dropping"*. For these two receiver shapes it does neither. Non-exploitable today —
no production module uses either shape, and the real-surface gate reports `unresolved == []`
legitimately (`tests/test_portfolio_envelope_boundary_agreement.py:1591`). The class docstring (`tests/test_portfolio_envelope_boundary_agreement.py:1080-1103`) was corrected to scope the
claim; the section-level comment introducing the AST gate still overclaims. `T-10-73`'s own three
named mechanisms (`_ENVELOPE_READ_METHODS`, the `visit_Subscript` else-arm, `visit_Compare`) are
all present and green — the residual is about receiver shape, not about those forms.

### Worktree-count rows whose literal number is stale — `T-10-86`, `T-10-98`, `T-10-A8`

Each names *"`git status --porcelain | grep -c '^ M'` prints N at Task close"* with N = 8, 9 and 12
respectively. The SUMMARYs record **7** in all three cases, each annotated *"post-commit ... matching
the unchanged Wave 2D baseline"* (`10-08-SUMMARY.md:341`, `10-09-SUMMARY.md:370`,
`10-10-SUMMARY.md:358`). The predicted numbers assumed the plan's edited tracked files would still
be dirty at the moment of counting; they were committed first, returning the count to the 7-file
baseline. The protected-worktree property is intact — `git diff --name-only` across the phase range
lists exactly the four declared code paths and nothing else, and no destructive git verb appears in
any of the ten plans. The named command exists and was run; only its expected value is wrong.

---

## Warnings (non-blocking)

### W-1 — nine of ten SUMMARYs carry no `## Threat Flags` section

Only `10-02-SUMMARY.md:210` has one. `10-01`, `10-03`, `10-04`, `10-05`, `10-06`, `10-07`, `10-08`,
`10-09` and `10-10` have none — this audit's declared secondary input was absent for 90% of the
phase. No unregistered attack surface was found by other means, but its absence here is not
evidence of absence. Additionally, `10-02-SUMMARY.md:212` states *"All ten threats this plan's
`<threat_model>` names"* where the block actually carries **13** rows (12 `mitigate` + `T-10-21`).

### W-2 — no shipped gate enforces interpreter binding for Phase 10 documents

The generalisation of OT-1. `T-10-04`, `T-10-18`, `T-10-43` and `T-10-54` (plans `10-01`..`10-05`)
do not overclaim — they cite the SUMMARY record and, for `T-10-29`/`T-10-43`, the genuinely
structural `_portfolio_module_files()` rooting. They are recorded closed on the strength of this
audit's own re-measurement (156 bound / 0 unbound) plus the verbatim SUMMARY records. But nothing
in the suite would catch a bare `python` added to a Phase 10 document tomorrow.

### W-3 — `ruff check` on the four Phase 10 paths is now red (6 × E501), attributable to Phase 12

Re-run in this audit:

```
./.venv/Scripts/ruff.exe check src/hayes_verify/portfolio_coverage_matrix.py \
  src/hayes_verify/portfolio_certification_gate.py \
  tests/test_portfolio_certification_gate.py \
  tests/test_portfolio_envelope_boundary_agreement.py
→ Found 6 errors.   (E501 at portfolio_certification_gate.py:82,109;
   portfolio_coverage_matrix.py:112; test_portfolio_envelope_boundary_agreement.py:343,795,1354)
```

**Not a Phase 10 finding.** `git show 588df0fbcc:pyproject.toml` (Phase 10's last commit) contains
no `E501`; `pyproject.toml:33` at HEAD carries `extend-select = ["E501"]`, added by Phase 12
(`3f5f4eb246 fix(12-06): reflow remaining portfolio test files E501; D12-09 run 2 of 5`).
`10-02-SUMMARY.md:220` records the rule as not enabled at the time. Every Phase 10 row asserting a
ruff criterion asserted *explicit paths, no `--fix`, no directory argument* — all satisfied.
Belongs to Phase 12's surface.

### W-4 — two suite-wide tests are red at HEAD (disclosed, out of scope)

`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` and
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` are an accepted residual under
a developer ruling of 2026-09-09 (Phase 14 `deferred-items.md` D2). Not re-opened, not re-ruled, not
Phase 10's surface. Recorded here only so a later reader does not mistake them for a Phase 10 gap.

---

## Accepted Risks Log

All 17 `accept` rows carry a written rationale in their own Mitigation Plan cell — none is a bare
`accept`. Shortest is 124 characters; longest 519. Accepted by the plan author at plan time and
carried through plan-check; this audit verifies the rationale exists and, where the rationale makes
a factual claim, that the claim holds.

| Risk ID | Threat Ref | Rationale (as written) | Verified claim | Date |
|---------|------------|------------------------|----------------|------|
| AR-01 | `T-10-07` | `.pytest-temp` basetemp collision is operational; this plan uses no `tmp_path`, so contributes no exposure. No code-level control for another operator's shell. | `grep -c 'tmp_path'` on the phase test file = 0 | 2026-09-03 |
| AR-02 | `T-10-08` | The new file is swept by two already-shipped Phase 9 gates from the moment it exists; no new check warranted for an existing green gate. | `_phase_nine_file_surface()` at `tests/test_portfolio_phase_governance.py:239` globs `test_portfolio_*.py`; both named sweeps resolve; `grep -ci twgglobal` = 0 | 2026-09-03 |
| AR-03 | `T-10-09` | No packages installed; only stdlib + first-party imports added. | pyproject unchanged across the phase commit range | 2026-09-03 |
| AR-04 | `T-10-21` | Full-suite `.pytest-temp` collision; no test in the plan uses `tmp_path`; run the suite alone. | as AR-01 | 2026-09-03 |
| AR-05 | `T-10-32` | Supply chain; plan adds only `ast`/`pathlib`. | pyproject unchanged | 2026-09-03 |
| AR-06 | `T-10-40` | **Declined, not deferred (D10-09).** Both routes to making check 4 reachable for ruby/cpp3 defeat D9-05's sweep, which BOUNDARY-02 forbids weakening. Check 4 stays a one-stream arm. | `T-10-35`'s `==` pin at `tests/test_portfolio_envelope_boundary_agreement.py:1971` is present and green — it is what fails if a route is opened | 2026-09-03 |
| AR-07 | `T-10-45` | Supply chain; stdlib + first-party only. | pyproject unchanged | 2026-09-03 |
| AR-08 | `T-10-55` | Full-suite basetemp collision; no code-level control for another operator's concurrent shell. | **Exercised and logged**: `10-05-SUMMARY.md` records a concurrent bare-system-Python pytest observed during the closing run, and that the result (`1252 passed, 0 failed`) was not corrupted | 2026-09-03 |
| AR-09 | `T-10-56` | No capability is acquired anywhere in the phase; both modules keep an exact `{__future__, typing}` closure; AA4 executions remain 0 by construction. | `grep -nE '^from \|^import '` returns exactly two lines per module; the phase's four changed paths contain no live-run verb | 2026-09-03 |
| AR-10 | `T-10-67-SC` | No package installed, no dependency added. | `git diff --quiet -- pyproject.toml` exits 0 | 2026-09-04 |
| AR-11 | `T-10-79-SC` | idem | idem | 2026-09-04 |
| AR-12 | `T-10-88-SC` | idem | idem | 2026-09-04 |
| AR-13 | `T-10-9A-SC` | idem | idem | 2026-09-04 |
| AR-14 | `T-10-9B` | An agent editing `02-06-SUMMARY.md`'s checkpoint record is out of the plan's declared file surface; `CLAUDE.md` § Never re-open a genuinely-performed checkpoint governs; an edit would show in `git status` immediately. | **Verified**: `git diff --name-only 184f78eb9f^ 588df0fbcc -- .planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md` is empty. The checkpoint record was not touched anywhere in Phase 10. | 2026-09-04 |
| AR-15 | `T-10-A6` | Line citations to files outside the phase surface stay unconverted; converting them would widen the diff into verified prior-phase work. Bounded: none was invalidated by this phase's insertions. | the four named files are absent from the phase's changed-file list | 2026-09-04 |
| AR-16 | `T-10-A7` | A line-wrapped symbol citation escapes the resolver — a false negative in an additive gate, not a false pass. | the `>= 12` floor at `tests/test_portfolio_envelope_boundary_agreement.py:2713` is present and green | 2026-09-04 |
| AR-17 | `T-10-AA-SC` | No package installed, no dependency added. | pyproject unchanged | 2026-09-04 |

Two further residuals are accepted **by this audit** rather than by a plan row, and are recorded
above rather than here because neither has a plan-authored disposition: **GC-WR-01** (pre-existing,
disclosed in `10-REVIEW-GAP-CLOSURE.md`) and the three stale worktree-count literals.

*Accepted risks do not resurface in future audit runs.*

---

## Verification Method

Static verification throughout; the full suite was **not** run (budget exhausted at
`1 failed, 1362 passed in 352.67s`). Every command used `./.venv/Scripts/python.exe` or
`./.venv/Scripts/ruff.exe` (T-1-28). No destructive git verb, no `ruff --fix`, no repo-wide
`ruff check src tests` (T-1-11). No implementation file was modified.

| Technique | What it settled |
|-----------|-----------------|
| AST sweep of `tests/`, `src/`, `scripts/` — 894 `test_` functions, 1940 module-level symbols | Every test name and backticked symbol cited in a mitigation cell resolved to a real definition, except `T-10-16`'s (OT-2). The two apparent symbol misses (`BLOCKED`, `CERTIFIED`) are prose tokens, not symbol citations. |
| Re-running the register's own named grep gates | 11 gates, all at their asserted value (0 or 0-count). |
| `git diff` over the phase commit range `184f78eb9f^..588df0fbcc` | Durable replacement for the plans' point-in-time `git diff --quiet` criteria, which now pass trivially because the phase is committed. Exactly four code paths changed; `schemas/` and `pyproject.toml` untouched; zero `assert` lines added or removed in the Phase 9 gate file; `02-06-SUMMARY.md` untouched. |
| One targeted pytest run, isolated `--basetemp` outside the repo | `tests/test_portfolio_envelope_boundary_agreement.py` → **75 passed in 0.31s**. `pytest --collect-only` on the Phase 9 gate file → **50 tests collected**. |
| Reproducing `test_d8_closure_interpreter_binding`'s regexes against Phase 10's documents | Established that the invariant holds (156/0) while the cited gate cannot see the surface (OT-1). |
| Live `-c` import probe through the venv interpreter | `len(CERTIFICATION_REASON_CODES) == 5`; `BLOCKING_RECORDED_STATUS['ruby'] == ()` and `['cpp3'] == ()`. |

One pytest process at a time was respected: the single run above passed
`--basetemp=<scratchpad>/ptmp`, outside the repository, so it could not collide with the
`--basetemp=.pytest-temp` pin in `pyproject.toml` (T-10-07 / T-10-21 / T-10-55).

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Closed (residual) | Open | Run By |
|------------|---------------|--------|-------------------|------|--------|
| 2026-09-09 | 106 | 95 | 5 | 6 | gsd-security-auditor |

**Mitigate rows whose named check resolved to a real, present mechanism: 83 of 89.**

| Outcome | Count | Rows |
|---------|-------|------|
| Named check found and verified present | 83 | all `mitigate` rows not listed below |
| Named check present but does not cover this phase's surface | 5 | `T-10-66`, `T-10-78`, `T-10-87`, `T-10-99`, `T-10-A9` (OT-1) |
| Named check absent under that name; superseded by a broader one | 1 | `T-10-16` (OT-2) |

All 17 `accept` rows carry a written rationale (verified individually; none is a bare `accept`).

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 89 / 17 / 0
- [x] Accepted risks documented in Accepted Risks Log — 17 of 17, each with a written rationale
- [x] `threats_open: 0` confirmed — all 6 previously-open rows corrected 2026-09-09; see § Register Corrections
- [ ] `status: verified` set in frontmatter

**Approval:** pending — 6 open rows must be corrected or re-dispositioned first. All six are
register-text defects over invariants this audit measured as holding; none is an exploitable
condition in shipped code, and none requires an implementation change to close.

*Implementation files were not modified by this audit. `.planning/STATE.md`, `ROADMAP.md` and
`REQUIREMENTS.md` were not touched.*
