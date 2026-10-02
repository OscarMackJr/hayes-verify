---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
fixes: 31-REVIEW-5.md
fixed_by: orchestrator (main session)
date: 2026-10-01
findings_fixed: [P31R5-WR-01, P31R5-WR-02, P31R5-WR-03, P31R5-WR-04, P31R5-WR-05, P31R5-WR-07, P31R5-IN-01, P31R5-IN-04]
findings_carried: [P31R5-WR-06, P31R5-IN-02, P31R5-IN-03, P31R5-IN-05]
---

# Phase 31 Review Fix Round 5 -- the DI-31-SUITE-01 assertions

Fixes the round-5 review of `a76ee120c9`. Two test files changed; no source, schema or certified
file. Every change tightens an assertion or helper that `a76ee120c9` itself added under the
developer's ruling "Fix 9, carry 3 (Recommended)" (`b4e853cb38`). No assertion that existed
before `a76ee120c9` is changed by this round.

## Fixed

| Finding | What changed |
|---|---|
| P31R5-WR-01 | `_evidence_tree_state` returns `()` only for an absent root. A present root is recorded as `"."` with its kind, so an empty `evidence/` differs from an absent one. The walk uses `iterdir`, so an unlistable directory raises instead of reading as empty. |
| P31R5-WR-02 | A present root must hold `demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json` hashing to the expected digest. `evidence/` alone, or `evidence/demo1a_runs/` alone, is reported. |
| P31R5-WR-03 | Every symlink or junction is recorded as `link`, never followed, and reported wherever it is: at the root, at either directory, or beneath the run directory. |
| P31R5-WR-04 | The real tree is pinned twice: the package by the `package_sha256:` the developer's run printed (`7b236e26...d48e7e`), and the whole tree (29 entries) by `_AUTHORIZED_EVIDENCE_STATE_SHA256` (`bf72b537...de25a7`). |
| P31R5-WR-05 | Two control tests added (`..._reports_an_incomplete_or_misshapen_root`, `..._reports_a_link_and_never_follows_it`) and the first extended. The four surviving mutants the review named are now killed (S3, S5, S6/S7, S11 below). |
| P31R5-WR-07 | `_is_the_authorized_record` no longer accepts absence. The real record must be present and hash to the pin. |
| P31R5-IN-01 | The real root is `Path(__file__).resolve().parents[1] / "evidence"`, not the cwd-relative `Path("evidence")`. |
| P31R5-IN-04 | The state holds each file's sha256, not its bytes, so a failing comparison prints no evidence content. |

## Carried, disclosed

- **P31R5-WR-06** (a fresh clone under a system-wide `core.autocrlf=true` would check the record
  out as CRLF and fail the pin). It fails closed. This worktree's repo-local setting is `false`,
  and the record on disk matches the pin. The remedy is a `-text` attribute in `.gitattributes`,
  which is a pinned path of the DEMO-1A reconciliation supersession record; it is not edited here.
- **P31R5-IN-02** (NTFS alternate data streams are invisible to the state).
- **P31R5-IN-03** (two comments still say the sink test asserts `evidence/` is absent:
  `tests/test_demo1a_run_entrypoint.py:1098` and `tests/test_demo1a_certification_replay.py:33`).
  The second is a certification-digested file. Neither is edited.
- **P31R5-IN-05** (the control binds the digest to a commit object, not to `HEAD`'s history).

## The state digest's measurement

`_AUTHORIZED_EVIDENCE_STATE_SHA256` is the sha256 of one line per entry, `<path>\t<kind>\n`,
sorted, over the root `"."` and everything beneath it. Measured by the helper and, separately, by
an `os.walk` one-liner that shares no code with it: both gave 29 entries and
`bf72b537aab0b8733ffd8c24765dd49ef3c725a35ed2925048e13af5edde25a7`. The package entry in that state
is `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, the digest the developer's
run printed.

**Consequence.** Any later write into the run directory fails
`test_sink_refuses_paths_outside_its_root`. Phase 32's replay (ACCEPT-01) must write elsewhere.

## Verification

- `ruff check` on the two files: `All checks passed!`. Both files have 0 CR bytes.
- `tests/test_aa4_run_record_sink.py`: `22 passed in 0.46s`.
- `tests/test_demo1b_run.py`: `133 passed in 234.06s (0:03:54)`.
- Related gates in one process (line-length regression, the seven `tests/test_aa4_suite_*` files,
  `tests/test_aa4_run_orchestration_purity.py`, `tests/test_aa4_run_orchestration.py`,
  `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_go_no_go_gate_record.py`,
  `tests/test_demo1a_profile_boundaries.py`): `302 passed in 77.27s (0:01:17)`.

## Disarm and restore

Seventeen mutants, one at a time; each test file's original bytes restored after each (sha256
before and after equal: sink `b251c5843e258ca207f83e9c1bfdb5d2f6661ddd48c69fa883f5ae9207a01970`,
run `b4aa51eda8b376ce06b7ff1e38f91a08cc3b7be67cce35a8b4c15f74735d3819`). `SURVIVORS: []`.

```
S1 an entry outside the run directory is not reported: exit 1; 1 failed, 21 passed in 0.82s
S2 prefix match without the separator: exit 1; 1 failed, 21 passed in 0.80s
S3 a non-directory where an authorized directory belongs is accepted: exit 1; 2 failed, 20 passed in 0.63s
S4 a present root reads as absent when it holds nothing: exit 1; 1 failed, 21 passed in 0.53s
S5 the state records a file's size, not its digest: exit 1; 9 failed, 13 passed in 0.52s
S6 the link arm is dropped (links are followed as directories): exit 1; 1 failed, 21 passed in 0.50s
S7 only symlinks count as links (junctions are followed): exit 1; 1 failed, 21 passed in 0.70s
S8 a link beneath the run directory is accepted: exit 1; 1 failed, 21 passed in 0.65s
S9 the package digest is not checked: exit 1; 3 failed, 19 passed in 0.48s
S10 a missing package is accepted (only a wrong digest is reported): exit 1; 2 failed, 20 passed in 0.47s
S11 the state omits files under retained_responses: exit 1; 8 failed, 14 passed in 0.57s
S12 the pinned package digest is another value: exit 1; 7 failed, 15 passed in 0.74s
S13 the pinned state digest is another value: exit 1; 7 failed, 15 passed in 1.35s
S14 the state digest ignores the kinds: exit 1; 8 failed, 14 passed in 0.55s
R1 the record predicate accepts anything: exit 1; 1 failed, 2 passed, 130 deselected in 15.54s
R2 the pinned record digest is another value: exit 1; 3 failed, 130 deselected in 0.65s
R3 the predicate accepts absence: exit 1; 1 failed, 2 passed, 130 deselected in 17.04s
```

S12, S13 and the seven-case failures in S5, S11 and S14 are killed by the real-tree assertions
themselves, which is possible only because the real package is on disk.

## Limits, disclosed

- The link controls make a directory junction on Windows (`_winapi.CreateJunction`) and a symlink
  elsewhere. The non-Windows arm was not run.
- No mutant plants anything under the real `evidence/`; no agent writes there.
- In a checkout without `evidence/` (it is gitignored), the real-tree assertions pass on absence,
  as they must. The pins bind only where the package exists.
