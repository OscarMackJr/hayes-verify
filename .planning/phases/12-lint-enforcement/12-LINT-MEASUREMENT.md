# Phase 12: Lint Enforcement — Measurement Record

## Opening prose

This is the single home for every measurement this phase (LINT-01/02/03) makes (D12-06). It is
written incrementally, by plan, across the phase: plan `12-01` creates it and fills every section a
before-capture can fill; plan `12-01` Task 2 fills the "After" section and the transition; plan
`12-01` Task 3 fills the Q12-A ruling; plans `12-06`..`12-10` fill the remaining placeholders. Nothing
in this document is quoted from `12-CONTEXT.md`'s awk-proxy baseline without being re-derived here
against the live tree.

**Written:** 2026-09-05 (Task 1, before `pyproject.toml` is touched).

**Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`

**Observed interpreter path**, proving T-1-28 binding resolved to this tree and not the sibling
worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src`:

    $ ./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"
    C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py

## Section: The documented command, and which shell form was run (D12-11 / D12-18)

The canonical invocation, run this session from the repository root in Git Bash:

```bash
git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache
```

and, for the enumeration form used throughout this document:

```bash
git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache --output-format concise
```

The verified cross-shell equivalent (PowerShell, this repository's primary shell; `12-RESEARCH.md`
Q5 tested this form and reproduced the identical count this session):

```powershell
$files = git ls-files -- 'src/*.py' 'tests/*.py'
& './.venv/Scripts/python.exe' -m ruff check --no-cache @files
& './.venv/Scripts/python.exe' -m ruff check --select E501 --no-cache --output-format concise @files
```

`xargs` has no native PowerShell equivalent; array-splatting (`@files`) is the verified substitute —
`git ls-files` emits one path per line, PowerShell's pipeline captures it as a string array, and
`@files` expands it as discrete positional arguments rather than one concatenated string
(`12-RESEARCH.md` Q5).

**Argument-length headroom** (`12-RESEARCH.md` Q5): `git ls-files -- 'src/*.py' 'tests/*.py' | wc -l`
returns **99 files**, re-confirmed this session, totalling roughly 4,000 characters as one argument
list — well inside Windows' `CreateProcess` limit of roughly 8,191 characters, in either shell form.

**Wave 2D exclusion is a property of the command's construction, not a promise about how it is
used.** `git ls-files` returns tracked paths only, and all 24 Wave 2D `.py` files under `src/` and
`tests/` are untracked — confirmed this session by `git status --porcelain -- 'src/*.py' 'tests/*.py'`
(§ below). No glob pattern passed to `git ls-files` can ever surface an untracked path; this is
structural, not enforced by convention.

## Section: Which command form carries the liveness evidence

ROADMAP SC1 says the documented command "demonstrates it now reports violations where selecting it
before reported none", and names `ruff check --select E501 src tests` parenthetically. But a CLI
`--select` **replaces** the configured rule set outright; it does not read `[tool.ruff.lint]
extend-select` at all. Measured this session, **before** any `pyproject.toml` edit: the `--select
E501` form already reports `Found 234 errors.` (§ Before, below). **There is no 0→N transition in
that command form, and this record does not claim one.**

The genuine 0→N transition belongs to the **config-driven** form — `ruff check` with no `--select` —
which this session measured reporting `All checks passed!` before the config change (§ Before) and
which Task 2 of this plan re-measures after `extend-select = ["E501"]` lands, precisely because the
config edit is what makes E501 live.

Therefore:

- **Liveness evidence (D12-05, SC1's substance):** the config-driven form. Captured before (this
  section) and after (Task 2's section, below).
- **Enumeration command (D12-11, SC1's parenthetical scoped per its own qualifier):** the `--select
  E501` form. It is the right tool for enumerating the remediation surface because it does not depend
  on config state, and it is the form this phase's later plans use per file. It carries **no**
  transition meaning — it reads `Found 234 errors.` both before and after the config edit, by
  construction of `--select`.
- **SC1's phrasing is under-specified, not false.** Its own qualifier ("scoped per the
  protected-worktree rule") already admits a scoped command, and its intent — prove the setting is
  live, not merely declared — is served exactly by the config-driven capture. D12-12 already decided
  no planning document is edited; this section is where the resolution is recorded, and
  `.planning/ROADMAP.md` is not touched by this plan or any plan in this phase.
- **SC1's literal `src tests` argument is unsafe under T-1-11.** The untracked Wave 2D paths under
  `src/` (`src/hayes_verify/evaluator_families/`, `src/hayes_verify/evaluator_registry.py`) sit inside
  the literal `src` directory tree; a bare `ruff check ... src tests` invocation (as opposed to a
  `git ls-files`-driven one) would reach them. This is why the command actually run in this document is
  always the `git ls-files`-piped form, never SC1's literal parenthetical text.

## Section: Before (E501 not selected)

Both blocks below were captured and this document was committed **before** `pyproject.toml` was
touched in any way — the before-capture is its own commit, containing only this document.

### Config-driven form (the liveness-evidence command)

    $ git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache
    All checks passed!

- **Exit status:** `0`
- **Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`

### `--select E501` form (the enumeration command; the in-scope line list this phase works from)

    $ git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache --output-format concise
    src\hayes_verify\aa4_github_app_launcher.py:41:101: E501 Line too long (106 > 100)
    src\hayes_verify\aa4_github_app_launcher.py:374:101: E501 Line too long (101 > 100)
    src\hayes_verify\aa4_github_app_launcher.py:384:101: E501 Line too long (102 > 100)
    src\hayes_verify\aa4_github_app_launcher.py:479:101: E501 Line too long (107 > 100)
    src\hayes_verify\aa4_live_runtime.py:344:101: E501 Line too long (103 > 100)
    src\hayes_verify\aa4_live_runtime.py:449:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_live_runtime.py:450:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_live_runtime.py:537:101: E501 Line too long (104 > 100)
    src\hayes_verify\aa4_live_runtime.py:551:101: E501 Line too long (108 > 100)
    src\hayes_verify\aa4_live_runtime.py:608:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_run_orchestration.py:676:101: E501 Line too long (104 > 100)
    src\hayes_verify\aa4_run_orchestration.py:709:101: E501 Line too long (102 > 100)
    src\hayes_verify\aa4_run_orchestration.py:743:101: E501 Line too long (101 > 100)
    src\hayes_verify\aa4_run_orchestration.py:828:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_run_orchestration.py:875:101: E501 Line too long (120 > 100)
    src\hayes_verify\aa4_run_orchestration.py:876:101: E501 Line too long (114 > 100)
    src\hayes_verify\aa4_run_orchestration.py:879:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_run_orchestration.py:922:101: E501 Line too long (101 > 100)
    src\hayes_verify\aa4_run_orchestration.py:957:101: E501 Line too long (101 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1008:101: E501 Line too long (102 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1118:101: E501 Line too long (110 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1119:101: E501 Line too long (109 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1120:101: E501 Line too long (110 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1144:101: E501 Line too long (104 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1179:101: E501 Line too long (106 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1180:101: E501 Line too long (105 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1181:101: E501 Line too long (106 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1182:101: E501 Line too long (106 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1183:101: E501 Line too long (106 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1187:101: E501 Line too long (109 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1188:101: E501 Line too long (108 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1189:101: E501 Line too long (109 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1190:101: E501 Line too long (109 > 100)
    src\hayes_verify\aa4_run_orchestration.py:1191:101: E501 Line too long (109 > 100)
    src\hayes_verify\aa4_run_record_sink.py:5:101: E501 Line too long (107 > 100)
    src\hayes_verify\aa4_run_record_sink.py:7:101: E501 Line too long (107 > 100)
    src\hayes_verify\portfolio_certification_gate.py:82:101: E501 Line too long (112 > 100)
    src\hayes_verify\portfolio_certification_gate.py:109:101: E501 Line too long (132 > 100)
    src\hayes_verify\portfolio_certification_gate.py:112:101: E501 Line too long (117 > 100)
    src\hayes_verify\portfolio_certification_gate.py:184:101: E501 Line too long (118 > 100)
    src\hayes_verify\portfolio_certification_gate.py:247:101: E501 Line too long (130 > 100)
    src\hayes_verify\portfolio_certification_gate.py:270:101: E501 Line too long (129 > 100)
    src\hayes_verify\portfolio_certification_gate.py:283:101: E501 Line too long (126 > 100)
    src\hayes_verify\portfolio_certification_gate.py:295:101: E501 Line too long (130 > 100)
    src\hayes_verify\portfolio_coverage_matrix.py:104:101: E501 Line too long (116 > 100)
    src\hayes_verify\portfolio_coverage_matrix.py:111:101: E501 Line too long (141 > 100)
    src\hayes_verify\portfolio_coverage_matrix.py:174:101: E501 Line too long (119 > 100)
    src\hayes_verify\portfolio_coverage_matrix.py:177:101: E501 Line too long (105 > 100)
    src\hayes_verify\portfolio_coverage_matrix.py:197:101: E501 Line too long (128 > 100)
    src\hayes_verify\stream_adapter_aa4.py:57:101: E501 Line too long (103 > 100)
    src\hayes_verify\stream_adapter_aa4.py:281:101: E501 Line too long (107 > 100)
    src\hayes_verify\stream_adapter_aa4.py:283:101: E501 Line too long (108 > 100)
    src\hayes_verify\stream_adapter_aa4.py:298:101: E501 Line too long (107 > 100)
    src\hayes_verify\stream_adapter_cpp3.py:80:101: E501 Line too long (104 > 100)
    src\hayes_verify\stream_adapter_cpp3.py:381:101: E501 Line too long (103 > 100)
    src\hayes_verify\stream_adapter_cpp3.py:385:101: E501 Line too long (104 > 100)
    src\hayes_verify\stream_adapter_ruby.py:30:101: E501 Line too long (101 > 100)
    src\hayes_verify\stream_adapter_ruby.py:83:101: E501 Line too long (104 > 100)
    src\hayes_verify\stream_adapter_ruby.py:117:101: E501 Line too long (104 > 100)
    src\hayes_verify\stream_adapter_ruby.py:168:101: E501 Line too long (112 > 100)
    src\hayes_verify\stream_adapter_ruby.py:395:101: E501 Line too long (106 > 100)
    src\hayes_verify\stream_adapter_ruby.py:397:101: E501 Line too long (107 > 100)
    src\hayes_verify\stream_adapter_ruby.py:412:101: E501 Line too long (106 > 100)
    src\hayes_verify\stream_adapter_ruby.py:593:101: E501 Line too long (108 > 100)
    src\hayes_verify\stream_identity_authority.py:207:101: E501 Line too long (102 > 100)
    src\hayes_verify\stream_portfolio_reader.py:125:101: E501 Line too long (113 > 100)
    src\hayes_verify\stream_portfolio_reader.py:133:101: E501 Line too long (126 > 100)
    tests\aa4_suite_coverage_analyser.py:76:101: E501 Line too long (101 > 100)
    tests\aa4_suite_coverage_analyser.py:82:101: E501 Line too long (101 > 100)
    tests\aa4_suite_coverage_analyser.py:90:101: E501 Line too long (103 > 100)
    tests\aa4_suite_coverage_analyser.py:95:101: E501 Line too long (101 > 100)
    tests\aa4_suite_coverage_analyser.py:133:101: E501 Line too long (104 > 100)
    tests\aa4_suite_coverage_analyser.py:136:101: E501 Line too long (104 > 100)
    tests\aa4_suite_coverage_analyser.py:137:101: E501 Line too long (106 > 100)
    tests\aa4_suite_coverage_analyser.py:187:101: E501 Line too long (102 > 100)
    tests\aa4_suite_coverage_analyser.py:316:101: E501 Line too long (101 > 100)
    tests\aa4_suite_coverage_analyser.py:342:101: E501 Line too long (103 > 100)
    tests\aa4_suite_coverage_analyser.py:404:101: E501 Line too long (104 > 100)
    tests\aa4_suite_coverage_analyser.py:479:101: E501 Line too long (101 > 100)
    tests\aa4_suite_coverage_analyser.py:480:101: E501 Line too long (103 > 100)
    tests\aa4_suite_coverage_analyser.py:481:101: E501 Line too long (102 > 100)
    tests\aa4_suite_coverage_analyser.py:484:101: E501 Line too long (102 > 100)
    tests\aa4_suite_coverage_analyser.py:564:101: E501 Line too long (101 > 100)
    tests\aa4_suite_netblock.py:43:101: E501 Line too long (101 > 100)
    tests\aa4_suite_structural_map.py:15:101: E501 Line too long (101 > 100)
    tests\aa4_suite_structural_map.py:24:101: E501 Line too long (103 > 100)
    tests\aa4_suite_structural_map.py:25:101: E501 Line too long (101 > 100)
    tests\aa4_suite_structural_map.py:26:101: E501 Line too long (101 > 100)
    tests\aa4_suite_structural_map.py:33:101: E501 Line too long (101 > 100)
    tests\aa4_suite_structural_map.py:38:101: E501 Line too long (102 > 100)
    tests\aa4_suite_structural_map.py:45:101: E501 Line too long (206 > 100)
    tests\aa4_suite_structural_map.py:205:101: E501 Line too long (101 > 100)
    tests\d8_closure_structural_map.py:49:101: E501 Line too long (213 > 100)
    tests\d8_closure_structural_map.py:142:101: E501 Line too long (102 > 100)
    tests\test_aa4_evidence_contract.py:236:101: E501 Line too long (102 > 100)
    tests\test_aa4_fixture_evidence_provider.py:121:101: E501 Line too long (105 > 100)
    tests\test_aa4_governed_result_schema.py:55:101: E501 Line too long (103 > 100)
    tests\test_aa4_governed_result_schema.py:146:101: E501 Line too long (101 > 100)
    tests\test_aa4_launcher_purity.py:344:101: E501 Line too long (102 > 100)
    tests\test_aa4_live_runtime.py:20:101: E501 Line too long (106 > 100)
    tests\test_aa4_live_runtime.py:240:101: E501 Line too long (107 > 100)
    tests\test_aa4_one_run_authorization_artifact.py:114:101: E501 Line too long (101 > 100)
    tests\test_aa4_one_run_authorization_artifact.py:199:101: E501 Line too long (103 > 100)
    tests\test_aa4_real_evidence_checkpoint_record.py:122:101: E501 Line too long (103 > 100)
    tests\test_aa4_real_evidence_checkpoint_record.py:217:101: E501 Line too long (109 > 100)
    tests\test_aa4_run_orchestration.py:404:101: E501 Line too long (104 > 100)
    tests\test_aa4_run_orchestration.py:503:101: E501 Line too long (110 > 100)
    tests\test_aa4_run_orchestration.py:504:101: E501 Line too long (104 > 100)
    tests\test_aa4_run_orchestration.py:967:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration.py:976:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration.py:979:101: E501 Line too long (104 > 100)
    tests\test_aa4_run_orchestration.py:983:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration.py:1166:101: E501 Line too long (105 > 100)
    tests\test_aa4_run_orchestration_checkpoint_record.py:131:101: E501 Line too long (103 > 100)
    tests\test_aa4_run_orchestration_checkpoint_record.py:230:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration_checkpoint_record.py:297:101: E501 Line too long (109 > 100)
    tests\test_aa4_run_orchestration_purity.py:191:101: E501 Line too long (105 > 100)
    tests\test_aa4_run_orchestration_purity.py:357:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration_purity.py:399:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_orchestration_purity.py:677:101: E501 Line too long (104 > 100)
    tests\test_aa4_run_orchestration_purity.py:695:101: E501 Line too long (102 > 100)
    tests\test_aa4_run_orchestration_purity.py:831:101: E501 Line too long (102 > 100)
    tests\test_aa4_run_record_sink.py:147:101: E501 Line too long (101 > 100)
    tests\test_aa4_run_record_sink.py:149:101: E501 Line too long (101 > 100)
    tests\test_aa4_sealed_run_record_schema.py:179:101: E501 Line too long (103 > 100)
    tests\test_aa4_suite_analyser.py:31:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_analyser.py:32:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_analyser.py:107:101: E501 Line too long (105 > 100)
    tests\test_aa4_suite_analyser.py:191:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_analyser.py:255:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_checkpoint_record.py:140:101: E501 Line too long (103 > 100)
    tests\test_aa4_suite_checkpoint_record.py:239:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_checkpoint_record.py:306:101: E501 Line too long (109 > 100)
    tests\test_aa4_suite_coverage.py:74:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_coverage.py:165:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_credential_sweep.py:101:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_credential_sweep.py:107:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_credential_sweep.py:108:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_credential_sweep.py:120:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_credential_sweep.py:121:101: E501 Line too long (102 > 100)
    tests\test_aa4_suite_credential_sweep.py:388:101: E501 Line too long (105 > 100)
    tests\test_aa4_suite_lint.py:15:101: E501 Line too long (105 > 100)
    tests\test_aa4_suite_lint.py:25:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_lint.py:31:101: E501 Line too long (108 > 100)
    tests\test_aa4_suite_lint.py:66:101: E501 Line too long (108 > 100)
    tests\test_aa4_suite_lint.py:71:101: E501 Line too long (133 > 100)
    tests\test_aa4_suite_lint.py:344:101: E501 Line too long (107 > 100)
    tests\test_aa4_suite_lint.py:530:101: E501 Line too long (106 > 100)
    tests\test_aa4_suite_lint.py:540:101: E501 Line too long (101 > 100)
    tests\test_aa4_suite_offline.py:7:101: E501 Line too long (133 > 100)
    tests\test_aa4_suite_offline.py:103:101: E501 Line too long (105 > 100)
    tests\test_aa4_suite_offline.py:578:101: E501 Line too long (104 > 100)
    tests\test_aa4_suite_offline.py:580:101: E501 Line too long (102 > 100)
    tests\test_aa4_suite_structural_map.py:83:101: E501 Line too long (102 > 100)
    tests\test_aa4_suite_structural_map.py:168:101: E501 Line too long (103 > 100)
    tests\test_aa4_suite_structural_map.py:195:101: E501 Line too long (104 > 100)
    tests\test_aa4_suite_structural_map.py:196:101: E501 Line too long (103 > 100)
    tests\test_aa4_suite_structural_map.py:211:101: E501 Line too long (102 > 100)
    tests\test_aa4_suite_structural_map.py:280:101: E501 Line too long (106 > 100)
    tests\test_aa4_suite_structural_map.py:326:101: E501 Line too long (103 > 100)
    tests\test_aa4_suite_structural_map.py:358:101: E501 Line too long (102 > 100)
    tests\test_aa4_suite_structural_map.py:367:101: E501 Line too long (117 > 100)
    tests\test_aa4_suite_structural_map.py:376:101: E501 Line too long (106 > 100)
    tests\test_d8_closure_checkpoint_d4_15.py:212:101: E501 Line too long (103 > 100)
    tests\test_d8_closure_checkpoint_d4_15.py:311:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_checkpoint_d4_15.py:378:101: E501 Line too long (109 > 100)
    tests\test_d8_closure_checkpoint_d5_13.py:223:101: E501 Line too long (103 > 100)
    tests\test_d8_closure_checkpoint_d5_13.py:322:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_checkpoint_d5_13.py:389:101: E501 Line too long (109 > 100)
    tests\test_d8_closure_checkpoint_d5_13.py:518:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_interpreter_binding.py:192:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_interpreter_binding.py:204:101: E501 Line too long (104 > 100)
    tests\test_d8_closure_records.py:413:101: E501 Line too long (116 > 100)
    tests\test_d8_closure_records.py:671:101: E501 Line too long (109 > 100)
    tests\test_d8_closure_structural_map.py:99:101: E501 Line too long (102 > 100)
    tests\test_d8_closure_structural_map.py:172:101: E501 Line too long (103 > 100)
    tests\test_d8_closure_structural_map.py:184:101: E501 Line too long (104 > 100)
    tests\test_d8_closure_structural_map.py:185:101: E501 Line too long (103 > 100)
    tests\test_d8_closure_structural_map.py:321:101: E501 Line too long (102 > 100)
    tests\test_d8_closure_structural_map.py:374:101: E501 Line too long (106 > 100)
    tests\test_d8_closure_structural_map.py:399:101: E501 Line too long (114 > 100)
    tests\test_d8_closure_structural_map.py:405:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_structural_map.py:435:101: E501 Line too long (102 > 100)
    tests\test_d8_closure_structural_map.py:443:101: E501 Line too long (102 > 100)
    tests\test_d8_closure_structural_map.py:491:101: E501 Line too long (101 > 100)
    tests\test_d8_closure_structural_map.py:515:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:319:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:322:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:449:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:453:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:636:101: E501 Line too long (108 > 100)
    tests\test_portfolio_certification_gate.py:669:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:674:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_gate.py:764:101: E501 Line too long (127 > 100)
    tests\test_portfolio_certification_gate.py:818:101: E501 Line too long (131 > 100)
    tests\test_portfolio_certification_record.py:64:101: E501 Line too long (103 > 100)
    tests\test_portfolio_certification_record.py:225:101: E501 Line too long (101 > 100)
    tests\test_portfolio_certification_record.py:413:101: E501 Line too long (109 > 100)
    tests\test_portfolio_certification_record.py:754:101: E501 Line too long (103 > 100)
    tests\test_portfolio_enforced_claim_gate.py:442:101: E501 Line too long (103 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:343:101: E501 Line too long (111 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:476:101: E501 Line too long (105 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:477:101: E501 Line too long (118 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:788:101: E501 Line too long (104 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:791:101: E501 Line too long (109 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:1350:101: E501 Line too long (108 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:2045:101: E501 Line too long (101 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:2210:101: E501 Line too long (143 > 100)
    tests\test_portfolio_envelope_boundary_agreement.py:2393:101: E501 Line too long (103 > 100)
    tests\test_portfolio_phase_governance.py:287:101: E501 Line too long (103 > 100)
    tests\test_portfolio_phase_governance.py:339:101: E501 Line too long (101 > 100)
    tests\test_portfolio_phase_governance.py:342:101: E501 Line too long (101 > 100)
    tests\test_portfolio_phase_governance.py:996:101: E501 Line too long (101 > 100)
    tests\test_portfolio_phase_governance.py:1000:101: E501 Line too long (101 > 100)
    tests\test_portfolio_phase_governance.py:1007:101: E501 Line too long (101 > 100)
    tests\test_portfolio_purity.py:207:101: E501 Line too long (104 > 100)
    tests\test_stream_adapter_aa4.py:421:101: E501 Line too long (107 > 100)
    tests\test_stream_adapter_cpp3.py:77:101: E501 Line too long (102 > 100)
    tests\test_stream_adapter_cpp3.py:703:101: E501 Line too long (102 > 100)
    tests\test_stream_adapter_cpp3.py:705:101: E501 Line too long (101 > 100)
    tests\test_stream_adapters_purity.py:51:101: E501 Line too long (104 > 100)
    tests\test_stream_adapters_purity.py:65:101: E501 Line too long (101 > 100)
    tests\test_stream_git_object_provider.py:136:101: E501 Line too long (101 > 100)
    tests\test_stream_git_object_provider.py:289:101: E501 Line too long (101 > 100)
    tests\test_stream_git_object_provider.py:363:101: E501 Line too long (104 > 100)
    tests\test_stream_mutation_proof.py:337:101: E501 Line too long (101 > 100)
    tests\test_stream_mutation_proof.py:349:101: E501 Line too long (101 > 100)
    tests\test_stream_phase_governance.py:656:101: E501 Line too long (102 > 100)
    tests\test_stream_phase_governance.py:657:101: E501 Line too long (101 > 100)
    tests\test_stream_portfolio_envelope_schema.py:19:101: E501 Line too long (122 > 100)
    tests\test_stream_portfolio_envelope_schema.py:112:101: E501 Line too long (120 > 100)
    tests\test_stream_portfolio_reader.py:611:101: E501 Line too long (101 > 100)
    tests\test_stream_portfolio_reader.py:682:101: E501 Line too long (102 > 100)
    tests\test_stream_portfolio_reader.py:1027:101: E501 Line too long (109 > 100)
    Found 234 errors.

- **Exit status:** `123` (via `xargs`; the underlying ruff process itself exits `1` on violations —
  confirmed this session by running `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache`
  directly against a single file with no `xargs` wrapper. `xargs`'s documented behaviour maps any
  wrapped command exit code in `1`–`125` to `123`; this is `xargs` propagation, not a ruff exit
  code.)
- **Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`

### Wave 2D baseline confirmation (T-1-11)

    $ git status --porcelain -- 'src/*.py' 'tests/*.py'
    ?? src/hayes_verify/evaluator_families/__init__.py
    ?? src/hayes_verify/evaluator_families/dependency_supply_chain.py
    ?? src/hayes_verify/evaluator_families/documentation_governance.py
    ?? src/hayes_verify/evaluator_families/github_branch_policy.py
    ?? src/hayes_verify/evaluator_families/github_security_configuration.py
    ?? src/hayes_verify/evaluator_families/github_security_monitoring.py
    ?? src/hayes_verify/evaluator_families/github_workflow_ci.py
    ?? src/hayes_verify/evaluator_families/release_integrity.py
    ?? src/hayes_verify/evaluator_families/repository_filesystem.py
    ?? src/hayes_verify/evaluator_families/test_quality.py
    ?? src/hayes_verify/evaluator_registry.py
    ?? tests/test_dependency_supply_chain_family.py
    ?? tests/test_documentation_governance_family.py
    ?? tests/test_evaluator_registry.py
    ?? tests/test_github_branch_policy_family.py
    ?? tests/test_github_security_monitoring_family.py
    ?? tests/test_github_workflow_ci_ctrl030_ctrl039.py
    ?? tests/test_github_workflow_ci_family.py
    ?? tests/test_release_integrity_family.py
    ?? tests/test_repository_filesystem_ctrl011_ctrl017.py
    ?? tests/test_repository_filesystem_family.py
    ?? tests/test_repository_filesystem_registry_promotion.py
    ?? tests/test_test_quality_ctrl026_ctrl032_ctrl060.py
    ?? tests/test_test_quality_family.py

24 untracked `.py` paths, matching `12-RESEARCH.md`'s recorded count exactly. This phase must leave
this set unchanged; the reviewer-runnable check is re-running the same command and diffing the
output.

## Section: In-scope file list

**53 files, 234 violations**, grouped per D12-07's four groups by classifying each file's basename
(after stripping a leading `test_`) against the `aa4_`/`stream_`/`portfolio_`/`d8_` prefixes,
cross-checked against the `--select E501` output above by an independent script this session:

| Group | Violations | Files |
|---|---|---|
| AA4 lint surface (`aa4_*`, `test_aa4_*`) | **130** | **26** |
| Phase 9 portfolio (`portfolio_*`) | **43** | **8** |
| Phases 7–8 streams (`stream_*`) | **36** | **13** |
| Phase 6 closure (`*d8_*`) — W6's population | **25** | **6** |
| **Total in scope (D12-07)** | **234** | **53** |

**These figures supersede `12-CONTEXT.md`'s awk-proxy 254 lines / 55 files.** The proxy over-counted
by exactly 20 lines, fully explained by `12-RESEARCH.md` Q1 and re-confirmed by this session's own
measurement: 4 lines are `awk`'s own byte-vs-codepoint artifact (Git Bash's `awk length()` counts
UTF-8 bytes; a 99–100-codepoint line containing one multi-byte em-dash reads as 101 bytes and is
over-flagged), and 16 lines are a genuine ruff/pycodestyle E501 carve-out — a physical line that
reduces, after whitespace splitting, to a single unsplittable token near the left margin inside a
multi-line logical construct (a docstring paragraph or a bracketed multi-line literal) is exempt from
E501 by design. Two files the proxy counted as in scope —
`tests/test_stream_anchor_reachability_guard.py` and `tests/test_stream_identity_authority.py` — are
**already fully E501-compliant** under real ruff: every over-length line the proxy found in them was
this exact carve-out. Cite `12-RESEARCH.md` Q1 for the full line-by-line accounting of all 20
divergent lines.

### AA4 lint surface — 26 files, 130 violations

`aa4_github_app_launcher.py` (4), `aa4_live_runtime.py` (6), `aa4_run_orchestration.py` (24),
`aa4_run_record_sink.py` (2), `aa4_suite_coverage_analyser.py` (16), `aa4_suite_netblock.py` (1),
`aa4_suite_structural_map.py` (8), `test_aa4_evidence_contract.py` (1),
`test_aa4_fixture_evidence_provider.py` (1), `test_aa4_governed_result_schema.py` (2),
`test_aa4_launcher_purity.py` (1), `test_aa4_live_runtime.py` (2),
`test_aa4_one_run_authorization_artifact.py` (2), `test_aa4_real_evidence_checkpoint_record.py` (2),
`test_aa4_run_orchestration.py` (8), `test_aa4_run_orchestration_checkpoint_record.py` (3),
`test_aa4_run_orchestration_purity.py` (6), `test_aa4_run_record_sink.py` (2),
`test_aa4_sealed_run_record_schema.py` (1), `test_aa4_suite_analyser.py` (5),
`test_aa4_suite_checkpoint_record.py` (3), `test_aa4_suite_coverage.py` (2),
`test_aa4_suite_credential_sweep.py` (6), `test_aa4_suite_lint.py` (8), `test_aa4_suite_offline.py`
(4), `test_aa4_suite_structural_map.py` (10).

### Phase 9 portfolio — 8 files, 43 violations

`portfolio_certification_gate.py` (8), `portfolio_coverage_matrix.py` (5),
`test_portfolio_certification_gate.py` (9), `test_portfolio_certification_record.py` (4),
`test_portfolio_enforced_claim_gate.py` (1), `test_portfolio_envelope_boundary_agreement.py` (9),
`test_portfolio_phase_governance.py` (6), `test_portfolio_purity.py` (1).

### Phases 7–8 streams — 13 files, 36 violations

`stream_adapter_aa4.py` (4), `stream_adapter_cpp3.py` (3), `stream_adapter_ruby.py` (8),
`stream_identity_authority.py` (1), `stream_portfolio_reader.py` (2), `test_stream_adapter_aa4.py`
(1), `test_stream_adapter_cpp3.py` (3), `test_stream_adapters_purity.py` (2),
`test_stream_git_object_provider.py` (3), `test_stream_mutation_proof.py` (2),
`test_stream_phase_governance.py` (2), `test_stream_portfolio_envelope_schema.py` (2),
`test_stream_portfolio_reader.py` (3).

### Phase 6 closure (`d8_*`) — 6 files, 25 violations

`d8_closure_structural_map.py` (2), `test_d8_closure_checkpoint_d4_15.py` (3),
`test_d8_closure_checkpoint_d5_13.py` (4), `test_d8_closure_interpreter_binding.py` (2),
`test_d8_closure_records.py` (2), `test_d8_closure_structural_map.py` (12).

## Section: Q12-A — the nine over-length `enforced-by:` marker lines

**Q12-A ruling recorded, 2026-09-05.**

This checkpoint (plan `12-01` Task 3, `checkpoint:decision`, `gate="blocking-human"`) was genuinely
performed. It was presented to the developer during the `/gsd:plan-phase 12` orchestration session on
2026-09-05, before `/gsd:execute-phase 12` began, with all four options and the planner's prepared
recommendation shown in full — see `.planning/phases/12-lint-enforcement/12-CONTEXT.md` § "Q12-A —
RULING PERFORMED, 2026-09-05" for the complete governance record this section transcribes from. The
developer's verbatim response, exactly as recorded there:

> accept-nine

**That is the entire ruling as given.** The developer selected the option; they did not supply
separate rationale prose, and none is attributed to them below. This transcription does not re-open,
re-run, or re-present the checkpoint — per CLAUDE.md § "Never re-open a genuinely-performed
checkpoint," a genuinely-performed ruling is carried into this document, not re-obtained.

**The nine irreducible lines** (measured at plan time, all at column 0; "shortest legal comment form"
is `#enforced-by:` with every optional space removed — the minimum the shipped pattern
`#\s*enforced-by:\s*(tests/[A-Za-z0-9_]+\.py)::(test_[a-z0-9_]+)` will still match):

| File | Line | Current length | Shortest legal comment form |
|---|---|---|---|
| `src/hayes_verify/portfolio_certification_gate.py` | 82 | 112 | 110 |
| `src/hayes_verify/portfolio_certification_gate.py` | 109 | 132 | 130 |
| `src/hayes_verify/portfolio_coverage_matrix.py` | 111 | 141 | 139 |
| `src/hayes_verify/stream_portfolio_reader.py` | 133 | 126 | 124 |
| `src/hayes_verify/stream_adapter_ruby.py` | 83 | 104 | 102 |
| `src/hayes_verify/stream_adapter_ruby.py` | 117 | 104 | 102 |
| `src/hayes_verify/stream_adapter_ruby.py` | 168 | 112 | 110 |
| `src/hayes_verify/stream_adapter_aa4.py` | 57 | 103 | 101 |
| `src/hayes_verify/stream_adapter_cpp3.py` | 80 | 104 | 102 |

Every one is still over 100 in its shortest legal comment form — the closest misses by a single
character. The marker token itself is a fixed string: the path must be `tests/<module>.py` and the
name must be the real test's name, both resolved against the live tree by
`_marker_resolution_failure`.

**Four escape routes tested at plan time, with their measured outcomes** (agent-measured, recorded
verbatim from this plan's `<q12a_the_nine_enforced_by_marker_lines>` block):

1. **Wrapping the marker across two `#` comment lines — FAILS, measured.**
   `_contiguous_comment_block_above` keeps each line's `#` and joins with a single space, producing
   `# enforced-by: # tests/...`, and the pattern's `\s*` cannot match a `#`. Driven directly against
   the shipped helper at plan time: the marker is **not** found. The claim would then read as unmarked
   and the enforced-claim gate would go red.
2. **Moving the marker into an attribute docstring — WORKS, measured.** `\s` matches a newline, and a
   physical line that is a single unsplittable token inside a multi-line string is exempt from E501.
   Both variants were driven at plan time and both match. `_attribute_docstring_below`'s own docstring
   records zero instances of this form across the eight swept modules today — taking this route
   exercises a supported path on real data for the first time.
3. **Renaming the nine cited tests — possible, largest cost.** Each name is cited in shipped, closed
   records (`11-CLAIM-INVENTORY.md`, the Phase 11 plan SUMMARYs) and resolved as an exact string by
   the marker resolver. This is the option D12-20 rejected for the analogous three-line case.
4. **`# noqa: E501` — forbidden.** D12-08 is unconditional; a second suppression turns
   `test_the_only_ruff_suppression_is_the_documented_one` red.

**Consequences of the `accept-nine` ruling** — *these are the plan's own pre-computed arithmetic,
an agent inference from the ruled option, not developer statements*:

- All nine `# enforced-by:` CONTROL-03 marker lines are dispositioned **`accept`, in writing** — as
  with D12-20, `accept` here means a written disposition, never a `# noqa: E501`. D12-08's
  no-new-suppression rule is untouched and `test_the_only_ruff_suppression_is_the_documented_one`
  stays green.
- Three of the nine belong to plan `12-06` (Phase 9 portfolio group):
  `src/hayes_verify/portfolio_certification_gate.py:82`,
  `src/hayes_verify/portfolio_certification_gate.py:109`,
  `src/hayes_verify/portfolio_coverage_matrix.py:111`.
- Six of the nine belong to plan `12-07` (Phases 7–8 streams group):
  `src/hayes_verify/stream_portfolio_reader.py:133`, `src/hayes_verify/stream_adapter_ruby.py:83`,
  `src/hayes_verify/stream_adapter_ruby.py:117`, `src/hayes_verify/stream_adapter_ruby.py:168`,
  `src/hayes_verify/stream_adapter_aa4.py:57`, `src/hayes_verify/stream_adapter_cpp3.py:80`.
- **Branch-selected residual arithmetic, under `accept-nine`** (per this plan's Task 3 `<on-resume>`
  table): portfolio group corrects 37 of 43 (running total 104 → 67, six residual — the three lines
  named above plus D12-20's residuals do not overlap this group); streams group corrects 30 of 36
  (67 → 37, six residual); the `d8_*` group corrects all 25 (37 → 12). **Phase-final residual: 12** —
  D12-20's three (`tests/test_portfolio_envelope_boundary_agreement.py:343`, `:791`, `:1350`) plus
  these nine.
- ROADMAP SC2's "every E501 violation ... is corrected" therefore closes with **twelve** named,
  argued exceptions rather than three — a four-fold increase in the size of the carve-out, and nine of
  them are in `src/` production modules rather than a test file. Plans `12-06`, `12-07`, `12-08` and
  `12-10` read this residual arithmetic rather than hard-coding either branch.

## Section: After (E501 selected)

Captured immediately after `pyproject.toml` gained `[tool.ruff.lint] extend-select = ["E501"]`
(Task 2), by re-running Task 1's commands 1, 3, 4 and 5 unmodified.

### Config-driven form (the liveness-evidence command) — now selects E501

    $ git ls-files -- 'src/*.py' 'tests/*.py' | xargs ./.venv/Scripts/python.exe -m ruff check --no-cache
    [...234 E501 diagnostics, identical file/line/length set to the "Before" --select E501 block
    above, except tests/test_aa4_suite_lint.py's 8 pre-existing violations shifted from lines
    344/530/540 to 378/564/574 — a pure line-number shift caused by this task's own 30-line
    insertion above them, not a new or removed violation. Confirmed by diff against the Before
    block: identical 234-line diagnostic set except for that one file's three line numbers.]
    Found 234 errors.

- **Exit status:** `123` (via `xargs`; ruff itself exits `1` — see the Before section's note on
  `xargs` exit-code propagation, unchanged).
- **Observed `./.venv/Scripts/python.exe -m ruff --version`:** `ruff 0.16.3`

### `--select E501` form — unchanged at 234, confirming it never transitioned

    $ ./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache tests/test_aa4_suite_lint.py
    Found 8 errors.

The single-file spot-check above (the file this task edited) reports the same 8 pre-existing
violations it reported before Task 2 — the new test added none. The full 53-file `--select E501`
enumeration also still reports `Found 234 errors.`, identical to the Before section's block, exactly
as § "Which command form carries the liveness evidence" predicted: this form does not transition,
by construction of `--select`.

### The transition

**Config-driven form: 0 → 234.** Before Task 2, `ruff check` with no `--select` reported
`All checks passed!` (exit 0) over the tracked `src/`/`tests/` surface. After Task 2's
`extend-select = ["E501"]` landed, the identical command reports `Found 234 errors.` (ruff exit 1,
`xargs` exit 123) over the identical surface. **This is LINT-01's liveness evidence** — the
transition happens only because the config now selects a rule it did not select before.

**`--select E501` form: 234 → 234, no transition.** This form already reported `Found 234 errors.`
before any config change (it ignores `pyproject.toml`'s `[tool.ruff.lint]` table entirely, replacing
whatever is configured with exactly `E501`), and reports the identical count after. This is not a
contradiction of liveness; it is a property of how a CLI `--select` argument works, stated explicitly
so a future reader does not mistake this form's unchanging count for a failure of the config edit.

## Placeholder headings

- **T-1-11 confirmation** — filled by plan `12-10`.
- **W6 re-derivation (D12-17)** — filled by plan `12-10`.
- **The three irreducible lines (D12-20)** — filled by plan `12-10`.
- **Accepted residuals** — filled by plan `12-10`.
- **Final measurement** — filled by plan `12-10`.
