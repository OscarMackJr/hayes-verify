# Phase 49 -- code review disposition

Review: `49-REVIEW.md` (deep, 25 files, scoped explicitly from `e4f54e6ec2^..HEAD`; prefix CR49-).
Result: 0 Critical, 5 Warning, 3 Info. Written by the orchestrator, 2026-11-05.

Standing rule (developer ruling 2026-09-17, unattended runs): a Critical is gap-closed before the
phase closes; Warnings and Info are carried as disclosed debt. No Critical was found, so no gap
plan is added. Every item below is carried to the v6.1 debt list for a later phase; none is fixed
in Phase 49, and this record rules on nothing.

## Orchestrator reproduction

- **CR49-W1** (`src/hayes_verify/run_service_store.py:458`, `:649`), confirmed in logic, not
  reachable by an ordinary ACL on this platform. Before D49-04, `Path.is_file()` re-raised a
  non-not-found `OSError` and the caller mapped it to `STORE_LOG_NOT_INTACT`. `os.path.lexists`
  answers False for any `OSError`, so such an error now reads as `STORE_RUN_ABSENT` (manifest) or
  as "no terminal record" (`_terminal_record_present`). The orchestrator could not make `lstat`
  fail on Windows: denying `(RD,RA,X)` on the run directory, then `(RA,REA,RC,R)` on the
  manifest itself, both left `lexists True`, `is_file True` and `lstat ok`. Windows stat falls
  back to the directory entry. The reviewer's reproduction patched `os.lstat`/`os.stat`. It stays
  a Warning: a regression in a refusal path, reachable only where `lstat` raises something other
  than not-found. Scripts: `scratchpad/49-review/repro_w1.py`.
- **CR49-W3** (`tests/test_run_service_retained_gaps.py:236-257`), confirmed. Git tracks none of
  the 24 files in `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses`
  (`git ls-files` returns 0), and `.gitignore:12` (`evidence/`) ignores them. Pre-existing tests
  already read the same local run directory (`tests/test_aa4_run_record_sink.py`,
  `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_go_no_go_gate_record.py` at
  `e4f54e6ec2^`), so this is a carried workstation dependency, not a new class of one.
- **CR49-W2, W4, W5, I1, I2, I3**: read against the cited lines. Each is accepted as stated in
  `49-REVIEW.md` and is not reproduced further. W4 and W5 are weak test legs (a disarm leg that
  never runs the production function unguarded, and a `type(...) is tuple` assertion); neither
  bears on a shipped refusal, because production passes only `bytes | None` to the W5 path.

## Carried debt

| ID | Severity | Carried as |
|----|----------|------------|
| CR49-W1 | Warning | non-not-found `OSError` reads as absent in `_manifest_bytes` / `_terminal_record_present` |
| CR49-W2 | Warning | a directory at `package.json` / `terminal.json` reads as absent in `read_sealed_files` |
| CR49-W3 | Warning | forged-method test depends on untracked, ignored local evidence |
| CR49-W4 | Warning | `is_legal` disarm leg does not disarm the production function |
| CR49-W5 | Warning | T-49-32 str-package leg asserts only the return type |
| CR49-I1 | Info | `.git` surface test skips `manifest_is_well_formed` |
| CR49-I2 | Info | `.git` rule applies to stored manifests without a version bump |
| CR49-I3 | Info | `retained_set_directory=""` reads the working directory (still coded-refused) |

## Phase 50 addition (R50-13, R50-22)

Written by an agent under ruling R50-22 and appended below the sections above. It rules on
nothing.

- **Defect.** Commit 094eed0d83 (plan 49-05, D49-09) added code to
  `tests/test_run_service_retained_gaps.py` that names the real run-directory name. That
  file was not a listed home of the v4.1 consumption sweep, and Phase 49 closed without
  running that sweep.
- **How it was found.** Phase 50's R50-07 extra run (plan 50-08) failed
  `test_no_test_writes_the_real_consumption_record` and
  `test_the_binding_reach_sweep_fires_on_planted_sources` in
  `tests/test_demo1b_consumption_record.py`.
- **Fix.** Commit eeb2c5a295 made the file a measured home of that one fragment, under
  ruling R50-13 (recorded at 71cf3f6aaf).
- **R50-13**, selected option (verbatim, `50-RULINGS-EXECUTE.md`): "Add it as a measured home (Recommended)"
- **R50-22**, selected option (verbatim, `50-RULINGS-EXECUTE.md`): "Append to 49-REVIEW-DISPOSITION.md (Recommended)"

| ID | Severity | Carried as |
|----|----------|------------|
| R50-13-P49 | Defect (fixed in Phase 50) | fixed by eeb2c5a295; see 50-RULINGS-EXECUTE.md R50-13 |
