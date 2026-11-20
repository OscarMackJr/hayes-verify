# Phase 59 -- planning rulings (2026-11-20)

## What this record is

During `/gsd-plan-phase 59`, the phase researcher found two existing tests that the Phase 59 files would turn red
(`59-RESEARCH.md`, written then and not yet committed). Neither test is among the ten EREG-01 files. The orchestrator
re-checked both in the code before asking:

- **The shard partition test.** `tests/test_suite_shard_partition.py`, in
  `test_every_test_file_is_assigned_to_exactly_one_shard`, compares `discover_test_files(ROOT)` (every
  `tests/**/test_*.py` on disk) with the files `tests/suite_shards.json` lists, and asserts they are equal.
- **The fixture census.** `tests/test_demo2_fixture_sweep.py` pins
  `EXPECTED_CENSUS = {"json_files": 34, "ems_class_fixture_files": 2}` over `tests/fixtures/`. It also scans every
  fixture for EMS record-like keys and an EMS issuer.
- **How an added row is tolerated.** `tests/test_demo3_debt_pins.py` (`recorded_figure_problems`) tolerates an added
  manifest row so long as the recorded seconds and counts do not move. v6.2 added a new test file's row in the same
  commit as the file, at d6efe0e00e.

**Relay path.** Both questions were asked through the orchestrator's own `AskUserQuestion` in the main session on
2026-11-20, in one call, `multiSelect` false. No subagent sat between any question and its answer. The option marked
"(Recommended)" was the orchestrator's recommendation. This file records them verbatim and is committed alone.

**Relation to earlier records.** R59-01 is a narrow exception to start ruling Q9 ("New files only"), made by the
developer. R59-02 changes only the target directory of D59-03's copy command. Nothing else in Q1-Q15, E1-E5 or
D59-01..04 is changed.

---

## R59-01 -- Shard rows

**Question as asked:** R59-01 (shard map). tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard requires every tests/test_*.py on disk to be listed in tests/suite_shards.json. So any new tests/test_ems_v2_*.py turns it red, in Phases 59 and 61 alike. Q9 forbids editing an existing file. The precedent: v6.1 and v6.2 added each new test file's row to suite_shards.json in the same commit as the file (e.g. d6efe0e00e). test_demo3_debt_pins tolerates an added row as long as the recorded seconds and counts don't move. One risk: the v6.2 closing-packet test may render FIG lines that name the manifest's blob, which the baseline will show. What should be done?

**Options offered, in order:**

- `Allow row-append only (Recommended)` -- "A narrow exception to Q9 for v6.4: each new tests/test_ems_v2_*.py file's path is appended to one shard's files list in suite_shards.json, in the same commit, with no other byte of the manifest changed (seconds, collected and shard order kept). A test checks that. Any other test the edit turns red (e.g. the v6.2 packet) comes to you."
- `Keep Q9; tests outside test_*.py` -- "Name the new tests so pytest doesn't collect them by default (e.g. tests/ems_v2_checks.py), and run them only by explicit path. They would never run in the governed suite."
- `Keep Q9; accept the red` -- "Add the files and leave the partition test red, recorded as a known failure you've ruled on."

**Option selected (verbatim):** "Allow row-append only (Recommended)"

**Free-text notes (verbatim):** none

## R59-02 -- Where the copy goes

**Question as asked:** R59-02 (fixture census). tests/test_demo2_fixture_sweep.py pins EXPECTED_CENSUS json_files=34 across all of tests/fixtures/, and scans every fixture for EMS record-like keys (signature, attestation, findings, issued_by...) and an EMS issuer, including as text in non-JSON files. D59-03 put the vendored 2.0.3 copy in tests/fixtures/ems_v2/, which would make the count 35 and expose bytes I can't see to that key scan. Where should the copy go?

**Options offered, in order:**

- `docs/ems_v2/ instead (Recommended)` -- "The copy and its blob-id sidecar go under docs/ems_v2/, also a Q9-permitted path that no fixture sweep reads. Only the acceptance-record scan reads JSON under docs (no ACCEPTANCE_RECORD record_kind or acceptance_state key); the copy's bytes are checked against that in memory before commit, and any hit comes to you. D59-03's command changes only in its target directory."
- `Keep fixtures, edit census` -- "Keep tests/fixtures/ems_v2/ and change EXPECTED_CENSUS to 35, an edit to an existing test. A hit from the key scan in the real bytes would also come to you."

**Option selected (verbatim):** "docs/ems_v2/ instead (Recommended)"

**Free-text notes (verbatim):** none

---

## Scope as read by the orchestrator, stated so it can be corrected

- **The one existing-file edit v6.4 allows (R59-01).** `tests/suite_shards.json` may change in exactly one way: the
  path of a new `tests/test_ems_v2_*.py` file is appended to one shard's `files` list, in the same commit as the file.
  - Every other byte of the manifest is unchanged. A committed test checks this: the manifest at HEAD equals the
    manifest at the v6.4 base `2237ab9d23` once the appended `tests/test_ems_v2_*.py` rows are removed.
  - The new-files-only checks (ROADMAP 59-SC4, 60-SC4, 61) carry this one exception and no other.
  - Any test the edit turns red is a finding for the developer. The v6.2 closing packet is one candidate.
- **Where the copy goes (R59-02).** The vendored 2.0.3 authority and its blob-id sidecar go under `docs/ems_v2/`, not
  `tests/fixtures/ems_v2/`. D59-03's copy command becomes
  `cmd /c "git -C ..\ems cat-file blob <blob id> > docs\ems_v2\<name>"`; its form (`/c` or `//c`) is settled first by
  the developer's probe `! cmd /c "echo CMD-RAN"`. Before the copy is committed, its bytes are checked in memory
  against:
  - the acceptance-record scan;
  - the credential sweep, including UTF-8 decoding;
  - any other sweep that reads `docs/`.

  Any hit is a stop for the developer.
- `tests/fixtures/ems_v2/` stays a permitted path (Q9), but Phase 59 does not use it. Each such use is checked against
  the fixture census.
