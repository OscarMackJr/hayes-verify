# Phase 74 -- outcome of the one v6.7 run (RREC-02, D74-08)

The one run authorized by the v6.7 scope amendment (authorization `RSA-V67-RISKMVP-42AA362C`, target
`https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`) was started by the
developer with `!` and ended sealed. Every value below is taken from 74-CHECKPOINT-RUN.md and checked against the
files themselves (74-03 Task 2). tests/test_v67_outcome_record.py pins this record against the committed consumption
record.

## Citations

**Run id:** `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`

**Sealed package:** `C:/temp/v67-run/store/runs/SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833/package.json`

**Sealed package sha256:** `71d59427e7e058cd091328129c52c8e22dccb6f3dadf24a3a0284a120152a1f9`

**Terminal record:** `C:/temp/v67-run/store/runs/SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833/terminal.json`

**Terminal record sha256:** `f44373d54e36c2ed29974f895c290f1499bbbb06658527ce89186d9fcdcca204`

**Terminal state:** `SEALED`

**Exit code:** `0`

**Consumption record:** `.planning/v6.7-RISKMVP-CONSUMPTION.json`

**Consumption record sha256:** `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477`

**Promoted:** no

The package is not promoted: it stays under the developer's local store root outside this repository, and nothing under evidence/ or generated/ was written by the run.

## Run

- Run start (UTC): 2026-12-06T23:52:55Z, from the run log header `--- run start 1 start_utc=2026-12-06T23:52:55Z
  wrapper_winpid=2520` (74-CHECKPOINT-RUN.md).
- The result envelope's `package_sha256` and `terminal_record_sha256` equal the two sha256 values cited above, and
  its `terminal_state` is `SEALED`, `reason_code` null.
- The package and terminal record digests were recomputed from the store files in 74-03 Task 2 and equal the values
  above. The manifest's sha256, `542bacd0ace6b70bf6db2e2555ac1601da37893e15c4481cc067321e05ce1f8b`, equals the
  consumption record's `manifest_sha256`.
- The store holds exactly one run directory and exactly one consumed entry, `RSA-V67-RISKMVP-42AA362C.json`.
- The consumption record was committed alone and unedited (74-03 Task 1); its working-file sha256, the sha256
  captured in 74-CHECKPOINT-RUN.md right after the run, and its HEAD blob sha256 are equal.

## Step-8 digest comparison

The run manifest's `retained_set_sha256` is `aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d`,
equal to the digest printed by fetch attempt 5. They are equal; there is no D74-04 finding.

## Synthetic controls

Copied from docs/v67_run_package/WALKTHROUGH.md § Synthetic controls (the terminal record carries the same text in
`synthetic_controls_label`; the package itself stays unlabelled, R69-01):

> Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a
> synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an
> assessment of the target.

## Close marker

No v6.7 close marker was written (D74-09). Neither `.planning/v6.7-MILESTONE-AUDIT.md` nor
`.planning/milestones/v6.7-MILESTONE-AUDIT.md` exists; the milestone is not closed by this phase.
