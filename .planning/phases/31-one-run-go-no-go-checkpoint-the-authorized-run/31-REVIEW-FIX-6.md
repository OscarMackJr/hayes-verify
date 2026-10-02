---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixes: 31-REVIEW-6.md
fixed_by: orchestrator (main session)
date: 2026-10-01
findings_fixed: [P31R6-WR-01, P31R6-IN-03]
findings_carried: [P31R6-IN-01, P31R6-IN-02, P31R6-IN-04]
findings_ruled: [P31R6-IN-05]
---

# Phase 31 Review Fix Round 6 -- control cases for the link check

Round 6 (`31-REVIEW-6.md`, 0 Critical, 1 Warning, 5 Info) confirmed the eight round-5 fixes closed
and found a control gap. This round adds control cases only, in
`tests/test_aa4_run_record_sink.py`. No helper, no source file and no existing assertion changes.

## Fixed

- **P31R6-WR-01.** New test `test_the_real_evidence_check_treats_a_symlink_as_a_link`: with
  `Path.is_symlink` answering true for one directory, one file and one absent root, each is
  recorded as `link`, the directory is not descended into, the two entries are reported, and the
  absent root reads as a present link. No symlink is created, so the test needs no privilege and
  never skips. `test_the_real_evidence_check_reports_a_link_and_never_follows_it` gains a
  dangling junction at the root.
- **P31R6-IN-03.** `test_the_real_evidence_check_reports_everything_but_the_authorized_run` now
  asserts `aa4_run_record_sink.EVIDENCE_RUNS_DIR.parent == _REAL_EVIDENCE_ROOT`.

## Ruled

- **P31R6-IN-05** (the record check rejects absence without a recorded ruling). The developer
  ruled "keep the record check tight, keep going"; recorded verbatim in
  `31-RED-OBSERVATIONS.md` at `b3071d2c5c`.

## Carried, disclosed

- **P31R6-IN-01** (four low-value surviving mutants: nothing creates an `other`-kind entry;
  dropping `sorted` is equivalent on these trees; a prefix compare of the package digest).
- **P31R6-IN-02** (`Path.is_junction()` needs Python 3.12 while `pyproject.toml` declares
  `>=3.11`; under 3.11 the helper raises, which fails closed).
- **P31R6-IN-04** (the package constant is tied to the developer's printed digest by a comment;
  the 24 retained-response digests in the state pin are an agent measurement taken after the run,
  corroborated only by the files' modification times, 22:22:33Z to 22:22:40Z).

## Verification

- `ruff check tests/test_aa4_run_record_sink.py`: `All checks passed!`; 0 CR bytes.
- `tests/test_aa4_run_record_sink.py`: `23 passed in 0.54s`.
- The related gates, one process (the same thirteen files as round 5): `302 passed in 21.07s`.
- Disarm and restore, four mutants of `_is_link` and the root guard, file bytes restored after each
  (sha256 `f7ef2ce2c20143525cfde9dc2bdd4d0c136d6bc609fa3350752a92f502dcbbd8`): `SURVIVORS: []`.

```
T1 is_symlink() dropped: exit 1; 1 failed, 22 passed in 0.53s
T2 is_junction() dropped: exit 1; 1 failed, 22 passed in 0.84s
T3 only a link resolving to a directory counts: exit 1; 2 failed, 21 passed in 0.87s
T4 dangling-link root guard dropped: exit 1; 2 failed, 21 passed in 0.54s
```

## Disclosed

- **First attempt failed.** The dangling junction was first made to a target that never existed;
  `_winapi.CreateJunction` raised `FileNotFoundError` and the file read `1 failed, 22 passed`. The
  case now makes the target, links to it and renames the target away (this file deletes nothing).
  The first attempt's disarm output was discarded, because its baseline was red.
- **The full suite was not re-run for this round.** The phase-close suite was measured at
  `f0712c56ef` (`9 failed, 4866 passed, 1 skipped`). This round changes one test file, by additions
  to control tests only, and that file and the gates that read it were re-run. A full run at this
  commit would be expected to read `4867 passed`; that figure is a prediction, not a measurement.
