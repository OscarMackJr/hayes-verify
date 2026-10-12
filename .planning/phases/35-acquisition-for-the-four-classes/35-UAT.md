---
status: testing
phase: 35-acquisition-for-the-four-classes
source: [35-01-SUMMARY.md, 35-02-SUMMARY.md, 35-03-SUMMARY.md, 35-04-SUMMARY.md, 35-05-SUMMARY.md, 35-06-SUMMARY.md, 35-07-SUMMARY.md, 35-08-SUMMARY.md, 35-09-SUMMARY.md, 35-10-SUMMARY.md, 35-11-SUMMARY.md, 35-12-SUMMARY.md]
started: 2026-10-07T00:00:00Z
updated: 2026-10-07T00:00:00Z
---

Demo script, read-only, writes nothing:
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\31542934-5a44-4590-b748-64f07f840fae\scratchpad\uat35.py`.
Run it as `./.venv/Scripts/python.exe <script> <A|B|C|D|E>` from the repository root.

## Current Test

number: 1
name: demo2 test suite is green
expected: |
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_*.py`
  ends with `525 passed` and no failures.
awaiting: user response

## Tests

### 1. demo2 test suite is green
expected: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_*.py` ends with `525 passed` and no failures.
result: [pending]

### 2. Each recorded fixture is ingested by its seam (section A)
expected: service, organizational, application and ems each show `refused=None records=1` with their own class, a sha256 prefix, and `agreement=AGREE`.
result: [pending]

### 3. Tampered bytes and missing provenance are refused (section B)
expected: for all four classes, tampered bytes give `('SUPPLIED_ARTIFACT_DIGEST_MISMATCH',) records=0` and empty `supplied_by` gives `('SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE',) records=0`.
result: [pending]

### 4. The CTRL-052 authority disagreement is disclosed, not remapped (section C)
expected: the recorded fixture reads `AGREE`; with a differing scope-registry authority planted, `agreement=DISAGREE`, the record class stays `EMS_ORGANIZATIONAL_EVIDENCE`, and `refused=None`.
result: [pending]

### 5. Six-class acquisition over the fixtures is valid against the closed schema (section D)
expected: `run state: RUN_ACCEPTED`, all six classes `ACQUIRED`, `schema errors: 0`.
result: [pending]

### 6. Unavailable, incomplete, missing and wrong-class are distinct (section E)
expected: service reads `SOURCE_UNAVAILABLE`, `ACQUISITION_INCOMPLETE`, `EVIDENCE_MISSING` and `EVIDENCE_WRONG_CLASS` respectively, and every row says the other five classes are ACQUIRED (`True`).
result: [pending]

## Summary

total: 6
passed: 0
issues: 0
pending: 6
skipped: 0

## Gaps

[none yet]
